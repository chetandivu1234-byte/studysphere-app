"""Class 4 Santoor (English): illustrated solution cards, chapters 1 to 12.

Same house style as the Class 1 and Class 2 modules. Answers are checked against
the official NCERT pages (desa1 series) that were downloaded and read. Poems,
songs and stories are NOT reproduced; only the exercise answers are given. Some
answers (the error-spotting, the riddles) are confirmed by the answer key printed
at the end of the book. Items that are the child's own opinion or depend on a
picture that cannot be resolved are marked as own / "look at your book".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Answer the following", "2",
        do("\U0001F91D", "Read the poem 'Together We Can' and answer."),
        answers((("What happens when you join hands with your team?",
                  "you become " + key("strong") + ", help each other, and can overcome anything together"),
                 ("Why is helping each other important?",
                  "so that no one " + key("falls or fails") + " &ndash; working together makes the goal easier to reach"))),
        tip("The poem's idea:", "team spirit and unity help us win, share and stay happy together.")))
    s.append(card(2, "Collective names (groups)", "3 and 4",
        do("\U0001F4DA", "Fill each blank with the right group word from the box."),
        answers((("a ______ of sticks", key("bundle") + " (given)"),
                 ("a ______ of sheep", key("herd")),
                 ("a ______ of wolves", key("pack")),
                 ("a ______ of flowers", key("bouquet")),
                 ("a ______ of trees", key("grove")),
                 ("a ______ of bees", key("swarm")),
                 ("a ______ of boys", key("choir")),
                 ("a ______ of keys", key("bunch")))),
        tip("Collective nouns:", "a special word names a whole group, like a herd of sheep or a swarm of bees.")))
    s.append(card(3, "Prepositions on the map", "5",
        do("\U0001F5FA️", "Fill in using behind, between, near or in front of."),
        answers((("There is an ambulance ______ the post office and the hospital.", key("between")),)),
        own("For the post office, the bookstore and the bank, fill near / behind / in front of by looking at where each place is drawn on the map in your book.")))
    s.append(card(4, "What will they do next?", "6 and 7",
        do("✍️", "Use 'will' to tell the future action in each picture."),
        own("Lubang is helping his injured friend &ndash; they will go to a doctor. Anna is helping the old lady &ndash; she will cross the road. Describe each picture from your book using 'will'."),
        tip("Future with 'will':", "we use <b>will + action word</b> to talk about what is going to happen next.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Answer the following", "14",
        do("\U0001F514", "Read 'The Tinkling Bells' and answer."),
        answers((("Why was Chinna upset?", "he had " + key("lost the money") + " his grandfather gave him, so he could not buy the tinkling bells"),
                 ("How did Kamala help him feel better?", "she " + key("comforted him, wiped his tears") + " and offered to give him money for the bells"),
                 ("What did the fruit seller do by mistake?", "he gave Chinna " + key("ten rupees extra") + " as change"),
                 ("How did Chinna buy the bells in the end?", "his mother gave him " + key("ten rupees") + " (after he honestly returned the extra money) and he paid Chacha"))),
        tip("The lesson:", "being honest, like returning money that is not yours, is the right thing to do.")))
    s.append(card(2, "True or False", "14",
        do("✔️", "Write T for true or F for false."),
        answers((("Chinna wanted the bells for his bicycle.", key("False") + " &ndash; they were for his pet goat Tara"),
                 ("Kamala comforted him when he came home sad.", key("True")),
                 ("The fruit seller gave twenty rupees extra.", key("False") + " &ndash; it was ten rupees"),
                 ("Chinna kept the extra money and bought chocolates.", key("False") + " &ndash; he returned it"),
                 ("The fruit seller was unhappy when Chinna returned the money.", key("False") + " &ndash; he was happy and praised Chinna"))),
        tip("Read closely:", "check each sentence against the story before you mark T or F.")))
    s.append(card(3, "Comparing with -er and -est", "17",
        do("\U0001F4CF", "Add -er (comparing two) or -est (comparing a whole group)."),
        answers((("I am tall____ than my brother.", key("taller")),
                 ("January is the cold____ month of the year.", key("coldest")),
                 ("An ant is small____ than an elephant.", key("smaller")),
                 ("My sister is smart____ than me.", key("smarter")),
                 ("Jay was the fast____ person in the race.", key("fastest")))),
        tip("-er and -est:", "use <b>-er ... than</b> to compare two; use <b>the ... -est</b> for the whole group.")))
    s.append(card(4, "Opposites and order", "17, 18 and 19",
        do("\U0001F504", "Choose the opposite word, then put the story in order."),
        answers((("Opposite of beautiful", key("ugly")),
                 ("Opposite of reward", key("punishment")),
                 ("Opposite of buy", key("sell")),
                 ("Opposite of whispered", key("shouted")),
                 ("Story order", "1 wanted bells, 2 lost money, 3 told mother, 4 went to market, 5 returned extra money, 6 bought the bells"))),
        tip("Opposites:", "words with the opposite meaning are called antonyms, like buy and sell.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Answer the following", "28",
        do("\U0001F6A6", "Read the road-safety letter and answer."),
        answers((("What should you do before crossing a road?", "look " + key("right, then left, then right again") + " and use the zebra crossing; cross only when it is safe"),
                 ("Why should you not play on the footpath?", "the footpath is meant for " + key("pedestrians to walk") + " on; playing there blocks others and pushes you close to moving traffic"),
                 ("Why should you hold an adult's hand?", "so the adult can " + key("guide and keep you safe") + " while crossing"))),
        tip("Zebra crossing:", "the black-and-white strip on the road is the safe place to cross.")))
    s.append(card(2, "True or False", "28",
        do("✔️", "Mark each road-safety sentence True or False."),
        answers((("You should always walk on the footpath.", key("True")),
                 ("It is safe to run while crossing the road.", key("False")),
                 ("You should use the zebra crossing to cross.", key("True")),
                 ("Wearing dark clothes in the evening makes you more visible.", key("False") + " &ndash; wear light or reflective clothes"),
                 ("It is safe to play near the road.", key("False")),
                 ("You should wear headphones while walking on the road.", key("False")))),
        tip("Be alert:", "headphones and phones stop you hearing traffic, so keep them away near roads.")))
    s.append(card(3, "Safe or unsafe", "30",
        do("✅", "Sort each activity as safe or unsafe."),
        answers((("Looking right and left before crossing", key("Safe")),
                 ("Crossing at a zebra crossing", key("Safe")),
                 ("Walking on the footpath", key("Safe")),
                 ("Playing on the road", key("Unsafe")),
                 ("Listening to loud music on the road", key("Unsafe")))),
        tip("Spot the errors (book's answer key):", "a zebra&rsquo;s tail on a cat, an aeroplane flying upside down, bananas on a banyan tree, a man with headphones and antennae, all traffic signals on at once, and a zig-zag zebra crossing.")))
    s.append(card(4, "Countable or uncountable", "32 and 33",
        do("\U0001F34C", "Mark C for countable and U for uncountable nouns."),
        answers((("Bananas, Biscuits, Chocolates, Tomatoes, Sandwiches, Potatoes, Tables", "all " + key("Countable (C)")),
                 ("Lemonade, Flour, Curd, Tomato ketchup, Coffee", "all " + key("Uncountable (U)")),
                 ("Countable road words", key("helmet, buses, cars, pedestrian, bicycle")),
                 ("Uncountable road words", key("traffic, pollution, speed, safety, fuel")))),
        tip("Countable or not:", "things you can count one by one are countable; things like water, milk and flour are uncountable.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Answer the following", "36",
        do("\U0001F3AF", "Read the poem 'One Thing at a Time' and answer."),
        answers((("Why is it important to do one thing at a time?", "so the work is " + key("done well") + "; things done by halves are never done right"),
                 ("Rhyming pairs in the poem", key("play-way, might-right, tell-well, away-play")))),
        own("How do you feel after finishing a task well, and what keeps you calm and focused? These are your own answers &ndash; share them.")))
    s.append(card(2, "Match the meanings", "36",
        do("\U0001F517", "Match each word to its meaning."),
        answers((("might", key("strength or power")),
                 ("useful", key("helpful or beneficial")),
                 ("moments", key("short periods of time")))),
        tip("New words:", "learning the meaning helps you use the word in your own sentence.")))
    s.append(card(3, "The silent 'l'", "39",
        do("\U0001F442", "Circle the words where you do not hear the 'l' sound."),
        answers((("Words with a silent l", key("calm, palm, calf, chalk, talk, balm")),)),
        tip("Silent letters:", "in some words a letter is written but not spoken, like the 'l' in calm and talk.")))
    s.append(card(4, "Riddles", "41",
        do("\U0001F914", "Guess each riddle."),
        answers((("Thirty white horses on a red hill...", key("teeth") + " (and gums)"),
                 ("Hard and brown outside, soft and white inside", key("a coconut")),
                 ("Tall lady in a white frock... the longer she stands, the shorter she grows", key("a candle")))),
        tip("How to solve a riddle:", "picture each clue and think what fits them all. (These answers are in the book's answer key.)")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Answer the following", "47",
        do("\U0001F98C", "Read 'The Old Stag' and answer."),
        answers((("Why was the old stag popular?", "he was known for his " + key("kindness") + " and warmly greeted all the animals and birds every day"),
                 ("Why did he not go down the hillock?", "he was " + key("ill and too weak") + " to come down"),
                 ("Why did the green cover of the hillock vanish?", "the visiting animals " + key("ate the tender grass") + " out of greed, leaving little for the stag"),
                 ("Did the animals realise their mistake? What did they do?", key("Yes") + " &ndash; they felt ashamed, left the hillock alone and brought fresh leaves for the stag"))),
        tip("The moral:", "“Nature has enough for everybody, but we must use its resources wisely.”")))
    s.append(card(2, "Match the describing words", "47",
        do("\U0001F333", "Match each phrase to its meaning."),
        answers((("Lush forest", key("green and dense woods")),
                 ("Tender grass", key("delicate young grass")),
                 ("Shaded spot", key("cool resting place")),
                 ("Healthy food", key("nourishing wholesome food")),
                 ("Speedy recovery", key("quick healing")))),
        tip("Describing words:", "words like lush, tender and shaded give more details and make writing interesting.")))
    s.append(card(3, "Adverbs of manner (how)", "49",
        do("\U0001F3C3", "Circle the adverbs that tell HOW something is done."),
        answers((("Adverbs of manner", key("badly, cheerfully, quietly, carefully, fast, loudly")),
                 ("Not adverbs of manner here", "soon, lately, early (when); highly (how much); regularly (how often); nearby (where)"))),
        tip("Adverbs of manner:", "they tell the way an action is done, like 'the stag slowly recovered'.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Answer the following", "58",
        do("⠴", "Read 'Braille' and answer."),
        answers((("Describe the Braille alphabet.", "it is a way of reading by " + key("touch") + ", using raised dots &ndash; one Braille symbol for each of the 26 letters"),
                 ("Why was 'Night Writing' not a success?", "it was " + key("too difficult") + " to read"),
                 ("What did Louis Braille do to make reading easier?", "he " + key("simplified Night Writing") + " into a system of raised dots, giving the world the Braille alphabet"))),
        tip("A kind idea:", "a blind person taught the world to read by touch. Even sighted people can learn Braille.")))
    s.append(card(2, "Past continuous (was / were + -ing)", "61 and 62",
        do("⏳", "Change each present sentence to the past."),
        answers((("The dogs are barking at the stranger.", "The dogs " + key("were barking") + " at the stranger."),
                 ("Grandfather is searching for his spectacles.", "Grandfather " + key("was searching") + " for his spectacles."),
                 ("Sheeba is writing a letter.", "Sheeba " + key("was writing") + " a letter."),
                 ("He is singing a song.", "He " + key("was singing") + " a song."),
                 ("We are playing kho-kho.", "We " + key("were playing") + " kho-kho."))),
        tip("was / were:", "use <b>was</b> for one and <b>were</b> for more than one, plus the -ing action word.")))
    s.append(card(3, "The squirrels and sparrows (fill in)", "63",
        do("✍️", "Fill each blank with the right 'was/were + ing' phrase."),
        answers((("She ______ her friends, the squirrels and sparrows.", key("was feeding")),
                 ("She ______ grains for them.", key("was scattering")),
                 ("Grandmother ______ out the clothes to dry.", key("was hanging")),
                 ("Grandmother ______ the house when the wind blew.", key("was entering")),
                 ("The sparrows and squirrels ______ on the clothes.", key("were sitting")),
                 ("Tarandeep ______ her hands with joy.", key("was clapping")))),
        tip("Picture story:", "the past continuous tells what was happening over a stretch of time in the past.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Answer the following", "69",
        do("\U0001F3D1", "Read the poem 'Fit Body, Fit Mind, Fit Nation' and answer."),
        answers((("Which game does Anant play?", key("hockey")),
                 ("Which musical instruments are mentioned?", key("guitar and sitar")),
                 ("Who likes moving in rhythm?", key("Meena") + " (musical Meena, singing in rhythm)"),
                 ("Who learns from mistakes during skating?", key("Geeta")))),
        own("Write one quality that starts with the same letter as your name, like 'Active Anant' &ndash; that is your own answer.")))
    s.append(card(2, "Adjectives &ndash; match and rhyme", "70 and 72",
        do("\U0001F308", "Match the describing word to its noun, and find the rhymes."),
        answers((("blue", key("sky")), ("hardworking", key("children")), ("green", key("leaves")),
                 ("pebbled", key("road")), ("healthy", key("vegetables")),
                 ("Rhymes: hockey, skates, guitar, race, joy", key("rocky, mistakes, sitar, pace, boy")))),
        tip("Adjectives:", "a word that tells more about a noun is an adjective, like blue sky or green leaves.")))
    s.append(card(3, "Word meanings", "72",
        do("\U0001F4D6", "Write each word in front of its meaning."),
        answers((("Feeling happy about something you did well", key("proudly")),
                 ("Courageous and bold", key("brave")),
                 ("Uneven or full of difficulties", key("rocky")),
                 ("Very pleasing or enjoyable", key("delightful")),
                 ("Errors or things done incorrectly", key("mistakes")))),
        tip("Build your words:", "knowing meanings helps you pick the right word when you write.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Understanding the play", "76 and 79",
        do("\U0001F3AF", "Read 'The Lagori Champions' and answer."),
        answers((("Who joined the group in the end?", key("Imran")),
                 ("How many and what kind of stones are used?", key("seven flat stones")),
                 ("In which state is it also called Satoliya?", key("Rajasthan")),
                 ("Name the opponent team.", key("Green Warriors")),
                 ("Who took the first shot in the match?", key("Deepa")),
                 ("What did Prakash do before the final whistle?", "he set the " + key("seventh (last) stone") + " on top"))),
        tip("Lagori:", "seven flat stones are stacked; one team knocks them down and the other rebuilds the stack while dodging the ball.")))
    s.append(card(2, "Answer and True/False", "80 and 81",
        do("✔️", "Answer, then mark True or False."),
        answers((("Deepa's team and their opponents", key("Sundarpur Tigers") + " vs " + key("Green Warriors")),
                 ("Why is Prakash chosen for the team?", "because he is a " + key("good, quick runner")),
                 ("Satoliya is played in Sundarpur village.", key("False") + " &ndash; there it is called Lagori"),
                 ("Ravi plays for the Green Warriors.", key("False") + " &ndash; he is a Sundarpur Tiger"),
                 ("Prakash set the seventh stone on top.", key("True")),
                 ("Imran helped Nidhi dodge the ball.", key("False") + " &ndash; Imran warned Deepa"))),
        tip("The spirit of the game:", "both teams shook hands and the village cheered everyone &ndash; that is good sportsmanship.")))
    s.append(card(3, "Odd one out and unscramble", "82 and 83",
        do("⭕", "Circle the word that does NOT match, then unscramble."),
        answers((("huge, tiny, big", "odd one: " + key("tiny")),
                 ("celebrated, ignored, cheered", "odd one: " + key("ignored")),
                 ("boundary, border, center", "odd one: " + key("center")),
                 ("shock, calm, disturbance", "odd one: " + key("calm")),
                 ("DEOTIUS / VEAW / HMTAC / IOUNSC", key("outside / wave / match / cousin")))),
        tip("Synonyms:", "words with the same meaning are synonyms; the odd one is the one that does not fit.")))
    s.append(card(4, "Sentence or question", "86 and 87",
        do("❓", "Rearrange words, then tick sentence or question."),
        answers((("marked / with / a / boundary", "The field is " + key("marked with a boundary") + "."),
                 ("Plants / need / fresh water / every day", key("Plants need fresh water every day") + "."),
                 ("My name is Sonam.", key("Sentence")),
                 ("What is your name?", key("Question")),
                 ("Where do you stay?", key("Question")),
                 ("This flower is beautiful.", key("Sentence")))),
        tip("Question mark:", "a question asks something and ends with a '?'; a statement ends with a full stop.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Answer the following", "93",
        do("\U0001F405", "Read 'Hekko' and answer."),
        answers((("What does the word 'Hekko' mean?", key("Challenging the tiger") + " (Hek = challenge, ko = tiger)"),
                 ("What are the two teams called?", key("Aami (The Man)") + " and " + key("Aakho (The Tiger)")),
                 ("How many players are in each team?", key("11 players")),
                 ("What do the Aami players do inside the circle?", "they make a " + key("human chain") + " and try to catch the Aakho players"))),
        tip("A Nagaland game:", "Hekko is a team game from Mokokchung that finds the strongest players in the village.")))
    s.append(card(2, "Homophones (sound alike)", "94 and 95",
        do("\U0001F50A", "Choose the word that sounds right."),
        answers((("______ is a beautiful park. / They completed ______ work.", key("There / their")),
                 ("______ of my friends came. / I was ______ tired.", key("Two / too")),
                 ("The bowler ______ the ball. / I see clouds ______ my window.", key("threw / through")),
                 ("My mother ______ me eating. / I sleep on a ______.", key("caught / cot")),
                 ("Look to your ______. / ______ in neat handwriting.", key("right / write")))),
        tip("Homophones:", "these words sound the same but have different spellings and meanings.")))
    s.append(card(3, "Animal sounds and -ed verbs", "96 and 97",
        do("\U0001F50A", "Match the sound, then add -ed for the past."),
        answers((("Tiger / Horse / Elephant", key("roars / neighs / trumpets")),
                 ("Dove / Goat / Monkey", key("coos / bleats / whoops")),
                 ("visit, point, jump, enjoy", key("visited, pointed, jumped, enjoyed")),
                 ("want, decide, watch, join", key("wanted, decided, watched, joined")),
                 ("spot, notice", key("spotted, noticed")))),
        tip("Past tense:", "for many verbs we add -ed to show the action already happened.")))
    s.append(card(4, "Name the traditional game", "98 and 99",
        do("\U0001F3B2", "Read each description and name the game."),
        answers((("Seven stones stacked, knocked down with a ball", key("Lagori (Satoliya)")),
                 ("Chant the name in one breath, tag and run back", key("Kabaddi")),
                 ("A short and a long wooden stick, hit and fly", key("Gilli Danda")),
                 ("An arch of arms, a song, the arch drops", key("Poshampa")),
                 ("Flick small glass balls to knock out others in a circle", key("Marbles (Kanche)")))),
        tip("Our games:", "India has many traditional games that build strength and teamwork.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Answer the following", "104",
        do("\U0001F6DD", "Read the poem 'The Swing' and answer."),
        answers((("What does the poet see when the swing goes over the wall?", key("rivers, trees, cattle") + " and the whole countryside"),
                 ("Does the poet enjoy swinging? How do we know?", key("Yes") + " &ndash; he calls it the pleasantest thing a child can do"),
                 ("Why does the poet say the air is 'so blue'?", "because up high you see the " + key("blue sky") + ", so the air looks blue"))),
        tip("A happy poem:", "the poem shows the joy of going up high and seeing the world from a swing.")))
    s.append(card(2, "Words that are verb and noun", "104 to 106",
        do("\U0001F504", "These words can be an action word (verb) or a naming word (noun)."),
        answers((("swing", "verb: to move to and fro; noun: the seat you swing on"),
                 ("Other such words", key("dance, play, answer, fly, waves")),
                 ("Example &ndash; dance", "'The <b>dance</b> begins' (noun) / 'We <b>dance</b> when happy' (verb)"))),
        tip("Same word, two jobs:", "many words work as both a verb and a noun, like play, fly and waves.")))
    s.append(card(3, "Prepositions in the picture", "109",
        do("\U0001F41E", "Fill each blank with the right position word."),
        answers((("There is a ladybug ______ the two flower pots.", key("between")),
                 ("A butterfly is flying ______ the flower.", key("above")),
                 ("A honeybee is sitting ______ the flower.", key("on")))),
        own("For the watercan, the ant, the caterpillar and the fallen leaf, choose on / beside / behind / under by looking at where each one is drawn in the picture in your book.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Answer the following", "116",
        do("⛰️", "Read 'A Journey to the Magical Mountains' and answer."),
        answers((("Who was Minam and what did she enjoy with her grandfather?", "a young Himalayan girl; she loved his " + key("mountain stories") + " and long walks together"),
                 ("What did grandfather say one sunny morning?", "that she was strong enough for a " + key("special journey") + " to see the Himalayas up close"),
                 ("What did Minam pack?", key("rotis with achaar, two water bottles and apples")),
                 ("Where did they stop for lunch and what did they do?", "by a " + key("clear river") + " &ndash; they ate, watched the fish and dipped their feet"),
                 ("What did Minam promise at the end?", "to " + key("respect and protect the mountains") + " and share their magic"))),
        tip("The message:", "the mountains teach us strength and beauty, and we must protect nature.")))
    s.append(card(2, "Match and fill from the story", "117 and 118",
        do("\U0001F3D4️", "Match, then fill the blanks."),
        answers((("Minam's favourite fruit", key("apples")),
                 ("Place where they had lunch", key("river")),
                 ("Animals that live in snowy mountains", key("yaks")),
                 ("The tallest mountain in the world", key("Mount Everest")),
                 ("Animals good at climbing rocks", key("mountain goats")),
                 ("They went on a long ______ to the mountains.", key("journey")))),
        tip("Himalayan life:", "yaks give milk, wool and carry loads; Sherpas guide climbers in the mountains.")))
    s.append(card(3, "Crossword and body-part words", "118 and 120",
        do("\U0001F9E9", "Solve the crossword, then match the 'body part' of each object."),
        answers((("Across: 2 guide, 5 low land between mountains, 7 a trip", key("Sherpa, Valley, Journey")),
                 ("Down: 1 pointed top, 3 tallest range, 4 white cover, 6 milk-and-wool animal", key("Peak, Himalayas, Snow, Yak")),
                 ("______ of the river / chair / city / corn / needle", key("mouth / arm / heart / ear / eye")))),
        tip("Fun language:", "we borrow body-part words for objects, like the foot of a mountain or the eye of a needle.")))
    s.append(card(4, "Joining with conjunctions", "121 and 122",
        do("\U0001F517", "Join each pair with and, but, or or because."),
        answers((("She was hungry. She ate a sandwich.", "She ate a sandwich " + key("because") + " she was hungry."),
                 ("I wanted to go out. It was too late.", "I wanted to go out " + key("but") + " it was too late."),
                 ("We can go to the zoo. We can go to the aquarium.", "We can go to the zoo " + key("or") + " the aquarium."),
                 ("Aman has a pen, a pencil, an eraser.", "Aman has a pen, a pencil " + key("and") + " an eraser."),
                 ("The baby is crying. He is hungry.", "The baby is crying " + key("because") + " he is hungry."))),
        tip("Conjunctions:", "<b>and</b> adds, <b>or</b> gives a choice, <b>but</b> shows difference, <b>because</b> gives a reason.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Answer the following", "128",
        do("\U0001F3F0", "Read 'Maheshwar' and answer."),
        answers((("Who was Ahilya Bai?", "a kind, wise " + key("warrior queen") + " of the Holkar family who ruled Maheshwar and built temples, schools and wells"),
                 ("Where is Maheshwar Fort and why is its spot special?", "on a hill on the banks of the " + key("Narmada River") + " in Madhya Pradesh &ndash; it overlooks the town on one side and the river on the other"),
                 ("What was the fort built from and from where?", "special " + key("red stones") + " brought from Gujarat and Rajasthan"),
                 ("What does the queen's statue represent?", "it stands like a " + key("guardian") + " watching over her land"))),
        tip("A great queen:", "Maheshwar is also famous for its overhanging balconies and its Maheshwari sarees.")))
    s.append(card(2, "Odd one out and qualities", "129 and 130",
        do("⭕", "Circle the odd word, then match the quality."),
        answers((("sad, unhappy, tearful, thrilled", "odd: " + key("thrilled")),
                 ("talk, discuss, kind, speak", "odd: " + key("kind")),
                 ("noisy, quiet, silent, calm", "odd: " + key("noisy")),
                 ("Kindness / Bravery / Wisdom", key("being kind / being brave / being wise")),
                 ("Majestic / Unique / Dedicated", key("being royal / being special / being devoted")))),
        tip("Odd one out:", "three words share a meaning; the fourth is the one that does not belong.")))
    s.append(card(3, "Silent 'g' and saree order", "130 and 131",
        do("\U0001F442", "Underline the silent-g words, then order the passage."),
        answers((("Silent-g words", key("sign, light, night, high")),
                 ("Order of the saree passage", "1 weavers used pure silk, 2 later a blend of silk and cotton, 3 famous for reversible borders, 4 now sold in India and abroad"))),
        tip("Silent g:", "in design, sign and night the 'g' is written but not spoken.")))
    s.append(card(4, "Articles a, an, the", "132 and 133",
        do("✍️", "Fill the story with a, an or the."),
        answers((("Once upon ___ time, ___ monkey lived on ___ oak tree.", key("a ... a ... an")),
                 ("The monkey saw ___ old man with ___ bag.", key("an ... a")))),
        tip("Articles:", "use <b>a</b> before most words, <b>an</b> before a vowel sound (an old man), and <b>the</b> for something particular.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Together We Can.pdf",
         title="Together We Can", unit="Santoor &middot; My Land", build=ch1),
    dict(number=2, file="02 - The Tinkling Bells.pdf",
         title="The Tinkling Bells", unit="Santoor &middot; My Land", build=ch2),
    dict(number=3, file="03 - Be Smart, Be Safe.pdf",
         title="Be Smart, Be Safe", unit="Santoor &middot; My Land", build=ch3),
    dict(number=4, file="04 - One Thing at a Time.pdf",
         title="One Thing at a Time", unit="Santoor &middot; My Beautiful World", build=ch4),
    dict(number=5, file="05 - The Old Stag.pdf",
         title="The Old Stag", unit="Santoor &middot; My Beautiful World", build=ch5),
    dict(number=6, file="06 - Braille.pdf",
         title="Braille", unit="Santoor &middot; My Beautiful World", build=ch6),
    dict(number=7, file="07 - Fit Body, Fit Mind, Fit Nation.pdf",
         title="Fit Body, Fit Mind, Fit Nation", unit="Santoor &middot; Fun with Games", build=ch7),
    dict(number=8, file="08 - The Lagori Champions.pdf",
         title="The Lagori Champions", unit="Santoor &middot; Fun with Games", build=ch8),
    dict(number=9, file="09 - Hekko.pdf",
         title="Hekko", unit="Santoor &middot; Fun with Games", build=ch9),
    dict(number=10, file="10 - The Swing.pdf",
         title="The Swing", unit="Santoor &middot; Up High", build=ch10),
    dict(number=11, file="11 - A Journey to the Magical Mountains.pdf",
         title="A Journey to the Magical Mountains", unit="Santoor &middot; Up High", build=ch11),
    dict(number=12, file="12 - Maheshwar.pdf",
         title="Maheshwar", unit="Santoor &middot; Up High", build=ch12),
]
