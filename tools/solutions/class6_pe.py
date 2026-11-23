"""Class 6 Physical Education and Well Being — "Khel Yatra" (English): solution cards.

Khel Yatra is an ACTIVITY book: games, fitness tests, sport skills and yoga that
the child performs. So many items are the child's own activity and are marked as
own-answers ("Do this activity / your own answer."). Where the book states facts —
fitness-test procedures, the names of sport skills, yoga limbs, asanas and their
benefits, and safety/well-being guidance — the cards give those facts. No specific
answer is invented for a do-it or open task.

Source of truth: the official NCERT PDFs (feky101–feky105, Reprint 2026-27).
NOTE ON SOURCES: NCERT's server served only the Yoga PDF (feky105) during
authoring; the four other chapter PDFs (feky101–feky104) kept returning the
load-shedding 302 and could not be downloaded. Chapter 5 (Yoga) is written from
its real pages. Chapters 1–4 are written from official pages that ARE inside the
Yoga PDF — the Assessment section (Units 1–4, pp. 189–198), the Annexure of
fitness-test procedures (pp. 199–208) and the Suggestive Session Plan (pp. 76–80,
which names every Kho-Kho and Handball fundamental skill) — plus well-established
rules of those sports, with all do-it technique marked own(...). These four are
flagged for the human reviewer to refine once the chapter bodies are available.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Unit 1: Importance of Physical Education and Well-being
# (written from the Unit 1 Self-Assessment pages 189–190 and the Session Plan)
def ch1():
    s = []
    s.append(card(1, "Why physical education and well-being", "189",
        answers((("What does physical education look after?",
                  "both our " + key("body and our mind") + " — staying fit and healthy, and feeling calm and happy"),
                 ("The best way to handle your emotions in a game is to...",
                  "stay " + key("calm") + " and even help others calm down"),
                 ("How should the games on the ground be?",
                  key("safe") + " — and if a game is not safe, we change it to make it safe"))),
        tip("Well-being:", "well-being means feeling good in body and mind, so we can learn, play and get along with others.")))
    s.append(card(2, "A caring attitude", "189",
        answers((("Is it better to play alone or in a group?",
                  "in a " + key("group") + " — we enjoy the benefits of playing with others"),
                 ("Why play together?",
                  "it builds " + key("teamwork, caring and friendship")))),
        tip("Play fair:", "caring for teammates and opponents makes the game fun and safe for everyone.")))
    s.append(card(3, "Say no to bullying and harassment", "190",
        answers((("What should you do about bullying?",
                  "learn to " + key("identify bullying") + " and " + key("speak up") + " when it happens"),
                 ("What should you do about harassment?",
                  key("identify harassment") + " and " + key("report it") + " when it happens"))),
        tip("Tell a trusted adult:", "if you see or face bullying or harassment, tell your teacher or a trusted elder.")))
    s.append(card(4, "Games in this unit", "Unit 1",
        own("Unit 1 is full of games to play with your class — like Ice Water, Seven Stones, Aerobic Exercises, "
            "Follow Me, Number Game and Hula Hoop Jump. Play them with your teacher, then use the self-assessment "
            "pages to tick how calm, safe and caring you were — those are your own honest answers.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Unit 2: Motor Fitness
# (written from the Annexure fitness-test procedures, pp. 199–208, and the Unit 2
#  assessment, pp. 190–191, which ARE inside the Yoga PDF)
def ch2():
    s = []
    s.append(card(1, "The parts of motor fitness", "190",
        answers((("Which fitness parts do we test?",
                  key("agility, cardiovascular endurance, strength and muscular endurance, flexibility and speed")),
                 ("Agility is tested with the...",
                  key("T-Test")),
                 ("Speed is tested with the...",
                  key("50 metre sprint")))),
        tip("Fitness has many parts:", "each test checks one part of fitness, so you can see where you are strong.")))
    s.append(card(2, "The T-Test for agility", "199",
        answers((("How are the cones placed?",
                  "in a " + key("T-shape") + " — Cone A (start), B 10 m ahead of A, C 5 m left of B, D 5 m right of B"),
                 ("What do you do?",
                  "sprint to B, side-shuffle to C, then to D, back to B, then " + key("run backward") + " to A"),
                 ("What does the T-Test measure?",
                  key("agility, speed and body control") + " — a faster time is better"))),
        tip("Side-shuffle:", "keep your feet parallel and touch each cone with your hand; do 3 trials and take the best.")))
    s.append(card(3, "Testing your strength", "203",
        answers((("Push-ups (max in 1 minute) test...",
                  key("upper body") + " strength — the chest, shoulders and triceps"),
                 ("Squats (max in 1 minute) test...",
                  key("lower body") + " strength — the thighs, hamstrings, glutes and core"),
                 ("The plank hold tests...",
                  key("core") + " strength — the abdomen, lower back, shoulders and legs"))),
        tip("Only good form counts:", "keep the body straight; a sagging push-up or a shallow squat does not count.")))
    s.append(card(4, "Heart and lungs", "190",
        answers((("Which tests check cardiovascular endurance?",
                  "the " + key("600 m Run/Walk") + " and the " + key("3-Minute Step Test")),
                 ("In the 600 m Run/Walk, a better result is a...",
                  key("faster time")),
                 ("In the 3-Minute Step Test, what shows better fitness?",
                  "a " + key("lower heart rate") + " after stepping (step to 96 beats per minute for 3 minutes)"))),
        tip("Pace yourself:", "don't sprint at the start of the 600 m — keep a steady pace so you don't stop.")))
    s.append(card(5, "Flexibility and speed", "207",
        answers((("The Sit-and-Reach test measures...",
                  key("flexibility") + " of the hamstrings and lower back — how far you reach past your toes"),
                 ("Reaching beyond your toes gives a...",
                  key("positive") + " score; not reaching them gives a negative score"),
                 ("The 50 metre sprint measures...",
                  key("speed and acceleration") + " — how fast you cover a short distance"))),
        tip("Reach smoothly:", "keep the knees straight and reach slowly — no bouncing.")))
    s.append(card(6, "Set a goal and improve", "191",
        own("For every fitness test you write down your own Baseline result, set a Goal to improve (for example, a "
            "T-Test 1–2 seconds faster, or 3–5 more push-ups), then Retest and compare your progress. These numbers "
            "are your own — record them and reflect on which area improved the most.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Unit 3: Fundamental Skills of Kho-Kho
# (skill names from the Session Plan pp. 76–80 and the Unit 3 teacher assessment
#  p. 192; descriptions use well-established Kho-Kho rules. Do-it marked own().)
def ch3():
    s = []
    s.append(card(1, "The fundamental skills of Kho-Kho", "192",
        answers((("Which skills does this unit teach?",
                  key("sitting, giving Kho, chasing, running on a straight line, dodging, zig-zag running, pole turn and pole dive")),
                 ("Kho-Kho is played between...",
                  "two teams — one team " + key("chases") + " while the other team's runners try not to be touched"))),
        tip("A game of chase:", "Kho-Kho builds speed, agility and quick thinking.")))
    s.append(card(2, "Giving Kho", "192",
        answers((("How does a chaser give Kho?",
                  "the active chaser touches a seated teammate from behind and shouts " + key("'Kho'") + " to pass on the chase"),
                 ("Why is giving Kho important?",
                  "it lets the team " + key("take turns") + " chasing and trust each other"))),
        tip("Right time:", "giving Kho at the right moment traps the runner and saves energy.")))
    s.append(card(3, "Dodging and zig-zag running", "192",
        answers((("What is dodging?",
                  "a runner " + key("changes direction quickly") + " to escape the chaser"),
                 ("What is zig-zag running?",
                  "running in a " + key("zig-zag") + " path so the chaser cannot touch you"))),
        tip("Stay aware:", "watch the chaser and react fast — but move safely to avoid injuries.")))
    s.append(card(4, "Pole turn and pole dive", "192",
        answers((("What is a pole turn?",
                  "a " + key("sharp turn") + " taken at the pole, holding it, to change direction fast"),
                 ("What is a pole dive?",
                  "a quick " + key("dive") + " near the pole to touch a runner or save time"))),
        tip("Near the pole:", "good pole work helps a chaser catch runners who stay close to the pole.")))
    s.append(card(5, "Practise with your teacher", "Unit 3",
        own("You practise these Kho-Kho skills through activities like Sitting, Chasing, Dodging, Zig-Zag Running, "
            "Pole Turn, Chain and Fake Kho. How well you perform your zig-zag run, dodging, pole turn and giving Kho "
            "is something your teacher assesses — do your best in each practice.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Unit 4: Fundamental Skills of Handball
# (skill names from the Session Plan pp. 76–80 and the Unit 4 teacher assessment
#  pp. 193; descriptions use well-established handball rules. Do-it marked own().)
def ch4():
    s = []
    s.append(card(1, "The fundamental skills of Handball", "193",
        answers((("Which skills does this unit teach?",
                  key("passing, catching, dribbling, shooting, blocking, goalkeeping and dodging")),
                 ("The aim of handball is to...",
                  key("shoot the ball into the goal") + " while the other team defends"))),
        tip("A fast team game:", "handball mixes running, passing and throwing, so teamwork matters a lot.")))
    s.append(card(2, "Passing and catching", "193",
        answers((("How do you pass the ball?",
                  key("throw it") + " to a teammate, aiming accurately"),
                 ("How do you catch the ball?",
                  "use " + key("both hands") + " and bring the ball in softly so it does not bounce away"),
                 ("How many accurate passes do you practise?",
                  "up to " + key("18–20 accurate passes") + " with smooth body-weight transfer"))),
        tip("Look before you pass:", "a good pass reaches a teammate who is free, not one who is marked.")))
    s.append(card(3, "Dribbling", "Unit 4",
        answers((("What is dribbling?",
                  "moving with the ball by " + key("bouncing it") + " on the floor with one hand"),
                 ("What is obstacle dribbling?",
                  "dribbling in and out " + key("around markers") + " to improve control"))),
        tip("Keep your head up:", "good dribblers watch the game, not just the ball.")))
    s.append(card(4, "Shooting, blocking and the goalkeeper", "193",
        answers((("How do you score?",
                  key("shoot the ball") + " at the goal with an accurate throw"),
                 ("What does blocking do?",
                  "it " + key("stops a pass or a shot") + " from the other team"),
                 ("What is the goalkeeper's job?",
                  "to " + key("defend the goal") + " and stop the ball from going in"))),
        tip("Aim for the target:", "in the wall test you throw at a target 10 ft high from 5 ft away — precise aim scores.")))
    s.append(card(5, "Practise with your teacher", "Unit 4",
        own("You practise handball through games like 10-pass, Dodge Ball, Dribble and Shoot, Pass and Shoot and a "
            "Shootout tournament. Your teacher counts your accurate passes, throws and catches — try to make them "
            "accurately and enjoy the game.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Unit 5: Yoga  (written from the real pages of feky105, Reprint 2026-27)
def ch5():
    s = []
    s.append(card(1, "What is Yoga?", "114",
        answers((("The word 'Yoga' comes from 'yuj', which means...",
                  key("to unite or integrate") + " — the union of body, mind and inner self"),
                 ("Yoga can be defined as...",
                  "the " + key("science of healthy and happy living")),
                 ("When is the International Day of Yoga?",
                  key("21st June") + " — celebrated in more than 190 countries"))),
        tip("Body and mind:", "Yoga keeps the body strong and flexible and the mind calm and focused.")))
    s.append(card(2, "The story of Yoga", "113",
        answers((("Where are the roots of Yoga found?",
                  "in the " + key("Vedas") + ", the oldest sacred texts of India"),
                 ("Who compiled the Yoga Sutras, and when?",
                  key("Maharshi Patanjali") + ", more than 2000 years ago, in 196 Yoga Sutras"),
                 ("Which Yogas are named in the Bhagavad Gita?",
                  key("Karma") + " (action), " + key("Bhakti") + " (devotion), " + key("Jnana") + " (wisdom) and " + key("Raja") + " (willpower)"))),
        tip("A living tradition:", "masters like Swami Vivekananda and B.K.S. Iyengar carried Yoga to the whole world.")))
    s.append(card(3, "Ashtanga Yoga — the eight limbs", "115",
        answers((("Who gave us Ashtanga Yoga?",
                  key("Maharshi Patanjali")),
                 ("What are the eight limbs?",
                  key("Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi")),
                 ("What is Samadhi?",
                  "the " + key("state of bliss") + " — the ultimate goal, a deep peace and happiness"))),
        tip("Eight steps:", "'Ashtanga' means 'eight limbs' — eight steps on the path of Yoga.")))
    s.append(card(4, "The five Yamas (social discipline)", "116",
        answers((("Ahimsa",
                  key("non-violence") + " — being kind and not hurting any living being"),
                 ("Satya",
                  key("truth") + " — always telling the truth and being honest"),
                 ("Asteya",
                  key("non-stealing") + " — not taking what does not belong to you"),
                 ("Brahmacharya",
                  key("self-control") + " — using your energy wisely"),
                 ("Aparigraha",
                  key("non-greed") + " — being happy and content with what you have"))),
        tip("How we treat others:", "the Yamas guide the way we behave towards other people and living things.")))
    s.append(card(5, "The five Niyamas (personal discipline)", "119",
        answers((("Shauca",
                  key("cleanliness") + " — keeping our body, mind and surroundings clean"),
                 ("Santosha",
                  key("contentment") + " — being happy with what we have"),
                 ("Tapas",
                  key("self-discipline") + " — steady effort and determination to reach our goals"),
                 ("Svadhyaya",
                  key("self-study") + " — reading good books and improving our knowledge"),
                 ("Ishvara Pranidhana",
                  key("trust") + " in something bigger than ourselves"))),
        tip("How we care for ourselves:", "the Niyamas are good habits that keep us clean, content and disciplined.")))
    s.append(card(6, "Identify the Yama or Niyama", "117",
        answers((("You play with your pet gently and never scare him.",
                  key("Ahimsa")),
                 ("You tell your mother the truth when you break something.",
                  key("Satya")),
                 ("You do not take the credit for your friend's idea.",
                  key("Asteya")),
                 ("You read good books and keep a reflective diary.",
                  key("Svadhyaya")),
                 ("You clean up and decorate your classroom.",
                  key("Shauca")))),
        tip("Yoga in daily life:", "every one of these small choices is Yama or Niyama in action.")))
    s.append(card(7, "Asanas — yoga postures", "144",
        answers((("How did Patanjali define an asana?",
                  key("'Sthiram Sukham Asanam'") + " — a steady, comfortable posture"),
                 ("Which asanas do you learn in this grade?",
                  key("Ardhakaticakrasana") + " (standing), " + key("Padmasana") + " (sitting), " +
                  key("Bhujangasana and Shalabhasana") + " (prone) and " + key("Uttanapadasana") + " (supine)"),
                 ("When and how should asanas be done?",
                  "on an " + key("empty stomach") + ", on a mat, in a clean, airy place, slowly and carefully"))),
        tip("Tell your teacher:", "if you feel unwell, tell your teacher before you begin, and never force a pose that hurts.")))
    s.append(card(8, "Breathing and Pranayama", "157",
        answers((("What are the three parts of Pranayama?",
                  key("Puraka") + " (breathing in), " + key("Rechaka") + " (breathing out) and " + key("Kumbhaka") + " (holding the breath)"),
                 ("What is Nadishuddhi Pranayama?",
                  key("alternate-nostril breathing") + " — it cleans the energy channels and calms the mind"),
                 ("What is Bhramari Pranayama?",
                  "breathing out with a low " + key("humming sound") + " like a bee — it soothes the mind"),
                 ("What are Rabbit and Dog breathing?",
                  "preparatory " + key("breathing practices") + " that make the lungs healthy"))),
        tip("Breathe through the nose:", "in Pranayama we always breathe gently through the nose, never with jerks.")))
    s.append(card(9, "Focus, meditation and Krida Yoga", "165",
        answers((("What is Dharana?",
                  key("single-point concentration") + " — keeping the mind steady on one thing"),
                 ("What is Dhyana?",
                  key("meditation") + " — an unbroken, effortless flow of attention"),
                 ("What is Jatru Trataka?",
                  "yogic " + key("gazing") + " at the tip of the thumb to sharpen concentration"),
                 ("What is Nadanusandhana?",
                  "sound meditation — chanting " + key("A, U, M and AUM") + " and feeling the resonance"),
                 ("What is Krida Yoga?",
                  "learning Yoga through " + key("play") + ", with games like Mindful Eating and Pancabhuta"))),
        tip("Play and learn:", "Krida Yoga makes Yoga joyful, so games like Pancabhuta teach the five elements.")))
    s.append(card(10, "Journals, stories and self-assessment", "123",
        own("Yoga has many do-it tasks: set your own goal and track it for a week (Tapas), interview a person who "
            "lives simply (Aparigraha), narrate your role model's story, keep a journal, and tick the yoga practices "
            "you can do by yourself. These are your own reflections — write them yourself using the pages in your book.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Importance of Physical Education and Well-being.pdf",
         title="Importance of Physical Education and Well-being",
         unit="Khel Yatra &middot; Importance of Physical Education and Well-being", build=ch1),
    dict(number=2, file="02 - Motor Fitness.pdf",
         title="Motor Fitness", unit="Khel Yatra &middot; Motor Fitness", build=ch2),
    dict(number=3, file="03 - Fundamental Skills of Kho-Kho.pdf",
         title="Fundamental Skills of Kho-Kho",
         unit="Khel Yatra &middot; Fundamental Skills of Kho-Kho", build=ch3),
    dict(number=4, file="04 - Fundamental Skills of Handball.pdf",
         title="Fundamental Skills of Handball",
         unit="Khel Yatra &middot; Fundamental Skills of Handball", build=ch4),
    dict(number=5, file="05 - Yoga.pdf",
         title="Yoga", unit="Khel Yatra &middot; Yoga", build=ch5),
]
