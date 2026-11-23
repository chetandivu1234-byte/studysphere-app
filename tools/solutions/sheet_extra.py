"""Turns per-chapter notes into Quick Summary and Question Bank sheets.

A book's data file gives, for each chapter number:
  points   (emoji, sentence)            the chapter in short
  words    (emoji, word)                words to know
  remember one line
  pick     (sentence with choices, right word)   choices as "a / b" or "(a / b)"
  blanks   (emoji, sentence with one %s, word that goes in)
  ask      (question, answer)
File name, title and unit of every chapter are taken from the book's solutions module,
so the sheets always line up with the chapters in the app.
"""
import importlib

from solution_kit import *  # noqa: F401,F403

TEXT = {
    "en": dict(short="The chapter in short", teach="What this chapter teaches", words="Words to know", remember="Remember:",
               pick="Circle the right word", blank="Fill in the blank", ask="Answer in a sentence",
               whole="Whole chapter", practice="Questions", answer="Answers",
               qa="Questions and Answers", qa_hint="Each question has its answer right below it.", orword="or",
               part_q="Questions", part_q_hint="Try these first, on your own.",
               part_a="Answers", part_a_hint="Now check your work."),
    "hi": dict(short="पाठ एक नज़र में", teach="इस पाठ में क्या सीखा", words="याद रखने वाले शब्द", remember="याद रखो:",
               pick="सही शब्द पर घेरा लगाओ", blank="खाली जगह भरो", ask="एक वाक्य में उत्तर दो",
               whole="पूरा पाठ", practice="प्रश्न", answer="उत्तर",
               qa="प्रश्न और उत्तर", qa_hint="हर प्रश्न के नीचे उसका उत्तर है।", orword="या",
               part_q="प्रश्न", part_q_hint="पहले खुद हल करो।",
               part_a="उत्तर", part_a_hint="अब अपने उत्तर जाँचो।"),
}


def _summary(d, t):
    cards, n = [], 0
    if d.get("teach"):
        n += 1
        cards.append(card(n, t["teach"], t["whole"], '<div class="do"><div>%s</div></div>' % d["teach"]))
    n += 1
    cards.append(card(n, t["short"], t["whole"], rows(d["points"])))
    n += 1
    cards.append(card(n, t["words"], t["whole"], pics(4, d["words"], small=False), tip(t["remember"], d["remember"])))
    return cards


def _ask_only(entries):
    """Numbered questions with a line to write on, no answers."""
    return "".join('<div class="row"><div class="qn">%d</div><div class="say"><div>%s</div>'
                   '<div class="writeline"></div></div></div>' % (i + 1, q) for i, (q, _a) in enumerate(entries))


def _qa_rows(entries):
    """Each question on its own line, with its answer right below it."""
    return "".join(
        '<div class="row"><div class="qn">%d</div><div class="say">'
        '<div class="qline">%s</div><div class="ansline"><div>%s</div></div></div></div>'
        % (i + 1, q, a) for i, (q, a) in enumerate(entries))


def _questions(d, t):
    """One flowing list: every question is followed immediately by its answer
    (question, answer, question, answer ...)."""
    items = []
    for q, right in d["pick"]:
        items.append((q.rstrip(" .।").replace(" / ", " %s " % t["orword"]) + "?", "<b>%s</b>" % right))
    for _e, text, word in d["blanks"]:
        items.append((text % '<span class="blank"></span>', "<b>%s</b>" % word))
    for q, a in d["ask"]:
        items.append((q, a))
    return ['<div class="partbar">%s <small>%s</small></div>' % (t["qa"], t["qa_hint"]), _qa_rows(items)]


def sheets(solutions_module, data, language="en"):
    """Returns (summary chapters, question bank chapters) for build_book.py."""
    base = {c["number"]: c for c in importlib.import_module(solutions_module).CHAPTERS}
    t = TEXT[language]
    summary, questions = [], []
    for number in sorted(data):
        head = dict(number=number, file=base[number]["file"], title=base[number]["title"], unit=base[number]["unit"])
        d = data[number]
        summary.append(dict(head, build=(lambda d=d: _summary(d, t))))
        questions.append(dict(head, build=(lambda d=d: _questions(d, t))))
    return summary, questions
