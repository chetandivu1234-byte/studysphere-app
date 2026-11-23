"""Class 7 Poorvi (English): illustrated solution cards, chapters 1 to 15.

Same house style as the Class 6 Poorvi module. Every answer is checked against
the official NCERT pages (gepr1 / Poorvi, Reprint 2026-27) that were downloaded
and read. Poems and prose are NOT reproduced; only the exercise answers are
given, in our own words. Items that are the child's own opinion, a discussion,
a drawing or an open writing task are marked as own / "your own answer".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# The Day the River Spoke (prose, Kamala Nair)
def ch1():
    s = []
    s.append(card(1, "Let us think and reflect", "7 and 8",
        do("\U0001F30A", "Read the extracts and answer."),
        answers((("The tone of the River is ____ . (assuring/sympathising)", key("assuring")),
                 ("Phrase showing Jahnavi was a frequent visitor to the spot",
                  key("‘you have been coming here to see me every day’")),
                 ("The exclamation mark in ‘It couldn’t be the river!’ expresses ____ .",
                  key("disbelief") + " (option D)"),
                 ("Three qualities of the River from the box",
                  key("affectionate, thoughtful, kind-hearted")),
                 ("According to the River, there was no difference between girls and boys because …",
                  "little girls " + key("can do as much as little boys") + " — they swim as fast as boys"),
                 ("True/False: The River encourages Jahnavi to have faith in herself.", key("True")),
                 ("‘Slip along’ means she should move ____ .", key("quietly") + " (option C)"),
                 ("What does the repetition of ‘I couldn’t’ tell us?",
                  "that Jahnavi was " + key("very scared and unsure of herself")))),
        tip("A talking river:", "the River is written with a capital letter because it is given human qualities — that is personification.")))
    s.append(card(2, "Sound words from the text", "8 and 9",
        do("\U0001F50A", "Pick the sound word for each meaning."),
        answers((("made a high-pitched piercing sound", key("shrieked")),
                 ("to cause liquid to strike or fall on something", key("splashed")),
                 ("a low continuous background noise", key("murmuring")),
                 ("cry with loud uncontrollable gasps", key("sobbed")),
                 ("to make a soft dry sound, like paper or leaves moving", key("rustle")),
                 ("took a short quick breath through the mouth due to surprise", key("gasped")),
                 ("made a long, high cry, usually because of pain or sadness", key("wailed")))),
        tip("Sound words:", "words like splash, rustle and shriek copy the sound they describe.")))
    s.append(card(3, "Prepositions and adverbs", "11 and 12",
        do("✏️", "Fill in the right preposition or adverb."),
        answers((("On her first day ____ school; stood ____ the gate; hurried ____ the classroom",
                  key("at") + " ; " + key("outside") + " ; " + key("inside")),
                 ("found a seat ____ two classmates; lesson ____ numbers; excited ____ the adventure",
                  key("between") + " ; " + key("about") + " ; " + key("about")),
                 ("The cat jumped ____ the table. (preposition)", key("onto")),
                 ("The children played ____ until dark. (adverb)", key("outside")),
                 ("She quickly ran ____ the park. (preposition)", key("through")),
                 ("The helicopter was hovering ____ . (adverb)", key("above")),
                 ("She drove slowly ____ the sharp curve. (preposition)", key("around")),
                 ("He placed the keys ____ the mat before leaving. (preposition)", key("on")))),
        tip("Preposition or adverb:", "a preposition is followed by a noun (ran up the stairs); an adverb stands alone and tells more about the verb (rang me up).")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Try Again (poem, Eliza Cook)
def ch2():
    s = []
    s.append(card(1, "Summary of the poem", "19",
        do("\U0001F577️", "Fill the blanks to retell the poem."),
        answers((("King Bruce was feeling ____ after failing to do something ____ for his people.",
                  key("low") + " / " + key("great")),
                 ("In a moment of ____ , he watched a spider trying to reach its web.",
                  key("despair")),
                 ("The spider ____ every time it fell; it made nine ____ .",
                  key("mounted") + " / " + key("attempts")),
                 ("The king said the spider had ____ and so would he; he decided to ____ .",
                  key("conquered") + " / " + key("strive")),
                 ("When he ____ this time, he finally succeeded.", key("tried")),
                 ("Rhyme scheme of the poem", key("ABAB")),
                 ("‘Bravo’ is an example of a / an ____ .", key("interjection")),
                 ("The poet uses ‘twas and ‘tis as ____ , mainly for the ____ .",
                  key("contractions") + " / " + key("rhythm")))),
        tip("Never give up:", "the spider climbs again and again until it succeeds, and the king learns to do the same.")))
    s.append(card(2, "Let us think and reflect", "21 and 22",
        do("\U0001F451", "Read the lines and answer."),
        answers((("Phrase showing the physical sign of the king’s feelings",
                  key("‘He flung himself down in low despair’")),
                 ("Why does the poet use ‘low’ before despair?",
                  "to show how " + key("deep and hopeless") + " the king’s sadness was"),
                 ("‘pondered’ means ____ .", key("thought") + " (option B)"),
                 ("‘silken filmy clue’ creates an image of something ____ .",
                  key("very delicate and soft")),
                 ("Two characteristics of the spider in ‘But up the insect went once more’",
                  key("determined and persistent") + " — it never gives up"),
                 ("‘Ah me!’ indicates a sense of ____ .", key("stress") + " (option B)"))),
        tip("Perseverance:", "the spider’s steady effort is a lesson that failures can lead to success.")))
    s.append(card(3, "Opposites, metaphor and simile", "22 and 20",
        do("\U0001F504", "Write opposites, then mark M (metaphor) or S (simile)."),
        answers((("Opposites — up, fast, glad, win, succeed",
                  key("down, slow, sad, lose, fail")),
                 ("He ran as fast as a cheetah. / The world is a stage.", key("S / M")),
                 ("The night was as dark as coal. / He sang like an angel.", key("S / S")),
                 ("Her voice was music to his ears. / The classroom was a zoo.", key("M / M")),
                 ("The baby slept like a log. / Her smile was as bright as the sun.", key("S / S")),
                 ("The lake was a mirror, reflecting the sky.", key("M")))),
        tip("Metaphor vs simile:", "a simile compares using ‘like’ or ‘as’; a metaphor says one thing IS another, with no ‘like’ or ‘as’.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Three Days to See (prose, Helen Keller)
def ch3():
    s = []
    s.append(card(1, "True statements and the three days", "31 and 32",
        do("\U0001F441️", "Tick the true statements and plan the three days."),
        answers((("Which statements are TRUE (1–7)?",
                  key("3, 4, 6 and 7") + " are true"),
                 ("Day 1 — what Helen Keller would do",
                  "see the " + key("people whose kindness made her life worth living") + " (her friends)"),
                 ("Day 2 — what she would do",
                  "greet the " + key("dawn") + ", then visit the " + key("museums") + " to see the history of the world"),
                 ("Day 3 — what she would do",
                  "spend the day in the " + key("city / workaday world") + ", watching people in their daily lives"),
                 ("How is the narrator able to understand a person’s feelings?",
                  "through " + key("touch") + " — she ‘sees’ a face with her fingertips and feels laughter and sorrow"))),
        tip("Use your senses:", "Helen Keller, who was blind, reminds us to use each sense as if we might lose it tomorrow.")))
    s.append(card(2, "Let us think and reflect", "31 to 33",
        do("\U0001F33F", "Read the extracts and answer."),
        answers((("The ‘delicate symmetry of a leaf’ symbolises ____ .",
                  "the " + key("perfect beauty and balance of nature")),
                 ("Two phrases describing the texture of objects",
                  key("‘smooth skin of a silver birch’") + " / " + key("‘rough, shaggy bark of a pine’")),
                 ("‘awakening Nature after her winter’s sleep’ refers to ____ .",
                  "the arrival of " + key("spring") + ", when new buds appear"),
                 ("Tone of the writer in the first extract", key("admiring") + " (option C)"),
                 ("Which word does NOT match ‘thrilling’?", key("knowledge") + " (option C)"),
                 ("Why does the writer call it the ‘sleeping earth’?",
                  "at dawn the world is still and quiet, and the " + key("sun wakes it up")),
                 ("Why does the writer use ‘should’ again and again?",
                  "to describe what she " + key("would like to do") + " if she were given three days of sight"))),
        tip("A wish list of sight:", "Keller imagines seeing friends, nature and busy city life — the simple things we take for granted.")))
    s.append(card(3, "Modal verbs", "34 and 35",
        do("\U0001F5E3️", "Name the function of each modal and fill the blanks."),
        answers((("can / might / must / ought to / would",
                  key("ability") + " / " + key("possibility") + " / " + key("necessity") + " / "
                  + key("moral obligation") + " / " + key("polite request")),
                 ("____ I leave early today? (permission)", key("May")),
                 ("I ____ finish this report by tomorrow. (obligation)", key("must")),
                 ("You ____ consider the pros and cons. (advice)", key("should")),
                 ("It ____ rain later today. (possibility)", key("might")),
                 ("____ you pass the salt, please? (polite request)", key("Could")),
                 ("You ____ apologise for the mistake. (moral obligation)", key("ought to")),
                 ("We ____ go to any nearby park for a picnic. (suggestion)", key("could")))),
        tip("Modals:", "helping verbs like can, may, must and should each add a different shade of meaning to the main verb.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Animals, Birds, and Dr. Dolittle (story, Hugh Lofting)
def ch4():
    s = []
    s.append(card(1, "Let us discuss and order the events", "46 and 50",
        do("\U0001F99C", "Answer and put the story in order."),
        answers((("The Cat’s-food-Man suggests Dolittle be an animal doctor because he ____ .",
                  key("knows more about animals than the local vets")),
                 ("Dolittle reacts to the news about animal language with excitement and ____ .",
                  key("curiosity") + "; he rushes to " + key("write") + " down the bird words"),
                 ("What became a common sight in Puddleby?",
                  key("farm animals wearing glasses") + " (option 2)"),
                 ("Correct order of the events (1–10)",
                  key("3, 6, 4, 1, 10, 5, 8, 2, 7, 9")))),
        tip("Listen to all:", "Dolittle listens to the parrot’s idea and becomes the finest animal doctor in the world.")))
    s.append(card(2, "Let us think and reflect", "51",
        do("\U0001F99C", "Read the extracts and answer."),
        answers((("‘Good Gracious!’ can be replaced by ____ !", key("gosh") + " (option B)"),
                 ("Why had Polynesia never used bird language with the Doctor earlier?",
                  "because he " + key("would not have understood her") + " then"),
                 ("True/False: Polynesia was munching a food item while talking.",
                  key("True") + " (she dusted cracker crumbs off her wing)"),
                 ("How did Doctor Dolittle feel?", key("surprised") + " (option B)"),
                 ("Analogy — digging : flower bed : : ____ : field", key("ploughing")),
                 ("Doctor Dolittle’s attitude in the extract is ____ .", key("understanding") + " (option C)"))),
        tip("Animals ‘talk’ too:", "the horse needed only green spectacles — a good animal doctor listens to what animals cannot say in words.")))
    s.append(card(3, "Compound words and present perfect tense", "52 and 54",
        do("\U0001F517", "Sort the compound words, then use the present perfect."),
        answers((("Hyphenated compounds", key("check-in, well-bred")),
                 ("Open compounds", key("sailor song, plough horse, harvest mice")),
                 ("Closed compounds", key("teatime, windowsill")),
                 ("Dolittle ____ (learn) to talk to all animals; he ____ (treat) many of them.",
                  key("has learnt") + " / " + key("has treated")),
                 ("Polynesia ____ (teach) him bird language; he ____ (write) books.",
                  key("has taught") + " / " + key("has written")),
                 ("Many people ____ (bring) their sick animals; Dolittle ____ (become) famous.",
                  key("have brought") + " / " + key("has become")))),
        tip("Present perfect:", "use has/have + the third form of the verb (has learnt, has become) for an action that still matters now.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# A Funny Man (poem, Natalie Joan)
def ch5():
    s = []
    s.append(card(1, "True statements, meanings and devices", "61",
        do("\U0001F921", "Tick the true lines and answer."),
        answers((("Which statements are TRUE (1–6)?", key("1, 3, 4 and 6") + " are true"),
                 ("a small seedless raisin — C _ R _ _ _ T", key("currant")),
                 ("moved unsteadily — S _ _ G G _ _ _ D", key("staggered")),
                 ("Rhyme scheme of each stanza (lines 2 and 4 rhyme)", key("ABCB")),
                 ("The structure of the poem is in ____ form.", key("dialogue")),
                 ("‘sounding sight’ and ‘hopped home’ are examples of ____ .", key("alliteration")))),
        tip("Nonsense fun:", "the funny man wears a shoe on his head and hats on his feet — the poem is meant to make us laugh.")))
    s.append(card(2, "Let us think and reflect", "62 and 63",
        do("\U0001F339", "Read the lines and answer."),
        answers((("Why does the funny man call the poet ‘Your Highness’?",
                  "to be very " + key("polite") + ", treating her like royalty (in a funny way)"),
                 ("Phrase from the extract showing a polite request", key("‘Allow me to present’")),
                 ("Which option shows a ‘currant bun’?",
                  own("This is a picture question — choose the small round bun with currants from your book.")),
                 ("‘Well!’ expresses surprise because …",
                  "he offered a ‘rose’ but held out a " + key("currant bun") + " to her nose instead"),
                 ("Line telling us the sound was unique",
                  key("‘You never heard in all your life / Such a funny feeling sound’")),
                 ("The last line makes the readers feel ____ .", key("cheerful") + " (option D)"))),
        tip("A happy mood:", "every odd action of the funny man adds to the light, cheerful mood of the poem.")))
    s.append(card(3, "Phrasal verbs with ‘take’", "64 and 65",
        do("✏️", "Match the phrasal verbs and fill the blanks."),
        answers((("take up / take after / take in", key("begin to do") + " / " + key("resemble a family member") + " / " + key("understand")),
                 ("take over / take off", key("assume control") + " / " + key("become popular quickly")),
                 ("New technology is set to ____ old methods.", key("take over")),
                 ("I tried to ____ what the writer meant.", key("take in")),
                 ("Arjun decided to ____ painting as a hobby.", key("take up")),
                 ("The smartphone quickly ____ in the market.", key("took off")),
                 ("Sheela ____ her father; they have the same smile.", key("takes after")),
                 ("Ways of moving, slowest to fastest", key("walk, jog, trot, run, sprint")))),
        tip("Phrasal verbs:", "a verb plus a small word (take up, take after) makes a new meaning you cannot always guess from the parts.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Say the Right Thing (play, G.C. Thornley)
def ch6():
    s = []
    s.append(card(1, "Rectify the false statements", "77",
        do("\U0001F5E3️", "Correct each wrong statement from Scene II."),
        answers((("Mrs. Harding was pleased that Mary knew her children.",
                  "False — Mrs. Harding has " + key("no children") + ", so Mary was mistaken"),
                 ("Mrs. Shaw liked Mrs. Best because she read a lot of newspapers.",
                  "False — Mrs. Shaw liked Mrs. Best as a " + key("nice woman") + "; it was Mr. Best who read the newspapers"),
                 ("Mrs. Harding and Mrs. Shaw agree a blue dress with a red coat is unfashionable.",
                  "False — Mrs. Harding " + key("wears a blue dress with a red coat") + ", and Mrs. Shaw says she likes them"),
                 ("Mary finds the dog outside the window cute.",
                  "False — Mary says it looks " + key("dirty") + " and she dislikes dogs; it turns out to be the Hardings’ dog, Towzer"))),
        tip("Think before you speak:", "Mary keeps saying the wrong thing, hurting her guests without meaning to.")))
    s.append(card(2, "Let us think and reflect", "78 and 79",
        do("\U0001F3E1", "Read the extracts and answer."),
        answers((("Mrs. Shaw’s words ‘One day you’ll have to … talk to the people there’ mean ____ .",
                  key("she wants Mary to develop social skills for the future") + " (option C)"),
                 ("Mrs. Shaw and Mary are discussing how to ____ .", key("have a polite conversation")),
                 ("Why did Mary insist on staying when the guests arrived?",
                  "she was " + key("confident she could talk well") + " and wanted to prove it"),
                 ("Match the traits: Mary / Mrs. Shaw",
                  key("Mary = eager and inexperienced") + " ; " + key("Mrs. Shaw = cautious")),
                 ("Mary could spot Mrs. Cotter because …", "she " + key("met her in the street") + " that afternoon"),
                 ("Mary’s comment about Mrs. Cotter shows she ____ .",
                  key("cannot understand why people need rest or medical help") + " (option B)"),
                 ("How do we know Mary enjoyed good health?",
                  "she says she has " + key("never been to a doctor in her life")),
                 ("True/False: Mary might have unintentionally offended Mrs. Harding.", key("True")))),
        tip("Polite talk:", "the play shows, in a funny way, how important it is to be kind and careful with words.")))
    s.append(card(3, "Suffixes, and say / tell and word pairs", "80 and 81",
        do("\U0001F527", "Split the words, add suffixes, choose the right word."),
        answers((("Root + suffix: gladly, banker, guidance, quietly, walking",
                  key("glad+ly, bank+er, guide+ance, quiet+ly, walk+ing")),
                 ("communicate ____ (effective); choose words ____ (wise); avoid ____ (discuss)",
                  key("effectively, wisely, discussing")),
                 ("be ____ (respect); express ____ (appreciate); always be ____ (response)",
                  key("respectful, appreciation, responsive")),
                 ("I ____ at the photo, but I didn’t ____ anyone familiar.", key("looked / see")),
                 ("I’d better ____ my mother from the station, then ____ her home.", key("fetch / bring")),
                 ("I need to ____ for the exam, so I hope to ____ new concepts.", key("study / learn")),
                 ("I can ____ the music, but I need to ____ to it carefully.", key("hear / listen")),
                 ("I ____ in a small town, but I often ____ with relatives in the city.", key("live / stay")))),
        tip("Say or tell:", "‘tell’ needs a listener (tell me a story); ‘say’ focuses on the words (she said yes).")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# My Brother's Great Invention (story, Anita Rau Badami)
def ch7():
    s = []
    s.append(card(1, "Cause and effect, and the order of events", "94, 95 and 98",
        do("\U0001F514", "Match causes with effects and order the events."),
        answers((("Anand rigged the alarm to work when the door opened softly. Effect?",
                  "Papa, who " + key("opens the door gently") + ", got soaked with water and was angry"),
                 ("Anita kept warning ‘I’m not involved’. Effect?",
                  "she " + key("avoided the blame") + " while Anand faced the trouble alone"),
                 ("They watched the film ‘Back to the Future’. Effect?",
                  "Anand decided to build a " + key("time machine")),
                 ("Papa firmly said NO to trying the machine. Effect?",
                  "they " + key("could not try it that day") + "; next day the parents left for Kharagpur"),
                 ("Order of the night’s events (part II): waking, door, misleading, rescue, scarf",
                  key("4, 1, 5, 3, 2")))),
        tip("A funny mystery:", "the thief Boppa vanishes near the humming time machine — Anand is sure his invention worked!")))
    s.append(card(2, "Let us think and reflect and character traits", "99 and 100",
        do("\U0001F9E0", "Read the extracts and name the traits."),
        answers((("‘… let me put you in the picture’ — Anita wants to ____ the situation.",
                  key("introduce")),
                 ("‘tinkering’ with gadgets means he enjoys ____ gadgets.",
                  key("dismantling and creating") + " (option A)"),
                 ("Which best describes Anand’s personality?", key("creative and experimental") + " (option B)"),
                 ("Anita’s view of Anand vs his own view",
                  "Anita thinks he is a " + key("troublemaker whose inventions fail") + "; Anand thinks he is a " + key("genius")),
                 ("Which action of Anand shows his presence of mind?",
                  key("sending the thief into the time-machine room") + " to buy time"),
                 ("Cause of the strange noises next door", key("Anand’s time machine getting activated") + " (option B)"),
                 ("The atmosphere in the extract is best described as ____ .",
                  key("tense and suspenseful") + " (option c)"),
                 ("Traits of Anand / Anita (with evidence)",
                  "Anand = " + key("curious, confident") + " ; Anita = " + key("responsible, curious, careful")))),
        tip("Imagination:", "the story mixes everyday family life with the fun idea of a working time machine.")))
    s.append(card(3, "Onomatopoeia and idioms", "101 and 103",
        do("\U0001F4A5", "Match the sound words and fill the idioms."),
        answers((("Crash / Humming", key("sudden loud sound of breaking") + " / " + key("a continuous low, soothing sound")),
                 ("Hissed / Hammering, sawing, clattering",
                  key("whispered angrily") + " / " + key("constant and loud construction noises")),
                 ("Shekhar knew he would ____ for breaking the vase.", key("get a shelling")),
                 ("We ____ trying to help the injured dog.", key("fell over ourselves")),
                 ("Faizy distracted Kanchan, ____ for us to get inside.", key("leaving the coast clear")),
                 ("Constant power cuts during meetings can ____ .", key("get on our nerves")),
                 ("A sudden loud noise at night can ____ .", key("frighten me half to death")))),
        tip("Onomatopoeia:", "words like crash, hiss and hum imitate real sounds — idioms, though, mean more than their words say.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# Paper Boats (poem, Rabindranath Tagore)
def ch8():
    s = []
    s.append(card(1, "Summary, theme and tone", "111",
        do("⛵", "Complete the summary and answer."),
        answers((("He floats paper boats down a ____ , writing his name and his ____ .",
                  key("stream") + " / " + key("village")),
                 ("He hopes someone in a ____ land will find them.", key("strange")),
                 ("He loads the boats with ____ flowers, hoping they reach land at ____ .",
                  key("shiuli") + " / " + key("night")),
                 ("He imagines the ____ in the sky race with his boats; at night the boats ____ on.",
                  key("clouds") + " / " + key("float")),
                 ("The fairies of sleep sail with baskets full of ____ .", key("dreams")),
                 ("The theme of the poem", key("innocence, imagination and playfulness") + " (option iv)"),
                 ("True/False: the setting is a natural, outdoor environment.", key("True")),
                 ("Tone / mood of the poem", key("gentle and wishful") + " / " + key("thoughtful")))),
        tip("A child’s dream:", "the boy sends his hopes and dreams out into the world on little paper boats.")))
    s.append(card(2, "Let us think and reflect and symbols", "112 and 113",
        do("\U0001FABA", "Read the lines and match the symbols."),
        answers((("Who is the speaker most likely to be?", key("a child")),
                 ("What can be inferred about the speaker’s feelings at night?",
                  "he feels " + key("peaceful and dreamy") + ", happy that his boats sail on"),
                 ("The ‘fairies of sleep’ are imagined as ____ beings.", key("gentle") + " (option B)"),
                 ("‘lading is their baskets full of dreams’ — the fairies are ____ .",
                  key("carrying his dreams")),
                 ("paper boats symbolise …",
                  "the child’s " + key("innocence, dreams, hopes and messages") + " sent into the world"),
                 ("midnight stars symbolise …",
                  "the " + key("vast universe and the child’s dreams") + " continuing through the night"),
                 ("shiuli flowers symbolise …", key("purity, beauty and the start of a new day")))),
        tip("Imagination and reality:", "real streams, clouds and flowers mix with imagined fairies to make the poem magical.")))
    s.append(card(3, "Opposites and parts of the day", "114",
        do("\U0001F31E", "Write opposites and sort the time words."),
        answers((("Opposites — strange, dawn, launch", key("ordinary, dusk, halt")),
                 ("Opposites — bulging, float, lading", key("shrinking, sink, emptying")),
                 ("Morning words", key("dawn, sunrise, daybreak, sunup, forenoon")),
                 ("Afternoon words", key("noon, noontime, noonday, midday")),
                 ("Evening words", key("twilight, dusk, nightfall, sunset, sundown")),
                 ("Night words", key("midnight, night-time")))),
        tip("Times of day:", "dawn and sunrise are morning; dusk and sunset are evening; midnight is deep in the night.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# North, South, East, West (postcards, C.G. Salamander)
def ch9():
    s = []
    s.append(card(1, "The places Shaana visited", "124 and 125",
        do("\U0001F5FA️", "Match each place with its description."),
        answers((("Thajiwas glacier, Kashmir", key("white and blue glaciers; throwing snowballs")),
                 ("Himachal Pradesh", key("quiet, with mountains and birds chirping at sunrise")),
                 ("Arunachal Pradesh", key("a thick forest and a treehouse; hopes to see red pandas")),
                 ("Gujarat", key("a hot, dry desert with pretty, colourful clothes")),
                 ("The Narmada river", key("river rafting — wild, fast and scary")),
                 ("Chennai / Puducherry", key("learning how to surf")),
                 ("Olaikaadu beach", key("floating and watching fish while her parents dove")))),
        tip("Our diverse land:", "Shaana’s postcards show glaciers, forests, deserts, wetlands, plateaus and seas — all in one country.")))
    s.append(card(2, "Let us think and reflect", "126 and 127",
        do("\U0001F4EE", "Read the extracts and answer."),
        answers((("Why is Amma sad about the frequent flooding in the Sundarbans?",
                  "the rising water is " + key("harming the wetland and its mangroves")),
                 ("Evidence of the speaker’s slight nervousness",
                  key("‘I hope they don’t follow us home’") + " (the crocodiles and snake)"),
                 ("Assertion (missing friends) and Reason (wishes to know their well-being)",
                  key("Both true, and the reason correctly explains the assertion") + " (option A)"),
                 ("‘I never knew such a place existed…’ shows a feeling of ____ .",
                  key("wonder") + " (option D)"),
                 ("Why does the speaker stay awake?",
                  "she " + key("loves looking out of the window") + " at the plateaus and hills"),
                 ("Her change of attitude towards tunnels", key("from fear to comfort") + " (option A)"),
                 ("Her wish to share the plateau tour shows her ____ and value of ____ .",
                  key("sense of connection") + " / " + key("shared experiences")))),
        tip("Climate clues:", "less snow in the glaciers and more flooding in the Sundarbans hint at climate change.")))
    s.append(card(3, "Subject–verb agreement", "130",
        do("⚖️", "Choose the verb that agrees with the subject."),
        answers((("A pair of sunglasses ____ essential. (is/are)", key("is")),
                 ("Either the guide or the tourists ____ to arrive first. (has/have)", key("have")),
                 ("The information on travel expenses ____ useful. (is/are)", key("is")),
                 ("Neither the crew nor the pilot ____ aware of the delay. (was/were)", key("was")),
                 ("The news about the rains ____ people reconsider. (makes/make)", key("makes")),
                 ("A pair of binoculars ____ useful on a safari. (is/are)", key("is")),
                 ("The hill stations in India ____ popular. (remains/remain)", key("remain")),
                 ("Keeping accounts ____ important while travelling. (is/are)", key("is")),
                 ("Either the ticket or the bus passes ____ to be used. (need/needs)", key("needs")),
                 ("Neither the passengers nor the driver ____ aware of the route. (was/were)", key("was")))),
        tip("Or / nor:", "with ‘or’ or ‘nor’ the verb agrees with the subject nearest to it.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
# The Tunnel (story, Ruskin Bond)
def ch10():
    s = []
    s.append(card(1, "Let us discuss", "142, 144 and 150",
        do("\U0001F687", "Answer about Suraj and Sunder Singh."),
        answers((("How did Suraj know the train was close?",
                  "he heard a " + key("sound like distant thunder") + " from the tunnel and the shrill whistle"),
                 ("What did Suraj see inside the tunnel?",
                  "mostly darkness — " + key("damp sticky walls, a bat and a lizard")),
                 ("The watchman’s system: if all is well / if there is danger",
                  "returns to his hut for a nap / walks back and " + key("waves a red flag (day) or his lamp (night)")),
                 ("How did Sunder Singh know the leopard was in the tunnel?",
                  "they heard a " + key("rhythmic sawing sound") + ", like someone cutting a branch"),
                 ("Why could Suraj not shout at first?", key("he was afraid of the leopard") + " (his throat was dry)"),
                 ("What made the leopard disappear?",
                  "Suraj and Sunder Singh " + key("shouted together") + "; unsure of how many humans were there, it fled"),
                 ("How did Suraj know Sunder Singh was at the tunnel?",
                  "he saw the " + key("lamp") + ", though he could not see the watchman"),
                 ("Why did Suraj’s father take him to Delhi?",
                  "to teach him something about his " + key("business")))),
        tip("A quiet hero:", "Sunder Singh saves both the leopard and the train — a true firefly who lights up the darkness.")))
    s.append(card(2, "Let us think and reflect", "149 and 150",
        do("\U0001F405", "Read the extracts and answer."),
        answers((("True/False: Suraj looked back to check if the train was coming.",
                  key("False") + " — he looked back to make sure there was still daylight"),
                 ("Suraj did not stop in the tunnel because ____ .",
                  key("there was nothing to see in the tunnel") + " (option A)"),
                 ("‘Till then, the cutting belonged to the jungle again’ means …",
                  "between trains the tunnel was " + key("quiet and ruled by the animals")),
                 ("Which trait of Suraj is highlighted?", key("curiosity")),
                 ("What was Sunder Singh’s concern?",
                  "that the leopard in the tunnel would be " + key("run over and killed") + " by the train"),
                 ("Why was he sure the leopard would not attack them?",
                  "the leopard " + key("knew him well") + "; they had seen each other many times"),
                 ("Which statements are true?", key("B, C, D and E")),
                 ("Taking his axe shows Sunder Singh was ____ .", key("cautious") + " (option B)"))),
        tip("Friendship:", "a curious boy and a lonely watchman become friends through their shared love of the jungle.")))
    s.append(card(3, "Sound words and ‘would / used to’", "151 and 152",
        do("\U0001F50A", "Match sound words and use would / used to."),
        answers((("creaking / chatter / hissing",
                  key("a long low sound of wood moving") + " / " + key("short high sounds of birds or monkeys") + " / " + key("a long ‘s’ sound")),
                 ("rustle / puffing",
                  key("a soft low dry sound of leaves or paper") + " / " + key("short quick blasts, like wind")),
                 ("The engine reached the station ____ black smoke.", key("puffing")),
                 ("The snake raised its hood and made a ____ noise.", key("hissing")),
                 ("I heard the ____ of the wooden roof in the wind.", key("creaking")),
                 ("He heard a ____ of leaves behind him.", key("rustle")),
                 ("Where we lived we ____ (grow) vegetables and ____ (go) to the lake on Sundays.",
                  key("would grow") + " / " + key("would go")),
                 ("The summer weather ____ (be) nice and winters ____ (be) cold.",
                  key("used to be") + " / " + key("used to be")))),
        tip("Past habits:", "‘would’ and ‘used to’ both show a repeated past action; ‘used to’ also fits a past state (used to be).")))
    return s


# --------------------------------------------------------------- Chapter 11 --
# Travel (poem, Edna St. Vincent Millay)
def ch11():
    s = []
    s.append(card(1, "Stanza ideas, rhyme and meaning", "159 and 160",
        do("\U0001F683", "Match the stanzas and answer."),
        answers((("Stanza 1 main idea",
                  key("She hears the train’s whistle by day, though the track is far")),
                 ("Stanza 2 main idea",
                  key("At night she imagines the train and sees its cinders and hears its engine")),
                 ("Stanza 3 main idea", key("She longs to take any train, no matter where it goes")),
                 ("Rhyme scheme of the poem", key("ABAB")),
                 ("Word that personifies the whistle", key("‘shrieking’")),
                 ("What the train symbolises for the poet", key("adventure and opportunities")))),
        tip("A longing to travel:", "even though no train passes, the speaker dreams of travel day and night.")))
    s.append(card(2, "Let us think and reflect and expressions", "160 and 161",
        do("\U0001F319", "Read the lines and match the expressions."),
        answers((("‘My heart is warm’ refers to a heart that is ____ .", key("full of love") + " (option B)"),
                 ("What does the speaker say about her current friends?",
                  "she has " + key("dear, good friends") + " she could not improve upon"),
                 ("‘better friends I’ll not be knowing’ suggests …",
                  "she " + key("values her friends greatly") + " — they are the best she could have"),
                 ("Tone of the speaker", key("grateful / content")),
                 ("‘cinders red on the sky’ tells us …",
                  "at night the train’s " + key("glowing sparks") + " light up the sky"),
                 ("Significance of the repeated whistle",
                  "it shows her " + key("constant fascination and longing") + " for the train and travel"),
                 ("‘no matter where it’s going’ reveals …",
                  "she loves " + key("travel and adventure for its own sake")),
                 ("Match: miles away / cinders red / heart is warm / day is loud / engine steaming",
                  key("distance of the train / glow of sparks / affection for friends / busy noisy day / fast powerful movement")))),
        tip("Imagination:", "the track is miles away, so the speaker only imagines the train out of her love for travel.")))
    s.append(card(3, "Words for crying and shouting", "161 and 162",
        do("\U0001F5E3️", "Match the sounds and complete the paragraph."),
        answers((("shouting loudly in anger / crying out in fear", key("yelling") + " / " + key("screaming")),
                 ("crying loudly with grief / high-pitched piercing sound", key("wailing") + " / " + key("screeching")),
                 ("calling out loudly and casually / crying softly in a broken voice",
                  key("hollering") + " / " + key("whimpering")),
                 ("crying loudly and uncontrollably", key("bawling")),
                 ("A shopkeeper was ____ to attract customers.", key("hollering")),
                 ("A child was ____ at his friend to wait.", key("yelling")),
                 ("A toddler was ____ after dropping his ice cream, then ____ softly.",
                  key("bawling") + " / " + key("whimpering")),
                 ("Someone’s loud ____ voice added to the noise.", key("screeching")))),
        tip("Many ways to cry:", "wail, whimper and bawl all mean to cry — but each describes a different sound.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
# Conquering the Summit (biography, Arunima Sinha)
def ch12():
    s = []
    s.append(card(1, "Arunima Sinha’s story", "169 and 170",
        do("\U0001F3D4️", "Answer about Arunima Sinha."),
        answers((("Why did Bachendri Pal say Arunima had ‘conquered the Everest within’?",
                  "she had already " + key("beaten her fear and self-doubt") + " by deciding to climb despite losing a leg"),
                 ("How might Arunima have felt after Bachendri Pal’s words?",
                  key("encouraged, confident and motivated")),
                 ("Phrase showing that reaching the summit was tiring", key("‘after 52 exhausting days’")),
                 ("After her success she would most likely say …",
                  key("‘I finally realised my dream’") + " (option iv)"),
                 ("What did she do to fulfil her ambition?",
                  "a basic mountaineering course at " + key("Nehru Institute, Uttarkashi") + ", 18 months of training, and guidance from Bachendri Pal"),
                 ("Why is she a beacon of hope and resilience?",
                  "she lost a leg in a train accident, yet " + key("climbed Everest and the Seven Summits") + ", inspiring millions"))),
        tip("Never give up:", "Arunima’s message — always remember your goal, respect it and work hard — is the heart of this story.")))
    s.append(card(2, "Articles — a, an, the", "172",
        do("\U0001F524", "Add the correct article (x = none)."),
        answers((("We planned (i) ___ adventurous trip to (ii) ___ remote island.",
                  key("an / a")),
                 ("(iii) ___ island was known for its landscapes and (iv) ___ diverse wildlife.",
                  key("The / x")),
                 ("On (v) ___ first day we explored (vi) ___ island’s jungle.", key("the / the")),
                 ("(vii) ___ guide showed us (ix) ___ hidden waterfall through (viii) ___ thick foliage.",
                  key("The / a / the")),
                 ("In (x) ___ evening we gathered around (xi) ___ campfire and enjoyed (xii) ___ meal we cooked.",
                  key("the / a / the")),
                 ("(xiii) ___ experience was unforgettable; we felt (xiv) ___ connection with (xv) ___ nature.",
                  key("The / a / x")),
                 ("Correct the errors: a hour / an uniform / a second highest / A Ganga / by a brave / A North Star",
                  key("an hour, a uniform, the second highest, The Ganga, by the brave, The North Star")))),
        tip("A or an:", "use ‘an’ before a vowel sound (an hour) and ‘a’ before a consonant sound (a uniform).")))
    s.append(card(3, "Phrase meanings and word forms", "170 and 171",
        do("\U0001F4AA", "Match meanings and complete the word-form table."),
        answers((("exhausting days / heartfelt attempts",
                  key("tiring, demanding periods of time") + " / " + key("genuine, sincere efforts")),
                 ("life-altering event / mental fortitude",
                  key("an event that changes a person’s life") + " / " + key("strength of mind")),
                 ("beacon of hope", key("a source of inspiration or encouragement")),
                 ("relief — adjective / verb / adverb", key("relieved / relieve / relievedly")),
                 ("inspiration — adjective / verb", key("inspiring / inspire")),
                 ("resistance — adjective / verb", key("resistant / resist")),
                 ("success — adjective / verb", key("successful / succeed")))),
        tip("Word families:", "one idea gives many words — success (noun), successful (adjective), succeed (verb).")))
    return s


# --------------------------------------------------------------- Chapter 13 --
# A Homage to Our Brave Soldiers (letters)
def ch13():
    s = []
    s.append(card(1, "The National War Memorial and its heroes", "181 to 188",
        do("\U0001F1EE\U0001F1F3", "Facts about the memorial and the war heroes."),
        answers((("Where is the National War Memorial and how big is it?",
                  "in " + key("New Delhi, near India Gate") + ", spread over " + key("40 acres")),
                 ("When was it built, and by whom was it inaugurated?",
                  "built from April 2018 and inaugurated in " + key("February 2019") + " by the Prime Minister"),
                 ("How many tablets and names does it hold?",
                  key("29,000 tablets") + " with more than " + key("26,000 names") + " of fallen soldiers"),
                 ("Major Somnath Sharma", "the " + key("first Param Vir Chakra") + " (Battle of Badgam, 1947), awarded posthumously"),
                 ("Lance Naik Albert Ekka", key("Param Vir Chakra") + " for the 1971 war (Battle of Gangasagar), posthumously"),
                 ("Major Padmapani Acharya", key("Maha Vir Chakra") + " for the 1999 Kargil War, posthumously"),
                 ("India’s highest wartime gallantry award", key("the Param Vir Chakra (PVC)")))),
        tip("Lest we forget:", "the memorial keeps alive the names of soldiers who gave their lives for the country since 1947.")))
    s.append(card(2, "The four Chakras and the Amar Jawan Jyoti", "184 and 185",
        do("\U0001F525", "Name each circle and the eternal flame."),
        answers((("Amar Chakra — the innermost circle",
                  "the ‘" + key("Circle of Immortality") + "’, with the obelisk and eternal flame"),
                 ("Veerta Chakra", "the ‘" + key("Circle of Bravery") + "’, with six bronze murals of battle actions"),
                 ("Tyag Chakra", "the ‘" + key("Circle of Sacrifice") + "’, with granite tablets naming each fallen hero in golden letters"),
                 ("Raksha Chakra — the outermost circle",
                  "the ‘" + key("Circle of Protection") + "’, a row of trees, each one a soldier"),
                 ("What is the Amar Jawan Jyoti?",
                  "an " + key("eternal flame") + " kept burning day and night to honour the soldiers’ sacrifice"))),
        tip("Eternal flame:", "the never-dying flame stands for the immortal spirit of the fallen soldiers.")))
    s.append(card(3, "Prefixes and subordinating conjunctions", "194 to 196",
        do("\U0001F527", "Make words with prefixes and join the clauses."),
        answers((("Soldiers (i) extraordinary training; they (ii) ___ explosives and handle (iii) ___ equipment.",
                  key("deactivate") + " / " + key("malfunctioning")),
                 ("They stand against (iv) ___ elements with (v) ___ bravery.",
                  key("antisocial") + " / " + key("undaunted")),
                 ("(vi) ___ members inspire recruits and (vii) ___ the essence of commitment.",
                  key("Ex-service") + " / " + key("redefine")),
                 ("Wasi burst into tears ____ he heard the good news.", key("when")),
                 ("____ Himani was very nervous, she gave a great presentation.", key("Though")),
                 ("This is the place ____ I was born.", key("where")),
                 ("The students did very well ____ they studied diligently.", key("because")),
                 ("____ you water the plants, they will die.", key("Unless")))),
        tip("Prefixes:", "a prefix like dis-, in-, im- or un- added to the front of a word changes its meaning (mortal → immortal).")))
    return s


# --------------------------------------------------------------- Chapter 14 --
# My Dear Soldiers (poem, A.P.J. Abdul Kalam)
def ch14():
    s = []
    s.append(card(1, "Summary, theme and tone", "201",
        do("\U0001FAB6", "Complete the summary and answer."),
        answers((("The poem is a tribute to the soldiers of the ____ who defend the ____ of the country.",
                  key("land") + " / " + key("borders")),
                 ("They stay alert whether it is windy, snowy or ____ hot.", key("scorching")),
                 ("They walk the ____ stretches of land like yogis.", key("lonely")),
                 ("Their duty takes them to mountains, valleys, ____ and marshes.", key("deserts")),
                 ("They give a major part of their ____ to protect the nation.", key("youth")),
                 ("The wind chimes show respect to the soldiers’ ____ .", key("feat")),
                 ("The theme of the poem", key("patriotism and sacrifice") + " (option i)"),
                 ("The tone of the poem",
                  key("admiring, respectful, grateful and prayerful") + " (option D)"))),
        tip("A salute:", "Dr. Kalam thanks the soldiers who guard land, sea and sky while we sleep safely.")))
    s.append(card(2, "Let us think and reflect", "202",
        do("\U0001FA96", "Read the extract and answer."),
        answers((("A set of opposite words from the extract", key("asleep / awake")),
                 ("‘still hold on to your deed’ shows the soldier’s attitude of ____ .",
                  key("dedication and devotion to duty")),
                 ("True/False: the soldiers walk across deserted stretches of land.",
                  key("True") + " (‘Treading the lonely expanses’)"),
                 ("Evidence that soldiers face harsh weather",
                  key("‘Windy season or snowy days / Or scorching sun’s sweltering rays’")),
                 ("Which quality of the soldiers is highlighted?", key("dedication") + " (option iv)"),
                 ("Who is the speaker of the poem?",
                  "the " + key("poet / a grateful citizen") + "; we know from ‘my land’ and ‘we pray for you’"))),
        tip("Imagery:", "windy, snowy and scorching days paint a clear picture of how hard the soldiers’ life is.")))
    s.append(card(3, "Terrains and collocations", "202 and 203",
        do("\U0001F3DE️", "Pick the land terrains and the right collocations."),
        answers((("Terrains (land features) from the box",
                  key("ghats, plateau, delta, peninsula, mountains") + " (river and bay are water bodies)"),
                 ("The hikers reached the ____ of the mountain. (summit/peak)", key("summit")),
                 ("The ____ landscape of the desert had no water. (empty/barren)", key("barren")),
                 ("In the rainforest, the ____ forest shelters wildlife. (heavy/dense)", key("dense")),
                 ("Chitra is a very ____ person who enjoys climbing. (heroic/adventurous)", key("adventurous")),
                 ("I’ll try to get back in time, but I’m not ____ any promises. (doing/making)", key("making")))),
        tip("Collocations:", "some words just go together — we say ‘dense forest’ and ‘make a promise’, not ‘heavy forest’.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
# Rani Abbakka (graphic story / comic)
def ch15():
    s = []
    s.append(card(1, "Word meanings", "213",
        do("\U0001F5E1️", "Match each word with its meaning."),
        answers((("vassal / coronation",
                  key("a state controlled by a stronger country that pays tribute") + " / " + key("a ceremony that makes a king or queen")),
                 ("successor / rash",
                  key("a person who succeeds another") + " / " + key("acting without thinking of the consequences")),
                 ("sovereign country / league",
                  key("a country with its own complete authority") + " / " + key("an association or partnership")),
                 ("wrath / seize", key("extreme anger") + " / " + key("to take hold suddenly or forcibly")),
                 ("resolve / raged", key("determination") + " / " + key("happened in a violent way")),
                 ("decisive / apprehended", key("able to make decisions effectively") + " / " + key("captured")),
                 ("dauntless / avenge", key("fearless") + " / " + key("to take revenge for")))),
        tip("A warrior queen:", "Rani Abbakka of Ullal fought the Portuguese to keep her kingdom free.")))
    s.append(card(2, "Let us think and reflect", "213 to 215",
        do("\U0001F451", "Read the extract and answer."),
        answers((("What does ‘tribute’ mean here?",
                  "a " + key("payment a weaker state makes to a more powerful ruler")),
                 ("Rani Abbakka says ‘We are a sovereign country’ because …",
                  "Ullal was an " + key("independent kingdom") + " that took no orders from Portugal"),
                 ("True/False: the Portuguese envoy threatened Rani Abbakka.",
                  key("True") + " (‘you will regret your stand’)"),
                 ("‘she defied the Portuguese’ — replace ‘defied’ with ____ .", key("disobeyed")),
                 ("Qualities of Rani Abbakka in this extract",
                  key("bold, capable and determined") + " (option C)"),
                 ("How did she build her strength against the Portuguese?",
                  "she allied with the " + key("Zamorin of Kozhikode") + ", built merchant ships and traded with Arabia"))),
        tip("Courage:", "Rani Abbakka’s brave stand inspired other rulers to rise against foreign power.")))
    s.append(card(3, "‘ie / ei’ spelling and reported speech", "215 and 220",
        do("✏️", "Fill ie or ei, then change to indirect speech."),
        answers((("c__ling / bel__ve / th__f / ach__ve / perc__ve",
                  key("ceiling, believe, thief, achieve, perceive")),
                 ("prot__n / soc__ty / sh__ld / w__ght / fr__nd",
                  key("protein, society, shield, weight, friend")),
                 ("‘Women of valour have made significant contributions.’ (teacher)",
                  "The teacher remarked that women of valour " + key("had made") + " significant contributions."),
                 ("‘I enjoy reading historical novels,’ said Smitha.",
                  "Smitha shared that she " + key("enjoyed") + " reading historical novels."),
                 ("‘Our team won the championship last year,’ said the captain.",
                  "The captain told the coach that their team " + key("had won") + " the championship the " + key("previous year") + "."),
                 ("‘Please turn off the lights when you leave.’ (class teacher)",
                  "The class teacher " + key("requested them to turn off") + " the lights when they left."),
                 ("‘Finish the work before dinner,’ said mother to Ravi.",
                  "Mother " + key("advised Ravi to finish") + " the work before dinner."))),
        tip("i before e:", "‘i’ before ‘e’ except after ‘c’ (believe, receive) — with a few exceptions like weight and protein.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Day the River Spoke.pdf",
         title="The Day the River Spoke", unit="Poorvi &middot; Learning Together", build=ch1),
    dict(number=2, file="02 - Try Again.pdf",
         title="Try Again", unit="Poorvi &middot; Learning Together", build=ch2),
    dict(number=3, file="03 - Three Days to See.pdf",
         title="Three Days to See", unit="Poorvi &middot; Learning Together", build=ch3),
    dict(number=4, file="04 - Animals, Birds, and Dr. Dolittle.pdf",
         title="Animals, Birds, and Dr. Dolittle", unit="Poorvi &middot; Wit and Humour", build=ch4),
    dict(number=5, file="05 - A Funny Man.pdf",
         title="A Funny Man", unit="Poorvi &middot; Wit and Humour", build=ch5),
    dict(number=6, file="06 - Say the Right Thing.pdf",
         title="Say the Right Thing", unit="Poorvi &middot; Wit and Humour", build=ch6),
    dict(number=7, file="07 - My Brother's Great Invention.pdf",
         title="My Brother's Great Invention", unit="Poorvi &middot; Dreams and Discoveries", build=ch7),
    dict(number=8, file="08 - Paper Boats.pdf",
         title="Paper Boats", unit="Poorvi &middot; Dreams and Discoveries", build=ch8),
    dict(number=9, file="09 - North, South, East, West.pdf",
         title="North, South, East, West", unit="Poorvi &middot; Dreams and Discoveries", build=ch9),
    dict(number=10, file="10 - The Tunnel.pdf",
         title="The Tunnel", unit="Poorvi &middot; Travel and Adventure", build=ch10),
    dict(number=11, file="11 - Travel.pdf",
         title="Travel", unit="Poorvi &middot; Travel and Adventure", build=ch11),
    dict(number=12, file="12 - Conquering the Summit.pdf",
         title="Conquering the Summit", unit="Poorvi &middot; Travel and Adventure", build=ch12),
    dict(number=13, file="13 - A Homage to Our Brave Soldiers.pdf",
         title="A Homage to Our Brave Soldiers", unit="Poorvi &middot; Bravehearts", build=ch13),
    dict(number=14, file="14 - My Dear Soldiers.pdf",
         title="My Dear Soldiers", unit="Poorvi &middot; Bravehearts", build=ch14),
    dict(number=15, file="15 - Rani Abbakka.pdf",
         title="Rani Abbakka", unit="Poorvi &middot; Bravehearts", build=ch15),
]
