"""Class 6 Arts — "Kriti I" (English): the Assessment page, Quick Summary cards.

Concise key points for the teacher-facing "Assessment" section at the end of
Kriti I (Grade 6), printed pages 161-172 of the official NCERT PDF (fekr122,
Reprint 2026-27), which was downloaded and read. Everything here is taken from
that page; nothing is invented.
"""
from solution_kit import *  # noqa: F401,F403

LABEL = "Quick Summary"


# --------------------------------------------------------------- Assessment --
def ch22():
    s = []
    s.append(card(1, "What this page is about", "161",
        rows(((("\U0001F3A8"), "Art is assessed on creativity, critical thinking, technical skill and expression — not one right answer."),
              (("\U0001F6AB"), "Art is NOT tested with question papers and written answers; that would defeat the purpose."),
              (("\U0001F4C1"), "Four methods are used: portfolios, performance reviews, project-based evaluations and reflective self-assessments."),
              (("⚖️"), "Quantitative scores (from rubrics) and qualitative notes (the teacher's observations) are combined."))),
        tip("In one line:", "assessment here is about watching the child create and grow, not marking a written test.")))
    s.append(card(2, "Formative vs summative", "161, 162",
        rows(((("\U0001F441️"), "Formative assessment", "the teacher's observations in every class."),
              (("\U0001F4C5"), "Summative assessment", "one whole day, where the child creates something on the spot."),
              (("\U0001F9F0"), "Prepare first", "gather and organise the space, materials, tools and instruments."),
              (("\U0001F4DD"), "Rubrics", "can be written in detail for each activity to guide the marking."))),
        tip("Remember:", "formative is everyday watching; summative is one special assessment day.")))
    s.append(card(3, "The 5-point scale", "162",
        rows(((("1️⃣"), "Beginning", "scores 1 &rarr; grade E"),
              (("2️⃣"), "Developing", "scores 2 &rarr; grade D"),
              (("3️⃣"), "Promising", "scores 3 &rarr; grade C"),
              (("4️⃣"), "Proficient", "scores 4 &rarr; grade B"),
              (("5️⃣"), "Excellent", "scores 5 &rarr; grade A"))),
        tip("Why a scale:", "marking every criterion from 1 to 5 gives teachers, parents and students a clear picture of progress. The criteria come from the National Curriculum Framework, 2023.")))
    s.append(card(4, "The four art forms, assessed", "171, 172",
        rows(((("\U0001F3A8"), "Visual Art", "make and display a kite of your own design."),
              (("\U0001F3B5"), "Music", "name a song's emotion and keep or create its rhythm."),
              (("\U0001F483"), "Dance", "show an emotion with its rasa and create a hasta."),
              (("\U0001F3AD"), "Theatre", "build a character for a rasa and design its costume."))),
        tip("The common thread:", "every form is judged on imagination, skill, teamwork and presentation — individually and in a group of 3-4.")))
    return s


CHAPTERS = [
    dict(number=22, file="22 - Assessment.pdf", title="Assessment",
         unit="Kriti I &middot; Assessment", build=ch22),
]
