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


def main():
    library, repo = os.path.abspath(sys.argv[1]), sys.argv[2]
    releases = plan(library)
    total = sum(len(files) for files in releases.values())
    links = {}
    for tag, files in releases.items():
        if len(files) > 1000:
            sys.exit("%s has %d files; GitHub allows 1000 per release" % (tag, len(files)))
        for relative, asset in files:
            links[relative] = "https://github.com/%s/releases/download/%s/%s" % (repo, tag, asset)
    with open(os.path.join(library, "download_links.json"), "w", encoding="utf-8") as handle:
        json.dump(links, handle, ensure_ascii=False, indent=0)
    print("planned %d files in %d releases" % (total, len(releases)), flush=True)
    if "--plan-only" in sys.argv:
        return

    staging = tempfile.mkdtemp(prefix="studysphere_upload_", dir=os.path.dirname(library))
    done = 0
    try:
        for tag in sorted(releases):
            files = releases[tag]
            view = run(["release", "view", tag, "--repo", repo, "--json", "assets"], check=False)
            if view.returncode != 0:
                run(["release", "create", tag, "--repo", repo, "--title", tag,
                     "--notes", "StudySphere library files."])
                existing = {}
            else:
                existing = {a["name"]: a.get("size", 0) for a in json.loads(view.stdout).get("assets", [])}
            todo = []
            for relative, asset in files:
                source = os.path.join(library, *relative.split("/"))
                if existing.get(asset) == os.path.getsize(source):
                    done += 1
                    continue
                link = os.path.join(staging, asset)
                if os.path.exists(link):
                    os.remove(link)
                try:
                    os.link(source, link)              # no extra disk space
                except OSError:
                    shutil.copyfile(source, link)
                todo.append(link)
            for start in range(0, len(todo), BATCH):
                batch = todo[start:start + BATCH]
                for attempt in range(8):
                    result = run(["release", "upload", tag, "--repo", repo, "--clobber"] + batch, check=False)
                    if result.returncode == 0:
                        break
                    print("  retry %s: %s" % (tag, result.stderr.strip()[:200]), flush=True)
                    # GitHub allows a set number of requests per hour: wait it out
                    time.sleep(600 if "rate limit" in result.stderr.lower() else 20)
                else:
                    raise RuntimeError("upload failed for " + tag)
                for link in batch:
                    os.remove(link)
                done += len(batch)
                print("%d/%d uploaded (%s)" % (done, total, tag), flush=True)
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    print("DONE: %d files on GitHub" % done, flush=True)


if __name__ == "__main__":
    main()
