"""Class 2 English (Mridang): illustrated solution cards.

Same house style as the Class 1 modules. Answers are based on the official NCERT
chapter pages (bemr1 series) and cross-checked with published keys; written in
own words. Items that depend on the child's own choice or on a picture are
marked as own / "look at your book".
"""
from solution_kit import *  # noqa: F401,F403


# ------------------------------------------------------------- Ch 1: Bicycle --
def ch1():
    s = []
    s.append(card(1, "Complete the lines from the poem", "7",
        do("\U0001F6B2", "Fill in the words from 'My Bicycle'."),
        answers((("The child has a ___ bicycle.", key("red")),
                 ("The ___ makes people move aside.", key("bell")),
                 ("The ___ and ___ are black.", key("tyres") + " and " + key("pedals")))),
        tip("Read closely:", "the seat is blue, but the whole bicycle is red.")))
    s.append(card(2, "True or False", "7",
        do("✔️", "Tick true, cross false."),
        answers((("The child has a blue bicycle.", key("False") + " – it is red; only the seat is blue"),
                 ("The bell goes trin… trin… trin.", key("True")),
                 ("The bicycle is always fast.", key("False") + " – sometimes fast, sometimes slow"),
                 ("The child needs water to keep it moving.", key("False") + " – it needs air"),
                 ("The child wears a little helmet.", key("True")))),
        tip("Stay safe:", "we wear a helmet to protect our head while riding.")))
    s.append(card(3, "Parts of a bicycle and a/an words", "5 and 4",
        do("\U0001F527", "Name the parts, and sort the a/an words."),
        answers((("Parts of a bicycle", key("seat, pedals, wheels, bell, handle, carrier, brakes")),
                 ("Words that take 'a'", key("a cat, a mat, a pan, a man, a cap")),
                 ("Words that take 'an'", key("an ant, an axe, an apple")))),
        tip("a or an:", "use 'an' before a word that begins with a vowel sound.")))
    return s


# ------------------------------------------------- Ch 2: Picture Reading -----
def ch2():
    s = []
    s.append(card(1, "Put the story in order (OUT! OUT!)", "13",
        do("\U0001F3CF", "Number the events of the bat-and-ball story."),
        answers((("1", key("Jeet got ready to throw the ball")),
                 ("2", key("Jeet threw the ball")),
                 ("3", key("Babli hit the ball")),
                 ("4", key("The ball went into Mohit's garden")),
                 ("5", key("They lost the ball")))),
        tip("Then what?", "Babli made a new ball from rags, paper, wool and string.")))
    s.append(card(2, "About the story", "15",
        do("✏️", "Answer from the story."),
        answers((("Names of the children", key("Jeet, Babli and Mohit")),
                 ("What they used to make a ball", key("rags, paper, wool and string")))),
        tip("Reuse:", "they made fun out of simple waste material.")))
    s.append(card(3, "Opposites and joining with 'and'", "15 and 16",
        do("\U0001F504", "Write opposites, then join the sentences."),
        answers((("up / in / open / fat / hot / small", key("down / out / close / thin / cold / big")),
                 ("Suresh went to school. Gopal went to school.", key("Suresh and Gopal went to school.")),
                 ("I like mangoes. I like grapes.", key("I like mangoes and grapes.")))),
        tip("a/an with 'e':", "a pen, a hen; an egg, an elephant.")))
    return s


# ---------------------------------------------------------- Ch 3: It is Fun --
def ch3():
    s = []
    s.append(card(1, "What can the child do?", "19 to 21",
        do("\U0001F438", "Answer about the poem 'It is Fun'."),
        answers((("What can the child do?",
                  "act like animals – " + key("leap like a lamb, climb like a cat, hop like a frog, swim like a fish, trot like a horse, fly like a bird")),
                 ("Two animals (not a fish) that can swim", key("a duck and a frog")),
                 ("Two animals that live on trees", key("a monkey and a squirrel")))),
        tip("Just for fun:", "the child pretends to be many animals one by one.")))
    s.append(card(2, "Match animals to actions", "24",
        do("\U0001F40E", "Say what each animal does."),
        answers((("Horse", key("trots")), ("Lamb", key("leaps")), ("Snake", key("crawls")),
                 ("Squirrel", key("runs")), ("Monkey", key("swings")))),
        tip("Song of I:", "'I' is both a letter and a word – we use 'I' for ourselves.")))
    return s


# --------------------------------------------- Ch 4: Seeing without Seeing --
def ch4():
    s = []
    s.append(card(1, "Fill in the blanks", "33",
        do("\U0001F4D6", "Complete the sentences about the story."),
        answers((("Onshangla was very ___ one day.", key("quiet")),
                 ("A new ___ came to her school.", key("boy")),
                 ("Ava placed ___ and ___ on the table.", key("biscuits") + " and " + key("milk")),
                 ("Ava played a new ___.", key("game")),
                 ("It is not water, it is ___ juice.", key("orange")))),
        tip("Ava:", "is the word Onshangla uses for 'mother'.")))
    s.append(card(2, "The blindfold game", "28 to 30",
        do("\U0001F91A", "How did Onshangla find each thing with her eyes covered?"),
        answers((("The rose", "she felt it was soft, then " + key("smelled") + " it"),
                 ("The bell", "she " + key("heard") + " it ring"),
                 ("The orange juice", "she " + key("tasted") + " it"))),
        tip("The lesson:", "a child who cannot see can still find out things by touch, smell, sound and taste – so we should be their friend.")))
    s.append(card(3, "Caring for our eyes", "34",
        do("\U0001F440", "Which habits are good for the eyes?"),
        answers((("Good for the eyes", key("sit straight, read in good light, eat carrots and vegetables, splash water on closed eyes")),
                 ("Bad for the eyes", key("sitting close to the TV, staring at the sun, long time on the mobile")))),
        tip("a/an with 'o':", "a clock, a fox; an ox, an orange.")))
    return s


# ------------------------------------------------------ Ch 5: Come Back Soon --
def ch5():
    s = []
    s.append(card(1, "Ways to travel", "37 and 38",
        do("\U0001F680", "Answer about the poem."),
        answers((("Ways to travel in the poem", key("bus, train, boat, plane, taxi, car, rocket")),
                 ("Where does the rocket go?", "to the " + key("moon") + " – but come back soon"))),
        tip("Come back soon:", "the rocket goes far, but you must return home.")))
    s.append(card(2, "Sort the transport", "40",
        do("\U0001F6E4️", "Sort by where each one moves."),
        answers((("Land", key("bus, car, train, jeep, bicycle, truck, cart, taxi, tractor")),
                 ("Air", key("aeroplane, helicopter")),
                 ("Water", key("ship, boat, yacht, raft")))),
        tip("a/an with 'u':", "a bus, a cup; an umbrella.")))
    return s


# ----------------------------------------------- Ch 6: Between Home & School --
def ch6():
    s = []
    s.append(card(1, "Ravi's way to school", "42 and 43",
        do("\U0001F6B6", "Answer about Ravi's walk."),
        answers((("How does Ravi go to school?", "on " + key("foot")),
                 ("What does he pass on the way?", key("paddy fields, a mango grove and the main road")),
                 ("What fun does he have?", key("jumping over canals, climbing trees, swinging from branches, watching lizards")))),
        tip("Shortest route:", "Ravi takes the shortest path yet still reaches on time.")))
    s.append(card(2, "What he sees, and 'ch' words", "46 and 44",
        do("⭕", "Pick what Ravi sees, and fill the 'ch' words."),
        answers((("Circle what Ravi sees: canals, bank, hospital, water park, mango grove, paddy fields, lizards, cars, train, main road, trees?",
                  key("canals, mango grove, paddy fields, lizards, main road, trees") + " (not the hospital, bank or water park)"),
                 ("lun__ / __art / __air", key("lunch / chart / chair")))),
        tip("'ch' sound:", "as in lunch, chart and chair.")))
    return s


# ------------------------------------------------------ Ch 7: This is My Town --
def ch7():
    s = []
    s.append(card(1, "What is inside what?", "48",
        do("\U0001F3D8️", "Follow the poem from town to flowers."),
        answers((("In the town there are...", key("streets")),
                 ("In a street...", key("houses")),
                 ("In a house...", key("rooms")),
                 ("In a room...", key("a bed")),
                 ("On the bed...", key("a basket")),
                 ("In the basket...", key("some flowers")))),
        tip("Nesting:", "each thing is inside a bigger thing – flowers in a basket, on a bed, in a room, in a house, in a street, in a town.")))
    s.append(card(2, "Home address and 'sh' words", "50 and 53",
        do("✉️", "Order the address, and fill the 'sh' words."),
        answers((("Parts of a home address", key("house number, street, area, town, state, country")),
                 ("The sun is __ining; I wear __orts and a __irt; grandmother folds a __awl; uncle polishes his __oes",
                  key("shining, shorts, shirt, shawl, shoes")))),
        tip("'sh' sound:", "as in shoe, shirt and shawl.")))
    return s


# ----------------------------------------------------- Ch 8: A Show of Clouds --
def ch8():
    s = []
    s.append(card(1, "Shapes in the clouds", "54 to 58",
        do("☁️", "Answer about the cloud poem."),
        answers((("What did the child see in the clouds?", key("a white bear, a ship sailing, an elephant waving its trunk")),
                 ("What colours can clouds be?", key("white, grey and black") + " (red/orange at sunset) – not green"),
                 ("In the sky by day / by night", "day: " + key("sun, clouds, birds") + "; night: " + key("moon and stars")))),
        tip("Imagination:", "clouds have no fixed shape, so you can see whatever you like in them.")))
    s.append(card(2, "The 'ck' sound", "60",
        do("\U0001F986", "What is common in back, pack, tick, duck, truck?"),
        answers((("Common sound", "the " + key("'ck'") + " sound at the end"),)),
        own("Clap once for each: back, pack, tick, duck, truck.")))
    return s


# -------------------------------------------------------------- Ch 9: My Name --
def ch9():
    s = []
    s.append(card(1, "The fly who forgot his name", "61 to 65",
        do("\U0001FAB0", "Answer about the story."),
        answers((("Who forgot his name?", "the little " + key("fly")),
                 ("How did he remember it?", "when the wind blew and a " + key("leaf began to fly") + ", he remembered his name is 'Fly'"),
                 ("Whom did he ask?", key("the ant, the tree, the cow, the grass and the leaf")))),
        tip("A chain:", "each one sent him to the next, until the flying leaf gave him the answer.")))
    s.append(card(2, "Fill in and blends", "65 and 67",
        do("➡️", "Complete the chain and read the blends."),
        answers((("The ant said ask the ___ I climb", key("tree")),
                 ("The cow said ask the ___ I eat", key("grass")),
                 ("The grass said ask the ___ fallen on me", key("leaves")),
                 ("pl / bl words", key("plum, plate; blue, black, blanket")))),
        tip("Blends:", "'pl' and 'bl' blend two sounds together.")))
    return s


# ------------------------------------------------------------- Ch 10: The Crow --
def ch10():
    s = []
    s.append(card(1, "The crow and the feathers", "68 to 70",
        do("\U0001F426‍⬛", "Answer about the poem."),
        answers((("What did the crow do to look beautiful?", "stuck " + key("peacock feathers") + " in his tail, wings and head and danced"),
                 ("What did the other crows say?", key("“You are beautiful in black. We love you for what you are.”")),
                 ("What is the lesson?", key("be yourself") + " – you are beautiful just as you are"))),
        tip("True beauty:", "lies in who you are, not in copying others.")))
    s.append(card(2, "Rhyming birds and syllables", "74 and 73",
        do("\U0001F99A", "Complete the rhyming bird names and clap the syllables."),
        answers((("grow–crow, pen–__, block–__, carrot–__, arrow–__",
                  key("hen, peacock, parrot, sparrow")),
                 ("Syllables in peacock / beautiful / feather", key("pea-cock / beau-ti-ful / fea-ther")))),
        tip("Rhyme:", "rhyming words end with the same sound.")))
    return s


# ------------------------------------------------------- Ch 11: Smart Monkey --
def ch11():
    s = []
    s.append(card(1, "The smart monkey", "76 to 81",
        do("\U0001F412", "Answer about the story."),
        answers((("What did the monkey do?", "put its " + key("banana peel in the dustbin")),
                 ("What did the girls do then?", "felt ashamed and " + key("put their litter in the dustbin too")),
                 ("Sat on a ___ under the tree; monkey sat on the ___", key("bench") + "; " + key("branch")))),
        tip("The lesson:", "always throw waste in a dustbin, not on the ground.")))
    s.append(card(2, "True or False, and blends", "81 and 83",
        do("✔️", "Tick true or false, then read the blends."),
        answers((("They went to their school.", key("False") + " – they went to the market"),
                 ("There was a bird on the branch.", key("False") + " – it was a monkey"),
                 ("The monkey had a banana.", key("True")),
                 ("cl / fl words", key("clock, cloud; flag, flower, floor")))),
        tip("Clean up:", "keep your home, class and town clean.")))
    return s


# -------------------------------------------------- Ch 12: Little Drops of Water --
def ch12():
    s = []
    s.append(card(1, "Little drops make a lot", "84 and 88",
        do("\U0001F4A7", "Answer about the poem."),
        answers((("Drops of water and grains of sand make...", key("the mighty ocean and the pleasant land")),
                 ("Words of love and acts of kindness spread...", key("smiles and happiness")),
                 ("grains of ___ / drops of ___ / words of ___", key("sand / water / love")))),
        tip("Little by little:", "small good things add up to something big.")))
    s.append(card(2, "Measure words and sentences", "88 and 89",
        do("\U0001F95B", "Fill the measure words, and rearrange the sentences."),
        answers((("Which take 'drops of'? water, salt, juice, rice, oil, milk", key("water, juice, oil, milk") + " (the liquids)"),
                 ("a ___ of milk / bread / toothpaste / pencils / clothes", key("cup / slice / tube / box / bag")),
                 ("went Ramona school to", key("Ramona went to school.")),
                 ("the naughty monkey banana took away", key("The naughty monkey took away the banana.")))),
        tip("Grainy things:", "flour, sugar, rice, salt and wheat feel grainy.")))
    return s


# ------------------------------------------------------ Ch 13: We are all Indians --
def ch13():
    s = []
    s.append(card(1, "Children of many states", "91 to 97",
        do("\U0001F1EE\U0001F1F3", "Answer about the lesson."),
        answers((("Where are Ramu, Meenakshi and Unni from, and what do they speak?",
                  key("Gujarat/Gujarati, Tamil Nadu/Tamil, Kerala/Malayalam")),
                 ("What is true about all the children?", "they are all " + key("Indians") + ", and each one is unique"),
                 ("What do we call people who live in India?", key("Indians")),
                 ("The festival of colours is...", key("Holi")))),
        tip("Unity:", "many languages and states, but all one country.")))
    s.append(card(2, "Languages, 'but', and the Charkha", "101 to 104",
        do("\U0001F9F5", "Unjumble, join and answer."),
        answers((("INHDI / GNIELHS / RUUD / ELUTGU", key("Hindi / English / Urdu / Telugu")),
                 ("I like milk. I don't like tea.", key("I like milk but I don't like tea.")),
                 ("What is the Charkha?", "a " + key("spinning wheel") + " – Gandhiji used it to spin thread, a symbol of self-reliance"),
                 ("Match: banana / coconut / apple / grapes / mango",
                  key("banana tree / coconut tree / apple tree / grapevine / mango tree")))),
        tip("'br' / 'fr':", "bread, bridge, brown; frock, frame, frog.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - My Bicycle.pdf", title="My Bicycle",
         unit="Mridang &middot; Fun with Friends", build=ch1),
    dict(number=2, file="02 - Picture Reading.pdf", title="Picture Reading (OUT! OUT!)",
         unit="Mridang &middot; Fun with Friends", build=ch2),
    dict(number=3, file="03 - It is Fun.pdf", title="It is Fun",
         unit="Mridang &middot; Welcome to My World", build=ch3),
    dict(number=4, file="04 - Seeing without Seeing.pdf", title="Seeing without Seeing",
         unit="Mridang &middot; Welcome to My World", build=ch4),
    dict(number=5, file="05 - Come Back Soon.pdf", title="Come Back Soon",
         unit="Mridang &middot; Going Places", build=ch5),
    dict(number=6, file="06 - Between Home and School.pdf", title="Between Home and School",
         unit="Mridang &middot; Going Places", build=ch6),
    dict(number=7, file="07 - This is My Town.pdf", title="This is My Town",
         unit="Mridang &middot; Going Places", build=ch7),
    dict(number=8, file="08 - A Show of Clouds.pdf", title="A Show of Clouds",
         unit="Mridang &middot; Life Around Us", build=ch8),
    dict(number=9, file="09 - My Name.pdf", title="My Name",
         unit="Mridang &middot; Life Around Us", build=ch9),
    dict(number=10, file="10 - The Crow.pdf", title="The Crow",
         unit="Mridang &middot; Life Around Us", build=ch10),
    dict(number=11, file="11 - The Smart Monkey.pdf", title="The Smart Monkey",
         unit="Mridang &middot; Life Around Us", build=ch11),
    dict(number=12, file="12 - Little Drops of Water.pdf", title="Little Drops of Water",
         unit="Mridang &middot; Harmony", build=ch12),
    dict(number=13, file="13 - We are all Indians.pdf", title="We are all Indians",
         unit="Mridang &middot; Harmony", build=ch13),
]
