"""Class 7 Social Science — "Exploring Society: India and Beyond" (English,
Part 2): illustrated solution cards.

Same house style as class7_sst.py (the Part 1 twin) and class6_sst.py. Every
answer is checked against the official NCERT pages (gees2 series, Reprint
2026-27) that were downloaded and read. The "Questions and activities",
"Let's Explore" and "Think About It" exercises are the source of truth;
questions that depend on the student's own place, observation, discussion or
project work are marked own(...) instead of inventing an answer. Matching cards
use the chapter's own "Match the following" exercise where one exists (Chapters
1, 3 and 4); for the other chapters a short review match drawn from the chapter
facts is given.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Indian farming and its ancient roots", "2 to 5",
        do("\U0001F33E", "Answer about Indian agriculture and its history."),
        answers((("What does the word 'agriculture' broadly cover?", key("farming, animal husbandry, forestry") + " and " + key("horticulture") + "; the word is from the Latin agri ('field') and cultura ('to cultivate')"),
                 ("How important is agriculture to India today?", "it gives about " + key("18% of the GDP") + " and the livelihood of nearly " + key("46% of working people") + "; over " + key("75% of farm workers are women")),
                 ("How far back does Indian farming go?", "rice was grown in the Ganga plain by the " + key("7th–8th millennium BCE") + "; " + key("barley and wheat") + " were the Harappans' staple crops"),
                 ("Which ancient texts describe farming?", "Kauṭilya's " + key("Arthaśhāstra") + ", Surapāla's " + key("Vṛikṣhāyurveda") + ", Varāhamihira's Bṛihatsamhitā and the " + key("Kṛiṣhi Parāśhara")))),
        tip("A woman's work:", "in rural India more than three-quarters of the people working in farming are women, doing everything from sowing to threshing.")))
    s.append(card(2, "Climate, seasons and soils", "6 to 13",
        do("\U0001F324️", "Answer about seasons, the monsoon and soil."),
        answers((("Name India's three cropping seasons.", key("kharif") + " (monsoon crops), " + key("rabi") + " (winter crops) and " + key("zaid") + " (summer crops) — Arabic names used since Mughal times"),
                 ("Which monsoon brings the kharif rains?", "the " + key("southwest monsoon") + ", from June to September"),
                 ("Into how many agroclimatic zones is India divided?", key("15 agroclimatic zones")),
                 ("Name the six major soil types of India.", key("alluvial, black, red, laterite, desert") + " and " + key("mountain / alpine") + " soil"),
                 ("Why is alluvial soil so fertile?", "rivers deposit nutrient-rich " + key("silt") + " (mud, sand and fine particles) carried down from the mountains"))),
        tip("Cotton soil:", "black soil, formed from volcanic rock, holds moisture well and is especially good for cotton.")))
    s.append(card(3, "Water, seeds and new ways of farming", "15 to 26",
        do("\U0001F4A7", "Answer about irrigation, the Green Revolution and more."),
        answers((("What are the two main kinds of irrigation?", key("rain-fed") + " farming (relying only on rainfall) and " + key("irrigated") + " farming (water supplied by artificial means)"),
                 ("Name a traditional and a modern irrigation method.", "traditional: " + key("phad systems") + " (Maharashtra) and " + key("bamboo drip irrigation") + " (northeast); modern: " + key("drip and sprinkler") + " irrigation"),
                 ("What was the Green Revolution?", "the 1960s–70s drive using " + key("high-yielding seeds") + ", more irrigation, chemical fertilisers and machines that made India " + key("self-sufficient in food grains") + " (led by M.S. Swaminathan)"),
                 ("Which is India's first fully organic state?", key("Sikkim") + " — it banned chemical fertilisers and pesticides in 2014"),
                 ("How does the government help farmers?", "cheaper electricity, crop insurance (" + key("Pradhan Mantri Fasal Bima Yojana") + "), buying crops at fair prices, and research and training"))),
        tip("A balance:", "sustainable farming blends the productivity of modern technology with the eco-friendly wisdom of traditional practices.")))
    s.append(card(4, "Questions and activities", "27, 28",
        do("\U0001F9E9", "Answer the chapter questions and match the terms."),
        answers((("Why do Kerala farmers grow rice while Punjab farmers grow wheat? (Q1)", "Kerala's heavy rain suits " + key("rice") + "; Punjab's drier climate and alluvial soil suit " + key("wheat") + " — if swapped, neither crop would thrive, as each needs its own soil, water and climate"),
                 ("Why do certain crops thrive only in certain regions? (Q3)", "because their growth depends on the " + key("soil, climate, water and terrain") + " of that place"),
                 ("How has modern technology helped farmers? (Q4)", key("high-yielding seeds") + ", tractors and harvesters, drip and sprinkler irrigation, cold storage, and digital weather and market information"))),
        match([("\U0001F327️", "Kharif crops"), ("❄️", "Rabi crops"), ("\U0001F30A", "Alluvial soil"), ("⛰️", "Terrace farming"), ("\U0001F3D4️", "Alpine soil"), ("☀️", "Zaid crops")],
              [("", "Crops grown in the monsoon"), ("", "Crops grown in winter"), ("", "Rich soil deposited by rivers"), ("", "Farming on hillside steps"), ("", "Thin, rough, rocky mountain soil"), ("", "Crops grown in summer")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        own("Questions 5, 6, 7, 8, 9 and 10 (a note on sustainable farming, the challenges farmers face, the debate on traditional vs modern irrigation, an essay on farming in the future, the group project on the Ganga basin, and spotting ancient crops in your home) are for your own writing, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "India's neighbourhood and her largest neighbours", "30 to 36",
        do("\U0001F5FA️", "Answer about India's borders, China and Pakistan."),
        answers((("Who is a maritime neighbour?", "a country linked to another by a " + key("shared sea or ocean") + ", even without a land border — such as " + key("Sri Lanka and the Maldives")),
                 ("How long are India's land border and coastline?", "a land boundary of over " + key("15,100 km") + " and a coastline of about " + key("11,100 km")),
                 ("What cultural link joins India and China?", key("Buddhism") + ", which reached China around the 1st century CE; monks like Faxian and Xuanzang came to India, and Bodhidharma and Kumārajīva carried teachings to China"),
                 ("What is the Kartarpur Corridor?", "a " + key("visa-free crossing") + " letting Indian pilgrims visit the Gurdwara Darbar Sahib in Pakistan, the resting place of " + key("Guru Nānak") + " (opened in 2019)"))),
        tip("A shared past:", "even the tense India–Pakistan border is a symbol of a shared heritage of languages, food, music and festivals.")))
    s.append(card(2, "Neighbours across land", "36 to 45",
        do("\U0001F3D4️", "Answer about Bangladesh, Nepal, Bhutan, Myanmar and Afghanistan."),
        answers((("How were Bangladesh and India linked?", "by a common history (Bangladesh was born in " + key("1971") + ") and language (" + key("Bangla") + "); they jointly protect the " + key("Sundarban") + " mangrove forest"),
                 ("What is India and Nepal's 'open border'?", "citizens may cross " + key("without a passport or visa") + ", shaped by the 1950 Treaty of Peace and Friendship, so people move freely for work, study and worship"),
                 ("What is Bhutan called, and what links it to India?", "'Drukyul', the " + key("Land of the Thunder Dragon") + "; shared Buddhism and " + key("hydroelectric power") + " cooperation (Guru Padmasambhava brought Vajrayāna there in the 8th century CE)"),
                 ("Why is Myanmar important to India?", "it is India's " + key("gateway to Southeast Asia") + ", joined by land and by the Bay of Bengal"),
                 ("What is SAARC?", "the " + key("South Asian Association for Regional Cooperation") + " (1985) — India with Afghanistan, Bangladesh, Bhutan, the Maldives, Nepal, Pakistan and Sri Lanka"))),
        tip("Three schools of Buddhism:", "Theravāda, Mahāyāna and Vajrayāna all grew in India and spread to her neighbours.")))
    s.append(card(3, "Neighbours across the sea", "45 to 59",
        do("\U0001F30A", "Answer about India's maritime neighbours."),
        answers((("Which is India's nearest maritime neighbour?", key("Sri Lanka") + ", across the Palk Strait — only about 32 km away; Buddhism reached it in the 3rd century BCE through Aśhoka's children Mahendra and Sanghamitrā"),
                 ("How does the Maldives show Indian influence?", "its language " + key("Dhivehi") + " borrows from Sanskrit, Tamil and Malayalam; India was the first to aid it after the 2004 tsunami and the 2014 water crisis"),
                 ("How did Indian culture shape Thailand?", "place-names echo India — " + key("Dvāravatī") + " (from Dvārakā) and " + key("Ayutthayā") + " (from Ayodhyā); its kings are all titled 'Rāma'"),
                 ("What famous Indian-style monuments stand abroad?", "the " + key("Borobudur Stūpa") + " in Indonesia (the world's largest Buddhist monument, shaped like a mandala)"),
                 ("Why is Oman called the 'Land of Copper'?", "Harappan traders about 5,000 years ago brought back " + key("copper ingots") + " from Oman to the Indus-Sarasvatī cities"))),
        tip("A warning shared:", "after the 2004 tsunami, India set up the Indian Tsunami Early Warning Centre in Hyderabad to alert neighbouring countries too.")))
    s.append(card(4, "Questions and activities", "60",
        do("\U0001F9E9", "Answer the chapter questions and match the neighbours."),
        answers((("Explain who a maritime neighbour is, with two examples. (Q1)", "a country joined to India by a " + key("shared sea") + " rather than a land border — for example " + key("Sri Lanka and the Maldives")),
                 ("How has Buddhism created links with India's neighbours? (Q2)", "it spread from India to " + key("China, Sri Lanka, Bhutan, Thailand and Indonesia") + " through monks, pilgrims and texts, leaving shared sites and ideas"),
                 ("'Being neighbours is not just about geography.' Explain. (Q4)", "neighbours are also joined by " + key("culture, trade, faith and cooperation") + " — as the India–Nepal open border and tsunami-warning network show"))),
        match([("\U0001F1F1\U0001F1F0", "Sri Lanka"), ("\U0001F1E7\U0001F1F9", "Bhutan"), ("\U0001F1F2\U0001F1FB", "Maldives"), ("\U0001F1F4\U0001F1F2", "Oman")],
              [("", "Across the Palk Strait, ~32 km away"), ("", "Land of the Thunder Dragon"), ("", "A nation of over 1,100 islets"), ("", "The 'Land of Copper'")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        own("Questions 3, 5, 6, 7 and 8 (the India–Nepal open-border policy, the ways India has helped smaller neighbours, how shared challenges become cooperation, redrawing 'borders of friendship', and the blank-map activities) are for your own explanation, map work and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Harṣhavardhana and the Chinese pilgrim", "63 to 67",
        do("\U0001F451", "Answer about the great king of Kannauj and Xuanzang."),
        answers((("Who was Harṣhavardhana, and from where did he rule?", "a powerful king who took the throne in " + key("606 CE") + " at " + key("Kannauj") + " (Kānyakubja); he belonged to the Puṣhyabhūti (Vardhana) dynasty"),
                 ("What was Harṣha besides a ruler?", "a fine " + key("poet and dramatist") + " who patronised Bāṇabhaṭṭa, author of the Harṣhacharita and Kādambarī (one of the world's first novels)"),
                 ("Who was Xuanzang?", "a " + key("Chinese pilgrim") + " who travelled in India from " + key("630 to 644 CE") + ", visiting Buddhist sites and carrying back over 600 Sanskrit manuscripts"),
                 ("What did Harṣha do every five years at Prayāga?", "he held a grand assembly and " + key("gave away much of his wealth") + " to Buddhists, Brahmins and the poor"))),
        tip("Checked in the south:", "Harṣha's push beyond the Narmada was stopped by Pulakeśhin II of the Chālukyas.")))
    s.append(card(2, "The struggle for Kannauj and the kingdoms of the north", "67 to 75",
        do("\U0001F3DB️", "Answer about the Tripartite Struggle and its powers."),
        answers((("Which three powers fought the 'Tripartite Struggle' over Kannauj?", "the " + key("Pālas") + " (east), the " + key("Gurjara-Pratīhāras") + " (west) and the " + key("Rāṣhṭrakūṭas") + " (Deccan)"),
                 ("What was Vikramaśhilā?", "a great Pāla " + key("university") + " founded by Dharmapāla, with six colleges and about 3,000 scholars; a " + key("dvārapaṇḍita") + " ('scholar gatekeeper') tested every student"),
                 ("What did the Rāṣhṭrakūṭa king Krishna I build?", "the " + key("Kailaśhanātha temple") + " at Ellora — the largest rock-cut temple in India, carved from a hillside"),
                 ("Who wrote the history of Kashmir, and in which work?", key("Kalhaṇa") + ", in his 12th-century Sanskrit poem " + key("Rājatarangiṇī") + " ('River of Kings')"),
                 ("Who was Ādi Śhankarāchārya?", "the 8th-century teacher of " + key("advaita vedānta") + " who set up four maṭhas at Badrinath, Puri, Dwarka and Sringeri"))),
        tip("Chosen by the people:", "the first Pāla king, Gopāla, was selected by the people around 750 CE to end the disorder in Bengal.")))
    s.append(card(3, "The south, society and the invasions", "76 to 93",
        do("\U0001F30A", "Answer about the southern kingdoms, culture and foreign invaders."),
        answers((("Which southern dynasties rose in this period?", "the " + key("Chālukyas") + " (capital Vātāpi/Badami), the " + key("Pallavas") + " (Kānchī, with the rock-cut shrines of Māmallapuram), the " + key("Pāṇḍyas") + " (Madurai) and the " + key("Cholas") + " (Tanjāvūr)"),
                 ("What was the Bhakti Movement?", "a wave of " + key("personal devotion") + " that began in the south — the 12 " + key("Ālvārs") + " (devotees of Viṣhṇu) and the 63 " + key("Nāyanārs") + " (devotees of Śhiva) — cutting across social divisions"),
                 ("Who was Brahmagupta?", "a mathematician (born 598 CE) who gave the rules for working with " + key("zero, negative numbers and fractions") + " in his Brahmasphutasiddhānta, a founder of modern algebra"),
                 ("Who were the Hūṇas?", "a branch of the Huns from Central Asia; they pushed into the Ganga plains but were defeated by the " + key("Aulikara") + " kings and soon assimilated into Indian society"),
                 ("How far did the Arab conquest reach?", "Muhammad bin Qasim took " + key("Sindh") + " (defeating King Dāhar), but Indian resistance kept the Arabs to just two small states in Sindh and Punjab"))),
        tip("A gift of numbers:", "the Arabs learned India's decimal system and zero, which reached Europe as the 'Arabic numerals' we use today.")))
    s.append(card(4, "Questions and activities", "96",
        do("\U0001F9E9", "Answer the chapter questions and match the ruler to the city."),
        answers((("What were the advantages and challenges of governing through vassals? (Q2)", "vassals (sāmantas) " + key("led armies and ran local areas") + ", so one king could rule a wide land; but their " + key("loyalty was fragile") + ", and strong vassals could overthrow their overlords"),
                 ("How did the Hūṇa and Arab invasions differ? (Q3)", "the Hūṇas were " + key("defeated and assimilated") + ", leaving little lasting change; the Arabs took only Sindh, with a limited impact, and often allowed temples and worship to continue"))),
        match([("", "Rāṣhṭrakūṭas"), ("", "Gurjara-Pratīhāras"), ("", "Cholas"), ("", "Harṣhavardhana"), ("", "Pallavas")],
              [("", "Mānyakheṭa"), ("", "Ujjayinī"), ("", "Tanjāvūr"), ("", "Kānyakubja"), ("", "Kānchī")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        own("Questions 1, 4, 5 and 6 (a letter from Kannauj to Kanchipuram, reacting to Harṣha's gift of wealth at Prayāga, the Ālvār/Nāyanār poster, and marking modern city names on a map) are for your own writing and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The Ghaznavid invasions and two great scholars", "99 to 107",
        do("⚔️", "Answer about Mahmūd of Ghazni, al-Bīrūnī and Bhāskarāchārya."),
        answers((("Who were the Hindu Shāhis, and what did they guard?", "a dynasty of Afghanistan, northern Pakistan and Punjab who controlled the " + key("Khyber Pass") + " and long resisted invasions"),
                 ("Who was Mahmūd of Ghazni, and what did he do?", "a Turkic " + key("sultan") + " of Ghazna who led " + key("17 raids") + " into India, plundering and destroying temples such as those at Mathura and " + key("Somnath") + ", but never settling here"),
                 ("Who was al-Bīrūnī?", "a " + key("Persian scholar") + " who came with Mahmūd, learned Sanskrit and wrote an encyclopedic account of India's religion, sciences and philosophy"),
                 ("Who was Bhāskarāchārya?", "a great mathematician (born 1114) whose works " + key("Līlāvatī") + ", Bījagaṇita and Siddhāntaśhiromaṇi taught maths and astronomy for centuries"))),
        tip("Science flees:", "al-Bīrūnī noted that Mahmūd's raids drove India's scientific learning away to safer places like Kashmir and Varanasi.")))
    s.append(card(2, "Kingdoms of the east and south", "107 to 113",
        do("\U0001F6A2", "Answer about the Senas, Gangas, Kākatīyas, Hoysalas and Cholas."),
        answers((("Who ruled Bengal after the Pālas, and whom did they patronise?", "the " + key("Sena") + " dynasty, who promoted Hindu learning and the poet " + key("Jayadeva") + " (author of the Gītagovindam)"),
                 ("What did the Eastern Gangas of Kalinga build?", "the " + key("Jagannātha temple at Puri") + " and the grand " + key("Sun temple at Konark")),
                 ("Where did the legend 'Poy, Sāla' come from?", "the " + key("Hoysalas") + " — their founder Sāla struck a tiger when an ascetic cried 'Poy, Sāla' ('strike, Sāla') in old Kannada; their temples at " + key("Belur and Halebidu") + " are UNESCO sites"),
                 ("What were the Cholas famous for?", "a " + key("powerful navy") + " and grand temples; Rājarāja I conquered the Maldives and north Sri Lanka and built the " + key("Bṛihadīśhvara temple") + " at Thanjavur"),
                 ("What was Rājendra Chola I's great sea victory?", "a naval expedition across the Bay of Bengal that defeated the " + key("Śhrīvijaya") + " empire controlling the Strait of Malacca"))),
        tip("Who brought the Ganga:", "Rājendra took the title 'Gangaikoṇḍachola' — 'the Chola who brought the Gangā' — after his northern campaigns.")))
    s.append(card(3, "The scholar-king, the Ghūrids and new thinkers", "113 to 122",
        do("\U0001F4DC", "Answer about Bhoja, Muhammad Ghūrī and the thinker-saints."),
        answers((("Who was Bhoja of the Paramāras?", "a " + key("scholar-king") + " of Malwa (capital Dhārā) who built the great Bhojtal lake near Bhopal and wrote on architecture (the Samarāṅgaṇa Sūtradhāra)"),
                 ("How was Muhammad Ghūrī different from Mahmūd of Ghazni?", "Mahmūd only raided and withdrew, but Ghūrī sought " + key("territorial conquest") + "; his general Qutb-ud-din Aibak founded the Delhi Sultanate"),
                 ("What happened at the two Battles of Tarain?", "in 1191 " + key("Pṛithvīrāja III") + " defeated Ghūrī; in 1192 Ghūrī returned, won the Second Battle of Tarain and executed him"),
                 ("What did Bakhtiyār Khiljī destroy?", "the great monasteries of " + key("Nālandā and Vikramaśhilā") + ", a blow that hastened the decline of Buddhism in India"),
                 ("Who were Rāmānujāchārya and Basaveśhvara?", "two thinker-saints — Rāmānuja taught " + key("viśhiṣhṭādvaita vedānta") + "; Basava founded the " + key("Lingāyat") + " movement, rejecting caste and writing vachanas in Kannada"))),
        tip("Indian temples abroad:", "the 12th-century Angkor Wat in Cambodia, dedicated to Viṣhṇu, is the largest religious monument in the world.")))
    s.append(card(4, "Questions and activities", "123, 124",
        do("\U0001F9E9", "Answer the chapter questions and match the dynasty to its monument."),
        answers((("Why is this period called a major transition? (Q1)", "change: " + key("Turkic invaders") + " began foreign rule in the north and Islam entered the religious landscape; continuity: " + key("trade, art, literature and temple-building") + " went on across most of India"),
                 ("Why did Mahmūd only raid while Ghūrī sought lasting control? (Q8)", "Mahmūd came for " + key("plunder") + " and returned to Ghazni each time; Ghūrī aimed at " + key("conquest and rule") + ", leaving generals to hold Delhi and the Gangetic plains"))),
        match([("", "Eastern Gangas"), ("", "Chandellas"), ("", "Paramāras"), ("", "Hoysalas"), ("", "Cholas")],
              [("", "Konark Sun temple"), ("", "Kandāriyā Mahādeva temple"), ("", "Bhojeshwar temple"), ("", "Belur"), ("", "Bṛihadīśhvara temple")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        own("Questions 2, 3, 4, 6 and 7 (drawing a 'star of dynasties', a map tour of the dynasties, calculating Rājendra's fleet distance, the comparison table of the two chapters, and the note on Nālandā) are for your own drawing, map work and group study.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The Jews and the Syriac Christians", "126 to 130",
        do("\U0001F54D", "Answer about two early communities that India sheltered."),
        answers((("Who are the Bene Israel?", "a " + key("Jewish community") + " of the Konkan coast, said to have arrived around " + key("175 BCE") + " after a shipwreck; they grew into India's largest Jewish community"),
                 ("How were the Cochin Jews welcomed?", "the Raja of Kochi granted them land " + key("free of cost") + " '" + key("as long as the world, sun and moon endure") + "', and they built a synagogue"),
                 ("Why did the Syriac Christians come to India?", "to escape " + key("persecution in West Asia") + " (as heretics under Rome, as suspects under Persia); they settled on the " + key("Malabar coast") + " of Kerala"),
                 ("What Indian idea runs through this chapter?", key("vasudhaiva kutumbakam") + " — 'the whole world is family'"))),
        tip("Proudly a refuge:", "Swami Vivekananda, in his 1893 Chicago speech, said India was proud to have sheltered the persecuted of all religions.")))
    s.append(card(2, "The Parsis, the Arab merchants and the Siddis", "130 to 134",
        do("\U0001F525", "Answer about three more communities who made India home."),
        answers((("Why did the Parsis come to India?", "to escape " + key("religious persecution in Persia") + " after the Islamic conquest of the 7th century; they reached Gujarat between the 8th and 10th centuries"),
                 ("What does the milk-and-sugar legend mean?", "the Parsi wise man " + key("dissolved sugar in a full jug of milk") + " — a promise to blend into the kingdom and sweeten it without crowding it out"),
                 ("What is Zoroastrianism?", "one of the world's oldest religions, founded by " + key("Zarathushtra") + ", worshipping one God, " + key("Ahurā Mazdā") + ", and choosing good over evil"),
                 ("Who were the first Arab settlers, and what did they build?", "peaceful " + key("merchants") + " who settled on the west coast and helped build India's oldest mosque, the " + key("Cheraman Juma Masjid") + " in Kerala"),
                 ("Who are the Siddis?", "a community of " + key("African origin") + ", brought as slaves, who blended African and Indian traditions; Hirabai Lobi won the Padma Shri in 2023"))),
        tip("Old cousins:", "the Parsis' Avestan and India's Vedic Sanskrit share many words — soma = haoma, yajña = yasna.")))
    s.append(card(3, "Armenians, Baha'is and other guests of India", "135 to 141",
        do("\U0001F91D", "Answer about later communities and India's welcoming spirit."),
        answers((("What roles did the Armenians play in India?", "merchants in silk and spices who settled in Agra, Surat, " + key("Kolkata and Chennai") + "; some served in Akbar's court as judge and royal doctor"),
                 ("Why did the Baha'is come to India?", "to escape persecution in Persia; their faith teaches " + key("unity of all people") + ", and the Lotus Temple in Delhi is their house of worship"),
                 ("Who was the 'Good Maharaja'?", key("Digvijaysinhji") + " of Nawanagar (Jamnagar), who sheltered about " + key("a thousand Polish orphans") + " during the Second World War"),
                 ("How did Tibetan refugees come to India?", "after China took over Tibet, the " + key("14th Dalai Lama") + " fled in " + key("1959") + " and was given asylum; Tibetans settled in Dharamshala and Karnataka"),
                 ("What idea sums up India's welcome?", "that the " + key("whole world is one family") + " — reflected in atithi devo bhava ('a guest is like God') and sarve bhavantu sukhinah ('may all be happy')"))),
        tip("A gift of healing:", "Tibetans brought Sowa Rigpa, the 'Art of Healing', now part of the government's AYUSH systems of medicine.")))
    s.append(card(4, "Questions and activities", "142",
        do("\U0001F9E9", "Answer the chapter questions and match each community to its story."),
        answers([("What key values let India welcome people of many backgrounds? (Q2)", key("vasudhaiva kutumbakam") + " ('the whole world is family'), " + key("atithi devo bhava") + " ('a guest is like God'), sarve bhavantu sukhinah and a deep spirit of compassion and acceptance")]),
        match([("\U0001F54D", "Bene Israel"), ("\U0001F525", "Parsis"), ("\U0001F30D", "Siddis"), ("\U0001F3D4️", "Tibetans")],
              [("", "Jews shipwrecked on the Konkan coast"), ("", "Zoroastrians who fled Persia"), ("", "Community of African origin"), ("", "Fled after 1959 with the Dalai Lama")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        own("Questions 1, 3 and 4 (tracing the communities' routes on a world map, finding out about more people who made India home, and the class project on a community) are for your own map work, research and activities.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The state, the government and the police", "144 to 148",
        do("\U0001F3DB️", "Answer about what a state and a government are."),
        answers((("What are the four parts of a state?", key("people") + " (a permanent population), " + key("land") + " (a fixed territory), a " + key("government") + " and " + key("sovereignty")),
                 ("What does sovereignty mean?", "the state has " + key("full power over its own affairs") + " and can make and carry out laws " + key("without outside control")),
                 ("How is a government different from the state?", "the government is just " + key("one part of the state") + " — it can change after elections, but the state remains (like teachers who come and go while the school stays)"),
                 ("What is the role of the police?", "they are part of the state government, " + key("maintain law and order") + " and may legally use force, but must respect the rights given by the Constitution"))),
        tip("Three functions:", "a government makes laws (legislature), carries them out (executive) and sees that they are followed (judiciary).")))
    s.append(card(2, "Democracy and republic", "148 to 151",
        do("\U0001F5F3️", "Answer about the two ideas joined in India's Constitution."),
        answers((("What is the core idea of a democracy?", "'" + key("rule by the people") + "' (demos = people, kratos = rule) — people choose their government through free and fair elections"),
                 ("What makes a country a republic?", "its " + key("head of state is elected") + ", directly or indirectly, rather than being a king or queen, and the ruler's powers are " + key("limited by a constitution")),
                 ("Is every democracy a republic?", "no — the " + key("UK, Canada and Sweden") + " are democracies but still have monarchs, so they are " + key("not republics")),
                 ("How does a republic protect minorities?", "the " + key("rule of law") + " stands above the wishes of the majority, so elected leaders cannot pass laws that break citizens' basic rights"))),
        tip("A free choice:", "George Washington refused an offer to be king, believing only in a government by the people under a constitution.")))
    s.append(card(3, "The three organs and the citizen", "152 to 165",
        do("⚖️", "Answer about the organs, levels and your role in government."),
        answers((("What are the two parts of the executive?", "the " + key("political executive") + " (elected leaders — the PM, chief ministers and ministers) and the " + key("permanent executive") + " (civil servants chosen by exams like the UPSC)"),
                 ("What does the judiciary do?", "it is the " + key("guardian of the Constitution") + " — it settles disputes, protects citizens' rights and, through judicial review, keeps the government within the law"),
                 ("Name the three levels (tiers) of government in India.", "the " + key("union (central)") + ", the " + key("state") + ", and the " + key("local") + " (panchayats and municipalities), added as the third tier in the early 1990s"),
                 ("How can a citizen make the government act?", "through " + key("grievance redressal portals") + ", the " + key("Right to Information (RTI) Act") + ", the media, civil society groups, writing to representatives, and voting"))),
        tip("Power close to home:", "decentralisation lets local problems be solved locally — Gandhi called self-ruling villages grām swarāj.")))
    s.append(card(4, "Questions and activities", "166, 167",
        do("\U0001F9E9", "Answer the chapter questions and match each organ to its work."),
        answers((("'Every democracy is a republic.' True or false? (Q1)", key("False") + " — a country can be a democracy with a monarch (the UK, Canada, Sweden), so it is a democracy but not a republic"),
                 ("Give two reasons decentralisation is important. (Q2)", "local leaders " + key("know local needs better") + " and can act faster, and people can " + key("take part and hold leaders to account") + " in decisions that affect their daily lives"))),
        match([("\U0001F3DB️", "Legislature"), ("\U0001F468‍\U0001F4BC", "Executive"), ("⚖️", "Judiciary")],
              [("", "Makes the laws"), ("", "Carries out laws and makes policy"), ("", "Sees that laws are followed")],
              [(0, 0), (1, 1), (2, 2)]),
        own("Questions 3, 4 and 5 (the student-council role-play, the 'who is most powerful' questions about India's democracy, and asking your family how they dealt with the government) are for your own reasoning and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "What infrastructure is, and India's roads", "170 to 176",
        do("\U0001F6E3️", "Answer about physical infrastructure and the road network."),
        answers((("What is physical infrastructure?", "the network of built structures that keep life running — " + key("transport, utilities, communication") + " and " + key("energy") + " systems"),
                 ("How large is India's road network?", "the " + key("second-largest in the world") + ", after the USA; national highways run to about 150,000 km"),
                 ("Which is India's longest national highway?", key("NH44") + " — about 4,112 km, from " + key("Srinagar to Kanyakumari")),
                 ("What are the living root bridges of Meghalaya?", "bridges " + key("grown from tree roots") + " by the Khāsi and Jaintia tribes over many years — living structures that can last for centuries"))),
        tip("Who builds what:", "states build and maintain state highways, while the central government looks after national highways and expressways.")))
    s.append(card(2, "Rail, metro, air and ships", "176 to 184",
        do("\U0001F684", "Answer about India's transport systems."),
        answers((("When were railways introduced in India, and how big are they now?", "by the British in " + key("1853") + "; today they are the " + key("fourth-largest") + " railway system in the world, carrying over 20 million passengers a day"),
                 ("Why is rail cargo better for the environment?", "it uses " + key("75–90% less energy") + " than road transport, and India is moving its trains to run on " + key("electricity")),
                 ("Where do metro trains run, and how do they help?", "in 23 cities (over 1,000 km); they " + key("cut travel time and road traffic") + " and lower pollution by using electricity, some even solar"),
                 ("How long is India's coastline, and how many major ports?", "about " + key("11,100 km") + ", with " + key("12 major ports") + " and 217 minor ports"))),
        tip("A super-road:", "the Golden Quadrilateral highway network links Delhi, Mumbai, Chennai and Kolkata.")))
    s.append(card(3, "Communications and caring for infrastructure", "184 to 190",
        do("\U0001F4F1", "Answer about communication systems and our responsibility."),
        answers((("What is communication infrastructure?", "the cables, towers, satellites and data centres that carry " + key("messages, images and videos") + " — enabling online classes, e-commerce and e-governance"),
                 ("Who was J.C. Bose?", "an Indian scientist who pioneered " + key("wireless transmission") + " with microwaves in an 1895 Calcutta experiment, and founded the Bose Institute"),
                 ("What is social infrastructure?", "shared facilities like " + key("schools, hospitals, police stations, parks and libraries") + " that support people's wellbeing"),
                 ("What did the Arthaśhāstra say about infrastructure?", "it set " + key("rules for road widths") + " and ordered " + key("fines and punishments") + " for damaging dams, parks and waterworks"))),
        tip("A shared duty:", "caring for public infrastructure — not littering roads or breaking streetlights — is the responsibility of every citizen.")))
    s.append(card(4, "Questions and activities", "191, 192",
        do("\U0001F9E9", "Answer the chapter questions and match each marvel to its claim to fame."),
        answers((("How does infrastructure like ports, highways and airports create jobs? (Q2)", "directly for " + key("engineers, drivers and staff") + ", and indirectly through " + key("catering, transport, trade and tourism") + " that grow around them"),
                 ("Why think about the environment when building infrastructure? (Q3)", "to limit pollution and harm to biodiversity — development and protection can " + key("go together") + " by using clean energy like solar panels and eco-friendly materials"),
                 ("How does good infrastructure help during disasters? (Q4)", "roads, bridges and airports let " + key("relief and rescue") + " reach fast, and communication networks give " + key("quick warnings and alerts")))),
        match([("\U0001F6E3️", "NH44"), ("\U0001F309", "Atal Setu"), ("\U0001F686", "Golden Quadrilateral"), ("\U0001F333", "Living root bridges")],
              [("", "India's longest national highway"), ("", "India's longest sea bridge"), ("", "Links Delhi, Mumbai, Chennai, Kolkata"), ("", "Grown from tree roots in Meghalaya")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        own("Questions 1, 5, 6 and 7 (the infrastructure built near you, misuse of public spaces, the 'scenario posters', and finding out about new infrastructure innovations) are for your own observation, writing and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Banks, accounts and the magic of compounding", "194 to 198",
        do("\U0001F3E6", "Answer about banks and how savings grow."),
        answers((("What is financial infrastructure?", "the network of " + key("banks, payment systems, stock markets") + " and other institutions that help people, businesses and the government handle money"),
                 ("What do banks mainly do?", "they " + key("hold deposits") + " (keeping money safe and paying interest) and " + key("lend money") + " to people and businesses as loans"),
                 ("Name the three main types of bank account.", "a " + key("savings account") + " (earns interest, withdrawal limits), a " + key("current account") + " (for businesses, no interest, no limits) and a " + key("fixed deposit") + " (locked for a period, higher interest)"),
                 ("What is compounding?", "earning " + key("interest on your past interest as well") + " as on the original amount, so savings grow faster and faster over time"))),
        tip("The chessboard tale:", "one grain doubled over 64 squares grows to a mountain of rice — showing the power of compounding.")))
    s.append(card(2, "Loans, Jan Dhan and the Reserve Bank", "199 to 203",
        do("\U0001FA99", "Answer about lending, inclusion and India's central bank."),
        answers((("How do banks earn money from loans?", "they pay " + key("lower interest to savers") + " and charge " + key("higher interest to borrowers") + "; the difference is their income (they also keep some money in reserve)"),
                 ("What did the Pradhan Mantri Jan Dhan Yojana do?", "launched in " + key("2014") + ", it gave every Indian a bank account with " + key("no minimum balance") + "; over 50 crore accounts were opened, mostly by women"),
                 ("What is the Reserve Bank of India?", "India's " + key("central bank") + " and the 'banker to banks' — it supervises the banking system, " + key("issues currency") + " and fixes the benchmark interest rate"),
                 ("How did temples once act like banks?", "they " + key("lent money") + " to artisans, merchants and local rulers, recording the contracts on " + key("copper plates")))),
        tip("Beyond banks:", "post offices and bodies like NABARD also offer savings schemes and loans, especially in rural areas.")))
    s.append(card(3, "Paying, investing and staying safe", "203 to 210",
        do("\U0001F4B3", "Answer about payment methods, the stock market and fraud."),
        answers((("How can money be paid or transferred today?", "by " + key("cash, cheque and debit card") + ", and by electronic means like " + key("netbanking and UPI") + " (through a QR code or phone number)"),
                 ("What is UPI, and why is it special?", "the " + key("Unified Payments Interface") + ", launched in 2016 by the NPCI — fast, secure digital payment that is now 'India's gift to the world' (Nepal adopted it first, in 2022)"),
                 ("What is a share, and where is it traded?", "a " + key("part-ownership in a company") + "; shares are bought and sold at a " + key("stock exchange") + " such as the Bombay Stock Exchange (set up in 1875)"),
                 ("How can you stay safe from financial fraud?", "never share " + key("OTPs, PINs or bank details") + ", avoid unknown links, and report fraud on the " + key("1930 helpline") + " or the Cybercrime Portal"))),
        tip("Boom and crash:", "when many share prices rise together it is a stock market 'boom'; when they fall together it is a 'crash'.")))
    s.append(card(4, "Questions and activities", "211, 212",
        do("\U0001F9E9", "Answer the chapter questions and match each account to its feature."),
        answers((("What is financial infrastructure, and how does it complement physical infrastructure? (Q1)", "the system of " + key("banks, payments and markets") + " that moves money, which " + key("funds and runs") + " the physical infrastructure of roads, railways and more"),
                 ("Why does a fixed deposit earn more interest than a savings account? (Q5)", "the money is " + key("locked in for a fixed period") + ", so the bank can lend it with certainty and rewards the saver with a higher rate"),
                 ("Sahil's ₹10,000 at 12% a year for 3 years — how much? (Q6)", "with compounding: ₹11,200, then ₹12,544, then about " + key("₹14,049") + " after three years"))),
        match([("\U0001F4B0", "Savings account"), ("\U0001F3EC", "Current account"), ("\U0001F512", "Fixed deposit")],
              [("", "Earns interest, limited withdrawals"), ("", "For businesses, no interest, no limits"), ("", "Locked for years, highest interest")],
              [(0, 0), (1, 1), (2, 2)]),
        own("Questions 2, 3, 4, 7, 8, 9, 10, 11 and 12 (whether everyone should have a bank account, the pros and cons of compound interest, the flow of money, how the stock market mobilises savings, balancing digital payments with fraud risk, the family survey, the financial-safety poster, and filling a cheque and a withdrawal slip) are for your own reasoning and activities.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Story of Indian Farming.pdf",
         title="The Story of Indian Farming", unit="Exploring Society &middot; India and the World", build=ch1),
    dict(number=2, file="02 - India and Her Neighbours.pdf",
         title="India and Her Neighbours", unit="Exploring Society &middot; India and the World", build=ch2),
    dict(number=3, file="03 - Empires and Kingdoms - 6th to 10th Centuries.pdf",
         title="Empires and Kingdoms: 6th to 10th Centuries", unit="Exploring Society &middot; Tapestry of the Past", build=ch3),
    dict(number=4, file="04 - Turning Tides - 11th and 12th Centuries.pdf",
         title="Turning Tides: 11th and 12th Centuries", unit="Exploring Society &middot; Tapestry of the Past", build=ch4),
    dict(number=5, file="05 - India, a Home to Many.pdf",
         title="India, a Home to Many", unit="Exploring Society &middot; Cultural Heritage", build=ch5),
    dict(number=6, file="06 - The State, the Government, and You.pdf",
         title="The State, the Government, and You", unit="Exploring Society &middot; Governance and Democracy", build=ch6),
    dict(number=7, file="07 - Infrastructure - Engine of India's Development.pdf",
         title="Infrastructure: Engine of India's Development", unit="Exploring Society &middot; Economic Life", build=ch7),
    dict(number=8, file="08 - Banks and the Magic of Finance.pdf",
         title="Banks and the Magic of Finance", unit="Exploring Society &middot; Economic Life", build=ch8),
]

SOLUTIONS = CHAPTERS
