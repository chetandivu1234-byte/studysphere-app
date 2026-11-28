# -*- coding: utf-8 -*-
"""Mirror the StudySphere PDF library to Cloudflare R2 as a download fallback.

Why: the app currently downloads every PDF from GitHub release assets only. If
GitHub is slow, every download is affected. This uploads the SAME files to R2
(free egress, direct downloads allowed) under the SAME "<tag>/<asset>.pdf" key
the GitHub URL already uses, so a mirror URL is a pure base-swap of the GitHub
URL -- the app can try GitHub first and fall back to R2 with just a prefix swap.

  GitHub : https://github.com/OWNER/REPO/releases/download/<tag>/<sha1>.pdf
  R2     : https://<R2_PUBLIC_BASE>/<tag>/<sha1>.pdf      <-- same tail

It reads  books_online/download_links.json  (library path -> GitHub URL),
uploads each local file to its R2 key, and writes  books_online/r2_links.json
(library path -> mirror URL) for the catalog/app to consume.

Resumable: an object already in the bucket with the right size is skipped, so
you can stop and re-run safely. Credentials come ONLY from environment variables
-- nothing is hardcoded and the script never prints secrets.

Required env vars (set these in your terminal; see README.md):
  R2_ACCOUNT_ID         Cloudflare account id
  R2_ACCESS_KEY_ID      R2 API token Access Key ID
  R2_SECRET_ACCESS_KEY  R2 API token Secret Access Key
  R2_BUCKET             bucket name           (e.g. studysphere-books)
  R2_PUBLIC_BASE        public base URL, no trailing slash
                        (e.g. https://pub-xxxxxxxx.r2.dev  or your custom domain)

Needs:  pip install boto3

Usage:
  python tools/r2_mirror/r2_sync.py            # upload everything missing
  python tools/r2_mirror/r2_sync.py --dry-run  # show what WOULD upload, send nothing
  python tools/r2_mirror/r2_sync.py --workers 24
"""
import argparse
import json
import mimetypes
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_LIB = os.path.join(REPO, "books_online")

_ASSET_RX = re.compile(r"/releases/download/([^/]+)/([^/?#]+)")


def _need(name):
    value = os.environ.get(name)
    if not value:
        sys.exit("Missing env var %s -- see tools/r2_mirror/README.md" % name)
    return value


def main():
    parser = argparse.ArgumentParser(description="Mirror the PDF library to Cloudflare R2.")
    parser.add_argument("--library", default=DEFAULT_LIB,
                        help="library folder holding download_links.json (default: books_online)")
    parser.add_argument("--dry-run", action="store_true", help="list what would upload; send nothing")
    parser.add_argument("--workers", type=int, default=16, help="parallel upload threads (default 16)")
    args = parser.parse_args()

    lib = os.path.abspath(args.library)
    dl_path = os.path.join(lib, "download_links.json")
    out_path = os.path.join(lib, "r2_links.json")

    account = _need("R2_ACCOUNT_ID")
    bucket = _need("R2_BUCKET")
    public_base = _need("R2_PUBLIC_BASE").rstrip("/")
    key_id = _need("R2_ACCESS_KEY_ID")
    secret = _need("R2_SECRET_ACCESS_KEY")

    try:
        import boto3
        from botocore.config import Config
    except ImportError:
        sys.exit("boto3 not installed -- run:  pip install boto3")

    if not os.path.isfile(dl_path):
        sys.exit("Not found: %s (run after the content pipeline, or pass --library)" % dl_path)

    with open(dl_path, encoding="utf-8") as handle:
        links = json.load(handle)

    # Build the work list and the deterministic mirror-URL map.
    work = []            # (local_path, r2_key, size)
    mirror_map = {}      # library path -> mirror URL
    missing_local = 0
    for rel, url in links.items():
        match = _ASSET_RX.search(url)
        if not match:
            continue
        tag, asset = match.group(1), match.group(2)
        key = "%s/%s" % (tag, asset)
        mirror_map[rel] = "%s/%s" % (public_base, key)
        local = os.path.join(lib, *rel.split("/"))
        if not os.path.isfile(local):
            missing_local += 1
            continue
        work.append((local, key, os.path.getsize(local)))

    # The mirror URLs are deterministic, so write the map even before uploading.
    with open(out_path, "w", encoding="utf-8") as handle:
        json.dump(mirror_map, handle, ensure_ascii=False, indent=0)
    print("mirror map -> %s (%d urls)" % (out_path, len(mirror_map)), flush=True)
    if missing_local:
        print("WARNING: %d referenced files are missing locally and were skipped" % missing_local, flush=True)

    s3 = boto3.client(
        "s3",
        endpoint_url="https://%s.r2.cloudflarestorage.com" % account,
        aws_access_key_id=key_id,
        aws_secret_access_key=secret,
        region_name="auto",
        config=Config(retries={"max_attempts": 8, "mode": "standard"},
                      s3={"addressing_style": "path"}),
    )

    # Resume: learn which keys (and sizes) already exist in the bucket.
    existing = {}
    token = None
    while True:
        kwargs = {"Bucket": bucket, "MaxKeys": 1000}
        if token:
            kwargs["ContinuationToken"] = token
        try:
            resp = s3.list_objects_v2(**kwargs)
        except Exception as exc:  # noqa: BLE001  (surface auth/bucket errors plainly)
            sys.exit("Could not list bucket %r: %s\nCheck R2_BUCKET and the API token." % (bucket, str(exc)[:200]))
        for obj in resp.get("Contents", []):
            existing[obj["Key"]] = obj["Size"]
        if resp.get("IsTruncated"):
            token = resp.get("NextContinuationToken")
        else:
            break
    print("already in bucket: %d objects" % len(existing), flush=True)

    todo = [(lp, key, sz) for (lp, key, sz) in work if existing.get(key) != sz]
    gib = sum(sz for _, _, sz in todo) / 1073741824
    print("to upload: %d / %d files (%.2f GB)" % (len(todo), len(work), gib), flush=True)

    if args.dry_run:
        for lp, key, sz in todo[:12]:
            print("  would put %s  (%.2f MB)" % (key, sz / 1048576))
        print("dry-run: nothing uploaded", flush=True)
        return
    if not todo:
        print("Nothing to do -- bucket already matches the library.", flush=True)
        return

    lock = threading.Lock()
    done = [0]
    failed = []
    total = len(todo)

    def put(item):
        local, key, _size = item
        content_type = mimetypes.guess_type(local)[0] or "application/pdf"
        try:
            s3.upload_file(local, bucket, key, ExtraArgs={"ContentType": content_type})
            with lock:
                done[0] += 1
                if done[0] % 100 == 0 or done[0] == total:
                    print("  %d/%d uploaded" % (done[0], total), flush=True)
        except Exception as exc:  # noqa: BLE001
            with lock:
                failed.append((key, str(exc)[:160]))

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        list(pool.map(put, todo))

    print("DONE: uploaded %d, failed %d" % (done[0], len(failed)), flush=True)
    if failed:
        for key, err in failed[:20]:
            print("  FAIL %s  %s" % (key, err))
        sys.exit("Some uploads failed. Re-run to retry -- it is resumable.")


if __name__ == "__main__":
    main()
