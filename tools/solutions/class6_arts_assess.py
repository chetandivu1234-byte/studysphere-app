"""Class 6 Arts — "Kriti I" (English): the Assessment page, as study cards.

This is the teacher-facing "Assessment" section at the end of Kriti I (Grade 6),
printed pages 161-172 of the official NCERT PDF (fekr122, Reprint 2026-27), which
was downloaded and read. The page explains HOW art learning is assessed — it is
skill-based and must NOT be tested with right/wrong question papers — so these
cards are worked STUDY NOTES about the assessment approach (formative vs
summative, the 5-point scale, rubrics, portfolios, performance reviews and
reflective self-assessment), not a quiz of art facts. Every fact, form, count and
name on a card is taken from that page; nothing is invented.
"""
from solution_kit import *  # noqa: F401,F403


# --------------------------------------------------------------- Assessment --
def ch22():
    s = []
    s.append(card(1, "Why art learning is assessed differently", "161",
        answers((("Which kinds of skill does art-education assessment look at?",
                  "a wide range of skills — " + key("creativity") + ", " + key("critical thinking") + ", "
                  + key("technical proficiency") + " and " + key("expressive capabilities") + " — not a single right answer"),
                 ("What are the two aims of these assessments?",
                  "to " + key("measure progress and mastery") + ", and also to encourage "
                  + key("exploration, self-expression") + " and a deeper appreciation for the arts"),
                 ("Why should art NOT be tested with question papers and written answers?",
                  "the process is " + key("skill-based") + " and does not depend on the " + key("'correct or wrong answer'")
                  + " given by the child; written 'tests' would entirely " + key("defeat the purpose") + " of an art curriculum"),
                 ("Name the four suggested methods of assessment.",
                  key("portfolios") + ", " + key("performance reviews") + ", " + key("project-based evaluations")
                  + " and " + key("reflective self-assessments")))),
        tip("Why it matters:", "these methods reveal a student's unique and artistic journey, which a written exam paper cannot capture.")))
    s.append(card(2, "Formative and summative assessment", "161, 162",
        answers((("What two kinds of assessment do these pages set out?",
                  key("formative") + " assessment and " + key("summative") + " assessment"),
                 ("How is formative assessment carried out?",
                  "through the teacher's " + key("observations in every class")),
                 ("How is summative assessment carried out?",
                  key("one whole day") + " is set aside; after the space, materials, tools and instruments are organised, students "
                  + key("spontaneously create something on the spot") + " based on what is asked"),
                 ("Which two kinds of marking must be combined, and why?",
                  key("quantitative") + " assessment (scores or grades from rubrics) with " + key("qualitative")
                  + " assessment — the teacher's notes on the child's " + key("behaviour, interest and progress") + " that rubrics may miss"))),
        tip("For the teacher:", "detailed rubrics can be written for each activity, but a child's interest and effort still need the teacher's own eye.")))
    s.append(card(3, "The 5-point marking scale", "162",
        answers((("Why is a 5-point scale used?",
                  "it is suggested for marking " + key("every criterion") + ", giving "
                  + key("teachers, parents and students") + " clarity on how the child is progressing"),)),
        match([("", "Beginning  —  1"), ("", "Developing  —  2"), ("", "Promising  —  3"),
               ("", "Proficient  —  4"), ("", "Excellent  —  5")],
              [("", "Grade  E"), ("", "Grade  D"), ("", "Grade  C"), ("", "Grade  B"), ("", "Grade  A")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Where the criteria come from:", "the assessment criteria are built on the Curricular Goals (CGs) and Competencies (C) of the National Curriculum Framework, 2023.")))
    s.append(card(4, "Summative tasks across the four art forms", "171, 172",
        match([("\U0001F3A8", "Visual Art"), ("\U0001F3B5", "Music"), ("\U0001F483", "Dance"), ("\U0001F3AD", "Theatre")],
              [("", "Design and display your own kite"),
               ("", "Name a song's emotion and rhythm"),
               ("", "Show a rasa and make a new hasta"),
               ("", "Build a character and its costume")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("How it is judged:", "each task is created spontaneously and marked on imagination, technique, collaboration and presentation — never on a single right answer.")))
    return s


CHAPTERS = [
    dict(number=22, file="22 - Assessment.pdf", title="Assessment",
         unit="Kriti I &middot; Assessment", build=ch22),
]
