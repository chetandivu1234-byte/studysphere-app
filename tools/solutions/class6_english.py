"""Class 6 Poorvi (English): illustrated solution cards, chapters 1 to 16.

Same house style as the Class 5 Santoor module. Every answer is checked against
the official NCERT pages (fepr1 / Poorvi, Reprint 2026-27) that were downloaded
and read. Poems and prose are NOT reproduced; only the exercise answers are
given, in our own words. Items that are the child's own opinion, a discussion,
a drawing or an open writing task are marked as own / "your own answer".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# A Bottle of Dew (prose, Sudha Murty)
def ch1():
    s = []
    s.append(card(1, "Let us think and reflect", "6 and 7",
        do("\U0001F4A7", "Read 'A Bottle of Dew' and answer."),
        answers((("What did Rama Natha believe?",
                  "that there was a " + key("magic potion") + " which could turn any object into gold"),
                 ("Rama Natha did not 'give up' because …",
                  "he " + key("strongly believed the magic potion was real") + " and wanted to learn how to make it"),
                 ("Complete the order of events: A. sage smiled  B. gave the bottle to the sage  "
                  "C. dropped water on a copper vessel  D. muttered over the water  E. waited",
                  key("B, A, D, C, E") + " (option b)"),
                 ("Seeing the dried plant, the gardener ____ some water on it.",
                  fill("sprinkled")),
                 ("True or False: A. Madhumati was troubled.  B. Rama Natha was happy digging.  "
                  "C. The sage wanted to show the right path.",
                  key("A. True, B. False, C. True")))),
        tip("The lesson:", "there is no magic — Rama Natha's steady hard work on the land is what made him rich.")))
    s.append(card(2, "Answer the following", "7",
        do("\U0001F34C", "More comprehension about the story."),
        answers((("What did the sage ask Rama Natha to do to make the potion?",
                  "plant banana plants, " + key("water them with his own hands") + ", and collect the winter morning "
                  + key("dew") + " in a bottle until he had five litres"),
                 ("Why did the sage ask Rama Natha to do everything himself?",
                  "so that he would " + key("work hard on his own land") + "; the sage knew the hard work, not magic, would create wealth"),
                 ("How could Rama Natha have a big banana plantation after six years?",
                  "he planted " + key("more and more banana plants every year") + " and tended them carefully"),
                 ("How did the sage make Rama Natha believe there is no magic potion?",
                  "the dew did nothing to the copper vessel; then he showed the " + key("box of gold coins") + " Madhumati had earned by selling the bananas"))),
        tip("A kind trick:", "the sage tricked Rama Natha into working hard, then showed him the real source of the gold.")))
    s.append(card(3, "Homophones and connecting words", "8 and 9",
        do("\U0001F524", "Learn homophones, then join the sentences."),
        answers((("Meanings — you're / due / won",
                  key("you're = short form of 'you are'") + "; " + key("due = happening at some future time") + "; " + key("won = past tense of 'win'")),
                 ("Fill the paragraph: ___ plantation; did not depend on ___; every day was ___; the man ___ to pay; the farmer felt ___; now I ___ buying coconuts",
                  key("huge, luck, difficult, promised, cheated, remember")),
                 ("The children submitted their work ____ the deadline.", key("before")),
                 ("He did not want to try rock climbing ____ of his fear of heights.", key("because")),
                 ("The children ran towards the gate ____ the bell rang.", key("as soon as")),
                 ("Nitin was late to school today ____ there was a traffic jam.", key("as")))),
        tip("Homophones:", "words that sound the same but have different spellings and meanings, like ate and eight.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# The Raven and the Fox (poem, Jean de La Fontaine)
def ch2():
    s = []
    s.append(card(1, "Let us discuss — fill in the blanks", "14",
        do("\U0001F426‍⬛", "Read the poem and complete each line."),
        answers((("Mr Raven is a ____ ; the fox's name is ____ ; the Raven held ____ in his beak.",
                  key("bird") + " ; " + key("Reynard") + " ; " + key("a piece of food")),
                 ("The Fox calls the Raven a ____ bird and asks him to ____ ; they live in the ____ .",
                  key("good-looking") + " ; " + key("sing") + " ; " + key("woods")),
                 ("The Raven ____ that he croaked; he opened his beak to ____ ; the ____ fell down.",
                  key("forgot") + " ; " + key("sing") + " ; " + key("food")),
                 ("The Fox ____ at the Raven; it is not ____ to be too proud; the Raven learnt a ____ .",
                  key("laughed") + " ; " + key("wise") + " ; " + key("lesson")))),
        tip("The fable:", "the Fox flatters the Raven so he opens his beak to sing — and drops the food.")))
    s.append(card(2, "Meanings, rhymes and opposites", "15, 16 and 17",
        do("\U0001F98A", "Match meanings, find rhymes and write opposites."),
        answers((("perched / morsel / seek / pride",
                  key("sat on a branch") + " / " + key("a small piece of food") + " / " + key("to look for something") + " / " + key("feeling you are better than others")),
                 ("eyed / limb / woods",
                  key("looked with interest at something") + " / " + key("branch of a tree") + " / " + key("a smaller area of forest")),
                 ("Rhyming words — word, sing, joke, pride, know",
                  key("word-bird, sing-King, joke-croak, pride-eyed, know-glow")),
                 ("Opposites — perched, forgot, foolish, pride, laughed, ignore, glow",
                  key("flew, remembered, wise, humility, cried, notice, dim")))),
        tip("Alliteration:", "'great big beak' and 'sweet birds sing' repeat the same first sound — that is alliteration.")))
    s.append(card(3, "Let us think and reflect", "16",
        do("\U0001F9C0", "Read the lines and answer."),
        answers((("'Such feathers' refer to ____ feathers.", key("shiny and beautiful") + " (option A)"),
                 ("Why does the Fox address the Raven as 'Sir'?",
                  "to " + key("flatter him") + " and make him feel important, so he will sing"),
                 ("Fox : clever : : Raven : ____", key("foolish")),
                 ("How does Reynard make the Raven sing?",
                  "by " + key("praising his looks and feathers") + " until the proud Raven opens his beak to sing"),
                 ("Why does Reynard say pride is not wise?",
                  "because the Raven's foolish pride made him " + key("lose his food")))),
        tip("Moral:", "do not let sweet, flattering words make you lose what you already have.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Rama to the Rescue (play / comic, Amar Chitra Katha)
def ch3():
    s = []
    s.append(card(1, "Let us think and reflect", "26 and 27",
        do("\U0001F46E", "Read the play and answer."),
        answers((("What makes the man say 'Somebody is trying to get in'?",
                  "he and his wife " + key("hear a digging noise") + " — a thief trying to break into the house"),
                 ("The wife says 'Ssssh! Listen!'. What does 'Ssssh' mean here?",
                  key("be silent") + " (option D)"),
                 ("The villagers caught the thief and took him to the ____ .", fill("kotwal")),
                 ("What do the words 'Oh, Oh!' show here?", key("surprise") + " (option A)"),
                 ("How did the man and his wife get help from the kotwal?",
                  "they cleverly decided to name their child 'Rama' and " + key("called out 'Rama!' loudly") + "; the kotwal Rama heard his name and came to catch the thief"))),
        tip("Cleverness wins:", "instead of panicking, the couple used a trick to call the kotwal without alarming the thief.")))
    s.append(card(2, "Meanings and contractions", "25 and 27",
        do("\U0001F5E3️", "Match meanings, then write the full words."),
        answers((("wonder / yard / chatter",
                  key("a feeling of surprise") + " / " + key("an area outside a building") + " / " + key("talk for a long time about unimportant things")),
                 ("instead / closely / perhaps",
                  key("in place of someone or something") + " / " + key("carefully") + " / " + key("maybe")),
                 ("I'm feeling so sleepy.", key("I am")),
                 ("It's a thief.", key("It is")),
                 ("They're awake.", key("They are")))),
        tip("Apostrophe:", "the ' takes the place of the dropped letters, as in I am = I'm.")))
    s.append(card(3, "Present progressive tense and adverbs", "28, 30 and 31",
        do("✏️", "Use the '-ing' verb and the right adverb."),
        answers((("Sentences like 'I am feeling', 'they are talking' refer to actions that …",
                  key("are going on at the time of speaking")),
                 ("I ____ (am + study + ing) in Grade 6.", fill("am studying")),
                 ("My friend ____ (is + read + ing) a story book.", fill("is reading")),
                 ("We ____ (are + play + ing) a board game.", fill("are playing")),
                 ("Adverbs tell us how, when or where. 'I'd better listen closely' — closely tells us …",
                  key("how he listens")),
                 ("Punctuate: 'Wow, what an intelligent man he is ___' / 'Do you like to read comic books ___'",
                  key("! (exclamatory)") + " / " + key("? (interrogative)")))),
        tip("Adverbs:", "words like closely, softly and loudly describe the verb — they tell us how an action is done.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# The Unlikely Best Friends (story, Subba Rao)
def ch4():
    s = []
    s.append(card(1, "Let us think and reflect", "45 and 46",
        do("\U0001F418", "Read the story and answer."),
        answers((("mahout : kind : : Gajaraj : ____", key("lonely") + " (sad, friendless)"),
                 ("The mahout was a good caretaker because he gave ____ to Gajaraj and a ____ in the pond.",
                  key("food") + " / " + key("bath")),
                 ("The farmer uses the word ____ to refer to the elephant.", key("friend")),
                 ("How did the farmer know that Buntee was hungry?",
                  "Buntee " + key("had not touched his food") + " ever since he was brought home"),
                 ("Gajaraj : Buntee : : ____ : farmer", key("mahout")),
                 ("What was 'unlikely' about their friendship?",
                  "an " + key("elephant and a dog") + " — two very different animals — became close friends"))),
        tip("Unlikely friends:", "Gajaraj and Buntee stopped eating when apart, which showed how much they cared.")))
    s.append(card(2, "Opposites with prefixes", "46 and 47",
        do("\U0001F500", "Add un-, in-, dis- or mis-, or use the opposite word."),
        answers((("started / appeared / asleep", key("stopped") + " / " + key("disappeared") + " / " + key("awake")),
                 ("sad / unkind / missing", key("happy (glad)") + " / " + key("kind") + " / " + key("found")),
                 ("Opposites can be made by adding letters: un-, in-, dis-, mis-",
                  key("unhappy, incorrect, disconnect, misuse")))),
        tip("Prefixes:", "a prefix like un- or dis- added to a word can make its opposite, as in happy to unhappy.")))
    s.append(card(3, "Three past tenses", "48 and 49",
        do("⏳", "Sort the verbs and choose the right past form."),
        answers((("Simple past (second form)", key("looked, gave, hated, went, told, asked, felt, touched, served, joined, arrived, threw")),
                 ("Past progressive (was/were + -ing)", key("was looking, was missing, was munching")),
                 ("Past perfect (had + third form)", key("had ordered, had followed, had remained, had tied")),
                 ("The farmer came back and ____ (had noticed) Buntee was sad. He ____ (had tied) him the day before.",
                  key("had noticed") + " / " + key("had tied")))),
        tip("Past perfect:", "the 'had + verb' action is the one that happened first, before another past action.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# A Friend's Prayer (poem, Jill Wolf)
def ch5():
    s = []
    s.append(card(1, "Summary of the poem", "54",
        do("\U0001F64F", "Circle the correct word to complete the summary."),
        answers((("The poet says a ____ for friendship. (prayer/speech)", key("prayer")),
                 ("Friendship should be an important part of her ____ life. (complete/school)", key("complete")),
                 ("Her friendship makes her feel ____ . (brave/special)", key("special")),
                 ("She wants to ____ the wishes of her friends. (clap for/listen to)", key("listen to")),
                 ("She wants her ____ to understand a true friend. (heart/mind)", key("heart")),
                 ("She loves her friends ____ . (the way they are/when they are happy)", key("the way they are")))),
        tip("A prayer:", "the poem asks (prays) to always be a caring, loyal friend — that is why it is a 'prayer'.")))
    s.append(card(2, "Let us think and reflect", "54 and 55",
        do("\U0001F49B", "Read the lines and answer."),
        answers((("How does the poet feel about special friends? (one word)", key("blessed")),
                 ("What does the poet use to realise what friends can be? (one word)", key("heart")),
                 ("'I want to do much more than share…' shows the speaker is ____ .", key("caring") + " (option B)"),
                 ("How will the speaker make her friends' wishes come true?", key("by trying hard")),
                 ("'Let me use my heart to see…' shows the speaker is ____ .", key("thoughtful") + " (option B)"),
                 ("The speaker does not wish to make any ____ about her friends.", key("judgements")))),
        tip("True friendship:", "the poet accepts friends just as they are, without judging them.")))
    s.append(card(3, "Qualities of a good friend", "55 and 56",
        do("\U0001F91D", "Choose near-meanings and name the qualities."),
        answers((("Words close to 'blessed'", key("grateful, thankful")),
                 ("Qualities of good friends (loyal, h__p__l, k__d, c__i__g, h__e__t)",
                  key("loyal, helpful, kind, caring, honest")),
                 ("My friend is always ____ to me even when I make a mistake.", key("kind")),
                 ("She shares things with me; she is very ____ .", key("caring")),
                 ("He always supports me; he is ____ .", key("helpful")),
                 ("She never lies; she is an ____ person.", key("honest")))),
        tip("Good friends:", "being kind, honest, caring, helpful and loyal makes a true friend.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# The Chair (story)
def ch6():
    s = []
    s.append(card(1, "Let us think and reflect", "64 and 65",
        do("\U0001FA91", "Read 'The Chair' and answer."),
        answers((("The chair is ____ and ____ .", key("special") + " / " + key("invisible")),
                 ("Why was it tricky to sit on the chair?",
                  "it was " + key("invisible") + ", so Mario could not see where to sit"),
                 ("What was the bet about?",
                  "Grandpa bet a " + key("fruit chaat") + " that Mario did not have as many real friends as he thought"),
                 ("What happened when Mario sat on the chair for the first time?",
                  "he " + key("missed and fell") + " to the ground, and his classmates laughed"),
                 ("How was Mario able to find his real friends?",
                  "three friends — Guneet, Asma and Deepa — " + key("held him up so he would not fall") + ", while the others only laughed"),
                 ("'Mario wouldn't give up' shows he is ____ .", key("strong-willed") + " (option a)"))),
        tip("Real friends:", "true friends help you when you fall; they do not enjoy your bad luck.")))
    s.append(card(2, "Match the characters", "64",
        do("\U0001F91D", "Who did what in the story?"),
        answers((("Guneet, Asma and Deepa", key("held Mario up so he would not fall")),
                 ("The other classmates", key("made fun of Mario's attempts")),
                 ("Mario's grandfather challenged him to a bet of ____ .", fill("fruit chaat")))),
        tip("The three friends:", "Guneet, Asma and Deepa proved to be Mario's real friends.")))
    s.append(card(3, "Suffixes and adjectives", "65, 66 and 67",
        do("\U0001F527", "Split the words, add suffixes, and pair adjectives with nouns."),
        answers((("Root word + suffix: friend+ly, sudden+ly, talk+ing, carry+ing, call+ed, show+ed",
                  key("friendly, suddenly, talking, carrying, called, showed")),
                 ("care+ful / help+ful / wonder+ful / courage+ous",
                  key("careful, helpful, wonderful, courageous")),
                 ("Adjective + noun pairs (examples)",
                  key("clever plan, tasty peanuts, heavy rain, true friends")),
                 ("Complete: a ____ (thankful to) God to have you as a ____ (real) friend; you ____ (care for) me",
                  key("thankful to / real / care for")))),
        tip("Adjectives:", "describing words like brave, clever and tasty tell us about a person or thing.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Neem Baba (dialogue, adapted from S. I. Farooqi)
def ch7():
    s = []
    s.append(card(1, "Our Neem — fact sheet", "77 and 78",
        do("\U0001F33F", "Fill the fact sheet from what Neem Baba tells Amber."),
        answers((("Common name 'Neem' was given by the …", key("Iranians")),
                 ("Period and place of birth",
                  key("millions of years ago") + ", in " + key("North India or Myanmar")),
                 ("Sanskrit names", key("Arishta, Nimba, Nimbaca")),
                 ("Names given by scientists",
                  key("'bitter grace of God', 'nature's gift to man', 'cleanliness-parting tree'")),
                 ("Other names", key("'magic tree', 'the tree of the twentieth century'")))),
        tip("Personification:", "Amber talks to the tree as if it were a person — that is called personification.")))
    s.append(card(2, "Let us think and reflect", "81",
        do("\U0001FA75", "Answer about the uses of the neem tree."),
        answers((("Amber played in the shade of ____ .", key("the neem tree") + " (in her courtyard)"),
                 ("Neem seed powder protects crops from ____ .", key("locusts and termites")),
                 ("____ is a cost-effective method to stop mosquitoes breeding in stagnant water.",
                  key("Neem seed powder") + " (mixed in water)"),
                 ("Why do doctors advise neem leaves for someone with measles?",
                  "neem leaves " + key("destroy germs") + ", give comfort and do not let germs breed"),
                 ("Which parts of the neem tree make medicines?",
                  key("leaves, bark, flowers, fruits and roots")))),
        tip("The magic tree:", "almost every part of the neem is useful — in medicine, farming and daily life.")))
    s.append(card(3, "Compound words and past-tense verbs", "81 and 82",
        do("\U0001F517", "Sort the compound words and match the past forms."),
        answers((("Open compounds", key("neem oil, well known, well trained, seed powder")),
                 ("Closed compounds", key("something, grandmother, childhood")),
                 ("Hyphenated compounds", key("cleanliness-parting, thought-provoking")),
                 ("Past forms: become / find / make / discover / tell / give",
                  key("became, found, made, discovered, told, gave")))),
        tip("Compound words:", "two words joined together — with no space, a space, or a hyphen.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# What a Bird Thought (poem, Anonymous)
def ch8():
    s = []
    s.append(card(1, "Main idea and word answers", "87",
        do("\U0001F423", "Match each stanza's main idea and give one-word answers."),
        answers((("Stanza 1 main idea", key("The bird lived happily in a small world")),
                 ("Stanza 2 main idea", key("The bird lived in a cosy nest with its mother")),
                 ("Stanza 3 main idea", key("The bird steps out into the world")),
                 ("Stanza 4 main idea", key("The bird flies away as an adult")),
                 ("Shape of the bird's first house / nest made of / what it saw / what it did at the end",
                  key("ROUND / STRAW / LEAVES / FLEW")))),
        tip("Growing up:", "as the bird grows, its idea of the world grows bigger — from a shell to the whole sky.")))
    s.append(card(2, "Let us think and reflect", "88",
        do("\U0001FABA", "Read the lines and answer."),
        answers((("Who lived in the nest with the baby bird?", key("its mother")),
                 ("The bird thought the world was made of straw because …",
                  key("its nest was made of straw") + " (option B)"),
                 ("Which word tells us the baby bird was warm and comfortable?", key("nestled")),
                 ("What does 'I said' mean?", key("spoke") + " (option C)"),
                 ("Why did the bird think the world was made of leaves?",
                  "when it " + key("fluttered out of the nest") + ", all it could see around was leaves"),
                 ("What quality did the bird say it had when it flew away?",
                  "it was " + key("quite fit for grown-up labours")))),
        tip("Point of view:", "the little bird keeps learning that the world is far bigger than it first thought.")))
    s.append(card(3, "Rhyming and describing words", "85 and 89",
        do("\U0001F524", "Replace the words and find rhymes."),
        answers((("Replace: pale / fluttered / at last / labour",
                  key("light / moved lightly and quickly / finally / hard work")),
                 ("Rhyming words — well, other, find, labours",
                  key("well-shell, other-mother, find-blind, labours-neighbours")),
                 ("Describing words for a nest (examples)", key("round, brown, small, hanging, wooden, thin")))),
        tip("Describing words:", "words like pale, blue, round and little describe the bird's little world.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# Spices that Heal Us (letter)
def ch9():
    s = []
    s.append(card(1, "Let us think and reflect", "95",
        do("\U0001F9C2", "Read Daadi's letter and answer."),
        answers((("Where exactly in the kitchen did the grandmother find the cures?",
                  "in the " + key("everyday spices") + " (haldi, methi, jeera, heeng and others)"),
                 ("Give one example of a weather-related common illness.", key("cough and cold") + " (or fever)"),
                 ("What kind of relationship did the speaker have with her grandmother?",
                  "a " + key("close and loving") + " one — she learnt the cures from her"),
                 ("Daadi soaked methi seeds overnight to manage ____ and ____ .",
                  key("sugar level") + " / " + key("body weight")),
                 ("Circle the spice NOT useful for body pain: turmeric / fennel seeds / ginger / black pepper",
                  key("fennel seeds") + " (they help digestion, not body pain)"))),
        tip("Kitchen cures:", "common spices like turmeric, ginger and cardamom have been used as medicine for ages.")))
    s.append(card(2, "Modal (helping) verbs", "97",
        do("\U0001F5E3️", "Match the modals, then fill the dialogue."),
        answers((("may / should / can", key("suggestion") + " / " + key("advice") + " / " + key("ability")),
                 ("must / need to / used to", key("compulsion") + " / " + key("necessity") + " / " + key("past habit")),
                 ("Anand had fever last week. He ____ take good rest.", key("should")),
                 ("Yes, he ____ or he will fall ill again.", key("must")),
                 ("He ____ take grandmother's natural cures.", key("can")),
                 ("Yes, we ____ remember how effective they are.", key("need to")))),
        tip("Modals:", "helping verbs like may, should, can and must each add a different meaning to a sentence.")))
    s.append(card(3, "Tulsi — the wonder herb", "98 and 102",
        do("\U0001F33F", "Complete the Tulsi fact sheet from the listening text."),
        answers((("Family / first found in", key("basil family") + " / " + key("north central India")),
                 ("Known as", key("the Queen of Herbs")),
                 ("Can decrease levels of", key("glucose") + " and cholesterol"),
                 ("Used to treat disorders of", key("breathing and digestion")),
                 ("Is used to make", key("mouthwash and toothpaste")),
                 ("We can have Tulsi leaves by", key("eating them raw") + " or adding them while making " + key("tea")))),
        tip("Queen of Herbs:", "Tulsi calms the mind, helps digestion and breathing, and guards against pollutants.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
# Change of Heart (story)
def ch10():
    s = []
    s.append(card(1, "Meanings and comprehension", "103 and 108",
        do("\U0001F3F8", "Tick the right meaning, then answer."),
        answers((("friendly matches / opponent",
                  key("matches played without competition") + " / " + key("someone you compete with")),
                 ("tally of marks / sporting spirit",
                  key("record of points in a game") + " / " + key("being fair and respecting each player")),
                 ("Prabhat would play a game only if …", key("he was sure of winning")),
                 ("Which game was Prabhat good at playing?", key("badminton")),
                 ("Prabhat avoided games he might lose. This tells us he was ____ .", key("afraid of losing") + " (option c)"),
                 ("Surya's reaction to not winning was ____ Prabhat's. (similar to / different from)",
                  key("different from")))),
        tip("Change of heart:", "Prabhat first cheated to win, then learned from Surya to enjoy the game itself.")))
    s.append(card(2, "Let us think and reflect", "104 to 109",
        do("\U0001F3C6", "Answer about the two boys."),
        answers((("Why did Prabhat cheat to win the badminton match?",
                  "he " + key("could not bear losing") + " and wanted the good feeling of winning"),
                 ("How was Surya's attitude different from Prabhat's?",
                  "Surya " + key("enjoyed every game") + " equally, win or lose, while Prabhat only cared about winning"),
                 ("How did Prabhat feel the night after he won by cheating?",
                  key("unhappy") + " — he could not sleep and did not feel as happy as usual"),
                 ("Why is the title 'Change of Heart' suitable?",
                  "because Prabhat " + key("changed") + " from a sore loser into a player with true sporting spirit"))),
        tip("Sporting spirit:", "enjoying the game and being fair matters more than always winning.")))
    s.append(card(3, "Past perfect tense", "109 and 110",
        do("⏳", "Use 'had + verb' for the action that happened first."),
        answers((("Prabhat had already ____ his homework before the match. (finish)", fill("finished")),
                 ("Surya had ____ basketball for years before joining the school. (play)", fill("played")),
                 ("By the time Prabhat arrived, Surya had already ____ several matches. (win)", fill("won")),
                 ("Surya had ____ Prabhat before coming to the school. (never meet)", fill("never met")),
                 ("Before the games period, Prabhat had ____ badminton extensively. (practise)", fill("practised")))),
        tip("Past perfect:", "it shows the earlier of two past actions — 'had played' happened before 'joined'.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
# The Winner (poem, Georgia Heard)
def ch11():
    s = []
    s.append(card(1, "Complete the poem's meaning", "117",
        do("⚽", "Fill the gaps to retell the poem."),
        answers((("The children play ____ in the ____ in the neighbour's ____ .",
                  key("ball (games)") + " / " + key("evening") + " / " + key("field")),
                 ("They run so ____ that they run out of breath.", key("fast")),
                 ("They play till the blue sky turns ____ .", key("black")),
                 ("They can feel their feet ____ , now that it is cold.", key("aching")),
                 ("Finally they stop ____ and go home as it is night.", key("playing")))),
        tip("The winner:", "'Night wins!' means the dark ends the game — night is the real winner.")))
    s.append(card(2, "Let us think and reflect", "117 and 118",
        do("\U0001F319", "Read the lines and answer."),
        answers((("The speaker needs to catch her breath because …",
                  key("running fast results in being breathless") + " (option C)"),
                 ("Is the speaker alone? Why?",
                  key("No") + " — the words 'we' and 'our' show she plays with friends"),
                 ("Why is the grass cold?", "because it is " + key("night time") + " and the day's warmth is gone"),
                 ("Why does 'Night' win?", key("the time for play has ended") + " (option A)"),
                 ("'next to the creek' — a creek is a …", key("small body of water") + " (a stream)"))),
        tip("Personification:", "'Night wins' gives night the human quality of winning a game.")))
    s.append(card(3, "Riddles — name the sport", "119 and 120",
        do("\U0001F9E9", "Solve each sports riddle, then list water bodies."),
        answers((("Kick a black-and-white ball into the goal", key("football")),
                 ("Say 'Hu-tu-tu' and touch one or two, then run back", key("kabaddi")),
                 ("In the blue pool, arms turn and legs kick", key("swimming")),
                 ("Breathe in, breathe out — practise every day to be fit", key("yoga") + " (breathing exercise)"),
                 ("Other water bodies like a creek", key("river, lake, pond, sea, stream")))),
        tip("Water bodies:", "a creek is a small stream; rivers, lakes, ponds and seas are water bodies too.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
# Yoga—A Way of Life (information text)
def ch12():
    s = []
    s.append(card(1, "Let us discuss — fill in the blanks", "124",
        do("\U0001F9D8", "Complete the passage from the box of words."),
        answers((("Yoga improves physical flexibility and mental ____ .", key("health")),
                 ("It leads to a healthier ____ .", key("lifestyle")),
                 ("Its asanas increase muscular ____ .", key("strength")),
                 ("It leads to better body and mind ____ .", key("balance")),
                 ("Breathing and meditation make the mind ____ and lessen ____ .", key("calm") + " / " + key("stress")),
                 ("It improves the quality of ____ .", key("sleep")))),
        tip("Yoga:", "the word comes from the Sanskrit 'yuj' meaning 'to join' — it unites mind and body.")))
    s.append(card(2, "Let us think and reflect", "123 and 124",
        do("\U0001F54A️", "Answer about yoga."),
        answers((("What is the aim of yoga?",
                  "to make the mind " + key("quiet and free from distractions") + " and to unite mind and body"),
                 ("Explain the idea of unity in yoga.",
                  "'yuj' means to join — yoga unites " + key("mind and body, thought and action, and human and nature")),
                 ("What does the WHO mYoga app tell us about yoga?",
                  "that yoga's benefits are " + key("recognised worldwide") + ", so it was shared as a free global tool"),
                 ("Who presented yoga in a systematic way?",
                  key("Sage Patanjali") + ", in the 'Yoga Sutras of Patanjali'"))),
        tip("21 June:", "the United Nations marks 21st June as International Yoga Day.")))
    s.append(card(3, "practice or practise?", "125",
        do("✏️", "Use 'practice' (noun) or 'practise' (verb)."),
        answers((("It is important to have a regular ____ of stretching every morning.", key("practice")),
                 ("I ____ Yoga every day to keep healthy.", key("practise")),
                 ("Joining the hockey team requires a lot of ____ .", key("practice")),
                 ("The coach asked us to ____ running on grass.", key("practise")),
                 ("I ____ deep breathing when I feel stressed.", key("practise")),
                 ("Eating fruits and vegetables should be a daily ____ .", key("practice")))),
        tip("A spelling tip:", "'practice' with a c is the naming word (noun); 'practise' with an s is the doing word (verb).")))
    return s


# --------------------------------------------------------------- Chapter 13 --
# Hamara Bharat — Incredible India! (story, Ek Bharat Shreshtha Bharat)
def ch13():
    s = []
    s.append(card(1, "Craft fact sheet", "136",
        do("\U0001F3A8", "Who makes which art, and what is needed?"),
        answers((("Aakansha — Uttarakhand — Aipan folk art",
                  "made with " + key("white rice flour paste on brick-red (geru) walls")),
                 ("Priyaranjan — Odisha — Dhokra metal craft",
                  "needs " + key("clay, brass scrap, wax and fire")),
                 ("Chitra — Kerala — coconut shell craft",
                  "needs a " + key("coconut shell, sandpaper, a base and wood polish")),
                 ("Balamurali — Andhra Pradesh — Kondapalli toys",
                  "made of " + key("soft wood, makku (tamarind-seed paste) and colours")))),
        tip("Unity in diversity:", "the 'Ek Bharat, Shreshtha Bharat' programme celebrates India's many crafts and cultures.")))
    s.append(card(2, "Let us think and reflect", "136",
        do("\U0001FA94", "Answer about the crafts."),
        answers((("The designs for Aipan are taken from ____ and ____ .",
                  key("cultural traditions") + " / " + key("observations of nature")),
                 ("Dhokra metal craft is very old because it is ____ old.", key("4000 years")),
                 ("A base is needed for coconut shell craft to make it ____ .", key("stable")),
                 ("Soft wood, ____ and colours are used to make Kondapalli toys.", key("makku")),
                 ("Why does wax come out of the small openings in Dhokra?",
                  "the figure is put in the " + key("fire") + ", so the wax melts and flows out"))),
        tip("Lost-wax craft:", "in Dhokra, melted brass fills the space left by the melted wax and takes its shape.")))
    s.append(card(3, "Vowels, sequence words and present tense", "132 and 137",
        do("\U0001F524", "Fill the vowels, then order the steps."),
        answers((("Complete with vowels: f_lk_rt, c_lt_r_, f_st_v_ls, l_ng__g_s",
                  key("folk art, culture, festivals, languages")),
                 ("Order words for 'How I Get Ready for School'",
                  key("First, Then, After that, Next, Finally")),
                 ("Present tense with he/she/it adds -s/-es: 'He ____ very loudly.' (speak)", key("speaks")),
                 ("'She ____ paintings in free periods.' (make)", key("makes")))),
        tip("Present tense:", "add -s or -es to the verb with he, she or it — 'He speaks', 'She makes'.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
# The Kites (poem, Daphne Lister)
def ch14():
    s = []
    s.append(card(1, "True or False", "143",
        do("\U0001FA81", "Mark each statement from the poem."),
        answers((("The child is looking at the kites. / The kites look like coloured birds.",
                  key("True") + " / " + key("True")),
                 ("It was a rainy day.", key("False") + " (it was windy)"),
                 ("The child wants to be like a kite and climb on it.", key("True")),
                 ("The child wants to ride the kite and knows it would be fun.", key("True")),
                 ("The child wants to look at the kite from a rooftop.",
                  key("False") + " (the child wants to look DOWN from the kite)"),
                 ("The child knows the people below would stare.", key("True")))),
        tip("A daydream:", "the child imagines becoming light as air and riding a kite high above the town.")))
    s.append(card(2, "Similes, repetition and parts of a kite", "143, 144 and 146",
        do("\U0001FA81", "Find the comparisons and name the kite's parts."),
        answers((("The kites are like ____ because they ____ .",
                  key("birds") + " — because they are coloured and fly high in the sky"),
                 ("The child wishes to be as ____ as ____ , to ____ on a kite.",
                  key("light") + " as " + key("air") + ", to " + key("climb")),
                 ("Repeated words in the last stanza tell us the kite flies ____ high.",
                  key("'high, high'") + " — way high"),
                 ("Parts of a kite: tail / cover / spine / line / reel / tip",
                  key("tail, cover, spine, line, reel, nose")))),
        tip("Simile:", "the poet uses 'like' and 'as' — 'like coloured birds', 'light as air' — to compare.")))
    s.append(card(3, "Movement words and feelings", "145 and 148",
        do("\U0001F300", "Pick the words that fit each idea."),
        answers((("Circle the word that does NOT share the feeling of 'fun': joy, excitement, care, happiness",
                  key("care")),
                 ("Which line tells us the poet was somewhere above?", key("'To look right down'")),
                 ("Words that match the gentle 'drift' movement",
                  key("slow, downward, float, round and round")),
                 ("The kite's movement words: fly, drift, glide, soar, swoop, dive",
                  key("all describe how a kite moves in the air")))),
        tip("Makar Sankranti:", "the Kite Festival (Uttarayan) is celebrated in January, mainly in Gujarat.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
# Ila Sachani: Embroidering Dreams with her Feet (biography)
def ch15():
    s = []
    s.append(card(1, "Let us think and reflect", "156",
        do("\U0001F9F5", "Read about Ila Sachani and answer."),
        answers((("'Unlike other children' means that Ila was ____ .", key("different")),
                 ("Why could Ila not draw figures on the slate like others?",
                  "she was born with her " + key("hands hanging loose") + " and could not use them in the usual way"),
                 ("What creative way did Ila and her family use to overcome her challenge?",
                  "her mother and grandmother taught her to do " + key("Kathiawar embroidery with her feet")),
                 ("Why was the first state exhibition important in Ila's life?",
                  "people saw and " + key("bought her work") + "; she became famous instead of a hidden talent"),
                 ("How did 'new independence' help Ila?",
                  "she " + key("earned her own regular income") + " and found joy doing what she loved"))),
        tip("Willpower:", "Ila turned a great challenge into victory with focus, hard work and never giving up.")))
    s.append(card(2, "Synonyms and antonyms", "156 and 157",
        do("\U0001F500", "Match the near-meanings and unscramble the opposites."),
        answers((("tiny / wonderful / quiet", key("small") + " / " + key("fantastic") + " / " + key("silent")),
                 ("task / tough", key("work") + " / " + key("difficult")),
                 ("Antonyms — tiny / wonderful / quiet", key("HUGE / TERRIBLE / NOISY")),
                 ("Antonyms — task / tough", key("PASTIME / EASY")))),
        tip("Synonyms and antonyms:", "a synonym means the same (tiny = small); an antonym is the opposite (tiny vs huge).")))
    s.append(card(3, "Words of quantity — many or much", "158",
        do("⚖️", "Use 'many' for countable, 'much' for uncountable nouns."),
        answers((("We saw ____ buses on the road.", key("many")),
                 ("How ____ milk do you want?", key("much")),
                 ("There is ____ milk needed.", key("much")),
                 ("I need ____ examples.", key("many")),
                 ("She picked ____ flowers.", key("many")),
                 ("I ate ____ rice.", key("much")))),
        tip("Many or much:", "use 'many' with things you can count (buses) and 'much' with things you cannot (milk).")))
    return s


# --------------------------------------------------------------- Chapter 16 --
# National War Memorial (poem)
def ch16():
    s = []
    s.append(card(1, "About the poem", "160",
        do("\U0001F1EE\U0001F1F3", "Read the poem and learn about the memorial."),
        answers((("What is the National War Memorial?",
                  "a national monument in " + key("New Delhi") + ", built to honour our brave soldiers"),
                 ("When was it established?", key("February 2019")),
                 ("Who built it?", key("the Government of India")),
                 ("What does the 'eternal flame' do?",
                  "it glows in silence, paying " + key("homage to the soldiers' courage") + " (the Amar Jawan Jyoti)"),
                 ("What does the poem ask us to always do?",
                  key("remember the sacrifice") + " of the soldiers with pride and respect"))),
        tip("A place of honour:", "each soldier's name is etched in stone so their sacrifice is never forgotten.")))
    s.append(card(2, "Let us read, recite and explore", "161",
        do("\U0001F56F️", "Activities to do with the poem."),
        own("Read the poem aloud, recite it with your class and teacher, and try to remember it. "
            "Then plan a visit to the National War Memorial with your teacher or parents, and read "
            "more about it on the official website.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - A Bottle of Dew.pdf",
         title="A Bottle of Dew", unit="Poorvi &middot; Fables and Folk Tales", build=ch1),
    dict(number=2, file="02 - The Raven and the Fox.pdf",
         title="The Raven and the Fox", unit="Poorvi &middot; Fables and Folk Tales", build=ch2),
    dict(number=3, file="03 - Rama to the Rescue.pdf",
         title="Rama to the Rescue", unit="Poorvi &middot; Fables and Folk Tales", build=ch3),
    dict(number=4, file="04 - The Unlikely Best Friends.pdf",
         title="The Unlikely Best Friends", unit="Poorvi &middot; Friendship", build=ch4),
    dict(number=5, file="05 - A Friend's Prayer.pdf",
         title="A Friend's Prayer", unit="Poorvi &middot; Friendship", build=ch5),
    dict(number=6, file="06 - The Chair.pdf",
         title="The Chair", unit="Poorvi &middot; Friendship", build=ch6),
    dict(number=7, file="07 - Neem Baba.pdf",
         title="Neem Baba", unit="Poorvi &middot; Nurturing Nature", build=ch7),
    dict(number=8, file="08 - What a Bird Thought.pdf",
         title="What a Bird Thought", unit="Poorvi &middot; Nurturing Nature", build=ch8),
    dict(number=9, file="09 - Spices that Heal Us.pdf",
         title="Spices that Heal Us", unit="Poorvi &middot; Nurturing Nature", build=ch9),
    dict(number=10, file="10 - Change of Heart.pdf",
         title="Change of Heart", unit="Poorvi &middot; Sports and Wellness", build=ch10),
    dict(number=11, file="11 - The Winner.pdf",
         title="The Winner", unit="Poorvi &middot; Sports and Wellness", build=ch11),
    dict(number=12, file="12 - Yoga—A Way of Life.pdf",
         title="Yoga—A Way of Life", unit="Poorvi &middot; Sports and Wellness", build=ch12),
    dict(number=13, file="13 - Hamara Bharat—Incredible India!.pdf",
         title="Hamara Bharat—Incredible India!", unit="Poorvi &middot; Culture and Tradition", build=ch13),
    dict(number=14, file="14 - The Kites.pdf",
         title="The Kites", unit="Poorvi &middot; Culture and Tradition", build=ch14),
    dict(number=15, file="15 - Ila Sachani Embroidering Dreams with her Feet.pdf",
         title="Ila Sachani: Embroidering Dreams with her Feet", unit="Poorvi &middot; Culture and Tradition", build=ch15),
    dict(number=16, file="16 - National War Memorial.pdf",
         title="National War Memorial", unit="Poorvi &middot; Culture and Tradition", build=ch16),
]
