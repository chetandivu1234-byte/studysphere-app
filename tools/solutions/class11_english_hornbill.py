"""Class 11 Hornbill (English): illustrated solution cards.

Hornbill is the NCERT Class 11 core prose-and-poetry reader (NCERT code kehb1).
Every answer here is checked against the official NCERT chapter pages
(kehb101 to kehb106, and the writing-skills units kehb111 to kehb114) that were
downloaded and read. The prose, the poems and the play are NOT reproduced; only
the exercise answers are given, in our own words (at most a short attributed
phrase in quotes). Items that are the reader's own opinion, a discussion, a
reading-aloud, a creative-writing or a poster task are marked as own answers.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# The Portrait of a Lady (Khushwant Singh) + A Photograph (Shirley Toulson)
def ch1():
    s = []
    s.append(card(1, "Understanding the Text", "6",
        answers((("The three phases of the author's relationship with his grandmother before he left to study abroad",
                  "village days — close friends, she took him to the temple school; city days — she "
                  + key("stopped going to school") + " with him and they grew apart; university days — he got his own room and the "
                  + key("common link of friendship was snapped")),
                 ("Three reasons the grandmother was disturbed when he started at the city (English) school",
                  "there was " + key("no teaching about God and the scriptures") + "; he learnt Western science she could not believe (the law of gravity, the earth being round); and "
                  + key("music lessons") + " were given, which to her had unworthy associations"),
                 ("Three ways the grandmother spent her days after the author grew up",
                  "she sat at her " + key("spinning-wheel") + " from sunrise to sunset reciting prayers; she "
                  + key("fed the sparrows") + " in the afternoon; and she told the beads of her rosary"),
                 ("The odd way the grandmother behaved just before she died",
                  "she stopped praying and instead gathered the neighbourhood women, got an old drum and "
                  + key("sang of the home-coming of warriors") + " for hours"),
                 ("How the sparrows showed their sorrow when she died",
                  "thousands sat scattered and " + key("silent") + " around her body, took no notice of the bread crumbs offered, and "
                  + key("flew away quietly") + " when her body was carried off"))),
        tip("A bond that quietly fades and endures:", "the account traces a warm friendship cooling as the boy grows into Western schooling, yet the grieving sparrows show how deeply the old woman was loved.")))
    s.append(card(2, "Working with Words", "7 and 8",
        answers((("Four senses of 'tell' — match them to the uses in the text",
                  "'telling the beads' = " + key("count while reciting") + "; 'tell her English words' = " + key("give information") + "; 'one could never tell' = " + key("be sure") + "; 'told us her end was near' = " + key("make something known")),
                 ("'to take to something' and 'to take ill'",
                  key("to begin to do something as a habit") + " (she took to feeding sparrows); and " + key("to suddenly become ill") + " (she was taken ill)"),
                 ("Words in the box that also mean a manner of walking",
                  key("shuffle, stride, waddle, swagger, trudge") + " and " + key("slog") + " — not haggle, ride or wriggle"))),
        tip("One word, many lives:", "'tell' and 'take' each carry several meanings, and English has a rich set of verbs just for different ways of walking.")))
    s.append(card(3, "Talking about the Text & Thinking about Language", "7",
        answers((("How do we know the grandmother was a religious person?",
                  "she said her morning prayer constantly, read the scriptures at the temple school, kept her "
                  + key("rosary and spinning-wheel prayers") + ", and prayed right up to her death"),
                 ("Was the grandmother strong in character? Give instances.",
                  key("Yes") + " — she was calm and unsentimental at the railway station, firm in her disapproval of the English school, and serene and self-possessed as she chose her own way to die"),
                 ("Which language did the author and his grandmother most likely use together?",
                  own("Give your own answer — most likely their shared mother tongue (for Khushwant Singh, Punjabi), not English.")),
                 ("Have you known someone like the grandmother, and felt such a loss?",
                  own("Write about an elderly person you have loved and lost, and how their loss felt.")))),
        tip("Strength in stillness:", "the grandmother's quiet routines of prayer and her composure in the face of parting and death reveal a deeply strong and self-contained character.")))
    s.append(card(4, "A Photograph — Think it out", "11",
        answers((("What does 'cardboard' denote, and why is the word used?",
                  "the stiff card mount of the old " + key("photograph") + "; the plain word fixes it as a real, fading keepsake that holds the memory"),
                 ("What has the camera captured?",
                  "the poet's mother as a girl of about twelve, paddling at the sea with her two girl "
                  + key("cousins (Betty and Dolly)") + ", all smiling — long before the poet was born"),
                 ("What has not changed over the years? Does this suggest something?",
                  "the " + key("sea") + " — it hints at nature's permanence set against human transience; people pass, the sea remains"),
                 ("What did the mother's laugh at the snapshot indicate?",
                  "a fond, " + key("nostalgic amusement") + " at how they looked and were dressed — a gentle looking-back on a lost girlhood"),
                 ("Meaning of 'Both wry with the laboured ease of loss'",
                  "both the mother's lost holiday and the poet's memory of her laughter are " + key("tinged with sadness") + "; each has learned, with effort, to smile over loss"),
                 ("What does 'this circumstance' refer to?",
                  "the mother's " + key("death") + " — she has now been dead nearly as many years as the girl in the photo had lived"),
                 ("The three phases the three stanzas depict",
                  "the mother's " + key("girlhood by the sea") + "; the grown mother " + key("laughing at the photo") + "; and the present, the poet " + key("silent with grief")))),
        tip("Three kinds of time:", "a girlhood snapshot, a grown woman's laughter and a daughter's silence fold three losses into one short poem, where even 'its silence silences'.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# "We're Not Afraid to Die..." (Gordon Cook and Alan East)
def ch2():
    s = []
    s.append(card(1, "Understanding the Text", "18",
        answers((("Steps the captain took to protect the ship when rough weather began",
                  "he dropped the storm jib and lashed a heavy mooring rope in a loop across the " + key("stern") + " to slow the boat, "
                  + key("double-lashed everything") + ", did the life-raft drill, attached lifelines and put on oilskins and life jackets"),
                 ("Steps he took to check the flooding of water in the ship",
                  "he stretched canvas and fixed " + key("waterproof hatch covers") + " over the gaping holes, kept the crew "
                  + key("pumping non-stop") + ", and connected a spare electric pump under the chartroom floor when the others failed"),
                 ("The mental condition of the voyagers on 4 and 5 January",
                  "on 4 Jan a brief " + key("relief and hope") + " (their first meal in two days) before the storm returned; by 5 Jan they were "
                  + key("desperate") + ", the parents felt the end was near, yet were determined to fight on"),
                 ("A subtitle for each of the three sections of the text",
                  own("Suggest your own, e.g. 'Into the Giant Wave', 'Fighting to Stay Afloat' and 'The Search for the Island'.")))),
        tip("Grace under pressure:", "the captain's calm, step-by-step seamanship — and his children's astonishing courage — carry the family through an ordeal that nearly sinks them.")))
    s.append(card(2, "Working with Words", "18 and 19",
        answers((("The ship terms knot, stern, boom, hatch, anchor in their other, common sense",
                  key("knot") + " a tied loop; " + key("stern") + " strict or severe; " + key("boom") + " a loud sound or sudden growth; " + key("hatch") + " to hatch an egg or a plan; " + key("anchor") + " a news anchor or a steadying support"),
                 ("The three -ship compounds",
                  key("airship") + " a power-driven, lighter-than-air craft; " + key("flagship") + " the ship carrying the fleet's commander (or a firm's leading product); " + key("lightship") + " a moored ship with a warning beacon for others"),
                 ("In which sense is 'take on' used in the third paragraph ('we took on two crewmen')?",
                  "in the sense " + key("to employ or engage somebody") + " (take sb on)"))),
        tip("Words that work at sea and ashore:", "many sailing terms lead a double life in everyday English, and the suffix '-ship' turns a vessel into airship, flagship and lightship.")))
    s.append(card(3, "Talking about the Text", "18",
        answers((("The difference between the adults' and the children's reactions to danger",
                  "the adults felt fear and at times despair, while the children stayed " + key("calm and trusting") + " — 'we aren't afraid of dying if we can all be together'"),
                 ("How does the story suggest optimism helps endure 'the direst stress'?",
                  "the crew's " + key("hope and cheerfulness") + " (Larry and Herb, and the brave children) kept the family fighting instead of giving up, and they survived"),
                 ("What lessons do we learn when face-to-face with death?",
                  own("Discuss your own view — courage, calm, teamwork, and the value of family and hope in a crisis.")),
                 ("Why do people undertake such risky expeditions?",
                  own("Give your own reasons — the love of adventure, the challenge, the wish to test themselves and see the world.")))),
        tip("Together, unafraid:", "the title says it all — the family's togetherness turns even the fear of death into something they can face.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Discovering Tut (A.R. Williams) + The Laburnum Top (Ted Hughes) + The Voice of the Rain (Walt Whitman)
def ch3():
    s = []
    s.append(card(1, "Understanding the Text — Give reasons", "27",
        answers((("Why has King Tut's body been subjected to repeated scrutiny?",
                  "to solve the lingering mysteries of " + key("how he died and how old he was") + ", and because modern archaeology now studies the details of life and death"),
                 ("Why was Howard Carter's investigation resented?",
                  "to reach the gold, his men " + key("cut up the mummy") + " — removing the head and severing joints — which was seen as damaging and disrespectful"),
                 ("Why did Carter have to chisel away the solidified resins?",
                  "the ritual resins had hardened and " + key("cemented Tut to his coffin") + "; even the blazing sun would not loosen them, so chiselling was the only way to raise the remains"),
                 ("Why was Tut's body buried with gilded treasures?",
                  "the royals believed they could " + key("take their riches to the afterlife") + ", and the gold's eternal brilliance was meant to guarantee resurrection"),
                 ("Why did the boy king change his name from Tutankhaten to Tutankhamun?",
                  "to mark his " + key("restoration of the old religion") + " — the worship of Amun — reversing Akhenaten's worship of the Aten"))),
        tip("A king under the scanner:", "3,300 years on, a CT scan lets science question the boy pharaoh gently, where Carter's men once had to cut.")))
    s.append(card(2, "Understanding the Text — List and explain", "27",
        answers((("The deeds that led Ray Johnson to call Akhenaten 'wacky'",
                  "he promoted the " + key("worship of the Aten (sun disk)") + ", changed his own name, moved the capital from Thebes to Akhetaten, and attacked the god Amun — smashing his images and closing his temples"),
                 ("The results of the CT scan",
                  "it made 1,700 cross-section images that built a " + key("3-D virtual body") + " — clear views of the head, neck vertebrae, hand, rib cage and skull — to probe how he died and his age"),
                 ("Advances in technology that have improved forensic analysis",
                  "the " + key("X-ray") + " (1968) and, later, " + key("computed tomography (CT)") + " — a portable scanner that layers hundreds of X-rays into a three-dimensional image"),
                 ("Explain: 'King Tut is one of the first mummies to be scanned — in death, as in life...'",
                  "as a privileged king he " + key("led his people in life") + ", and in death too he goes first — among the first mummies to be CT-scanned, still 'moving regally ahead of his countrymen'"))),
        tip("The saga continues:", "each new tool — X-ray, then CT scan — reopens Tut's story, turning an ancient tomb into a modern laboratory.")))
    s.append(card(3, "The Laburnum Top — Think it out", "31",
        answers((("What do you notice about the beginning and the ending of the poem?",
                  "both show the tree " + key("silent, still and empty") + " — alive only while the goldfinch is there; the poem comes full circle"),
                 ("To what is the bird's movement compared, and on what basis?",
                  "to a " + key("lizard") + " ('sleek as a lizard') — both are quick, sleek, alert and abrupt in their movements"),
                 ("Why is the image of the engine evoked?",
                  "the goldfinch is 'the " + key("engine of her family") + "' — she brings the still tree to sudden, humming life and powers the feeding of her young"),
                 ("What does 'her barred face identity mask' mean?",
                  "the bird's distinctive " + key("facial markings") + " — the bars that identify its species, like a mask"),
                 ("What do you like most about the poem?",
                  own("Give your own answer — perhaps its sounds, its sudden burst of life, or its vivid colour.")))),
        tip("A tree that breathes with a bird:", "the laburnum is lifeless until the goldfinch arrives and, for a moment, makes the whole tree 'tremble and thrill'.")))
    s.append(card(4, "The Voice of the Rain — Think it out", "34",
        answers((("Who do the two voices belong to, and which lines show this?",
                  "the " + key("poet") + " ('said I to the soft-falling shower') and the " + key("rain") + " ('said the voice of the rain')"),
                 ("What does the phrase 'strange to tell' mean?",
                  key("surprisingly") + " or oddly enough — it is strange that the rain could answer at all"),
                 ("The parallel drawn between rain and music",
                  "like the rain, a " + key("song rises from its source") + ", wanders out into the world and, fulfilled, returns with love to where it began — both complete a giving-back cycle"),
                 ("How is the cyclic movement of rain brought out?",
                  "the rain " + key("rises impalpable") + " from land and sea, forms clouds, descends to water the earth and give life, then returns — matching the water cycle you learn in science"),
                 ("Why are the last two lines put within brackets?",
                  "they are the poet's own " + key("aside") + " — a reflection comparing the rain to a song, set apart from the rain's speech"),
                 ("List the pairs of opposites in the poem",
                  key("rise / descend") + ", " + key("day / night") + ", and " + key("reck'd / unreck'd")))),
        tip("The poem of the earth:", "Whitman lets the rain speak, and its endless rise-and-return becomes an image for how a song, too, comes home to its maker.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# The Ailing Planet: the Green Movement's Role (Nani Palkhivala) + Childhood (Markus Natten)
def ch4():
    s = []
    s.append(card(1, "Understanding the Text", "39",
        answers((("Lines in the text that support the title 'The Ailing Planet'",
                  "the earth's 'vital signs reveal a " + key("patient in declining health") + "', and the warning of 'advancing deserts, impoverished landscapes and an ailing environment'"),
                 ("What does the Lusaka zoo notice 'The world's most dangerous animal' signify?",
                  "the cage holds only a " + key("mirror") + " — it tells us that humans themselves are the most dangerous animal, the species that most harms the planet"),
                 ("How are the earth's principal biological systems being depleted?",
                  "the four systems — " + key("fisheries, forests, grasslands and croplands") + " — are used beyond sustainable limits: overfishing, forests cut for firewood (deserts follow), grasslands turned to wasteland and croplands worn out"),
                 ("Why is the growth of world population one of the strongest factors distorting the future?",
                  "it outstrips resources and development; more children bring " + key("more people without work") + ", deepening poverty — 'the choice is between control of population and perpetuation of poverty'"))),
        tip("A planet on a repairing lease:", "the essay warns, in Thatcher's words, that 'no generation has a freehold on this earth' — we hold it only in trust for our children.")))
    s.append(card(2, "Thinking about Language & Working with Words", "39 and 40",
        answers((("Meanings of the Latin phrases prima facie, ad hoc, in camera, ad infinitum",
                  key("prima facie") + " at first sight; " + key("ad hoc") + " for a particular purpose; " + key("in camera") + " in private; " + key("ad infinitum") + " endlessly"),
                 ("Meanings of mutatis mutandis, caveat, tabula rasa",
                  key("mutatis mutandis") + " with the necessary changes made; " + key("caveat") + " a warning or caution; " + key("tabula rasa") + " a blank slate"),
                 ("Connotations of the text's phrases",
                  "'gripped the imagination of' = " + key("strongly seized people's interest") + "; 'dawned upon' = gradually became clear; 'ushered in' = began; 'passed into current coin' = became common usage; 'passport of the future' = a means to a secure future"),
                 ("Use grip, dawn, usher, coin, passport in a literal and a figurative sentence",
                  own("Write your own pairs, e.g. literal 'she had a firm grip on the rail' and figurative 'the film grips the audience'.")))),
        tip("Borrowed words, borrowed earth:", "the essay's Latin tags and vivid phrases carry one plain message — we have borrowed this planet from our children.")))
    s.append(card(3, "Childhood — Think it out", "42",
        answers((("Identify the stanza that talks of individuality, rationalism and hypocrisy",
                  key("individuality") + " — stanza 3 ('my mind was really mine'); " + key("rationalism") + " — stanza 1 (Hell and Heaven not found in Geography); " + key("hypocrisy") + " — stanza 2 (adults 'talked of love' but 'did not act so lovingly')"),
                 ("What, according to the poem, is involved in growing up?",
                  "the " + key("loss of childhood innocence") + " and the gaining of reason, independent thought, and an awareness of adult hypocrisy"),
                 ("What is the poet's feeling towards childhood?",
                  "a sense of " + key("loss and nostalgia") + " — childhood has slipped away to 'some forgotten place, hidden in an infant's face'"),
                 ("Which lines do you think are the most poetic? Why?",
                  own("Choose your own lines and say why they appeal to you — perhaps the closing image of the infant's face.")))),
        tip("Where did it go?", "the poem marks the exact moment reason replaces wonder, and mourns the childhood that quietly disappeared.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# The Adventure (Jayant Narlikar)
def ch5():
    s = []
    s.append(card(1, "Understanding the Text — True or False", "52",
        answers((("The story is an account of real events",
                  key("False") + " — it is science fiction, an imagined experience"),
                 ("The story hinges on a particular historical event",
                  key("True") + " — the Battle of Panipat (1761)"),
                 ("Rajendra Deshpande was a historian",
                  key("False") + " — he is a scientist who explains the experience through physics"),
                 ("The places mentioned in the story are all imaginary",
                  key("False") + " — Pune, Bombay, Panipat and others are real places"),
                 ("The story tries to relate history to science",
                  key("True") + " — it uses the catastrophe theory and quantum physics to explain history"))),
        tip("History meets physics:", "Narlikar, an astrophysicist, spins a tale where a historian slips into a world in which the Marathas won Panipat.")))
    s.append(card(2, "Understanding the Text — Explain the statements", "52",
        answers((("'You neither travelled to the past nor the future. You were in the present experiencing a different world.'",
                  "Gaitonde did not time-travel; he slipped into a " + key("parallel present") + " — another world existing at the same time, but with a different history"),
                 ("'You have passed through a fantastic experience: or more correctly, a catastrophic experience.'",
                  "it was both amazing and explained by " + key("catastrophe theory") + " — a tiny change (the bullet missing Vishwasrao) sent history down a wholly different path"),
                 ("'Gangadharpant could not help comparing the country he knew with what he was witnessing around him.'",
                  "the other India was " + key("never enslaved") + ", self-respecting and strong, unlike the colonised India he knew, so he kept contrasting the two"),
                 ("'The lack of determinism in quantum theory!'",
                  "in quantum physics one cannot predict exactly where a particle will be — only " + key("probabilities") + "; its behaviour is not fixed in advance"),
                 ("'You need some interaction to cause a transition.'",
                  "to jump between worlds a " + key("trigger") + " is needed — perhaps the collision with the truck while Gaitonde was intently thinking of catastrophe theory and Panipat"))),
        tip("A crucial moment, two ways:", "the story's idea is that at a 'catastrophic' juncture all outcomes are real, but an observer lives through only one at a time.")))
    s.append(card(3, "Working with Words & Talking about the Text", "53 and 52",
        answers((("Closest meaning: 'to take issue with' and 'to give vent to'",
                  key("to disagree") + "; and " + key("to express")),
                 ("Closest meaning: 'to stand on one's feet' and 'to be wound up'",
                  key("to be independent") + "; and " + key("to stop operating")),
                 ("Closest meaning: 'to meet one's match'",
                  key("to meet someone who is equally able as oneself")),
                 ("Compare 'The Adventure' with the adventure in 'We're Not Afraid to Die...'",
                  own("Discuss your own view — one is an imagined mental adventure across worlds, the other a real physical ordeal at sea.")),
                 ("Why did Professor Gaitonde decide never to preside over meetings again?",
                  own("Give your own reasons — the hostile, chairless meeting in the other world shook him, and he had lost his taste for the presiding chair.")))),
        tip("The chair he never took:", "shaken by a world that had abolished the presiding chair, the professor quietly gives up the very role that once defined him.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Silk Road (Nick Middleton) + Father to Son (Elizabeth Jennings)
def ch6():
    s = []
    s.append(card(1, "Understanding the Text — Give reasons", "64",
        answers((("Why is the article titled 'Silk Road'?",
                  "the journey follows the ancient " + key("trade routes") + " to Mount Kailash (the old Lhasa-to-Kashmir highway), and recalls things once carried along the Silk Road — Tibetan mastiffs as tribute, and plastic as a modern export"),
                 ("Why were Tibetan mastiffs popular in China's imperial courts?",
                  "they were huge, " + key("fearless and ferocious") + " guard dogs, prized as hunting dogs and brought along the Silk Road as tribute from Tibet"),
                 ("Why was the author's experience at Hor in stark contrast to earlier accounts?",
                  "earlier travellers were moved to " + key("tears by the sanctity") + " of Lake Manasarovar, but the author found Hor a grim, dusty, rubbish-strewn place with no vegetation"),
                 ("Why was the author disappointed with Darchen?",
                  "it was dusty and partly derelict, and worst of all there were " + key("no pilgrims") + " — he had arrived too early in the season to begin the kora"),
                 ("Why did the author think his positive-thinking strategy had worked after all?",
                  "because he finally met " + key("Norbu") + ", a Tibetan scholar who also wanted to do the kora and suggested they team up"))),
        tip("The road to Kailash:", "a bumpy drive over 5,500-metre passes, a brush with altitude sickness and a chance meeting turn a lonely trek into a shared pilgrimage.")))
    s.append(card(2, "Understanding the Text — Comment briefly", "64 and 65",
        answers((("The purpose of the author's journey to Mount Kailash",
                  "to complete the " + key("kora") + " — the ritual circular pilgrimage around the sacred mountain"),
                 ("The author's physical condition in Darchen",
                  "he had a bad cold and " + key("altitude sickness") + " — a blocked nose and heavy chest that let him breathe only sitting up, so he feared sleeping; the Tibetan doctor's medicine cured him"),
                 ("The author's meeting with Norbu",
                  "a lucky, cheerful meeting — Norbu, a Tibetan academic from Beijing, also wanted the kora, so they became '" + key("a team") + " ... two academics who have escaped from the library'"),
                 ("Tsetan's support to the author during the journey",
                  "he drove skilfully over snowbound passes, " + key("spread dirt on the snow") + " to cross safely, took the author to the Darchen medical college and stayed until sure he would live"),
                 ("'As a Buddhist... it would be bad for business.'",
                  "said half in jest — as a Buddhist Tsetan calmly accepts that death does not ultimately matter, yet a client dying would " + key("harm his travel business") + "; it shows his humour and practicality"))),
        tip("A guide's quiet care:", "Tsetan's steady skill and dry Buddhist humour carry the ailing traveller safely to the foot of the mountain.")))
    s.append(card(3, "Thinking about Language & Working with Words", "65 and 66",
        answers((("The kind of English Tsetan uses, and how he picked it up",
                  "simple, " + key("broken but functional") + " English, learned through contact with foreign travellers and tourists he guided"),
                 ("What do 'I told her, through Daniel...' and 'he said finally through Tsetan' indicate?",
                  "the author did not share a language with them, so he needed an " + key("interpreter") + " to communicate"),
                 ("Meanings of kora, drokba, kyang, and the language they belong to",
                  key("kora") + " the pilgrimage circuit of a sacred site; " + key("drokba") + " a Tibetan nomadic herdsman; " + key("kyang") + " the Tibetan wild ass — all " + key("Tibetan") + " words"),
                 ("Explain the adjectives: shaggy monsters, brackish lakes, rickety table, hairpin bend, rudimentary stores",
                  key("shaggy") + " rough, long-haired; " + key("brackish") + " slightly salty; " + key("rickety") + " shaky and unsteady; " + key("hairpin") + " a very sharp U-bend; " + key("rudimentary") + " very basic"),
                 ("Scan the text for other picturesque phrases of scenic beauty",
                  own("Find your own, e.g. clouds 'like long French loaves' glowing pink, or snow-capped mountains 'glinting in the sunshine'.")))),
        tip("Words from the roof of the world:", "the travelogue is rich in Tibetan terms and vivid, uncommon adjectives that paint the stark beauty of the plateau.")))
    s.append(card(4, "Father to Son — Think it out", "69",
        answers((("Is the poem a personal experience or fairly universal?",
                  "though personal and autobiographical, it is " + key("fairly universal") + " — the gap between parents and grown children is a common experience"),
                 ("How is the father's helplessness brought out?",
                  "he lives with his son yet " + key("knows nothing of him") + ", cannot share what the son loves, and can only long for his return — 'we each put out an empty hand'"),
                 ("Phrases and lines that indicate the distance between father and son",
                  "'we speak like " + key("strangers") + "', 'there's no sign / of understanding in the air', 'silence surrounds us', and 'what he loves I cannot share'"),
                 ("Does the poem have a consistent rhyme scheme?",
                  key("No") + " — each six-line stanza loosely echoes a pattern but it is not perfectly regular"))),
        tip("Two empty hands:", "father and son, bound by blood yet divided by silence, each wait for the other to offer something to forgive.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
# Note-making (Writing Skills)
def ch11():
    s = []
    s.append(card(1, "Note-making — The Method", "73 to 75",
        answers((("What is note-making, and why do we do it?",
                  "drawing out the " + key("main points") + " of what we read in short form, because it is hard to remember large chunks of information"),
                 ("The five steps of note-making",
                  "1) " + key("underline") + " the important information; 2) ask and answer questions on the passage; 3) note the main points " + key("without full verb forms") + "; 4) divide and number the points; 5) review so the notes make sense"),
                 ("What should good notes look like?",
                  "short, in note form, written as " + key("phrases not sentences") + "; logically divided and numbered (1, (i), (a), or the decimal system 1.1, 1.1.1); abbreviations and symbols used, with articles and prepositions omitted"),
                 ("How may related ideas and headings be shown?",
                  "two or three related ideas can be " + key("combined into one point") + ", using colons and a long dash to link a heading to its details"))),
        tip("From page to points:", "note-making strips a passage to its bones — short, numbered phrases you can read back and still understand.")))
    s.append(card(2, "Note-making — Worked Example (Coal and Petroleum)", "75 and 76",
        answers((("Title / main idea",
                  "how the sun's " + key("energy is stored") + " in coal and petroleum"),
                 ("When formed",
                  "the bulk laid down about " + key("200 to 600 million years ago") + ", in warm, tropical conditions"),
                 ("How formed — stages",
                  "lush swampy forests and teeming sea life died; much decayed, but a large amount was " + key("covered with mud") + ", preventing full decay"),
                 ("Rock and fuel formation",
                  "layers of sediment hardened into " + key("rock") + "; organic matter sandwiched between, under pressure, became coal and petroleum"),
                 ("Today",
                  "present-day conditions are " + key("unsuitable") + " for forming coal in significant quantities"))),
        tip("Numbered and nominalised:", "the model notes turn verbs into nouns ('storage', 'deposit', 'formation') and number each point — the hallmark of good notes.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
# Summarising (Writing Skills)
def ch12():
    s = []
    s.append(card(1, "Summarising — The Method", "77 to 79",
        answers((("How does a summary differ from notes?",
                  "a summary reports the main points to others in " + key("full sentences") + "; it is less severely shortened than notes, usually about " + key("one-third") + " the length of the original"),
                 ("The steps in summarising",
                  "underline the important ideas; write them with the verbs abridged; leave out " + key("examples, explanations and repetition") + "; then expand the points into full sentences linked with connectors, being precise"),
                 ("A useful habit for a tight summary",
                  "using " + key("one word for many") + " — e.g. 'precocious children' for 'children who show intelligence far beyond their age'"),
                 ("Devices that make a summary shorter",
                  "phrases in " + key("apposition") + " ('a legume', between commas), present participles ('growing'), and dropping 'it is' ('rich in...') to postpone the main verb"))),
        tip("Shorter, but whole:", "a good summary keeps every main idea of the original yet says it in about a third of the words.")))
    s.append(card(2, "Summarising — Worked Example (Green Sahara)", "79 and 80",
        own("A model summary of 'Green Sahara', about one-third of the original. "
            "The Sahara is the world's largest and driest desert, where rain may fall only once a century, yet huge aquifers of ancient 'fossil' water lie beneath it. "
            "Only about 6,000 years ago it was green, as prehistoric rock art of water-loving hippopotamuses shows. This greenness came from the paleo-monsoon: changes in the tilt and wobble of the earth's axis, and in its closest approach to the sun, pushed the African monsoon north and flooded North Africa. "
            "Around 5,000 years ago the monsoon shifted south again; as plants died the soil could no longer hold water, clouds thinned, and a runaway drying set in. By 4,000 years ago the desert had returned. Such past climate change could be as rapid as today's."),
        tip("Write your own:", "use this as a guide, then try your own version — keep every main idea, drop the examples, and aim for about one-third the length.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
# Sub-titling (Writing Skills)
def ch13():
    s = []
    s.append(card(1, "Sub-titling — The Idea", "81",
        answers((("What is the purpose of sub-titling?",
                  "to convey the " + key("main idea of each section") + " of a long piece, so the reader sees the sub-topics at a glance"),
                 ("How does it help the reader?",
                  "it breaks the " + key("monotony") + " of long passages and lets the reader find and follow the different parts easily"),
                 ("How do you add sub-titles to a passage?",
                  "read it, notice where the " + key("sub-topic shifts") + ", and give each part a short heading that captures its theme"))),
        tip("Signposts for the reader:", "a good sub-heading is a tiny, true label — it tells you what the next stretch of writing is about before you read it.")))
    s.append(card(2, "Sub-titling — Worked Example ('A New Deal for Old Cities')", "82 and 83",
        answers((("Section 1 — India's neglected cities, the Surat plague and poor waste management (example given)",
                  key("Urban Decay") + " (the sub-heading already supplied in the article)"),
                 ("Section 2 — millions without latrines or drainage, and water-borne disease",
                  own("Suggest your own, e.g. 'Sanitation and Health' or 'No Toilets, No Safe Water'.")),
                 ("Section 3 — car dependence, neglected public transport and high pedestrian death tolls",
                  own("Suggest your own, e.g. 'Unsafe Streets' or 'A City Built for Cars, Not People'.")),
                 ("Section 4 — Curitiba's low-cost, inclusive urban renewal as a model",
                  own("Suggest your own, e.g. 'The Curitiba Model' or 'A City That Did It Right'.")))),
        tip("Four parts, four labels:", "the article moves from decay, to sanitation, to transport, to a hopeful model — and each shift deserves its own clear heading.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
# Essay-writing (Writing Skills)
def ch14():
    s = []
    s.append(card(1, "Essay-writing — Making a Start", "84 and 85",
        answers((("Most of us find it hard to begin. How can we make a start easier?",
                  "by " + key("brainstorming") + " in a group, or jotting ideas on paper as they occur — the unit draws a circle with the topic (e.g. 'Hobbies') and fills in random points"),
                 ("Once the ideas are jotted down, what do we do next?",
                  "we " + key("select the points and expand each into a sentence") + ", then group the sentences into paragraphs"),
                 ("How do we usually open an essay?",
                  "with a " + key("definition or short description") + " of the topic"),
                 ("What, then, is an essay?",
                  "a " + key("composition on a particular subject made up of more than one paragraph")))),
        tip("From a scribble to a plan:", "the unit's method is simple — get the ideas down any-old-how first, then pick, order and grow them into paragraphs.")))
    s.append(card(2, "Essay-writing — Marks of a Good Essay", "86",
        answers((("Unity",
                  "the essay deals with the " + key("main subject") + ", and all its parts are clearly linked to that subject"),
                 ("Coherence",
                  "there is a " + key("logical sequence of thought") + " — a logical link between ideas, sentences and paragraphs"),
                 ("Relevance",
                  key("unimportant information is left out")),
                 ("Proportion",
                  "more space is given to the " + key("important ideas")))),
        tip("Four tests:", "unity, coherence, relevance and proportion are the yardsticks by which a finished essay is judged.")))
    s.append(card(3, "Essay-writing — A Model Essay ('The Importance of Games')", "86 and 87",
        answers((("How many paragraphs does the model essay use, and how is it planned?",
                  "five paragraphs, each dealing in " + key("sequence with one topic")),
                 ("What does Paragraph 1 do?",
                  "it " + key("introduces the subject") + " and makes a general statement about the importance of games"),
                 ("Paragraphs 2 and 3",
                  "Para 2 explains the " + key("benefits (health) of playing games") + "; Para 3 deals with the " + key("moral benefits") + " — the spirit of sportsmanship"),
                 ("Paragraphs 4 and 5",
                  "Para 4 deals with the " + key("disadvantages and dangers") + "; Para 5 is the " + key("conclusion") + ", summing up the writer's opinion from paragraphs 2, 3 and 4"),
                 ("Now write an essay of your own on one of the topics given",
                  own("Pick a topic (e.g. 'Fascinating facts about water' or 'Success begins in the mind'), brainstorm, plan it in paragraphs, and write it in your own words.")))),
        tip("A shape you can reuse:", "introduce, develop the points one paragraph at a time, weigh the other side, then conclude — the plan behind 'The Importance of Games'.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Portrait of a Lady (with A Photograph).pdf",
         title="The Portrait of a Lady (with A Photograph)",
         unit="Hornbill &middot; A Portrait in Memory", build=ch1),
    dict(number=2, file="02 - We're Not Afraid to Die... if We Can All Be Together.pdf",
         title="We’re Not Afraid to Die... if We Can All Be Together",
         unit="Hornbill &middot; Courage at Sea", build=ch2),
    dict(number=3, file="03 - Discovering Tut - the Saga Continues (with The Laburnum Top, The Voice of the Rain).pdf",
         title="Discovering Tut: the Saga Continues (with The Laburnum Top, The Voice of the Rain)",
         unit="Hornbill &middot; Science and the Past", build=ch3),
    dict(number=4, file="04 - The Ailing Planet - the Green Movement's Role (with Childhood).pdf",
         title="The Ailing Planet: the Green Movement’s Role (with Childhood)",
         unit="Hornbill &middot; Our Ailing Earth", build=ch4),
    dict(number=5, file="05 - The Adventure.pdf",
         title="The Adventure",
         unit="Hornbill &middot; History Meets Physics", build=ch5),
    dict(number=6, file="06 - Silk Road.pdf",
         title="Silk Road",
         unit="Hornbill &middot; A Himalayan Pilgrimage", build=ch6),
    dict(number=11, file="11 - Note-making.pdf",
         title="Note-making",
         unit="Hornbill &middot; Writing Skills", build=ch11),
    dict(number=12, file="12 - Summarising.pdf",
         title="Summarising",
         unit="Hornbill &middot; Writing Skills", build=ch12),
    dict(number=13, file="13 - Sub-titling.pdf",
         title="Sub-titling",
         unit="Hornbill &middot; Writing Skills", build=ch13),
    dict(number=14, file="14 - Essay-writing.pdf",
         title="Essay-writing",
         unit="Hornbill &middot; Writing Skills", build=ch14),
]

SOLUTIONS = CHAPTERS
