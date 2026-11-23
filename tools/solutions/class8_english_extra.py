"""Class 8 Poorvi (English): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hepr1 / Poorvi, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Nothing from the poems or prose is reproduced.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # The Wit that Won Hearts (prose, on Tenali Rama)
        teach="Tenali Rama, the witty poet of King Krishnadeva Raya's court, is asked by the queen to end her "
              "quarrel with the king. The king had wrongly thought the queen was disrespecting his poem when "
              "she yawned. In open court Rama talks of ‘special’ paddy seeds and a sower who yawns, making the "
              "king yawn too — so the king sees that yawning is natural, realises his mistake, and makes up with "
              "the queen.",
        points=[("\U0001F451", "King Krishnadeva Raya quarrels with his queen over a yawn."),
                ("\U0001F5E3️", "The queen asks the witty Tenali Rama for help."),
                ("\U0001F33E", "In court Rama talks of ‘special’ paddy seeds and a yawning sower."),
                ("❤️", "The king realises his mistake and makes up with the queen.")],
        words=[("\U0001F451", "renowned"), ("\U0001F4DC", "illustrious"), ("\U0001F91D", "patron"),
               ("\U0001F482", "courtier"), ("\U0001F612", "sarcasm"), ("\U0001F92D", "snickers"),
               ("\U0001F3DB️", "bustling"), ("\U0001F60C", "unfazed")],
        remember="Wit and wisdom can solve what anger cannot.",
        pick=[("The story is set in the Vijayanagara / Mughal empire.", "Vijayanagara"),
              ("The queen yawned because she was tired / bored.", "tired"),
              ("Tenali Rama was known for his wit / wealth.", "wit"),
              ("‘paddy seeds’ is an open / closed compound word.", "open")],
        blanks=[("\U0001F33E", "Rama brought ‘special’ %s seeds to the court.", "paddy"),
                ("\U0001F634", "The king thought the queen's %s was an insult.", "yawn"),
                ("\U0001F451", "Tenali Rama served King Krishnadeva %s.", "Raya"),
                ("❤️", "In the end the king %s to the queen.", "apologised")],
        ask=[("Who helped settle the quarrel between the king and queen?", "<b>Tenali Rama</b>, the witty court poet."),
             ("Why had the king stopped speaking to the queen?", "He thought her <b>yawning</b> was disrespect to his poem."),
             ("What lesson does the story teach?", "<b>Wit and wisdom</b> can solve problems better than anger.")]),
    2: dict(  # A Concrete Example (poem, Reginald Arkell)
        teach="The poet describes her next-door neighbour, Mrs. Jones, who has an unusual garden full of stones "
              "— a crazy path, a lily pond, a rockery and a sundial. She plants tiny plants between the stones. "
              "When she proudly shows the poet her ‘lovely’ flower, the poet discovers she has been standing on it "
              "all along. The humorous poem shows how people see the same thing differently.",
        points=[("\U0001FAA8", "Mrs. Jones has a garden full of stones."),
                ("\U0001F331", "She plants tiny, delicate plants between the stones."),
                ("\U0001F338", "She proudly shows the poet a ‘lovely’ flower."),
                ("\U0001F604", "The poet is standing on the flower all along!")],
        words=[("\U0001FAA8", "rockery"), ("☀️", "sundial"), ("\U0001F33F", "delicate"),
               ("\U0001F6E4️", "crazy path"), ("\U0001F501", "refrain"), ("\U0001F643", "irony"),
               ("\U0001F600", "pun"), ("\U0001F914", "obsession")],
        remember="What is ordinary to one person can be precious to another.",
        pick=[("Mrs. Jones's garden is full of stones / flowers.", "stones"),
              ("The tone of the poem is humorous / sad.", "humorous"),
              ("The rhyme scheme is AABBCC / ABAB.", "AABBCC"),
              ("The title ‘A Concrete Example’ is a pun / simile.", "pun")],
        blanks=[("\U0001FAA8", "Mrs. Jones has a garden full of %s.", "stones"),
                ("☀️", "Her garden has a %s with a strange device.", "sundial"),
                ("\U0001F338", "The poet was %s on the lovely flower.", "standing"),
                ("\U0001F604", "The poem's humour comes from situational %s.", "irony")],
        ask=[("Whose garden does the poem describe?", "<b>Mrs. Jones's</b>, the poet's next-door neighbour."),
             ("What was special about her garden?", "It was full of <b>stones</b>, with tiny plants between them."),
             ("Where was the ‘lovely’ flower?", "The poet had been <b>standing on it</b> all along.")]),
    3: dict(  # Wisdom Paves the Way (play)
        teach="Four poor young men travelling to Ujjain notice a lost camel's tracks and work out that it was "
              "lame, blind in one eye, had a short tail and a stomach pain — all without seeing it. A merchant "
              "accuses them of stealing his camel and drags them to the King. In court they explain their clever "
              "reasoning; the King clears them and, impressed by their wisdom, makes them his advisers.",
        points=[("\U0001F42A", "Four young men read a lost camel's tracks on the road."),
                ("\U0001F620", "A merchant accuses them of stealing his camel."),
                ("\U0001F451", "In court they explain their clever observations."),
                ("\U0001F31F", "The King clears them and makes them his advisers.")],
        words=[("\U0001F4AA", "resolute"), ("\U0001F50D", "scrutinise"), ("\U0001F9E0", "deduce"),
               ("\U0001F440", "discern"), ("\U0001F4DD", "grievance"), ("⚖️", "accusation"),
               ("✨", "flawless"), ("\U0001F5E3️", "counsel")],
        remember="Sharp observation and reasoning are true wisdom.",
        pick=[("The four men were travelling to Ujjain / Delhi.", "Ujjain"),
              ("They worked out details of a lost camel / horse.", "camel"),
              ("The merchant accused them of stealing / buying it.", "stealing"),
              ("The King made them his advisers / guards.", "advisers")],
        blanks=[("\U0001F43E", "The men studied the %s left by the camel.", "tracks"),
                ("\U0001F441️", "They said the camel was blind in one %s.", "eye"),
                ("\U0001F451", "The %s cleared them of the merchant's charge.", "King"),
                ("\U0001F31F", "Impressed, the King made them his %s.", "advisers")],
        ask=[("How did the men know so much about the camel?", "By carefully reading its <b>tracks</b> and the signs on the road."),
             ("Why did the merchant accuse them?", "He thought only <b>thieves</b> could know so much about his lost camel."),
             ("What reward did the King give them?", "He made them his <b>advisers</b>.")]),
    4: dict(  # A Tale of Valour (Major Somnath Sharma)
        teach="This is the story of Major Somnath Sharma, India's first Param Vir Chakra awardee. In November "
              "1947, with his arm in plaster, he led about 90 soldiers of the Kumaon Regiment against some 500 "
              "enemy raiders near Badgam to save the Srinagar airport. Refusing to withdraw, he fought to the "
              "last; though he was killed by a mortar shell, his men held on and saved Srinagar for India.",
        points=[("\U0001F396️", "Major Somnath Sharma led 90 men against 500 raiders at Badgam."),
                ("\U0001F4AA", "Though injured, he refused to withdraw and fought on."),
                ("\U0001F64F", "He was killed by a mortar shell while helping load a gun."),
                ("\U0001F1EE\U0001F1F3", "His sacrifice saved Srinagar and won India's first Param Vir Chakra.")],
        words=[("\U0001F94A", "valour"), ("\U0001F6B6", "infiltrators"), ("\U0001F4AA", "resolute"),
               ("\U0001F529", "tenacity"), ("\U0001F31F", "unparalleled"), ("\U0001F440", "conspicuous"),
               ("\U0001F396️", "posthumously"), ("\U0001F52B", "ammunition")],
        remember="True courage means doing one's duty, whatever the cost.",
        pick=[("The battle took place at Badgam near Srinagar / Delhi.", "Srinagar"),
              ("Major Sharma led about 90 / 900 soldiers.", "90"),
              ("He won the Param Vir Chakra / Padma Shri.", "Param Vir Chakra"),
              ("The award was given posthumously / in person.", "posthumously")],
        blanks=[("\U0001F396️", "Major Somnath Sharma belonged to the %s Regiment.", "Kumaon"),
                ("\U0001FA79", "His left hand was in %s during the battle.", "plaster"),
                ("\U0001F6D1", "He said he would not %s an inch.", "withdraw"),
                ("\U0001F1EE\U0001F1F3", "He was India's first %s Chakra awardee.", "Param Vir")],
        ask=[("Who was Major Somnath Sharma?", "India's <b>first Param Vir Chakra</b> awardee."),
             ("What were his famous last words about?", "That he would <b>not withdraw an inch</b> but fight to the last."),
             ("Why is he remembered?", "For his <b>courage and sacrifice</b> that saved Srinagar.")]),
    5: dict(  # Somebody's Mother (poem, Mary Dow Brine)
        teach="On a cold, snowy winter day an old, poor woman waits a long time to cross a busy street. A crowd "
              "of schoolboys rush past without helping her. Then the merriest boy of the group gently offers his "
              "arm and guides her safely across. He does it thinking that one day someone might help his own "
              "mother. That night the grateful woman prays for the kind boy.",
        points=[("\U0001F475", "An old woman waits long to cross a busy, snowy street."),
                ("\U0001F3C3", "A crowd of schoolboys rush past without helping."),
                ("\U0001F91D", "The merriest boy gently guides her safely across."),
                ("\U0001F64F", "That night she prays for the kind boy.")],
        words=[("\U0001F9E5", "ragged"), ("\U0001F465", "throng"), ("\U0001F442", "heeded"),
               ("\U0001F647", "meek"), ("\U0001F3C3", "hastened"), ("\U0001F7E4", "trembling"),
               ("\U0001F60C", "content"), ("\U0001F91D", "lend a hand")],
        remember="A small act of kindness can mean the world to someone.",
        pick=[("The old woman waited to cross the street / river.", "street"),
              ("The weather was snowy / sunny.", "snowy"),
              ("A kind boy / man helped her across.", "boy"),
              ("The poem's theme is kindness and empathy / adventure.", "kindness and empathy")],
        blanks=[("\U0001F475", "The old woman was ragged, old and %s.", "grey"),
                ("❄️", "The street was wet with recent %s.", "snow"),
                ("\U0001F91D", "The boy helped her %s the street.", "cross"),
                ("\U0001F64F", "At night the woman %s for the boy.", "prayed")],
        ask=[("Why did the old woman stand so long at the crossing?", "She was <b>old and frail</b> and afraid to cross alone."),
             ("How was the kind boy different from the others?", "He stopped to <b>help her</b> while the rest rushed past."),
             ("Why did the boy help her?", "Because she was <b>somebody's mother</b>, like his own.")]),
    6: dict(  # Verghese Kurien — I Too Had A Dream (letter)
        teach="In a letter to his grandson Siddharth, Dr. Verghese Kurien explains why writing is more lasting "
              "than a phone call and why he chose a life of service to India's dairy farmers in Anand instead of "
              "easier careers. He writes about integrity, responsibility and contributing to the common good, and "
              "hopes his grandson's generation will work for the larger good of the country.",
        points=[("✉️", "Dr. Kurien writes a letter to his grandson Siddharth."),
                ("\U0001F42E", "He chose to serve dairy farmers in Anand, Gujarat."),
                ("\U0001F499", "He values integrity, honesty and the common good."),
                ("\U0001F31F", "He hopes the young will work for the larger good.")],
        words=[("⏳", "fleeting"), ("\U0001F60C", "abiding"), ("\U0001F647", "humility"),
               ("\U0001F91D", "integrity"), ("\U0001F4AD", "envisioned"), ("\U0001F9D8", "poise"),
               ("\U0001F517", "correlation"), ("\U0001F4D6", "musings")],
        remember="True reward comes from honest service to others.",
        pick=[("Dr. Kurien wrote a letter / email to his grandson.", "letter"),
              ("He worked for dairy farmers in Anand / Delhi.", "Anand"),
              ("He calls integrity the most important value / wealth.", "value"),
              ("He received the Padma Vibhushan in 1999 / 2009.", "1999")],
        blanks=[("✉️", "Dr. Kurien wrote to his %s, Siddharth.", "grandson"),
                ("\U0001F42E", "He served the %s farmers of Anand.", "dairy"),
                ("\U0001F91D", "He says being honest to yourself is %s.", "integrity"),
                ("\U0001F396️", "He received the Padma %s in 1999.", "Vibhushan")],
        ask=[("Why did Dr. Kurien prefer writing to phone calls?", "Writing can be <b>treasured and re-read</b> for years."),
             ("What career did he choose?", "Serving India's <b>dairy farmers</b> in Anand."),
             ("Which value does he call the most important?", "<b>Integrity</b> — being honest to yourself.")]),
    7: dict(  # The Case of the Fifth Word (detective story, Donald J. Sobol)
        teach="Encyclopedia (Leroy) Brown is a young boy whose head is full of facts; he helps his father, the "
              "Chief of Police, solve mysteries. A man named Nolan, suspected with Davenport of a jewellery "
              "robbery, dies and leaves a coded note of four words — Nom, Utes, Sweden, Hurts. Encyclopedia works "
              "out that they stand for Monday to Thursday; the missing fifth word is Fir (Friday), so the "
              "jewellery is hidden under the fir tree.",
        points=[("\U0001F50D", "Encyclopedia Brown helps his father solve mysteries."),
                ("\U0001F48E", "A dying man leaves a four-word coded note."),
                ("\U0001F4C5", "The words stand for Monday, Tuesday, Wednesday, Thursday."),
                ("\U0001F332", "The missing fifth word is ‘Fir’ — the jewellery is under the fir tree.")],
        words=[("\U0001F3F7️", "nickname"), ("\U0001F977", "hold-ups"), ("\U0001F4A1", "hunch"),
               ("\U0001F4B0", "loot"), ("⚖️", "testify"), ("\U0001F4DC", "will"),
               ("\U0001F524", "code"), ("\U0001F52E", "foreseen")],
        remember="Careful thinking can crack even the trickiest code.",
        pick=[("Encyclopedia's real name was Leroy / Nolan.", "Leroy"),
              ("His father was the Chief of Police / a lawyer.", "Chief of Police"),
              ("The code's words stood for days / months.", "days"),
              ("The hidden fifth word was Fir / Sun.", "Fir")],
        blanks=[("\U0001F50D", "Everyone called Leroy by his nickname, %s.", "Encyclopedia"),
                ("\U0001F48E", "Nolan and Davenport hid the stolen %s.", "jewellery"),
                ("\U0001F4C5", "The four code words stood for %s of the week.", "days"),
                ("\U0001F332", "The fifth word, Fir, meant %s.", "Friday")],
        ask=[("Who solved the case of the fifth word?", "<b>Encyclopedia (Leroy) Brown</b>."),
             ("What did the four words really stand for?", "The <b>days of the week</b> (Monday to Thursday)."),
             ("Where was the jewellery hidden?", "Under the <b>fir tree</b> — the fifth word, Friday.")]),
    8: dict(  # The Magic Brush of Dreams (narrative poem)
        teach="Gopi is a poor village girl who is given a magic brush by a stranger, who tells her to paint only "
              "for the poor. Whatever she paints becomes real, so she paints useful things for the villagers. A "
              "greedy Zamindar orders her to paint him a fortress and jewels; she refuses and is jailed. She "
              "paints a horse to escape and a wide river to stop him, scares him off with the threat of a beast, "
              "and then celebrates with the villagers.",
        points=[("\U0001F58C️", "A stranger gives Gopi a magic brush to help the poor."),
                ("\U0001F963", "Whatever she paints — khichdi, shawls — becomes real."),
                ("\U0001F3F0", "A greedy Zamindar orders her to paint him treasures."),
                ("\U0001F40E", "She escapes, scares him off, and celebrates with the village.")],
        words=[("\U0001F646", "comply"), ("\U0001F4E2", "bellows"), ("✊", "seize"),
               ("\U0001F40E", "gallop"), ("\U0001F389", "triumphant"), ("\U0001F6E4️", "winding"),
               ("\U0001F3F0", "fortress"), ("\U0001F3C6", "victory")],
        remember="True power is used to help others, not for greed.",
        pick=[("Gopi was told to paint only for the poor / rich.", "poor"),
              ("Whatever Gopi painted became real / vanished.", "real"),
              ("The Zamindar wanted a fortress / garden.", "fortress"),
              ("Gopi painted a river to stop / help the Zamindar.", "stop")],
        blanks=[("\U0001F58C️", "A stranger gave Gopi a %s brush.", "magic"),
                ("\U0001F963", "Her first painting was a bowl of %s.", "khichdi"),
                ("\U0001F3F0", "The greedy Zamindar wanted a grand %s.", "fortress"),
                ("\U0001F40E", "Gopi painted a %s to escape from prison.", "horse")],
        ask=[("What was special about Gopi's brush?", "Whatever she painted <b>became real</b>."),
             ("Why did Gopi refuse the Zamindar?", "She had sworn to use the brush only to <b>help the poor</b>."),
             ("How did Gopi stop the Zamindar?", "She painted a <b>wide river</b> and threatened to paint a beast.")]),
    9: dict(  # Spectacular Wonders (informational text)
        teach="This text describes seven amazing natural phenomena of India: the Valley of Flowers in "
              "Uttarakhand, the living root bridges of Meghalaya, the Lonar meteorite crater lake in Maharashtra, "
              "the gravity-defying Magnetic Hills of Ladakh, the glowing bioluminescent waters of Kerala, the "
              "Sundarbans mangrove forest, and the disappearing sea at Chandipur Beach in Odisha.",
        points=[("\U0001F33C", "The Valley of Flowers blooms with about 600 species of flowers."),
                ("\U0001F309", "Meghalaya's living root bridges are grown, not built."),
                ("☄️", "The Lonar lake sits in a meteorite crater."),
                ("\U0001F30A", "Chandipur's sea disappears and reappears with the tides.")],
        words=[("\U0001F52E", "mystifying"), ("\U0001F440", "spectacle"), ("\U0001F33A", "exotic"),
               ("\U0001F3C5", "feats"), ("\U0001F3E1", "indigenous"), ("\U0001F5FB", "colossal"),
               ("✨", "bioluminescence"), ("\U0001F9E9", "enigmatic")],
        remember="Nature's wonders amaze and spark our imagination.",
        pick=[("The living root bridges are found in Meghalaya / Kerala.", "Meghalaya"),
              ("The Lonar crater was formed by a meteorite / volcano.", "meteorite"),
              ("The Magnetic Hill makes cars seem to roll uphill / sink.", "uphill"),
              ("Glowing waters are caused by bioluminescence / pollution.", "bioluminescence")],
        blanks=[("\U0001F33C", "The Valley of %s is in Uttarakhand.", "Flowers"),
                ("\U0001F309", "Meghalaya's bridges are made of living %s.", "roots"),
                ("\U0001F30A", "At Chandipur the %s disappears with the tide.", "sea"),
                ("\U0001F405", "The Sundarbans is home to the Bengal %s.", "tiger")],
        ask=[("How are the living root bridges made?", "From the <b>intertwined living roots</b> of trees, grown over years."),
             ("What formed the Lonar Crater Lake?", "A <b>meteorite</b> that crashed into the Earth."),
             ("What is special about Chandipur Beach?", "The <b>sea disappears and reappears</b> with the tides.")]),
    10: dict(  # The Cherry Tree (prose, Ruskin Bond)
        teach="When Rakesh is six, he plants a cherry seed in his grandfather's garden in the Mussoorie hills. "
              "Over the years the little tree survives a goat, a grass-cutter's scythe, snow and insects, growing "
              "taller as Rakesh grows up. Finally it blossoms and bears fruit. Watching the tree he grew from one "
              "seed, Rakesh wonders if this is what it feels like to be God.",
        points=[("\U0001F352", "Rakesh plants a cherry seed in Grandfather's garden."),
                ("\U0001F331", "The tree survives a goat, a scythe, snow and insects."),
                ("\U0001F338", "After a few years it blossoms and bears fruit."),
                ("\U0001F333", "Rakesh grows up along with the tree he planted.")],
        words=[("\U0001F915", "stunted"), ("\U0001F32B️", "yielding"), ("\U0001F60B", "tang"),
               ("\U0001F9CE", "haunches"), ("\U0001F6B6", "plodded"), ("\U0001F33E", "scythe"),
               ("\U0001F343", "foliage"), ("\U0001FA91", "reclining")],
        remember="With care and patience, one small seed can grow into a tree.",
        pick=[("Rakesh planted a cherry / mango seed.", "cherry"),
              ("He lived with his grandfather in Mussoorie / Shimla.", "Mussoorie"),
              ("A goat ate the tree's leaves / fruit.", "leaves"),
              ("The tree was special because they planted / bought it.", "planted")],
        blanks=[("\U0001F352", "Rakesh pressed the cherry %s into the soil.", "seed"),
                ("\U0001F410", "A %s entered the garden and ate the leaves.", "goat"),
                ("\U0001F338", "Years later the tree had a pink %s.", "blossom"),
                ("\U0001F333", "The tree was special because they %s it themselves.", "planted")],
        ask=[("Where did Rakesh plant the cherry seed?", "In his <b>grandfather's garden</b> in Mussoorie."),
             ("What dangers did the young tree survive?", "A goat, a <b>grass-cutter's scythe</b>, snow and insects."),
             ("Why was the tree special to them?", "Because they had <b>planted it themselves</b>.")]),
    11: dict(  # Harvest Hymn (poem, Sarojini Naidu)
        teach="This hymn by Sarojini Naidu is a song of thanks sung at harvest time. The men praise Surya (the "
              "Sun) and Varuna (the Rain) for prospering their fields; the women praise Prithvi (the Earth), the "
              "mother who feeds them; and all voices together praise Brahma, the Lord of the Universe, offering "
              "their lives and labour and seeking his blessings, wisdom and care.",
        points=[("\U0001F31E", "The men thank Surya (Sun) and Varuna (Rain) for the crops."),
                ("\U0001F30D", "The women thank Prithvi (Earth), the mother who feeds all."),
                ("\U0001F64F", "All voices praise Brahma, the Lord of the Universe."),
                ("\U0001F33E", "They offer songs, garlands and their labour as tribute.")],
        words=[("\U0001F381", "munificent"), ("\U0001F33E", "bounty"), ("\U0001F490", "tribute"),
               ("☀️", "radiance"), ("\U0001F4AA", "omnipotent"), ("\U0001F3FA", "opulent"),
               ("\U0001F91D", "succour"), ("\U0001F549️", "ineffable")],
        remember="Harvest time is a time to thank nature and the divine.",
        pick=[("The men praise Surya, the Sun / Moon.", "Sun"),
              ("The women praise Prithvi, the Earth / Sky.", "Earth"),
              ("The poem is sung at harvest / wedding time.", "harvest"),
              ("A hymn is a song of praise / sorrow.", "praise")],
        blanks=[("\U0001F31E", "The men hail %s, the lord of the harvest.", "Surya"),
                ("\U0001F327️", "They praise %s for sending rain and dew.", "Varuna"),
                ("\U0001F30D", "The women call %s a sweet, omnipotent mother.", "Prithvi"),
                ("\U0001F33E", "They offer songs and %s as tribute.", "garlands")],
        ask=[("Who is thanked by the women in the poem?", "<b>Prithvi</b>, the Earth, their mother."),
             ("What do the people offer as tribute?", "Their <b>songs, garlands and labour</b>."),
             ("Why is the poem called a hymn?", "It is a <b>song of praise and thanks</b> to the divine.")]),
    12: dict(  # Waiting for the Rain (story, Kamakshi Balasubramanian)
        teach="Velu, a hard-working farmer, is worried because the rains have failed and his land lies cracked "
              "and bare. Neither astrologers nor the weather office can help. Resting under a tree, he meets a wise "
              "old woman who tells him the land, like a person, also needs rest; the drought lets the tired earth "
              "rest and come back fresh. As Velu walks home understanding this, the clouds gather and the rain "
              "finally comes.",
        points=[("\U0001F33E", "Farmer Velu waits anxiously for the rains that fail to come."),
                ("\U0001F3E2", "Neither astrologers nor the weather office can help him."),
                ("\U0001F475", "A wise old woman says the land, like people, needs rest."),
                ("\U0001F327️", "As Velu understands, the clouds gather and rain comes.")],
        words=[("\U0001F7E5", "crimson"), ("\U0001F35E", "crusted"), ("\U0001F614", "forlorn"),
               ("\U0001F61E", "dejected"), ("\U0001F5E3️", "consultations"), ("\U0001F501", "ceaseless"),
               ("\U0001F622", "bitterly"), ("✨", "sparkled")],
        remember="Even the hard-working earth needs time to rest.",
        pick=[("Velu is a farmer / fisherman.", "farmer"),
              ("His land was cracked because of drought / flood.", "drought"),
              ("The old woman said the land needs rest / water.", "rest"),
              ("At the end, it finally rained / snowed.", "rained")],
        blanks=[("\U0001F33E", "Velu waited and hoped for the %s.", "rain"),
                ("\U0001F3E2", "He even visited the %s office in the city.", "weather"),
                ("\U0001F475", "The old woman said the %s needs rest too.", "land"),
                ("\U0001F327️", "At last the %s gathered and rain came.", "clouds")],
        ask=[("Why was Velu so worried?", "The <b>rains had failed</b> and his land lay cracked and bare."),
             ("What did the old woman teach him?", "That the <b>land, like people, needs rest</b>."),
             ("How does the story end?", "The <b>rain finally comes</b> and Velu runs home happy.")]),
    13: dict(  # Feathered Friend (science fiction, Arthur C. Clarke)
        teach="On a space station, the construction worker Sven secretly keeps a pet canary, Claribel, who soon "
              "learns to fly in zero gravity and becomes everyone's pet. One ‘morning’ Claribel is found fainted. "
              "The narrator suddenly remembers that miners once carried canaries to warn of bad air — and realises "
              "the air purifier has failed and an alarm did not go off. The little bird's faint saves the whole "
              "crew.",
        points=[("\U0001F424", "Sven secretly keeps a pet canary, Claribel, in the space station."),
                ("\U0001FAB6", "Claribel learns to fly in zero gravity and becomes everyone's pet."),
                ("\U0001F61F", "One morning she is found fainted from bad air."),
                ("\U0001F6A8", "Like a miner's canary, she warns the crew and saves their lives.")],
        words=[("\U0001F4AA", "wiry"), ("\U0001F3D7️", "girders"), ("\U0001F9E9", "dovetailed"),
               ("\U0001F45A", "garbs"), ("\U0001F424", "canary"), ("\U0001F910", "concealing"),
               ("\U0001F634", "sluggish"), ("❓", "inexplicable")],
        remember="Even a tiny creature can save many lives.",
        pick=[("Claribel was a canary / parrot.", "canary"),
              ("The story is set on a space station / ship.", "space station"),
              ("Claribel fainted because of bad air / cold.", "bad air"),
              ("Miners used canaries to warn of gas / rain.", "gas")],
        blanks=[("\U0001F424", "Sven kept a pet canary named %s.", "Claribel"),
                ("\U0001FAB6", "Claribel could fly easily in zero %s.", "gravity"),
                ("\U0001F6A8", "The second %s circuit was not connected.", "alarm"),
                ("\U0001F637", "The air %s had frozen up.", "purifier")],
        ask=[("Who was Claribel?", "Sven's pet <b>canary</b> on the space station."),
             ("Why did Claribel faint?", "Because of <b>bad air</b> — the air purifier had failed."),
             ("How did Claribel save the crew?", "Like a <b>miner's canary</b>, her faint warned them in time.")]),
    14: dict(  # Magnifying Glass (poem, Walter de la Mare)
        teach="In this poem the speaker marvels at the wonders a magnifying glass reveals. Through its round lens "
              "a scrap of chalk shows countless shells, an inch of moss looks like a forest, and a drop of water "
              "seems like a hive of bees. The poet watches a spider spin its web and imagines that, with lenses "
              "like these, one could almost walk on the moon. The poem celebrates the magic of close observation.",
        points=[("\U0001F50E", "A magnifying glass makes tiny things look marvellous."),
                ("\U0001F41A", "A scrap of chalk shows countless shells."),
                ("\U0001F577️", "The poet watches a spider spin its web-silk."),
                ("\U0001F31D", "With lenses, even the moon seems within reach.")],
        words=[("\U0001F522", "myriad"), ("\U0001F9FE", "scrap"), ("\U0001F91A", "deft"),
               ("\U0001F577️", "spinnerets"), ("\U0001F3C6", "surpass"), ("✨", "marvellous"),
               ("\U0001F578️", "woven"), ("\U0001F615", "stumble")],
        remember="Looking closely turns the ordinary into the wonderful.",
        pick=[("The poem is about a magnifying glass / telescope.", "magnifying glass"),
              ("An inch of moss looks like a forest / field.", "forest"),
              ("The poet watches a spider / bee at work.", "spider"),
              ("The tone of the poem is wonder and curiosity / sadness.", "wonder and curiosity")],
        blanks=[("\U0001F50E", "The round %s makes magic talk.", "glass"),
                ("\U0001F41A", "A scrap of chalk shows a myriad of %s.", "shells"),
                ("\U0001F577️", "The spider spins web-silk from its %s.", "spinnerets"),
                ("\U0001F31D", "With lenses the %s seems within reach.", "moon")],
        ask=[("What does the magnifying glass do in the poem?", "It makes <b>tiny things look marvellous</b>."),
             ("What does an inch of moss look like through it?", "A whole <b>forest</b> of flowers and trees."),
             ("What does the poem celebrate?", "The wonder of <b>close observation</b>.")]),
    15: dict(  # Bibha Chowdhuri (biography)
        teach="Bibha Chowdhuri, born in 1913 in Kolkata, was India's first woman physicist. In a male-dominated "
              "field she studied cosmic rays and subatomic particles, worked under Nobel Laureate Patrick "
              "Blackett, and was even nominated for a Nobel Prize by Erwin Schrödinger. Though she received no "
              "awards in her lifetime and was long forgotten, in 2019 a star was named ‘Bibha’ (meaning ‘beam of "
              "light’) in her honour, and she now inspires India's women scientists.",
        points=[("\U0001F52C", "Bibha Chowdhuri was India's first woman physicist."),
                ("✨", "She studied cosmic rays and subatomic particles."),
                ("\U0001F3C5", "Schrödinger nominated her for a Nobel Prize."),
                ("⭐", "A star in Leo is now named ‘Bibha’ — ‘beam of light’.")],
        words=[("\U0001F9ED", "trailblazers"), ("⚖️", "equitable"), ("\U0001F4AA", "persistence"),
               ("\U0001F535", "periphery"), ("\U0001F44F", "acclaim"), ("\U0001F529", "tenacity"),
               ("\U0001F916", "autonomous"), ("\U0001F31F", "luminaries")],
        remember="Hard work and persistence light the path for others.",
        pick=[("Bibha Chowdhuri was a physicist / chemist.", "physicist"),
              ("She studied cosmic rays / ocean waves.", "cosmic rays"),
              ("A star / planet was named ‘Bibha’.", "star"),
              ("‘Bibha’ means beam of light / falling star.", "beam of light")],
        blanks=[("\U0001F52C", "Bibha Chowdhuri was India's first woman %s.", "physicist"),
                ("✨", "She researched %s rays and subatomic particles.", "cosmic"),
                ("\U0001F3C5", "%s nominated her for a Nobel Prize.", "Schrödinger"),
                ("⭐", "In 2019 a %s was named ‘Bibha’ in her honour.", "star")],
        ask=[("Why is Bibha Chowdhuri called a pioneer?", "She was <b>India's first woman physicist</b>."),
             ("What does the name ‘Bibha’ mean?", "<b>Beam of light</b>."),
             ("How is she honoured today?", "A <b>star</b> in the constellation Leo is named after her.")]),
}

SUMMARY, QBANK = sheets("class8_english", DATA, "en")
