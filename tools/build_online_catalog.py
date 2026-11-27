"""Build the online book catalog for StudySphere.

Usage:
  python build_online_catalog.py <project folder> <library folder> <base url>

  project folder  the app's folder (contains app.py and Assets)
  library folder  the hosted copy of the books: contains "Books" and
                  "CBSE Solutions" exactly as they are uploaded
  base url        public address of the storage bucket, for example
                  https://pub-xxxxxxxx.r2.dev

What it does:
  1. Corrects the sizes in each book.json to the real (compressed) file sizes.
  2. Lets the app's own code scan the library, so the catalog lists exactly
     the books, chapter names and details the app would show.
  3. Writes <project>/Assets/library_catalog.json, where every chapter has a
     download address instead of a file inside the app.
  4. Copies a small version of every book cover into <project>/Assets/Books,
     so the app can show the covers without downloading anything.
"""
import hashlib
import json
import os
import shutil
import sys
import tempfile
import urllib.parse

project, library, base_url = (os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]),
                              sys.argv[3].rstrip("/") + "/")
LIBRARY_FOLDERS = ("Books", "CBSE Solutions", "CBSE Summaries", "CBSE Question Bank", "CBSE Question Papers")
COVER_WIDTH = 270


def fix_manifests():
    """book.json carries each chapter's size; make it match the hosted files."""
    changed = 0
    for root, _dirs, names in os.walk(os.path.join(library, "Books")):
        if "book.json" not in names:
            continue
        path = os.path.join(root, "book.json")
        try:
            with open(path, encoding="utf-8") as handle:
                manifest = json.load(handle)
        except (OSError, ValueError):
            continue
        dirty = False
        for chapter in manifest.get("chapters", []):
            target = os.path.join(root, chapter.get("file", ""))
            if os.path.isfile(target):
                size = round(os.path.getsize(target) / 1048576, 2)
                if chapter.get("size_mb") != size:
                    chapter["size_mb"] = size
                    dirty = True
        if dirty:
            with open(path, "w", encoding="utf-8") as handle:
                json.dump(manifest, handle, ensure_ascii=False, indent=1)
            changed += 1
    print("book.json files updated:", changed)


def scan_with_app():
    """Import the app from a scratch folder whose Assets point at the library."""
    import _winapi
    scratch = tempfile.mkdtemp(prefix="studysphere_catalog_")
    shutil.copyfile(os.path.join(project, "app.py"), os.path.join(scratch, "app.py"))
    assets = os.path.join(scratch, "Assets")
    os.makedirs(assets)
    for name in os.listdir(os.path.join(project, "Assets")):
        source = os.path.join(project, "Assets", name)
        if name in LIBRARY_FOLDERS or name == "library_catalog.json":
            continue
        if os.path.isdir(source):
            _winapi.CreateJunction(source, os.path.join(assets, name))
        else:
            shutil.copyfile(source, os.path.join(assets, name))
    for name in LIBRARY_FOLDERS:
        source = os.path.join(library, name)
        if os.path.isdir(source):
            _winapi.CreateJunction(source, os.path.join(assets, name))
    os.environ["KIVY_NO_ARGS"] = "1"
    os.environ["KIVY_NO_CONSOLELOG"] = "1"
    sys.path.insert(0, scratch)
    import app
    return app, scratch


def main():
    fix_manifests()
    app, scratch = scan_with_app()
    root = app.APP_FOLDER
    library_assets = os.path.join(root, "Assets")
    covers = set()

    def portable(value):
        """Paths inside the app folder become '<APP>/...' so they work on any device."""
        if isinstance(value, str):
            if value.startswith(root + os.sep):
                relative = os.path.relpath(value, root).replace(os.sep, "/")
                if relative.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                    covers.add(relative)
                return "<APP>/" + relative
            return value
        if isinstance(value, (list, tuple)):
            return [portable(item) for item in value]
        if isinstance(value, dict):
            return {key: portable(item) for key, item in value.items()}
        return value

    # A host without folders (GitHub releases) gives every file its own
    # address: tools/github_upload.py lists them in download_links.json.
    address_book = {}
    try:
        with open(os.path.join(library, "download_links.json"), encoding="utf-8") as handle:
            address_book = json.load(handle)
        print("using download_links.json (%d addresses)" % len(address_book))
    except (OSError, ValueError):
        pass

    def fingerprints(files, addresses):
        """sha256 of every hosted chapter, so the app can refuse a changed file."""
        result = {}
        for title, path in files or []:
            if title not in addresses:
                continue
            digest = hashlib.sha256()
            with open(path, "rb") as handle:
                for block in iter(lambda: handle.read(1 << 20), b""):
                    digest.update(block)
            result[title] = digest.hexdigest()
        return result

    def links(files):
        result = {}
        for title, path in files or []:
            relative = os.path.relpath(path, library_assets).replace(os.sep, "/")
            if not os.path.isfile(path) or relative.startswith(".."):
                continue
            if address_book:
                if relative in address_book:
                    result[title] = address_book[relative]
            else:
                result[title] = base_url + urllib.parse.quote(relative)
        return result

    def official_sources(files):
        """Textbook chapters are downloaded straight from NCERT's own website,
        the official free source, using the 'source' URL in each book.json.
        No fingerprint: NCERT reprints change the file, and it is the
        authoritative copy, so the app just trusts the official address."""
        result = {}
        folders = {}
        for title, path in files or []:
            folder = os.path.dirname(path)
            manifest = folders.get(folder)
            if manifest is None:
                manifest = {}
                try:
                    with open(os.path.join(folder, "book.json"), encoding="utf-8") as handle:
                        for chapter in json.load(handle).get("chapters", []):
                            manifest[chapter.get("file", "")] = chapter
                except (OSError, ValueError):
                    pass
                folders[folder] = manifest
            source = (manifest.get(os.path.basename(path), {}) or {}).get("source", "")
            if isinstance(source, str) and source.startswith("https://"):
                result[title] = source
        return result

    classes, chapters, books_online = [], 0, 0
    for key, subjects in app.BOOKS_BY_CLASS.items():
        entry = {"class": key, "subjects": list(app.CBSE_DATA.get(key, [])), "books": {}}
        for subject, books in subjects.items():
            out = []
            for book in books:
                item = portable(book)
                # Textbooks: download from NCERT's official website. Fall back to
                # the hosted copy only for a book that has no official source.
                downloads = official_sources(book.get("chapter_files"))
                official = bool(downloads)
                if not downloads:
                    downloads = links(book.get("chapter_files"))
                if downloads:
                    item["chapter_downloads"] = downloads
                    if not official:
                        item["chapter_sha256"] = fingerprints(book.get("chapter_files"), downloads)
                    chapters += len(downloads)
                    books_online += 1
                solutions = links(book.get("solution_files"))
                if solutions:
                    item["solution_downloads"] = solutions
                    # No fingerprint: solutions are regenerated often and are
                    # served over https from our own repository. The app still
                    # checks the host and that the file is a real PDF. This
                    # matches how official NCERT textbooks are handled and avoids
                    # a hash drifting out of date and blocking a valid download.
                    chapters += len(solutions)
                for prefix in ("summary", "question", "paper"):
                    extra = links(book.get(prefix + "_files"))
                    if extra:
                        item[prefix + "_downloads"] = extra
                        chapters += len(extra)
                if not downloads and not solutions:
                    print("skipped (no files):", key, subject, book.get("title"))
                    continue
                out.append(item)
            entry["books"][subject] = out
        classes.append(entry)

    catalog = {"version": 1, "base_url": base_url, "classes": classes}
    target = os.path.join(project, "Assets", "library_catalog.json")
    with open(target, "w", encoding="utf-8") as handle:
        json.dump(catalog, handle, ensure_ascii=False, separators=(",", ":"))
    print("catalog: %d books with downloads, %d chapter files, %.0f KB -> %s" % (
        books_online, chapters, os.path.getsize(target) / 1024, target))

    from PIL import Image
    copied = 0
    for relative in sorted(covers):
        source = os.path.join(root, *relative.split("/"))
        destination = os.path.join(project, *relative.split("/"))
        if not os.path.isfile(source) or not relative.startswith(("Assets/Books/", "Assets/CBSE Solutions/")):
            continue
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        try:
            image = Image.open(source)
            if image.width > COVER_WIDTH:
                image = image.resize((COVER_WIDTH, round(image.height * COVER_WIDTH / image.width)),
                                     Image.LANCZOS)
            if destination.lower().endswith((".jpg", ".jpeg")):
                image.convert("RGB").save(destination, quality=68)
            else:
                image.save(destination)
        except Exception:
            shutil.copyfile(source, destination)
        copied += 1
    print("covers written into the project:", copied)
    # remove the links first, so deleting the scratch folder can never touch the real files
    scratch_assets = os.path.join(scratch, "Assets")
    for name in os.listdir(scratch_assets):
        path = os.path.join(scratch_assets, name)
        if os.path.isjunction(path):
            os.rmdir(path)
    shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    main()
