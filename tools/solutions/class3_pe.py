"""Class 3 Physical Education and Well Being — "Khel Yoga" (English):
illustrated solution cards.

Same house style as the other Class 2/3 modules. Every answer is checked
against the official NCERT chapter PDFs (ceky1 series). Khel Yoga is an ACTIVITY
book — mostly games, exercises and yoga poses to DO, not written exercises. So
the "do this" items (play the game, hold the pose, tick what you enjoy) are
marked as own / "your own answer" rather than inventing a result, while the
facts the book states — how to perform a skill, the rules and winning condition
of each game, the names of the asanas and what they mimic, the eight limbs of
Ashtanga Yoga, body parts, equipment and safety points — are given as factual
answers straight from the pages.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "How to throw and how to catch", "3 and 4",
        answers((("Which body parts do we use to throw?",
                  "the " + key("arms, shoulders and torso") + " (the upper body), and the " + key("hands") + " release the ball"),
                 ("What are the four steps of a good throw?",
                  key("grip") + " (hold the ball firmly, fingers spread), " + key("stance") + " (knees slightly bent, eyes on target), " + key("throw") + " (twist the body and swing the arm) and " + key("follow through") + " (step forward and balance)"),
                 ("How do you catch a ball safely?",
                  "join your palms to make a " + key("cup") + ", keep your " + key("eyes on the ball") + ", catch it softly at " + key("eye level") + " and pull your hands back"))),
        tip("Stay safe:", "always use soft balls for throwing and catching, and make the game harder only little by little.")))
    s.append(card(2, "The throwing and catching games", "7 to 11",
        answers((("Pick Up and Throw — who wins?",
                  "throw paper balls to the other side; the team with " + key("fewer balls on its side") + " wins"),
                 ("Hit the Target — who wins?",
                  "throw soft balls at a circle on the wall; the team with the " + key("most hits in the circle") + " wins"),
                 ("Knock the Cones — who wins?",
                  "hit the cones with soft balls; the team that " + key("knocks down more cones") + " in the time wins"),
                 ("Relay Catching — who wins?",
                  "the leader throws to each player in turn; the team with the " + key("most catches") + " wins"),
                 ("Ball on the Wall — who wins?",
                  "throw the ball on the wall and catch the rebound; the team with the " + key("most catches") + " wins"))),
        tip("Why we play:", "these games build throwing and catching skill and sharpen hand-eye coordination.")))
    s.append(card(3, "Catch and Throw with a partner", "5",
        own("Pair up with a classmate and practise the throws from the book — underarm with both hands, underarm with one hand, overhead with both hands, overhead with one hand, and a bounce pass. Count how many times you can throw and catch without dropping the ball.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "How to kick and how to receive", "13 and 14",
        answers((("What is kicking and what is receiving?",
                  key("kicking") + " is sending the ball in the direction we want using our " + key("feet") + "; " + key("receiving") + " is stopping a ball with our feet without losing control"),
                 ("How do you kick a ball well?",
                  "keep your " + key("eyes on the ball") + ", put the non-kicking leg " + key("beside the ball") + ", swing the other leg to kick, and let the kicking leg " + key("follow") + " the ball"),
                 ("How do you receive the ball with your foot?",
                  "face the ball with knees bent, meet it on the " + key("instep") + " of your foot, and move the foot " + key("slightly back") + " to soften it"))),
        tip("Balance:", "move your hands to keep your body balanced while you kick or receive.")))
    s.append(card(2, "The kicking and receiving games", "17 to 20",
        answers((("Flick in the Box — who wins?",
                  "flick the ball to land in a box; the team that puts " + key("more balls in the box") + " wins"),
                 ("Monkey in the Middle — what happens?",
                  "players in a circle pass the ball so the one in the middle cannot touch it; if the ball is caught, the player who " + key("passed it") + " goes to the middle"),
                 ("Sit and Rise — what do the side players do?",
                  "when a player receives the ball with the foot, the players on their " + key("left and right must sit") + " down at once"))),
        tip("What they build:", "Pass the Ball, Shadow Ball and Flick the Ball train the soft foot muscles, coordination and anticipation.")))
    s.append(card(3, "Practise kicking and flicking", "15 to 17",
        own("With a partner, pass a soft ball from one leg to the other while balancing (Pass the Ball), dribble and follow a leader (Shadow Ball), and flick the ball up with the top of your foot (Flick the Ball). Try using your weaker leg too.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Striking with a bat, receiving with a stick", "22 and 23",
        answers((("How do you stand and grip to strike with a bat?",
                  "stand " + key("sideways") + " with knees slightly bent and eyes on the ball; the " + key("dominant hand") + " goes at the top of the handle and the other hand below it"),
                 ("What are the steps of a good hit?",
                  key("step forward") + ", swing the bat while rotating the shoulders and hips, hit with arms " + key("fully extended") + ", then " + key("follow through") + " over the shoulder"),
                 ("How do you receive the ball with a stick?",
                  "hold the stick with both hands, keep the body " + key("low") + ", bend forward and receive with " + key("soft hands") + " that yield a little on impact"))),
        tip("Eyes on the ball:", "whether you strike or receive, keeping your eyes on the ball is the key to control.")))
    s.append(card(2, "The striking games", "24 to 29",
        answers((("Body and Balloon — how is it played?",
                  "keep a balloon in the air by hitting it with the body part the teacher calls — " + key("head, shoulder, chest, hand or thigh")),
                 ("Soft Ball Control — what do you do?",
                  "hold the stick and " + key("push the ball through the gaps") + " between cones without touching them"),
                 ("Scoop in the Square — who wins?",
                  "scoop the ball to land in each square in turn; the team with the " + key("most successful scoops") + " wins"),
                 ("Receiving with Stick — what is the skill?",
                  "the ball is thrown away from you so you must " + key("run and receive it with the stick") + " while moving, then send it back"))),
        tip("Tidy up:", "the book reminds us to put the sticks, balls and cones back in their place after playing.")))
    s.append(card(3, "Strike the Balloon and Playing Pass", "24 and 27",
        own("Throw a balloon up and keep striking it with your fingertips so it never touches the ground, alone or in a rally with a partner (Strike the Balloon). Then push a ball back and forth to a partner with the stick, stopping it before you pass it back (Playing Pass).")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Setting little goals for balance and strength", "30 and 34",
        answers((("What does this chapter ask you to do?",
                  "set and reach your own small goals for " + key("balance and strength") + ", like holding a plank, balancing on one leg or skipping"),
                 ("Give some example goals from the book",
                  "hold a " + key("plank for 10 seconds") + ", balance on " + key("one leg for 2-5 seconds") + ", or " + key("skip for one minute")),
                 ("How do you do a plank?",
                  "lie on your stomach, lift your body on your " + key("elbows and toes") + " so it is straight and parallel to the ground, and hold for as long as you can"))),
        tip("Little steps:", "everyone's goal is different — pick a target, keep a record of your time, and try to improve it each time.")))
    s.append(card(2, "The balance and dodging games", "31 to 43",
        answers((("Hold your Ground — what happens when the music stops?",
                  "you do the exercise of the box you stopped in; holding it for " + key("more than 10 seconds") + " sends you to the next round"),
                 ("Find the House — how are players out?",
                  "there are " + key("fewer hoops than players") + ", so anyone who does not find a hoop is out"),
                 ("Chor-Police — what must the thieves do when the guard turns?",
                  key("freeze like statues") + "; whoever is caught moving is out"),
                 ("Dodging (Move to Safety) — how do you score?",
                  "runners must reach the finish line " + key("without being touched") + "; each one who gets across is a point"))),
        tip("Vaccine Vijayate:", "a chase game where the Vaccine team catches the matching Disease — it teaches us about vaccines and immunisation.")))
    s.append(card(3, "Balance the stick and reach your target", "31",
        own("Balance a stick on your palm and stand without letting it fall. Record how long you can hold it, then try to beat your own target time next turn. Play it as a game — the one who balances longest wins.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Seven Stones and the many names of our games", "47 to 59",
        answers((("Seven Stones — what do you need and what is the aim?",
                  "you need " + key("seven flat stones and a sponge ball") + "; knock down the stone tower, then rebuild it while dodging the ball"),
                 ("Seven Stones is also called...",
                  key("Satolia, Pitthu, Lagori") + " or " + key("Nargoloi")),
                 ("Aankh Micholi is played across India as...",
                  "a blindfold game in states like " + key("Bengal, Assam, Odisha and Tripura") + " (Aankh means eye, Micholi means closed)"),
                 ("Kumir Denga is about a...",
                  key("crocodile (Kumir)") + " who catches runners in the water areas (Denga means the river bank)"))),
        tip("One game, many names:", "the same game is loved all over India under different regional names.")))
    s.append(card(2, "What the traditional games teach", "47 to 67",
        answers((("Hopscotch (Staapu / Gutti) — what do you do?",
                  "throw a marker into a square, then " + key("hop through the squares") + " skipping that one; it builds balance and leg strength"),
                 ("Cockfighting (a form of Langdi) — how do you win?",
                  "hop on " + key("one leg") + " and push others out; the " + key("last one left") + " on one leg inside the circle wins"),
                 ("Tug of War (Rassa-Kashi / Vadam-Vali) — who wins?",
                  "each team pulls the rope; the team that pulls the other " + key("beyond the centre line") + " wins"),
                 ("Three-legged Race — how is it set up?",
                  "two players tie " + key("one leg of each together") + " and run to the finish line as a pair"))),
        tip("Play kindly:", "these games build strength, speed, balance and team spirit — and we play them treating each other with care.")))
    s.append(card(3, "Play the traditional games together", "51 to 64",
        own("Go out and play with your friends — Pakdam-Pakdai (the den chases and the one touched becomes the new den), Chain or Sankali (players caught join hands into a growing chain), Spoon Race, Dodge Ball, Gadda Maar, In and Out (jump in on 'Kullam', out on 'Kara') and Light and Shade. There is no single right answer — the fun is in playing fairly together.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Being happy, healthy and kind", "70 to 75",
        answers((("What kind of activities make us happy?",
                  "things we enjoy like " + key("playing, gardening, singing, colouring") + " and eating together with family"),
                 ("Which activities keep us healthy and strong?",
                  key("eating home food, exercising daily, keeping clean, playing games") + " and having a sound sleep"),
                 ("How can we be kind to others?",
                  "by " + key("helping and respecting elders") + ", sharing with siblings, keeping our surroundings clean and " + key("feeding birds and animals")))),
        own("Now tick the activities in your book that YOU enjoy, that keep you healthy, and the kind things that you do — these are your own choices.")))
    s.append(card(2, "Ashtanga Yoga, Yama and Niyama", "76 to 79",
        answers((("Why is it called Ashtanga Yoga?",
                  "because yoga has " + key("eight aspects (ashta = eight)") + ": Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi"),
                 ("What is Yama, and which Yama do you learn in Class 3?",
                  key("Yama") + " means friendly rules and good behaviour; the five are Ahimsa, Satya, Asteya, Bramhacharya and Aparigraha — Class 3 learns " + key("Ahimsa")),
                 ("What is Niyama, and which Niyama do you learn in Class 3?",
                  key("Niyama") + " means good daily habits; the five are Shaucha, Santosha, Tapas, Svadhyaya and Ishvarapranidhana — Class 3 learns " + key("Shaucha")))),
        tip("First two steps:", "Yama (good behaviour) and Niyama (good habits) are the first two of the eight steps of Ashtanga Yoga.")))
    s.append(card(3, "Ahimsa and Shaucha", "76 to 81",
        answers((("What does Ahimsa mean?",
                  key("not hurting others") + " in what we do, what we say or what we think — being kind to all people, animals, birds and plants"),
                 ("What did Prince Siddhartha teach us about Ahimsa?",
                  "he " + key("saved and cared for the wounded swan") + " that Devadatta had shot, and set it free once it was well"),
                 ("What does Shaucha mean?",
                  "keeping our " + key("body, mind and surroundings clean") + " — bathing, brushing, washing hands, and speaking kind words"),
                 ("What did the 'Laddoos in the Fair' story teach Asha?",
                  "to always " + key("wash her hands before eating") + "; she ate a laddoo with dirty hands and got a stomach ache"))),
        tip("Good habits last:", "good habits are like a river shaping a stone — practise them daily and they stay with you for life.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Asana — the third step of yoga", "87 to 89",
        answers((("Which step of Ashtanga Yoga is Asana?",
                  "the " + key("third step") + "; we practise it after Yama and Niyama"),
                 ("What are the two preparatory (loosening) practices?",
                  key("Heel Walking") + " and " + key("Frog Jumping")),
                 ("What are the four types of asana?",
                  key("Standing, Sitting, Prone") + " (lying on the front) and " + key("Supine") + " (lying on the back)"),
                 ("What do Sthiti and Vishranti mean?",
                  key("Sthiti") + " is the starting posture and " + key("Vishranti") + " is the relaxing posture — for example Tadasana and Shithila Tadasana for standing"))),
        tip("Relax fully:", "in Vishranti (relaxation) no muscle should be tight — rest poses are Makarasana for prone and Shavasana for supine.")))
    s.append(card(2, "The five asanas of Class 3", "90 to 95",
        pics(3, (("\U0001F333", "Vrikshasana", "Tree pose — stand on one leg, palms joined up"),
                 ("\U0001F9D8", "Sukhasana", "Easy cross-legged sitting pose"),
                 ("\U0001F647", "Vajrasana", "Kneel and sit back on the heels"),
                 ("\U0001F40D", "Bhujangasana", "Cobra pose — lie on front, raise the chest"),
                 ("\U0001F4A8", "Pavanamuktasana", "Lie on back, hug the knees to the chest"))),
        tip("Keep the spine straight:", "in Vrikshasana focus on one point to balance; in Sukhasana and Vajrasana keep your back nice and straight.")))
    s.append(card(3, "Breathing and eye exercises", "96 to 101",
        answers((("What is Chin-Mudra?",
                  "touching the " + key("tip of the index finger to the thumb") + " and resting the hands on the thighs, to watch your breath"),
                 ("Which three sounds make up 'Om'?",
                  key("A, U and M") + " — you feel the vibration in the abdomen, the chest and the head"),
                 ("Name the eye exercises we do to rest our eyes",
                  key("Palming") + ", then moving the eyeballs right-left, up-down, " + key("diagonally and in a circle (rotation)")))),
        tip("Palming:", "rub your palms warm, cup them gently over closed eyes for 10-15 seconds, and never press on the eyeballs.")))
    s.append(card(4, "Krida Yoga — the yoga games", "102 to 109",
        answers((("Chain of Names — what is the aim?",
                  "each player repeats " + key("all the earlier names") + " and adds their own, making a 'garland' of names — it builds memory"),
                 ("Mind Game — what do you say at every fifth number?",
                  "say " + key("'Bharat'") + " instead of the number; whoever forgets is out"),
                 ("Rishi Patanjali Says — when do you follow an instruction?",
                  "only when the words " + key("'Patanjali says'") + " are included; otherwise you are out"),
                 ("Shabda Grahi — what must the blindfolded player do?",
                  key("guess who clapped") + " from the sound, which sharpens listening"))),
        own("Now do the asanas and play the games with your class under your teacher's guidance. Begin and end with the yoga prayer, sitting in Sukhasana — how the poses and games feel is your own experience.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Throwing and Catching.pdf",
         title="Throwing and Catching", unit="Khel Yoga &middot; Basic Motor Movements", build=ch1),
    dict(number=2, file="02 - Kicking and Receiving.pdf",
         title="Kicking and Receiving", unit="Khel Yoga &middot; Basic Motor Movements", build=ch2),
    dict(number=3, file="03 - Strike the Ball.pdf",
         title="Strike the Ball", unit="Khel Yoga &middot; Basic Motor Movements", build=ch3),
    dict(number=4, file="04 - Little Steps.pdf",
         title="Little Steps", unit="Khel Yoga &middot; Basic Motor Movements", build=ch4),
    dict(number=5, file="05 - Local and Traditional Games.pdf",
         title="Local and Traditional Games", unit="Khel Yoga &middot; Our Games", build=ch5),
    dict(number=6, file="06 - Yoga for Daily Life.pdf",
         title="Yoga for Daily Life", unit="Khel Yoga &middot; Yoga", build=ch6),
    dict(number=7, file="07 - Yogic Practices (Yoga Sadhana).pdf",
         title="Yogic Practices (Yoga Sadhana)", unit="Khel Yoga &middot; Yoga", build=ch7),
]
