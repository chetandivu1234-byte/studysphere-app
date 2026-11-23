"""Class 7 Physical Education and Well Being — "Khel Yatra" (English): solution cards.

Khel Yatra is an ACTIVITY book: games, fitness, sport skills and yoga that the
child performs. So many items are the child's own activity and are marked as
own-answers ("Do this activity / your own answer."). Where the book states facts
— fitness concepts, the names of sport skills, yoga limbs, asanas and their
benefits, and safety/well-being guidance — the cards give those facts. No
specific answer is invented for a do-it or open task.

SOURCE OF TRUTH / FLAG FOR THE REVIEWER
---------------------------------------
The official NCERT PDFs are geky101–geky106 (Reprint 2026-27). During authoring,
NCERT's server served ONLY the Yoga PDF (geky106, 14 MB); the five other chapter
PDFs (geky101–geky105, 46–88 MB each) kept returning the load-shedding 302 (and
connection resets) across 150+ retries and could NOT be downloaded.

  * Chapter 6 (Yoga) is written from its REAL pages (geky106, pp. 153–214).
  * Chapters 1–5 are written WITHOUT their chapter PDFs. Their content is grounded
    in (a) the official Suggestive Annual Session Plan printed INSIDE the Yoga PDF
    (pp. 223–226, geky106), which names every Unit 1–5 activity and every
    Badminton / Football / Kabaddi fundamental skill character-for-character, and
    (b) well-established, textbook-standard facts of those sports and of physical/
    motor fitness. All do-it technique is marked own(). THESE FIVE CHAPTERS ARE
    FLAGGED for the human reviewer to verify/refine once the chapter PDFs are
    available (fitness-test numbers and any book-specific wording in particular).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Unit 1: Foundational Basis of Physical Education and Well-being
# FLAGGED: chapter PDF (geky101) could not be downloaded. Written from the Unit 1
# activity list in the Session Plan (The Ball Progression Game, Ghorpadiche
# Shepoot, Nalugu Rallu Ata, Gidhada Gudkavan, Stand Up Speak Out, Harassment
# Prevention Skit) and standard, uncontroversial well-being facts.
def ch1():
    s = []
    s.append(card(1, "Physical education and well-being", "Unit 1",
        answers((("What does physical education look after?",
                  "our whole self — both the " + key("body and the mind")),
                 ("Well-being means...",
                  "feeling " + key("good and healthy") + " in body and mind"),
                 ("Good health and well-being have many sides —",
                  key("physical, mental, emotional and social")))),
        tip("The foundation:", "physical education builds a strong body and a calm, happy mind, so we can learn, play and get along with others.")))
    s.append(card(2, "Move every day, play fair and safe", "Unit 1",
        answers((("Why should we be active and play every day?",
                  "it keeps the body " + key("fit") + " and the mind " + key("calm and happy")),
                 ("How should games on the ground be?",
                  key("safe and fair") + " for everyone"),
                 ("The best way to handle a tough moment in a game is to...",
                  "stay " + key("calm") + " and respect your teammates and opponents"))),
        tip("Play fair:", "caring for everyone, following the rules and keeping the game safe makes play fun for all.")))
    s.append(card(3, "Say no to bullying and harassment", "Unit 1",
        answers((("What should you do if you see or face bullying?",
                  "learn to " + key("identify") + " it and " + key("speak up") + " — tell a trusted adult"),
                 ("What is the 'Stand Up, Speak Out' activity about?",
                  "learning to " + key("speak up") + " against bullying and unfair behaviour"),
                 ("What should you do about harassment?",
                  key("identify") + " it and " + key("report") + " it to a teacher or trusted elder"))),
        tip("Tell a trusted adult:", "if you see or face bullying or harassment, speaking up and reporting it keeps everyone safe.")))
    s.append(card(4, "Games and activities in this unit", "Unit 1",
        own("Unit 1 has games and role-plays to do with your class — like The Ball Progression Game, Ghorpadiche "
            "Shepoot, Nalugu Rallu Ata, Gidhada Gudkavan, Stand Up Speak Out and the Harassment Prevention Skit. "
            "Play and act them out with your teacher, then use the self-assessment pages to reflect on how calm, "
            "safe, fair and caring you were — those honest reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Unit 2: Physical and Motor Fitness
# FLAGGED: chapter PDF (geky102) could not be downloaded. The health-related vs
# skill-related fitness components below are the standard PE classification named
# by the chapter title; the exact fitness-test procedures/numbers in this grade
# were NOT verified and are left as own() / general.
def ch2():
    s = []
    s.append(card(1, "Two kinds of fitness", "Unit 2",
        answers((("What is physical (health-related) fitness?",
                  "fitness that keeps the " + key("body healthy") + " — endurance, strength and flexibility"),
                 ("What is motor (skill-related) fitness?",
                  "fitness that helps us " + key("move and play skilfully") + " — speed, agility, balance and coordination"),
                 ("Why do we need both?",
                  "health-related fitness keeps us well; skill-related fitness helps us " + key("perform") + " in games and sport"))),
        tip("Fitness has two sides:", "one keeps the body healthy, the other helps us move well — a good athlete trains both.")))
    s.append(card(2, "The parts of physical (health-related) fitness", "Unit 2",
        answers((("Cardiovascular endurance is...",
                  "the stamina of the " + key("heart and lungs") + " — to keep going without tiring"),
                 ("Muscular strength and endurance are...",
                  "how " + key("strong") + " your muscles are and how long they can keep working"),
                 ("Flexibility is...",
                  "how far your " + key("joints and muscles") + " can stretch and move"),
                 ("Body composition is...",
                  "the balance of " + key("muscle, bone and fat") + " that makes up a healthy body"))),
        tip("Health first:", "these parts of fitness keep the whole body working well, day after day.")))
    s.append(card(3, "The parts of motor (skill-related) fitness", "Unit 2",
        answers((("Speed is...",
                  "how " + key("fast") + " you can move"),
                 ("Agility is...",
                  "how quickly you can " + key("change direction") + " under control"),
                 ("Balance is...",
                  "staying " + key("steady") + " whether still or moving"),
                 ("Coordination is...",
                  "making the body parts " + key("work together") + " smoothly — like the eye and hand"))),
        tip("Skills to play:", "speed, agility, balance and coordination are what make games and sport look easy.")))
    s.append(card(4, "Eat well to stay fit", "Unit 2",
        answers((("Why do we need good food to be fit?",
                  "food gives the body " + key("energy") + " to move, play and grow"),
                 ("What is a healthy way to eat?",
                  "a " + key("balanced diet") + " — grains, vegetables, fruits, milk and protein, with plenty of water"))),
        tip("Food for Health:", "fitness and healthy eating go together — good food fuels an active body.")))
    s.append(card(5, "Test, set a goal and improve", "Unit 2",
        own("In this unit you take part in activities and fitness tasks like Set It Up Knock It Down, Dhaan Ki Bori, "
            "the Skipping Race and Atya-patya, and you record your own fitness results. Write down your Baseline, set "
            "a Goal to improve, then Retest and compare — these numbers and reflections are your own. (Flag: the exact "
            "fitness-test procedures for this grade were not available during authoring.)")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Unit 3: Fundamental Skills of Sports — Badminton
# FLAGGED: chapter PDF (geky103) could not be downloaded. Skill NAMES are taken
# character-for-character from the Session Plan (pp. 224–225 of geky106);
# descriptions use well-established badminton technique. Do-it marked own().
def ch3():
    s = []
    s.append(card(1, "The fundamental skills of Badminton", "Unit 3",
        answers((("Which skills does this unit teach?",
                  key("grip (forehand and backhand), air toss, footwork, serves, lifts, drives, and the overhead clear and drop")),
                 ("Badminton is played by...",
                  "hitting a " + key("shuttle") + " over the net with a racket, so it lands in the opponent's court"))),
        tip("A game of control:", "badminton builds speed, agility and a quick, accurate racket hand.")))
    s.append(card(2, "Grip and air toss", "Unit 3",
        answers((("How do you hold the racket for a forehand?",
                  "with the " + key("forehand (shake-hands) grip")),
                 ("How do you hold it for a backhand?",
                  "with the " + key("backhand (thumb-up) grip")),
                 ("What is the air toss for?",
                  "tossing and hitting the shuttle in the air to practise " + key("timing and contact")))),
        tip("Start with the grip:", "a correct, relaxed grip is the base of every badminton stroke.")))
    s.append(card(3, "Serves", "Unit 3",
        answers((("What is a forehand high serve?",
                  "a serve hit " + key("high and deep") + " to the back of the court"),
                 ("What is a low serve (forehand or backhand)?",
                  "a serve sent " + key("just over the net") + " to land near the front service line"),
                 ("Why learn different serves?",
                  "to start the rally and " + key("keep the opponent guessing")))),
        tip("Serve to start:", "every rally begins with a serve, so an accurate serve is a big advantage.")))
    s.append(card(4, "Lifts, drives and overhead strokes", "Unit 3",
        answers((("What is a lift?",
                  "an " + key("underarm") + " stroke that sends the shuttle high to the back court"),
                 ("What is a drive?",
                  "a " + key("flat, fast") + " stroke that travels straight over the net"),
                 ("What are the overhead clear and drop?",
                  "the clear sends the shuttle " + key("high to the back") + "; the drop falls " + key("gently just over the net")))),
        tip("Mix your shots:", "changing between clears, drops and drives moves your opponent around the court.")))
    s.append(card(5, "Footwork and match practice", "Unit 3",
        own("You practise badminton footwork and then play a Badminton Match with your class. How well you grip, "
            "serve, move your feet and place your strokes is something you build up with practice and your teacher "
            "assesses — do your best in each game.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Unit 4: Fundamental Skills of Sports — Football
# FLAGGED: chapter PDF (geky104) could not be downloaded. Skill NAMES are taken
# character-for-character from the Session Plan (pp. 224–225 of geky106);
# descriptions use well-established football technique. Do-it marked own().
def ch4():
    s = []
    s.append(card(1, "The fundamental skills of Football", "Unit 4",
        answers((("Which skills does this unit teach?",
                  key("kicking and passing, receiving and trapping, dribbling, feinting, interception, tackling and goalkeeping")),
                 ("The aim of football is to...",
                  key("score a goal") + " by putting the ball into the other team's goal, while defending your own"))),
        tip("A fast team game:", "football mixes running, passing and teamwork, so players must work together.")))
    s.append(card(2, "Kicking and passing", "Unit 4",
        answers((("How do you make an accurate short pass?",
                  "kick with the " + key("inside of the foot")),
                 ("What is passing the rolling ball?",
                  "passing a ball that is " + key("moving") + " along the ground to a teammate"),
                 ("What is passing the ball in the air?",
                  "a " + key("lofted") + " pass that travels over the ground to reach a teammate further away"))),
        tip("Inside of the foot:", "it gives the most control and accuracy for short passes.")))
    s.append(card(3, "Receiving, trapping and dribbling", "Unit 4",
        answers((("How do you receive a pass?",
                  "cushion the ball with the " + key("inside of the foot") + " so it stays close"),
                 ("What is step trapping?",
                  "using the " + key("sole of the foot") + " to stop and control the ball"),
                 ("What is dribbling?",
                  "moving with the ball under " + key("close control") + " using gentle touches"),
                 ("What is feinting?",
                  "a " + key("fake move") + " of the body to get past an opponent"))),
        tip("Keep it close:", "good control means the ball stays near your feet, ready for the next move.")))
    s.append(card(4, "Defending and goalkeeping", "Unit 4",
        answers((("What is interception?",
                  "cutting off the other team's pass to " + key("win the ball")),
                 ("What is front block tackling?",
                  "blocking the ball with the foot " + key("face to face") + " to take it from an opponent"),
                 ("What is the goalkeeper's job?",
                  "to " + key("defend the goal") + " and stop the ball from going in"))),
        tip("Defend as a team:", "intercepting, tackling and good goalkeeping all stop the other team from scoring.")))
    s.append(card(5, "Drills and the match", "Unit 4",
        own("You practise football through the Pass and Move Relay Drill and then play a 5-a-side Match with your "
            "class. Your passing, trapping, dribbling and teamwork grow with practice and are assessed by your "
            "teacher — try your best and enjoy the game.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Unit 5: Fundamental Skills of Sports — Kabaddi
# FLAGGED: chapter PDF (geky105) could not be downloaded. Skill NAMES are taken
# character-for-character from the Session Plan (pp. 225–226 of geky106);
# descriptions use well-established kabaddi rules. Do-it marked own().
def ch5():
    s = []
    s.append(card(1, "The fundamental skills of Kabaddi", "Unit 5",
        answers((("Which skills does this unit teach?",
                  key("raiding foot work, hand touch, toe touch and kick") + " (for raiders), and the holds — "
                  + key("ankle, thigh, knee, wrist, waist and chain holds") + " (for defenders)"),
                 ("How is Kabaddi played?",
                  "a " + key("raider") + " enters the other half, tries to touch defenders and return, while the "
                  + key("defenders") + " try to hold and stop the raider"))),
        tip("A game of breath and courage:", "Kabaddi builds speed, strength, agility and quick thinking.")))
    s.append(card(2, "Raiding skills", "Unit 5",
        answers((("What is raiding foot work?",
                  "quick, balanced " + key("foot movement") + " that lets the raider dart in and get back safely"),
                 ("What are the hand touch and toe touch?",
                  "touching a defender with the " + key("hand") + " or with the " + key("toe") + " to score, then escaping"),
                 ("What is the kick?",
                  "a quick " + key("leg touch") + " that reaches a defender from a distance"))),
        tip("Touch and return:", "a raider must touch a defender and cross back over the line to score a point.")))
    s.append(card(3, "Holds — the defenders' skills", "Unit 5",
        answers((("What are the ankle, thigh and knee holds?",
                  "grips on the raider's " + key("ankle, thigh or knee") + " to stop them returning"),
                 ("What are the wrist and waist holds?",
                  "holding the raider's " + key("wrist or waist") + " to keep them in the defenders' half"),
                 ("Why do defenders use holds?",
                  "to " + key("stop the raider") + " from crossing back before time runs out"))),
        tip("Hold and trap:", "a strong, well-timed hold wins the raider for the defending team.")))
    s.append(card(4, "The chain-hold", "Unit 5",
        answers((("What is a chain-hold?",
                  "defenders " + key("link together") + ", holding hands or arms, to trap the raider as a team"),
                 ("What does the chain-hold need most?",
                  key("teamwork") + " — the defenders must move and hold together"))),
        tip("Together is stronger:", "a chain-hold shows that in Kabaddi defenders win by working as one team.")))
    s.append(card(5, "Practise and play", "Unit 5",
        own("You practise each raiding skill and hold, then play a Kabaddi Game with your class. How well you do your "
            "raiding foot work, touches and holds grows with practice and is assessed by your teacher — do your best "
            "and play safely.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Unit 6: Yoga  (written from the REAL pages of geky106, Reprint 2026-27, pp. 153–214)
def ch6():
    s = []
    s.append(card(1, "Yoga for daily life", "154",
        answers((("The word 'Yoga' comes from the Sanskrit root 'Yuj', which means...",
                  key("to join, to unite or to integrate") + " — the union of body, mind and inner self"),
                 ("How does the Bhagavad Gita define Yoga?",
                  key("'Yogah Karmasu Kaushalam'") + " — Yoga is skill in action"),
                 ("How does Yoga help us grow?",
                  key("physically, mentally, emotionally and socially")))),
        tip("Balance and harmony:", "regular Yoga builds a stronger body, a calmer mind and more balanced emotions.")))
    s.append(card(2, "Pancha Kosha — the five sheaths", "158",
        answers((("Annamaya Kosha is the...",
                  key("physical sheath") + " — our body, made from the food we eat"),
                 ("Pranamaya Kosha is the...",
                  key("energy sheath") + " — powered by Prana (life energy) from breathing"),
                 ("Manomaya Kosha is the...",
                  key("mind sheath") + " — our thoughts and feelings"),
                 ("Vijnanamaya Kosha is the...",
                  key("wisdom sheath") + " — right and wrong, decisions and understanding"),
                 ("Anandamaya Kosha is the...",
                  key("bliss sheath") + " — the innermost source of pure joy"))),
        tip("Five layers:", "the Pancha Kosha (from the Taittiriya Upanishad) are the five layers of our existence, like the layers of an onion.")))
    s.append(card(3, "Ashtanga Yoga — the eight limbs", "160",
        answers((("Who gave us Ashtanga Yoga?",
                  key("Maharshi (Mahashri) Patanjali")),
                 ("What are the eight limbs?",
                  key("Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi")),
                 ("What is Samadhi?",
                  "the " + key("state of ultimate joy and bliss") + " — the highest goal of Yoga"))),
        tip("Eight steps:", "'Ashtanga' means 'eight limbs' — eight steps on the path of Yoga, from Yama to Samadhi.")))
    s.append(card(4, "The five Yamas (social discipline)", "162",
        answers((("Ahimsa",
                  key("non-violence") + " — being kind to all living beings"),
                 ("Satya",
                  key("truth") + " — always telling the truth and being honest"),
                 ("Asteya",
                  key("non-stealing") + " — not taking what belongs to others"),
                 ("Brahmacharya",
                  key("self-control")),
                 ("Aparigraha",
                  key("non-greed") + " — not being greedy"))),
        tip("How we treat others:", "the Yamas are moral rules that guide our behaviour with other people and living things.")))
    s.append(card(5, "The five Niyamas (personal discipline)", "162",
        answers((("Sauhca",
                  key("cleanliness")),
                 ("Santosha",
                  key("contentment") + " — being happy with what we have"),
                 ("Tapas",
                  key("self-discipline") + " and determination to achieve"),
                 ("Swadhyaya",
                  key("self-study")),
                 ("Ishwara Pranidhana",
                  key("recognising the divinity") + " within and around us — the Niyama studied in this grade"))),
        tip("How we care for ourselves:", "the Niyamas are good personal habits that help us take care of ourselves and become better people.")))
    s.append(card(6, "Warm-ups and Surya Namaskara", "166",
        answers((("What is Sukshma Vyayama?",
                  "gentle " + key("subtle/micro exercises") + " that loosen the joints — fingers, wrists, elbows, shoulders and neck"),
                 ("What is Shithilikarana Vyayama?",
                  key("loosening exercises") + " — forward-backward bending, side bending and twisting of the spine"),
                 ("What is Surya Namaskara?",
                  "a " + key("sequence of yoga poses") + " to greet the sun; it combines Asana, Pranayama and mantras"))),
        tip("Warm up first:", "always warm up with Sukshma and Shithilikarana Vyayama before asanas to avoid injury.")))
    s.append(card(7, "Asanas — yoga postures", "179",
        answers((("What does the word 'asana' mean?",
                  "a " + key("comfortable, steady posture")),
                 ("Which asanas do you learn in this grade?",
                  key("Utkatasana") + " (standing/chair), " + key("Gomukhasana") + " (sitting/cow's face), "
                  + key("Sarala Dhanurasana") + " (prone/bow), and " + key("Sarvangasana and Matsyasana") + " (supine)"),
                 ("When should asanas be done?",
                  "in the morning on an " + key("empty stomach") + ", slowly and without strain"))),
        tip("Queen of asanas:", "Sarvangasana (the shoulder stand) is called the Queen of Asanas because it influences all parts of the body.")))
    s.append(card(8, "Breathing and Pranayama", "196",
        answers((("What is Pranayama?",
                  "the " + key("control of our breath") + " ('Prana' = vital energy, 'Yama' = to control or extend)"),
                 ("What is Nadishuddhi Pranayama?",
                  "alternate-nostril breathing that " + key("balances the flow of Prana") + " and cleans the energy channels"),
                 ("What is Bhramari Pranayama?",
                  "breathing out with a low " + key("humming sound") + " like a bee — it calms the mind"),
                 ("What is Bhastrika Pranayama?",
                  key("'bellows' breathing") + " — deep, strong breaths that strengthen the lungs"))),
        tip("Breathe through the nose:", "in Pranayama we always breathe gently and naturally through the nose, never with jerks.")))
    s.append(card(9, "Mudra, Pratyahara, Dharana, Dhyana and Krida Yoga", "201",
        answers((("What is Jnana Mudra?",
                  "a hand gesture that " + key("calms the mind") + " — thumb and index fingertips gently touching"),
                 ("What is Pratyahara?",
                  "the 5th limb — " + key("mastery over the senses") + ", turning the focus inward"),
                 ("What is Dharana?",
                  key("single-point concentration") + " — for example Jatru Trataka, gazing at the tip of the thumb"),
                 ("What is Dhyana?",
                  key("meditation") + " — the calm, still state that grows out of deep concentration"),
                 ("What is Krida Yoga?",
                  "learning Yoga through " + key("games") + ", like 'Yoga of Reflection' where partners mirror each other's poses"))),
        tip("Focus and calm:", "Dharana and Dhyana help you concentrate in school, stay calm in exams and feel peaceful.")))
    s.append(card(10, "Riddles, journals and self-practice", "211",
        own("Yoga has many do-it tasks: make your own daily yoga plan for each Kosha, keep a gratitude journal, "
            "solve the asana and pranayama riddles (the chair pose is Utkatasana, the cow's-face pose is Gomukhasana, "
            "the bow pose is Sarala Dhanurasana, the shoulder stand is Sarvangasana, the fish pose is Matsyasana; the "
            "buzzing-bee breath is Bhramari and the channel-cleaning breath is Nadishuddhi), and tick the practices "
            "you can do yourself. The plan, journal and self-assessment are your own — write them using your book.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Foundational Basis of Physical Education and Well-being.pdf",
         title="Foundational Basis of Physical Education and Well-being",
         unit="Khel Yatra &middot; Foundational Basis of Physical Education and Well-being", build=ch1),
    dict(number=2, file="02 - Physical and Motor Fitness.pdf",
         title="Physical and Motor Fitness",
         unit="Khel Yatra &middot; Physical and Motor Fitness", build=ch2),
    dict(number=3, file="03 - Fundamental Skills of Sports — Badminton.pdf",
         title="Fundamental Skills of Sports — Badminton",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Badminton", build=ch3),
    dict(number=4, file="04 - Fundamental Skills of Sports — Football.pdf",
         title="Fundamental Skills of Sports — Football",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Football", build=ch4),
    dict(number=5, file="05 - Fundamental Skills of Sports — Kabaddi.pdf",
         title="Fundamental Skills of Sports — Kabaddi",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Kabaddi", build=ch5),
    dict(number=6, file="06 - Yoga.pdf",
         title="Yoga", unit="Khel Yatra &middot; Yoga", build=ch6),
]

SOLUTIONS = CHAPTERS
