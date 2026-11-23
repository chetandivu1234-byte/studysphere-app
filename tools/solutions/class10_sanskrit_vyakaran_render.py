# -*- coding: utf-8 -*-
"""Scratchpad helper: render downloaded Vyakaranavithi chapter PDFs to PNGs
and dump text, so the real pages can be read. Not part of the deliverable."""
import os
import sys
import pymupdf

WORK = sys.argv[1]
ch = sys.argv[2]
path = os.path.join(WORK, "ch%s.pdf" % ch)
outdir = os.path.join(WORK, "png", ch)
os.makedirs(outdir, exist_ok=True)
d = pymupdf.open(path)
print("chapter %s : %d pages" % (ch, d.page_count))
for i, p in enumerate(d):
    p.get_pixmap(matrix=pymupdf.Matrix(2.2, 2.2)).save(os.path.join(outdir, "p%02d.png" % (i + 1)))
# also dump text
with open(os.path.join(WORK, "txt_%s.txt" % ch), "w", encoding="utf-8") as fh:
    for i, p in enumerate(d):
        fh.write("\n===== page %d =====\n" % (i + 1))
        fh.write(p.get_text())
print("done")
