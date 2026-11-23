"""Class 4 Physical Education and Well Being — "Khel Yoga" (English):
illustrated solution cards.

Same house style as the Class 2 / Class 4 modules. Khel Yoga is a PHYSICAL
EDUCATION and YOGA ACTIVITY book — most items are games, exercises and yoga
poses the child DOES, so those are marked as own(...). Factual answers are
given only where the book itself states a fact — the names and meanings of
asanas and their benefits, game names, origins and rules, body parts, movement
technique, equipment and safety/hygiene points — all read from the official
NCERT chapter pages (deky1 series, Reprint 2026-27) that were downloaded and
checked. Nothing a child does is given an invented "correct" answer, and the
book's stories and shlokas are not reproduced.
"""
from solution_kit import *  # noqa: F401,F403


# ========================================================= UNIT 1 — Chapter 1
# "01 - Basic Motor Movements.pdf"  (Warm-up/Cool-down, Throwing and Catching,
# Kicking and Receiving, Strike the Shuttlecock, Little Steps)
def ch1():
    s = []
    s.append(card(1, "The basic motor movements", "9 and 10",
        do("\U0001F3C3", "The movements we focus on in this unit."),
        answers((("What are gross motor skills?",
                  "using our " + key("big muscles") + " for jumping, throwing, catching, kicking and hitting"),
                 ("What are fine motor skills?",
                  "using the " + key("small muscles") + " of the hands and fingers for writing, drawing and gripping"),
                 ("The five main movements we practise are",
                  key("throwing, catching, kicking, receiving and striking")))),
        tip("Both matter:", "gross and fine motor movements are both part of basic motor movements and keep us fit for daily life.")))
    s.append(card(2, "How to throw and catch", "11 to 13",
        do("\U0001F3D0", "The right way to throw and catch a ball."),
        answers((("How do you grip the ball to throw?",
                  "hold it " + key("firmly with the fingers spread") + ", knees slightly bent"),
                 ("What do you do with your body as you throw?",
                  key("twist the upper body") + ", swing the arm forward and take one step to balance"),
                 ("How do your hands catch a ball?",
                  "join the palms to form a " + key("cup") + ", eyes on the ball, then pull the elbows in"),
                 ("How do you catch a ball above your head?",
                  "make a " + key("reverse cup") + " above the head, eyes up on the ball"))),
        tip("Softly does it:", "bend the knees a little as you catch to soften the impact, and always keep your eyes on the ball.")))
    s.append(card(3, "How to kick and receive", "22 to 24",
        do("⚽", "Using the feet to kick and receive a ball."),
        answers((("What is kicking?",
                  "using our " + key("feet") + " to direct the ball towards a target or direction"),
                 ("What is receiving?",
                  key("controlling the ball with the feet") + " when it comes to us, so we don't lose it"),
                 ("Where is the non-kicking leg placed?",
                  "to the " + key("side of the ball") + ", then you swing the other leg to kick"),
                 ("How do you receive the ball?",
                  "raise one leg, meet the ball with the " + key("instep") + " and move the foot slightly back"))),
        tip("Balance with the arms:", "let the kicking leg follow the ball and move your hands to keep your body balanced.")))
    s.append(card(4, "Strike the shuttlecock", "32 and 33",
        do("\U0001F3F8", "Striking with a racquet."),
        answers((("How do you stand to strike?",
                  key("sideways") + ", legs shoulder-width apart, knees slightly bent, eyes on the shuttlecock"),
                 ("How is the racquet held?",
                  "in the dominant hand, between thumb and index finger, making a " + key("V position")),
                 ("What do you do as you hit?",
                  key("step forward") + ", swing and rotate the hips and shoulders, then follow through over the shoulder"),
                 ("Name some racquet sports from the book.",
                  key("badminton, table tennis, tennis") + ", pickle ball, ball badminton and squash"))),
        tip("Follow through:", "after hitting, let the racquet swing around your body and finish over the non-dominant shoulder.")))
    s.append(card(5, "What each game needs", "14 to 40",
        do("\U0001FAA3", "The equipment for some Basic Motor Movement games."),
        answers((("Overhead Reverse Toss / Meethe Angoor need", key("balls of different sizes")),
                 ("Bucket it Up needs", key("buckets and balls of different sizes")),
                 ("Between the Door / Kick Through need", key("cones and balls (a football)")),
                 ("Sky Shuttlecock / Play it Together need", key("a badminton racquet and a shuttlecock")),
                 ("Can waste material be used to make a ball?",
                  key("Yes") + " — unused, scrapped clothes or paper can be rolled into a ball"))),
        tip("Play anywhere:", "if a racquet or shuttle is missing, a softball and any flat object (cardboard or even the hand) will do.")))
    s.append(card(6, "Little Steps — balance and strength", "41 to 49",
        do("\U0001F938", "Circuits and rolls that build balance and strength."),
        answers((("What does Roll Around develop?", key("balance of the body in a rolling motion")),
                 ("Why tuck your chin to your chest when you roll?", "to " + key("avoid injuries")),
                 ("What does the Push Circuit build?", key("upper-body strength") + " (push-ups against a wall and the floor)"),
                 ("What does the Leg Circuit build?", key("lower-body strength") + " (squats, jumps, lunges and calf raises)"))),
        own("Set your own goals and try them — hold a naukasana-like pose for 20 seconds, T-balance on one leg for 20 seconds, or do jumping jacks for 60 seconds — and improve your own best each time.")))
    s.append(card(7, "Play, reflect and assess yourself", "15 to 52",
        do("\U0001F5E3️", "Circle Time and the self-assessment are your own."),
        own("Play the Basic Motor Movement games with your team, then in Circle Time share how you controlled your throw, kept your balance, or anticipated the ball. In the guided self-assessment, honestly tick the number that fits you for throwing, catching, kicking and receiving — it tracks your own progress, not a comparison with others.")))
    return s


# ========================================================= UNIT 2 — Chapter 5
# "02 - Our Games (Local and Traditional Games).pdf"
def ch2():
    s = []
    s.append(card(1, "Games and where they come from", "57 to 70",
        do("\U0001F30F", "Many games belong to a particular region or festival."),
        answers((("Tekeli Bhonga is from which state and festival?",
                  key("Assam") + ", played on Magh Bihu"),
                 ("Puchi Khela is from which state and festival?",
                  key("Odisha") + ", played on Kumar Poornima"),
                 ("Chho Chho is played on which festival?",
                  "the " + key("Hornbill festival") + " of northeast India"),
                 ("Turai Kar is played in which region?",
                  "the " + key("Himalayan region")))),
        tip("Many names:", "the same game is often known by different names in different parts of the country.")))
    s.append(card(2, "What the game names mean", "57 to 70",
        do("\U0001F5E3️", "The words behind some game names."),
        answers((("In Indur Beral, who is the Indur and who is the Beral?",
                  "the " + key("Indur is the rat") + " and the " + key("Beral is the cat")),
                 ("What does Turai Kar mean?",
                  key("'do your best'") + " — it encourages love and care for nature"),
                 ("Anti Pil and Gulli Khela are played with what?",
                  key("marbles")),
                 ("Gaind Tora is an Indian version of which sport?",
                  key("hockey") + " — played with a bent stick and a cloth ball"))),
        tip("Our heritage:", "these local and traditional games carry the culture of the region they come from.")))
    s.append(card(3, "Rules and what the games teach", "57 to 70",
        do("\U0001F91D", "A fact or two about how a game is played."),
        answers((("In Silent Kabaddi, how does the raider score?",
                  "by keeping a " + key("straight face") + " — no laughing or smiling — for the whole raid"),
                 ("In Turai Kar, what do the protectors guard?",
                  "the " + key("tree") + " — they stop the attackers touching its trunk"),
                 ("In Tekeli Bhonga, why is a student blindfolded?",
                  "to " + key("hit the ball with a stick while blindfolded") + ", helped by teammates' directions"),
                 ("What is the main purpose of Indur Beral?",
                  key("teamwork, cooperation and anticipation")))),
        tip("More than fun:", "these games quietly build teamwork, kindness, alertness and a sense of fair play.")))
    s.append(card(4, "Play with kindness", "55 to 72",
        do("❤️", "The games and the assessment are your own to do."),
        own("Play these local and traditional games with your friends, teachers and family, always treating each other with care and fairness. In Circle Time and Star and Wish, share your own experience. The parents' assessment of your enjoyment, kindness and active lifestyle is filled in by your family about you.")))
    return s


# ========================================================= UNIT 3 — Chapters 6 & 7
# "03 - Yoga (Yoga for Daily Life, Yoga Sadhana).pdf"
def ch3():
    s = []
    s.append(card(1, "Yoga for daily life", "74 to 78",
        do("\U0001F9D8", "Five aspects that bring yoga into daily life."),
        answers((("Ahara means", "what we " + key("eat") + " — how and how much we eat"),
                 ("Vihara means", "how we spend our " + key("day") + " (daily routine)"),
                 ("Achara means", "how we " + key("behave") + " with others"),
                 ("Vichara means", "what we " + key("think") + " (our thoughts)"),
                 ("Nidra means", "how we " + key("rest and sleep")))),
        tip("A healthy day:", "eat fresh home-cooked food, keep a good routine, be kind, think positive and sleep early.")))
    s.append(card(2, "Ashtanga Yoga — the eight limbs", "79",
        do("8️⃣", "The complete system of yoga."),
        answers((("What does Ashtanga Yoga mean?", "the " + key("eight limbs of yoga")),
                 ("Who gave us this system, and when?",
                  key("Maharishi Patanjali") + ", who lived in Bharat about two thousand years ago"),
                 ("The first two limbs are",
                  key("Yama (social disciplines)") + " and " + key("Niyama (personal disciplines)")),
                 ("The third and fourth limbs are",
                  key("Asana (postures)") + " and " + key("Pranayama (mastery over prana)")))),
        tip("Eight steps:", "Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi make up Ashtanga Yoga.")))
    s.append(card(3, "Yama and Niyama", "80 to 86",
        do("\U0001F54A️", "The disciplines, and the two studied this year."),
        answers((("Name the five Yamas.",
                  key("Ahimsa, Satya, Asteya, Brahmacharya and Aparigraha")),
                 ("What does Satya mean?",
                  "being " + key("truthful") + " in thought, speech and action"),
                 ("Name the five Niyamas.",
                  key("Saucha, Santosha, Tapas, Swadhyaya and Ishvarapranidhana")),
                 ("What does Santosha mean?",
                  key("contentment") + " — valuing what we have instead of always wanting more"))),
        tip("Live well:", "Yama guides how we behave with others; Niyama guides how we look after ourselves.")))
    s.append(card(4, "What the asana names mean", "94 to 99",
        do("\U0001F9D8", "Each asana is named for the shape the body makes."),
        answers((("Ardha Chakrasana", "'ardha' = half, 'chakra' = wheel — the body makes a " + key("half-wheel")),
                 ("Padahastasana", "'pada' = foot, 'hasta' = hand — a " + key("hands-to-feet") + " forward bend"),
                 ("Trikonasana", "'tri' = three, 'kona' = angle — the body forms a " + key("triangle")),
                 ("Shashankasana", "'shashanka' = " + key("rabbit") + " or crescent moon"),
                 ("Ushtrasana", "'ushtra' = " + key("camel") + " — the pose resembles a camel's back"),
                 ("Vakrasana", "'vakra' = " + key("twist") + " — the upper body twists to one side"))),
        tip("Stability and comfort:", "hold each pose steadily (stability) and only as far as your body allows (comfort).")))
    s.append(card(5, "More asanas and their shapes", "100 to 103",
        do("\U0001F309", "Supine and prone asanas named for their shape."),
        answers((("Setubandhasana", "'setu bandha' = a " + key("bridge") + " — the spine curves like a bridge"),
                 ("Uttanapadasana", "'uttana' = raised, 'pada' = legs — lie back and " + key("raise the legs")),
                 ("Shalabhasana", "'shalabha' = " + key("locust") + " — the final pose looks like a locust"),
                 ("Saral Dhanurasana", "'dhanu' = " + key("bow") + " — the arched back forms a bow"),
                 ("What is Shavasana for?",
                  key("relaxation") + " — it relieves tiredness and calms the mind at the end of practice"))),
        tip("Stay safe:", "practise on an empty stomach, on a non-slippery mat, move slowly, and tell your teacher if you feel unwell.")))
    s.append(card(6, "Pranayama, mudras and kriyas", "106 to 110",
        do("\U0001F32C️", "Breathing, hand gestures and cleansing practices."),
        answers((("Name the pranayamas you learn.",
                  key("Deep breathing, Om chanting, Anuloma Viloma and Brahmari")),
                 ("In Brahmari, what sound do you make?",
                  "a " + key("humming-bee sound (MMMM)") + " while breathing out"),
                 ("What are Hasta Mudras?",
                  key("hand and finger positions") + " used during pranayama or dhyana, like Chin Mudra"),
                 ("What is a Kriya?",
                  "a yogic technique to " + key("clean the body from within")),
                 ("Name the two kriyas taught.",
                  key("Karnarandra Dhauti") + " (ear canals) and " + key("Kapalarandra Dhauti") + " (top of the head)"))),
        tip("Hygiene:", "clean, trimmed nails and clean hands matter — Karnarandra Dhauti cleans the ears gently with a wet finger.")))
    s.append(card(7, "Practise yoga and the yogic games", "110 to 111",
        do("\U0001F3AF", "The practice and Krida Yoga are your own to do."),
        answers((("What is Dharana?",
                  "the sixth limb — " + key("focusing the mind on one thing")),
                 ("What are the Krida Yoga games for?",
                  key("attention and concentration") + " (Lakshyam and Kanduka Tadanam)"))),
        own("Do the preparatory practices (camel walk, toe walk, crab walk) and the asanas, pranayama and Shavasana every day, as much as your body allows. Play Lakshyam by staying focused on the dot without laughing at the funny faces — the more you practise, the better you become.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Basic Motor Movements.pdf",
         title="Basic Motor Movements", unit="Khel Yoga &middot; Basic Motor Movements", build=ch1),
    dict(number=2, file="02 - Our Games (Local and Traditional Games).pdf",
         title="Our Games", unit="Khel Yoga &middot; Our Games", build=ch2),
    dict(number=3, file="03 - Yoga (Yoga for Daily Life, Yoga Sadhana).pdf",
         title="Yoga", unit="Khel Yoga &middot; Yoga", build=ch3),
]
