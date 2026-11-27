# -*- coding: utf-8 -*-
"""Compose one original 'Practice Paper' per Class 1-9 book from that book's
already-authored question data (the <key>_extra DATA: pick / blanks / ask),
as an exam-style PDF (questions + answer key). Places it into
Assets/CBSE Question Papers/<class>/<book>/ and the books_online mirror so the
Previous Year Papers card shows it for Classes 1-9 (no official CBSE papers
exist below Class 10). Run from tools/solutions."""
import os, re, sys, glob, json, importlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import solution_kit as kit
import sheet_extra as se
import bundle_into_app as bi

ASSETS = os.path.join(REPO, "StudySphere_test_build", "Assets", "CBSE Question Papers")
BONLINE = os.path.join(REPO, "books_online", "CBSE Question Papers")

def class_num_of(cf):
    m = re.match(r"Class (\d+)", cf); return int(m.group(1)) if m else None

def lang_of(key):
    try:
        src = open(os.path.join(HERE, key + "_extra.py"), encoding="utf-8").read()
        m = re.search(r"sheets\([^)]*,\s*DATA\s*,\s*[\"'](\w\w)[\"']", src)
        if m: return m.group(1)
        return "hi" if re.search(r"[ऀ-ॿ]", src[:400]) else "en"
    except Exception:
        return "en"

def compose(DATA, lang):
    t = se.TEXT.get(lang, se.TEXT["en"])
    qa = []
    for ch in sorted(k for k in DATA if isinstance(k, int)):
        d = DATA[ch]
        if not isinstance(d, dict):
            continue
        for q, right in (d.get("pick") or [])[:2]:
            qa.append((q.rstrip(" .।").replace(" / ", " %s " % t["orword"]) + "?", "<b>%s</b>" % right))
        for e in (d.get("blanks") or [])[:1]:
            try:
                _emoji, text, word = e
                qa.append((text % '<span class="blank"></span>', "<b>%s</b>" % word))
            except Exception:
                pass
        for q, a in (d.get("ask") or [])[:1]:
            qa.append((q, a))
    qa = qa[:30]
    if len(qa) < 6:
        return None
    sec_q = se._ask_only(qa)
    sec_a = '<div class="partbar">%s <small>%s</small></div>%s' % (t["part_a"], t["part_a_hint"], se._qa_rows(qa))
    return [kit.card(1, t["practice"], t["whole"], sec_q),
            kit.card(2, t["answer"], t["whole"], sec_a)], len(qa)

def place(src, class_folder, subject_title):
    for base in (ASSETS, BONLINE):
        dstdir = os.path.join(base, class_folder, subject_title)
        os.makedirs(dstdir, exist_ok=True)
        shutil.copyfile(src, os.path.join(dstdir, "Practice Paper.pdf"))

def main():
    filesets = bi.book_filesets()
    books = bi.discover()
    tmp = os.path.join(REPO, "StudySphere_test_build", "Assets", "_pp_tmp.pdf")
    made = skipped = 0
    for key, info in sorted(books.items()):
        sols = info.get("solutions") or []
        if not sols:
            skipped += 1; continue
        try:
            solmod = importlib.import_module(sols[0])
            files = [ch["file"] for ch in solmod.CHAPTERS]
        except Exception:
            skipped += 1; continue
        folder = bi.resolve_folder(filesets, files)
        if not folder:
            skipped += 1; continue
        cf, st = folder
        cn = class_num_of(cf)
        if cn is None or cn < 1 or cn > 9:
            continue  # Class 10+ use real papers
        try:
            extra = importlib.import_module(key + "_extra")
            DATA = getattr(extra, "DATA", None)
        except Exception:
            DATA = None
        if not isinstance(DATA, dict):
            skipped += 1; continue
        lang = lang_of(key)
        composed = compose(DATA, lang)
        if not composed:
            skipped += 1; continue
        sections, nq = composed
        subject = st.split(" - ", 1)[0]
        book_title = st.split(" - ", 1)[1] if " - " in st else st
        class_line = "Class %d &middot; %s" % (cn, subject)
        ok = kit.build(tmp, 1, "Practice Paper", class_line, book_title, sections, label="Practice Paper")
        if not ok:
            ok = kit.build(tmp, 1, "Practice Paper", class_line, book_title, sections, label="Practice Paper")
        if ok and os.path.isfile(tmp):
            place(tmp, cf, st)
            made += 1
            print("ok  %-10s %-44s %2d Qs" % (cf, st[:44], nq))
        else:
            skipped += 1; print("FAIL build", key)
    if os.path.isfile(tmp):
        os.remove(tmp)
    print("\nPRACTICE PAPERS: made=%d skipped=%d" % (made, skipped))

if __name__ == "__main__":
    main()
