"""Illustrated solution sheet: Class 1 English (Mridang), Chapter 1 "Two Little Hands".

Usage:  python make_solution_sample.py <output folder>

Writes solution.html there. Print it to PDF with a browser (the command is in
the sample's README, or: msedge --headless=new --print-to-pdf=... solution.html).

All pictures are drawn from the system's colour emoji font and simple shapes;
nothing is copied from the textbook's own artwork, and the song is not
reproduced (only the words a child has to find are shown).
"""
import os
import sys

out_dir = os.path.abspath(sys.argv[1])
os.makedirs(out_dir, exist_ok=True)
ICON = "file:///" + os.path.abspath(os.path.join(
    os.path.dirname(__file__), "..", "StudySphere_test_build", "Assets", "App_Branding",
    "app_icon.png")).replace("\\", "/")

CSS = """
@page { size: A4; margin: 12mm 11mm 14mm 11mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: "Century Gothic", "Segoe UI", sans-serif; color: #101433; font-size: 12.5pt; }
.emoji { font-family: "Segoe UI Emoji", "Noto Color Emoji", sans-serif; }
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
.g7 { grid-template-columns: repeat(7, 1fr); } .g5 { grid-template-columns: repeat(5, 1fr); }
.g4 { grid-template-columns: repeat(4, 1fr); } .g3 { grid-template-columns: repeat(3, 1fr); }
.g2 { grid-template-columns: repeat(2, 1fr); } .g8 { grid-template-columns: repeat(8, 1fr); }
.pic { border: 1.6px solid #D5D9EF; border-radius: 14px; text-align: center; padding: 7px 4px 6px; background: #FAFBFF; }
.pic .emoji { font-size: 30pt; line-height: 1.15; display: block; }
.pic .w { font-weight: 700; font-size: 13pt; }
.pic .s { font-size: 9.5pt; color: #5B6285; }
.pic.sm .emoji { font-size: 22pt; } .pic.sm .w { font-size: 11pt; }
.first { color: #E11D48; }
.row { display: flex; align-items: center; gap: 12px; border: 1.6px solid #D5D9EF; border-radius: 14px; padding: 7px 12px; margin-top: 8px; background: #FAFBFF; }
.row .emoji { font-size: 27pt; line-height: 1; width: 46px; text-align: center; flex: none; }
.row .word { width: 92px; flex: none; font-weight: 700; font-size: 14pt; color: #2563EB; }
.row .say { font-size: 14pt; }
.key { background: #FDE68A; border-radius: 6px; padding: 0 5px; font-weight: 700; }
.ring { display: inline-block; border: 3.5px solid #E11D48; border-radius: 40px; padding: 2px 20px; font-weight: 700; font-size: 20pt; }
.count { font-size: 10.5pt; color: #4B5275; margin-top: 5px; }
.bubble { border-radius: 16px; padding: 8px 12px; font-size: 13pt; }
.ask { background: #E0F2FE; border: 1.6px solid #7DD3FC; }
.ans { background: #DCFCE7; border: 1.6px solid #86EFAC; }
.who { font-size: 9.5pt; font-weight: 700; color: #4B5275; text-transform: uppercase; letter-spacing: .05em; }
.pair { display: grid; grid-template-columns: 54px 1fr 1fr; gap: 10px; align-items: center; margin-top: 8px; }
.pair .emoji { font-size: 30pt; text-align: center; }
.step { position: relative; }
.step .n { position: absolute; top: -9px; left: -7px; width: 26px; height: 26px; border-radius: 50%; background: #F59E0B; color: #fff;
           font-weight: 700; display: flex; align-items: center; justify-content: center; font-size: 12pt; }
.arrowrow { display: flex; align-items: stretch; gap: 4px; }
.arrowrow .pic { flex: 1; } .arrowrow .ar { align-self: center; color: #7C3AED; font-size: 16pt; font-weight: 700; }
.lines { position: relative; height: 62px; border-radius: 12px; background: #FAFBFF; border: 1.6px solid #D5D9EF; overflow: hidden; }
.lines::before { content: ""; position: absolute; left: 0; right: 0; top: 14px; border-top: 1.5px solid #93C5FD; }
.lines::after { content: ""; position: absolute; left: 0; right: 0; top: 46px; border-top: 1.5px solid #2563EB; }
.lines i { position: absolute; left: 0; right: 0; top: 30px; border-top: 1.5px dashed #F9A8D4; }
.lines span { position: absolute; left: 0; right: 0; top: 2px; text-align: center; font-family: "Century Gothic", sans-serif; font-size: 32pt; line-height: 46px; letter-spacing: .18em; }
.letterhow { font-size: 9.5pt; color: #4B5275; text-align: center; margin-top: 3px; }
.odd { display: grid; grid-template-columns: 34px repeat(3, 1fr) 1.5fr; gap: 9px; align-items: center; margin-top: 9px; }
.odd .n { width: 30px; height: 30px; border-radius: 50%; background: #2563EB; color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.pic.out { border: 3.5px solid #E11D48; background: #FFF1F2; position: relative; }
.pic.out::after { content: "odd one out"; position: absolute; top: -10px; right: 8px; background: #E11D48; color: #fff; font-size: 8.5pt; font-weight: 700; border-radius: 10px; padding: 1px 8px; }
.why { font-size: 11pt; background: #F3F4FB; border-radius: 12px; padding: 7px 10px; }
.foot { margin-top: 14px; text-align: center; font-size: 9pt; color: #6B7194; }
svg text { font-family: "Century Gothic", "Segoe UI", sans-serif; }
svg .e { font-family: "Segoe UI Emoji", "Noto Color Emoji", sans-serif; }
"""


def E(char):
    return '<span class="emoji">%s</span>' % char


def card(number, title, page, body):
    return ('<section class="card"><div class="head"><div class="num">%d</div><h2>%s</h2>'
            '<div class="page">Book page %s</div></div><div class="body">%s</div></section>'
            % (number, title, page, body))


def do(icon, text):
    return '<div class="do">%s<div>%s</div></div>' % (E(icon), text)


def pic(emoji, word, small=False, sub="", first=False):
    shown = ('<span class="first">%s</span>%s' % (word[0], word[1:])) if first else word
    return ('<div class="pic%s">%s<div class="w">%s</div>%s</div>'
            % (" sm" if small else "", E(emoji), shown, '<div class="s">%s</div>' % sub if sub else ""))


def table_svg(size=42):
    """A small drawn table (there is no table emoji)."""
    return ('<svg width="%d" height="%d" viewBox="0 0 48 48" style="display:block;margin:2px auto 3px">'
            '<rect x="4" y="14" width="40" height="7" rx="2" fill="#B45309"/>'
            '<rect x="8" y="21" width="5" height="20" fill="#92400E"/><rect x="35" y="21" width="5" height="20" fill="#92400E"/>'
            '</svg>' % (size, size))


def well_svg(size=42):
    """A small drawn well."""
    return ('<svg width="%d" height="%d" viewBox="0 0 48 48" style="display:block;margin:2px auto 3px">'
            '<path d="M8 12 L24 3 L40 12 Z" fill="#B91C1C"/><rect x="11" y="12" width="3" height="16" fill="#92400E"/>'
            '<rect x="34" y="12" width="3" height="16" fill="#92400E"/><rect x="23" y="12" width="2" height="9" fill="#57534E"/>'
            '<rect x="20" y="20" width="8" height="6" rx="1" fill="#64748B"/>'
            '<rect x="7" y="28" width="34" height="16" rx="3" fill="#94A3B8"/>'
            '<path d="M7 34 H41 M7 39 H41 M15 28 V34 M27 28 V34 M21 34 V39 M33 34 V39 M15 39 V44 M27 39 V44" stroke="#64748B" stroke-width="1.2"/>'
            '</svg>' % (size, size))


def pic_svg(svg, word, first=True):
    shown = ('<span class="first">%s</span>%s' % (word[0], word[1:])) if first else word
    return '<div class="pic sm">%s<div class="w">%s</div></div>' % (svg, shown)


# ---------------------------------------------------------------- matching
def matching():
    words = ["Head", "Nose", "Eye", "Ear", "Cheek", "Hand", "Tongue", "Arm", "Mouth", "Foot", "Leg"]
    left = [("Hand", "✋"), ("Eye", "👁️"), ("Arm", "💪"), ("Head", "👦"), ("Leg", "🦵"), ("Tongue", "👅")]
    right = [("Ear", "👂"), ("Nose", "👃"), ("Foot", "🦶"), ("Cheek", "😊"), ("Mouth", "👄")]
    colors = {"Head": "#DC2626", "Nose": "#EA580C", "Eye": "#0D9488", "Ear": "#2563EB", "Cheek": "#7C3AED",
              "Hand": "#DB2777", "Tongue": "#059669", "Arm": "#B91C1C", "Mouth": "#4338CA", "Foot": "#0369A1",
              "Leg": "#B45309"}
    width, height = 700, 560
    word_y = {w: 34 + i * 48 for i, w in enumerate(words)}
    parts = ['<svg viewBox="0 0 %d %d" width="100%%" style="display:block">' % (width, height)]
    lines, nodes = [], []
    for i, (name, emoji) in enumerate(left):
        y = 52 + i * 91
        lines.append('<path d="M112 %d C 190 %d, 200 %d, 282 %d" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                     % (y, y, word_y[name], word_y[name], colors[name]))
        nodes.append('<circle cx="72" cy="%d" r="38" fill="#fff" stroke="%s" stroke-width="5"/>'
                     '<text class="e" x="72" y="%d" font-size="40" text-anchor="middle">%s</text>'
                     % (y, colors[name], y + 14, emoji))
    for i, (name, emoji) in enumerate(right):
        y = 70 + i * 105
        lines.append('<path d="M588 %d C 510 %d, 500 %d, 418 %d" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                     % (y, y, word_y[name], word_y[name], colors[name]))
        nodes.append('<circle cx="628" cy="%d" r="38" fill="#fff" stroke="%s" stroke-width="5"/>'
                     '<text class="e" x="628" y="%d" font-size="40" text-anchor="middle">%s</text>'
                     % (y, colors[name], y + 14, emoji))
    for name in words:
        y = word_y[name]
        nodes.append('<rect x="282" y="%d" width="136" height="38" rx="19" fill="%s"/>'
                     '<text x="350" y="%d" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">%s</text>'
                     % (y - 19, colors[name], y + 7, name))
    parts += lines + nodes + ['</svg>']
    return "".join(parts)


# ------------------------------------------------------------------- pages
sections = []

sections.append(card(1, "Sing and learn the new words", "1 and 2",
    do("🎵", "Sing the song with actions. Then point to each picture and say the word aloud.")
    + '<div class="grid g7">' + "".join(pic(e, w, small=True) for e, w in (
        ("✋", "hand"), ("🦵", "leg"), ("👦", "head"), ("👁️", "eye"), ("👂", "ear"), ("👃", "nose"), ("👄", "mouth")))
    + '</div><div class="tip"><b>Actions:</b> clap with your hands, tap with your legs, open your eyes wide, '
      'and move your head from side to side.</div>'))

sections.append(card(2, "Circle the words in the song", "2",
    do("✏️", "Find these three small words in the song. Draw a circle around each one, every time you see it.")
    + '<div class="grid g3" style="text-align:center">'
      '<div><span class="ring">One</span><div class="count">3 times<br>It is the <b>first word</b> of a line.</div></div>'
      '<div><span class="ring" style="border-color:#2563EB">Two</span><div class="count">5 times<br>It is the <b>first word</b> of a line.</div></div>'
      '<div><span class="ring" style="border-color:#059669">to</span><div class="count">12 times<br>It is in the <b>middle</b> of a line.</div></div>'
      '</div><div class="tip"><b>Check:</b> count your circles. 3 + 5 + 12 = 20 circles in all. '
      '<b>Two</b> has a <b>w</b> in it. <b>to</b> is the short word with no w.</div>'))

sections.append(card(3, "Parts of the Body: action song", "3",
    do("🙌", "Stand up. Touch each part of your body as you sing its name, in this order.")
    + '<div class="arrowrow">' + '<div class="ar">&rarr;</div>'.join(pic(e, w, small=True) for e, w in (
        ("👦", "head"), ("🤷", "shoulders"), ("🦵", "knees"), ("🦶", "toes")))
    + '</div><div class="arrowrow" style="margin-top:8px">' + '<div class="ar">&rarr;</div>'.join(pic(e, w, small=True) for e, w in (
        ("👀", "eyes"), ("👂", "ears"), ("👄", "mouth"), ("👃", "nose")))
    + '</div><div class="tip"><b>Tip:</b> sing slowly the first time. Then sing a little faster each time.</div>'))

rows = (("👏", "hands", "I clap with my"), ("🦶", "feet", "I tap with my"),
        ("👀", "eyes", "I look with my"), ("🚶", "legs", "I walk with my"))
sections.append(card(4, "A. Repeat after the teacher", "4",
    do("🗣️", "Your teacher says a sentence. You say the same sentence and do the action.")
    + "".join('<div class="row">%s<div class="say">%s <span class="key">%s</span>.</div></div>' % (E(e), s, k)
              for e, k, s in rows)
    + '<div class="tip"><b>Remember:</b> every sentence starts with <b>I</b> and ends with a full stop.</div>'))

talk = (("👃", "What is this?", "This is my <span class=\"key\">nose</span>."),
        ("🤷", "What are these?", "These are my <span class=\"key\">shoulders</span>."),
        ("👄", "What is this?", "This is my <span class=\"key\">mouth</span>."),
        ("👂", "What are these?", "These are my <span class=\"key\">ears</span>."),
        ("🙌", "What are these?", "These are my <span class=\"key\">hands</span>."),
        ("🦵", "What are these?", "These are my <span class=\"key\">legs</span>."))
sections.append(card(5, "B. Talk in pairs", "5",
    do("👫", "One friend points and asks. The other friend answers. Then change turns.")
    + "".join('<div class="pair">%s<div class="bubble ask"><div class="who">Ask</div>%s</div>'
              '<div class="bubble ans"><div class="who">Answer</div>%s</div></div>' % (E(e), q, a) for e, q, a in talk)
    + '<div class="tip"><b>One or many?</b> For <b>one</b> thing say <b>this is</b> (one nose, one mouth). '
      'For <b>two</b> things say <b>these are</b> (two ears, two hands, two legs).</div>'))

sections.append(card(6, "Match the parts of the body", "6",
    do("✏️", "Draw a line from each picture to its name. Follow the coloured lines with your finger first.")
    + matching()
    + '<div class="tip"><b>Check:</b> 11 pictures, 11 names, 11 lines. No name is left alone.</div>'))

read = (("👀", "Eyes", "I <span class=\"key\">see</span> with my eyes."),
        ("👂", "Ears", "I <span class=\"key\">hear</span> with my ears."),
        ("👃", "Nose", "I <span class=\"key\">smell</span> with my nose."),
        ("👄", "Mouth", "I <span class=\"key\">eat</span> with my mouth."),
        ("🖐️", "Skin", "I <span class=\"key\">feel</span> with my skin."))
sections.append(card(7, "Let us read", "7",
    do("📖", "Look at the picture. Read the word. Then read the whole sentence.")
    + "".join('<div class="row">%s<div class="word">%s</div><div class="say">%s</div></div>' % (E(e), w, s)
              for e, w, s in read)
    + '<div class="tip"><b>Five senses:</b> see, hear, smell, eat (taste) and feel.</div>'))

sections.append(card(8, "My Hand", "8",
    do("🎨", "This is a drawing activity. Your own drawing is the answer. Follow the four steps.")
    + '<div class="grid g4" style="margin-top:12px">' + "".join(
        '<div class="pic step"><div class="n">%d</div>%s<div class="s" style="font-size:10.5pt;color:#101433">%s</div></div>'
        % (i + 1, E(e), t) for i, (e, t) in enumerate((
            ("✋", "Put one palm in the middle of the box."),
            ("✏️", "With the other hand, draw around it."),
            ("🖍️", "Colour and decorate your hand."),
            ("👫", "Compare it with your friend's drawing."))))
    + '</div><div class="tip"><b>Look for:</b> five fingers. One is the thumb. Is your friend\'s hand bigger or smaller?</div>'))

sections.append(card(9, "Washing Hands", "9",
    do("🧼", "Listen to each step and do it. This is the right order.")
    + '<div class="arrowrow" style="margin-top:12px">' + '<div class="ar">&rarr;</div>'.join(
        '<div class="pic step"><div class="n">%d</div>%s<div class="s" style="font-size:10.5pt;color:#101433">%s</div></div>'
        % (i + 1, E(e), t) for i, (e, t) in enumerate((
            ("🚰", "Open the tap, or pour water on your hands."),
            ("🧼", "Rub soap on your hands."),
            ("🤲", "Wash between the fingers."),
            ("💦", "Rinse your hands again."))))
    + '</div><div class="tip"><b>When?</b> Before you eat, after you play, and after you use the toilet.</div>'))

letters = (("A a", "A: two slanting lines, then a small line across."),
           ("B b", "B: one standing line, then two round bumps."),
           ("C c", "C: one open curve, like a moon."),
           ("D d", "D: one standing line, then one big bump."),
           ("E e", "E: one standing line, then three lines across."),
           ("F f", "F: one standing line, then two lines across."))
sections.append(card(10, "Alphabet song and writing A to F", "10",
    do("✍️", "Sing the alphabet song. Then write each capital letter and small letter between the lines.")
    + '<div class="grid g3">' + "".join(
        '<div><div class="lines"><i></i><span>%s</span></div><div class="letterhow">%s</div></div>' % (l, h)
        for l, h in letters)
    + '</div><div class="tip"><b>Lines:</b> capital letters touch the <b>top</b> line and sit on the <b>bottom</b> line. '
      'Small a, c and e stay below the dotted middle line. Small b, d and f are tall.</div>'))

phonics = (("a", "🐜", "ant"), ("b", "🎒", "bag"), ("c", "🐱", "cat"), ("d", "🐕", "dog"), ("e", "🥚", "egg"),
           ("f", "🐟", "fish"), ("g", "🐐", "goat"), ("h", "🛖", "hut"), ("i", "🧊", "ice-cube"), ("j", "🏺", "jug"),
           ("k", "🪁", "kite"), ("l", "🦁", "lion"), ("m", "🥭", "mango"), ("n", "👃", "nose"), ("o", "🍊", "orange"),
           ("p", "🦜", "parrot"), ("q", "🛏️", "quilt"), ("r", "🐀", "rat"), ("s", "☀️", "sun"), ("t", None, "table"),
           ("u", "☂️", "umbrella"), ("v", "🚐", "van"), ("w", None, "well"), ("x", "🩻", "x-ray"), ("y", "🧶", "yarn"),
           ("z", "🦓", "zebra"))
cells = []
for letter, emoji, word in phonics:
    if emoji is None:
        cells.append(pic_svg(table_svg() if word == "table" else well_svg(), word))
    else:
        cells.append(pic(emoji, word, small=True, first=True))
sections.append(card(11, "Phonics song: a to z", "11 and 12",
    do("🎶", "Say the letter, then its sound three times, then the word. The first letter is red.")
    + '<div class="grid g7">' + "".join(cells) + '</div>'
    + '<div class="tip"><b>Say it like this:</b> a is for ant ... a ... a ... ant. Do the same for every picture.</div>'))

sounds = (("a", (("🪓", "axe"), ("🐜", "ant"), ("💪", "arm"))),
          ("b", (("🎒", "bag"), ("🐝", "bee"), ("👦", "boy"))),
          ("c", (("🛒", "cart"), ("🧢", "cap"), ("🐱", "cat"))),
          ("d", (("🕳️", "den"), ("🚪", "door"), ("🐕", "dog"))),
          ("e", (("🥚", "egg"), ("👂", "ear"), ("🐘", "elephant"))))
sections.append(card(12, "Letter sounds", "13",
    do("👂", "Read down each column. All three words in a column begin with the same sound.")
    + '<div class="grid g5">' + "".join(
        '<div><div class="pic" style="background:#2563EB;border-color:#2563EB;color:#fff;font-size:22pt;font-weight:700;padding:2px">%s</div>'
        '<div class="grid" style="margin-top:8px">%s</div></div>'
        % (letter, "".join(pic(e, w, small=True, first=True) for e, w in group)) for letter, group in sounds)
    + '</div><div class="tip"><b>Den:</b> a den is the home of a wild animal, like a lion or a fox.</div>'))

odd_rows = ((("🎒", "bag", False), ("🧢", "cap", True), ("🎈", "balloon", False),
             "<b>bag</b> and <b>balloon</b> begin with <b>b</b>.<br><b>cap</b> begins with <b>c</b>."),
            (("🍎", "apple", False), ("🐜", "ant", False), ("🕒", "clock", True),
             "<b>apple</b> and <b>ant</b> begin with <b>a</b>.<br><b>clock</b> begins with <b>c</b>."),
            (("🥚", "egg", True), ("🐕", "dog", False), ("🥁", "drum", False),
             "<b>dog</b> and <b>drum</b> begin with <b>d</b>.<br><b>egg</b> begins with <b>e</b>."))
odd_html = ""
for index, row in enumerate(odd_rows):
    items = "".join('<div class="pic%s">%s<div class="w"><span class="first">%s</span>%s</div></div>'
                    % (" out" if is_odd else "", E(e), w[0], w[1:]) for e, w, is_odd in row[:3])
    odd_html += '<div class="odd"><div class="n">%d</div>%s<div class="why">%s</div></div>' % (index + 1, items, row[3])
sections.append(card(13, "Find the odd one out", "14",
    do("🔎", "Say the three words in each row. Listen to the first sound. Circle the word that begins with a different sound.")
    + odd_html
    + '<div class="tip"><b>Answers:</b> 1. cap &nbsp; 2. clock &nbsp; 3. egg</div>'))

html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Two Little Hands: Solutions</title>
<style>%s</style></head><body>
<div class="cover"><img src="%s" alt=""><div><div class="small">StudySphere &middot; Textbook Solutions</div>
<h1>1. Two Little Hands</h1></div><div class="meta">Class 1 &middot; English<br>Mridang &middot; Unit 1<br>13 activities</div></div>
<div class="howto"><div><b>For the child:</b> look at the picture, say the word, then do the activity in your book.</div>
<div><b>For parents and teachers:</b> each card shows the book page, what to do, and the finished answer.</div></div>
%s
<div class="foot">StudySphere solutions are our own explanations and pictures, made to be used with the NCERT textbook Mridang (Class 1).</div>
</body></html>""" % (CSS, ICON, "\n".join(sections))

target = os.path.join(out_dir, "solution.html")
with open(target, "w", encoding="utf-8") as handle:
    handle.write(html)
print("wrote", target)
