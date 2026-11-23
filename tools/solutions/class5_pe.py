"""Class 5 Physical Education and Well Being — "Khel Yoga" (English): solution cards.

Khel Yoga is an ACTIVITY book: games, exercises and yoga poses that the child
performs. So many items are the child's own activity and are marked as
own-answers ("Do this activity / your own answer."). Where the book states
facts — the motor-skill techniques, game rules, body facts, asana names and
their benefits, pranayama and mudra names — the cards give those facts, read
from the official NCERT pages (eeky101–eeky103, Reprint 2026-27). No specific
answer is invented for a do-it or open task.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Unit 1: Basic Motor Movements (Throwing & Catching, Kicking & Receiving,
# Strike the Object, Little Steps)
def ch1():
    s = []
    s.append(card(1, "The five basic motor movements", "9",
        answers((("The five key motor movements",
                  key("throwing, catching, kicking, receiving and striking")),
                 ("Gross motor skills use...",
                  key("large muscles") + " — for jumping, throwing, catching, kicking and hitting"),
                 ("Fine motor skills use...",
                  key("small muscles") + " of the hands and fingers — for writing, drawing and gripping"))),
        tip("Why both matter:", "gross and fine motor skills together help us in sport and in everyday tasks.")))
    s.append(card(2, "How to throw and how to catch", "11",
        answers((("How do you throw well?",
                  "hold the ball firmly, " + key("eyes on the target") + ", swing the arm back while twisting the waist, release, then follow through"),
                 ("How do you catch a ball?",
                  key("form a cup with your hands") + ", keep your eyes on the ball, and bring the hands back softly to reduce the force"),
                 ("How do you grip the ball?",
                  "hold it firmly with the " + key("fingers spread out")))),
        tip("Follow-through:", "let the ball fall softly into your hands and bend your knees to soften the impact.")))
    s.append(card(3, "Kicking and receiving a ball", "26",
        answers((("What is kicking?",
                  "using our " + key("feet") + " to direct the ball towards a target or direction"),
                 ("What is receiving?",
                  key("controlling the ball with our feet") + " when it comes to us, so we do not lose it"),
                 ("Which part of the foot kicks the ball?",
                  "the " + key("inner part or the top") + " of the kicking foot"),
                 ("Which part of the foot receives?",
                  "the " + key("instep (inside)") + " of the foot, moving it slightly back on contact"))),
        tip("Football skills:", "in football we kick the ball to our teammates and receive it from them.")))
    s.append(card(4, "Strike the object", "40",
        answers((("What do we strike with?",
                  "a " + key("bat, racquet or stick") + ", or a striking surface"),
                 ("How do you grip a racquet?",
                  "firmly with the " + key("top hand") + " and loosely with the bottom hand for direction"),
                 ("Name some racquet sports",
                  key("badminton, table tennis, tennis, squash, pickle ball and ball badminton")))),
        tip("Stance:", "stand sideways with knees slightly bent and keep your eyes on the object.")))
    s.append(card(5, "Did you know? Body facts", "14",
        answers((("How many bones are in the human body?",
                  key("206 bones") + " — they give the body structure and shape"),
                 ("What do the two sides of the brain do?",
                  "the " + key("left brain") + " helps with logic, maths and reading; the " + key("right brain") + " helps with art, music and imagination"),
                 ("How many Olympic gold medals has India won in hockey?",
                  key("eight") + " — hockey is played with a stick and a ball"),
                 ("Do we react faster to sound or to sight?",
                  "we react faster to " + key("sound") + " than to sight"))),
        tip("Rest well:", "when you are tired your reaction time slows down, so good sleep keeps you sharp.")))
    s.append(card(6, "Games and what they build", "14",
        answers((("Hush Hush Throw",
                  "throw to each other silently; builds " + key("agility and quick decisions")),
                 ("Bull's Eye",
                  "run, pick a tennis ball and throw hard at a target; builds " + key("power in the throw")),
                 ("Friendly Goal",
                  "kick the ball between a player's legs; builds " + key("accuracy in kicking")),
                 ("Foot Cricket",
                  "kick instead of bat and field with the hands; builds " + key("teamwork and coordination")))),
        tip("Lots of games:", "each game practises one skill — throwing, catching, kicking, receiving or striking.")))
    s.append(card(7, "Circle Time and self-assessment", "17",
        own("After each game there is a CIRCLE TIME to discuss and share ideas, and at the end you tick a "
            "self-assessment from 1 to 5. Write your own thoughts and set your own goals — like holding a "
            "balance for 20 seconds or jogging a little longer each time — using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Unit 2: Our Games (Local and Traditional Games)
def ch2():
    s = []
    s.append(card(1, "Local and traditional games", "73",
        answers((("Why do we play traditional games?",
                  "they give " + key("holistic development") + " and connect us with our " + key("heritage")),
                 ("What else do these games teach us?",
                  "to treat each other with " + key("kindness") + " and become better human beings"))),
        tip("From every region:", "every part of our country has its own special games.")))
    s.append(card(2, "Nadan Panthu Kali — three ways to hit", "74",
        answers((("What is Otta?",
                  "toss the ball and hit it with the " + key("same hand")),
                 ("What is Petta?",
                  "toss the ball and hit it with the " + key("other hand")),
                 ("What is Pidiyan?",
                  "toss and hit the ball while the " + key("other hand is at the back")),
                 ("How many points wins the game?",
                  "the team that scores " + key("ten points") + " first wins"))),
        tip("Teams:", "two teams of 7–8 students play on a 20 m by 30 m ground with a centre line.")))
    s.append(card(3, "Aahwan Kabaddi", "86",
        answers((("What must the attacker chant?",
                  key("'Kabaddi-Kabaddi'") + " continuously, without taking a breath"),
                 ("What does the attacker do?",
                  "clap a defender's " + key("palm") + " and sprint safely back to their line"),
                 ("When does the defending team score?",
                  "if they " + key("tag the attacker") + " before they reach their line"))),
        tip("Breath control:", "chanting without a breath builds agility, reaction time and breath control.")))
    s.append(card(4, "Jodi Baki — making groups", "78",
        answers((("What do the students do when a number is called?",
                  "quickly " + key("form groups of that number") + " by holding hands"),
                 ("What happens to extra students?",
                  "those who cannot form a full group are " + key("out")),
                 ("With 20 students, if '3' is called?",
                  key("6 groups of 3") + " (18 students); " + key("2 students") + " are left out"))),
        tip("Think fast:", "this game builds teamwork and quick decision-making.")))
    s.append(card(5, "More games and what they build", "76",
        answers((("Attakalam",
                  "push opponents out of a circle; builds " + key("strength and teamwork")),
                 ("Nakal Kho",
                  "the chaser must " + key("imitate") + " every action the runner makes"),
                 ("Daicholu",
                  "the chaser " + key("crawls") + " and tags others with the feet; builds core strength"),
                 ("Bhukha Sher",
                  "run back to your safe circle when the lion roars " + key("'Bhakshanam'")))),
        tip("Many skills:", "these games build strength, agility, balance and spatial sense.")))
    s.append(card(6, "Did you know? Body facts", "76",
        answers((("What is agility?",
                  "covering distance in " + key("different directions") + " in a given time"),
                 ("What helps when you push someone or something?",
                  key("leg strength") + " is needed together with arm strength"),
                 ("Where are the core muscles?",
                  "in the " + key("abdomen, lower back, hips and pelvis") + " — about 29 of them"),
                 ("How can food make you stronger?",
                  "eating healthy foods like " + key("lentils and pulses") + " makes you stronger and healthier"))),
        tip("Core strength:", "the core helps you stand tall, balance, twist, bend and protect the spine.")))
    s.append(card(7, "Circle Time and Explore", "95",
        own("Each game ends with a CIRCLE TIME to share your feelings and strategies, and Chikka-Chikka asks you "
            "to explore how many emergency exits five houses near you have. Write your own answers and share them "
            "in class, using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Unit 3: Yoga (Yoga for Daily Life, Yoga Sadhana)
def ch3():
    s = []
    s.append(card(1, "What is yoga?", "101",
        answers((("What does yoga do for us?",
                  "it keeps our " + key("body healthy") + " and our " + key("mind peaceful")),
                 ("When does an action become yoga?",
                  "when it is done with " + key("awareness, happiness and dedication") + " — with joy in the heart and calm in the mind"))),
        tip("Daily practice:", "asanas make the body strong and flexible; pranayama and dhyana calm the mind.")))
    s.append(card(2, "The three paths of yoga", "106",
        answers((("Karma Yoga",
                  "the path of " + key("action") + " — doing our work with honesty and love, without expecting rewards"),
                 ("Jnana (Gyana) Yoga",
                  "the path of " + key("knowledge") + " — reading, asking questions and thinking deeply"),
                 ("Bhakti Yoga",
                  "the path of " + key("devotion") + " — loving God with a pure heart and seeing God in everyone"))),
        tip("Choose your path:", "each path helps us grow in a different way; we can follow the one we like most.")))
    s.append(card(3, "Ashtanga Yoga — the eight limbs", "117",
        answers((("Who gave us Ashtanga Yoga?",
                  key("Patanjali") + ", in the Yoga Sutras written over 2000 years ago"),
                 ("What are the eight limbs?",
                  key("Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi")))),
        tip("Eight steps:", "Ashtanga means 'eight limbs' — eight steps on the path of yoga.")))
    s.append(card(4, "Yama, Niyama, Asteya and Swadhyaya", "118",
        answers((("What is Yama?",
                  key("social disciplines") + " — Ahimsa, Satya, Brahmacharya, Aparigraha and Asteya"),
                 ("What is Asteya?",
                  key("non-stealing") + " — not taking what is not ours, not even the credit for someone else's work"),
                 ("What is Niyama?",
                  key("personal disciplines") + " — Shaucha, Santosha, Swadhyaya and more"),
                 ("What is Swadhyaya?",
                  key("self-study") + " — self-exploration by reading good books and learning from wise people"))),
        tip("Good habits:", "Yama guides how we treat others; Niyama guides how we care for ourselves.")))
    s.append(card(5, "Five qualities of a good student", "130",
        answers((("Kak cheshta",
                  "a " + key("crow's effort") + " — keep trying with consistent effort"),
                 ("Bako dhyanam",
                  "a " + key("heron's focus") + " — deep, steady concentration"),
                 ("Shwana nidra",
                  "a " + key("dog's alertness") + " — stay aware and ready"),
                 ("Alpahari and Grihatyagi",
                  key("simple, light eating") + " and " + key("avoiding distractions")))),
        tip("Pratyahara:", "controlling our senses and aiming them with purpose supports all five qualities.")))
    s.append(card(6, "The asanas you will learn", "140",
        answers((("Hasta Uttanasana",
                  "'raised arms' — both arms are lifted overhead and the body bends gently back"),
                 ("Utkatasana",
                  "'powerful' — a squat that strengthens the thighs and improves balance"),
                 ("Virabhadrasana",
                  "the " + key("warrior") + " pose, named after the warrior Virabhadra"),
                 ("Trikonasana",
                  "the " + key("triangle") + " — the body makes three angles"),
                 ("Parvatasana",
                  "the " + key("mountain") + " — the body makes an inverted 'V'"),
                 ("Gomukhasana and Simha Garjana",
                  "the " + key("cow-face") + " pose and the " + key("roaring lion") + " pose"))),
        tip("Named after shapes:", "many asanas are named after the animal, shape or warrior they look like.")))
    s.append(card(7, "Why practise asanas", "140",
        answers((("What do daily asanas give us?",
                  "better " + key("fitness, flexibility and balance") + ", a healthy weight, good sleep, stronger immunity and more confidence"),
                 ("When should asanas be done?",
                  "always on an " + key("empty stomach") + ", on a clean, non-slippery mat"),
                 ("How should you perform them?",
                  key("slowly and mindfully") + ", to avoid injuries"))),
        tip("Tell the teacher:", "if you feel unwell, or have a condition like asthma, tell your teacher before you begin.")))
    s.append(card(8, "Pranayama, mudra, kriya and dhyana", "167",
        answers((("What is pranayama?",
                  key("regulating the breath") + " — the fourth limb of Ashtanga Yoga; it calms the mind and improves focus"),
                 ("Name some pranayamas",
                  key("Anuloma Viloma, Ujjayi, Sitkari and Sheetali")),
                 ("Name some hasta mudras",
                  key("Prana, Apana and Prithvi") + " mudra"),
                 ("What is Bindu Trataka?",
                  "a " + key("kriya (cleansing)") + " — staring at a small dot without blinking"))),
        tip("Om Dhyana:", "after Trataka, chant 'Om' slowly and feel the vibration, then sit quietly in silence.")))
    s.append(card(9, "Krida Yoga games", "177",
        answers((("In Akkad Bakkad, what do you say for a multiple of 3?",
                  key("'Akkad'") + " instead of the number (3, 6, 9...)"),
                 ("...and for a multiple of 5?",
                  key("'Bakkad'") + " instead of the number (5, 10, 20...)"),
                 ("...and for a multiple of both 3 and 5?",
                  key("'Akkad Bakkad'") + " (15, 30...)"),
                 ("In the Yama-Niyama-Asana game?",
                  "answer quickly — if the leader says 'Ahimsa' you say " + key("'Yama'")))),
        tip("Play and learn:", "Krida Yoga uses playful games to help us remember the ideas of yoga.")))
    s.append(card(10, "Think, journal and identify", "106",
        own("Yoga has many Think-and-Answer questions, journals to keep (your daily routine, Prana Mudra, Om "
            "Dhyana) and 'Can you identify these Karma, Gyana and Bhakti Yogis?' picture tasks. These are your "
            "own reflections and observations — write them yourself and identify the people from the pictures "
            "and clues in your book.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Basic Motor Movements.pdf",
         title="Basic Motor Movements", unit="Khel Yoga &middot; Basic Motor Movements", build=ch1),
    dict(number=2, file="02 - Our Games (Local and Traditional Games).pdf",
         title="Our Games", unit="Khel Yoga &middot; Local and Traditional Games", build=ch2),
    dict(number=3, file="03 - Yoga (Yoga for Daily Life, Yoga Sadhana).pdf",
         title="Yoga", unit="Khel Yoga &middot; Yoga for Daily Life and Sadhana", build=ch3),
]
