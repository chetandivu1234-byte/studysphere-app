"""Class 10 First Flight (English): illustrated solution cards, chapters 1 to 9.

First Flight is the NCERT Class 10 prose-and-poetry reader (NCERT code jeff1).
Every answer here is checked against the official NCERT chapter pages
(jeff101 to jeff109) that were downloaded and read. The prose, the plays and
the poems are NOT reproduced; only the exercise answers are given, in our own
words (at most a short attributed phrase in quotes). Items that are the child's
own opinion, a discussion, a reading-aloud, a listening task or an open writing
task are marked as own / "your own answer".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# A Letter to God (prose, G.L. Fuentes) + Dust of Snow, Fire and Ice (Robert Frost)
def ch1():
    s = []
    s.append(card(1, "Oral Comprehension", "5 to 7",
        do("\U0001F33D", "The story of Lencho and his letter."),
        answers((("What did Lencho hope for?",
                  "a good " + key("downpour of rain") + " for his ripe field of corn, so as to have a good harvest"),
                 ("Why did Lencho say the raindrops were like 'new coins'?",
                  "the rain promised a fine crop, so to him the big drops were like " + key("ten-cent coins") + " and the small ones like fives"),
                 ("How did the rain change? What happened to Lencho's fields?",
                  "a strong wind brought a " + key("hailstorm") + " that fell for an hour; the corn was " + key("totally destroyed") + ", not a leaf left"),
                 ("What were Lencho's feelings when the hail stopped?",
                  "deep " + key("sadness and despair") + " — he felt that even a plague of locusts would have spared more"),
                 ("Who or what did Lencho have faith in? What did he do?",
                  "faith in " + key("God") + "; he wrote a letter to God asking for " + key("a hundred pesos") + " to sow again"),
                 ("Who read the letter?",
                  "a " + key("post-office employee") + " (the postman), who showed it to the " + key("postmaster")),
                 ("What did the postmaster do then?",
                  "to keep Lencho's faith alive he collected money from staff, friends and his own salary and sent " + key("a little over half (70 pesos)") + ", signed 'God'"),
                 ("Was Lencho surprised to find a letter with money in it?",
                  key("No") + " — such was his confidence in God that he showed not the slightest surprise"),
                 ("What made him angry?",
                  "on counting he found only " + key("seventy pesos") + "; sure God could not err, he blamed the post-office staff for the rest"))),
        tip("A simple, unshaken faith:", "Lencho's trust in God never wavers — the gentle irony is that he never guesses the money came from the kind people around him.")))
    s.append(card(2, "Thinking about the Text", "7 and 8",
        do("✉️", "Faith, irony and conflict."),
        answers((("Who does Lencho have complete faith in? How do we know?",
                  key("God") + " — he writes to God, is unsurprised by the money, and never doubts a reply will come"),
                 ("Why does the postmaster send money to Lencho, and sign it 'God'?",
                  "so as " + key("not to shake Lencho's faith") + "; he signs 'God' so Lencho believes God answered him"),
                 ("Did Lencho try to find out who sent the money? Why/Why not?",
                  key("No") + " — he was certain it had come straight from God, so there was nothing to find out"),
                 ("Who does Lencho think took the rest? What is the irony?",
                  "the " + key("post-office employees") + "; the irony is that the very people who kindly helped him are the ones he calls 'a bunch of crooks'"),
                 ("What kind of person is Lencho? (choose from the box)",
                  key("unquestioning and naive") + " — simple, hard-working and firm in blind faith"),
                 ("The two kinds of conflict in the story",
                  "human vs " + key("nature") + " (the hailstorm ruining the crop) and human vs " + key("human") + " (his distrust of the honest postmen)"))),
        tip("Two quiet battles:", "the story sets a man's struggle with a cruel nature beside his unjust suspicion of the good people who help him.")))
    s.append(card(3, "Language, and the Two Frost Poems", "8 to 15",
        do("\U0001F300", "Storm names, and the poems Dust of Snow and Fire and Ice."),
        answers((("Storm names: winds moving in a circle / an extremely strong wind",
                  key("cyclone") + " / " + key("gale")),
                 ("A violent tropical storm, very strong winds / centre a funnel-shaped cloud",
                  key("typhoon") + " / " + key("tornado")),
                 ("Very strong winds, esp. the western Atlantic / a fast spinning, damaging wind",
                  key("hurricane") + " / " + key("whirlwind")),
                 ("Dust of Snow: what is a 'dust of snow', and what changed the poet's mood?",
                  "the fine " + key("snow a crow shook down") + " from a hemlock tree; it lifted his gloom and saved part of a day he had regretted"),
                 ("How does Frost present nature through the 'crow' and 'hemlock'?",
                  "both usually stand for " + key("sorrow and gloom") + ", yet here even they bring a moment of joy — nature can quietly heal"),
                 ("Fire and Ice: what do 'fire' and 'ice' stand for?",
                  key("fire = desire, greed, lust") + "; " + key("ice = hatred, cruelty, coldness and indifference")),
                 ("The rhyme scheme of Fire and Ice",
                  key("ABAABCBCB")))),
        tip("Small thing, large meaning:", "Frost takes the tiniest moment — snow off a crow, a choice between fire and ice — and makes it carry a thought about mood, desire and hate.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Nelson Mandela: Long Walk to Freedom (autobiography) + A Tiger in the Zoo (Leslie Norris)
def ch2():
    s = []
    s.append(card(1, "Oral Comprehension", "18 to 24",
        do("\U0001F54A️", "The inauguration, and Mandela's thoughts on freedom."),
        answers((("Where did the ceremonies take place? A sandstone building in India?",
                  "the " + key("Union Buildings amphitheatre, Pretoria") + "; in India, e.g. the Rashtrapati Bhavan or Red Fort (your own example)"),
                 ("How is 10 May an 'autumn day' in South Africa?",
                  "South Africa is in the " + key("Southern Hemisphere") + ", where May falls in autumn, not spring"),
                 ("What are the 'extraordinary human disaster' and the 'glorious human achievement'?",
                  "the disaster is " + key("apartheid") + "; the achievement is the first " + key("democratic, non-racial government")),
                 ("What does Mandela thank the international leaders for?",
                  "for coming to share a " + key("common victory for justice, peace and human dignity")),
                 ("What ideals does he set out for the future?",
                  "to free all people from " + key("poverty, deprivation, suffering and discrimination") + " — never again oppression"),
                 ("What do the military generals do, and how has their attitude changed?",
                  "they salute Mandela and pledge loyalty; " + key("years earlier they would have arrested him") + ", not saluted"),
                 ("Why were two national anthems sung?",
                  "to mark " + key("reconciliation") + " — whites sang the new anthem, blacks the old one, each honouring the other"),
                 ("The systems of government: first decade vs final decade of the 20th century",
                  "first: a built-up system of " + key("racial domination") + " (among the harshest ever); final: it was " + key("overturned") + ", recognising all peoples' rights"),
                 ("What does courage mean to Mandela?",
                  "not the " + key("absence of fear") + " but the triumph over it — the brave man conquers his fear"),
                 ("Which does he think is natural, to love or to hate?",
                  key("to love") + " — love comes more naturally to the human heart than its opposite"))),
        tip("A rainbow nation:", "Mandela reads the day as the end of apartheid and the birth of a free South Africa built on the sacrifices of countless patriots.")))
    s.append(card(2, "Thinking about the Text, and Idioms", "24 to 26",
        do("⛓️", "Freedom, oppression and balanced phrases."),
        answers((("Why did so many world leaders attend? The triumph of what?",
                  "to witness the end of apartheid — the triumph of " + key("freedom, justice and democracy") + " over racism"),
                 ("What does 'the sum of all those African patriots' mean?",
                  "his achievement rests on the " + key("sacrifices of thousands before him") + "; he stands for them all"),
                 ("Do 'depths of oppression' create 'heights of character'?",
                  key("Yes") + " — brutal oppression produced leaders like Tambo, Sisulu and Luthuli (add your own examples)"),
                 ("How did Mandela's understanding of freedom change?",
                  "from wanting freedom " + key("only for himself") + " to the greater hunger for the " + key("freedom of all his people")),
                 ("How did his 'hunger for freedom' change his life?",
                  "it turned a frightened young man " + key("bold") + ", a law-abiding attorney into a 'criminal', a family man into one without a home"),
                 ("Idioms: 'not unmindful of the fact' / 'pushed to our limits'",
                  key("was aware of the fact") + " / " + key("felt we could not bear the suffering any longer")),
                 ("'to reassure me and keep me going' / 'earning my keep'",
                  key("help me live in hope in a hard time") + " / " + key("keeping what I earned")),
                 ("'the Oliver Tambos, the Walter Sisulus…' means",
                  key("many other men of their type") + ", whose names may be less well known (option b)"))),
        tip("Freedom is indivisible:", "Mandela argues the oppressor is no freer than the oppressed — both are robbed of their humanity until all are free.")))
    s.append(card(3, "A Tiger in the Zoo", "29 and 30",
        do("\U0001F405", "The caged tiger and the free one."),
        answers((("Which stanzas speak of the zoo, and which of the jungle?",
                  "zoo: stanzas " + key("1, 4 and 5") + "; jungle: stanzas " + key("2 and 3")),
                 ("Movements of the tiger in the cage vs in the wild",
                  "cage: " + key("stalks a few steps, ignores visitors") + "; wild: " + key("lurks, slides, snarls, bares his fangs, terrorises")),
                 ("Words describing the two places",
                  "cage: " + key("concrete cell, behind bars") + "; wild: " + key("shadow, long grass, water hole, jungle's edge")),
                 ("The effect of the repeated words ('quiet… quiet', 'brilliant… brilliant')",
                  "it stresses the " + key("contrast and the tiger's suppressed rage") + " — his brilliant eyes long for the brilliant stars of freedom"),
                 ("Are zoos necessary?",
                  own("Give your own view — zoos may protect some species and teach the public, but a wild animal loses its freedom.")))),
        tip("Caged power:", "the poem pities a creature of the wild reduced to a few steps of concrete — its strength locked behind bars, its eyes fixed on distant stars.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Two Stories about Flying + How to Tell Wild Animals (Carolyn Wells), The Ball Poem (John Berryman)
def ch3():
    s = []
    s.append(card(1, "His First Flight, and The Black Aeroplane", "36 and 40",
        do("\U0001F426", "Two stories about overcoming fear in the air."),
        answers((("Why was the young seagull afraid to fly?",
                  "he feared his " + key("wings would not support him") + " over the great expanse of sea far below"),
                 ("'The sight of the food maddened him.' What made the seagull finally fly?",
                  key("hunger") + " — diving for the fish his mother held just out of reach, he fell into space and his wings spread"),
                 ("Why did the parents threaten and cajole him to fly?",
                  "to make him " + key("overcome his fear") + " — flight is natural and necessary, and they had taught the others"),
                 ("'I'll take the risk.' What is the risk, and why does the narrator take it?",
                  "flying " + key("straight into the storm clouds") + " with little fuel; he badly wanted to get home for his holiday and breakfast"),
                 ("Describe the narrator's experience inside the storm",
                  "all went black; the " + key("compass and radio died") + ", the plane twisted — he was lost until a black aeroplane guided him out"),
                 ("Why 'not sorry to walk away from the old Dakota'?",
                  "he had been " + key("terrified in the storm") + " and was deeply relieved to be safe on the ground"),
                 ("Why did the woman in the control centre look at him strangely?",
                  "no other plane had flown that night — only " + key("his own showed on the radar")),
                 ("Who do you think helped the narrator?",
                  own("Give your own view — perhaps his own skill and courage, or a mysterious helper. Discuss and give reasons.")))),
        tip("A first flight, twice:", "a seagull and a pilot each master their fear — the bird by hunger, the pilot with a strange guide he can never explain or thank.")))
    s.append(card(2, "How to Tell Wild Animals", "45",
        do("\U0001F981", "A funny poem about spotting wild beasts."),
        answers((("Does 'dyin' really rhyme with 'lion'? How can you make it rhyme?",
                  "not normally; you can say 'lion' as " + key("'ly-in'") + " so the two rhyme, for comic effect"),
                 ("How, and when, can you identify the lion and the tiger?",
                  "by the Asian Lion's " + key("roar as it kills you") + ", and the Bengal Tiger by black stripes on yellow — only at the deadly moment (the joke)"),
                 ("Are 'lept' and 'lep' spelt correctly? Why does the poet use them so?",
                  key("No") + " — he spells them so for the rhyme and the humour (with 'leopard' and 'peppered')"),
                 ("How would you write 'A novice might nonplus' correctly? Why is the poet's line better?",
                  key("'A novice might be nonplussed'") + "; the poet's short version keeps the rhythm and the fun"))),
        tip("Deadly advice:", "the humour is that every 'rule' asks you to identify the beast only while it is attacking you — pure, playful nonsense.")))
    s.append(card(3, "The Ball Poem", "47",
        do("\U0001F3D0", "A boy, a lost ball and a first lesson in loss."),
        answers((("Why does the poet not intrude, or offer money for a new ball?",
                  "the boy must " + key("learn to cope with loss himself") + "; money cannot replace what the ball meant to him"),
                 ("Had the boy had the ball a long time? Is it linked to memories?",
                  key("Yes") + " — 'all his young days' suggests long days of play are bound up with that ball"),
                 ("What does 'in the world of possessions' mean?",
                  "a world where we " + key("own and value things") + ", and must learn that possessions can be lost"),
                 ("What is the boy learning from the loss?",
                  "the " + key("nature of loss") + " — how to accept losing what he loves, and 'how to stand up' again"),
                 ("Have you ever lost something you loved?",
                  own("Write how you felt and how you got over the loss — your own experience.")))),
        tip("Learning to let go:", "the small loss of a ball teaches a large truth — things will be lost all our lives, and we must learn to stand up and go on.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# From the Diary of Anne Frank + Amanda! (Robin Klein)
def ch4():
    s = []
    s.append(card(1, "Oral Comprehension", "51 to 54",
        do("\U0001F4D4", "Anne, her diary and Mr Keesing."),
        answers((("What makes writing in a diary a strange experience for Anne?",
                  "she had " + key("never written before") + ", and felt no one would care about a thirteen-year-old's musings"),
                 ("Why does Anne want to keep a diary?",
                  "she has " + key("no true friend") + " to confide in — 'paper has more patience than people'"),
                 ("Why could she confide more in her diary than in people?",
                  "the diary (' Kitty') would be " + key("patient and never judge her") + ", unlike her friends"),
                 ("Why does Anne give a brief sketch of her life?",
                  "so that " + key("Kitty would understand") + " her stories; she treats Kitty as an outsider/new friend"),
                 ("What tells you Anne loved her grandmother?",
                  "she " + key("often thinks of her and still loves her") + "; grandma's candle was lit at her birthday"),
                 ("Why was Mr Keesing annoyed with Anne? What did he ask her to do?",
                  "she " + key("talked too much") + "; he set her extra essays — 'A Chatterbox' and others"),
                 ("How did Anne justify being a chatterbox?",
                  "she argued talking is a " + key("student's trait") + " and an inherited one from her mother, so it cannot be cured"),
                 ("Was Mr Keesing a strict teacher? What made him allow her to talk?",
                  "strict but " + key("fair and humorous") + "; her funny duck-and-swan poem made him laugh and relent"))),
        tip("Paper has more patience:", "lonely for a true friend, Anne turns her diary into one — witty, honest 'Kitty', to whom she can say everything.")))
    s.append(card(2, "Thinking about the Text", "54 and 55",
        do("\U0001F58B️", "Anne as a person and a writer."),
        answers((("Was Anne right that the world would not be interested?",
                  key("No") + " — her diary became one of the most widely read books in the world"),
                 ("What language was the diary written in? How is Anne's diary different?",
                  key("Dutch") + "; unlike dry factual entries, hers is personal and reflective, written to a 'friend'"),
                 ("Does Anne treat 'Kitty' as an insider or an outsider?",
                  "an " + key("outsider") + " — she explains her family and life as though to someone new"),
                 ("How does Anne feel about her father, grandmother, Mrs Kuperus and Mr Keesing?",
                  "with " + key("love and affection") + " — showing she is warm, sensitive and observant"),
                 ("Is Mr Keesing unpredictable? How?",
                  key("Yes") + " — he first punishes her for talking, then praises her humour and lets her talk"))),
        tip("A mature young mind:", "the entries reveal a girl who is warm, witty and sharply observant — able to laugh at herself and win over a strict teacher.")))
    s.append(card(3, "Amanda!", "61 and 62",
        do("\U0001F9DC", "A nagged girl and her daydreams."),
        answers((("How old do you think Amanda is, and how do you know?",
                  "a " + key("young schoolgirl") + " — she is told to do homework, clean her room, not bite her nails"),
                 ("Who is speaking to her?",
                  "a " + key("parent (her mother)") + ", nagging her with instructions"),
                 ("Why are Stanzas 2, 4 and 6 in parenthesis?",
                  "they are " + key("Amanda's own daydreams") + ", her private, inner thoughts set apart from the scolding"),
                 ("Who speaks in Stanzas 2, 4 and 6? Is she listening to the other speaker?",
                  key("Amanda") + " — lost in her imagination, she is not really listening to the nagging"),
                 ("What could Amanda do if she were a mermaid?",
                  "drift " + key("blissfully and alone") + " in a calm green sea"),
                 ("Is Amanda an orphan? Why does she say so?",
                  key("No") + " — she only imagines being an orphan, roaming freely with no one to nag her"),
                 ("Why does she want to be Rapunzel?",
                  "for the " + key("calm, solitary freedom") + " of life in a tower, away from orders"),
                 ("What does the girl yearn for? What does the poem tell you about Amanda?",
                  key("freedom and peace") + " — she feels constantly controlled and longs to escape into her dreams"),
                 ("Is Amanda really sulking and moody?",
                  key("No") + " — she is simply lost in her own quiet daydreams, not sulking"))),
        tip("The freedom is sweet:", "between every scolding, Amanda escapes into bright fantasies — a mermaid, an orphan, Rapunzel — all longing for a little freedom.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Glimpses of India (A Baker from Goa, Coorg, Tea from Assam) + The Trees (Adrienne Rich)
def ch5():
    s = []
    s.append(card(1, "A Baker from Goa", "64 to 66",
        do("\U0001F35E", "The Goan pader and his bread."),
        answers((("What are the elders in Goa nostalgic about?",
                  "the " + key("good old Portuguese days") + " and their famous loaves of bread"),
                 ("Is bread-making still popular? How do you know?",
                  key("Yes") + " — the mixers, moulders, bakers and old furnaces still exist, and sons carry on the trade"),
                 ("What is the baker called?",
                  "a " + key("pader")),
                 ("When did the baker come, and why did the children run to meet him?",
                  key("twice a day") + "; the children ran not for the loaves but for the " + key("bread-bangles and sweet bread")),
                 ("Match: marriage gifts / party or feast / engagement / Christmas",
                  key("sweet bread (bol)") + " / " + key("bread") + " / " + key("sandwiches") + " / " + key("cakes and bolinhas")),
                 ("What did the bakers wear in Portuguese days, and in the author's childhood?",
                  "then a " + key("kabai (single-piece long frock)") + "; later a shirt and " + key("knee-length trousers")),
                 ("Who is told 'he is dressed like a pader', and why?",
                  "anyone wearing " + key("half pants reaching below the knees")),
                 ("Where were the monthly accounts recorded? What does a 'jackfruit-like appearance' mean?",
                  "on a " + key("wall, in pencil") + "; it means a " + key("plump, prosperous body")))),
        tip("The music of the bamboo:", "the baker — the pader — is a warm presence in Goan village life, his jingling bamboo still announcing bread and sweet bangles.")))
    s.append(card(2, "Coorg, and Tea from Assam", "69 to 75",
        do("☕", "Coffee country and tea country."),
        answers((("Where is Coorg?",
                  "in " + key("Karnataka") + ", midway between Mysore and Mangalore — its smallest district"),
                 ("What is the story about the Kodavu people's descent?",
                  "possibly " + key("Greek") + " (part of Alexander's army settling there) or of " + key("Arab origin")),
                 ("What do you now know about the people, the crop and the sports of Coorg?",
                  "people: " + key("brave, martial, hospitable") + "; crop: " + key("coffee and spices") + "; sports: " + key("rafting, canoeing, rappelling, rock climbing, trekking")),
                 ("The animals of Coorg, and its distance from Bangalore",
                  key("macaques, Malabar squirrels, langurs, loris, elephants, kingfishers") + "; about " + key("250 to 260 km") + " by road"),
                 ("Tea legends: the Chinese one and the Indian one",
                  key("leaves fell into the Chinese emperor's boiling water") + "; " + key("tea plants grew from Bodhidharma's eyelids")),
                 ("Where and when was tea first drunk?",
                  "in " + key("China") + ", as far back as about " + key("2700 B.C.")),
                 ("What is the 'second flush'?",
                  "the " + key("May-to-July sprouting period") + ", which yields the best tea"))),
        tip("Three glimpses:", "a Goan baker, the coffee hills of Coorg and an Assam tea garden together show how varied, charming and beautiful India is.")))
    s.append(card(3, "The Trees", "78 and 79",
        do("\U0001F333", "A poem about trees breaking free."),
        answers((("Three things that cannot happen in a treeless forest",
                  "no " + key("bird can sit") + ", no " + key("insect can hide") + ", no " + key("sun can bury its feet in shadow")),
                 ("What does 'sun bury its feet in shadow' mean? The sun's 'feet'?",
                  "the " + key("shadows trees cast") + " on the forest floor; the sun's 'feet' are its rays reaching the ground"),
                 ("Where are the trees? What do their roots, leaves and twigs do?",
                  "inside the house; roots " + key("work free of the floor cracks") + ", leaves strain to the glass, twigs stiffen with effort"),
                 ("What does the poet compare the branches to?",
                  "to " + key("newly discharged patients") + ", half-dazed, moving to the clinic doors"),
                 ("How is the moon described at the start and end of the third stanza? Why the change?",
                  "first the " + key("whole moon shines") + ", then it is 'broken like a mirror' — because the trees have moved out into the night"),
                 ("Why does the poet not mention the forest's departure in her letters?",
                  own("Give your view — we are often silent about unexpected, important happenings. Discuss.")))),
        tip("Breaking out:", "the trees 'imprisoned' indoors struggle free into the forest — a vivid picture of nature, and perhaps of people, needing to be free.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Mijbil the Otter (Gavin Maxwell) + Fog (Carl Sandburg)
def ch6():
    s = []
    s.append(card(1, "Oral Comprehension", "84 to 88",
        do("\U0001F9A6", "How Maxwell got, and travelled with, his otter."),
        answers((("What 'experiment' would Camusfearna be suitable for?",
                  "keeping an " + key("otter") + " instead of a dog, as it was ringed by water"),
                 ("Why does Maxwell go to Basra? How long does he wait, and why?",
                  "to collect " + key("mail at the Consulate-General") + "; he waits many days because his mail is delayed"),
                 ("How does he get the otter? Does he like it?",
                  "a friend arranges it; two Arabs deliver it in a sack; " + key("yes") + " — he speaks of an 'otter fixation'"),
                 ("Why was the otter called 'Maxwell's otter'?",
                  "it was a race " + key("unknown to science") + ", so zoologists named it Lutrogale perspicillata maxwelli after him"),
                 ("In the beginning the otter was…",
                  key("aloof and indifferent")),
                 ("What happened in the bathroom, and two days later?",
                  "Mij " + key("went wild with joy in the water") + "; two days later it escaped and turned on the taps itself"),
                 ("How was Mij to be transported to England?",
                  "by air via Paris, packed in a " + key("box on the floor at Maxwell's feet")),
                 ("What did Mij do to the box? Why put it back? How did Maxwell feel?",
                  "it " + key("tore the lining to shreds") + " and hurt itself; he put it back as the flight was near, feeling " + key("miserable")),
                 ("What happened when the box was opened on the plane?",
                  "Mij " + key("escaped and ran down the aircraft") + " ('A rat!'), then returned happily to Maxwell's feet"))),
        tip("A thraldom to otters:", "Maxwell's playful, intelligent otter quickly rules his life — from flooding the bathroom to causing chaos on an aeroplane.")))
    s.append(card(2, "Thinking about the Text", "88 and 89",
        do("\U0001F6C1", "Mij's games, habits and kind."),
        answers((("What game had Mij invented?",
                  "rolling a " + key("ping-pong ball down a sloping suitcase lid") + " and ambushing it"),
                 ("What are 'compulsive habits'? Of school children? Of Mij?",
                  "habits hard to control; children " + key("touch every seventh railing / step on paving centres") + "; Mij " + key("galloped along a low school wall") + " on his way home"),
                 ("What group of animals do otters belong to?",
                  "the " + key("Mustelines") + " — with the badger, mongoose, weasel, stoat and mink"),
                 ("What guesses did Londoners make about Mij?",
                  "a seal, a squirrel, a walrus, a hippo, a beaver, a bear cub, a leopard — " + key("anything but an otter")),
                 ("Things that show Mij is intelligent, friendly and fun-loving",
                  "he " + key("turns taps, invents games, juggles marbles and nuzzles Maxwell") + " affectionately"))),
        tip("Almost human:", "Maxwell watches Mij so closely that the otter seems like a small, mischievous boy — surprising, comical and clearly in need of love.")))
    s.append(card(3, "Fog", "92",
        do("\U0001F408", "A tiny poem that likens fog to a cat."),
        answers((("What does Sandburg think the fog is like? How does it come?",
                  "like a " + key("cat") + "; it comes silently, on " + key("little cat feet")),
                 ("What does 'it' in the third line refer to?",
                  "the " + key("fog")),
                 ("Does the poet actually say the fog is a cat? Three cat-like things",
                  key("No") + " — it 'comes on little cat feet', 'sits on silent haunches', and then 'moves on'"),
                 ("Does this poem have a rhyme scheme?",
                  key("No") + " — it is written in 'free verse', without regular rhyme or rhythm"))),
        tip("A cat of fog:", "in just six short lines Sandburg makes the fog a silent cat that settles over the harbour and city, then quietly slips away.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Madam Rides the Bus (Vallikkannan) + The Tale of Custard the Dragon (Ogden Nash)
def ch7():
    s = []
    s.append(card(1, "Oral Comprehension", "97 to 103",
        do("\U0001F68C", "Valli's first bus ride."),
        answers((("What was Valli's favourite pastime?",
                  "standing in the " + key("doorway, watching the street") + " outside her house"),
                 ("What was a source of unending joy, and her strongest desire?",
                  "the " + key("bus") + " passing each hour; her overwhelming wish to " + key("ride it once")),
                 ("What did Valli find out about the journey, and how?",
                  "town six miles away, fare " + key("thirty paise one way") + ", trip forty-five minutes; by listening and asking discreet questions"),
                 ("Why does the conductor call Valli 'madam'?",
                  "to " + key("tease her") + ", as she acts grown-up and refuses his help"),
                 ("Why does Valli stand up on the seat? What does she see?",
                  "to see over the " + key("canvas blind") + "; a canal, palm trees, grassland, distant mountains and green fields"),
                 ("What does Valli tell the elderly man who calls her a child?",
                  "that she is " + key("no child") + " — she has paid her thirty paise like everyone and is eight years old"),
                 ("Why didn't Valli want to befriend the elderly woman?",
                  "the woman seemed " + key("repulsive") + " (big ear-holes, chewing betel) and asked prying questions"),
                 ("How did Valli save for the ride? Was it easy?",
                  "she saved " + key("stray coins (sixty paise)") + ", resisting toys and the merry-go-round; it was " + key("not easy")),
                 ("Why didn't she get off at the town, or accept a drink?",
                  "she was " + key("too afraid to see the town alone") + ", and refused a free drink out of self-respect"))),
        tip("A small, brave adventure:", "eight-year-old Valli plans and saves for months to ride the bus alone — and meets both the joy of the world and the sadness of death.")))
    s.append(card(2, "Thinking about the Text", "105",
        do("\U0001F404", "Valli's character, and the dead cow."),
        answers((("What was Valli's deepest desire?",
                  "to " + key("ride the bus") + " and see the world outside her village"),
                 ("What kind of person is Valli? (from the clue words)",
                  key("independent, self-confident, determined and curious") + " — 'commandingly', 'I can take care of myself', 'get on by myself'"),
                 ("Why does the conductor refer to Valli as 'madam'?",
                  "because she behaves so " + key("maturely and independently") + " for her age"),
                 ("Why does Valli refuse to look out of the window on the way back?",
                  "the sight of the " + key("dead cow") + " saddened her and dampened her enthusiasm"),
                 ("What does Valli mean about 'things happening without our knowledge'?",
                  "a sly hint at her own " + key("secret bus ride") + " — that we cannot know everything that goes on"))),
        tip("Knowing and understanding:", "Valli learns that there is a gap between knowing death exists and truly understanding it — the dead cow turns her joy to sorrow.")))
    s.append(card(3, "The Tale of Custard the Dragon", "110",
        do("\U0001F409", "A funny ballad about a 'cowardly' dragon."),
        answers((("Who are the characters, with their pet names?",
                  key("Belinda") + "; kitten " + key("Ink") + "; mouse " + key("Blink") + "; dog " + key("Mustard") + "; dragon " + key("Custard")),
                 ("Why did Custard cry for a nice safe cage? Why is he called 'cowardly'?",
                  "he seemed " + key("timid") + ", wanting safety, while the others boasted of their bravery"),
                 ("Why did Belinda tickle him 'unmerciful'?",
                  "to " + key("mock him") + " for being, as they thought, a coward"),
                 ("Name some poetic devices in the poem",
                  key("simile") + " ('as brave as a barrel full of bears'), " + key("onomatopoeia") + " ('clatter and clank'), and plenty of comic rhyme"),
                 ("Is the poem serious or light-hearted?",
                  key("light-hearted") + " — a humorous ballad; ironically the 'coward' Custard is the only one brave when the pirate comes"))),
        tip("The quiet one is bravest:", "when a real pirate appears, the boastful pets flee and the mocked, timid dragon fights and swallows him — a gently funny twist.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# The Sermon at Benares (Betty Renshaw) + For Anne Gregory (W. B. Yeats)
def ch8():
    s = []
    s.append(card(1, "Thinking about the Text", "113 and 114",
        do("\U0001FAB7", "Kisa Gotami and the Buddha's lesson."),
        answers((("When her son dies, what does Kisa Gotami ask for house to house? Does she get it?",
                  "she asks for " + key("medicine to cure her dead son") + "; she does not get it, for the child is dead"),
                 ("What does she ask for the second time? Does she get it?",
                  "a handful of " + key("mustard seed from a house where no one has died") + "; she gets none, for every home has known death"),
                 ("What does she understand the second time that she missed the first?",
                  "that " + key("death comes to all") + " and no one escapes it; yes, this is what the Buddha meant her to see"),
                 ("Why only the second time? How did the Buddha change her?",
                  "she " + key("learned it through her own experience") + " going house to house, not through being told"),
                 ("Was Kisa Gotami 'selfish in her grief '?",
                  own("Give your view — she grieved only for her own loss, forgetting that death is common to everyone.")),
                 ("What does the Buddha teach about grief?",
                  "weeping brings " + key("no peace") + "; one who draws out the 'arrow of grief' and is composed finds peace of mind"))),
        tip("A handful of mustard seed:", "the Buddha heals Kisa Gotami not with medicine but with a task that lets her discover for herself that death spares no household.")))
    s.append(card(2, "Rephrasing the Old Style", "114",
        do("\U0001F4DC", "Old-fashioned words in plain English."),
        answers((("'give thee medicine for thy child' / 'Pray tell me'",
                  key("give you medicine for your child") + " / " + key("please tell me")),
                 ("'Kisa repaired to the Buddha' / 'kinsmen'",
                  key("Kisa went to the Buddha") + " / " + key("relatives")),
                 ("'there was no house but someone had died in it' / 'Mark!'",
                  key("every house had known a death") + " / " + key("Listen! / Note this!")))),
        tip("Old words, timeless truth:", "the story is told in an old-fashioned style because it reports an event over 2,500 years old — yet its lesson still speaks to us.")))
    s.append(card(3, "For Anne Gregory", "119",
        do("\U0001F9D1", "A poem about beauty and true love."),
        answers((("What are the 'great honey-coloured ramparts at your ear'? Why 'despair'?",
                  "her thick " + key("yellow (golden) hair") + " framing her face; young men despair because they are drawn to her beauty, not her true self"),
                 ("What colour is her hair, and what can she change it to? Why?",
                  key("yellow") + "; she can dye it brown, black or carrot so that men love her " + key("for herself, not her hair")),
                 ("Can anyone love you 'for yourself alone'?",
                  "the old religious man says that " + key("only God") + " can love someone for themselves alone, not for their looks"),
                 ("What qualities make an object desirable? And people?",
                  own("Discuss — think of a car, phone or dress, and then whether people should be loved for qualities or for themselves.")))),
        tip("Beauty or the self:", "the poem gently asks whether we are loved for ourselves or only for how we look — and suggests that such pure love may be God's alone.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# The Proposal (one-act farce, Anton Chekhov)
def ch9():
    s = []
    s.append(card(1, "Thinking about the Text", "135",
        do("\U0001F48D", "A marriage proposal lost in quarrels."),
        answers((("What does Chubukov at first suspect Lomov has come for?",
                  "to " + key("borrow money") + " ('Shan't give him any!')"),
                 ("Is Chubukov sincere about loving Lomov 'as my own son'?",
                  key("No") + " — he is glad only because of the useful marriage; soon he is abusing Lomov as a 'grabber' and 'pup'"),
                 ("Is Natalya really 'like a lovesick cat'?",
                  "not exactly — she quarrels fiercely, but once she hears of the " + key("proposal she is desperate") + " to have Lomov back"),
                 ("What two things do they quarrel about?",
                  "who owns the " + key("Oxen Meadows") + ", and whose dog is better — " + key("Lomov's Guess or Natalya's Squeezer")),
                 ("How does the play end?",
                  "despite the shouting, Chubukov " + key("joins their hands") + " and they are engaged — still arguing about the dogs!"),
                 ("Five adjectives to describe each character",
                  own("Choose your own, e.g. Lomov: nervous, suspicious, quarrelsome; Natalya: sharp-tongued, stubborn; Chubukov: scheming, excitable.")))),
        tip("A farce of marriage:", "three wealthy, quarrelsome people nearly wreck a sensible match over a meadow and a dog — economic good sense marries them anyway.")))
    s.append(card(2, "Insults, Russian Style and Reported Speech", "135 to 137",
        do("\U0001F5E3️", "How the characters speak and squabble."),
        answers((("Some insults the characters hurl at each other",
                  "Lomov: " + key("grabber, pettifogger, old rat, intriguer") + "; Chubukov: " + key("landgrabber, pup, milksop, scarecrow")),
                 ("Russian-sounding ways of address an English play would not use",
                  key("'my darling', 'my treasure', 'my angel', 'my precious'") + " — said by one man to another"),
                 ("Reported speech: verb to report a question / to report a statement",
                  key("asked") + " / " + key("said")),
                 ("Reported speech: 'here' changes to / present tense changes to",
                  key("there") + " / the " + key("past tense")),
                 ("Present continuous changes to / a word of respect adds the adverb",
                  key("past continuous") + " (was getting) / " + key("respectfully")))),
        tip("Quarrel as courtship:", "Chekhov's comedy lies in the language — endless endearments 'my darling' beside furious insults, as love and war sound exactly alike.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - A Letter to God (with Dust of Snow, Fire and Ice).pdf",
         title="A Letter to God (with Dust of Snow, Fire and Ice)",
         unit="First Flight &middot; Faith and Nature", build=ch1),
    dict(number=2, file="02 - Nelson Mandela - Long Walk to Freedom (with A Tiger in the Zoo).pdf",
         title="Nelson Mandela: Long Walk to Freedom (with A Tiger in the Zoo)",
         unit="First Flight &middot; Freedom and Dignity", build=ch2),
    dict(number=3, file="03 - Two Stories about Flying (with How to Tell Wild Animals, The Ball Poem).pdf",
         title="Two Stories about Flying (with How to Tell Wild Animals, The Ball Poem)",
         unit="First Flight &middot; The Courage to Fly", build=ch3),
    dict(number=4, file="04 - From the Diary of Anne Frank (with Amanda!).pdf",
         title="From the Diary of Anne Frank (with Amanda!)",
         unit="First Flight &middot; A Young Girl's Diary", build=ch4),
    dict(number=5, file="05 - Glimpses of India (with The Trees).pdf",
         title="Glimpses of India (with The Trees)",
         unit="First Flight &middot; Glimpses of India", build=ch5),
    dict(number=6, file="06 - Mijbil the Otter (with Fog).pdf",
         title="Mijbil the Otter (with Fog)",
         unit="First Flight &middot; An Unusual Pet", build=ch6),
    dict(number=7, file="07 - Madam Rides the Bus (with The Tale of Custard the Dragon).pdf",
         title="Madam Rides the Bus (with The Tale of Custard the Dragon)",
         unit="First Flight &middot; A First Journey", build=ch7),
    dict(number=8, file="08 - The Sermon at Benares (with For Anne Gregory).pdf",
         title="The Sermon at Benares (with For Anne Gregory)",
         unit="First Flight &middot; Grief and Wisdom", build=ch8),
    dict(number=9, file="09 - The Proposal.pdf",
         title="The Proposal",
         unit="First Flight &middot; A Russian Farce", build=ch9),
]

SOLUTIONS = CHAPTERS
