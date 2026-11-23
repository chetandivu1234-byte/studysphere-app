"""Class 8 Physical Education and Well Being — "Khel Yatra" (English): solution cards.

Khel Yatra is an ACTIVITY book: games, fitness, sport skills and yoga that the
child performs. So many items are the child's own activity and are marked as
own-answers ("Do this activity / your own answer."). Where the book states facts
— fitness and BMI, the named sport skills of athletics, table tennis and
volleyball, the yoga texts, limbs, asanas, pranayama and well-being guidance —
the cards give those facts. No specific answer is invented for a do-it or open
task, and no poem, prose, shloka or mantra line is reproduced verbatim.

SOURCE OF TRUTH
---------------
All six chapters are written from the REAL official NCERT pages (Reprint
2026-27): heky101 (Unit 1, pp. 7-34), heky102 (Unit 2, pp. 35-56), heky103
(Unit 3 Athletics, pp. 57-92), heky104 (Unit 4 Table Tennis, pp. 93-134),
heky105 (Unit 5 Volleyball, pp. 135-166) and heky106 (Unit 6 Yoga, pp. 167-229).
Each PDF was downloaded in 8 MB HTTP byte-range windows (NCERT load-sheds full
GETs of these image-heavy files), concatenated, validated as %PDF with the exact
page count, and the pages were read to verify every fact below.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Unit 1: Foundations of Physical Education and Well-being (heky101, real pages)
def ch1():
    s = []
    s.append(card(1, "Physical education meets science", "8",
        answers((("What does this unit connect physical activity with?",
                  "our " + key("personal growth") + " — fitness, mental resilience, teamwork and safety"),
                 ("Which science ideas does it link to movement?",
                  "ideas from " + key("physics and biology") + " — balance, force, motion, gravity, and the muscles, bones, breathing and blood"),
                 ("What qualities do physical challenges build?",
                  key("motivation, courage and discipline")))),
        tip("Body and science together:", "the activities let us feel physics and biology at work in our own moving body.")))
    s.append(card(2, "Stand up to bullying", "12",
        answers((("Who is the 'bully'?",
                  "the one " + key("doing the act of bullying")),
                 ("Who is the 'target'?",
                  "the " + key("victim") + " of bullying"),
                 ("Who is a 'bystander'?",
                  "someone who " + key("observes") + " bullying"),
                 ("Who is an 'upstander'?",
                  "a bystander who chooses to " + key("take action") + " and stop it"))),
        tip("Be an upstander:", "in Baraf Pani the upstander stops the bully by saying “Stop, that's not okay!” and bystanders free a victim with “You're not alone!”")))
    s.append(card(3, "Motion, units and the body's systems", "18",
        answers((("Name the three kinds of motion in the relay.",
                  key("linear") + " (running), " + key("rotational") + " (spinning) and " + key("projectile") + " (throwing)"),
                 ("Which two unit systems are used to measure?",
                  key("SI units") + " (metres, seconds) and " + key("CGS units") + " (centimetres, gram-seconds)"),
                 ("How does heat pass between a warm object and the skin?",
                  "by " + key("conduction") + " — direct contact"),
                 ("What makes up the musculoskeletal system?",
                  key("bones, muscles and joints") + " working together to move us"))),
        tip("Science in play:", "running, spinning, throwing and heat transfer let children measure and feel real physics in the field.")))
    s.append(card(4, "Breathing, muscles and fitness", "22",
        answers((("Why do breathing and pulse rates rise during hard exercise?",
                  "the body needs more " + key("oxygen") + " to make energy for the muscles"),
                 ("Where can you feel your pulse?",
                  "at the " + key("radial artery") + " on the wrist"),
                 ("How does the body adapt to training?",
                  "bones and muscles grow " + key("stronger") + " with resistance, and " + key("rest") + " lets muscles repair and grow"))),
        tip("Train and rest:", "fitness improves when hard work is balanced with recovery, so the body can rebuild.")))
    s.append(card(5, "The Unit 1 games and self-assessment", "33",
        own("Unit 1 is played through activities — Horse Vault Race, Progressive Mass Drill, Baraf Pani, Char Tali, "
            "Conduction Relay, Motion-in-Action Relay, Breathing in Action, Flex and React Challenge, Move Like a "
            "Machine and Adapt and Achieve. Play them with your class, record your own breathing, pulse and motion "
            "readings, then tick the self-assessment statements honestly — those readings and reflections are your own.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Unit 2: Physical and Motor Fitness (heky102, real pages)
def ch2():
    s = []
    s.append(card(1, "What this unit builds", "35",
        answers((("What does Unit 2 focus on?",
                  "improving " + key("fitness") + ", building mental toughness, teamwork and " + key("safety")),
                 ("Which two health ideas does it teach you to measure?",
                  "the " + key("classification of obesity") + " and the " + key("Body Mass Index (BMI)")))),
        tip("Fitness with understanding:", "you play fitness games and also learn to measure your own body and set goals.")))
    s.append(card(2, "Body Mass Index (BMI)", "54",
        answers((("What is the formula for BMI?",
                  key("BMI = weight (kg) &divide; height (m) &times; height (m)")),
                 ("A BMI below 18.5 means...",
                  key("underweight")),
                 ("A 'normal' BMI is in the range...",
                  key("18.5 to 24.9")),
                 ("A BMI of 25 to 29.9 means...",
                  key("overweight") + "; 30 and above is in the obese classes"))),
        tip("Know your number:", "BMI uses height and weight to show a healthy-weight range; use it to plan a healthy month, not to judge anyone.")))
    s.append(card(3, "The parts of fitness you test", "55",
        answers((("Which test is used for agility?",
                  "the " + key("T-Test")),
                 ("How is cardiovascular endurance tested?",
                  "a " + key("600-m run/walk") + " or the " + key("3-minute step test")),
                 ("How is flexibility tested?",
                  "the " + key("sit-and-reach") + " test"),
                 ("Which tests check speed and balance?",
                  "the " + key("50-metre sprint") + " (speed) and the " + key("stork balance") + " (balance)"))),
        tip("Test, set a goal, retest:", "record a baseline, set a goal to improve, then retest to see your progress.")))
    s.append(card(4, "Working together", "52",
        answers((("What is the 'core' of the body?",
                  "the trunk muscles — like the " + key("abdominals and lower-back muscles") + " — that hold us steady"),
                 ("What is social loafing?",
                  "putting in " + key("less effort in a group") + " than when working alone"),
                 ("What is social facilitation?",
                  "the way people often " + key("perform better when others are present")))),
        tip("Give your full effort:", "a team does best when everyone pulls their weight, not just a few.")))
    s.append(card(5, "The Unit 2 games and your fitness record", "55",
        own("Unit 2 is played through games — Crawl to the Front, Rock-Paper-Championship Run, Modified Triathlon, "
            "Pass Sit and Score, Crab Crawl Ball Relay, Hitting Running Target Game, Kick Volleyball, Ropeless Tug of "
            "War and Swasthya Daud. Do the fitness tests, write your baseline, set a goal, retest and reflect on which "
            "area improved most — your BMI, your test scores and these reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Unit 3: Fundamental Skills of Sports — Athletics (heky103, real pages)
def ch3():
    s = []
    s.append(card(1, "What is athletics?", "57",
        answers((("Athletics is also known as...",
                  key("Track and Field")),
                 ("Its events are classified as...",
                  key("track events, field events and combined events")),
                 ("The fundamental skills of athletics are...",
                  key("running, jumping and throwing")))),
        tip("The oldest sport:", "athletics trains strength, speed, endurance, agility, flexibility and coordination all at once.")))
    s.append(card(2, "Starting and finishing a race", "59",
        answers((("Which start do you learn in this grade?",
                  "the " + key("crouch (sitting) start") + ", used for races up to 400 m"),
                 ("What are the commands for a sprint start?",
                  key("“On your marks”, “Set”") + " and then " + key("“Go”")),
                 ("What is the other kind of start, for longer races?",
                  "the " + key("standing start")),
                 ("Name the ways to finish a close race.",
                  "the " + key("run through") + ", the " + key("lunge") + " and the " + key("shoulder shrug")))),
        tip("A fast start:", "a quick reaction and a powerful push off the blocks give the best start to a sprint.")))
    s.append(card(3, "Jumping events", "70",
        answers((("What are the four phases of a jump?",
                  key("approach run, take-off, flight and landing")),
                 ("Which flight techniques of the long jump do you learn?",
                  "the " + key("sail") + " and the " + key("hang") + " (hitch-kick is not learnt this grade)"),
                 ("Which high-jump technique do you learn this grade?",
                  "the " + key("straddle") + " (not the Fosbury Flop)"),
                 ("How should you land in the long jump?",
                  "feet first with " + key("bent knees") + " and the body leaning forward, to avoid losing distance"))),
        tip("Power and control:", "a good jump needs a fast, controlled approach and a strong, well-timed take-off.")))
    s.append(card(4, "Throwing — the shot put", "89",
        answers((("Which throwing event is practised in this unit?",
                  "the " + key("shot put") + " (practised with the ‘Putting Ball’ activity)"),
                 ("How do you hold the ball to 'put' it?",
                  "rest it " + key("near the neck") + " and lock it, then push it away"),
                 ("What body action adds power to the put?",
                  key("extending the leg and lifting the chest") + " as you release"))),
        tip("A push, not a throw:", "the shot is 'put' (pushed) from the neck, using the whole body for power.")))
    s.append(card(5, "The Athletics activities", "66",
        own("Unit 3 is practised through activities — Crouch/Sitting Start, Chase and Tag, Reaction Game, Long Jump, "
            "Standing Broad Jump, Hopping, Making an Arch, Landing, High Jump, Heading Suspended Ball, Trikona Kainchi "
            "Kuda and Putting Ball. How well you start, run, jump and put the ball grows with practice and is assessed "
            "by your teacher — do your best, and your circle-time reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Unit 4: Fundamental Skills of Sports — Table Tennis (heky104, real pages)
def ch4():
    s = []
    s.append(card(1, "The game of table tennis", "93",
        answers((("Table tennis is played on...",
                  "a wooden table with a dark, matte top " + key("divided by a net")),
                 ("What was table tennis earlier called?",
                  key("Ping-Pong") + " and " + key("Gossima")),
                 ("Who makes the laws of the game?",
                  "the " + key("International Table Tennis Federation") + " (fifteen basic laws)"))),
        tip("A game of quick reflexes:", "a 40+ mm ball and a small racquet make table tennis one of the fastest racquet games in the world.")))
    s.append(card(2, "Grip and footwork", "94",
        answers((("What are the two ways to grip the racquet?",
                  "the " + key("shakehand grip") + " and the " + key("penhold grip")),
                 ("Which grip is more common worldwide?",
                  "the " + key("shakehand grip")),
                 ("Name the types of footwork.",
                  key("side-to-side") + " (shuffle), " + key("in-and-out") + " (front-back) and " + key("pivot") + " footwork"))),
        tip("Grip first:", "a correct, loose grip and quick footwork are the base of every table-tennis stroke.")))
    s.append(card(3, "Pushes, drives, topspin and the smash", "101",
        answers((("What is a push, and when is it used?",
                  "a " + key("defensive stroke") + " that returns short, low balls with " + key("backspin")),
                 ("What is a drive?",
                  "an " + key("attacking stroke") + " hit with speed and control, with a light topspin"),
                 ("What does a topspin stroke do to the ball?",
                  "gives it " + key("forward spin") + " so it dips and speeds up after bouncing"),
                 ("When is the smash used?",
                  "to score with a fast, powerful hit when the opponent returns a " + key("high ball")))),
        tip("Defend and attack:", "the push defends; the drive, topspin and smash attack — a player learns both.")))
    s.append(card(4, "Serving the ball", "107",
        answers((("How is a legal serve started?",
                  "the ball rests on an " + key("open, flat, stationary palm")),
                 ("How high must the ball be tossed to serve?",
                  "at least " + key("16 cm (6 inches)") + " near vertical"),
                 ("What is a topspin service?",
                  "an attacking serve that makes the ball " + key("dip and bounce aggressively")),
                 ("What is a backspin service?",
                  "a defensive serve that makes the ball " + key("slow down after bouncing")))),
        tip("Start the rally well:", "many points are won on the serve, so a legal, well-placed serve is a big advantage.")))
    s.append(card(5, "Practise and play", "132",
        own("You practise each table-tennis skill through lead-up games and then play the Table Tennis Game — a game "
            "of five points using all the skills you have learned. How well you grip, move, push, drive, serve, "
            "topspin and smash grows with practice and is assessed by your teacher — do your best, and the circle-time "
            "discussions and the 'Explore' task (finding famous players) are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Unit 5: Fundamental Skills of Sports — Volleyball (heky105, real pages)
def ch5():
    s = []
    s.append(card(1, "The game of volleyball", "135",
        answers((("How many players does each team have on court?",
                  key("six") + " players"),
                 ("What are the specialised roles?",
                  key("spikers, setters, blockers and liberos")),
                 ("How many touches may a team take to return the ball?",
                  "up to " + key("three touches") + " (a block touch is not counted)"),
                 ("Which basic skills does this unit teach?",
                  key("serving, passing, setting, spiking, blocking and digging")))),
        tip("A team of six:", "the aim is to send the ball over the net so it lands in the opponent's court.")))
    s.append(card(2, "Passing the ball", "136",
        answers((("What is the underhand pass also called?",
                  "the " + key("bump, dig or simple pass")),
                 ("How do the arms work in an underhand pass?",
                  "the " + key("forearms") + " make contact with " + key("locked (straight) elbows")),
                 ("When is the overhead pass used?",
                  "to " + key("set") + " the ball, or to receive it at face level"),
                 ("Where does the ball touch the hands in an overhead pass?",
                  "on the " + key("fingertips") + " (the thumbs and index fingers form a triangle), not the palms"))),
        tip("Call for it:", "when you take the ball, call “Mine!” loudly so teammates know.")))
    s.append(card(3, "Serving, setting and spiking", "142",
        answers((("How is an underhand serve hit?",
                  "with a " + key("closed fist") + " striking the " + key("bottom of the ball") + " in an upward, forward swing"),
                 ("How is an overhand serve hit?",
                  "toss the ball up and strike it with an " + key("overhead arm swing") + ", using the heel of the palm"),
                 ("What is setting (also called boosting)?",
                  "placing a " + key("high or low toss near the net") + " so the spiker can spike comfortably"),
                 ("What is a spike (also called a smash)?",
                  "forcefully striking the ball " + key("down into the opponent's court") + ", with a wrist snap at the top"))),
        tip("Whole-body power:", "bending the knees stores potential energy; extending the legs and arm releases it as kinetic energy for a strong hit.")))
    s.append(card(4, "Defending — block and dig", "155",
        answers((("What is a block?",
                  "a defensive move near the net that " + key("intercepts a spiked ball") + ", done solo or with another blocker"),
                 ("How should a blocker land?",
                  "with " + key("knees bent") + " so the feet absorb the impact"),
                 ("What is a dig?",
                  "a defensive skill using the " + key("forearms") + " to stop the ball touching the ground after a spike"),
                 ("In Ball Throw, how do players rotate after winning a serve?",
                  "each player rotates " + key("one position clockwise") + " before serving again"))),
        tip("Keep it alive:", "the block and the dig are the team's defence, keeping the rally going after an attack.")))
    s.append(card(5, "The volleyball activities and match", "164",
        own("You build volleyball through lead-up games and activities — Ball Rotation, Ace Accuracy Contest, Ball "
            "Throw and the 11-Point Match. The VB-12 task asks you to find the dimensions of a volleyball court, draw "
            "and label the diagram, and find the basic rules — do this from your book and a court near you. Your "
            "match play and these tasks are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Unit 6: Yoga (heky106, real pages, pp. 167-229)
def ch6():
    s = []
    s.append(card(1, "Yoga for daily life", "168",
        answers((("How does the Bhagavad Gita describe yoga?",
                  "as a " + key("state of balance") + " (samatvam yoga)"),
                 ("What does yoga balance in us?",
                  "our " + key("body, mind and inner self")),
                 ("Name some important yoga texts.",
                  key("Patanjali's Yoga Sutra, the Hatha Pradipika, the Gheranda Samhita") + ", the Bhagavad Gita and the Yoga Vasistha"),
                 ("How many limbs does Ashtanga Yoga have?",
                  key("eight") + " (Patanjali's Yoga Sutra teaches them)"))),
        tip("A balanced life:", "yoga is a holistic way of living — far more than just physical postures.")))
    s.append(card(2, "Yama and Niyama", "174",
        answers((("What are the five Yamas (how we treat others)?",
                  key("Ahimsa") + " (non-violence), " + key("Satya") + " (truth), " + key("Asteya") + " (non-stealing), "
                  + key("Brahmacharya") + " (moderation) and " + key("Aparigraha") + " (non-possessiveness)"),
                 ("What are the five Niyamas (how we care for ourselves)?",
                  key("Shaucha") + " (cleanliness), " + key("Santosha") + " (contentment), " + key("Tapas") + " (self-discipline), "
                  + key("Svadhyaya") + " (self-study) and " + key("Ishvara Pranidhana") + " (surrender to the divine)"),
                 ("What are the Arishadvargas?",
                  "the " + key("six enemies of the mind") + " — desire, anger, greed, attachment, arrogance and jealousy"))),
        tip("Good rules to live by:", "the Yamas guide how we treat the world; the Niyamas guide how we care for ourselves.")))
    s.append(card(3, "Warm-ups and Surya Namaskara", "181",
        answers((("What is Sukshma Vyayama?",
                  "gentle " + key("joint-loosening exercises") + " (the Pawanamuktasana series) for the toes, ankles, knees and hips"),
                 ("What is Sthula Vyayama?",
                  "more " + key("vigorous loosening exercises") + " — like Rekha gati, Hriday-gati and Urdhva-gati — that build stamina"),
                 ("How many asanas make up Surya Namaskara?",
                  key("twelve") + " postures, each greeting a name of the Sun"))),
        tip("Warm up first:", "always loosen the joints with Sukshma and Sthula Vyayama before the asanas, to avoid injury.")))
    s.append(card(4, "Asanas learnt this grade", "196",
        answers((("Which standing asanas do you learn?",
                  key("Virabhadrasana (Warrior Pose, Variation II)") + " and " + key("Garudasana (Eagle Pose)")),
                 ("Which sitting asanas do you learn?",
                  key("Pashchimottanasana, Parivritta Janu Shirshasana, Supta Vajrasana") + " and " + key("Utthita Padmasana")),
                 ("Which prone and supine asanas do you learn?",
                  key("Dhanurasana (Bow Pose)") + " (prone) and " + key("Pavanamuktasana (Wind-relieving Pose)") + " (supine)"),
                 ("How should asanas be practised?",
                  "slowly, on an " + key("empty stomach") + ", breathing through the nose, without strain"))),
        tip("Steady and comfortable:", "the Yoga Sutra says a posture should be steady and comfortable (sthira-sukham asanam).")))
    s.append(card(5, "Kriya and Pranayama", "211",
        answers((("What are the six cleansing kriyas (Shat Kriyas)?",
                  key("Neti, Dhouti, Basti, Nauli, Trataka") + " and " + key("Kapalabhati")),
                 ("What does Kapalabhati ('shining skull') involve?",
                  "active, rapid " + key("exhalation") + " with passive inhalation, to clear the head region"),
                 ("What new pranayamas do you learn this grade?",
                  key("Surya Bhedana") + " (right-nostril breathing) and " + key("Chandra Bhedana") + " (left-nostril breathing)"))),
        tip("Breathe through the nose:", "pranayama is gentle control of the breath, always done slowly and never forced.")))
    s.append(card(6, "Focusing the mind, and yoga games", "220",
        answers((("What is Pratyahara?",
                  "the 5th limb — " + key("withdrawing the senses") + " from distractions, like a tortoise drawing in its limbs"),
                 ("What is Dharana?",
                  key("holding the focus") + " on one object or point — practised here as Jyoti Trataka (gazing at a flame)"),
                 ("What is Dhyana?",
                  key("meditation") + " — a steady, unbroken flow of focus, like a smooth stream of oil"),
                 ("What is Krida Yoga?",
                  "learning yoga through " + key("games") + ", such as Namasmaranam and Ha-Ha-Ha"))),
        tip("Calm and focus:", "Pratyahara, Dharana and Dhyana train the mind to concentrate, which helps in study, sport and calm.")))
    s.append(card(7, "Your own yoga practice", "172",
        own("Yoga has many do-it and reflection tasks: write in your own words about the yoga texts and name a "
            "favourite scripture, make a 'clear thoughts' chart for your messy thoughts, apply a Yama or Niyama to "
            "real situations, keep practising the asanas and pranayama under your teacher, and play the Krida Yoga "
            "games. These practices, journals and self-assessments are your own — do them using your book, and never "
            "copy the Sanskrit prayers or shlokas; understand them in your own words.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Foundations of Physical Education and Well-being.pdf",
         title="Foundations of Physical Education and Well-being",
         unit="Khel Yatra &middot; Foundations of Physical Education and Well-being", build=ch1),
    dict(number=2, file="02 - Physical and Motor Fitness.pdf",
         title="Physical and Motor Fitness",
         unit="Khel Yatra &middot; Physical and Motor Fitness", build=ch2),
    dict(number=3, file="03 - Fundamental Skills of Sports — Athletics.pdf",
         title="Fundamental Skills of Sports — Athletics",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Athletics", build=ch3),
    dict(number=4, file="04 - Fundamental Skills of Sports — Table Tennis.pdf",
         title="Fundamental Skills of Sports — Table Tennis",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Table Tennis", build=ch4),
    dict(number=5, file="05 - Fundamental Skills of Sports — Volleyball.pdf",
         title="Fundamental Skills of Sports — Volleyball",
         unit="Khel Yatra &middot; Fundamental Skills of Sports — Volleyball", build=ch5),
    dict(number=6, file="06 - Yoga.pdf",
         title="Yoga", unit="Khel Yatra &middot; Yoga", build=ch6),
]

SOLUTIONS = CHAPTERS
