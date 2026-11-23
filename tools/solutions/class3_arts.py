"""Class 3 Arts — "Bansuri I" (English): illustrated solution cards.

Bansuri I is the NCERT Class 3 arts/activity book (cebu1 series), covering
Visual Arts, Music, Movement and Dance, Theatre and a closing unit that brings
all the art forms together. It is almost entirely a DOING book: the child draws,
sings, claps, dances and acts, so there are very few fixed-answer exercises.

Because of that, MOST items here are marked own(...) — the child's own artwork,
song, dance or performance, which no answer key can supply. Factual answers are
given ONLY where the book actually states a fact: names of instruments, art and
theatre forms, the seven musical notes, folk traditions, colour mixing, the four
art forms and the terms the pages define. Nothing is invented for an open or
creative task. Every fact below is read from the official NCERT pages
(cebu101-cebu120).
"""
from solution_kit import *  # noqa: F401,F403


# ================================================================ VISUAL ARTS
# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Draw the objects around you", "2 to 6",
        tip("What this teaches:", "to look carefully at everyday things — a pot, a cup, a ball, a book — "
            "and draw them using simple lines and shapes."),
        own("Draw the objects you see around you. Your drawing is your own.")))
    s.append(card(2, "Lines make a picture", "4 and 7",
        answers((("What are the two main kinds of line?",
                  key("straight") + " lines and " + key("curved") + " lines"),
                 ("Name some kinds of line we use to draw.",
                  key("standing, sleeping and slanting") + " lines, and " +
                  key("wavy, zigzag, dotted and spiral") + " lines"))),
        tip("Why:", "every picture, however big, is made by joining simple straight and curved lines.")))
    s.append(card(3, "Colours that overlap", "8 and 9",
        answers((("The three main (primary) colours are",
                  key("red, yellow and blue")),
                 ("Red and yellow mixed together make",
                  key("orange")),
                 ("Blue and yellow mixed together make",
                  key("green")),
                 ("Red and blue mixed together make",
                  key("purple")))),
        tip("Overlapping colours:", "when two see-through colours overlap, a brand new colour appears where they cross.")))
    s.append(card(4, "Make your own object art", "10 to 12",
        own("Trace, cut and overlap your paper shapes, then colour them your own way to make your own picture.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Draw plants, leaves and flowers", "13 to 17",
        tip("What this teaches:", "to notice the shapes of leaves, flowers, trees and creepers around you "
            "and draw them."),
        own("Draw the plants, leaves and flowers you like. Your artwork is your own.")))
    s.append(card(2, "Patterns and leaf prints", "18 to 22",
        answers((("When a shape is repeated again and again, it makes a",
                  key("pattern")),)),
        tip("Leaf printing:", "put a little colour on the back of a leaf and press it on paper — it leaves a leaf-shaped print; "
            "the rest (which leaf, which colours) is your own choice."),
        own("Make your own leaf prints and patterns with plants.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Draw the animals you know", "23 to 26",
        tip("What this teaches:", "to look at the shape, body parts and markings of animals and draw them."),
        own("Draw your favourite animals. Your drawing is your own.")))
    s.append(card(2, "Animals have patterns too", "27 to 30",
        answers((("Which animals have stripes on their body?",
                  key("the tiger and the zebra")),
                 ("Which animals have spots on their body?",
                  key("the leopard and the deer")),
                 ("Where do artists get the idea for many patterns?",
                  "from " + key("nature") + " — the markings on animals, leaves and flowers"))),
        tip("Why:", "the stripes, spots and shapes we see on animals give us lovely patterns to use in art.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Draw the people around us", "31 to 33",
        tip("What this teaches:", "to draw people — their face, body and the different feelings their face can show."),
        own("Draw the people around you and the feelings on their faces. Your drawing is your own.")))
    s.append(card(2, "Shapes, patterns and feelings", "34 and 35",
        answers((("When we repeat shapes again and again, we make a",
                  key("pattern")),
                 ("A face can show feelings like",
                  key("happy, sad, angry and surprised")))),
        tip("Why:", "a few changes in the eyes and mouth change a happy face into a sad or angry one.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The art of festivals", "35 to 38",
        answers((("What is a rangoli?",
                  "a " + key("floor design") + " made with dots, lines, colours and sometimes flowers"),
                 ("What is a toran?",
                  "a " + key("door hanging") + " used to decorate the house on festivals"),
                 ("What is a diya?",
                  "a small " + key("clay lamp") + " we light at festivals like Diwali"))),
        tip("Why:", "at festivals we decorate our homes with floor art, hangings, lamps and lights.")))
    s.append(card(2, "Make your own decorations", "38 to 40",
        own("Make your own rangoli, paper lantern, clay lamp or jewellery. How you design and colour it is your own.")))
    return s


# ====================================================================== MUSIC
# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Our National Anthem", "43",
        answers((("What is the name of our National Anthem?",
                  key("Jana Gana Mana")),
                 ("Who wrote and composed it?",
                  key("Rabindranath Tagore")),
                 ("How should we stand while singing it?",
                  "straight, at " + key("attention") + ", quietly and with respect"))),
        tip("Why:", "the National Anthem is sung with respect because it honours our country.")))
    s.append(card(2, "Sounds and music", "44",
        answers((("Music is made of two things —",
                  key("melody (the tune)") + " and " + key("rhythm (the beat)")),
                 ("Can we make music with sounds around us?",
                  key("Yes") + " — with claps, taps and everyday objects"))),
        own("Make your own sounds with your hands, your voice and the things around you.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Feel the rhythm", "45 to 48",
        answers((("What is rhythm?",
                  "a " + key("steady beat") + " that repeats again and again"),
                 ("How can we keep rhythm with our body?",
                  "by " + key("clapping, snapping and stamping") + " (body percussion)"))),
        tip("Why:", "rhythm is the regular beat you can clap or tap along to in any song.")))
    s.append(card(2, "The seven musical notes", "50 and 51",
        answers((("What are the seven musical notes (swaras)?",
                  key("Sa Re Ga Ma Pa Dha Ni")),
                 ("What do we call these seven notes together?",
                  "one " + key("saptak")))),
        tip("Why:", "all the tunes we sing are made by moving up and down these seven notes.")))
    s.append(card(3, "Words about rhythm", "56 to 58",
        answers((("What does Taala mean?",
                  "the " + key("rhythmic beat-cycle") + " of a song"),
                 ("What does Laya mean?",
                  "the " + key("speed (tempo)") + " of the beat — slow, medium or fast"))),
        own("Make up your own rhythm with ta-ka-ta-ki-Ta and clap it with a friend.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Songs from all around", "59 to 62",
        answers((("Do all parts of India sing in the same language?",
                  key("No") + " — every region has its own songs in its own language"),
                 ("'Bumbro Bumbro' is a song from which region?",
                  key("Kashmir")))),
        tip("Why:", "travelling through India we hear songs in Odia, Kashmiri, Konkani, Tamil and many more languages.")))
    s.append(card(2, "Loud and soft", "63 and 64",
        answers((("Music can be sung or played in two ways —",
                  key("loud") + " and " + key("soft")),)),
        own("Sing a song from your own region and try it loud, then soft.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Name the instruments", "65 to 68",
        answers((("Name some musical instruments.",
                  key("tabla, dholak, harmonium, bansuri (flute), sitar, manjeera and shehnai")),
                 ("What do we call many people playing instruments together?",
                  "an " + key("orchestra")))),
        tip("Why:", "when players keep the same rhythm together, many instruments sound like one.")))
    s.append(card(2, "Groups of instruments", "69 to 71",
        answers((("Which instruments do we hit or beat?",
                  key("drums") + " like the tabla, dhol and dholak"),
                 ("Which instruments do we blow into?",
                  key("wind instruments") + " like the bansuri and the shehnai"),
                 ("How can you make a simple shaker at home?",
                  "fill a " + key("bottle with pulses or pebbles") + " and shake it"))),
        own("Make your own shaker and play along to a song.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Songs for celebrations", "72 to 78",
        answers((("Diwali, the festival in these songs, is the festival of",
                  key("lights")),
                 ("'Jingle Bells' is a song sung at which festival?",
                  key("Christmas")),
                 ("Name some festivals we sing songs for.",
                  key("Diwali, Eid, Christmas, New Year") + " and Buddha Purnima"))),
        tip("Why:", "every festival has its own happy songs that we sing together.")))
    s.append(card(2, "Sing for your festival", "79",
        own("Learn or make up a song for your favourite festival and sing it with your family or class.")))
    return s


# ========================================================= MOVEMENT AND DANCE
# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Dance to the beat", "82 to 86",
        answers((("Which parts of the foot can we dance with?",
                  "the " + key("toe, the heel and the flat foot")),
                 ("What else do we use to keep the beat while dancing?",
                  key("clapping and stamping")),
                 ("How do we count a four-beat rhythm?",
                  key("1 - 2 - 3 - 4")))),
        tip("Why:", "a dancer's feet, claps and stamps all keep time with the music's beat.")))
    s.append(card(2, "Talking with your hands", "87 to 89",
        answers((("What do we call the hand movements used in dance?",
                  key("hastas")),
                 ("What can we show with our hands (hastas)?",
                  "a " + key("flower, a bird, a snake, a fish") + " and more"))),
        own("Make your own hand movements (hastas) to show a flower opening or a bird flying.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Big and tiny body parts", "89 and 90",
        answers((("Which are the large body parts we move in a dance?",
                  "the " + key("head, arms, legs and waist")),
                 ("Which are the tiny body parts we move in a dance?",
                  "the " + key("eyes, eyebrows, fingers and lips")))),
        tip("Why:", "a good dancer uses both big movements and tiny ones to tell the story.")))
    s.append(card(2, "Folk dance", "92",
        answers((("What is a folk dance?",
                  "a " + key("traditional, community dance") + " performed while celebrating festivals"),
                 ("Is a folk dance the same everywhere in India?",
                  key("No") + " — it is different from one region to another"))),
        own("Make up a dance that tells the story of your own daily routine.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Patterns and instruments in dance", "93 and 94",
        answers((("What shapes can we make as we move in a dance?",
                  key("circles, spirals and lines")),
                 ("Name the instruments shown in this chapter.",
                  key("dholak, harmonium, manjeera and tabla")))),
        tip("Why:", "the way the music sounds decides how fast or slow the dance steps go.")))
    s.append(card(2, "Dance with a prop", "95 to 97",
        own("Dance using a prop like a ribbon or a ring, and count the beats (tha-ki-Ta for 3, or 1-2-3-4 for 4). "
            "Your steps are your own.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Move like nature", "98 and 99",
        tip("What this teaches:", "to copy the gentle, flowing movements of nature — a peacock, an elephant, "
            "the wind, the rain — with your body."),
        own("Show how a peacock, an elephant, the wind or the rain moves. Your movements are your own.")))
    s.append(card(2, "Tell a story of nature", "100 to 102",
        answers((("How can you show the seasons in a dance?",
                  key("sun") + " for summer, " + key("wind") + " for winter, " +
                  key("rain") + " for the monsoon and " + key("Holi colours") + " for spring"),)),
        own("Choose a theme from nature — a season, a forest, heavy rain — and tell its story through dance.")))
    return s


# =================================================================== THEATRE
# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Meet Vidushaka", "104 to 106",
        answers((("Who is Vidushaka?",
                  "a funny " + key("character from traditional (Sanskrit) Indian theatre") +
                  " who connects the scenes with humour; here he is our friendly guide"),)),
        tip("Why:", "Vidushaka takes the child on the journey through theatre, explaining each new idea.")))
    s.append(card(2, "The big ideas of theatre", "107 to 113",
        answers((("Which two spaces do we explore in theatre?",
                  "the " + key("space around you") + " (the room and its objects) and the " +
                  key("space within you") + " (your mind and ideas)"),
                 ("What is communication?",
                  "the " + key("sharing of ideas, thoughts or feelings") + " between people"),
                 ("What is creativity?",
                  "the ability to " + key("make something new, original") + " and sometimes unusual"),
                 ("When we use only our body to communicate, it is called",
                  key("body language")))),
        tip("Why:", "theatre uses the body, the face and the mind to bring stories to life.")))
    s.append(card(3, "The exploring games", "107 to 111",
        own("The Speedy Steps, 'You are in a Situation' and Sit-Turn-Jump games have no right or wrong answer — "
            "how you walk, freeze and react is your own.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "Imagine a situation", "118 and 119",
        answers((("How is a situation created?",
                  "when a " + key("set of actions are done together")),
                 ("What is the difference between listening and hearing?",
                  key("listening") + " is paying full attention to understand; " +
                  key("hearing") + " is only the sound reaching our ears"))),
        tip("Why:", "a good actor listens and imagines, then shows a whole situation with the body — no talking needed.")))
    s.append(card(2, "Jump into the magic pit", "118 and 119",
        own("In Magic Pit (Situation) you act out your own situation for the others to guess. There is no right or wrong answer.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "The tool of speech", "124 and 125",
        answers((("After body language and expression, which new tool do we add in acting?",
                  key("speech") + " (dialogue)"),
                 ("What is a role play?",
                  "acting out a scene by " + key("becoming a character") + " and having a conversation"))),
        tip("Why:", "when body, face and speech work together, acting feels real.")))
    s.append(card(2, "Group role plays", "126 and 127",
        answers((("Where can the stories for a role play come from?",
                  "from lessons in other books, and from " + key("epics, legends, Panchatantra and Tenali Rama") + " tales"),)),
        own("With your group, pick a story, practise it and perform your own scene.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Look around and observe", "128 and 129",
        answers((("What is observation?",
                  "the act of " + key("closely watching or noticing") + " something to learn more about it"),
                 ("How is observing different from just seeing?",
                  "we " + key("see") + " many things, but we " + key("observe") +
                  " when we pay close attention to one of them"))),
        tip("Why:", "an actor watches people closely to learn how they move, talk and feel.")))
    s.append(card(2, "Theatre forms of India", "133",
        answers((("Bandh Pather is a theatre form from",
                  key("Kashmir")),
                 ("Maach is a theatre form from",
                  key("Madhya Pradesh")),
                 ("Ankiya Naat is a theatre form from",
                  key("Assam")),
                 ("Bhavai is a theatre form from",
                  key("Gujarat")),
                 ("Bayalata is a theatre form from",
                  key("Karnataka")),
                 ("Jaatra is a theatre form from",
                  key("West Bengal")))),
        tip("Why:", "India is so rich that you can find a new art form almost every 100 km.")))
    s.append(card(3, "Observe and tell a story", "129 to 132",
        own("Observing a person and telling their story, and the picture-story-telling, are your own creative work.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "Make your own story", "135",
        tip("What this teaches:", "to join a few pictures — a rainbow, trees, a funny monster, a fish — "
            "in any order and build a story of your own."),
        own("Make your own story from the pictures. There is no right or wrong answer — be as creative as you like.")))
    s.append(card(2, "The focus game", "135",
        answers((("You count the balls in each circle and add them, then count them all together. "
                  "Are the two numbers the same?",
                  key("Yes") + " — adding the groups gives the same total as counting them all at once"),)),
        tip("Why:", "the counting game trains the sharp focus an actor needs on stage.")))
    return s


# ====================================================== INTEGRATING ART FORMS
# --------------------------------------------------------------- Chapter 20 --
def ch20():
    s = []
    s.append(card(1, "The bansuri", "137 and 139",
        answers((("What is a bansuri?",
                  "a " + key("flute") + ", the musical instrument the book is named after"),
                 ("What is a bansuri made from?",
                  key("bamboo")),
                 ("Which god is often shown playing the bansuri?",
                  key("Lord Krishna")))),
        tip("Why:", "the bansuri's sweet sound is loved in music, dance, drama and art alike.")))
    s.append(card(2, "The four art forms together", "137 and 138",
        answers((("The four art forms are music, dance, theatre and",
                  key("visual art")),
                 ("Which four ideas link all the art forms?",
                  key("swara, laya, bhava") + " and " + key("taala")),
                 ("In the Sanskrit verse, Angika, Vaachika, Aahaarya and Saatvika stand for",
                  key("body/movement, speech/song, costume/jewellery") + " and " + key("emotion")))),
        tip("Why:", "all the art forms have movement, rhythm and a language of their own to share feelings.")))
    s.append(card(3, "Bring the art forms together", "139 to 141",
        own("Making a bansuri, drawing a forest scene, and celebrating a festival with song, dance, drawing and drama "
            "are all your own creative work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Objects in Art.pdf",
         title="Objects in Art", unit="Bansuri I &middot; Visual Arts", build=ch1),
    dict(number=2, file="02 - Plants in Art.pdf",
         title="Plants in Art", unit="Bansuri I &middot; Visual Arts", build=ch2),
    dict(number=3, file="03 - Animals in Art.pdf",
         title="Animals in Art", unit="Bansuri I &middot; Visual Arts", build=ch3),
    dict(number=4, file="04 - People Around Us.pdf",
         title="People Around Us", unit="Bansuri I &middot; Visual Arts", build=ch4),
    dict(number=5, file="05 - Festivals, Occasions, and Celebrations.pdf",
         title="Festivals, Occasions, and Celebrations", unit="Bansuri I &middot; Visual Arts", build=ch5),
    dict(number=6, file="06 - Our National Anthem.pdf",
         title="Our National Anthem", unit="Bansuri I &middot; Music", build=ch6),
    dict(number=7, file="07 - Feel the Rhythm ta ka ta ki Ta.pdf",
         title="Feel the Rhythm ta ka ta ki Ta", unit="Bansuri I &middot; Music", build=ch7),
    dict(number=8, file="08 - Travel Around.pdf",
         title="Travel Around", unit="Bansuri I &middot; Music", build=ch8),
    dict(number=9, file="09 - Musical Instruments.pdf",
         title="Musical Instruments", unit="Bansuri I &middot; Music", build=ch9),
    dict(number=10, file="10 - Celebratory Notes.pdf",
         title="Celebratory Notes", unit="Bansuri I &middot; Music", build=ch10),
    dict(number=11, file="11 - Let us Dance.pdf",
         title="Let us Dance", unit="Bansuri I &middot; Movement and Dance", build=ch11),
    dict(number=12, file="12 - Dance for Joy.pdf",
         title="Dance for Joy", unit="Bansuri I &middot; Movement and Dance", build=ch12),
    dict(number=13, file="13 - I Play and Dance.pdf",
         title="I Play and Dance", unit="Bansuri I &middot; Movement and Dance", build=ch13),
    dict(number=14, file="14 - Dance with Nature.pdf",
         title="Dance with Nature", unit="Bansuri I &middot; Movement and Dance", build=ch14),
    dict(number=15, file="15 - Explore.pdf",
         title="Explore", unit="Bansuri I &middot; Theatre", build=ch15),
    dict(number=16, file="16 - Imagine.pdf",
         title="Imagine", unit="Bansuri I &middot; Theatre", build=ch16),
    dict(number=17, file="17 - Let's Create.pdf",
         title="Let&rsquo;s Create", unit="Bansuri I &middot; Theatre", build=ch17),
    dict(number=18, file="18 - Look Around.pdf",
         title="Look Around", unit="Bansuri I &middot; Theatre", build=ch18),
    dict(number=19, file="19 - Activities.pdf",
         title="Activities", unit="Bansuri I &middot; Theatre", build=ch19),
    dict(number=20, file="20 - Integrating All Art Forms.pdf",
         title="Integrating All Art Forms", unit="Bansuri I &middot; Integrating All Art Forms", build=ch20),
]
