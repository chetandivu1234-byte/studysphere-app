"""Class 10 First Flight (English): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (jeff1 / First Flight). The Quick
Summary opens with a short "what this chapter teaches" explanation, then the key
points and words. The Question Bank uses pick / blanks / ask (questions with
answers). Nothing from the prose, the plays or the poems is reproduced.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # A Letter to God (prose, G.L. Fuentes) + Dust of Snow, Fire and Ice
        teach="In this story by G.L. Fuentes, Lencho, a hard-working farmer, waits for rain to save his ripe "
              "field of corn. The rain soon turns into a destructive hailstorm that ruins the whole crop. With "
              "deep, unshaken faith, Lencho writes a letter to God asking for a hundred pesos. The kind postmaster, "
              "to keep that faith alive, collects money and sends back seventy pesos signed 'God'. Lencho is not "
              "surprised, but angrily accuses the honest post-office staff of stealing the rest.",
        points=[("\U0001F33D", "Lencho's ripe corn is destroyed by a sudden, fierce hailstorm."),
                ("✉️", "With great faith he writes a letter to God asking for a hundred pesos."),
                ("\U0001F4EE", "The kind postmaster quietly collects money and sends back seventy pesos."),
                ("\U0001F610", "Lencho is unsurprised, but blames the post-office staff for the missing pesos.")],
        words=[("\U0001F327️", "downpour"), ("\U0001F9CA", "hailstorm"), ("\U0001F64F", "conscience"),
               ("\U0001F600", "amiable"), ("\U0001F60C", "contentment"), ("\U0001F4AA", "faith"),
               ("\U0001F914", "irony"), ("\U0001F4B0", "charity")],
        remember="True faith, like Lencho's, never doubts — even when it is misplaced.",
        pick=[("Lencho was a farmer / fisherman.", "farmer"),
              ("His crop was destroyed by a hailstorm / flood.", "hailstorm"),
              ("He asked God for a hundred / a thousand pesos.", "a hundred"),
              ("The postmaster sent him seventy / fifty pesos.", "seventy")],
        blanks=[("\U0001F33D", "Lencho's field of %s was ruined by the hail.", "corn"),
                ("✉️", "He wrote a letter addressed simply to %s.", "God"),
                ("\U0001F4EE", "The %s collected money to answer the letter.", "postmaster"),
                ("\U0001F610", "Lencho thought the post-office staff were a bunch of %s.", "crooks")],
        ask=[("Why did Lencho write to God?", "His crop was destroyed and he needed <b>a hundred pesos</b> to sow again."),
             ("Who really sent Lencho the money?", "The <b>postmaster</b> and the post-office staff, out of kindness."),
             ("What is the irony of the story?", "Lencho accuses the very people who <b>helped him</b> of being thieves.")]),
    2: dict(  # Nelson Mandela: Long Walk to Freedom
        teach="In this extract from his autobiography, Nelson Mandela describes his inauguration in 1994 as "
              "South Africa's first black President, held at the Union Buildings in Pretoria. He recalls the long, "
              "painful struggle against apartheid and the countless sacrifices that made freedom possible. He "
              "reflects on the twin obligations every person has, on the true meaning of courage, and on his belief "
              "that no one is born hating others, and that the oppressor is as unfree as the oppressed.",
        points=[("\U0001F54A️", "Mandela becomes South Africa's first black President in 1994."),
                ("⛓️", "He recalls the long, painful struggle against apartheid."),
                ("\U0001F91D", "He honours the countless patriots whose sacrifices won freedom."),
                ("❤️", "He says courage is not the absence of fear but the triumph over it.")],
        words=[("\U0001F3DB️", "inauguration"), ("\U0001F6D1", "apartheid"), ("\U0001F54A️", "emancipation"),
               ("\U0001F622", "deprivation"), ("\U0001F504", "resilience"), ("⚖️", "discrimination"),
               ("\U0001F91D", "comrades"), ("\U0001F31F", "glorious")],
        remember="No one is born hating; and freedom is not truly free until it belongs to all.",
        pick=[("Mandela was South Africa's first black / white President.", "black"),
              ("The ceremony took place in Pretoria / Cape Town.", "Pretoria"),
              ("He fought against apartheid / communism.", "apartheid"),
              ("He says courage is the triumph over / absence of fear.", "triumph over")],
        blanks=[("\U0001F3DB️", "The inauguration was held at the Union %s in Pretoria.", "Buildings"),
                ("⛓️", "The cruel policy of racial separation was called %s.", "apartheid"),
                ("\U0001F6E9️", "South African jets flew in formation to show loyalty to %s.", "democracy"),
                ("❤️", "Mandela believed love comes more naturally than %s.", "hate")],
        ask=[("What historic event does Mandela describe?", "His <b>inauguration</b> as South Africa's first black President in 1994."),
             ("What does courage mean to Mandela?", "Not the absence of fear but <b>the triumph over it</b>."),
             ("Why is the oppressor not free?", "He is a <b>prisoner of hatred</b>, locked behind the bars of prejudice.")]),
    3: dict(  # Two Stories about Flying + How to Tell Wild Animals, The Ball Poem
        teach="This lesson gives two stories about flying. In the first, a young seagull is too afraid to make "
              "his first flight until hunger drives him to dive for food and he discovers he can fly. In the second, "
              "a pilot flying through a terrible storm, with his instruments dead, is guided to safety by a "
              "mysterious black aeroplane that no radar can trace. Both stories show how fear is overcome and how "
              "help can come in unexpected ways.",
        points=[("\U0001F426", "A young seagull is too afraid to take his first flight."),
                ("\U0001F35F", "Hunger finally makes him dive, and he finds that he can fly."),
                ("✈️", "A pilot is lost in a storm with his compass and radio dead."),
                ("\U0001F6E9️", "A mysterious black aeroplane guides him safely to a runway.")],
        words=[("\U0001F30A", "expanse"), ("\U0001F628", "monstrous"), ("\U0001F54A️", "soaring"),
               ("\U0001F32B️", "storm clouds"), ("\U0001F9ED", "compass"), ("\U0001F5FA️", "obedient"),
               ("\U0001F62E", "dizzy"), ("\U0001F64F", "gratitude")],
        remember="Fear is beaten not by waiting, but by daring the first attempt.",
        pick=[("The young bird in the first story is a seagull / sparrow.", "seagull"),
              ("What finally made him fly was hunger / anger.", "hunger"),
              ("The pilot flew an old Dakota / Boeing aeroplane.", "Dakota"),
              ("In the storm his compass and radio were working / dead.", "dead")],
        blanks=[("\U0001F426", "The seagull was afraid his %s would not support him.", "wings"),
                ("\U0001F35F", "His mother held a piece of %s just out of his reach.", "fish"),
                ("\U0001F32B️", "The pilot flew straight into the black %s clouds.", "storm"),
                ("\U0001F6E9️", "A strange black %s guided him to the runway.", "aeroplane")],
        ask=[("Why was the seagull afraid to fly?", "He feared his <b>wings would not support him</b> over the sea."),
             ("What made the seagull finally fly?", "<b>Hunger</b> — he dived for the fish and found he could fly."),
             ("Who guided the lost pilot to safety?", "A <b>mysterious black aeroplane</b> that no radar could trace.")]),
    4: dict(  # From the Diary of Anne Frank + Amanda!
        teach="This extract is from the famous diary of Anne Frank, a Jewish girl who hid with her family during "
              "World War II. Lonely for a true friend, she decides to make her diary her friend and names it "
              "'Kitty'. She sketches her family and recalls her witty battle with Mr Keesing, the maths teacher who "
              "punished her for talking by setting essays, until her clever, funny poem won him over and he let her "
              "talk again.",
        points=[("\U0001F4D4", "Lonely for a friend, Anne makes her diary her friend and calls it 'Kitty'."),
                ("\U0001F468‍\U0001F469‍\U0001F467", "She gives a short sketch of her family and her early life."),
                ("\U0001F5E3️", "Mr Keesing punishes her talking in class with extra essays."),
                ("\U0001F986", "Her funny poem about ducks wins him over and she may talk again.")],
        words=[("\U0001F614", "listless"), ("\U0001F92B", "confide"), ("\U0001F4AD", "musings"),
               ("\U0001F914", "unpredictable"), ("\U0001F5E3️", "chatterbox"), ("\U0001F4A1", "ingenuity"),
               ("\U0001F622", "heartbreaking"), ("\U0001F60A", "adorable")],
        remember="Paper has more patience than people.",
        pick=[("Anne named her diary Kitty / Margot.", "Kitty"),
              ("Anne's family was Jewish / Russian.", "Jewish"),
              ("Mr Keesing taught maths / history.", "maths"),
              ("Anne wrote her winning essay as a poem / a letter.", "a poem")],
        blanks=[("\U0001F4D4", "Anne treated her diary as a friend named %s.", "Kitty"),
                ("\U0001F5E3️", "Mr Keesing set her an essay titled 'A %s'.", "Chatterbox"),
                ("\U0001F986", "Her poem was about a duck family and a father %s.", "swan"),
                ("\U0001F60A", "Anne said paper has more %s than people.", "patience")],
        ask=[("Why did Anne start a diary?", "She had <b>no true friend</b> and wanted someone to confide in."),
             ("Why was Mr Keesing annoyed with Anne?", "Because she <b>talked too much</b> in class."),
             ("How did Anne win Mr Keesing over?", "With a <b>funny poem</b> that made him laugh.")]),
    5: dict(  # Glimpses of India + The Trees
        teach="This lesson offers three glimpses of India. 'A Baker from Goa' is a warm pen-portrait of the pader, "
              "the traditional Goan baker whose bread is still part of village life. 'Coorg', in Karnataka, is "
              "coffee country, famous for its rainforests, brave martial people and adventure sports. 'Tea from "
              "Assam' follows two boys to a tea garden and shares legends about how tea was discovered. Together "
              "they show how varied and beautiful India is.",
        points=[("\U0001F35E", "A Baker from Goa portrays the pader, the traditional village baker."),
                ("☕", "Coorg is coffee country, with rainforests, brave people and adventure sports."),
                ("\U0001F375", "Tea from Assam visits a tea garden and tells legends of tea's discovery."),
                ("\U0001F1EE\U0001F1F3", "The three pieces show how varied and beautiful India is.")],
        words=[("\U0001F62A", "nostalgic"), ("\U0001F35E", "fragrance"), ("⚔️", "martial"),
               ("\U0001F333", "canopies"), ("\U0001F3DE️", "panoramic"), ("\U0001FAD6", "plantations"),
               ("\U0001F64C", "hospitality"), ("\U0001F33F", "invigorating")],
        remember="A land's food, hills and crafts together tell the story of its people.",
        pick=[("The Goan baker is called a pader / mason.", "pader"),
              ("Coorg is famous for coffee / tea.", "coffee"),
              ("Coorg lies in Karnataka / Kerala.", "Karnataka"),
              ("Tea was first drunk in China / India.", "China")],
        blanks=[("\U0001F35E", "The traditional Goan baker is known as the %s.", "pader"),
                ("☕", "Coorg, the smallest district of %s, is coffee country.", "Karnataka"),
                ("⚔️", "The brave Kodavu people are known for their %s traditions.", "martial"),
                ("\U0001F375", "Rajvir says tea was first drunk long ago in %s.", "China")],
        ask=[("Who is the pader?", "The <b>traditional Goan baker</b>, still important in village life."),
             ("What is Coorg famous for?", "Its <b>coffee</b>, rainforests and adventure sports."),
             ("Where was tea first drunk?", "In <b>China</b>, as far back as about 2700 B.C.")]),
    6: dict(  # Mijbil the Otter + Fog
        teach="In this account, Gavin Maxwell decides to keep an otter instead of a dog and brings one, named "
              "Mijbil, from the marshes of Iraq. Playful and intelligent, Mij loves water, invents games and turns "
              "taps on by himself. The difficult flight to England, with Mij packed in a box, ends in chaos when he "
              "escapes down the aircraft. In London, Londoners cannot guess what strange animal he is. The lesson "
              "shows the close, affectionate bond between a man and his unusual pet.",
        points=[("\U0001F9A6", "Maxwell brings an otter, Mijbil, from the marshes of Iraq."),
                ("\U0001F6C1", "Playful Mij loves water, invents games and turns on taps himself."),
                ("✈️", "On the flight to England Mij escapes his box and causes chaos."),
                ("\U0001F914", "Londoners make wild guesses about what strange animal Mij is.")],
        words=[("\U0001F517", "thraldom"), ("\U0001F60E", "aloof"), ("\U0001F4A6", "splash"),
               ("\U0001F628", "appalling"), ("\U0001F91D", "confidence"), ("\U0001F3C3", "compulsive"),
               ("\U0001F62F", "conjecture"), ("\U0001F970", "affectionate")],
        remember="An intelligent, playful pet can rule its owner's whole life.",
        pick=[("Maxwell's pet was an otter / a dog.", "otter"),
              ("He brought the otter from Iraq / Egypt.", "Iraq"),
              ("Mij loved playing in water / sand.", "water"),
              ("The otter's new species was named after Maxwell / Mijbil.", "Maxwell")],
        blanks=[("\U0001F9A6", "Maxwell named his otter %s.", "Mijbil"),
                ("\U0001F6C1", "In the bathroom Mij learned to turn on the %s.", "taps"),
                ("✈️", "On the plane Mij was to travel in a %s at Maxwell's feet.", "box"),
                ("\U0001F3EB", "In London Mij galloped along a low school %s.", "wall")],
        ask=[("What pet did Maxwell choose?", "An <b>otter</b>, which he named Mijbil."),
             ("What did Mij love most?", "Playing in <b>water</b> — he even learned to turn on taps."),
             ("Why is his species called 'Maxwell's otter'?", "It was <b>unknown to science</b> and named after him.")]),
    7: dict(  # Madam Rides the Bus + The Tale of Custard the Dragon
        teach="In this story by Vallikkannan, eight-year-old Valli longs to ride the bus that passes her village. "
              "She secretly saves her coins for months and plans every detail, then makes the journey to town and "
              "back all on her own, delighting in the sights and teasing the conductor who calls her 'madam'. On the "
              "way back she sees a dead cow, and her joy turns to sadness. The ride becomes her first glimpse of "
              "both the wonder and the sorrow of the world.",
        points=[("\U0001F68C", "Valli longs to ride the bus that passes her village."),
                ("\U0001FA99", "She secretly saves coins and plans the journey for months."),
                ("\U0001F60A", "She rides to town and back alone, enjoying every sight."),
                ("\U0001F42E", "A dead cow on the way back turns her joy into sadness.")],
        words=[("\U0001F62F", "overwhelming"), ("\U0001F910", "discreet"), ("\U0001F60F", "haughtily"),
               ("\U0001F922", "repulsive"), ("\U0001FA99", "thriftily"), ("\U0001F60A", "wistfully"),
               ("\U0001F615", "haunted"), ("\U0001F9D2", "curious")],
        remember="A child's small, brave adventure can teach a very grown-up lesson.",
        pick=[("Valli was eight / twelve years old.", "eight"),
              ("Her dearest wish was to ride the bus / the train.", "ride the bus"),
              ("The one-way bus fare was thirty / sixty paise.", "thirty"),
              ("On the way back Valli saw a dead cow / dog.", "cow")],
        blanks=[("\U0001F68C", "Valli's dearest wish was to ride the %s.", "bus"),
                ("\U0001FA99", "She saved stray coins, resisting toys and %s.", "peppermints"),
                ("\U0001F60F", "The conductor teased Valli by calling her %s.", "madam"),
                ("\U0001F42E", "Her joy faded when she saw a dead %s on the road.", "cow")],
        ask=[("What was Valli's dearest wish?", "To <b>ride the bus</b> to town and back on her own."),
             ("How did she pay for the ride?", "By <b>saving stray coins</b> for months."),
             ("Why did Valli grow sad on the way home?", "She saw the <b>dead cow</b> that had earlier run before the bus.")]),
    8: dict(  # The Sermon at Benares + For Anne Gregory
        teach="This lesson retells the Buddha's first sermon. Kisa Gotami, mad with grief over her dead son, begs "
              "for medicine to revive him. The Buddha asks her to bring a handful of mustard seed from any house "
              "where no one has ever died. Going from door to door, she finds that death has touched every home, "
              "and so understands that death comes to all. The Buddha teaches that grieving brings no peace; only "
              "by accepting loss can one find calm.",
        points=[("\U0001FAB7", "Kisa Gotami, grief-stricken, begs for medicine to revive her dead son."),
                ("\U0001F331", "The Buddha asks for mustard seed from a house untouched by death."),
                ("\U0001F6AA", "Going house to house, she finds every home has known a death."),
                ("\U0001F54A️", "She learns that death comes to all, and grief brings no peace.")],
        words=[("\U0001F64F", "sermon"), ("\U0001F622", "lamentation"), ("\U0001F971", "desolation"),
               ("\U0001F642", "composed"), ("⚰️", "mortals"), ("\U0001F9D8", "enlightenment"),
               ("\U0001F914", "inscrutable"), ("\U0001F54A️", "immortality")],
        remember="Death is common to all; grieving endlessly brings no peace of mind.",
        pick=[("Kisa Gotami had lost her son / husband.", "son"),
              ("The Buddha asked her to bring mustard seed / holy water.", "mustard seed"),
              ("The seed had to come from a house untouched by death / illness.", "death"),
              ("She learned that death is common to all / rare.", "common to all")],
        blanks=[("\U0001FAB7", "Kisa Gotami's little %s had died.", "son"),
                ("\U0001F331", "The Buddha asked for a handful of %s seed.", "mustard"),
                ("\U0001F6AA", "She found that every %s had known a death.", "house"),
                ("\U0001F54A️", "The Buddha said grieving brings no %s of mind.", "peace")],
        ask=[("Why did Kisa Gotami go to the Buddha?", "To get <b>medicine to revive</b> her dead son."),
             ("What did the Buddha ask her to bring?", "<b>Mustard seed</b> from a house where no one had died."),
             ("What did Kisa Gotami finally learn?", "That <b>death comes to all</b>, and endless grief brings no peace.")]),
    9: dict(  # The Proposal (one-act farce, Anton Chekhov)
        teach="In this one-act farce by Anton Chekhov, Lomov, a nervous, hypochondriac landowner, comes dressed up "
              "to ask for the hand of his neighbour's daughter, Natalya. But before he can propose, the two fall "
              "into a furious quarrel over who owns the Oxen Meadows, and then over whose hunting dog is better. "
              "Their quarrelsome fathers join in. Though the proposal is almost forgotten in the shouting, good "
              "economic sense wins out and Chubukov hurriedly marries the couple off — still arguing.",
        points=[("\U0001F48D", "Lomov comes to propose marriage to his neighbour's daughter, Natalya."),
                ("\U0001F33E", "Before he can, they quarrel fiercely over the Oxen Meadows."),
                ("\U0001F415", "They quarrel again over whose hunting dog is the better."),
                ("\U0001F942", "Economic sense prevails and the couple is engaged, still arguing.")],
        words=[("\U0001F634", "palpitations"), ("\U0001F620", "quarrelsome"), ("\U0001F3DE️", "meadows"),
               ("\U0001F415", "thoroughbred"), ("\U0001F648", "suspicious"), ("\U0001F91D", "neighbour"),
               ("\U0001F3AD", "farce"), ("\U0001F622", "hysterics")],
        remember="Wealthy families often value a good match above happiness — even amid endless quarrels.",
        pick=[("Lomov came to Chubukov's house to propose / to borrow money.", "to propose"),
              ("The first quarrel was about the Oxen Meadows / a horse.", "Oxen Meadows"),
              ("The second quarrel was about their dogs / their land.", "dogs"),
              ("The Proposal is a farce / a tragedy.", "a farce")],
        blanks=[("\U0001F48D", "Lomov came to ask for the hand of %s.", "Natalya"),
                ("\U0001F33E", "Their first quarrel was over the Oxen %s.", "Meadows"),
                ("\U0001F415", "Lomov's dog was Guess and Natalya's was %s.", "Squeezer"),
                ("\U0001F942", "In the end Chubukov joined their %s together.", "hands")],
        ask=[("Why does Lomov visit Chubukov?", "To <b>propose marriage</b> to Natalya."),
             ("What do Lomov and Natalya quarrel about?", "The <b>Oxen Meadows</b> and whose <b>dog</b> is better."),
             ("How does the play end?", "They are <b>engaged</b> — but still quarrelling about the dogs.")]),
}

SUMMARY, QBANK = sheets("class10_english_ff", DATA, "en")
