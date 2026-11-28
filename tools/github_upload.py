"""Upload the StudySphere book library to GitHub releases.

Usage:
  python github_upload.py <library folder> <owner/repo> [--plan-only]

  library folder  contains "Books" and "CBSE Solutions" (the compressed copy)
  owner/repo      the GitHub repository, for example  yourname/studysphere-books

GitHub release files have flat, plain names and at most 1000 files per
release, so:
  * every class gets its own release (books-class-1, solutions-class-1, ...);
  * every PDF is uploaded under a short code name (its real name stays in the
    app's catalog, so Hindi and long names are no problem).

It writes <library folder>/download_links.json, mapping each PDF's path inside
the library to its download address. tools/build_online_catalog.py reads that
file. Safe to stop and run again: files already on GitHub are skipped.

Needs GitHub's "gh" tool, signed in (gh auth login).
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
FOLDERS = {"Books": "books", "CBSE Solutions": "solutions",
           "CBSE Summaries": "summaries", "CBSE Question Bank": "questions",
           "CBSE Question Papers": "papers"}
BATCH = 20


def run(args, check=True):
    result = subprocess.run([GH] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode != 0:
        raise RuntimeError("gh %s failed: %s" % (" ".join(args[:3]), result.stderr.strip()[:400]))
    return result


def plan(library):
    """{tag: [(relative path, asset name)]} for every PDF in the library."""
    releases = {}
    for folder, prefix in FOLDERS.items():
        for root, _dirs, names in os.walk(os.path.join(library, folder)):
            for name in sorted(names):
                if not name.lower().endswith(".pdf"):
                    continue
                relative = os.path.relpath(os.path.join(root, name), library).replace(os.sep, "/")
                class_folder = relative.split("/")[1]                      # "Class 11.14"
                match = re.search(r"(\d+)", class_folder)
                tag = "%s-class-%s" % (prefix, match.group(1) if match else "other")
                asset = hashlib.sha1(relative.encode("utf-8")).hexdigest()[:20] + ".pdf"
                releases.setdefault(tag, []).append((relative, asset))
    return releases


# GitHub allows at most 1000 assets per release; leave headroom so a release
# never silently truncates. When a class's files (or leftover assets from an
# earlier rename) would exceed this, spill into <tag>b, <tag>c, ...
RELEASE_CAP = 950


def _subtag(base, i):
    return base if i == 0 else base + chr(ord("a") + i)   # papers-class-10, -10b, -10c


def _release_assets(tag, repo):
    """{asset name: size} for an existing release, or None if it does not exist."""
    view = run(["release", "view", tag, "--repo", repo, "--json", "assets"], check=False)
    if view.returncode != 0:
        return None
    return {a["name"]: a.get("size", 0) for a in json.loads(view.stdout).get("assets", [])}


def _url(repo, tag, asset):
    return "https://github.com/%s/releases/download/%s/%s" % (repo, tag, asset)


def _mirror_to_r2(library):
    """Keep the Cloudflare R2 fallback mirror in sync with what we just put on
    GitHub. Runs only when R2 is configured (env var R2_BUCKET set); otherwise a
    no-op. Best-effort: a failure here warns but never fails the GitHub upload,
    since GitHub remains the primary host.
    """
    if not os.environ.get("R2_BUCKET"):
        return
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r2_mirror", "r2_sync.py")
    if not os.path.isfile(script):
        print("R2 mirror: %s not found, skipping." % script, flush=True)
        return
    print("R2 mirror: syncing the library to Cloudflare R2 ...", flush=True)
    result = subprocess.run([sys.executable, script, "--library", library])
    if result.returncode == 0:
        print("R2 mirror: done.", flush=True)
    else:
        print("R2 mirror: FAILED (exit %d). GitHub upload is fine; re-run "
              "tools/r2_mirror/r2_sync.py to retry (it is resumable)." % result.returncode, flush=True)


def main():
    library, repo = os.path.abspath(sys.argv[1]), sys.argv[2]
    releases = plan(library)
    total = sum(len(files) for files in releases.values())
    plan_only = "--plan-only" in sys.argv
    links = {}
    staging = tempfile.mkdtemp(prefix="studysphere_upload_", dir=os.path.dirname(library))
    done = 0
    try:
        for base in sorted(releases):
            files = releases[base]                       # [(relative, asset)]
            # Learn where assets already live (across base, baseb, basec, ...) so
            # an asset that is already uploaded (correct size) is never re-sent,
            # and so a full release pushes its overflow to the next sub-release.
            placed, counts = {}, {}
            i = 0
            while True:
                sub = _subtag(base, i)
                existing = _release_assets(sub, repo)
                if existing is None:
                    break
                counts[sub] = len(existing)
                for relative, asset in files:
                    source = os.path.join(library, *relative.split("/"))
                    if existing.get(asset) == os.path.getsize(source):
                        placed[asset] = sub
                i += 1

            def _room_sub(cur):
                """The lowest sub-release index that still has room, creating it if needed."""
                while True:
                    sub = _subtag(base, cur)
                    if sub not in counts:
                        if not plan_only:
                            run(["release", "create", sub, "--repo", repo, "--title", sub,
                                 "--notes", "StudySphere library files."])
                        counts[sub] = 0
                    if counts[sub] < RELEASE_CAP:
                        return cur, sub
                    cur += 1

            todo_by_sub, cur_i = {}, 0
            for relative, asset in files:
                if asset in placed:                      # already on GitHub, correct size
                    links[relative] = _url(repo, placed[asset], asset)
                    done += 1
                    continue
                cur_i, sub = _room_sub(cur_i)
                counts[sub] += 1
                links[relative] = _url(repo, sub, asset)
                todo_by_sub.setdefault(sub, []).append((relative, asset))

            if plan_only:
                continue
            for sub, items in todo_by_sub.items():
                todo = []
                for relative, asset in items:
                    source = os.path.join(library, *relative.split("/"))
                    link = os.path.join(staging, asset)
                    if os.path.exists(link):
                        os.remove(link)
                    try:
                        os.link(source, link)            # no extra disk space
                    except OSError:
                        shutil.copyfile(source, link)
                    todo.append(link)
                for start in range(0, len(todo), BATCH):
                    batch = todo[start:start + BATCH]
                    for attempt in range(8):
                        result = run(["release", "upload", sub, "--repo", repo, "--clobber"] + batch, check=False)
                        if result.returncode == 0:
                            break
                        print("  retry %s: %s" % (sub, result.stderr.strip()[:200]), flush=True)
                        time.sleep(600 if "rate limit" in result.stderr.lower() else 20)
                    else:
                        raise RuntimeError("upload failed for " + sub)
                    for link in batch:
                        os.remove(link)
                    done += len(batch)
                    print("%d/%d uploaded (%s)" % (done, total, sub), flush=True)
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    with open(os.path.join(library, "download_links.json"), "w", encoding="utf-8") as handle:
        json.dump(links, handle, ensure_ascii=False, indent=0)
    print("DONE: %d files on GitHub" % done, flush=True)
    if not plan_only:
        _mirror_to_r2(library)


if __name__ == "__main__":
    main()
