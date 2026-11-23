"""Place split chapter PDFs into the book library and rewrite each book.json.

For the four NCERT books that ship as unit PDFs (Poorvi 6/7/8 English and
Khel Praveen 9 PE), we replace the unit chapters with the per-chapter PDFs
produced by split_book.py. Each chapter's `source` is set to its GitHub
release download URL (same scheme as tools/github_upload.py), so the app
downloads the hosted split file. The Front Matter entry is kept as-is.
"""
import hashlib, json, os, re, shutil, sys
import pymupdf

REPO = "chetandivu1234-byte/studysphere-books"
LIB = sys.argv[1] if len(sys.argv) > 1 else "books_online"

BOOKS = [
    ("split_c6_english", "Class 6.10", "English - Poorvi", 6),
    ("split_c7_english", "Class 7.4", "English - Poorvi", 7),
    ("split_c8_english", "Class 8.5", "English - Poorvi", 8),
    ("split_c9_pe", "Class 9.1", "Physical Education and Well Being - Khel Praveen", 9),
]
SCRATCH = r"C:\Users\Admin\AppData\Local\Temp\claude\43a14fb002b71804\ef039b3f-b7ad-41cf-958a-9d794b7a5765\scratchpad"


def url_for(relative):
    tag = "books-class-%s" % re.search(r"(\d+)", relative.split("/")[1]).group(1)
    asset = hashlib.sha1(relative.encode("utf-8")).hexdigest()[:20] + ".pdf"
    return "https://github.com/%s/releases/download/%s/%s" % (REPO, tag, asset)


def safe(t):
    return re.sub(r'[\\/:*?"<>|]', "", t).strip()


for split_dir, class_folder, book_name, cls in BOOKS:
    libdir = os.path.join(LIB, "Books", class_folder, book_name)
    bj_path = os.path.join(libdir, "book.json")
    bj = json.load(open(bj_path, encoding="utf-8"))
    # keep the Front Matter chapter (first one whose title mentions Front Matter)
    front = [c for c in bj["chapters"] if "front" in c.get("title", "").lower()]
    # remove old unit PDFs from the folder
    for name in os.listdir(libdir):
        if name.lower().endswith(".pdf") and not name.startswith("00 "):
            os.remove(os.path.join(libdir, name))
    manifest = json.load(open(os.path.join(SCRATCH, split_dir, "manifest.json"), encoding="utf-8"))
    chapters = list(front)
    n = 0
    for m in manifest:
        n += 1
        title = m["title"]                     # "1. A Bottle of Dew"
        fname = "%02d - %s.pdf" % (n, safe(title.split(". ", 1)[-1]))
        src = os.path.join(SCRATCH, split_dir, m["file"])
        dst = os.path.join(libdir, fname)
        shutil.copyfile(src, dst)
        doc = pymupdf.open(dst)
        rel = "Books/%s/%s/%s" % (class_folder, book_name, fname)
        chapters.append({
            "file": fname,
            "title": title,
            "pages": doc.page_count,
            "size_mb": round(os.path.getsize(dst) / 1048576, 2),
            "source": url_for(rel),
        })
    bj["chapters"] = chapters
    json.dump(bj, open(bj_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%s: %d chapters (+%d front)" % (book_name + " C" + str(cls), n, len(front)))
print("done")
