"""Build the illustrated solution PDFs for Class 1 English (Mridang).

Usage:  python make_class1_english.py <output folder> [chapter numbers...]
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solution_kit as kit

out_dir = os.path.abspath(sys.argv[1])
only = {int(n) for n in sys.argv[2:]}
chapters = []
for name in ("class1_english_a", "class1_english_b", "class1_english_c"):
    try:
        chapters += importlib.import_module(name).CHAPTERS
    except ModuleNotFoundError:
        pass

for chapter in chapters:
    if only and chapter["number"] not in only:
        continue
    sections = chapter["build"]()
    target = os.path.join(out_dir, chapter["file"])
    ok = kit.build(target, chapter["number"], chapter["title"], "Class 1 &middot; English", chapter["unit"], sections)
    print("%s  %d activities  %s" % ("ok " if ok else "FAILED", len(sections), chapter["file"]), flush=True)
