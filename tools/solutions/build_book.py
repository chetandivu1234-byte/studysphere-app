"""Build the solution PDFs of one book.

Usage:  python build_book.py <module name> <output folder> "<class line>" [chapter numbers...]

  module name   a file in this folder that defines CHAPTERS, for example class2_english
  class line    shown on the cover, for example  "Class 2 &middot; English"

Each entry of CHAPTERS is a dict: number, file (PDF name), title, unit (cover line), build (a function
returning the list of cards).
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solution_kit as kit

module, out_dir, class_line = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
only = {int(n) for n in sys.argv[4:]}
book = importlib.import_module(module)
label = getattr(book, "LABEL", "Textbook Solutions")
for chapter in book.CHAPTERS:
    if only and chapter["number"] not in only:
        continue
    sections = chapter["build"]()
    target = os.path.join(out_dir, chapter["file"])
    ok = kit.build(target, chapter["number"], chapter["title"], class_line, chapter["unit"], sections, label=label)
    print("%s  %d activities  %s" % ("ok " if ok else "FAILED", len(sections), chapter["file"]), flush=True)
