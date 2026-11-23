"""Building blocks for StudySphere's illustrated solution sheets.

A chapter is a list of cards; each card is built from the helpers below and
shows the book page, what to do, and the finished answer with pictures.

Pictures are drawn with the open-licensed OpenMoji illustration set
(CC BY-SA 4.0, https://openmoji.org) with Noto Color Emoji as a fallback, plus
a few simple shape drawings; nothing is copied from the textbook's artwork, and
songs and stories are not reproduced.
"""
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ICON = "file:///" + os.path.abspath(os.path.join(
    HERE, "..", "..", "StudySphere_test_build", "Assets", "App_Branding", "app_icon.png")).replace("\\", "/")
def _find_browser():
    """Chromium browser for headless print-to-PDF. Prefer Chrome, then Edge;
    pick the first that is actually present (Edge's binary can break after an
    OS/app restart while exiting 0, so existence of Chrome wins)."""
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c
    return candidates[0]


EDGE = _find_browser()
# Every font is open-licensed and kept in fonts/: Noto Color Emoji and Noto Sans
# Devanagari (SIL Open Font License) and Roboto (Apache 2.0). They may be freely
# redistributed inside documents and products.
FONT_DIR = "file:///" + os.path.join(HERE, "fonts").replace("\\", "/")

CSS = """
@font-face { font-family: "StudyEmoji"; src: url("FONT_DIR/OpenMoji-color.ttf"); }
@font-face { font-family: "StudyEmojiNoto"; src: url("FONT_DIR/NotoColorEmoji.ttf"); }
@font-face { font-family: "StudyText"; font-weight: 400; src: url("FONT_DIR/Roboto-Regular.ttf"); }
@font-face { font-family: "StudyText"; font-weight: 700; src: url("FONT_DIR/Roboto-Bold.ttf"); }
@font-face { font-family: "StudyHindi"; font-weight: 400; src: url("FONT_DIR/NotoSansDevanagari-Regular.ttf"); }
@font-face { font-family: "StudyHindi"; font-weight: 700; src: url("FONT_DIR/NotoSansDevanagari-Bold.ttf"); }
@page { size: A4; margin: 12mm 11mm 14mm 11mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: "StudyText", "StudyHindi", sans-serif; color: #101433; font-size: 12.5pt; }
.emoji { font-family: "StudyEmoji", "StudyEmojiNoto"; }
.emojiN { font-family: "StudyEmojiNoto", "StudyEmoji"; }
.cover { display: flex; align-items: center; gap: 14px; padding: 14px 18px; border-radius: 18px; color: #fff;
         background: linear-gradient(100deg, #14B8A6 0%, #2563EB 55%, #7C3AED 100%); }
.cover img { width: 62px; height: 62px; border-radius: 14px; }
.cover .small { font-size: 10pt; letter-spacing: .08em; text-transform: uppercase; opacity: .92; }
.cover h1 { margin: 2px 0 0; font-size: 25pt; line-height: 1.05; }
.cover .meta { margin-left: auto; text-align: right; font-size: 10.5pt; line-height: 1.5; }
.howto { display: flex; gap: 10px; margin: 10px 0 2px; }
.howto div { flex: 1; background: #EEF0FD; border-radius: 12px; padding: 8px 10px; font-size: 10.5pt; }
.howto b { color: #4F46E5; }
.card { border: 1.6px solid #D5D9EF; border-radius: 16px; margin-top: 12px; overflow: hidden; break-inside: avoid; background: #fff; }
.head { display: flex; align-items: center; gap: 10px; padding: 8px 12px; color: #fff;
        background: linear-gradient(100deg, #14B8A6 0%, #2563EB 60%, #7C3AED 100%); }
.num { width: 30px; height: 30px; border-radius: 50%; background: #fff; color: #2563EB; font-weight: 700;
       display: flex; align-items: center; justify-content: center; font-size: 13pt; flex: none; }
.head h2 { margin: 0; font-size: 14.5pt; }
.page { margin-left: auto; background: rgba(255,255,255,.22); border-radius: 20px; padding: 3px 11px; font-size: 9.5pt; white-space: nowrap; }
.body { padding: 10px 14px 13px; }
.do { display: flex; gap: 8px; align-items: flex-start; background: #FFF7E0; border-radius: 10px; padding: 7px 10px; font-size: 11.5pt; margin-bottom: 10px; }
.do .emoji { font-size: 15pt; line-height: 1; }
.tip { margin-top: 9px; font-size: 10.5pt; color: #4B5275; background: #F3F4FB; border-radius: 10px; padding: 6px 10px; }
.tip b { color: #0D9488; }
.grid { display: grid; gap: 9px; }
.pic { border: 1.6px solid #D5D9EF; border-radius: 14px; text-align: center; padding: 7px 4px 6px; background: #FAFBFF; }
.pic .emoji { font-size: 30pt; line-height: 1.15; display: block; }
.pic .w { font-weight: 700; font-size: 13pt; }
.pic .s { font-size: 9.5pt; color: #5B6285; }
.pic.sm .emoji { font-size: 22pt; } .pic.sm .w { font-size: 11pt; }
.pic.ok { border: 3.5px solid #059669; background: #ECFDF5; position: relative; }
.pic.ok::after { content: "\\2713"; position: absolute; top: -11px; right: 6px; background: #059669; color: #fff; font-size: 10pt; font-weight: 700; border-radius: 50%; width: 22px; height: 22px; line-height: 22px; }
.first { color: #E11D48; }
.row { display: flex; align-items: center; gap: 12px; border: 1.6px solid #D5D9EF; border-radius: 14px; padding: 7px 12px; margin-top: 8px; background: #FAFBFF; }
.row .emoji { font-size: 27pt; line-height: 1; width: 46px; text-align: center; flex: none; }
.row .word { width: 110px; flex: none; font-weight: 700; font-size: 14pt; color: #2563EB; }
.row .say { font-size: 13.5pt; }
.row .qn { width: 28px; height: 28px; border-radius: 50%; background: #2563EB; color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; flex: none; font-size: 11pt; }
.key { background: linear-gradient(180deg, transparent 12%, #FDE047 12%, #FDE047 88%, transparent 88%); border-radius: 5px; padding: 0 6px; font-weight: 800; }
.fill { display: inline-block; color: #BE123C; font-weight: 800; background: #FFF1F2; border: 1.6px solid #FDA4AF; border-bottom: 3.5px solid #E11D48; border-radius: 8px; padding: 0 9px; margin: 1px 2px; line-height: 1.45; }
.ring { display: inline-block; border: 3.5px solid #E11D48; border-radius: 40px; padding: 2px 20px; font-weight: 700; font-size: 20pt; }
.count { font-size: 10.5pt; color: #4B5275; margin-top: 5px; }
.bubble { border-radius: 16px; padding: 8px 12px; font-size: 13pt; }
.ask { background: #E0F2FE; border: 1.6px solid #7DD3FC; border-bottom-left-radius: 4px; }
.ans { background: #DCFCE7; border: 1.6px solid #86EFAC; border-bottom-right-radius: 4px; font-weight: 700; }
.who { font-size: 9.5pt; font-weight: 700; color: #4B5275; text-transform: uppercase; letter-spacing: .05em; }
.pair { display: grid; grid-template-columns: 54px 1fr 1fr; gap: 10px; align-items: center; margin-top: 8px; }
.pair .emoji { font-size: 30pt; text-align: center; }
.step { position: relative; }
.step .n { position: absolute; top: -9px; left: -7px; width: 26px; height: 26px; border-radius: 50%; background: #F59E0B; color: #fff;
           font-weight: 700; display: flex; align-items: center; justify-content: center; font-size: 12pt; }
.step .s { font-size: 10.5pt; color: #101433; }
.arrowrow { display: flex; align-items: stretch; gap: 4px; margin-top: 8px; }
.arrowrow .pic { flex: 1; } .arrowrow .ar { align-self: center; color: #7C3AED; font-size: 16pt; font-weight: 700; }
.lines { position: relative; height: 62px; border-radius: 12px; background: #FAFBFF; border: 1.6px solid #D5D9EF; overflow: hidden; }
.lines::before { content: ""; position: absolute; left: 0; right: 0; top: 14px; border-top: 1.5px solid #93C5FD; }
.lines::after { content: ""; position: absolute; left: 0; right: 0; top: 46px; border-top: 1.5px solid #2563EB; }
.lines i { position: absolute; left: 0; right: 0; top: 30px; border-top: 1.5px dashed #F9A8D4; }
.lines span { position: absolute; left: 0; right: 0; top: 2px; text-align: center; font-size: 32pt; line-height: 46px; letter-spacing: .18em; }
.letterhow { font-size: 9.5pt; color: #4B5275; text-align: center; margin-top: 3px; }
.odd { display: grid; grid-template-columns: 34px repeat(3, 1fr) 1.5fr; gap: 9px; align-items: center; margin-top: 9px; }
.odd .n { width: 30px; height: 30px; border-radius: 50%; background: #2563EB; color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.pic.out { border: 3.5px solid #E11D48; background: #FFF1F2; position: relative; }
.pic.out::after { content: attr(data-tag); position: absolute; top: -10px; right: 8px; background: #E11D48; color: #fff; font-size: 8.5pt; font-weight: 700; border-radius: 10px; padding: 1px 8px; }
.why { font-size: 11pt; background: #F3F4FB; border-radius: 12px; padding: 7px 10px; }
.own { border: 2px dashed #A5B4FC; border-radius: 12px; padding: 7px 10px; font-size: 11.5pt; background: #EEF2FF; margin-top: 8px; }
.own b { color: #4F46E5; }
.letterhead { background: #2563EB; border-color: #2563EB; color: #fff; font-size: 22pt; font-weight: 700; padding: 2px; }
.chip { border: 1.6px solid #D5D9EF; border-radius: 22px; text-align: center; padding: 6px 4px; font-weight: 700; font-size: 13pt; background: #FAFBFF; position: relative; }
.chip.ring { border: 3.5px solid #E11D48; background: #FFF1F2; }
.chip.ok { border: 3px solid #059669; background: #ECFDF5; }
.chip.ok::after { content: "✓"; color: #059669; margin-left: 5px; }
.qline { color: #4B5275; font-size: 11.5pt; }
.ansline { display: flex; gap: 8px; align-items: baseline; margin-top: 4px; background: #ECFDF5; border-left: 5px solid #10B981; border-radius: 8px; padding: 4px 10px; font-size: 13.5pt; }
.ansline::before { content: "✓"; color: #059669; font-weight: 800; flex: none; }
.row .say { flex: 1; }
.pickline { font-size: 14pt; line-height: 2.25; }
.opt.q { color: #101433; background: #fff; border-color: #B9C0E4; }
.blank { display: inline-block; min-width: 86px; border-bottom: 2.5px solid #101433; margin: 0 5px; height: 1.1em; vertical-align: bottom; }
.writeline { border-bottom: 2px dashed #B9C0E4; height: 24px; margin-top: 4px; }
.partbar { margin-top: 14px; padding: 9px 16px; border-radius: 14px; color: #fff; font-weight: 800; font-size: 15pt; background: linear-gradient(100deg, #14B8A6 0%, #2563EB 60%, #7C3AED 100%); }
.partbar.answers { break-before: page; background: #059669; }
.partbar small { font-weight: 400; font-size: 10.5pt; opacity: .9; margin-left: 8px; }
.pickpic { font-size: 21pt; margin-right: 8px; vertical-align: middle; }
.opt { display: inline-block; border: 1.6px solid #D5D9EF; border-radius: 22px; padding: 0 13px; margin: 0 3px; line-height: 1.55; color: #8A90AE; background: #FAFBFF; font-weight: 600; }
.opt.on { border: 3.5px solid #E11D48; background: #FFF1F2; color: #101433; font-weight: 800; }
.opt.on::after { content: " ✓"; color: #059669; }
.why { color: #4B5275; font-size: 11pt; margin-top: 1px; }
.foot { margin-top: 14px; text-align: center; font-size: 9pt; color: #6B7194; }
svg text { font-family: "StudyText", "StudyHindi", sans-serif; }
svg .e { font-family: "StudyEmoji", "StudyEmojiNoto"; }
"""

PALETTE = ["#DC2626", "#EA580C", "#0D9488", "#2563EB", "#7C3AED", "#DB2777", "#059669", "#B45309",
           "#4338CA", "#0369A1", "#B91C1C", "#65A30D"]


def E(char):
    # OpenMoji has no glyph for keycap digits (1-9 + U+20E3), so those fall back
    # to Noto Color Emoji; everything else uses the OpenMoji storybook set.
    cls = "emoji emojiN" if "⃣" in char else "emoji"
    return '<span class="%s">%s</span>' % (cls, char)


def key(text):
    return '<span class="key">%s</span>' % text


def fill(text):
    """A word or letter the child writes in a blank."""
    return '<span class="fill">%s</span>' % text


def card(number, title, page, *parts):
    return ('<section class="card"><div class="head"><div class="num">%d</div><h2>%s</h2>'
            '<div class="page">%s</div></div><div class="body">%s</div></section>'
            % (number, title, ("Book page %s" % page) if str(page)[:1].isdigit() else page, "".join(parts)))


def do(icon, text):
    # Direct-solutions style: the activity instruction (e.g. "Sing the song",
    # "Let us have fun") is left out, so each card shows only the worked answers.
    return ""


def tip(label, text):
    return '<div class="tip"><b>%s</b> %s</div>' % (label, text)


def own(text):
    """For questions where the child's own answer is the right one."""
    return '<div class="own"><b>Your own answer.</b> %s</div>' % text


def pic(emoji, word, small=True, sub="", first=False, mark="", tag="odd one out"):
    """mark: "" | "ok" (ticked) | "out" (ringed in red, with a small tag)."""
    shown = ('<span class="first">%s</span>%s' % (word[0], word[1:])) if first and word else word
    picture = emoji if emoji.startswith("<svg") else E(emoji)
    tag = ' data-tag="%s"' % tag if mark == "out" else ""
    return ('<div class="pic%s%s"%s>%s<div class="w">%s</div>%s</div>'
            % (" sm" if small else "", " " + mark if mark else "", tag, picture, shown,
               '<div class="s">%s</div>' % sub if sub else ""))


def grid(columns, items, style=""):
    return ('<div class="grid" style="grid-template-columns:repeat(%d,1fr);%s">%s</div>'
            % (columns, style, "".join(items)))


def pics(columns, entries, first=False, small=True):
    """entries: (emoji, word) or (emoji, word, sub)."""
    return grid(columns, [pic(e[0], e[1], small=small, sub=e[2] if len(e) > 2 else "", first=first)
                          for e in entries])


def rows(entries):
    """entries: (emoji, sentence) or (emoji, word, sentence)."""
    out = []
    for entry in entries:
        if len(entry) == 3:
            out.append('<div class="row">%s<div class="word">%s</div><div class="say">%s</div></div>'
                       % (E(entry[0]), entry[1], entry[2]))
        else:
            out.append('<div class="row">%s<div class="say">%s</div></div>' % (E(entry[0]), entry[1]))
    return "".join(out)


_PICK_PICS = (
    ("ball", "🔴"), ("cat", "🐈"), ("cow", "🐄"), ("man", "🧔"), ("boy", "👦"),
    ("girl", "👧"), ("bird", "🐦"), ("dog", "🐕"), ("monkey", "🐒"), ("bear", "🐻"),
    ("tree", "🌳"), ("bed", "🛏️"), ("car", "🚗"), ("house", "🏠"), ("box", "📦"),
    ("basket", "🧺"), ("flower", "🌼"), ("fish", "🐟"), ("book", "📖"), ("table", "🪑"),
    ("बंदर", "🐒"), ("भालू", "🐻"), ("बिल्ली", "🐈"), ("गाय", "🐄"), ("गेंद", "🔴"),
    ("पेड़", "🌳"), ("घर", "🏠"), ("माली", "🧑‍🌾"), ("पौधा", "🌱"), ("बीज", "🌰"),
    ("जल", "💧"), ("लड़का", "👦"), ("लड़की", "👧"), ("चिड़िया", "🐦"), ("फूल", "🌼"),
)
_PUNCT = " .,!?।"


def _pick_row(number, question, answer):
    """A 'circle the right word' question drawn the way the child does it:
    the choices as pills, the right one ringed, with a small picture.
    Returns None when the question is not of that kind."""
    lead = re.match(r'\s*<(?:b|span class="key")>(.*?)</(?:b|span)>(.*)$', answer, re.S)
    if " / " not in question or not lead:
        return None
    right, note = lead.group(1).strip(), lead.group(2)
    low = right.lower().strip(_PUNCT)
    group = re.search(r"\(([^()]* / [^()]*)\)", question)
    if group:                                     # choices in brackets at the end
        prefix, suffix = question[:group.start()].strip(), question[group.end():].strip()
        options = [o.strip() for o in group.group(1).split(" / ")]
    else:                                         # choices inside the sentence
        parts = question.split(" / ")
        head, tail = parts[0].split(" "), parts[-1].split(" ")
        n = len(low.split()) if parts[0].lower().endswith(low) else 1
        prefix, first = " ".join(head[:-n]), " ".join(head[-n:])
        n = len(low.split()) if parts[-1].lower().startswith(low) else 1
        last, suffix = " ".join(tail[:n]), " ".join(tail[n:])
        bare = last.rstrip(_PUNCT)
        last, suffix = bare, (last[len(bare):] + " " + suffix).strip()
        options = [first] + [o.strip() for o in parts[1:-1]] + [last]
    hits = [o for o in options if o.lower().strip(_PUNCT) == low] or            [o for o in options if o.lower().startswith(low)]
    if not low or len(hits) != 1:
        return None
    text = question.lower()
    # Match the picture words as WHOLE words (so "cat" does not match
    # "multipli-cat-ion"); Devanagari words are matched as substrings.
    toks = set(re.findall(r"[a-z]+", text))
    pics = "".join(list(dict.fromkeys(
        e for word, e in _PICK_PICS
        if (word in toks) or (not word.isascii() and word in text)))[:2])
    pills = " ".join('<span class="opt%s">%s</span>' % (" on" if o == hits[0] else "", o) for o in options)
    note = re.sub(r"^(?:\s|&nbsp;)+", "", note).strip()
    # Only a bracketed remark is a real explanation; anything else is the
    # tail of the answer sentence, which the ringed word already shows.
    note = note[1:-1] if note.startswith("(") and note.endswith(")") else ""
    note = note.strip(_PUNCT)
    why = '<div class="why">%s</div>' % note if len(note) > 2 else ""
    return ('<div class="row"><div class="qn">%d</div><div class="say"><div class="pickline">%s%s %s %s</div>%s</div></div>'
            % (number, '<span class="emoji pickpic">%s</span>' % pics if pics else "", prefix, pills, suffix, why))


def answers(entries):
    """Numbered question -> answer rows. entries: (question, answer).
    'Circle the right word' questions are drawn with the choices and a ring."""
    rows = []
    for i, (q, a) in enumerate(entries):
        rows.append(_pick_row(i + 1, q, a) or (
            '<div class="row"><div class="qn">%d</div><div class="say"><div class="qline">%s</div>'
            '<div class="ansline"><div>%s</div></div></div></div>' % (i + 1, q, a)))
    return "".join(rows)


def pairs(entries):
    """Ask / answer speech bubbles. entries: (emoji, question, answer)."""
    return "".join('<div class="pair">%s<div class="bubble ask"><div class="who">Ask</div>%s</div>'
                   '<div class="bubble ans"><div class="who">Answer</div>%s</div></div>' % (E(e), q, a)
                   for e, q, a in entries)


def steps(entries, arrows=True, columns=None):
    """Numbered picture steps. entries: (emoji, text)."""
    items = ['<div class="pic step"><div class="n">%d</div>%s<div class="s">%s</div></div>' % (i + 1, E(e), t)
             for i, (e, t) in enumerate(entries)]
    if arrows:
        return '<div class="arrowrow" style="margin-top:12px">%s</div>' % '<div class="ar">&rarr;</div>'.join(items)
    return grid(columns or len(items), items, "margin-top:12px")


def arrows(entries):
    return '<div class="arrowrow">%s</div>' % '<div class="ar">&rarr;</div>'.join(
        pic(e, w) for e, w in entries)


def rings(entries):
    """Words to circle. entries: (word, note)."""
    colors = ["#E11D48", "#2563EB", "#059669", "#7C3AED", "#EA580C"]
    return grid(len(entries), [
        '<div><span class="ring" style="border-color:%s">%s</span><div class="count">%s</div></div>'
        % (colors[i % len(colors)], w, n) for i, (w, n) in enumerate(entries)], "text-align:center")


def letters(entries, columns=3):
    """Letters on writing lines. entries: (letters, how to write)."""
    return grid(columns, ['<div><div class="lines"><i></i><span>%s</span></div><div class="letterhow">%s</div></div>'
                          % (l, h) for l, h in entries])


def sound_columns(groups):
    """groups: (letter, ((emoji, word), ...)). Words under their first letter."""
    return grid(len(groups), [
        '<div><div class="pic letterhead">%s</div><div class="grid" style="margin-top:8px">%s</div></div>'
        % (letter, "".join(pic(e, w, first=True) for e, w in words)) for letter, words in groups])


def odd_one_out(rows_):
    """rows_: ((emoji, word, is_odd) ..., explanation). Three or four pictures per row."""
    out = ""
    for index, row in enumerate(rows_):
        options = row[:-1]
        items = "".join(pic(e, w, small=len(options) > 3, first=True, mark="out" if is_odd else "")
                        for e, w, is_odd in options)
        out += ('<div class="odd" style="grid-template-columns:34px repeat(%d,1fr) 1.5fr"><div class="n">%d</div>%s'
                '<div class="why">%s</div></div>' % (len(options), index + 1, items, row[-1]))
    return out


def chips(entries, columns=6):
    """Plain words in boxes. entries: (word, mark) with mark "" | "ok" (tick) | "ring" (circle)."""
    return grid(columns, ['<div class="chip %s">%s</div>' % (mark, word) for word, mark in entries])


def sentence_rows(entries):
    """Sentences with the missing words written in. entries: (emoji, sentence html)."""
    return rows(entries)


def choose(letter_rows):
    """Circle the picture that starts with the letter. rows: (letter, ((emoji, word, is_right), ...))."""
    out = ""
    for letter, options in letter_rows:
        items = "".join(pic(e, w, small=False, first=True, mark="ok" if right else "") for e, w, right in options)
        out += ('<div class="odd" style="grid-template-columns:54px repeat(%d,1fr)"><div class="pic letterhead" '
                'style="padding:4px 0">%s</div>%s</div>' % (len(options), letter, items))
    return out


def match(left, right, links, width=700, row=62, left_text=False):
    """Two columns joined by coloured lines.

    left / right: lists of (emoji, label) - use emoji "" for a text-only pill.
    links: list of (left index, right index).
    """
    count = max(len(left), len(right))
    height = count * row + 16
    def y_of(index, total):
        return 8 + row / 2 + index * (count * row / total) + (count * row / total - row) / 2
    parts = ['<svg viewBox="0 0 %d %d" width="100%%" style="display:block">' % (width, height)]
    lines, nodes = [], []
    left_w, right_w = 250, 300
    for n, (a, b) in enumerate(links):
        color = PALETTE[n % len(PALETTE)]
        y1, y2 = y_of(a, len(left)), y_of(b, len(right))
        lines.append('<path d="M%d %d C %d %d, %d %d, %d %d" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                     % (left_w + 14, y1, left_w + 90, y1, width - right_w - 90, y2, width - right_w - 14, y2, color))
        for side, index, x, w in (("l", a, 10, left_w), ("r", b, width - right_w - 10, right_w)):
            emoji, label = (left if side == "l" else right)[index]
            y = y1 if side == "l" else y2
            nodes.append('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="#fff" stroke="%s" stroke-width="4"/>'
                         % (x, y - row / 2 + 6, w, row - 12, (row - 12) / 2, color))
            if emoji:
                nodes.append('<text class="e" x="%d" y="%d" font-size="30" text-anchor="middle">%s</text>'
                             % (x + 34, y + 11, emoji))
            size = 17 if len(label) < 26 else 14.5
            nodes.append('<text x="%d" y="%d" font-size="%s" font-weight="700" fill="#101433">%s</text>'
                         % (x + (66 if emoji else 20), y + 6, size, label))
    parts += lines + nodes + ['</svg>']
    return "".join(parts)


def drawing(shapes, size=42):
    """A small picture made of plain shapes, for things with no emoji."""
    return ('<svg width="%d" height="%d" viewBox="0 0 48 48" style="display:block;margin:2px auto 3px">%s</svg>'
            % (size, size, shapes))


TABLE = drawing('<rect x="4" y="14" width="40" height="7" rx="2" fill="#B45309"/>'
                '<rect x="8" y="21" width="5" height="20" fill="#92400E"/><rect x="35" y="21" width="5" height="20" fill="#92400E"/>')
WELL = drawing('<path d="M8 12 L24 3 L40 12 Z" fill="#B91C1C"/><rect x="11" y="12" width="3" height="16" fill="#92400E"/>'
               '<rect x="34" y="12" width="3" height="16" fill="#92400E"/><rect x="23" y="12" width="2" height="9" fill="#57534E"/>'
               '<rect x="20" y="20" width="8" height="6" rx="1" fill="#64748B"/><rect x="7" y="28" width="34" height="16" rx="3" fill="#94A3B8"/>'
               '<path d="M7 34 H41 M7 39 H41 M15 28 V34 M27 28 V34 M21 34 V39 M33 34 V39 M15 39 V44 M27 39 V44" stroke="#64748B" stroke-width="1.2"/>')
GATE = drawing('<rect x="5" y="10" width="4" height="34" fill="#92400E"/><rect x="39" y="10" width="4" height="34" fill="#92400E"/>'
               '<path d="M9 16 H39 M9 26 H39 M9 36 H39 M16 14 V40 M24 14 V40 M32 14 V40" stroke="#B45309" stroke-width="3"/>')
WALL = drawing('<rect x="4" y="12" width="40" height="28" fill="#DC6B4A"/>'
               '<path d="M4 19 H44 M4 26 H44 M4 33 H44 M14 12 V19 M30 12 V19 M22 19 V26 M38 19 V26 M14 26 V33 M30 26 V33 M22 33 V40 M38 33 V40" stroke="#FDE4D8" stroke-width="1.6"/>')


IRON = drawing('<path d="M6 34 Q8 16 30 16 H42 V34 Z" fill="#E11D48"/><rect x="6" y="34" width="36" height="5" rx="2" fill="#94A3B8"/>'
               '<rect x="16" y="8" width="20" height="5" rx="2.5" fill="#334155"/><rect x="33" y="8" width="4" height="10" fill="#334155"/>')
TOWEL = drawing('<rect x="6" y="6" width="36" height="4" rx="2" fill="#64748B"/><rect x="11" y="9" width="26" height="32" rx="2" fill="#F59E0B"/>'
                '<path d="M11 31 H37 M11 35 H37" stroke="#FDE68A" stroke-width="2"/>')
BASIN = drawing('<path d="M5 20 H43 Q43 36 24 36 Q5 36 5 20 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>'
                '<rect x="20" y="36" width="8" height="9" fill="#CBD5E1"/><path d="M24 8 V16 M24 8 H32 V12" fill="none" stroke="#64748B" stroke-width="3"/>')
ZIP = drawing('<path d="M24 4 V44" stroke="#334155" stroke-width="3"/><path d="M19 8 H29 M19 14 H29 M19 20 H29 M19 26 H29 M19 32 H29 M19 38 H29" stroke="#94A3B8" stroke-width="3"/>'
              '<rect x="19" y="16" width="10" height="12" rx="3" fill="#F59E0B"/><rect x="22" y="26" width="4" height="10" rx="2" fill="#B45309"/>')
XYLOPHONE = drawing('<rect x="6" y="10" width="6" height="30" rx="2" fill="#DC2626"/><rect x="14" y="12" width="6" height="26" rx="2" fill="#EA580C"/>'
                    '<rect x="22" y="14" width="6" height="22" rx="2" fill="#F59E0B"/><rect x="30" y="16" width="6" height="18" rx="2" fill="#059669"/>'
                    '<rect x="38" y="18" width="6" height="14" rx="2" fill="#2563EB"/><path d="M4 44 L30 6" stroke="#92400E" stroke-width="2.5"/><circle cx="30" cy="6" r="3.5" fill="#92400E"/>')
RADISH = drawing('<path d="M24 16 Q34 22 26 44 Q24 46 22 44 Q14 22 24 16 Z" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.6"/>'
                 '<path d="M24 16 Q14 4 18 3 Q22 8 24 16 Q26 6 30 3 Q34 6 24 16" fill="#16A34A"/>')
FLAG = ('<svg viewBox="0 0 300 200" width="230" style="display:block;margin:4px auto"><rect width="300" height="66.7" fill="#FF9933"/>'
        '<rect y="66.7" width="300" height="66.7" fill="#fff" stroke="#D5D9EF"/><rect y="133.3" width="300" height="66.7" fill="#138808"/>'
        '<circle cx="150" cy="100" r="27" fill="none" stroke="#000080" stroke-width="3.5"/><circle cx="150" cy="100" r="4.5" fill="#000080"/>'
        + "".join('<line x1="150" y1="100" x2="%.1f" y2="%.1f" stroke="#000080" stroke-width="1.6"/>'
                  % (150 + 27 * __import__("math").cos(i * 0.2618), 100 + 27 * __import__("math").sin(i * 0.2618)) for i in range(24))
        + '</svg>')


def build(out_pdf, number, title, class_line, unit_line, sections, keep_html=False, label="Textbook Solutions"):
    """Write the sheet to out_pdf (through Edge's print-to-PDF)."""
    html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>%s</title>
<style>%s</style></head><body>
<div class="cover"><div><div class="small">%s &middot; %s</div>
<h1>%s. %s</h1></div></div>
%s
<div class="foot">Made to be used with the NCERT textbook.</div>
</body></html>""" % (title, CSS.replace("FONT_DIR", FONT_DIR), label, class_line, number, title, "\n".join(sections))
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    html_path = os.path.splitext(out_pdf)[0] + ".html"
    with open(html_path, "w", encoding="utf-8") as handle:
        handle.write(html)
    # A fresh Edge profile per call: sharing one user-data-dir makes rapid or
    # parallel print-to-PDF runs collide on the profile lock and silently fail.
    profile = tempfile.mkdtemp(prefix="ss_edge_")
    try:
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + profile, "--print-to-pdf=" + out_pdf,
                        "file:///" + html_path.replace("\\", "/").replace(" ", "%20")],
                       capture_output=True, timeout=180)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    if not keep_html:
        os.remove(html_path)
    return os.path.isfile(out_pdf)
