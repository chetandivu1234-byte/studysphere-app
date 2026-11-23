"""Class 1 English (Mridang): chapters 4 to 6."""
from solution_kit import *  # noqa: F401,F403


def numbered_pictures():
    """Where each number goes on the page of four story pictures."""
    cells = (("3", "🙈", "top left", "He wakes up. The basket is empty. The monkeys are wearing the caps."),
             ("2", "😴", "top right", "He sleeps under the tree. The monkeys take the caps."),
             ("1", "🧺", "bottom left", "The cap-seller walks with a basket of caps on his head."),
             ("4", "🧢", "bottom right", "The monkeys throw the caps down. He gets them back."))
    return grid(2, ['<div class="pic step"><div class="n" style="width:34px;height:34px;font-size:15pt">%s</div>%s'
                    '<div class="w">%s picture</div><div class="s">%s</div></div>' % (n, E(e), where, text)
                    for n, e, where, text in cells], "margin-top:14px")


def market_stall():
    """Position words from the market: behind, left, right."""
    return ('<div class="grid" style="grid-template-columns:repeat(3,1fr);max-width:430px;margin:6px auto 0">'
            '<div></div>%s<div></div>%s%s%s</div>' % (
                pic("🍍", "pineapples", sub="<b>behind</b> the apples"),
                pic("🍉", "watermelon", sub="on the <b>left</b>"),
                pic("🍎", "apples", sub="in the middle"),
                pic("🍊", "oranges", sub="on the <b>right</b>")))


def ch4():
    s = []
    s.append(card(1, "The Cap-seller and the Monkeys: the story in order", "54 to 56",
        do("📖", "Read the story. Then tell it in your own words, in this order."),
        steps((("🧺", "A man sells caps. He carries them in a basket."), ("😴", "He sleeps under a tree."),
               ("🐒", "The monkeys take all the caps."), ("😠", "He wakes up. The monkeys copy all he does."),
               ("🧢", "He throws his cap. They throw theirs. He gets the caps back."))),
        answers((("What do you think the cap-seller would do now? (page 55)",
                  "He would %s his own cap into the basket, so that the monkeys %s him and throw their caps down too." % (key("throw"), key("copy"))),))))
    s.append(card(2, "A. Answer the following questions", "57",
        do("🗣️", "Answer in full sentences."),
        answers((("Do you have a cap? What is its colour?", "Yes, I have a cap. It is ________. (Say the colour of your cap.) / No, I do not have a cap."),
                 ("Why do you think the monkeys threw the caps in the basket?",
                  "Because monkeys %s what they see. The cap-seller threw his cap into the basket, so the monkeys did the same." % key("copy"))))))
    s.append(card(3, "B. What is the first sound of the words in each row?", "57",
        do("👂", "Say the three words in each row. They all begin with the same sound."),
        sound_columns((("c", (("🧢", "cap"), ("🐱", "cat"), ("🧥", "coat"))), ("m", (("🐒", "monkey"), ("🥭", "mango"), ("🐭", "mouse"))),
                       ("b", (("🧺", "basket"), ("🏏", "bat"), ("⚽", "ball"))))),
        tip("Answers:", "row 1: <b>c</b> &nbsp; row 2: <b>m</b> &nbsp; row 3: <b>b</b>")))
    s.append(card(4, "A. Circle the words that start with the same sound", "57",
        do("✏️", "Read each row. Circle every word that begins with the same sound as the first word."),
        chips((("car", "ring"), ("tap", ""), ("can", "ring"), ("rat", ""), ("cat", "ring"), ("hat", ""), ("cow", "ring")), 7),
        '<div style="height:8px"></div>',
        chips((("mat", "ring"), ("man", "ring"), ("pan", ""), ("mango", "ring"), ("banana", ""), ("mug", "ring"), ("rug", "")), 7),
        tip("Answers:", "row 1 (c): car, can, cat, cow. Row 2 (m): mat, man, mango, mug.")))
    s.append(card(5, "B. Write the numbers 1 to 4 next to the pictures", "58",
        do("🔢", "Think about what happened first, next, then and last. Write the number under each picture."),
        numbered_pictures(),
        tip("Story words:", "first, next, then, last. Use them when you tell the story.")))
    s.append(card(6, "C. Let's colour and write", "59",
        do("🖍️", "Colour each picture. Then write its name on the line."),
        pics(4, (("🌳", "a tree"), ("🐒", "a monkey"), ("🧢", "a cap"), ("🧺", "a basket")), small=False),
        tip("Remember:", "we write <b>a</b> before one thing: a tree, a cap.")))
    s.append(card(7, "D. Cats, rats, ants and more! Write their names", "59 to 62",
        do("✍️", "Say the letter and the name. Then write the name on the lines. The first letter is a capital."),
        pics(7, (("🐜", "Ant"), ("🐝", "Bee"), ("🐱", "Cat"), ("🐕", "Dog"), ("🐘", "Elephant"), ("🐟", "Fish"), ("🐐", "Goat"),
                 ("🐔", "Hen"), ("🖋️", "Inkpot"), ("🏺", "Jug"), ("🪁", "Kite"), ("🦁", "Lion"), ("🐒", "Monkey"), ("🪺", "Nest"),
                 ("🦉", "Owl"), ("🦜", "Parrot"), ("🪶", "Quill"), ("🐀", "Rat"), ("🐍", "Snake"), ("🐅", "Tiger"), ("👕", "Uniform"),
                 ("🚐", "Van"), ("🐋", "Whale"), ("🩻", "X-ray"), ("🐃", "Yak"), ("🦓", "Zebra")), first=True),
        own("Now write your name: begin with a <b>capital letter</b>, for example <b>A</b>nu or <b>R</b>avi.")))
    s.append(card(8, "Butterflies: up, down, in, out", "63",
        do("🦋", "Say the rhyme and move your hands like butterflies."),
        pics(4, (("⬆️", "up"), ("⬇️", "down"), ("➡️", "in"), ("⬅️", "out")), small=False),
        own("Replace butterflies with anything that moves: <b>birds</b>, <b>kites</b>, <b>bubbles</b>, <b>aeroplanes</b>. Then say the rhyme again.")))
    s.append(card(9, "A. Answer the questions: look up, look down", "64",
        do("🗣️", "Look around you and answer. Your answer can be different. These are examples."),
        rows((("🌳", "I see %s on the tree." % fill("birds and leaves")),
              ("🌱", "I see %s on the ground." % fill("ants and grass")),
              ("☁️", "I see %s in the sky." % fill("clouds and the sun")))),
        tip("Position words:", "<b>on</b> the tree, <b>on</b> the ground, <b>in</b> the sky.")))
    s.append(card(10, "B. Say and clap", "65",
        do("👏", "Say each line of the poem. Clap once for every word."),
        rows((("👏", "One word, one clap."), ("👏👏", "Two words in a line: two claps."), ("👏👏👏", "Three words in a line (up, up, up): three claps."))),
        tip("Try:", "do the same for the second poem on the page. Count the claps in each line.")))
    s.append(card(11, "A. Encircle the words that have p. B. Matching letters", "66",
        do("✏️", "Circle every word with the letter <b>p</b> in it. It can be at the start, in the middle or at the end."),
        chips((("put", "ring"), ("mat", ""), ("sat", ""), ("cap", "ring"), ("top", "ring"), ("cat", ""),
               ("pat", "ring"), ("fan", ""), ("apple", "ring"), ("pink", "ring"), ("tan", ""), ("tap", "ring")), 6),
        tip("Answers A:", "put, cap, top, pat, apple, pink, tap (7 words)."),
        rows((("1️⃣", "T &nbsp; %s &nbsp; p &nbsp; %s &nbsp; r" % (key("F"), key("F"))), ("2️⃣", "%s &nbsp; C &nbsp; d &nbsp; %s &nbsp; q" % (key("b"), key("b"))),
              ("3️⃣", "%s &nbsp; q &nbsp; n &nbsp; %s &nbsp; r" % (key("o"), key("o"))), ("4️⃣", "%s &nbsp; x &nbsp; M &nbsp; %s &nbsp; V" % (key("W"), key("W"))))),
        tip("Answers B:", "1. F and F &nbsp; 2. b and b &nbsp; 3. o and o &nbsp; 4. W and W")))
    s.append(card(12, "C. Match the words with the same first sound", "67",
        do("✏️", "Say each word. Draw a line to the word that begins with the same sound."),
        match([("", "hop"), ("", "sand"), ("", "jump"), ("", "run"), ("", "dance")],
              [("", "dog"), ("", "hide"), ("", "socks"), ("", "rat"), ("", "jet")],
              [(0, 1), (1, 2), (2, 4), (3, 3), (4, 0)]),
        tip("Two-part words:", "clap twice for mon-key, sell-er, bas-ket and don-key. Each has two syllables.")))
    s.append(card(13, "Catch me if you can", "68 to 70",
        do("📖", "Read the story of the cat and the rat. Then answer."),
        answers((("Who are in the story?", "A fat %s and a little %s." % (key("cat"), key("rat"))),
                 ("Where did the rat hide?", "First in a %s, then in a %s." % (key("hat"), key("box"))),
                 ("Did the cat catch the rat?", "%s. The lid of the box did not open." % key("No")))),
        pics(6, (("🐱", "cat"), ("🐀", "rat"), ("🎩", "hat"), ("🧎", "sat"), ("🧘", "mat"), ("🐖", "fat")), first=False),
        tip("Maze (page 70):", "start at the green arrow. Keep your pencil inside the path. If you reach a wall, go back and try the other way.")))
    s.append(card(14, "Let us listen: the -at words", "71",
        do("👂", "Close your eyes and listen to the words. Then make new words with <b>at</b>."),
        answers((("What is the first sound in each of these words?", "cat: %s &nbsp; bat: %s &nbsp; fat: %s &nbsp; sat: %s &nbsp; mat: %s &nbsp; hat: %s" % tuple(key(c) for c in "cbfsmh")),
                 ("What is common in all these words?", "They all end with %s. They rhyme." % key("at")))),
        pics(6, (("🏏", "%sat" % fill("B")), ("🐱", "%sat" % fill("C")), ("🧘", "%sat" % fill("M")),
                 ("🐖", "%sat" % fill("F")), ("🐀", "%sat" % fill("R")), ("🎩", "%sat" % fill("H"))), small=False),
        tip("C. Actions:", "catch the ball, throw the ball, hide under a table, open your bag, close your bag, say hurray!")))
    s.append(card(15, "Action words, and making a mask", "72",
        do("🎭", "Learn what each word means. Then make the cat mask."),
        pics(6, (("🤲", "catch"), ("📖", "open"), ("🤾", "throw"), ("🗣️", "say"), ("🙈", "hide"), ("📕", "close"))),
        steps((("✂️", "Cut out the mask with your teacher's help."), ("🕳️", "Make holes on the sides."),
               ("🧵", "Tie strings in the holes."), ("🐱", "Your mask is ready!"))),
        own("A rat mask is made the <b>same way</b>: draw a rat's face with round ears, cut it out, make holes, tie strings. Then act out the story.")))
    s.append(card(16, "Let us explore", "73",
        do("🔍", "Look around your home. Draw what you see and tell your friends about it."),
        pics(5, (("🐜", "insects"), ("🌼", "flowers"), ("🐦", "birds"), ("🐕", "animals"), ("🌳", "trees"))),
        own("Say two things about each drawing. For example: This is a butterfly. It has yellow wings.")))
    s.append(card(17, "A. Help these animals find their homes", "74",
        do("✏️", "Follow the path from each animal to its home."),
        match([("🐇", "rabbit"), ("🕷️", "spider"), ("🐝", "bee"), ("🐜", "ant"), ("🦁", "lion")],
              [("🕳️", "burrow (a hole in the ground)"), ("🕸️", "web"), ("🍯", "beehive"), ("⛰️", "anthill"), ("🪨", "den (a cave)")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)], row=58),
        own("B and C: ask someone at home for an animal story. Tell it in class in English, and draw pictures for it.")))
    return s


def ch5():
    s = []
    s.append(card(1, "A Farm: animals and their sounds", "75",
        do("🎵", "Sing the song. Then change the animal and its sound, and sing again."),
        pics(4, (("🐄", "cow", "moo-moo"), ("🐔", "hen", "cluck-cluck"), ("🐱", "cat", "meow-meow"), ("🐕", "dog", "bow-wow"),
                 ("🐐", "goat", "maa-maa"), ("🦆", "duck", "quack-quack"), ("🐖", "pig", "oink-oink"), ("🐑", "sheep", "baa-baa")), small=False),
        tip("In your language:", "say the sound the way you say it at home. For example, a cat says miaon-miaon.")))
    s.append(card(2, "Colour the farm and name the animals", "76",
        do("🖍️", "Colour the picture. Find each animal from the help box and say its name."),
        pics(7, (("🐱", "Cat"), ("🐄", "Cow"), ("🐐", "Goat"), ("🐖", "Pig"), ("🐔", "Hen"), ("🐓", "Cock"), ("🐦", "Sparrow"))),
        tip("Look for:", "the cow near the farmer, the goats by the fence, the cat near the cow, the pig in front, the hen and the cock with the chicks, and the sparrows on the ground.")))
    s.append(card(3, "Animals and Birds: what Jaggu tells us", "77 to 80",
        do("📖", "Read the lesson. Then say one thing about each animal and bird."),
        pics(6, (("🐕", "dog", "lives near the gate"), ("🐱", "cats", "jump up and down"), ("🐄", "cow", "eats grass"),
                 ("🐀", "rat", "is very small"), ("🐍", "snakes", "live in the field"), ("🐒", "monkeys", "swing in the trees"))),
        '<div style="height:9px"></div>',
        pics(5, (("🐦‍⬛", "crow", "black"), ("🕊️", "pigeon", "grey"), ("🐦", "sparrow", "a small bird"),
                 ("🦜", "parrot", "green, red beak"), ("🦚", "peacock", "many colours"))),
        tip("This / These:", "<b>This is</b> a dog (one). <b>These are</b> cats (many).")))
    s.append(card(4, "A. Jungle animals. B. The last sound", "81",
        do("👂", "Say the names of the animals that live in the jungle. Then listen for the <b>last</b> sound of each word."),
        pics(3, (("🐅", "Tiger"), ("🦁", "Lion"), ("🐘", "Elephant")), small=False),
        '<div style="height:9px"></div>',
        pics(4, (("🧢", "ca%s" % fill("p")), ("🍯", "ja%s" % fill("m")), ("🖊️", "pe%s" % fill("n")), ("🔔", "bel%s" % fill("l"))), small=False),
        tip("Answers:", "rat ends with <b>t</b>. cap: <b>p</b> &nbsp; jam: <b>m</b> &nbsp; pen: <b>n</b> &nbsp; bell: <b>l</b>")))
    s.append(card(5, "C. Talking in pairs: colours", "82",
        do("👫", "One child asks. The other child answers with the colour."),
        pairs((("🦜", "What is the colour of a parrot?", "A parrot is %s." % fill("green")),
               ("🐦‍⬛", "What is the colour of a crow?", "A crow is %s." % fill("black")),
               ("🐀", "What is the colour of a rat?", "A rat is %s." % fill("grey")),
               ("🦚", "What is the colour of a peacock?", "Oh! It has many colours.")))))
    s.append(card(6, "Fun time: find the elephants", "83",
        do("🔍", "Look at the picture of the room. Find every elephant and say where it is."),
        rows((("🪟", "A big elephant is %s the window." % key("outside")), ("🖼️", "An elephant is %s the picture on the wall." % key("in")),
              ("🛋️", "Elephants are %s the cushions." % key("on")), ("🛏️", "Small elephants are %s the bedsheet." % key("on")))),
        tip("Position words:", "in, on, outside, behind. Use one in each sentence.")))
    return s


def ch6():
    s = []
    s.append(card(1, "Fun with Pictures: fruits and vegetables", "84 and 85",
        do("🗣️", "Look at the picture. Answer the questions aloud."),
        answers((("What do you see in this picture?", "I see many %s and %s." % (key("fruits"), key("vegetables"))),
                 ("Say the names of the fruits and vegetables that you see.", "Point to each one and say its name. The pictures below will help you."),
                 ("How many fruits are there? How many vegetables?", "Count each <b>kind</b> once, pointing as you count. Count the fruits first, then the vegetables."),
                 ("Can you name the fruits that are red in colour?", "%s, %s, %s and the inside of a %s." % (key("apple"), key("pomegranate"), key("cherries"), key("watermelon"))),
                 ("Can you name the green vegetables?", "%s, %s and %s." % (key("capsicum"), key("bottle gourd"), key("green chillies"))),
                 ("Which fruits and vegetables do you like the most?", "I like ________ and ________ the most."),
                 ("Why do we eat fruits and vegetables?", "They keep us %s and %s." % (key("healthy"), key("strong"))))),
        tip("Fruits:", "banana, mango, apple, pear, lemon, cherries, watermelon, pineapple, pomegranate."),
        tip("Vegetables:", "cauliflower, cabbage, capsicum, potato, carrot, bottle gourd, radish, green chillies, ginger.")))
    s.append(card(2, "Fruits for all", "86 and 87",
        do("🥭", "Read the poem. Then answer."),
        answers((("With whom does the tree share its fruits?",
                  "With the %s, the %s, the %s, the %s, and with %s." % (key("traveller"), key("bird"), key("squirrel"), key("rabbit"), key("you and me"))),
                 ("What do you share with your brother, sister or friends?", "I share my ________. (toys, food, books, crayons)"))),
        pics(5, (("🧳", "traveller", "rests under the tree"), ("🐦", "bird", "nests on the tree"), ("🐿️", "squirrel", "runs up the tree"),
                 ("🐇", "rabbit", "lives under the tree"), ("🧒", "you and me", "we share"))),
        rings((("for", "5 times"), ("on", "2 times"))),
        steps((("🍎", "Bring one fruit to class."), ("🚰", "Wash it well."), ("🔪", "Your teacher cuts the fruits."), ("🥗", "Eat the fruit chaat together.")))))
    s.append(card(3, "A Visit to the Market", "88 to 90",
        do("📖", "Read the lesson. Then say what Mini saw."),
        answers((("Who is Mini's father? When do they go to the market?", "He is a %s. They go every %s." % (key("farmer"), key("Saturday"))),
                 ("Which flowers did Mini see?", "%s, %s and %s." % (key("roses"), key("marigolds"), key("jasmine"))),
                 ("What did they carry home?", "Mini had a small basket of %s. Her father had a bag of %s." % (key("flowers"), key("fruits"))))),
        market_stall(),
        tip("Position words:", "<b>behind</b>, on the <b>left</b>, on the <b>right</b>. Use them to say where things are.")))
    s.append(card(4, "Let us speak, and read these aloud", "91 and 92",
        do("🗣️", "Answer about the market near you. Then read the names of the fruits and vegetables."),
        own("Is there a market near your house? Do you go there? With whom? What do you like best? For example: Yes, I go with my mother. I like the fruit shop best."),
        pics(7, (("🍅", "tomatoes"), ("🥔", "potatoes"), ("🍊", "oranges"), ("🧅", "onions"), ("🍆", "brinjals"), ("🍈", "jackfruit"), ("🥭", "mangoes"),
                 ("🥕", "carrots"), (RADISH, "radish"), ("🥬", "cabbages"), ("🍐", "guava"), ("🫛", "peas"), ("🥦", "cauliflowers"), ("🍍", "pineapples")))))
    s.append(card(5, "B. Think of words for the pictures and read aloud", "93",
        do("📖", "Say a word for each picture. Then read the whole sentence."),
        rows((("👨", "Today, my %s took me to the %s." % (fill("father"), fill("market"))),
              ("🥗", "I saw many %s and %s there." % (fill("fruits"), fill("vegetables"))),
              ("🍊", "I liked the %s." % fill("oranges")),
              ("🍊", "My %s bought me an %s." % (fill("father"), fill("orange"))),
              ("🥔", "We bought %s and %s." % (fill("potatoes"), fill("onions"))),
              ("🍽️", "We had a good dinner."))),
        tip("Remember:", "we should not waste food.")))
    s.append(card(6, "Let us draw and write: colour words", "94",
        do("🖍️", "Draw and colour the fruits and vegetables you like. Then write the words."),
        pics(4, (("🥭", "yellow mango"), ("🍐", "green guava"), ("🍎", "red apple"), ("🍆", "purple brinjal"),
                 ("🍌", "yellow banana"), ("🥔", "brown potato"), ("🥕", "orange carrot"), (RADISH, "white radish"))),
        tip("Order:", "the colour word comes <b>first</b>, then the name: red apple.")))
    s.append(card(7, "B. Fill in the blanks", "96 and 97",
        do("✏️", "Look at the picture. Write <b>Yes</b> if the question is right, <b>No</b> if it is not. Then write the correct name."),
        pairs((("🧅", "Are these onions?", "Yes, they are. These are onions. (Done for you.)"),
               ("🍆", "Are these tomatoes?", "No, they are not. These are brinjals. (Done for you.)"),
               ("🍅", "Are these potatoes?", "%s, they are not. These are %s." % (fill("No"), fill("tomatoes"))),
               ("🥕", "Are these carrots?", "%s, they are. These are %s." % (fill("Yes"), fill("carrots"))),
               ("🌼", "Are these roses?", "%s, they are not. These are %s." % (fill("No"), fill("marigolds"))),
               ("🥔", "Are these pumpkins?", "%s, they are not. These are %s." % (fill("No"), fill("potatoes"))),
               ("🍊", "Are these mangoes?", "%s, they are not. These are %s." % (fill("No"), fill("oranges"))),
               ("🥦", "Are these cauliflower?", "%s, they are. They are %s." % (fill("Yes"), fill("cauliflowers"))),
               ("🥬", "Is this a cabbage?", "%s, it is. This is a %s." % (fill("Yes"), fill("cabbage"))))),
        tip("Remember:", "vegetables are good for health. We should eat them every day.")))
    return s


CHAPTERS = [
    dict(number=4, file="04 - The Cap-seller and the Monkeys.pdf", title="The Cap-seller and the Monkeys", unit="Mridang &middot; Unit 2", build=ch4),
    dict(number=5, file="05 - A Farm.pdf", title="A Farm", unit="Mridang &middot; Unit 2", build=ch5),
    dict(number=6, file="06 - Fun with Pictures.pdf", title="Fun with Pictures", unit="Mridang &middot; Unit 3", build=ch6),
]
