"""Class 1 English (Mridang): chapters 7 to 9."""
from solution_kit import *  # noqa: F401,F403

SQUARE = drawing('<rect x="8" y="8" width="32" height="32" fill="none" stroke="#EA580C" stroke-width="3.5"/>')
TRIANGLE = drawing('<path d="M24 6 L42 40 H6 Z" fill="none" stroke="#EA580C" stroke-width="3.5"/>')
CIRCLE = drawing('<circle cx="24" cy="24" r="17" fill="none" stroke="#EA580C" stroke-width="3.5"/>')


def shapes_match():
    """Food on the left, its shape on the right."""
    foods = (("🫓", "roti"), ("🍞", "slice of bread"), ("🥟", "samosa"))
    shapes = ((SQUARE, "square"), (TRIANGLE, "triangle"), (CIRCLE, "circle"))
    links = ((0, 2), (1, 0), (2, 1))
    colors = ("#DC2626", "#2563EB", "#059669")
    left = "".join('<div class="pic" style="border-color:%s;border-width:3px">%s<div class="w">%s</div></div>'
                   % (colors[i], E(e), w) for i, (e, w) in enumerate(foods))
    order = {b: colors[a] for a, b in links}
    right = "".join('<div class="pic" style="border-color:%s;border-width:3px">%s<div class="w">%s</div></div>'
                    % (order[i], svg, w) for i, (svg, w) in enumerate(shapes))
    lines = "".join('<path d="M0 %d C 60 %d, 60 %d, 120 %d" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                    % (43 + a * 96, 43 + a * 96, 43 + b * 96, 43 + b * 96, colors[a]) for a, b in links)
    return ('<div style="display:grid;grid-template-columns:1fr 120px 1fr;max-width:520px;margin:4px auto 0;align-items:start">'
            '<div class="grid">%s</div><svg viewBox="0 0 120 280" width="120" height="280">%s</svg><div class="grid">%s</div></div>'
            % (left, lines, right))


def season_columns():
    data = (("☀️", "Summer", ("hot", "holidays", "mango", "ice cream", "cotton clothes")),
            ("❄️", "Winter", ("cold", "woollen cap", "sweater", "fog", "blanket")),
            ("🌧️", "Monsoon", ("umbrella", "clouds", "rain", "puddles", "raincoat")),
            ("🌸", "Spring", ("colourful", "new leaves", "flowers", "butterflies", "birds")))
    return grid(4, ['<div>%s<div class="grid" style="margin-top:8px;gap:6px">%s</div></div>'
                    % (pic(e, name, small=False),
                       "".join('<div class="chip%s" style="font-size:11pt">%s</div>' % (" ok" if i < 2 else "", w)
                               for i, w in enumerate(words))) for e, name, words in data])


def rainbow():
    colors = (("Violet", "#7C3AED"), ("Indigo", "#4338CA"), ("Blue", "#2563EB"), ("Green", "#16A34A"),
              ("Yellow", "#FACC15"), ("Orange", "#F97316"), ("Red", "#DC2626"))
    return grid(7, ['<div class="pic sm"><div style="height:34px;border-radius:10px;background:%s;margin:2px 6px 5px"></div>'
                    '<div class="w">%s</div></div>' % (c, n) for n, c in colors])


def ch7():
    s = []
    s.append(card(1, "The Food we Eat: sharing lunch", "98 and 99",
        do("📖", "Read what each child has for lunch. Then answer."),
        pics(6, (("🍎", "fruits"), ("🫓", "poori and aloo sabzi"), ("🫓", "roti and sabzi"), ("🍚", "idli and chutney"),
                 ("🥙", "gobhi paratha"), ("🥞", "chilla"))),
        answers((("What happens in the story?", "One child has %s because her mother is sick. Her friends %s their paratha and chilla. She says %s." % (
                     key("no lunch"), key("share"), key("thank you"))),
                 ("Where do you sit when you have lunch at school?", "I sit ________. (in the classroom, in the dining hall, under a tree)"),
                 ("How do you share your food with your friends?", "I give my friend ________ from my lunch box."),
                 ("When you were hungry, did anyone share food with you?", "Yes, my friend ________ shared ________ with me. / No."))),
        rings((("have", "I have fruits."), ("share", "give some to others"), ("thank you", "say it when someone helps"))),
        tip("Sight words:", "from, for, them, their, they, has, she, have.")))
    s.append(card(2, "A. Think of words for the pictures and read aloud", "100",
        do("📖", "Say a word for each picture. Then read the whole sentence."),
        rows((("🥗", "We eat %s and %s which farmers grow." % (fill("fruits"), fill("vegetables"))),
              ("🍯", "Some farmers keep %s." % fill("beehives")),
              ("🐝", "We get honey from %s." % fill("bees")),
              ("🐄", "Some %s keep %s." % (fill("farmers"), fill("cows"))),
              ("🥛", "We get milk from cows. We make curds and butter from the milk."),
              ("🧑‍🌾", "We should say 'thank you' to %s." % fill("farmers")))),
        tip("Remember:", "farmers work hard to grow our food. We should not waste food.")))
    s.append(card(3, "Let us speak: food on the table", "101",
        do("🗣️", "Look at the picture of the food. Answer the questions."),
        answers((("Name the food items you see in the picture.",
                  "%s, %s, %s, %s, %s, %s, %s, %s, %s and %s." % tuple(key(w) for w in (
                      "idli", "soup", "samosa", "poori", "dosa", "rice and dal", "roti", "jalebi", "momos", "cupcakes"))),
                 ("Which is your favourite sweet?", "My favourite sweet is ________. (jalebi, laddoo, kheer, gulab jamun)"),
                 ("Who cooks food at home?", "My ________ cooks food at home."),
                 ("Do you pick up your plate after a meal?", "Yes, I pick up my plate and put it in the sink.")))))
    s.append(card(4, "B. Match the food item to its shape", "102",
        do("✏️", "Look at the shape of each food. Draw a line to the same shape."),
        shapes_match(),
        tip("Answers:", "roti: circle &nbsp; slice of bread: square &nbsp; samosa: triangle"),
        own("Draw and colour the special dishes you eat at home. Say their names.")))
    s.append(card(5, "Fun with Words: clap the syllables", "103",
        do("👏", "Say each word and clap for every part (syllable) you hear."),
        chips([(w, "") for w in ("man", "hut", "go", "cat", "mat", "sit", "food", "eat", "come")], 9),
        tip("One clap:", "these words have only <b>one</b> part."),
        grid(7, ['<div class="chip">%s</div>' % w for w in (
            "far%smer", "car%srot", "mar%sket", "brin%sjal", "man%sgo", "break%sfast", "din%sner")]).replace("%s", '<span style="color:#E11D48"> · </span>'),
        tip("Two claps:", "these words have <b>two</b> parts: far-mer, car-rot, mar-ket, brin-jal, man-go, break-fast, din-ner.")))
    s.append(card(6, "Match the images to the sentences", "104",
        do("✏️", "Look at each picture. Draw a line to the sentence about it."),
        match([("🧢", "1st picture: a cap"), ("🐄", "2nd picture: a cow"), ("🍱", "3rd picture: a plate of food"),
               ("🚙", "4th picture: a jeep"), ("🍊", "5th picture: oranges")],
              [("", "This cow is brown."), ("", "These are four oranges."), ("", "This is a purple cap."),
               ("", "This is my lunch."), ("", "This is a green jeep.")],
              [(0, 2), (1, 0), (2, 3), (3, 4), (4, 1)]),
        tip("This / These:", "<b>This is</b> for one thing. <b>These are</b> for more than one (four oranges).")))
    s.append(card(7, "Riddles", "105",
        do("❓", "Read each riddle. Think, then write the answer."),
        pairs((("🍊", "I am a fruit. My name is my colour. Who am I?", "%s" % fill("Orange")),
               ("🥥", "I am hard and brown outside, soft and white inside. Who am I?", "%s" % fill("Coconut")),
               ("🧅", "I am a vegetable, pink or white. If you cut me, I make you cry. Who am I?", "%s" % fill("Onion")),
               ("🍇", "I am a fruit, green or purple. I come in a bunch. Who am I?", "%s" % fill("Grapes")))),
        tip("Check:", "the book gives these answers on page 118.")))
    return s


def ch8():
    s = []
    s.append(card(1, "The Four Seasons", "106 and 107",
        do("🎵", "Sing the song. Then say one thing about each season."),
        pics(4, (("☀️", "Summer", "hot: we like a dip in the pool"), ("🌸", "Spring", "flowers bloom, children play"),
                 ("🌧️", "Monsoon", "clouds bring rain, it feels cool"), ("❄️", "Winter", "cold: we enjoy the sun")), small=False),
        answers((("What do you wear in summer?", "I wear light %s clothes, like a t-shirt, shorts or a frock." % key("cotton")),
                 ("What do you wear in winter?", "I wear %s clothes, like a sweater, a cap and socks." % key("woollen")),
                 ("Which season do you like the most? Why?", "I like ________ the most, because ________.")))))
    s.append(card(2, "Look at the pictures and tell the story", "108",
        do("🗣️", "Look at pictures 1 to 4. Tell the story in your own words. This is one way to tell it."),
        steps((("☔", "A girl walks in the rain with her umbrella."), ("💨", "A strong wind blows. The umbrella flies away."),
               ("🐦‍⬛", "A crow catches the umbrella."), ("🪺", "The crows use it to keep their babies dry."))),
        tip("Story words:", "first, then, next, in the end.")))
    s.append(card(3, "Summer: what are they wearing?", "109",
        do("👕", "It is hot in Hyderabad. Look at the picture and say what each person is wearing."),
        rows((("👧", "Brinda", "is wearing a %s." % key("cotton frock")), ("👩", "Mother", "is wearing a %s." % key("salwar suit")),
              ("👨", "Father", "is wearing a %s." % key("shirt and pants")), ("👴", "Grandfather", "is wearing a %s." % key("kurta")),
              ("👵", "Grandmother", "is wearing a %s." % key("sari")), ("👦", "Brother", "is wearing a %s." % key("t-shirt and shorts")))),
        tip("Check with the picture:", "look at the colours too, and say them: Mother is wearing a pink sari.")))
    s.append(card(4, "Winter: what is Prithvi wearing?", "110",
        do("🧣", "It is cold in Shimla. Say what Prithvi is wearing and what you see."),
        pics(5, (("🧢", "woollen cap"), ("🧥", "jacket"), ("🧣", "muffler"), ("🧤", "gloves"), ("🥾", "boots"))),
        answers((("What things do you see in the picture?", "I see %s, a %s, %s, %s and people playing in the snow." % (
            key("snow"), key("house"), key("trees"), key("snowballs"))),))))
    s.append(card(5, "Monsoon: circle the words you see in the picture", "110",
        do("✏️", "Look at the picture. Circle a word only if you can see that thing."),
        chips((("pot", ""), ("puddle", "ring"), ("mud", "ring"), ("house", "ring"), ("roses", ""), ("raindrops", "ring"),
               ("cat", "ring"), ("umbrella", "ring"), ("boat", "ring"), ("mat", ""), ("sun", "ring")), 6),
        tip("Answers:", "puddle, mud, house, raindrops, cat, umbrella, boat, sun (8 words). Not in the picture: pot, roses, mat.")))
    s.append(card(6, "A. Say the names of the clothes we wear", "111",
        do("🗣️", "Look at each picture and say the name of the clothes."),
        pics(5, (("🥻", "sari"), ("🧍", "dhoti-kurta"), ("👔", "shirt"), ("🧢", "cap"), ("👗", "frock"),
                 ("👖", "pants"), ("🧍‍♀️", "salwar suit"), ("👕", "t-shirt"), ("🧍‍♂️", "lungi-angavastram"))),
        tip("Say:", "I am wearing a ________ today.")))
    s.append(card(7, "Let us do: a paper hat", "112",
        do("✂️", "Take a sheet of paper and follow the steps."),
        steps((("📄", "Fold the paper in half, the long way."), ("📄", "Fold it again."), ("↘️", "Open it. Bring the two top corners to the centre."),
               ("⬆️", "Fold one lower flap upward."), ("🔁", "Do the same on the other side."), ("🎩", "Your hat is ready. Put it on!")),
              arrows=False, columns=3)))
    s.append(card(8, "Rain songs", "113",
        do("🎵", "Sing the two rain songs with actions."),
        pics(5, (("⛈️", "thunder"), ("💧", "raindrops"), ("🌿", "grass"), ("🌳", "trees"), ("🏠", "rooftops"))),
        tip("Sound words:", "<b>pitter patter</b> is the sound of rain falling.")))
    s.append(card(9, "Let us write: season words", "114",
        do("✏️", "Write the words that come to your mind for each season. Ticked words are given in the book."),
        season_columns(),
        own("Add words of your own. For example: Summer: fan. Winter: bonfire. Monsoon: frogs. Spring: kites.")))
    return s


def ch9():
    s = []
    s.append(card(1, "Anandi's Rainbow: the colours", "115 and 116",
        do("🌈", "Read the story. Learn the seven colours of the rainbow in order."),
        rainbow(),
        answers((("Who are in the story?", "%s and her cat, %s." % (key("Anandi"), key("Milli"))),
                 ("What did Anandi want to do?", "She wanted to %s the flowers of her garden with the colours of the rainbow." % key("paint")),
                 ("Which colour did she leave, and why?", "She left %s, so that the %s may look bright." % (key("yellow"), key("Sun"))),
                 ("What happened to the rainbow in the end?", "After giving its colours to the flowers and the Sun, the rainbow was %s." % key("gone")))),
        tip("How she coloured:", "one flower violet, one indigo, one blue, the leaves green, one orange, one red.")))
    s.append(card(2, "Let us speak: the rainbow and the sky", "117",
        do("🗣️", "Answer in full sentences."),
        answers((("Have you seen a rainbow?", "Yes, I have seen a rainbow. / No, I have not seen a rainbow."),
                 ("When did you see it?", "I saw it %s." % key("after the rain")),
                 ("Where did you see it?", "I saw it %s." % key("in the sky")),
                 ("What is the colour of the sky during sunrise and sunset?", "The sky is %s, %s and %s." % (key("orange"), key("red"), key("pink")))))))
    s.append(card(3, "Let us do: clouds", "117",
        do("☁️", "Go outside and look at the sky. Draw what you see in the clouds."),
        pics(4, (("☁️", "a cloud"), ("🐘", "like an elephant?"), ("🐇", "like a rabbit?"), ("⛵", "like a boat?"))),
        own("Clouds change shape. Draw the shapes <b>you</b> see and tell your friends what they look like.")))
    s.append(card(4, "A. Write about yourself", "118",
        do("✏️", "Write about yourself on the lines. The red words are only examples."),
        rows((("🧒", "My name is %s." % fill("Anu")), ("🎂", "I am %s years old." % fill("six")),
              ("🏫", "I study in %s school." % fill("Sunrise Public")), ("🎨", "My favourite colour is %s." % fill("blue")),
              ("❤️", "I like %s." % fill("to play with my friends")))),
        tip("Remember:", "names of people and schools begin with a <b>capital letter</b>.")))
    s.append(card(5, "B. Colour the Indian flag", "118",
        do("🖍️", "Colour the three bands in this order, from top to bottom."),
        FLAG,
        rows((("🟧", "Top", "saffron"), ("⬜", "Middle", "white, with a navy blue wheel that has 24 spokes"), ("🟩", "Bottom", "green"))),
        tip("Name:", "the wheel is called the <b>Ashoka Chakra</b>. Our flag is called the <b>Tiranga</b>.")))
    s.append(card(6, "Cat Mask", "119",
        do("🎭", "This mask is for the activity on page 72."),
        steps((("✂️", "Cut out the mask with your teacher's help."), ("🕳️", "Make holes on the sides."),
               ("🧵", "Tie strings in the holes."), ("🐱", "Wear it and act out the story.")))))
    return s


CHAPTERS = [
    dict(number=7, file="07 - The Food we Eat.pdf", title="The Food we Eat", unit="Mridang &middot; Unit 3", build=ch7),
    dict(number=8, file="08 - The Four Seasons.pdf", title="The Four Seasons", unit="Mridang &middot; Unit 4", build=ch8),
    dict(number=9, file="09 - Anandi's Rainbow.pdf", title="Anandi's Rainbow", unit="Mridang &middot; Unit 4", build=ch9),
]
