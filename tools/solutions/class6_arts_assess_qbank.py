"""Class 6 Arts — "Kriti I" (English): the Assessment page, Question Bank cards.

Light recall questions ABOUT the assessment approach itself (answerable from the
teacher-facing "Assessment" section, printed pages 161-172 of the official NCERT
PDF fekr122, Reprint 2026-27, which was downloaded and read). A reflective
"about you" prompt is marked as the child's own answer. Nothing is invented.
"""
from solution_kit import *  # noqa: F401,F403

LABEL = "Question Bank"


# --------------------------------------------------------------- Assessment --
def ch22():
    s = []
    s.append(card(1, "Methods of assessment", "161",
        answers((("Does art assessment depend on a 'correct or wrong' answer?",
                  key("No") + " — it is skill-based, so right/wrong question papers and written answers are not used"),
                 ("Name any two methods used to assess art learning.",
                  "any two of " + key("portfolios") + ", " + key("performance reviews") + ", "
                  + key("project-based evaluations") + " and " + key("reflective self-assessments")),
                 ("Name two skills that art assessment looks at.",
                  "any two of " + key("creativity") + ", " + key("critical thinking") + ", "
                  + key("technical proficiency") + " and " + key("expressive capabilities")),
                 ("Besides measuring progress, what else should the assessment encourage?",
                  key("exploration") + ", " + key("self-expression") + " and a deeper appreciation for the arts"))),
        tip("For a parent or teacher:", "ask these as a friendly chat, not a test — the point is to see how the child thinks about their own art.")))
    s.append(card(2, "Formative and summative", "161, 162",
        answers((("Which assessment is based on observations in every class?",
                  key("formative") + " assessment"),
                 ("How much time is set aside for the summative assessment?",
                  key("one whole day")),
                 ("What do students do during the summative assessment?",
                  "they " + key("spontaneously create something on the spot") + ", based on what is asked"),
                 ("Quantitative marking uses scores from rubrics. What does qualitative marking use?",
                  "the teacher's " + key("observations") + " on the child's " + key("behaviour, interest and progress")))),
        tip("Why it helps:", "knowing the difference lets a child relax — most marks come from everyday work, not one exam.")))
    s.append(card(3, "The 5-point scale", "162",
        answers((("What grade does a score of 5 (Excellent) earn?",
                  "grade " + key("A")),
                 ("What is the lowest learning level called, and its number and grade?",
                  key("Beginning") + " — numerical scale " + key("1") + ", grade " + key("E")),
                 ("A child marked 'Proficient' gets which number and grade?",
                  key("4") + " and grade " + key("B")),
                 ("The assessment criteria are based on which framework?",
                  "the " + key("National Curriculum Framework, 2023") + " (its Curricular Goals and Competencies)"))),
        tip("A memory hook:", "the levels go Beginning, Developing, Promising, Proficient, Excellent — and grades count down E, D, C, B, A.")))
    s.append(card(4, "Summative tasks, and a reflection", "171, 172",
        answers((("In the Visual Art summative task, what do students make?",
                  "a " + key("kite") + " of any shape, from materials around them, then display all the kites together"),
                 ("In the Music task, what must a student identify in the song played?",
                  "the " + key("predominant emotion") + ", and then keep or create a simple " + key("rhythm pattern")),
                 ("In the Theatre task, after a rasa is given, what does the child create?",
                  "a " + key("character with a name") + ", two situations for it, and its " + key("costume and make-up")))),
        own("Which of the four art forms — Visual Art, Music, Dance or Theatre — would you most enjoy being assessed in, and why? This is a reflective self-assessment, so it is your own answer."),
        tip("For a parent or teacher:", "the reflective question has no right answer — it helps the child notice their own strengths and interests.")))
    return s


CHAPTERS = [
    dict(number=22, file="22 - Assessment.pdf", title="Assessment",
         unit="Kriti I &middot; Assessment", build=ch22),
]
