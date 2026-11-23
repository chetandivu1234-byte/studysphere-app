"""Make a smaller copy of the StudySphere book library for online hosting.

Usage:  python compress_books.py <Assets folder> <output folder>

Every PDF under Assets/Books and Assets/CBSE Solutions is rewritten with its
pictures reduced to about 130 dpi (still sharp when zoomed in on a phone); the
smallest of {original, tidied, picture-reduced} is kept. Covers and book.json
files are copied as they are. The folder layout stays the same.

Safe to stop and run again: files already in the output folder are skipped.
"""
import os
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

FOLDERS = ("Books", "CBSE Solutions")


def compress(job):
    source, target = job
    import pymupdf
    os.makedirs(os.path.dirname(target), exist_ok=True)
    original = os.path.getsize(source)
    best_path, best_size = source, original
    partial = target + ".part"
    for index, reduce_pictures in enumerate((False, True)):
        candidate = "%s.%d" % (partial, index)
        try:
            document = pymupdf.open(source)
            if reduce_pictures:
                document.rewrite_images(dpi_threshold=160, dpi_target=130, quality=72,
                                        lossy=True, lossless=True, bitonal=False,
                                        color=True, gray=True)
            document.save(candidate, garbage=4, deflate=True, clean=True)
            document.close()
            # keep it only if it is smaller and still opens with the same pages
            check = pymupdf.open(candidate)
            same_pages = check.page_count == pymupdf.open(source).page_count
            check.close()
            size = os.path.getsize(candidate)
            if same_pages and size < best_size:
                best_path, best_size = candidate, size
        except Exception:
            pass
    shutil.copyfile(best_path, partial)
    os.replace(partial, target)
    for index in (0, 1):
        try:
            os.remove("%s.%d" % (partial, index))
        except OSError:
            pass
    return original, best_size


def main():
    assets, output = sys.argv[1], sys.argv[2]
    jobs, copied = [], 0
    for folder in FOLDERS:
        for root, _dirs, names in os.walk(os.path.join(assets, folder)):
            for name in names:
                source = os.path.join(root, name)
                target = os.path.join(output, os.path.relpath(source, assets))
                if os.path.isfile(target):
                    continue
                if name.lower().endswith(".pdf"):
                    jobs.append((source, target))
                else:
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    shutil.copyfile(source, target)
                    copied += 1
    print("to compress: %d PDFs, copied %d other files" % (len(jobs), copied), flush=True)
    before = after = done = 0
    started = time.time()
    with ProcessPoolExecutor(max_workers=6) as pool:
        for future in as_completed([pool.submit(compress, job) for job in jobs]):
            original, size = future.result()
            before += original
            after += size
            done += 1
            if done % 100 == 0 or done == len(jobs):
                print("%d/%d  %.2f GB -> %.2f GB  (%.0f min)" % (
                    done, len(jobs), before / 1e9, after / 1e9, (time.time() - started) / 60), flush=True)
    total = 0
    for root, _dirs, names in os.walk(output):
        total += sum(os.path.getsize(os.path.join(root, name)) for name in names)
    print("DONE: output folder is %.2f GB" % (total / 1e9), flush=True)


if __name__ == "__main__":
    main()
