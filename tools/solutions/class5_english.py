"""Class 5 Santoor (English): illustrated solution cards, chapters 1 to 10.

Same house style as the Class 2 and Class 4 modules. Answers are checked against
the official NCERT pages (eesa1 series) that were downloaded and read. Poems and
stories are NOT reproduced; only the exercise answers are given. A few answers
(the two riddles) are confirmed by the Answer Key printed at the end of the book.
Items that are the child's own opinion, depend on a picture, or are open spelling
/ vocabulary tasks with many right answers are marked as own / "look at your book".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Papa's Spectacles (poem)
def ch1():
    s = []
    s.append(card(1, "Answer the following", "2",
        do("\U0001F453", "Read the poem 'Papa's Spectacles' and answer."),
        answers((("What is Papa searching for?", "his " + key("spectacles") + " (his only pair)"),
                 ("What are the possible places where Papa can find it?",
                  "he looks in his " + key("pockets") + ", under his " + key("chair") + ", near the " + key("window") + " and everywhere"),
                 ("At last, where does Papa find his lost item?",
                  "right " + key("there on his head")))),
        tip("The fun of it:", "Papa searches everywhere, but the spectacles were on his own head all along.")))
    s.append(card(2, "Arrange in ascending order (lightest/smallest first)", "3",
        do("\U0001F4CF", "Write the smallest or lightest first and the biggest or heaviest last."),
        answers((("Towel, Sari, Handkerchief, Bedsheet",
                  key("Handkerchief, Towel, Sari, Bedsheet")),
                 ("Apple, Strawberry, Cherry, Watermelon",
                  key("Cherry, Strawberry, Apple, Watermelon")),
                 ("Twenty-nine, Fourteen, Ninety-one, Forty-seven",
                  key("Fourteen, Twenty-nine, Forty-seven, Ninety-one")),
                 ("Hen, Crow, Sparrow, Eagle",
                  key("Sparrow, Crow, Hen, Eagle")),
                 ("Ox, Rabbit, Elephant, Squirrel",
                  key("Squirrel, Rabbit, Ox, Elephant")))),
        tip("Ascending order:", "go from the smallest or lightest up to the biggest or heaviest.")))
    s.append(card(3, "Spellings and prepositions", "5 and 6",
        do("✏️", "Encircle the correct spelling, then fill the story with prepositions."),
        answers((("Correctly spelt words (1-10)",
                  key("water, vegetables, balloon, house, elephant, spectacles, carpenter, fruit, receive, principal")),
                 ("keeping his spectacles ___ random places", key("in")),
                 ("looked ___ the house", key("around")),
                 ("a big box that reached ___ our waists", key("above")),
                 ("looked for the spectacles ___ the newspapers", key("among")),
                 ("newspapers kept ___ the table", key("on")),
                 ("searched for two hours ___ finally giving up", key("before")),
                 ("sat down ___ giving one final look", key("after")))),
        tip("Box of words:", "around, after, before, in, above, on and among are each used once.")))
    s.append(card(4, "Crossword opposites and the riddle", "6, 7 and 10",
        do("\U0001F500", "Fill the crossword with the opposite word, then solve the riddle."),
        answers((("Not far, it's ___ / Not inside, play ___", key("near") + " / " + key("outside")),
                 ("I want ___ clothes, not dirty / You are slow, she is ___", key("clean") + " / " + key("fast")),
                 ("When it's not bright, it's ___ / Not hot, she likes ___ coffee", key("dark") + " / " + key("cold")),
                 ("I said no but he said ___ / Something small is not ___", key("yes") + " / " + key("big")),
                 ("Don't be sad, be ___ / Not bought, but ___", key("happy") + " / " + key("sold")),
                 ("Riddle: I go to the market, I bring you home, I sit in front of you and I cry, cry, cry.",
                  key("an onion") + " (from the book's Answer Key)"))),
        tip("Opposites:", "words with the opposite meaning, like near-far and hot-cold, are antonyms.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Gone with the Scooter (story)
def ch2():
    s = []
    s.append(card(1, "Answer the following", "15",
        do("\U0001F3D1", "Read 'Gone with the Scooter' and answer."),
        answers((("What was Gopi doing on the veranda?", key("reading a book")),
                 ("What sound did Gopi hear before he went to the garden?",
                  "something " + key("rustling past and falling with a thud") + " in the garden"),
                 ("Describe Gopi's search for the ball.",
                  "he searched in the " + key("thick grass near the fence") + ", among the " + key("bushes") + ", then found a white " + key("hockey ball") + " on a heap of dry leaves"),
                 ("Who grabbed the ball from Gopi? How did the game start?",
                  key("Manoj") + " grabbed it and tossed it to Deepak; the game began when Gopi shouted 'Stop! Let's play before it gets dark'"),
                 ("Why did everyone laugh at the end of the story?",
                  "Jay hit the ball so hard it fell into the basket of a passing scooter and was carried away – the " + key("ball was gone with the scooter")))),
        tip("The joke of it:", "they lost the ball in the funniest way – it rode off in a stranger's scooter.")))
    s.append(card(2, "Who said each dialogue?", "15",
        do("\U0001F5E3️", "Complete the table – who said it, and to whom."),
        answers((("“The ball I found is a hockey ball.”", "said by " + key("Gopi") + ", to Deepak and his friends"),
                 ("“My father bought me a brand-new football.”", "said by " + key("Deepak") + ", to Gopi"),
                 ("“I lost a ball four months ago.”", "said by " + key("Manoj") + ", to Gopi"),
                 ("“Show me the ball and I will tell you.”", "said by " + key("Ramani") + ", to Gopi"))),
        tip("Match the voice:", "read what each child wants, and you can tell who is speaking.")))
    s.append(card(3, "Meanings, linkers and adverbs", "16, 17 and 18",
        do("\U0001F517", "Match the words, join the story and sort the adverbs."),
        answers((("Dribble / Boast / Rustle / Grab",
                  key("moving a ball with small taps") + " / " + key("to speak too proudly") + " / " + key("a soft crackling sound") + " / " + key("take with a sudden movement")),
                 ("Gopi completed his work ___ he wanted to play", key("because")),
                 ("___ when he reached the playground nobody was there", key("However")),
                 ("___ his friends were yet to join, he took a walk", key("Since")),
                 ("decided to play hopscotch ___ Ramani would not join", key("when")),
                 ("Adverbs of frequency (how often)", key("often, regularly, always, never")),
                 ("Adverbs of time (when)", key("immediately, yesterday, now")))),
        tip("Two kinds of adverb:", "frequency answers 'how many times?'; time answers 'when?'.")))
    s.append(card(4, "Long 'oo', compound and 'ai' words", "20, 21 and 22",
        do("\U0001F50A", "Circle the long 'oo' words, make compounds, and find the 'ai' words."),
        answers((("Words with a long 'oo' sound",
                  key("School, Maroon, Scooter, Bloom, Food, Moon") + " (Hood, Foot, Shook, Look, Book, Took are short)"),
                 ("sun + ... ", key("sunrise, sunshine, sunflower, sunset")),
                 ("... + ball", key("football, baseball, volleyball, basketball")),
                 ("'ai' words (chair given): seat / rain / vehicle on tracks / to colour / thinking part",
                  key("chair, rain, train, paint, brain")),
                 ("'ai' words: shelled creature / letters you post / boats move / animals have them / floor to floor",
                  key("snail, mail, sail, tail, stairs")))),
        tip("Short and long 'oo':", "'book' has a short 'oo'; 'Santoor' and 'moon' have a long 'oo'.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# The Rainbow (poem, Christina Rossetti)
def ch3():
    s = []
    s.append(card(1, "Answer the following", "28",
        do("\U0001F308", "Read the poem 'The Rainbow' and answer."),
        answers((("Explain the meaning of the word 'bow' used in the poem.",
                  "it means the " + key("rainbow") + " – the bow (arch) that bridges heaven and builds a road from earth to sky"),
                 ("Which bridge does the poet like more and why?",
                  "the " + key("rainbow") + ", because it is far prettier than the man-made bridges on the rivers"),
                 ("What does 'these' stand for in each stanza?",
                  "stanza 1: the " + key("boats and ships") + "; stanza 2: the " + key("bridges on the rivers")),
                 ("True or False: a. Ships sail on the river / b. Boats sail on the sea / c. Bridges are built on the river / d. A road is built from earth to the sky",
                  key("a. False, b. False, c. True, d. True")))),
        tip("The poet's point:", "nature's rainbow is lovelier than anything people build.")))
    s.append(card(2, "Rearrange the letters (words from the poem)", "29",
        do("\U0001F524", "Make a meaningful word from the poem out of each jumble."),
        answers((("sial / vierr / sae", key("SAIL / RIVER / SEA")),
                 ("oduscl / risebgd", key("CLOUDS / BRIDGES")),
                 ("nhveea / eoptvros", key("HEAVEN / OVERTOPS")),
                 ("owb / droa", key("BOW / ROAD")))),
        tip("Unjumble tip:", "look for a word you remember from the poem that uses all the letters.")))
    s.append(card(3, "Compound words and opposites with 'S'", "34 and 36",
        do("\U0001F517", "Make the compound word, then write the opposite starting with 'S'."),
        answers((("tea+cup / wrist+watch / arm+chair / tooth+brush",
                  key("teacup, wristwatch, armchair, toothbrush")),
                 ("earth+worm / table+cloth / note+book / ear+ring",
                  key("earthworm, tablecloth, notebook, earring")),
                 ("weak / fast / rough (opposites in 'S')", key("strong, slow, smooth")),
                 ("curved / finish / addition", key("straight, start, subtraction")),
                 ("complicated / blunt / mild", key("simple, sharp, strong")))),
        tip("Opposites in 'S':", "dull-sharp, large-small – a few, like mild, allow more than one 'S' word.")))
    s.append(card(4, "Colours of the rainbow and colour mixing", "37 and 39",
        do("\U0001F3A8", "Remember VIBGYOR, then mix the colours."),
        answers((("VIBGYOR – the seven colours in order",
                  key("Violet, Indigo, Blue, Green, Yellow, Orange, Red")),
                 ("red + blue / blue + yellow / red + yellow", key("purple / green / orange")),
                 ("red + white / red + black / black + ...", key("pink / maroon / brown")))),
        tip("How a rainbow forms:", "sunlight passing through rain droplets splits into these seven colours.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# The Wise Parrot (story)
def ch4():
    s = []
    s.append(card(1, "Answer the following", "45",
        do("\U0001F99C", "Read 'The Wise Parrot' and answer."),
        answers((("Why did the merchant keep the parrot in a cage of gold?",
                  "the parrot was " + key("bright and talkative") + ", had a sharp mind and entertained him with stories and songs, so it was very dear to him"),
                 ("What made the parrot a favourite pet of the merchant?",
                  "its " + key("sharp mind") + " – it amused him with stories and songs"),
                 ("What message did the parrot ask the merchant to convey to its friends?",
                  "to tell them it sends " + key("greetings from its cage")),
                 ("What happened after the merchant gave the message to the parrots?",
                  "one parrot " + key("dropped like a stone from the tree") + " and fell to the ground"),
                 ("How did the parrot escape from the cage?",
                  "it copied the wild parrot – it " + key("pretended to be dead") + "; when the merchant placed its warm body on the windowsill, it stirred and flew away"))),
        tip("The wisdom:", "the wild parrot's 'falling dead' was secret advice on how to win freedom.")))
    s.append(card(2, "Collective nouns", "46",
        do("\U0001F426", "Complete each sentence with the right group word."),
        answers((("A ___ of parrots came to the forest", key("flight") + " (given)"),
                 ("I saw a ___ of sheep in the fields", key("flock")),
                 ("A ___ of wolves was howling loudly", key("pack")),
                 ("We gave a ___ of flowers to the chief guest", key("bouquet")),
                 ("A ___ of bees hovered around the flowers", key("swarm")),
                 ("An ___ of ants is moving towards the anthill", key("army")),
                 ("I helped my mother find a ___ of keys", key("bunch")))),
        tip("Collective nouns:", "one word names a whole group – a flock of sheep, a swarm of bees.")))
    s.append(card(3, "Phrases and the present perfect tense", "46 and 47",
        do("✏️", "Fill the paragraph with phrases, then use 'has/have + verb'."),
        answers((("as I ___ of my home / snow was ___ the place", key("stepped out") + " / " + key("all over")),
                 ("I ___ a puppy / it was ___ collapse", key("came across") + " / " + key("about to")),
                 ("unable to ___ / decided to ___ it / pain ___", key("stand upright") + " / " + key("look after") + " / " + key("went away")),
                 ("I ___ (visit) Delhi many times", key("have visited")),
                 ("Onshangla ___ (draw) ten monuments / Mr Joon ___ (buy) a car", key("has drawn") + " / " + key("has bought")),
                 ("I ___ (complete) homework / They ___ (write) letters", key("have completed") + " / " + key("have written")))),
        tip("Present perfect:", "use has/have + the verb for an action just finished or still mattering now.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# The Frog (poem)
def ch5():
    s = []
    s.append(card(1, "Answer the following", "56",
        do("\U0001F438", "Read the poem 'The Frog' and answer."),
        answers((("Where does the frog like to sit or spend time?",
                  "in " + key("ponds and in the rain") + ", in a muddy drain, and in damp places with dew – on land and water"),
                 ("How does the frog catch its food?",
                  "it " + key("flicks its tongue") + " to catch food, and it works very fast"),
                 ("How does the frog move in water and on land?",
                  "in water it " + key("swims with ease using its webbed feet") + "; on land it " + key("hops and leaps high")),
                 ("What helps the frog hide in its surroundings?",
                  "its " + key("colours match the plants and trees") + ", so it hides well in grass and leaves"))),
        tip("Camouflage:", "the frog's green colour helps it hide and stay safe from snakes.")))
    s.append(card(2, "Choose the joining word", "57",
        do("\U0001F517", "Pick the correct linking word for each sentence."),
        answers((("My colours match the plants ___ trees (or/and)", key("and")),
                 ("Would you like to learn about frogs ___ tadpoles? (because/and)", key("and")),
                 ("I hop around happily, ___ I must watch out for snakes! (but/so)", key("but")),
                 ("Frogs swim easily ___ they have webbed feet (because/or)", key("because")))),
        tip("Joining words:", "'and' adds, 'but' shows a difference, 'because' gives a reason.")))
    s.append(card(3, "Choose the correctly made sentence", "57 and 58",
        do("✅", "Which option is the correct sentence?"),
        answers((("hunts / night / the / silently / tiger / at", key("The tiger hunts silently at night.")),
                 ("elephants / in / forests / live / large / groups / in", key("Elephants live in large groups in forests.")),
                 ("web / a / spider / carefully / its / weaves", key("A spider carefully weaves its web.")),
                 ("crocodile / waits / the / silently / riverbank / the / near", key("The crocodile waits silently near the riverbank.")),
                 ("a / swims / turtle / slowly / in / ocean / the", key("A turtle swims slowly in the ocean.")))),
        tip("Word order:", "a sentence usually reads: who + action + how + where/when.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# What a Tank! (information text)
def ch6():
    s = []
    s.append(card(1, "Answer the following", "68",
        do("\U0001F6B0", "Read 'What a Tank!' and answer."),
        answers((("What do we use a water tank for?",
                  "to " + key("store water") + " – hundreds or thousands of litres – for drinking, farming and daily use"),
                 ("Where is Punjab located on the map of India?",
                  "in the " + key("north-western part") + " of India"),
                 ("How are the water tanks in Punjab made?",
                  "the frame is made with " + key("steel rods") + ", then " + key("concrete (cement)") + " gives it its shape, and it is installed on the roof"),
                 ("How do the unique shapes reflect the identity of the owners?",
                  "the shape tells about the owner – a farmer's tank may look like a " + key("tractor, bullock cart or rooster") + "; a football lover's like a football"))),
        tip("A tank that tells a story:", "in rural Punjab, the roof-top tank shows who lives in the house.")))
    s.append(card(2, "Contractions (short forms)", "69",
        do("✏️", "Write the short form; an apostrophe takes the place of the missing letters."),
        answers((("do not / is not / are not", key("don't / isn't / aren't")),
                 ("cannot / could not / did not", key("can't / couldn't / didn't")),
                 ("Partho is not well... cannot stay... she would not agree",
                  key("isn't / can't / wouldn't")),
                 ("It is rainy... Tina is not happy... cannot go... brother does not... she will make",
                  key("It's / isn't / can't / doesn't / she'll")))),
        tip("Apostrophe:", "the ' stands in for the dropped letters, as in do not = don't.")))
    s.append(card(3, "Listening passage and animal families", "74-75 and 71-72",
        do("\U0001F50A", "Choose the right option, then name the animal families."),
        answers((("Why was Suma surprised? / How did people manage?",
                  key("There was no water in the tap") + " / " + key("They bought bottles and waited for tankers")),
                 ("What did Suma promise? / Water Conservation Week activities?",
                  key("To never waste water again") + " / " + key("Poster-making and planting trees")),
                 ("What did Suma suggest to her parents?",
                  key("To fix a rainwater harvesting system")),
                 ("Animal families (male / female / young)",
                  key("bull-cow-calf, lion-lioness-cub, tiger-tigress-cub, rooster-hen-chick, stallion-mare-foal")))),
        tip("Save every drop:", "the story teaches how precious water is and why we must not waste it.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Gilli Danda (poem)
def ch7():
    s = []
    s.append(card(1, "Answer the following", "80",
        do("\U0001F3CF", "Read the poem 'Gilli Danda' and answer."),
        answers((("Which game does the poem mention, and what is needed to play it?",
                  key("Gilli Danda") + " – you need a " + key("stick (danda) and a small gilli")),
                 ("How do the players feel while playing?",
                  key("joyful and free") + " – they laugh, play, have fun and never quit"),
                 ("What happens to the tiny gilli when the stick strikes it?",
                  "it " + key("flies up high into the sky")),
                 ("Which lines tell us they are playing outside?",
                  "“" + key("In the playground, we gather around") + "” and the gilli flying 'underneath the bright blue skies' under 'the golden rays of the sun'"),
                 ("What is the meaning of 'our game is so sound'?",
                  "the game is " + key("good, strong and really enjoyable")),
                 ("Which word in the poem shows happiness?", key("joy") + " (we play with joy)"))),
        tip("Gilli Danda:", "it is called 'tip-cat' in English – a hit sends the small gilli flying.")))
    s.append(card(2, "Prefixes and possessive pronouns", "81 and 83",
        do("\U0001F527", "Add the prefix un- or re-, then choose the right possessive pronoun."),
        answers((("write / aware / comfortable", key("rewrite / unaware / uncomfortable")),
                 ("arrange / think", key("rearrange / rethink")),
                 ("These crayons belong to me. These are ___", key("mine")),
                 ("The toy train belongs to Mudit. It is ___", key("his")),
                 ("The house belongs to my cousins. It is ___", key("theirs")),
                 ("The bowls belong to her. They are ___ / cow is ___ / things are ___",
                  key("hers / ours / yours")))),
        tip("Prefixes:", "'un-' means not (unaware) and 're-' means again (rewrite).")))
    s.append(card(3, "Abstract nouns and the odd word out", "82 and 87",
        do("⭕", "Name the abstract nouns, then circle the word different in meaning."),
        answers((("Abstract nouns (cannot be seen, touched or smelt)",
                  key("joy, anger, truth, lie, happiness, fear")),
                 ("expensive – precious / costly / cheap", "different: " + key("cheap")),
                 ("forgot – remembered / revised / ignored", "different: " + key("remembered")),
                 ("continued – stopped / began / started", "different: " + key("stopped")),
                 ("always – often / never / sometimes", "different: " + key("never")),
                 ("vibrant – dull / bright / shiny", "different: " + key("dull")),
                 ("nervously – sadly / joyfully / confidently", "different: " + key("confidently")),
                 ("unique – different / unusual / common", "different: " + key("common")))),
        tip("Abstract nouns:", "feelings and ideas like joy and fear have no physical shape.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# The Decision of the Panchayat (story)
def ch8():
    s = []
    s.append(card(1, "Answer the following", "95",
        do("\U0001F333", "Read 'The Decision of the Panchayat' and answer."),
        answers((("Why did the farmer buy the well?",
                  "he needed a " + key("source of water for his fields") + "; the well stood next to his new field"),
                 ("Why did the farmer become upset?",
                  "the cunning neighbour " + key("refused to let him take water") + ", saying he had sold only the well, not the water"),
                 ("How did the Panchayat solve the problem?",
                  "they ruled that if the water is the neighbour's, he cannot " + key("store it in another man's well") + " – he must remove it at once or it belongs to the well's owner"),
                 ("What was the final judgment?",
                  "only the well was sold (true), but the neighbour must " + key("remove or use up his water immediately") + ", or it belongs to the farmer; the neighbour paid a fine and apologised"))),
        tip("Wisdom wins:", "the Panchayat used the cheat's own words to defeat his trick.")))
    s.append(card(2, "Who said to whom, and match the meanings", "95 and 96",
        do("\U0001F5E3️", "Say who spoke each line, then match each word to its meaning."),
        answers((("“I sold only the well, not the water.”", "the " + key("cunning neighbour") + ", to the Panchayat"),
                 ("“Remove the water or use it all up immediately.”", "the " + key("village chief") + ", to the neighbour"),
                 ("“He is not letting me take the water.”", "the " + key("farmer") + ", to the village chief"),
                 ("prospered / cunning / worried", key("to grow wealthy / clever in a tricky way / very upset")),
                 ("summon / adamant / judgment", key("to order someone to come / refusing to change one's mind / a decision made by a group")))),
        tip("Read closely:", "match each line to the person whose problem or plan it fits.")))
    s.append(card(3, "Prepositions, event order and the '-less' suffix", "96-97, 97 and 100",
        do("✏️", "Fill the prepositions, order the events, then add the suffix '-less'."),
        answers((("went ___ the chief / standing ___ the well / reason ___ the man", key("to / by / with")),
                 ("made ___ consideration / lived ___ the village / listen ___ coming to a decision", key("after / in / before")),
                 ("gathered ___ the banyan tree / punished ___ dishonesty / listened ___ both", key("under / for / to")),
                 ("Correct order of Sam's walk", key("3, 4, 1, 5, 2")),
                 ("Use / Care / Hope / Fear / Colour + less", key("useless, careless, hopeless, fearless, colourless")))),
        tip("Suffix '-less':", "adding '-less' means 'without', as in careless = without care.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# Vocation (poem, Rabindranath Tagore)
def ch9():
    s = []
    s.append(card(1, "Answer the following", "108",
        do("\U0001F514", "Read the poem 'Vocation' and answer."),
        answers((("Who is the speaker in the poem?", "a young " + key("school-going child")),
                 ("Why does the speaker want to be a hawker?",
                  "because the hawker is " + key("free") + " – nobody hurries him, he has no fixed road, place or time to go home"),
                 ("What does he like about the gardener?",
                  "the gardener " + key("does what he likes with his spade") + " and nobody scolds him if he soils his clothes or gets baked in the sun"),
                 ("What does the speaker compare the street lamp to?",
                  "a " + key("giant with one red eye") + " in its head"),
                 ("Share the speaker's daily schedule.",
                  "at " + key("ten he walks to school") + ", at " + key("four he comes back") + ", and in the evening his mother sends him to bed"))),
        tip("Why 'Vocation':", "the child longs for the freedom he sees in other people's work.")))
    s.append(card(2, "Match the words with their meanings", "109",
        do("\U0001F50D", "Match each word from the poem to its meaning."),
        answers((("Gong", key("a metal disc that makes a loud sound when hit with a hammer")),
                 ("Spade", key("a tool used for gardening")),
                 ("Lane", key("a narrow path")),
                 ("Giant", key("an imaginary man-like creature of great height and strength")),
                 ("Lantern", key("a case that holds a light and can be easily carried")))),
        tip("New words:", "knowing the meaning helps you picture the poem clearly.")))
    s.append(card(3, "Correct the one mistake in each sentence", "109 and 110",
        do("✏️", "Find and fix the single mistake in each sentence."),
        answers((("I has recently read a new book.", key("I have recently read a new book.") + " (given)"),
                 ("The speaker goes for school at ten.", key("The speaker goes to school at ten.")),
                 ("The fox ran fast than the others.", key("The fox ran faster than the others.")),
                 ("Mita was slept when the doorbell rang.", key("Mita was sleeping when the doorbell rang.")),
                 ("The old elephant walked slow to the river.", key("The old elephant walked slowly to the river.")),
                 ("Radhika is tall than Suman.", key("Radhika is taller than Suman.")),
                 ("Sudhanshu ran faster of all the runners.", key("Sudhanshu ran fastest of all the runners.")),
                 ("My mother are cooking. / He go to school everyday. / The birds is flying.",
                  key("My mother is cooking. / He goes to school every day. / The birds are flying.")))),
        tip("Watch for:", "right verb (is/are, goes), and -er/-est for comparing (taller, fastest).")))
    return s


# --------------------------------------------------------------- Chapter 10 --
# Glass Bangles (story)
def ch10():
    s = []
    s.append(card(1, "Answer the following", "123",
        do("\U0001F4FF", "Read 'Glass Bangles' and answer."),
        answers((("How were glass bangles made in Ravi's workshop?",
                  "Ravi and his team " + key("heated glass in a furnace") + ", shaped it into bangles, added colours and designs, then cooled them to perfection"),
                 ("Who was Ananya? How did she help Ravi?",
                  "Ravi's " + key("daughter") + ", who had an eye for design; she added " + key("modern floral and geometric patterns") + " to the traditional bangles and made a special Diwali collection"),
                 ("How did the success of the new bangles help the community?",
                  "more demand meant " + key("more work for local artisans") + " and new jobs in packing and transportation"))),
        tip("Old meets new:", "Ananya blended modern designs with the traditional craft, and both thrived.")))
    s.append(card(2, "Punctuate and rewrite", "124",
        do("✏️", "Add capital letters, full stops, commas and question marks."),
        answers((("the air was filled with the clinking of glass",
                  key("The air was filled with the clinking of glass.")),
                 ("On diwali night the streets of Firozabad were lit with lamps and lights",
                  key("On Diwali night, the streets of Firozabad were lit with lamps and lights.")),
                 ("did ravi like ananya's new designs at first",
                  key("Did Ravi like Ananya's new designs at first?")),
                 ("ravi and ananya made a special collection for diwali",
                  key("Ravi and Ananya made a special collection for Diwali.")),
                 ("did the customers love the new bangles",
                  key("Did the customers love the new bangles?")))),
        tip("Capitals and marks:", "names like Ravi and Diwali take a capital; a question ends with '?'.")))
    s.append(card(3, "Past perfect, laddu steps and famous crafts", "125, 127 and 129",
        do("⏳", "Find the first action, order the laddu steps, and name the craft place."),
        answers((("'The crowd had dispersed when we reached the market.'",
                  "first: " + key("had dispersed") + "; second: reached the market (given)"),
                 ("'Shivangi had finished the portrait when I called her.'",
                  "first: " + key("had finished the portrait") + "; second: I called her"),
                 ("'When you rang the doorbell, I had switched off the TV.'",
                  "first: " + key("had switched off the TV") + "; second: you rang the doorbell"),
                 ("Correct order of the besan-laddu steps", key("5, 2, 1, 4, 3")),
                 ("Madhubani painting / Paithani Saree", key("Bihar (Mithila) / Maharashtra (Paithan)")),
                 ("Blue pottery / Phulkari embroidery", key("Jaipur, Rajasthan / Punjab")))),
        tip("Past perfect:", "the 'had + verb' action is the one that happened first, whatever its place in the sentence.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Papa's Spectacles.pdf",
         title="Papa’s Spectacles", unit="Santoor &middot; Let's Have Fun", build=ch1),
    dict(number=2, file="02 - Gone with the Scooter.pdf",
         title="Gone with the Scooter", unit="Santoor &middot; Let's Have Fun", build=ch2),
    dict(number=3, file="03 - The Rainbow.pdf",
         title="The Rainbow", unit="Santoor &middot; My Colourful World", build=ch3),
    dict(number=4, file="04 - The Wise Parrot.pdf",
         title="The Wise Parrot", unit="Santoor &middot; My Colourful World", build=ch4),
    dict(number=5, file="05 - The Frog.pdf",
         title="The Frog", unit="Santoor &middot; Water", build=ch5),
    dict(number=6, file="06 - What a Tank!.pdf",
         title="What a Tank!", unit="Santoor &middot; Water", build=ch6),
    dict(number=7, file="07 - Gilli Danda.pdf",
         title="Gilli Danda", unit="Santoor &middot; Ups and Downs", build=ch7),
    dict(number=8, file="08 - The Decision of the Panchayat.pdf",
         title="The Decision of the Panchayat", unit="Santoor &middot; Ups and Downs", build=ch8),
    dict(number=9, file="09 - Vocation.pdf",
         title="Vocation", unit="Santoor &middot; Work is Worship", build=ch9),
    dict(number=10, file="10 - Glass Bangles.pdf",
         title="Glass Bangles", unit="Santoor &middot; Work is Worship", build=ch10),
]
