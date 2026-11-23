# -*- coding: utf-8 -*-
"""Re-render ONLY the Question Bank cards into their Assets folders, for the
class numbers passed as args (e.g. `python -X utf8 rebuild_qbanks.py 1 2 3`).
Used after a shared-style change to .partbar so the Question Bank section bar
matches the Solutions/Summary theme. Solutions and Summaries are untouched.
"""
import importlib
import sys

import bundle_into_app as B


def main():
    want = set(int(a) for a in sys.argv[1:] if a.isdigit())
    idx = B.file_index()
    books = B.discover()
    total_ok = total_fail = 0
    for key in sorted(books):
        rec = books[key]
        try:
            summ = importlib.import_module(rec["summary"])
            first = summ.CHAPTERS[0]["file"]
            importlib.import_module(rec["qbank"])  # ensure the qbank imports too
        except Exception as exc:
            print("  SKIP %-24s (not ready: %s)" % (key, type(exc).__name__))
            continue
        loc = idx.get(first)
        if not loc:
            continue
        class_folder, subject_title = loc
        class_num = class_folder.split(".")[0].replace("Class ", "").strip()
        if want and int(class_num) not in want:
            continue
        subject = subject_title.split(" - ", 1)[0]
        class_line = "Class %s &middot; %s" % (class_num, subject)
        out_dir = B.target_dir("qbank", class_num, class_folder, subject_title)
        ok, fail = B.build_module(rec["qbank"], out_dir, class_line)
        total_ok += ok
        total_fail += fail
        print("  %-26s %d ok, %d failed -> %s" % (key, ok, fail, out_dir))
    print("QBANK RE-RENDER TOTAL: %d ok, %d failed" % (total_ok, total_fail))


if __name__ == "__main__":
    main()
