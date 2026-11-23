"""Class 4 Santoor (English): notes for the Quick Summary and Question Bank
sheets.

Grounded in the official NCERT chapter PDFs (desa101-desa112) that were
downloaded and read. The Quick Summary opens with a short "what this chapter
teaches" explanation, then the key points and words. The Question Bank uses
pick / blanks / ask (questions with answers). Poems and stories are not
reproduced; only the ideas and exercise answers are used.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Together We Can (poem)
        teach="A cheerful poem about teamwork and unity. When we join hands with our team we stand "
              "strong and never fall; we cheer, share and can overcome anything together. The chapter "
              "also teaches group (collective) names and prepositions of place.",
        points=[("🤝", "When we join hands with our team, we stand strong and never fall."),
                ("🎉", "In a team we cheer, share and can overcome anything together."),
                ("💞", "Our bond of trust keeps the whole team happy and united."),
                ("📚", "A group of things has a special name, like a herd of sheep.")],
        words=[("🤝", "team"), ("💞", "unity"), ("🤞", "trust"), ("🐑", "herd"),
               ("🐝", "swarm"), ("💐", "bouquet"), ("🌳", "grove"), ("🐺", "pack")],
        remember="Together we stand strong; a team shares both wins and losses.",
        pick=[("When we work as a team, we become strong / weak.", "strong"),
              ("A group of sheep is called a herd / swarm.", "herd"),
              ("A group of bees is a swarm / grove.", "swarm"),
              ("A group of flowers is a bouquet / bundle.", "bouquet")],
        blanks=[("🤝", "When we join hands, we never %s.", "fall"),
                ("🐑", "A group of sheep is a %s.", "herd"),
                ("🐝", "A group of bees is a %s.", "swarm"),
                ("💐", "A group of flowers is a %s.", "bouquet")],
        ask=[("What happens when you join hands with your team?",
              "We become <b>strong</b>, help each other and never fall."),
             ("What is a group of wolves called?", "A <b>pack</b>."),
             ("Why is helping each other important?",
              "So that no one fails and the team reaches its goal together.")]),
    2: dict(  # The Tinkling Bells (story)
        teach="A story about honesty. Chinna wants shiny tinkling bells for his pet goat, Tara, but "
              "loses his money. At the market the fruit seller gives him ten rupees extra by mistake; "
              "Chinna honestly returns it and then gets his bells. The chapter also teaches comparing "
              "with -er and -est.",
        points=[("🔔", "Chinna wanted shiny tinkling bells for his pet goat, Tara."),
                ("😢", "He lost his money, and his mother Kamala comforted him."),
                ("💰", "The fruit seller gave Chinna ten rupees extra by mistake."),
                ("😊", "Chinna honestly returned the extra money and then got his bells.")],
        words=[("🔔", "bell"), ("🐐", "goat"), ("🤝", "honest"), ("💰", "money"),
               ("🛒", "market"), ("🤗", "comfort"), ("🏅", "reward"), ("🪙", "change")],
        remember="Being honest and returning what is not yours is always right.",
        pick=[("Chinna wanted the bells for his goat / bicycle.", "goat"),
              ("The fruit seller gave ten / twenty rupees extra.", "ten"),
              ("Chinna returned / kept the extra money.", "returned"),
              ("An ant is smaller / smallest than an elephant.", "smaller")],
        blanks=[("🐐", "Chinna wanted the bells for his pet goat named %s.", "Tara"),
                ("💰", "The fruit seller gave Chinna %s rupees extra.", "ten"),
                ("❄️", "January is the %s month of the year.", "coldest"),
                ("🤝", "Chinna was %s and returned the extra money.", "honest")],
        ask=[("Why was Chinna upset?", "He had <b>lost the money</b> his grandfather gave him."),
             ("What did Chinna do with the extra ten rupees?",
              "He honestly <b>returned</b> it to the fruit seller."),
             ("Add -est: January is the ___ (cold) month of the year.",
              "The <b>coldest</b> month.")]),
    3: dict(  # Be Smart, Be Safe (road-safety letter)
        teach="A letter from the traffic police with road-safety rules: cross only at the zebra "
              "crossing, follow the traffic lights, walk on the footpath, hold an adult's hand, use "
              "reflective stickers at night and stay alert. The chapter also teaches countable and "
              "uncountable nouns.",
        points=[("🦓", "Cross the road only at the zebra crossing - look right, left, right."),
                ("🚦", "Wait for the pedestrian signal and never run across the road."),
                ("🚶", "Walk on the footpath and hold an adult's hand near traffic."),
                ("🎧", "Stay alert - no headphones or phones near the road.")],
        words=[("🦓", "zebra crossing"), ("🚶", "footpath"), ("🧍", "pedestrian"), ("🚗", "traffic"),
               ("🚦", "signal"), ("🦺", "reflective"), ("🔢", "countable"), ("💧", "uncountable")],
        remember="Stop, look right, left and right again - then cross safely.",
        pick=[("Cross the road at the zebra crossing / middle of traffic.", "zebra crossing"),
              ("Walk on the footpath / road.", "footpath"),
              ("Water is a countable / uncountable noun.", "uncountable"),
              ("Buses are countable / uncountable nouns.", "countable")],
        blanks=[("🦓", "We cross the road at the %s crossing.", "zebra"),
                ("🚶", "We should always walk on the %s.", "footpath"),
                ("👋", "Hold an %s's hand while crossing the road.", "adult"),
                ("💧", "Water and milk are %s nouns.", "uncountable")],
        ask=[("What should you do before crossing a road?",
              "Look <b>right, then left, then right again</b> and cross at the zebra crossing."),
             ("Why should you not wear headphones near the road?",
              "They <b>distract</b> you from the traffic sounds."),
             ("Name one uncountable noun.", "<b>Water</b> (also flour, milk, coffee).")]),
    4: dict(  # One Thing at a Time (poem)
        teach="A poem about focus. It says work while you work and play while you play, and do one "
              "thing at a time and do it well - things done by halves are never done right. The "
              "chapter also teaches the silent 'l' and some fun riddles.",
        points=[("🎯", "Do one thing at a time, and do that one thing well."),
                ("🧹", "Work while you work; play while you play."),
                ("✅", "Things done by halves are never done right."),
                ("⏳", "Never waste your precious moments.")],
        words=[("🎯", "focus"), ("✏️", "work"), ("⚽", "play"), ("💪", "might"),
               ("⏳", "moment"), ("📏", "rule"), ("🧘", "calm"), ("🖍️", "chalk")],
        remember="One thing at a time, and that done well, is a very good rule.",
        pick=[("We should do one / many things at a time.", "one"),
              ("Work done by halves is never done right / fast.", "right"),
              ("In the word 'calm' the l is silent / loud.", "silent"),
              ("The word 'might' means strength / softness.", "strength")],
        blanks=[("🎯", "Do one thing at a %s.", "time"),
                ("✅", "Things done by halves are never done %s.", "right"),
                ("🧘", "In the word 'calm' the letter %s is silent.", "l"),
                ("💪", "The word 'might' means %s or power.", "strength")],
        ask=[("Why is it important to do one thing at a time?",
              "So the work is <b>done well</b>; things done by halves are never done right."),
             ("Name a word where you do not hear the 'l' sound.",
              "<b>Calm</b> (also palm, talk, chalk)."),
             ("Riddle: Thirty white horses on a red hill. What are they?", "<b>Teeth</b>.")]),
    5: dict(  # The Old Stag (Panchatantra)
        teach="A Panchatantra story. A kind old stag lives on a hillock of tender grass. When he "
              "falls ill, his visiting friends greedily eat all his grass. They realise their greed, "
              "leave the hillock alone and bring him fresh leaves, and the grass grows back. The "
              "chapter also teaches adverbs of manner (how).",
        points=[("🦌", "A kind old stag lived on a hillock of tender grass."),
                ("🤒", "When he fell ill, his animal friends came to visit him."),
                ("🌿", "Out of greed, the visitors ate up all his tender grass."),
                ("💚", "They felt ashamed, left the hillock alone and brought him leaves.")],
        words=[("🦌", "stag"), ("⛰️", "hillock"), ("🌱", "tender"), ("🌳", "lush"),
               ("😋", "greed"), ("💊", "recovery"), ("🏃", "adverb"), ("☺️", "warmly")],
        remember="Nature has enough for everybody, but we must use its resources wisely.",
        pick=[("The old stag was known for his kindness / anger.", "kindness"),
              ("The animals ate the stag's grass out of greed / kindness.", "greed"),
              ("'Quietly' is an adverb of manner / time.", "manner"),
              ("The old stag lived on a hillock / river.", "hillock")],
        blanks=[("🦌", "The old stag was loved for his %s.", "kindness"),
                ("🌿", "The greedy animals ate all the %s grass.", "tender"),
                ("💚", "The animals brought fresh %s for the stag.", "leaves"),
                ("🏃", "A word that tells how we do something is an %s.", "adverb")],
        ask=[("Why did the green cover of the hillock vanish?",
              "The visiting animals <b>ate the tender grass</b> out of greed."),
             ("What lesson did the animals learn?",
              "Nature has enough for everybody, but we must use it <b>wisely</b>."),
             ("Is 'carefully' an adverb of manner?", "<b>Yes</b> - it tells how something is done.")]),
    6: dict(  # Braille
        teach="The true story of Louis Braille, who became blind as a child in France and later "
              "simplified an army code called 'Night Writing' into the Braille alphabet - a way of "
              "reading by touch using raised dots, with one symbol for each of the 26 letters. The "
              "chapter also teaches the past continuous (was / were + -ing).",
        points=[("👦", "Louis Braille became blind as a young child in France."),
                ("✋", "Braille is a way of reading by touch, using raised dots."),
                ("🔡", "There is one Braille symbol for each of the 26 letters."),
                ("💡", "Louis simplified 'Night Writing' into the Braille alphabet.")],
        words=[("📖", "Braille"), ("🕶️", "blind"), ("✋", "touch"), ("🔵", "dots"),
               ("🔡", "alphabet"), ("💡", "invent"), ("⏮️", "past"), ("✍️", "writing")],
        remember="A blind person, Louis Braille, taught the world to read by touch.",
        pick=[("Braille is read by touch / sight.", "touch"),
              ("Night Writing was easy / too difficult, so it failed.", "too difficult"),
              ("The dogs were / was barking at the stranger.", "were"),
              ("Sheeba was / were writing a letter.", "was")],
        blanks=[("✋", "Braille is a method of reading through %s.", "touch"),
                ("🔡", "There is one Braille symbol for each of the %s letters.", "26"),
                ("🐕", "The dogs %s barking at the stranger.", "were"),
                ("✍️", "Sheeba %s writing a letter.", "was")],
        ask=[("Why was 'Night Writing' not a success?", "It was <b>too difficult</b> to read."),
             ("What did Louis Braille give the world?", "The <b>Braille alphabet</b> of raised dots."),
             ("Change to past: 'He is singing a song.'", "He <b>was singing</b> a song.")]),
    7: dict(  # Fit Body, Fit Mind, Fit Nation (poem)
        teach="A cheerful poem about children who play and make music: Anant plays hockey, Geeta "
              "skates and learns from her mistakes, Lhamo plays the guitar with a friend on the "
              "sitar, Shabana wins a cycle race and Meena sings in rhythm. Playing is a joy for "
              "everyone. The chapter also teaches adjectives (describing words).",
        points=[("🏑", "Active Anant plays hockey, even when the ground is rocky."),
                ("⛸️", "Graceful Geeta skates and learns daily from her mistakes."),
                ("🎸", "Lhamo plays the guitar while his friend plays the sitar."),
                ("🎶", "Playing and music are a joy for every girl and boy.")],
        words=[("🏑", "hockey"), ("⛸️", "skates"), ("🎸", "guitar"), ("🎻", "sitar"),
               ("🎶", "rhythm"), ("🚴", "race"), ("🌈", "adjective"), ("😄", "cheerful")],
        remember="A fit body and a fit mind make a fit nation.",
        pick=[("Anant plays hockey / cricket.", "hockey"),
              ("Geeta learns from her mistakes / friends while skating.", "mistakes"),
              ("'Blue' in 'blue sky' is an adjective / verb.", "adjective"),
              ("'Hockey' rhymes with rocky / rainy.", "rocky")],
        blanks=[("🏑", "Active Anant plays the game of %s.", "hockey"),
                ("🎻", "Lhamo's friend joins him with a %s.", "sitar"),
                ("🚴", "Shabana celebrates her fastest %s after the race.", "pace"),
                ("🌈", "A word that tells more about a noun is an %s.", "adjective")],
        ask=[("Which musical instruments are mentioned in the poem?",
              "The <b>guitar</b> and the <b>sitar</b>."),
             ("Who learns every day from the mistakes done during skating?", "<b>Geeta</b>."),
             ("Which word in the poem rhymes with 'guitar'?", "<b>Sitar</b>.")]),
    8: dict(  # The Lagori Champions (play)
        teach="A play about Lagori, a traditional game played with seven flat stones (called Satoliya "
              "in Rajasthan). Prakash learns the rules and joins the Sundarpur Tigers, captained by "
              "Deepa, against the Green Warriors. The Tigers win, both teams shake hands, and the "
              "village celebrates teamwork. The chapter also teaches synonyms and sentence vs question.",
        points=[("🪨", "Lagori is played with seven flat stones stacked up."),
                ("🏏", "In Rajasthan the same game is called Satoliya."),
                ("🐯", "Deepa captains the Sundarpur Tigers against the Green Warriors."),
                ("🤝", "The Tigers win and both teams shake hands - good sportsmanship.")],
        words=[("🎯", "Lagori"), ("🪨", "stones"), ("🗼", "stack"), ("🔲", "boundary"),
               ("🆚", "opponent"), ("👔", "referee"), ("🟰", "synonym"), ("❓", "question")],
        remember="Seven flat stones, two teams and a lot of teamwork - that is Lagori.",
        pick=[("Lagori is played with seven / five stones.", "seven"),
              ("In Rajasthan Lagori is called Satoliya / Kabaddi.", "Satoliya"),
              ("Deepa is the captain of the Tigers / Warriors.", "Tigers"),
              ("'What is your name?' is a question / sentence.", "question")],
        blanks=[("🪨", "Lagori uses %s flat stones.", "seven"),
                ("🏏", "In Rajasthan, Lagori is called %s.", "Satoliya"),
                ("🐯", "Deepa's team is the Sundarpur %s.", "Tigers"),
                ("❓", "A sentence that asks something is a %s.", "question")],
        ask=[("How many and what kind of stones are used in Lagori?", "<b>Seven flat stones</b>."),
             ("What is the name of the team opposing the Sundarpur Tigers?",
              "The <b>Green Warriors</b>."),
             ("Is 'Where do you stay?' a sentence or a question?", "A <b>question</b>.")]),
    9: dict(  # Hekko
        teach="Hekko is a traditional team game from the Mokokchung district of Nagaland. Its name "
              "means 'challenging the tiger'. Two teams of eleven - Aami (The Man) and Aakho (The "
              "Tiger) - play inside and outside a circle; the Aami make a human chain and catch the "
              "Aakho players. The chapter also teaches homophones and -ed past-tense verbs.",
        points=[("🐯", "'Hekko' means 'challenging the tiger'."),
                ("🙌", "It is played by two teams, Aami (The Man) and Aakho (The Tiger)."),
                ("⭕", "The Aami stay inside a circle and make a human chain."),
                ("🏔️", "Hekko is a well-known game from Nagaland.")],
        words=[("🐯", "Hekko"), ("🐅", "tiger"), ("⭕", "circle"), ("🙌", "team"),
               ("🔊", "homophone"), ("✊", "challenge"), ("🏳️", "surrender"), ("🏔️", "Nagaland")],
        remember="Hekko finds the strongest players through a game of Man vs Tiger.",
        pick=[("'Hekko' means challenging the tiger / lion.", "tiger"),
              ("Each Hekko team has 11 / 7 players.", "11"),
              ("There / Their is a beautiful park in my neighbourhood.", "There"),
              ("The past of 'jump' is jumped / jumping.", "jumped")],
        blanks=[("🐯", "The word 'Hekko' means challenging the %s.", "tiger"),
                ("🙌", "There are %s players in each Hekko team.", "11"),
                ("🔊", "They completed %s work very fast. (there / their)", "their"),
                ("👀", "Last week we %s the park. (visit)", "visited")],
        ask=[("What does the word 'Hekko' mean?", "<b>Challenging the tiger</b>."),
             ("What are the two Hekko teams called?",
              "<b>Aami</b> (The Man) and <b>Aakho</b> (The Tiger)."),
             ("Add -ed: 'My sister ___ (want) to go to the pond.'", "<b>Wanted</b>.")]),
    10: dict(  # The Swing (Robert Louis Stevenson)
        teach="A joyful poem about a child on a swing going up into the blue air and seeing rivers, "
              "trees, cattle and the countryside over the wall. Swinging is 'the pleasantest thing a "
              "child can do'. The chapter also teaches words that are both a verb and a noun, and "
              "prepositions of place.",
        points=[("🌬️", "On a swing the child goes up into the blue air."),
                ("🏞️", "Over the wall they see rivers, trees, cattle and countryside."),
                ("😄", "Swinging is the pleasantest thing a child can do."),
                ("🔄", "Words like swing and play can be a verb or a noun.")],
        words=[("🛝", "swing"), ("🌬️", "air"), ("🏞️", "countryside"), ("🐄", "cattle"),
               ("🌊", "river"), ("🏃", "verb"), ("🔵", "noun"), ("📍", "preposition")],
        remember="Swinging up in the air is the pleasantest thing a child can do.",
        pick=[("The poet says the air is blue / green.", "blue"),
              ("'Swing' can be a verb and a noun / only a noun.", "a verb and a noun"),
              ("A honeybee is sitting on / under the flower.", "on"),
              ("A butterfly is flying above / below the flower.", "above")],
        blanks=[("🌬️", "The child goes up in the air so %s.", "blue"),
                ("🏞️", "Over the wall the poet sees rivers, trees and %s.", "cattle"),
                ("🔄", "The word 'play' can be a verb or a %s.", "noun"),
                ("🐞", "There is a ladybug %s the two flower pots.", "between")],
        ask=[("What does the poet see when the swing goes over the wall?",
              "<b>Rivers, trees, cattle</b> and the countryside."),
             ("How do we know the poet enjoys swinging?",
              "He calls it 'the <b>pleasantest thing</b> a child can do'."),
             ("Name a word that can be both a verb and a noun.",
              "<b>Swing</b> (also play, dance, fly).")]),
    11: dict(  # A Journey to the Magical Mountains
        teach="A story of Minam, a Himalayan girl, who goes on a special journey with her grandfather "
              "(a former Sherpa) to see the Himalayas. They picnic by a river, see yaks and mountain "
              "goats, snow and Mount Everest, and Minam promises to respect and protect the mountains. "
              "The chapter also teaches joining words (conjunctions).",
        points=[("⛰️", "Minam and her grandfather journey to see the Himalayas."),
                ("🏞️", "They have lunch by a clear river and watch the fish."),
                ("🐂", "They see yaks and mountain goats on the high slopes."),
                ("🏔️", "Minam promises to respect and protect the mountains.")],
        words=[("🏔️", "Himalayas"), ("🧗", "Sherpa"), ("🚶", "journey"), ("🐂", "yak"),
               ("⛰️", "Everest"), ("🏞️", "valley"), ("🔺", "peak"), ("🔗", "conjunction")],
        remember="The mountains teach us strength and beauty - we must protect nature.",
        pick=[("Minam's grandfather was once a Sherpa / sailor.", "Sherpa"),
              ("Minam's favourite fruit is apples / mangoes.", "apples"),
              ("Mount Everest is the tallest mountain / river.", "mountain"),
              ("She ate a sandwich because / but she was hungry.", "because")],
        blanks=[("🍎", "Minam packed rotis, water and her favourite fruit, %s.", "apples"),
                ("🐂", "%s give milk and wool and carry heavy loads.", "Yaks"),
                ("⛰️", "Mount %s is the tallest mountain in the world.", "Everest"),
                ("🔗", "We can go to the zoo %s the aquarium. (or)", "or")],
        ask=[("What items did Minam pack for her journey?",
              "<b>Rotis with achaar, two water bottles and apples</b>."),
             ("What did Minam promise her grandfather at the end?",
              "To <b>respect and protect the mountains</b>."),
             ("Join with a conjunction: 'She was hungry. She ate a sandwich.'",
              "She ate a sandwich <b>because</b> she was hungry.")]),
    12: dict(  # Maheshwar
        teach="A conversation in which Chachi tells Aarav and Ananya about Maheshwar Fort, built by "
              "the warrior queen Ahilya Bai of the Holkar family on a hill by the Narmada River in "
              "Madhya Pradesh. It has overhanging balconies and red stones from Gujarat and Rajasthan, "
              "and the town is famous for Maheshwari sarees. The chapter also teaches odd-one-out, "
              "the silent 'g' and articles (a, an, the).",
        points=[("🏰", "Queen Ahilya Bai built the majestic Maheshwar Fort."),
                ("🌊", "The fort stands on a hill by the Narmada River in Madhya Pradesh."),
                ("🧱", "It is made of special red stones from Gujarat and Rajasthan."),
                ("🥻", "Maheshwar is also famous for its Maheshwari sarees.")],
        words=[("🏰", "fort"), ("👸", "queen"), ("🌊", "Narmada"), ("🪟", "balcony"),
               ("🥻", "saree"), ("🧱", "red stone"), ("🔇", "silent g"), ("🔤", "article")],
        remember="Queen Ahilya Bai ruled Maheshwar with kindness and wisdom.",
        pick=[("Maheshwar Fort was built by Queen Ahilya Bai / a king.", "Queen Ahilya Bai"),
              ("The fort stands by the Narmada / Ganga River.", "Narmada"),
              ("In the word 'sign' the letter g is silent / loud.", "silent"),
              ("We use 'an' before oak tree / tree.", "oak tree")],
        blanks=[("👸", "Maheshwar Fort was built by Queen %s Bai.", "Ahilya"),
                ("🌊", "The fort stands on the banks of the %s River.", "Narmada"),
                ("🧱", "The fort was built with red stones from Gujarat and %s.", "Rajasthan"),
                ("🔇", "In the word 'night' the letter %s is silent.", "g")],
        ask=[("Who was Ahilya Bai?", "A kind, wise <b>warrior queen</b> who ruled Maheshwar."),
             ("What was Maheshwar Fort built from?",
              "Special <b>red stones</b> from Gujarat and Rajasthan."),
             ("Fill the article: 'a monkey lived on ___ oak tree.'", "<b>an</b> oak tree.")]),
}

SUMMARY, QBANK = sheets("class4_english", DATA, "en")
