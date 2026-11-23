"""Bundle built study-card modules into the app's Assets folders.

For every book that has a <key>_summary module, build its three cards into:
  StudySphere_test_build/Assets/CBSE Solutions/<Class N.x>/<Subject - Title>/
  StudySphere_test_build/Assets/CBSE Summaries/<Class N.x>/<Subject - Title>/
  StudySphere_test_build/Assets/CBSE Question Bank/<Class N.x>/<Subject - Title>/
so discover_solution_books() in app.py picks them up on next launch.

The target folder is derived automatically: a chapter's output `file` is looked
up in books_online/Books/*/book.json (which mirrors Assets/Books), giving the
exact "Class N.x / Subject - Title" folder.

Usage (run from tools/solutions):
  python -I bundle_into_app.py --dry-run          # show the plan, build nothing
  python -I bundle_into_app.py                     # build & copy everything (serial)
  python -I bundle_into_app.py class2_maths_en     # only these book keys
"""
import glob
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
BOOKS = os.path.join(REPO, "books_online", "Books")
ASSETS = os.path.join(REPO, "StudySphere_test_build", "Assets")
KIND_FOLDER = {"solution": "CBSE Solutions", "summary": "CBSE Summaries", "qbank": "CBSE Question Bank"}
sys.path.insert(0, HERE)
import solution_kit as kit  # noqa: E402


def file_index():
    idx = {}
    for bj in glob.glob(os.path.join(BOOKS, "Class *", "*", "book.json")):
        folder = os.path.relpath(os.path.dirname(bj), BOOKS).replace("\\", "/")
        class_folder, _, subject_title = folder.partition("/")
        try:
            d = json.load(open(bj, encoding="utf-8"))
        except Exception:
            continue
        for ch in d.get("chapters", []):
            idx[ch["file"]] = (class_folder, subject_title)
    return idx


def book_filesets():
    """Every book's (class_folder, subject_title, set-of-chapter-files)."""
    out = []
    for bj in glob.glob(os.path.join(BOOKS, "Class *", "*", "book.json")):
        folder = os.path.relpath(os.path.dirname(bj), BOOKS).replace("\\", "/")
        class_folder, _, subject_title = folder.partition("/")
        try:
            d = json.load(open(bj, encoding="utf-8"))
        except Exception:
            continue
        out.append((class_folder, subject_title, set(ch["file"] for ch in d.get("chapters", []))))
    return out


def resolve_folder(filesets, chapter_files):
    """The book folder whose chapter-file set best matches this module's whole
    set. Matching on the FULL set (not one filename) stops a generic name like
    '01 - Introduction.pdf' from mapping a book into the wrong class/subject."""
    want = set(chapter_files)
    best, best_n = None, 0
    for class_folder, subject_title, files in filesets:
        n = len(want & files)
        if n > best_n:
            best, best_n = (class_folder, subject_title), n
    return best


def _is_solution_module(name):
    if name.endswith(("_extra", "_summary", "_qbank")):
        return False
    try:
        return hasattr(importlib.import_module(name), "CHAPTERS")
    except Exception:
        return False


def discover():
    all_mods = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "*.py")))
    books = {}
    for name in all_mods:
        if not name.endswith("_summary"):
            continue
        key = name[:-len("_summary")]
        sols = []
        if key in all_mods and _is_solution_module(key):
            sols = [key]
        else:
            sols = [m for m in all_mods
                    if m.startswith(key + "_") and not m.endswith(("_extra", "_summary", "_qbank"))
                    and _is_solution_module(m)]
        books[key] = {"summary": name, "qbank": key + "_qbank", "solutions": sols}
    return books


def build_module(module_name, out_dir, class_line):
    book = importlib.import_module(module_name)
    label = getattr(book, "LABEL", "Textbook Solutions")
    os.makedirs(out_dir, exist_ok=True)
    ok = fail = 0
    for ch in book.CHAPTERS:
        target = os.path.join(out_dir, ch["file"])
        built = kit.build(target, ch["number"], ch["title"], class_line, ch["unit"], ch["build"](), label=label)
        if not built:  # one retry is enough now that each render gets a fresh profile
            built = kit.build(target, ch["number"], ch["title"], class_line, ch["unit"], ch["build"](), label=label)
        ok, fail = (ok + 1, fail) if built else (ok, fail + 1)
    return ok, fail


def target_dir(kind, class_num, class_folder, subject_title):
    """Reuse an existing Assets folder for this (class, subject-title) if one is
    already there (so Class 1's old cards are overwritten in place rather than
    duplicated under a different .x); otherwise use the books_online folder."""
    root = os.path.join(ASSETS, KIND_FOLDER[kind])
    existing = glob.glob(os.path.join(root, "Class %s.*" % class_num, subject_title))
    if len(existing) == 1:
        return existing[0]
    return os.path.join(root, class_folder, subject_title)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    filesets = book_filesets()
    books = discover()
    keys = args or sorted(books)
    print("%-22s %-10s %s" % ("BOOK KEY", "CHAPTERS", "-> ASSETS FOLDER  [solutions modules]"))
    total_ok = total_fail = 0
    for key in keys:
        rec = books.get(key)
        if not rec:
            print("%-22s  (no _summary module found)" % key)
            continue
        summ = importlib.import_module(rec["summary"])
        n = len(summ.CHAPTERS)
        loc = resolve_folder(filesets, [c["file"] for c in summ.CHAPTERS])
        if not loc:
            print("%-22s %-10d  !! no book.json folder for %r" % (key, n, summ.CHAPTERS[0]["file"]))
            continue
        class_folder, subject_title = loc
        class_num = class_folder.split(".")[0].replace("Class ", "").strip()
        subject = subject_title.split(" - ", 1)[0]
        class_line = "Class %s &middot; %s" % (class_num, subject)
        print("%-22s %-10d -> %s/%s   sols=%s" % (key, n, class_folder, subject_title, rec["solutions"]))
        if dry:
            continue
        jobs = [("summary", rec["summary"]), ("qbank", rec["qbank"])] + [("solution", s) for s in rec["solutions"]]
        for kind, mod in jobs:
            out_dir = target_dir(kind, class_num, class_folder, subject_title)
            ok, fail = build_module(mod, out_dir, class_line)
            total_ok += ok
            total_fail += fail
            print("    %-9s %-28s %d ok, %d failed  -> %s" % (kind, mod, ok, fail, out_dir))
    if not dry:
        print("\nTOTAL: %d ok, %d failed" % (total_ok, total_fail))


if __name__ == "__main__":
    main()
