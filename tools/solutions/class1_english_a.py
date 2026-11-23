"""Class 1 English (Mridang): chapters 1 to 3."""
from solution_kit import *  # noqa: F401,F403


def body_match():
    """Three-column matching for 'Match the parts of the body' (pictures on both sides)."""
    words = ["Head", "Nose", "Eye", "Ear", "Cheek", "Hand", "Tongue", "Arm", "Mouth", "Foot", "Leg"]
    left = [("Hand", "✋"), ("Eye", "👁️"), ("Arm", "💪"), ("Head", "👦"), ("Leg", "🦵"), ("Tongue", "👅")]
    right = [("Ear", "👂"), ("Nose", "👃"), ("Foot", "🦶"), ("Cheek", "😊"), ("Mouth", "👄")]
    colors = dict(zip(words, PALETTE))
    word_y = {w: 34 + i * 48 for i, w in enumerate(words)}
    lines, nodes = [], []
    for side, items, x_pic, x_from, x_to, gap, top in (("l", left, 72, 112, 282, 91, 52), ("r", right, 628, 588, 418, 105, 70)):
        for i, (name, emoji) in enumerate(items):
            y = top + i * gap
            bend = 80 if side == "l" else -80
            lines.append('<path d="M%d %d C %d %d, %d %d, %d %d" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
                         % (x_from, y, x_from + bend, y, x_to - bend, word_y[name], x_to, word_y[name], colors[name]))
            nodes.append('<circle cx="%d" cy="%d" r="38" fill="#fff" stroke="%s" stroke-width="5"/>'
                         '<text class="e" x="%d" y="%d" font-size="40" text-anchor="middle">%s</text>'
                         % (x_pic, y, colors[name], x_pic, y + 14, emoji))
    for name in words:
        y = word_y[name]
        nodes.append('<rect x="282" y="%d" width="136" height="38" rx="19" fill="%s"/>'
                     '<text x="350" y="%d" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">%s</text>'
                     % (y - 19, colors[name], y + 7, name))
    return '<svg viewBox="0 0 700 560" width="100%%" style="display:block">%s</svg>' % "".join(lines + nodes)


def ch1():
    s = []
    s.append(card(1, "Sing and learn the new words", "1 and 2",
        do("🎵", "Sing the song with actions. Then point to each picture and say the word aloud."),
        pics(7, (("✋", "hand"), ("🦵", "leg"), ("👦", "head"), ("👁️", "eye"), ("👂", "ear"), ("👃", "nose"), ("👄", "mouth"))),
        tip("Actions:", "clap with your hands, tap with your legs, open your eyes wide, and move your head from side to side.")))
    s.append(card(2, "Circle the words in the song", "2",
        do("✏️", "Find these three small words in the song. Draw a circle around each one, every time you see it."),
        rings((("One", "3 times<br>It is the <b>first word</b> of a line."),
               ("Two", "5 times<br>It is the <b>first word</b> of a line."),
               ("to", "12 times<br>It is in the <b>middle</b> of a line."))),
        tip("Check:", "count your circles. 3 + 5 + 12 = 20 circles in all. <b>Two</b> has a <b>w</b> in it. <b>to</b> is the short word with no w.")))
    s.append(card(3, "Parts of the Body: action song", "3",
        do("🙌", "Stand up. Touch each part of your body as you sing its name, in this order."),
        arrows((("👦", "head"), ("🤷", "shoulders"), ("🦵", "knees"), ("🦶", "toes"))),
        arrows((("👀", "eyes"), ("👂", "ears"), ("👄", "mouth"), ("👃", "nose"))),
        tip("Tip:", "sing slowly the first time. Then sing a little faster each time.")))
    s.append(card(4, "A. Repeat after the teacher", "4",
        do("🗣️", "Your teacher says a sentence. You say the same sentence and do the action."),
        rows((("👏", "I clap with my %s." % key("hands")), ("🦶", "I tap with my %s." % key("feet")),
              ("👀", "I look with my %s." % key("eyes")), ("🚶", "I walk with my %s." % key("legs")))),
        tip("Remember:", "every sentence starts with <b>I</b> and ends with a full stop.")))
    s.append(card(5, "B. Talk in pairs", "5",
        do("👫", "One friend points and asks. The other friend answers. Then change turns."),
        pairs((("👃", "What is this?", "This is my %s." % key("nose")),
               ("🤷", "What are these?", "These are my %s." % key("shoulders")),
               ("👄", "What is this?", "This is my %s." % key("mouth")),
               ("👂", "What are these?", "These are my %s." % key("ears")),
               ("🙌", "What are these?", "These are my %s." % key("hands")),
               ("🦵", "What are these?", "These are my %s." % key("legs")))),
        tip("One or many?", "For <b>one</b> thing say <b>this is</b> (one nose, one mouth). For <b>two</b> things say <b>these are</b> (two ears, two hands, two legs).")))
    s.append(card(6, "Match the parts of the body", "6",
        do("✏️", "Draw a line from each picture to its name. Follow the coloured lines with your finger first."),
        body_match(),
        tip("Check:", "11 pictures, 11 names, 11 lines. No name is left alone.")))
    s.append(card(7, "Let us read", "7",
        do("📖", "Look at the picture. Read the word. Then read the whole sentence."),
        rows((("👀", "Eyes", "I %s with my eyes." % key("see")), ("👂", "Ears", "I %s with my ears." % key("hear")),
              ("👃", "Nose", "I %s with my nose." % key("smell")), ("👄", "Mouth", "I %s with my mouth." % key("eat")),
              ("🖐️", "Skin", "I %s with my skin." % key("feel")))),
        tip("Five senses:", "see, hear, smell, eat (taste) and feel.")))
    s.append(card(8, "My Hand", "8",
        do("🎨", "This is a drawing activity. Your own drawing is the answer. Follow the four steps."),
        steps((("✋", "Put one palm in the middle of the box."), ("✏️", "With the other hand, draw around it."),
               ("🖍️", "Colour and decorate your hand."), ("👫", "Compare it with your friend's drawing.")), arrows=False),
        tip("Look for:", "five fingers. One is the thumb. Is your friend's hand bigger or smaller?")))
    s.append(card(9, "Washing Hands", "9",
        do("🧼", "Listen to each step and do it. This is the right order."),
        steps((("🚰", "Open the tap, or pour water on your hands."), ("🧼", "Rub soap on your hands."),
               ("🤲", "Wash between the fingers."), ("💦", "Rinse your hands again."))),
        tip("When?", "Before you eat, after you play, and after you use the toilet.")))
    s.append(card(10, "Alphabet song and writing A to F", "10",
        do("✍️", "Sing the alphabet song. Then write each capital letter and small letter between the lines."),
        letters((("A a", "A: two slanting lines, then a small line across."), ("B b", "B: one standing line, then two round bumps."),
                 ("C c", "C: one open curve, like a moon."), ("D d", "D: one standing line, then one big bump."),
                 ("E e", "E: one standing line, then three lines across."), ("F f", "F: one standing line, then two lines across."))),
        tip("Lines:", "capital letters touch the <b>top</b> line and sit on the <b>bottom</b> line. Small a, c and e stay below the dotted middle line. Small b, d and f are tall.")))
    s.append(card(11, "Phonics song: a to z", "11 and 12",
        do("🎶", "Say the letter, then its sound three times, then the word. The first letter is red."),
        pics(7, (("🐜", "ant"), ("🎒", "bag"), ("🐱", "cat"), ("🐕", "dog"), ("🥚", "egg"), ("🐟", "fish"), ("🐐", "goat"),
                 ("🛖", "hut"), ("🧊", "ice-cube"), ("🏺", "jug"), ("🪁", "kite"), ("🦁", "lion"), ("🥭", "mango"), ("👃", "nose"),
                 ("🍊", "orange"), ("🦜", "parrot"), ("🛏️", "quilt"), ("🐀", "rat"), ("☀️", "sun"), (TABLE, "table"),
                 ("☂️", "umbrella"), ("🚐", "van"), (WELL, "well"), ("🩻", "x-ray"), ("🧶", "yarn"), ("🦓", "zebra")), first=True),
        tip("Say it like this:", "a is for ant ... a ... a ... ant. Do the same for every picture.")))
    s.append(card(12, "Letter sounds", "13",
        do("👂", "Read down each column. All three words in a column begin with the same sound."),
        sound_columns((("a", (("🪓", "axe"), ("🐜", "ant"), ("💪", "arm"))), ("b", (("🎒", "bag"), ("🐝", "bee"), ("👦", "boy"))),
                       ("c", (("🛒", "cart"), ("🧢", "cap"), ("🐱", "cat"))), ("d", (("🕳️", "den"), ("🚪", "door"), ("🐕", "dog"))),
                       ("e", (("🥚", "egg"), ("👂", "ear"), ("🐘", "elephant"))))),
        tip("Den:", "a den is the home of a wild animal, like a lion or a fox.")))
    s.append(card(13, "Find the odd one out", "14",
        do("🔎", "Say the three words in each row. Listen to the first sound. Circle the word that begins with a different sound."),
        odd_one_out(((("🎒", "bag", False), ("🧢", "cap", True), ("🎈", "balloon", False),
                      "<b>bag</b> and <b>balloon</b> begin with <b>b</b>.<br><b>cap</b> begins with <b>c</b>."),
                     (("🍎", "apple", False), ("🐜", "ant", False), ("🕒", "clock", True),
                      "<b>apple</b> and <b>ant</b> begin with <b>a</b>.<br><b>clock</b> begins with <b>c</b>."),
                     (("🥚", "egg", True), ("🐕", "dog", False), ("🥁", "drum", False),
                      "<b>dog</b> and <b>drum</b> begin with <b>d</b>.<br><b>egg</b> begins with <b>e</b>."))),
        tip("Answers:", "1. cap &nbsp; 2. clock &nbsp; 3. egg")))
    return s


def ch2():
    s = []
    s.append(card(1, "Greetings", "15",
        do("🙏", "Read when we say each greeting. Then say it to your friend."),
        rows((("🙏", "Namaste", "when I meet someone."), ("🌅", "Good morning", "when I meet someone in the morning."),
              ("☀️", "Good afternoon", "when I meet someone in the afternoon."),
              ("🌇", "Good evening", "when I meet someone in the evening."), ("🌙", "Good night", "when I go to bed."))),
        tip("At home:", "how do you greet people in your own language? Say it too. For example: Namaskar, Vanakkam, Sat Sri Akal, Adaab.")))
    s.append(card(2, "A. Match the pictures with the sentences", "16",
        do("✏️", "Read each sentence. Draw a line to the picture that shows it."),
        match([("", "I comb my hair."), ("", "I see my teacher."), ("", "I eat my food."), ("", "I hear the bell ring."),
               ("", "I walk to school."), ("", "I play football.")],
              [("👩‍🏫", "1st picture: a teacher"), ("💇", "2nd picture: combing hair"), ("🔔", "3rd picture: a bell"),
               ("🍽️", "4th picture: eating"), ("⚽", "5th picture: a football"), ("🏫", "6th picture: a school")],
              [(0, 1), (1, 0), (2, 3), (3, 2), (4, 5), (5, 4)]),
        tip("Action words:", "comb, see, eat, hear, walk, play. Each one tells what I do.")))
    s.append(card(3, "A. Write these letters: G to P", "17",
        do("✍️", "Sing the ABC song again. Then write the capital and small letter between the lines."),
        letters((("G g", "G: a curve like C, then a small line in."), ("H h", "H: two standing lines, one line across."),
                 ("I i", "I: one standing line. Small i has a dot."), ("J j", "J: a line down with a hook. Small j has a dot."),
                 ("K k", "K: one standing line, two slanting lines."), ("L l", "L: a line down, then a line across."),
                 ("M m", "M: down, slant, slant, down."), ("N n", "N: down, slant, up."),
                 ("O o", "O: one round shape, closed."), ("P p", "P: one standing line, one bump on top."))),
        tip("Tails:", "small g, j and p have tails that go <b>below</b> the bottom line.")))
    s.append(card(4, "Letter sounds: f, g, h, i, j", "18",
        do("👂", "Read down each column. The three words begin with the same sound."),
        sound_columns((("f", (("🦊", "fox"), ("🦶", "foot"), ("🐟", "fish"))), ("g", (("🐐", "goat"), (GATE, "gate"), ("👧", "girl"))),
                       ("h", (("🏠", "house"), ("✋", "hand"), ("🛖", "hut"))), ("i", ((IRON, "iron"), ("🧊", "ice"), ("🖋️", "inkpot"))),
                       ("j", (("🧥", "jacket"), ("🍈", "jackfruit"), ("🏺", "jug")))))))
    s.append(card(5, "A. Encircle the picture with the same letter sound", "19",
        do("🔎", "Say the letter. Say the name of each picture. Circle the one that begins with that sound."),
        choose((("g", (("🏠", "house", False), ("👧", "girl", True), (IRON, "iron", False))),
                ("f", (("🌼", "flower", True), ("🐎", "horse", False), ("⭐", "star", False))),
                ("j", (("🍈", "jackfruit", True), ("🐝", "bee", False), ("✋", "hand", False))),
                ("h", (("🐱", "cat", False), ("🪁", "kite", False), ("🛖", "hut", True))))),
        tip("Answers:", "g: girl &nbsp; f: flower &nbsp; j: jackfruit &nbsp; h: hut")))
    s.append(card(6, "Hop a Little: action words", "20 and 21",
        do("🎵", "Sing the rhyme and do each action. These are the new words."),
        pics(5, (("🐇", "hop"), ("🤸", "jump"), ("🦶", "stamp"), ("🪢", "skip"), ("👆", "tap"),
                 ("💃", "dance"), ("🌀", "twist"), ("👋", "shake"), ("🥱", "yawn"), ("😴", "sleep"))),
        tip("More action words:", "run, walk, sit, stand, stretch. Do each one as you say it.")))
    s.append(card(7, "Picture Talk: the playground", "22 and 23",
        do("🗣️", "Look at the big picture for a while. Then answer in full sentences."),
        answers((("How many children are there in the picture?",
                  "Count them one by one. Touch each child as you count, on both pages, so you do not count anyone twice."),
                 ("What games are they playing?",
                  "They are playing on the %s, %s, %s, playing %s, floating %s and running." % (
                      key("swing"), key("skipping"), key("hopscotch"), key("seven stones"), key("paper boats"))),
                 ("Which is your favourite game?", "My favourite game is ________. (Say the game you like best.)"),
                 ("Some children are not playing games. What are they doing?",
                  "Some children are %s. Some are %s. Some are %s." % (key("reading books"), key("dancing"), key("eating"))))),
        tip("Speak like this:", "<b>They are</b> playing hopscotch. <b>She is</b> skipping. <b>He is</b> running.")))
    s.append(card(8, "Match the actions with the pictures", "24",
        do("✏️", "Read each sentence. Draw a line to the picture that shows the action."),
        match([("", "They are dancing."), ("", "She is jumping."), ("", "He is yawning."), ("", "She is hopping."), ("", "They are walking.")],
              [("🥱", "1st picture: a boy yawning"), ("💃", "2nd picture: two girls dancing"), ("🤸", "3rd picture: a girl jumping"),
               ("🚶", "4th picture: girl and grandfather"), ("🐇", "5th picture: hopscotch")],
              [(0, 1), (1, 2), (2, 0), (3, 4), (4, 3)]),
        tip("They / She / He:", "<b>They</b> is for two or more people. <b>She</b> is for a girl. <b>He</b> is for a boy.")))
    s.append(card(9, "Match the actions with the pictures (more)", "25",
        do("✏️", "Read each sentence. Draw a line to the picture that shows the action."),
        match([("", "Seema is running."), ("", "Kumar is stretching."), ("", "The dog is sleeping."), ("", "Vittal is bending."),
               ("", "The boy is skipping.")],
              [("🙆", "1st picture: arms stretched up"), ("🏃", "2nd picture: a girl running"), ("🪢", "3rd picture: a skipping rope"),
               ("🐕", "4th picture: a sleeping dog"), ("🙇", "5th picture: a boy bending")],
              [(0, 1), (1, 0), (2, 3), (3, 4), (4, 2)])))
    s.append(card(10, "Let us play: Hopscotch", "26",
        do("🎲", "Play the game with your friends. Then answer the four questions about your own turn."),
        steps((("✏️", "Draw the boxes 1 to 7 on the floor."), ("🦶", "Jump and hop, one foot in each box."),
               ("🔢", "Go from 1 to 7. Count aloud."), ("↩️", "Turn around and come back."))),
        own("Did you jump? Did you hop? Did you have fun? Did you count the numbers? Answer <b>Yes, I did</b> or <b>No, I did not</b>."),
        tip("Rule:", "if your foot goes outside the box, you are out.")))
    s.append(card(11, "A. Look at the picture and fill in the words", "27",
        do("✏️", "Look at each picture. Choose the action word from the boxes. Write one letter in each box of the puzzle."),
        pics(7, (("🪢", "skip", "girl with a rope"), ("🤸", "jump", "girl in the air"), ("🙇", "bend", "boy touching his toes"),
                 ("🍽️", "eat", "girl at the table"), ("💃", "dance", "two dancers"), ("😴", "sleep", "child in bed"),
                 ("🐇", "hop", "girl on hopscotch"))),
        tip("Help:", "some letters are already written in the puzzle. Count the boxes: <b>eat</b> and <b>hop</b> have 3 letters, <b>skip</b>, <b>jump</b> and <b>bend</b> have 4, <b>dance</b> and <b>sleep</b> have 5.")))
    s.append(card(12, "B. Write the missing letter", "28",
        do("✏️", "Say the name of the picture slowly. Write the missing middle letter."),
        pics(3, (("🖊️", "p%sn" % fill("e")), ("🐱", "c%st" % fill("a")), ("🐕", "d%sg" % fill("o")),
                 ("🔟", "t%sn" % fill("e")), ("⭐", "st%sr" % fill("a")), ("🚌", "b%ss" % fill("u")),
                 ("🚢", "sh%sp" % fill("i")), ("🏺", "j%sg" % fill("u")), ("🦊", "f%sx" % fill("o"))), small=False),
        tip("Answers:", "pen, cat, dog, ten, star, bus, ship, jug, fox. The missing letters are a, e, i, o, u.")))
    s.append(card(13, "Letter sounds: k, l, m, n, o", "29",
        do("👂", "Read down each column. The three words begin with the same sound."),
        sound_columns((("k", (("🫖", "kettle"), ("🪁", "kite"), ("🔑", "key"))), ("l", (("🍃", "leaf"), ("🦁", "lion"), ("🍋", "lemon"))),
                       ("m", (("👄", "mouth"), ("🥭", "mango"), ("🐭", "mouse"))), ("n", (("9️⃣", "nine"), ("🪺", "nest"), ("👃", "nose"))),
                       ("o", (("🦉", "owl"), ("🐂", "ox"), ("🍊", "orange")))))))
    s.append(card(14, "Play time and odd one out", "30",
        do("🔎", "First try the two fun tasks. Then say the words in each row and find the odd one out."),
        own("Turn the pages without using your hands (try your elbow or blow gently). Look into your partner's eyes and see who blinks first."),
        odd_one_out(((("🧢", "cap", True), ("🥭", "mango", False), ("🐭", "mouse", False),
                      "<b>mango</b> and <b>mouse</b> begin with <b>m</b>.<br><b>cap</b> begins with <b>c</b>."),
                     (("🦁", "lion", False), ("✋", "hand", True), ("🪔", "lamp", False),
                      "<b>lion</b> and <b>lamp</b> begin with <b>l</b>.<br><b>hand</b> begins with <b>h</b>."),
                     (("🪺", "nest", False), ("9️⃣", "nine", False), ("6️⃣", "six", True),
                      "<b>nest</b> and <b>nine</b> begin with <b>n</b>.<br><b>six</b> begins with <b>s</b>."))),
        tip("Answers:", "1. cap &nbsp; 2. hand &nbsp; 3. six")))
    s.append(card(15, "A. Write these letters: Q to Z", "31",
        do("✍️", "Sing the ABC song again. Then write the capital and small letter between the lines."),
        letters((("Q q", "Q: a round O with a small tail."), ("R r", "R: like P, with one slanting leg."),
                 ("S s", "S: one curvy line, like a snake."), ("T t", "T: a line down, a line across the top."),
                 ("U u", "U: down, curve, and up."), ("V v", "V: slant down, slant up."),
                 ("W w", "W: two V shapes joined."), ("X x", "X: two slanting lines that cross."),
                 ("Y y", "Y: a small v with a tail."), ("Z z", "Z: across, slant down, across."))),
        tip("Same shape:", "S, V, W, X and Z look the same in capital and small. Only the size changes.")))
    s.append(card(16, "Letter sounds: p, q, r, s, t", "32",
        do("👂", "Read down each column. The three words begin with the same sound."),
        sound_columns((("p", (("✏️", "pencil"), ("🏺", "pot"), ("🦜", "parrot"))), ("q", (("❓", "question mark"), ("🛏️", "quilt"), ("🪶", "quill"))),
                       ("r", (("🌈", "rainbow"), ("🌹", "rose"), ("💍", "ring"))), ("s", (("🥄", "spoon"), ("🦢", "swan"), ("7️⃣", "seven"))),
                       ("t", (("🔟", "ten"), ("🍅", "tomato"), (TABLE, "table"))))),
        tip("Quill:", "a quill is a pen made from a bird's feather.")))
    s.append(card(17, "A. Circle the picture with a different starting sound", "33",
        do("🔎", "Say the four words in each row. Three begin with the same sound. Circle the one that is different."),
        odd_one_out(((("🐟", "fish", False), ("🦊", "fox", False), ("🪶", "feather", False), ("🧢", "cap", True),
                      "fish, fox, feather begin with <b>f</b>. <b>cap</b> begins with <b>c</b>. (Done for you.)"),
                     (("🐝", "bee", False), ("🔔", "bell", False), ("🍅", "tomato", True), ("⚽", "ball", False),
                      "bee, bell, ball begin with <b>b</b>. <b>tomato</b> begins with <b>t</b>."),
                     (("✋", "hand", False), ("🐜", "ant", True), ("🛖", "hut", False), ("🐎", "horse", False),
                      "hand, hut, horse begin with <b>h</b>. <b>ant</b> begins with <b>a</b>."),
                     (("🕒", "clock", True), ("🖊️", "pen", False), ("🏺", "pot", False), ("🦜", "parrot", False),
                      "pen, pot, parrot begin with <b>p</b>. <b>clock</b> begins with <b>c</b>."))),
        tip("B. Mirror:", "hold the page in front of a mirror. <b>H</b> and <b>A</b> look the <b>same</b>. <b>B</b> and <b>C</b> look <b>turned around</b>.")))
    s.append(card(18, "Picture Talk: a family at home", "34 and 35",
        do("🗣️", "Look at the picture of the family getting ready for a festival. Then answer."),
        answers((("Can you identify the family members in this picture?",
                  "It is a joint family. I can see the %s, %s, %s, %s, %s, %s and the %s." % (
                      key("grandfather"), key("grandmother"), key("father"), key("mother"), key("uncle"), key("aunt"), key("children"))),
                 ("What are they doing?",
                  "They are making a %s, decorating the door, combing hair, feeding the cow and washing the scooter." % key("rangoli")),
                 ("How do you help your family?", "I help by ________. (For example: I water the plants. I put away my toys.)"),
                 ("What did you like the most in this picture?", "I liked ________ the most. (Say any one thing you liked.)")))))
    s.append(card(19, "My Family: who does what?", "36",
        do("🎵", "Sing the song. Then say who does each thing with the child."),
        pics(5, (("👩", "mother", "plays"), ("👨", "father", "eats"), ("🧒", "brother, sister", "dance"),
                 ("👵", "grandmother", "sings"), ("👴", "grandfather", "reads"))),
        tip("Remember:", "everyone answers <b>Yes, I shall</b>. People in a family do things together.")))
    s.append(card(20, "The Sparrow Family", "37 and 38",
        do("📖", "Read the story. Learn the new words. Then tell the story in this order."),
        pics(5, (("🪺", "nest"), ("🐦", "sparrow"), ("🥚", "egg"), ("👵", "grandmother"), ("👴", "grandfather"),
                 ("👩", "aunt"), ("👨", "uncle"), ("🧒", "cousin"), ("👩", "mother"), ("👨", "father"))),
        rings((("and", "joins two names or things"), ("they", "more than one"), ("them", "more than one"))),
        steps((("🪺", "Mama and Papa make a soft, warm nest."), ("🥚", "Mama lays three small eggs."),
               ("🐣", "The eggs break. Three babies come out."), ("🐛", "Papa brings food. The family visits."),
               ("🕊️", "The babies grow and fly into the sky."))),
        tip("Sight words:", "find <b>and</b>, <b>they</b> and <b>them</b> in the story and read them quickly.")))
    s.append(card(21, "Let us speak: my family", "39",
        do("🗣️", "These questions are about you. Answer in full sentences."),
        answers((("Who are there in your family?", "There are ________ people in my family: my mother, my father, ________."),
                 ("How do you help each other?", "We help each other by ________. (cooking, cleaning, sharing)"),
                 ("What are the names of your grandparents?", "My grandfathers are ________ and ________. My grandmothers are ________ and ________."),
                 ("Which bird do you see around your house?", "I see a ________. (sparrow, crow, pigeon, parrot, myna)"),
                 ("If you were the baby sparrow, where would you go flying?", "I would fly to ________. (the park, the hills, my grandmother's house)"),
                 ("What do you think the baby sparrows saw from the sky?", "They saw %s, %s, %s and %s." % (key("trees"), key("houses"), key("rivers"), key("clouds"))))),
        tip("Family words in Hindi (example):", "Mother: Maa &nbsp; Father: Pitaji &nbsp; Grandmother: Dadi or Nani &nbsp; Grandfather: Dada or Nana &nbsp; Elder brother: Bhaiya &nbsp; Elder sister: Didi &nbsp; Aunt: Chachi, Bua or Mausi &nbsp; Uncle: Chacha or Mama. Say them in <b>your</b> language.")))
    s.append(card(22, "A. Draw a picture of your family", "40",
        do("🎨", "Your own drawing is the answer. Follow the steps, then tell the class about it."),
        steps((("👨‍👩‍👧", "Draw each person in your family."), ("🐶", "Add pets, plants or trees."),
               ("🖍️", "Colour your picture."), ("🗣️", "Tell the class: This is my ...")), arrows=False),
        tip("Say:", "This is my mother. This is my brother. This is our dog. We love our family.")))
    s.append(card(23, "Words that begin with f and m", "41",
        do("👂", "<b>father</b> begins with the f sound. <b>mother</b> begins with the m sound. Read each word aloud."),
        sound_columns((("f", (("🦊", "fox"), ("🍲", "food"), ("🪶", "feather"), ("🦶", "foot"), ("🚩", "flag"), ("5️⃣", "five"))),
                       ("m", (("👨", "man"), ("🐭", "mouse"), ("🎭", "mask"), ("🌙", "moon"), ("👄", "mouth"), ("🐒", "monkey")))))))
    s.append(card(24, "A. Tick f words, circle m words. B. Write the words", "42",
        do("✏️", "Read each word. Put a tick on words that begin with <b>f</b>. Draw a circle around words that begin with <b>m</b>."),
        chips((("fish", "ok"), ("sister", ""), ("fan", "ok"), ("mug", "ring"), ("face", "ok"),
               ("eye", ""), ("milk", "ring"), ("map", "ring"), ("mat", "ring"), ("finger", "ok")), 5),
        tip("Answers:", "tick: fish, fan, face, finger. Circle: mug, milk, map, mat. Leave: sister, eye."),
        letters((("Mother", "starts with capital M"), ("Sister", "starts with capital S"),
                 ("Brother", "starts with capital B"), ("Father", "starts with capital F")), 2)))
    s.append(card(25, "Picture talk: label the bathroom", "43",
        do("✏️", "Look at the picture of the bathroom. Write the name of each thing in its box."),
        pics(7, (("🚿", "shower"), (TOWEL, "towel"), ("🪞", "mirror"), ("🚰", "tap"), ("🪥", "toothbrush"), (BASIN, "washbasin"), ("🧹", "mop"),
                 ("🪣", "bucket"), ("🧼", "soap"), ("🛁", "tub"), ("🥤", "mug"), ("🪑", "stool"), ("🩴", "slippers"), ("💧", "water"))),
        answers((("Do you remember to close the tap when you are not using it? Why should we do so?",
                  "Yes, I close the tap. We should %s. Water is precious, and everyone needs it." % key("save water")),))))
    s.append(card(26, "Letter sounds: u, v, w, x, y, z", "44",
        do("👂", "Read the words under each letter. They begin with the same sound."),
        sound_columns((("u", (("👕", "uniform"), ("🍴", "utensils"))), ("v", (("🚐", "van"), ("💐", "vase"))),
                       ("w", ((WELL, "well"), (WALL, "wall"))), ("x", (("🩻", "x-ray"), (XYLOPHONE, "xylophone"))),
                       ("y", (("🐃", "yak"), ("🪀", "yo-yo"))), ("z", ((ZIP, "zip"), ("🦓", "zebra")))))))
    s.append(card(27, "Find the odd one out. Colour the pictures", "45",
        do("🔎", "Say the name of each picture. Two begin with the same sound. Circle the odd one out."),
        odd_one_out(((("🚢", "ship", False), ("🥄", "spoon", False), ("🍃", "leaf", True),
                      "<b>ship</b> and <b>spoon</b> begin with <b>s</b>.<br><b>leaf</b> begins with <b>l</b>."),
                     (("☀️", "sun", True), ("🍅", "tomato", False), ("🔟", "ten", False),
                      "<b>tomato</b> and <b>ten</b> begin with <b>t</b>.<br><b>sun</b> begins with <b>s</b>."),
                     (("🌴", "tree", True), ("🦜", "parrot", False), ("🏺", "pot", False),
                      "<b>parrot</b> and <b>pot</b> begin with <b>p</b>.<br><b>tree</b> begins with <b>t</b>."))),
        tip("Colour:", "<b>Tt</b>: tree, table, tap, tomato. <b>Rr</b>: rocket, rat, ring, rose. Colour the big letters too.")))
    s.append(card(28, "Alphabet song and family puppets", "46",
        do("🎭", "Sing the alphabet: capital letters <b>loudly</b>, small letters <b>softly</b>. Then make the puppets."),
        steps((("✂️", "Make 6 thick paper strips."), ("✏️", "Draw the face of each family member on paper."),
               ("🧴", "Stick each face on one end of a strip."), ("🎭", "Use them as puppets and play."))),
        tip("Loud or soft?", "in the mixed row, A, B, C, D, Q, R, S, T, H, I, J, K, X, Y, Z are capital (loud). n, o, p, e, f, g, u, v, w, l, m are small (soft).")))
    return s


def ch3():
    s = []
    s.append(card(1, "Picture Time: animals in the forest", "47",
        do("🗣️", "Look at the picture carefully. Then answer the questions."),
        answers((("What do you see in this picture?", "I see %s animals near a big tree in a forest." % key("eight")),
                 ("Can you name these animals?", "They are a %s, a %s, a %s, a %s, two %s and two %s." % (
                     key("lion"), key("leopard"), key("monkey"), key("rabbit"), key("deer"), key("donkeys"))),
                 ("Do you know the names of each animal in English?", "Yes. Say each name aloud and point to the animal."),
                 ("Where have you seen them?", "I have seen them in ________. (a zoo, a forest, a book, on television)"),
                 ("Are there any birds in the picture? Can you name them?", "Yes. There is an %s in the tree and a %s on the ground." % (key("owl"), key("hen"))),
                 ("Can you see the snakes? How many are there?", "Yes. There are %s snakes on the branch." % key("two")),
                 ("What is the monkey doing?", "The monkey is %s on the tree trunk." % key("hanging"))))))
    s.append(card(2, "Fun with Numbers", "48",
        do("🔢", "Sing the number song. Then read each number and its name."),
        pics(5, (("1️⃣", "one"), ("2️⃣", "two"), ("3️⃣", "three"), ("4️⃣", "four"), ("5️⃣", "five"),
                 ("6️⃣", "six"), ("7️⃣", "seven"), ("8️⃣", "eight"), ("9️⃣", "nine"), ("🔟", "ten"))),
        tip("Rhyming words:", "<b>five</b> rhymes with <b>alive</b>. <b>ten</b> rhymes with <b>again</b>.")))
    s.append(card(3, "Let us speak, and join the letters", "49",
        do("✏️", "Answer the questions about a fish. Then join the dots from <b>a</b> to <b>z</b> in order."),
        own("Have you seen a fish? Where did you see it? What was its colour? For example: Yes, I have seen a fish in a pond. It was orange."),
        chips([(c, "") for c in "abcdefghijklmnopqrstuvwxyz"], 13),
        tip("Answer:", "the picture you complete is a <b>fish</b> 🐟. Colour it any way you like.")))
    s.append(card(4, "Five Little Monkeys: count back", "50 and 51",
        do("🐒", "Sing the song. One monkey falls each time, so count one less."),
        pics(6, (("🐒🐒🐒🐒🐒", "five"), ("🐒🐒🐒🐒", "four"), ("🐒🐒🐒", "three"), ("🐒🐒", "two"), ("🐒", "one"), ("🌳", "none"))),
        rings((("each", "every one"), ("is", "for one"), ("and", "joins two things"))),
        tip("New words:", "one, two, three, four, five, little, fell, bumped, holding.")))
    s.append(card(5, "Let us do: little, and rhymes for ten", "52",
        do("✏️", "Circle the word <b>little</b> in the poem. Then make words that rhyme with <b>ten</b>."),
        rings((("little", "5 times: once in each verse that has monkeys jumping"),)),
        pics(4, (("🐔", "%sen" % fill("h")), ("🖊️", "%sen" % fill("p")), ("👬", "%sen" % fill("m")), ("🕳️", "%sen" % fill("d"))), small=False),
        tip("Rhyming pairs:", "five and alive, tree and knee, ten and hen."),
        own("Another number rhyme: ask at home and share it in class, in any language. For example: One, two, buckle my shoe.")))
    s.append(card(6, "Match the animals with their names", "53",
        do("✏️", "Read each name. Draw a line to the picture of that animal."),
        match([("", "Lion"), ("", "Monkey"), ("", "Fish"), ("", "Elephant"), ("", "Frog"), ("", "Rabbit")],
              [("🐟", "1st picture"), ("🐸", "2nd picture"), ("🐇", "3rd picture"), ("🐒", "4th picture"), ("🦁", "5th picture"), ("🐘", "6th picture")],
              [(0, 4), (1, 3), (2, 0), (3, 5), (4, 1), (5, 2)]),
        tip("Check:", "six names, six pictures, six lines.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Two Little Hands.pdf", title="Two Little Hands", unit="Mridang &middot; Unit 1", build=ch1),
    dict(number=2, file="02 - Greetings.pdf", title="Greetings", unit="Mridang &middot; Unit 1", build=ch2),
    dict(number=3, file="03 - Picture Time.pdf", title="Picture Time", unit="Mridang &middot; Unit 2", build=ch3),
]
