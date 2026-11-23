"""Class 7 Social Science — "Exploring Society: India and Beyond" (English,
Part 1): illustrated solution cards.

Same house style as class6_sst.py. Every answer is checked against the official
NCERT pages (gees1 series, Reprint 2026-27) that were downloaded and read. The
"Questions and activities", "Let's explore" and "Think about it" exercises are the
source of truth; questions that depend on the student's own place, observation,
discussion or project work are marked own(...) instead of inventing an answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "India and the Subcontinent", "1 to 3",
        do("\U0001F30F", "Answer about India's size and the Subcontinent."),
        answers((("Where does India rank in size, and which continent is it part of?", "it is the " + key("seventh-largest country") + " in the world and a part of " + key("Asia")),
                 ("What is the Indian Subcontinent, and which countries form it?", "India with its neighbours — " + key("Pakistan, Bangladesh, Nepal, Bhutan, Sri Lanka and Myanmar")),
                 ("Into which five regions is India often divided?", "the " + key("great mountain zone") + ", the " + key("plains of the Ganga and Indus") + ", the " + key("desert region") + ", the " + key("southern peninsula") + " and the " + key("islands")),
                 ("Which natural features form India's boundaries?", "the " + key("Himalayas") + " (north), the " + key("Thar Desert and Arabian Sea") + " (west), the " + key("Indian Ocean") + " (south) and the " + key("Bay of Bengal") + " (east)"))),
        tip("A land of diversity:", "these features shaped India's climate, culture and history and make it a 'mini-continent'.")))
    s.append(card(2, "The Himalayas and the cold desert", "3 to 9",
        do("\U0001F3D4️", "Answer about the great mountains and Ladakh."),
        answers((("How long is the Himalayan range, and what is it nicknamed?", "about " + key("2,500 km") + " long; it is called the " + key("'Water Tower of Asia'")),
                 ("Name the three ranges of the Himalayas.", "the " + key("Himadri (Greater)") + ", the " + key("Himachal (Lower)") + " and the " + key("Shivalik Hills (Outer)")),
                 ("What does the word 'Himalaya' mean?", "from Sanskrit " + key("hima ('snow')") + " and " + key("ālaya ('abode')") + " — the 'abode of snow'"),
                 ("How were the Himalayas formed?", "India broke away from " + key("Gondwana") + ", drifted north and " + key("collided with Eurasia") + " about 50 million years ago, folding the land up"),
                 ("Where is India's cold desert?", key("Ladakh") + " — with salt lakes like Pangong Tso and a moon-like terrain called 'moonland'"))),
        tip("Still rising:", "the Himalayas grow about 5 mm taller a year as India keeps pushing into Asia.")))
    s.append(card(3, "Plains, desert, plateau, coasts and islands", "9 to 23",
        do("\U0001F33E", "Answer about India's other landforms."),
        answers((("Why are the Gangetic Plains so important?", "the " + key("Ganga, Indus and Brahmaputra") + " make the soil fertile, so a large part of India's population lives and farms here"),
                 ("Which states does the Thar Desert spread over?", key("Rajasthan, Gujarat, Punjab and Haryana")),
                 ("Which two ranges border the Peninsular Plateau?", "the " + key("Western Ghats") + " (taller, also called the Sahyadri) and the " + key("Eastern Ghats") + ", with the " + key("Deccan Plateau") + " between them"),
                 ("Name India's two island groups.", key("Lakshadweep") + " (coral islands in the Arabian Sea) and the " + key("Andaman and Nicobar Islands") + " (volcanic islands in the Bay of Bengal)"),
                 ("Which tiger-filled delta lies in the east?", "the " + key("Sundarbans") + ", in the Ganga–Brahmaputra delta, home to the " + key("Royal Bengal Tiger")))),
        tip("Oldest mountains:", "the Aravallis are about 2.5 billion years old and act as a barrier stopping the Thar Desert from spreading eastward.")))
    s.append(card(4, "Questions and activities", "24, 25",
        do("\U0001F5FA️", "Answer the chapter questions."),
        answers((("Why has India been called a 'mini-continent'? (Q3)", "within one country it has " + key("nearly every landform and climate") + " — snowy mountains, plains, desert, plateau, coasts and islands"),
                 ("Why is the south of India called a peninsular plateau? (Q5)", "it is an old, flat-topped " + key("plateau") + " that is a " + key("peninsula") + " — surrounded by water on three sides (Arabian Sea, Bay of Bengal, Indian Ocean)"))),
        own("Questions 1, 2, 4, 6, 7, 8 and 9 (your two favourite geographical features and why, imagining India without the Himalayas, following a river to the sea, the UNESCO site you liked most, describing where you live, the food-preservation project, and how geography unites India) are for your own observation, imagination and class discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Weather and its elements", "28, 29",
        do("\U0001F324️", "Answer about weather and the atmosphere."),
        answers((("What is weather?", "the " + key("state of the Earth's atmosphere") + " at a particular time and place"),
                 ("What is the atmosphere, and which layer holds the weather?", "the layer of gases ('air') around the Earth; weather happens in the lowest layer, the " + key("troposphere")),
                 ("Name the five elements of weather.", key("temperature, precipitation, atmospheric pressure, wind") + " and " + key("humidity")),
                 ("Why must the weather be measured with common standards?", "so people everywhere can " + key("compare and understand") + " it — 'cold' for one person may feel pleasant to another"))),
        tip("Reading Nature:", "for ages people predicted rain from signs like ants carrying eggs, frogs croaking or pine cones closing.")))
    s.append(card(2, "Weather instruments", "31 to 38",
        do("\U0001F321️", "Match each instrument to what it measures."),
        answers((("Which instrument measures temperature, and in which scales?", "a " + key("thermometer") + ", in " + key("Celsius") + " or Fahrenheit"),
                 ("How is rainfall measured?", "with a " + key("rain gauge") + " — rain is collected in a cylinder and a scale reads its depth in mm"),
                 ("What does a barometer measure, and in what unit?", key("atmospheric pressure") + ", usually in " + key("millibars (mb)") + "; normal sea-level pressure is about 1013 mb"),
                 ("Which instruments measure the wind?", "a " + key("wind vane") + " shows direction and an " + key("anemometer") + " measures speed (km/h)"),
                 ("What does a hygrometer measure?", key("humidity") + " — the amount of water vapour in the air, as relative humidity (0–100%)"))),
        tip("A very old service:", "the India Meteorological Department was set up in 1875; its motto ādityāt jāyate vriṣhti means 'from the sun arises rain'.")))
    s.append(card(3, "Stations and predicting the weather", "39 to 41",
        do("\U0001F4E1", "Answer about weather stations and forecasting."),
        answers((("What is a weather station?", "a place that brings " + key("all the instruments together") + " and records readings at regular intervals"),
                 ("What is an Automated Weather Station (AWS)?", "a " + key("self-operating system") + " with sensors that records weather data without human help"),
                 ("Why are weather predictions so important today?", "climate change makes " + key("droughts, floods and cyclones") + " more frequent, so forecasts help people prepare and stay safe"),
                 ("How is the temperature range worked out?", "the " + key("maximum temperature minus the minimum") + " over a period (usually 24 hours)"))),
        tip("Mean daily temperature:", "add the day's maximum and minimum temperatures and divide by two.")))
    s.append(card(4, "Match the instruments", "42",
        do("\U0001F9E9", "Match each instrument with the element it measures (Question 1)."),
        match([("\U0001F4A7", "Hygrometer"), ("\U0001F32C️", "Anemometer"), ("\U0001F321️", "Barometer"), ("\U0001F321️", "Thermometer"), ("\U0001F327️", "Rain gauge")],
              [("", "Humidity"), ("", "Wind direction and speed"), ("", "Atmospheric pressure"), ("", "Temperature"), ("", "Precipitation")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        own("Questions 2, 3 and 4 (advising Jyotsna on clothes for 29°C and 84% humidity, choosing the best site for a rain gauge, and writing a weather report from the J&K data table) are for your own reasoning and group discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Weather, seasons and climate", "46, 47",
        do("\U0001F326️", "Answer about the difference between weather and climate."),
        answers((("What is the difference between weather and climate?", key("weather") + " is what we feel day to day; " + key("climate") + " is the pattern of weather over a long period (several decades)"),
                 ("How are the seasons connected to both?", "the " + key("weather changes with each season") + ", and the pattern of seasons in a region is part of its " + key("climate")),
                 ("Name the six Indian ṛitus (seasons).", key("vasanta") + " (spring), " + key("grīṣhma") + " (summer), " + key("varṣhā") + " (rainy), " + key("śharad") + " (autumn), " + key("hemanta") + " (pre-winter) and " + key("śhiśhir") + " (winter)"))),
        tip("In rhythm with Nature:", "the crops we grow, the food we eat and the clothes we wear all change with the ṛitus.")))
    s.append(card(2, "Factors that decide the climate", "48 to 53",
        do("\U0001F30D", "Answer about India's climate and its causes."),
        answers((("Which five factors determine a region's climate?", key("latitude, altitude, proximity to the sea, winds") + " and " + key("topography")),
                 ("Why is Chennai warm all year while Leh is cold?", "Chennai is near the " + key("Equator (low latitude)") + " and the sea; Leh is far north and " + key("high in the mountains")),
                 ("Why do coastal places have milder temperatures?", "the " + key("sea acts as a moderator") + " — summers are not too hot and winters not too cold"),
                 ("What is a microclimate?", "a climate " + key("in a small area") + " that differs from the region around it, such as an 'urban heat island'"))),
        tip("Climate types:", "India has alpine, temperate, subtropical, arid, tropical wet, semi-arid and tropical climates — true diversity!")))
    s.append(card(3, "Monsoons, disasters and climate change", "54 to 64",
        do("\U0001F327️", "Answer about the monsoon and climate disasters."),
        answers((("What are the monsoons?", "seasonal winds (from Arabic " + key("mausim") + ", 'season'); in summer the " + key("southwest monsoon") + " brings heavy rain, reversing in winter as the northeast monsoon"),
                 ("When does the summer monsoon cover India?", "it advances from the southern tip in " + key("early June") + " and covers the subcontinent by " + key("mid-July")),
                 ("Which place gets the world's highest rainfall?", key("Mawsynram") + " in Meghalaya — about 11,000 mm (11 metres!) a year"),
                 ("Name some climate-related disasters.", key("cyclones, floods, landslides") + " and " + key("forest fires")),
                 ("What is climate change, and what drives it now?", "long-term change in climate; since the 19th century it is driven mostly by " + key("human activities") + " — burning fossil fuels, deforestation, pollution"))),
        tip("The eye of the cyclone:", "the calm, cloudless centre of a cyclone is called its 'eye'.")))
    s.append(card(4, "Match the climatic factors", "65",
        do("\U0001F9E9", "Match each climatic factor with its effect (Question 1)."),
        match([("\U0001F30D", "Latitude"), ("\U0001F3D4️", "Altitude"), ("\U0001F30A", "Proximity to the ocean"), ("\U0001F4A8", "Monsoon winds")],
              [("", "Creates different climates in the north and south"), ("", "Keeps higher places cooler"), ("", "Moderates the temperature"), ("", "Bring wet air to India during summer")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        own("Questions 3 to 7 (identifying the climate of five cities, drawing the monsoon cycle, a festivals poster, a farmer's diary entry and a natural-disaster essay) are for your own map work, drawing and writing.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The Second Urbanisation", "68 to 70",
        do("\U0001F3D9️", "Answer about the return of cities to India."),
        answers((("What is the 'Second Urbanisation of India'?", "the fresh phase of city life that began in the " + key("1st millennium BCE") + " in the Ganga plains (the First Urbanisation was the Harappan)"),
                 ("How do we know about it?", "from " + key("archaeological excavations") + " and from " + key("ancient literature") + " — late Vedic, Buddhist and Jain texts"),
                 ("What is a janapada?", "a territory settled by a clan under a " + key("rājā") + "; the word means 'where the people (jana) have set foot (pada)'"),
                 ("What were the mahājanapadas?", "larger states formed as janapadas merged — the common list names " + key("16 mahājanapadas") + ", from Gandhāra to Anga to Aśhmaka"))),
        tip("A new metal:", "iron metallurgy made better ploughs and weapons, helping cities and kingdoms grow.")))
    s.append(card(2, "Rulers, assemblies and early republics", "70 to 74",
        do("\U0001F3DB️", "Answer about how the states were governed."),
        answers((("What assembly advised a janapada's rājā?", "a " + key("sabhā or samiti") + " of elders — words that first appear in the Vedas"),
                 ("How were rulers expected to govern? (Q2)", "not " + key("arbitrarily") + " — a good rājā took the advice of the assembly and the ministers"),
                 ("Which mahājanapadas were 'early republics'?", key("Vajji (Vṛijji)") + " and " + key("Malla") + " — called gaṇas or sanghas, where the assembly even selected the rājā"),
                 ("What were India's first coins made of?", key("silver") + ", with symbols punched on — the 'punch-marked coins'"))),
        tip("Living cities:", "most mahājanapada capitals, like Rājagṛiha, Kauśhāmbī and Ujjayinī, are still living cities about 2,500 years later.")))
    s.append(card(3, "The varṇa–jāti system and the south", "74 to 80",
        do("\U0001F465", "Answer about society and other regions."),
        answers((("What is a jāti?", "a " + key("community with a specific occupation") + ", its skills passed from one generation to the next"),
                 ("Name the four varṇas and their roles.", key("Brahmins") + " (knowledge, rituals), " + key("Kshatriyas") + " (defence, warfare), " + key("Vaishyas") + " (trade, business, farming) and " + key("Shudras") + " (artisans, workers)"),
                 ("Where does the English word 'caste' come from?", "the Portuguese word " + key("casta")),
                 ("Name the two great trade routes of the time.", "the " + key("Uttarapatha") + " (northwest to the east) and the " + key("Dakṣhiṇapatha") + " (from Kauśhāmbī south across the Vindhyas)"),
                 ("Which three kingdoms rose in the south from about 400 BCE?", "the " + key("Cholas, Cheras") + " and " + key("Pānḍyas")))),
        tip("More flexible then:", "in early times people could change occupation; the varṇa-jāti system became rigid only much later.")))
    s.append(card(4, "Questions and activities", "81",
        do("\U0001F50D", "Answer the chapter questions."),
        answers((("How were rulers chosen in early Vedic society? (Q2)", "the rājā took counsel from an " + key("assembly of elders") + "; in the gaṇa states the assembly itself " + key("selected the ruler")),
                 ("Why was iron metallurgy so important for urbanism? (Q4)", "iron " + key("ploughs raised farm output") + " and iron " + key("weapons strengthened armies") + ", helping cities and states grow"))),
        own("Questions 1 and 3 (discussing Kauṭilya's advice for a kingdom, and which sources a historian would use to study the mahājanapadas) are for your own discussion and reflection.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "What is an empire?", "87 to 91",
        do("\U0001F451", "Answer about empires and how they work."),
        answers((("What is an empire?", "a collection of " + key("smaller kingdoms or territories") + " under one powerful ruler; the word comes from the Latin " + key("imperium") + " ('supreme power')"),
                 ("What is a tributary (or vassal)?", "a ruler who has " + key("submitted to an emperor") + " and pays tribute — money, grain, animals — as a sign of loyalty"),
                 ("Name a few features of an empire.", "a strong " + key("army") + ", an " + key("administration") + " that collects taxes, laws and a " + key("currency") + ", control of resources, and " + key("roads") + " and other networks"),
                 ("What were traders' guilds called, and who led them?", key("śhrenīs") + "; each had an " + key("elected head") + " and set its own rules"))),
        tip("Routes of trade:", "the Uttarapatha and Dakṣhiṇapatha carried goods, pilgrims and armies across the land.")))
    s.append(card(2, "Magadha, the Nandas and the Greeks", "93 to 98",
        do("⚔️", "Answer about the rise of Magadha and Alexander."),
        answers((("Why did Magadha rise to power?", "its " + key("fertile Ganga plains") + ", forests, elephants and " + key("iron ore") + ", plus rivers for trade"),
                 ("Who founded the Nanda dynasty?", key("Mahāpadma Nanda") + ", around the 5th century BCE; its last, unpopular king was Dhana Nanda"),
                 ("Who was Pāṇini?", "the great " + key("Sanskrit grammarian") + " who composed the Aṣhṭādhyāyi in about 3,996 sūtras"),
                 ("Who was Alexander, and how far did he reach?", "a Greek king of " + key("Macedonia") + " who conquered Persia and, in 327–325 BCE, reached India and defeated " + key("Porus") + " in Punjab"))),
        tip("A homesick army:", "Alexander's tired soldiers refused to march further into India, and he turned back, dying in Babylon at just 32.")))
    s.append(card(3, "The mighty Mauryas and Aśhoka", "98 to 109",
        do("\U0001F981", "Answer about the Maurya empire."),
        answers((("Who founded the Maurya empire, and with whose help?", key("Chandragupta Maurya") + " (around 321 BCE), guided by his mentor " + key("Kauṭilya") + " (Chāṇakya)"),
                 ("What is the saptānga in Kauṭilya's Arthaśhāstra?", "the " + key("seven limbs of a kingdom") + " — king, ministers, territory and people, forts, treasury, army, and allies"),
                 ("What changed Aśhoka's life?", "the terrible " + key("Kalinga war") + "; seeing the death and destruction, he turned to " + key("peace and non-violence") + " and the Buddha's teaching"),
                 ("In what language and script were Aśhoka's edicts written?", key("Prakrit") + ", written in the " + key("Brahmi") + " script"),
                 ("What became India's national emblem?", "the four lions of the " + key("Sarnath pillar capital") + ", with the motto " + key("satyameva jayate") + " ('truth alone triumphs')"))),
        tip("A great communicator:", "Aśhoka called himself 'Devanampiya Piyadasi' and spread his message of dharma on rocks and pillars across the empire.")))
    s.append(card(4, "Questions and activities", "114, 115",
        do("\U0001F4DC", "Answer the chapter questions."),
        answers((("How is an empire different from a kingdom? (Q1)", "an empire is " + key("many kingdoms under one emperor") + ", with an army, administration, currency and control of resources; a kingdom is a single smaller state"),
                 ("Why are the Mauryas considered important? (Q4)", "they built a " + key("vast, well-run empire") + " with strong trade, coins, planned cities, administration, and great art and architecture"))),
        own("Questions 3, 5, 6, 7, 8 and 9 (why Alexander matters, Kauṭilya's ideas today, an essay on Aśhoka, his tolerance of other faiths, a Brahmi-script project, and an imagined journey) are for your own writing and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The Age of Reorganisation", "118 to 123",
        do("\U0001F5FA️", "Answer about the period after the Mauryas."),
        answers((("Why is this period called the 'age of reorganisation'?", "after the Maurya empire broke up, the regions were " + key("reorganised into many new kingdoms") + " competing to grow powerful"),
                 ("Who ended the Maurya empire, and founded which dynasty?", key("Puṣhyamitra Śhunga") + " (around 185 BCE), who founded the " + key("Śhunga dynasty")),
                 ("Name the home-grown and the foreign dynasties of this age.", "from within: " + key("Śhungas, Chedis, Sātavāhanas, Cholas, Cheras, Pānḍyas") + "; from outside: " + key("Indo-Greeks, Śhakas, Kuṣhāṇas")),
                 ("Who compiled the Yoga Sūtras in this period?", key("Patañjali")))),
        tip("The aśhvamedha yajña:", "a ruler let a horse wander freely; land it crossed unchallenged became his, proving his power.")))
    s.append(card(2, "The Sātavāhanas, Chedis and the south", "124 to 134",
        do("\U0001F6A2", "Answer about the Deccan and southern kingdoms."),
        answers((("Where did the Sātavāhanas rule, and why were they called 'Andhras'?", "they ruled the " + key("Deccan") + " (Andhra Pradesh, Telangana, Maharashtra), with capitals at " + key("Amrāvatī and Pratiṣhṭhāna")),
                 ("Which Sātavāhana king was named after his mother?", key("Gautamīputra Sātakarṇi") + ", named after his mother Gautamī Balaśhrī"),
                 ("Who was Khāravela?", "a Chedi king of " + key("Kalinga") + ", a Jain 'monk-king' remembered in the " + key("Hāthīgumphā inscription")),
                 ("What is the Sangam literature?", "the oldest literature of " + key("south India") + ", from the 'Sangam Age', much used by historians"),
                 ("What did the Chola king Karikāla build?", "the " + key("Kallaṇai (Grand Anicut)") + " on the Kāveri, making the delta the 'rice bowl of the South'"))),
        tip("The Tale of the Anklet:", "the epic Silappadikāram tells of Kaṇṇagi and Kovalan and the dharma of a just ruler.")))
    s.append(card(3, "Invaders who became Indian", "134 to 141",
        do("\U0001FA99", "Answer about the Indo-Greeks, Śhakas and Kuṣhāṇas."),
        answers((("Who were the Indo-Greeks?", "the " + key("satraps") + " left behind by Alexander, who set up independent kingdoms and blended Greek and Indian culture"),
                 ("What calendar came from the Śhakas (Indo-Scythians)?", "the " + key("Śhaka Samvat") + ", 78 years behind the Gregorian calendar, made India's National Calendar in 1957"),
                 ("Who was the greatest Kuṣhāṇa ruler?", key("Kaṇiṣhka") + ", titled 'mahārāja rājadhirāja devaputra'; the Kuṣhāṇas controlled much of the Silk Route"),
                 ("Name the two schools of art of this age.", "the " + key("Gāndhāra school") + " (grey schist, Greco-Roman + Indian) and the " + key("Mathurā school") + " (red sandstone, Indian style)"))),
        tip("Sanskrit epics:", "the Mahābhārata and Rāmāyaṇa were given shape in this age of rich cultural exchange.")))
    s.append(card(4, "Questions and activities", "143",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why was the post-Maurya era called the era of reorganisation? (Q1)", "the old regions " + key("broke into many new kingdoms") + " that kept competing, through warfare and matrimonial alliances, to grow powerful"),
                 ("Which rulers used their mother's name in their title, and why? (Q3)", "the " + key("Sātavāhanas") + " (e.g. Gautamīputra Sātakarṇi) — showing the honoured place of the mother and queen"))),
        own("Questions 2, 4, 5 and 6 (a note on Sangam literature, a note on a kingdom you find interesting, designing your own kingdom and emblem, and marking ancient structures on a map) are for your own writing and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "A new power: the Guptas", "146 to 152",
        do("\U0001F3DB️", "Answer about the rise of the Gupta empire."),
        answers((("When did the Gupta empire flourish, and from which capital?", "from the " + key("3rd to the 6th century CE") + ", with its capital at " + key("Pāṭaliputra") + " (present-day Patna)"),
                 ("What is the Iron Pillar of Delhi famous for?", "it is over 1,600 years old and " + key("still does not rust") + "; it was erected under " + key("Chandragupta II") + " and dedicated to Viṣhṇu"),
                 ("Who was Samudragupta, and which inscription praises him?", "a great " + key("warrior king") + " whose deeds are praised in the " + key("prayāga praśhasti") + " by the court poet Harisena"),
                 ("By which other name was Chandragupta II known?", key("Vikramāditya")))),
        tip("Named after grandfather:", "Chandragupta II was named after his grandfather Chandragupta I — a tradition some Indian families still follow.")))
    s.append(card(2, "A traveller and the administration", "153 to 156",
        do("\U0001F9ED", "Answer about Gupta society and governance."),
        answers((("Which Chinese traveller visited India in the Gupta age?", key("Faxian") + ", who came early in the 5th century CE to study Buddhism and wrote a travelogue"),
                 ("What did Faxian say about the people?", "they were " + key("numerous and happy") + ", the cities rich, with charity houses giving the poor and sick food and medicine"),
                 ("Who was Prabhāvatī Gupta?", "daughter of Chandragupta II, married into the " + key("Vākāṭaka") + " kingdom and later its " + key("regent ruler")),
                 ("How did the Guptas govern their large empire?", "they divided it into provinces and gave " + key("land grants") + " (recorded on " + key("copper plates") + ") to local rulers and priests"))),
        tip("Weigh every source:", "Faxian praised the cities, yet also noted the harsh treatment of the chanḍālas — so historians check many sources.")))
    s.append(card(3, "The classical age of creativity", "157 to 162",
        do("\U0001F52D", "Answer about the great minds of the Gupta age."),
        answers((("Why is the Gupta period called the 'classical age'?", "a long peace let " + key("art, literature, science and mathematics") + " flourish together"),
                 ("What did Āryabhaṭa discover?", "he said the " + key("Earth spins on its axis") + ", explained eclipses and gave the year's length — in his book the Āryabhaṭīya"),
                 ("Who was Varāhamihira?", "an astronomer of Ujjayinī who wrote the encyclopedic " + key("Bṛihat Samhitā")),
                 ("Who was Kālidāsa?", "the great Sanskrit poet, famous for " + key("Meghadūtam") + " ('The Cloud Messenger')"),
                 ("Which empire ended the Gupta age?", "repeated attacks by the " + key("Hūṇa") + " tribe from central Asia, along with internal conflicts"))),
        tip("Āyurveda codified:", "the Charaka Saṃhitā and Suśhruta Saṃhitā were given their final shape in the Gupta period.")))
    s.append(card(4, "Questions and activities", "165, 166",
        do("\U0001F3DB️", "Answer the chapter questions and match the sites."),
        answers((("Which Gupta ruler was known as 'Vikramāditya'? (Q2)", key("Chandragupta II")),
                 ("Who were the Pallavas, and where did they rule? (Q6)", "a southern dynasty with their capital at " + key("Kānchipuram") + " ('city of a thousand temples'), ruling parts of Tamil Nadu, Karnataka, Telangana and Andhra Pradesh"))),
        match([("", "Kānchipuram"), ("", "Ujjayinī"), ("", "Udayagiri"), ("", "Ajanta"), ("", "Pāṭaliputra")],
              [("", "City of a thousand temples"), ("", "Centre of learning"), ("", "Rock-cut caves of Viṣhṇu"), ("", "Cave paintings of the Jātakas"), ("", "Capital of the Guptas")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        own("Questions 1, 3, 4 and 7 (a letter from the Gupta empire, examining how peace helped progress, a court role-play and a heritage-site report) are for your own writing and activities.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Sacredness and sacred places", "168 to 172",
        do("\U0001F6D0", "Answer about sacred places and pilgrimage."),
        answers((("What does 'sacredness' mean in this chapter?", "finding something of deep " + key("religious or spiritual significance") + " — holy or divine; it may be a place, a journey, a route or the land itself"),
                 ("What is a tīrtha, and what is a tīrthayātrā?", "a " + key("sacred place") + " (literally a river-crossing) and a " + key("pilgrimage") + " to it — an outer and an inner journey"),
                 ("Name a sacred site each for Buddhism and Sikhism.", "Buddhism: the " + key("Mahabodhi Stūpa, Bodh Gaya") + "; Sikhism: the " + key("Akal Takht") + " at the Golden Temple, Amritsar"),
                 ("What are the Jain tīrthas linked with?", "places where the " + key("Tīrthankaras") + " attained liberation, such as Mount Abu, Girnar and Śhatruñjaya hill"))),
        tip("A hard climb:", "many hilltop shrines, like Sabarimala, need a difficult trek — a symbol of the effort of the inner path.")))
    s.append(card(2, "Sacred geography", "173 to 177",
        do("\U0001F5FA️", "Answer about India's networks of sacred sites."),
        answers((("Name three great networks of sacred sites across India.", "the " + key("chār dhām") + " (four corners), the " + key("12 jyotirlingas") + " (Śhiva) and the " + key("51 Shakti pīṭhas")),
                 ("How did these networks help unite India?", "pilgrims travelling to them " + key("covered the whole geography of India") + ", meeting its diverse people and sharing a common culture"),
                 ("Which rivers are invoked in the daily water mantra?", key("Ganga, Yamuna, Godavari, Sarasvati, Narmada, Sindhu") + " and " + key("Kaveri")),
                 ("Where and how often is the Kumbh Mela at Prayagraj held?", "at the " + key("sangam (confluence)") + " of the Ganga, Yamuna and unseen Sarasvati, every " + key("six years")))),
        tip("The whole land as the Mother:", "in the Shakti pīṭha story, parts of the divine mother's body fell across the land, making the land itself sacred.")))
    s.append(card(3, "Rivers, mountains and sacred groves", "175 to 182",
        do("\U0001F333", "Answer about sacred Nature and ecology."),
        answers((("Why are tīrthas often on rivers, hills or in forests?", "the " + key("natural landscape itself") + " is seen as sacred space (puṇyakṣhetra), so geography, culture and spirituality fuse together"),
                 ("Which tree is sacred to many Indian religions?", "the " + key("peepul (bodhi) tree") + " — its botanical name is Ficus religiosa"),
                 ("What is a 'sacred grove'?", "a " + key("natural forest protected") + " as the abode of a deity; it shelters great biodiversity and water bodies"),
                 ("Give an example of sacred geography beyond India.", "the Maori of New Zealand revere " + key("Taranaki Maunga") + ", a mountain recently given the rights of a human being"))),
        tip("Sacred ecology:", "seeing Nature as sacred has helped people protect rivers, trees and forests for thousands of years.")))
    s.append(card(4, "Questions and activities", "183, 184",
        do("\U0001F9ED", "Answer the chapter questions."),
        answers((("Why do people visit a tīrtha or sacred site? (Q4)", "for " + key("spiritual growth and devotion") + ", and because such journeys also bring people together and support trade"),
                 ("What is the two-fold significance of a pilgrimage? (Q8)", "it is both an " + key("outer journey") + " to a sacred place and an " + key("inner journey") + " of the spirit — and it fosters trade and cultural unity"))),
        own("Questions 1, 2, 3, 5, 6 and 7 (discussing David Suzuki's quotation, listing the sacred sites of your region, why Nature is sacred, how pilgrimage routes helped trade, how sacred places shape culture, and a project on two sites) are for your own enquiry and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Government, functions and democracy", "186 to 189",
        do("\U0001F3DB️", "Answer about what a government does."),
        answers((("Name the three functions of a government.", "the " + key("legislative") + " (making rules), the " + key("executive") + " (implementing them) and the " + key("judicial") + " (seeing they are followed)"),
                 ("What does 'democracy' mean?", "the " + key("'rule of the people'") + " — the people are the source of power and authority"),
                 ("How did Abraham Lincoln describe democracy?", "as a " + key("'government of the people, by the people, for the people'")),
                 ("What are four key questions that make governments differ?", "who gives it " + key("authority") + ", how it is " + key("formed") + ", what its " + key("parts") + " do, and what " + key("goals") + " it works for"))),
        tip("The school example:", "choosing one representative from each grade by voting is the democratic way to form a committee.")))
    s.append(card(2, "Forms of democracy", "191 to 196",
        do("\U0001F5F3️", "Answer about the kinds of democracy."),
        answers((("What are the fundamental principles of a democracy?", key("equality, freedom") + ", representative participation, " + key("universal adult franchise") + ", fundamental rights and an " + key("independent judiciary")),
                 ("What is the difference between direct and representative democracy?", "in " + key("direct") + " democracy people decide everything themselves (as in Switzerland); in " + key("representative") + " democracy they elect representatives (as in India)"),
                 ("What are the two forms of representative democracy?", key("parliamentary") + " (the executive is part of the legislature, as in India) and " + key("presidential") + " (the president is elected separately, as in the USA)"),
                 ("How often are general elections held in India and the USA?", "every " + key("five years") + " in India and every " + key("four years") + " in the USA"))),
        tip("Early republics:", "the Vajji mahājanapada's Lichchhavi clan chose leaders by merit, and the Chola Uttaramerur inscriptions record village elections.")))
    s.append(card(3, "Other forms of government", "198 to 205",
        do("\U0001F451", "Answer about non-democratic governments."),
        answers((("What are the two types of monarchy today?", key("absolute monarchy") + " (the monarch has all power, e.g. Saudi Arabia) and " + key("constitutional monarchy") + " (nominal king, real power with the PM, e.g. the UK)"),
                 ("What is a theocracy?", "a government ruled by " + key("religious rules and leaders") + " — for example Iran, Afghanistan and Vatican City"),
                 ("What is a dictatorship?", "a government where " + key("one person or a small group has absolute power") + " with no limits — e.g. Hitler in Germany, Idi Amin in Uganda"),
                 ("What is an oligarchy?", "rule by a " + key("small, powerful group") + " (from Greek olígos, 'few', and árkhō, 'to rule')"))),
        tip("Rājadharma:", "in India a king was expected to rule within dharma and put the people's welfare first — an ideal, not always achieved.")))
    s.append(card(4, "Match the practice to the government", "208",
        do("\U0001F9E9", "Match each practice to its type of government (Question 5)."),
        match([("⚖️", "All citizens are equal before the law"), ("\U0001F6D0", "Refers every decision to a religious leader"), ("\U0001F451", "After the queen's death her son became king"), ("\U0001F512", "The ruler is bound by no constitution")],
              [("", "Democracy"), ("", "Theocracy"), ("", "Monarchy"), ("", "Dictatorship")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        own("Questions 4, 6, 7 and 8 (whether democracy is the better form, finding the type of government of five countries, the hurdles to democracy, and how democracy differs from monarchy and dictatorship) are for your own research and discussion.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "What is a constitution?", "210 to 213",
        do("\U0001F4DC", "Answer about the idea of a constitution."),
        answers((("What is a constitution?", "a document that spells out a nation's " + key("basic principles and laws") + " — a kind of 'rulebook' for the country"),
                 ("What does it lay out?", "the " + key("three organs") + " of government and their roles, their " + key("checks and balances") + ", the " + key("rights and duties") + " of citizens, and the nation's long-term goals"),
                 ("When did the Constitution of India come into effect?", key("26 January 1950") + ", which we celebrate as Republic Day"),
                 ("How large is it, and how is it kept safe?", "it is the " + key("world's largest written constitution") + " (25 parts, 12 schedules), preserved in a " + key("helium-filled glass case") + " in Parliament"))),
        tip("Who upholds it:", "the President takes an oath to preserve, protect and defend it; the PM, ministers and judges promise to follow it.")))
    s.append(card(2, "Writing the Constitution", "213 to 217",
        do("✍️", "Answer about how the Constitution was made."),
        answers((("Who wrote the Constitution, and over how long?", "the " + key("Constituent Assembly") + " (389 members, later 299; 15 women), over almost " + key("three years")),
                 ("Who chaired the Assembly and the Drafting Committee?", key("Dr. Rajendra Prasad") + " chaired the Assembly; " + key("Dr. B.R. Ambedkar") + " chaired the Drafting Committee"),
                 ("When was the Constitution adopted?", key("26 November 1949")),
                 ("What three sources influenced the Constitution?", "the " + key("freedom movement") + ", India's " + key("civilisational heritage") + ", and useful ideas from " + key("other countries'") + " constitutions"))),
        tip("Borrowed ideals:", "'liberty, equality, fraternity' came from France, the Directive Principles from Ireland, and the independent judiciary from the USA.")))
    s.append(card(3, "Key features and the Preamble", "220 to 225",
        do("⚖️", "Answer about the main parts of the Constitution."),
        answers((("What is the difference between Fundamental Rights and Directive Principles?", key("Fundamental Rights") + " are promises you can demand in court; the " + key("Directive Principles") + " are goals the government should aim for"),
                 ("When were the Fundamental Duties added?", "in " + key("1976") + " (Part IV-A)"),
                 ("Why is the Constitution called a 'living document'?", "it can be " + key("amended") + " as needs change — e.g. the Panchayati Raj system was added in 1992 (73rd Amendment)"),
                 ("What values does the Preamble declare India to be?", "a " + key("Sovereign, Socialist, Secular, Democratic Republic") + " securing Justice, Liberty, Equality and Fraternity"))),
        tip("A work of art:", "Prem Behari Narain Raizada wrote the text by hand and Nandalal Bose and his team illustrated its pages.")))
    s.append(card(4, "Questions and activities (crossword)", "227, 228",
        do("\U0001F9E9", "Answer the chapter questions and the crossword."),
        answers((("Which values are reflected: friends of all castes using the village well; children's education ensured? (Q2)", "the well shows " + key("equality (and fraternity)") + "; the education of children is the " + key("right to education")),)),
        tip("Crossword answers (Q7):", "Across — 2 legislature, 7 duties, 8 Supreme Court, 9 republic, 10 amendment. Down — 1 Constituent Assembly, 3 preamble, 4 constitution, 5 helium, 6 rights.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "The barter system", "230 to 236",
        do("\U0001F91D", "Answer about exchange before money."),
        answers((("What is the barter system?", "exchanging " + key("goods and services directly") + " for other goods and services, without money"),
                 ("What commodities were used in barter?", key("cowrie shells, salt, tea, tobacco, cloth, cattle") + " and seeds"),
                 ("What is the 'double coincidence of wants'?", "when two people must each " + key("have exactly what the other wants") + " and be willing to swap — hard to find"),
                 ("Name the other problems of barter.", "no " + key("common measure of value") + ", and the problems of " + key("divisibility, portability") + " and " + key("durability")))),
        tip("Barter lives on:", "the Junbeel Mela in Assam is a 500-year-old fair where people still trade goods without money.")))
    s.append(card(2, "Why we need money", "236, 237",
        do("\U0001F4B0", "Answer about what money does."),
        answers((("Why did money come into existence?", "as trade grew, a " + key("common medium of exchange") + " was needed to make buying and selling easy"),
                 ("What are the main functions of money?", "a " + key("medium of exchange") + ", a " + key("store of value") + ", a " + key("measure of value") + ", and a standard of deferred payment"),
                 ("What is a 'store of value'?", "money can be " + key("kept and used later") + ", unlike wheat that would rot or be eaten"),
                 ("What is a 'standard of deferred payment'?", "money is accepted for paying " + key("later") + ", so you can pay part now and the rest afterwards"))),
        tip("Necessity invents:", "'necessity is the mother of invention' — the trouble with barter is exactly what led to money.")))
    s.append(card(3, "The journey of money", "238 to 243",
        do("\U0001FA99", "Answer about coins, paper money and digital money."),
        answers((("What were ancient Indian coins called, and made of?", key("kārṣhāpaṇas or paṇas") + ", made of gold, silver and copper, with symbols (rūpas) punched on them"),
                 ("Which modern words come from 'paṇa'?", key("paṇaṁ") + " (Tamil, Telugu, Malayalam) and " + key("haṇa") + " (Kannada) for money"),
                 ("Where was paper money first used, and when did it reach India?", "first in " + key("China") + "; it was introduced in India in the " + key("late 18th century")),
                 ("Who alone may issue currency in India today?", "the " + key("Reserve Bank of India (RBI)")),
                 ("Name some forms of digital money.", key("debit cards, credit cards, net banking") + " and " + key("UPI") + " (scanned through QR codes)"))),
        tip("The rupee sign:", "the ₹ symbol was adopted in 2010, designed by Udaya Kumar of IIT Bombay.")))
    s.append(card(4, "Questions and activities", "244, 245",
        do("\U0001F4D6", "Answer the chapter questions."),
        answers((("What were the limitations of the barter system? (Q2)", "the " + key("double coincidence of wants") + ", no common measure of value, and problems of " + key("divisibility, portability and durability")),
                 ("What were the salient features of ancient Indian coins? (Q3)", "made of " + key("gold, silver and copper") + ", called paṇas, with punched symbols (rūpas) of animals, trees, kings or deities"))),
        own("Questions 5, 6, 7, 8 and 9 (how Indian coins spread across countries, the value of a paṇa from the Arthaśhāstra, a cowrie-shell skit, RBI security features, and an interview on cash vs UPI) are for your own enquiry and activities.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "What is a market?", "250 to 253",
        do("\U0001F6D2", "Answer about markets and prices."),
        answers((("What is a market?", "a place (or website) where people " + key("buy and sell goods and services") + "; also called bazaar, haat or mārukatté"),
                 ("What was the Hampi Bazaar?", "a prosperous 16th-century market of the " + key("Vijayanagara Empire") + ", opposite the Virupaksha temple, called the 'best-provided city in the world'"),
                 ("What is a price?", "the amount at which a " + key("buyer is willing to buy and a seller to sell") + " a good or service"),
                 ("How is a just price reached?", "buyers and sellers " + key("negotiate and bargain") + " until a mutually agreeable price is found"))),
        tip("Price finds its level:", "over time, the amount sellers offer and the amount buyers want settle the price that is 'just right'.")))
    s.append(card(2, "Markets around us", "254 to 261",
        do("\U0001F3EC", "Answer about the kinds of markets."),
        answers((("What are physical and online markets?", "in a " + key("physical market") + " buyers and sellers meet in person; in an " + key("online market") + " they transact over apps or websites"),
                 ("What is the difference between domestic and international markets?", "a " + key("domestic market") + " is within a country's borders; an " + key("international market") + " involves exports and imports across borders"),
                 ("What do wholesalers and retailers do?", key("wholesalers") + " buy in bulk from producers and store it; " + key("retailers") + " sell in small quantities to final consumers"),
                 ("How do goods flow in a physical market?", key("producer") + " → wholesaler (godowns, mandīs) → " + key("distributor") + " → retailer → " + key("consumer")))),
        tip("Famous markets:", "Surat is Asia's oldest textile market and the world's largest diamond-cutting hub; Imphal's Ima Keithal is run by about 3,000 women.")))
    s.append(card(3, "Government and quality in markets", "265 to 269",
        do("⚖️", "Answer about the government's role and quality marks."),
        answers((("What are four ways the government acts in markets?", "it " + key("controls some prices") + ", ensures " + key("quality and safety") + ", curbs " + key("pollution and other harms") + ", and provides " + key("public goods")),
                 ("How does price control protect people?", "a " + key("maximum price") + " on lifesaving drugs protects buyers; a " + key("minimum price") + " on wheat, paddy and maize protects farmers"),
                 ("What does the FSSAI mark mean?", "the " + key("Food Safety and Standards Authority of India") + " has tested the food and found it safe to eat"),
                 ("Name three other quality marks.", "the " + key("ISI mark") + " (BIS), " + key("AGMARK") + " (farm produce) and the " + key("BEE Star") + " rating (energy efficiency)"))),
        tip("Public goods:", "parks, roads and policing earn no profit, so the government provides them for everyone.")))
    s.append(card(4, "Match the market to its feature", "271",
        do("\U0001F9E9", "Match each type of market with its feature (Question 4)."),
        match([("\U0001F3EA", "Physical market"), ("\U0001F4F1", "Online market"), ("\U0001F1EE\U0001F1F3", "Domestic market"), ("\U0001F30F", "International market"), ("\U0001F4E6", "Wholesale market"), ("\U0001F6CD️", "Retail market")],
              [("", "Needs buyers and sellers present in person"), ("", "Buyers and sellers meet virtually, any time"), ("", "Stays within a nation's boundaries"), ("", "Goods flow outside the nation's boundaries"), ("", "Deals in bulk quantities"), ("", "Serves the final consumers")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        own("Questions 1, 2, 3, 5, 6, 7, 8, 9 and 10 (features of a market you visited, the epigraph, the guava seller and farmer, high prices with few buyers, bargaining vs a super bazaar, wasted tomatoes, a school fair, checking certification marks, and designing a soap label) are for your own observation and activities.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Geographical Diversity of India.pdf",
         title="Geographical Diversity of India", unit="Exploring Society &middot; India and the World", build=ch1),
    dict(number=2, file="02 - Understanding the Weather.pdf",
         title="Understanding the Weather", unit="Exploring Society &middot; India and the World", build=ch2),
    dict(number=3, file="03 - Climates of India.pdf",
         title="Climates of India", unit="Exploring Society &middot; India and the World", build=ch3),
    dict(number=4, file="04 - New Beginnings - Cities and States.pdf",
         title="New Beginnings: Cities and States", unit="Exploring Society &middot; Tapestry of the Past", build=ch4),
    dict(number=5, file="05 - The Rise of Empires.pdf",
         title="The Rise of Empires", unit="Exploring Society &middot; Tapestry of the Past", build=ch5),
    dict(number=6, file="06 - The Age of Reorganisation.pdf",
         title="The Age of Reorganisation", unit="Exploring Society &middot; Tapestry of the Past", build=ch6),
    dict(number=7, file="07 - The Gupta Era - An Age of Tireless Creativity.pdf",
         title="The Gupta Era: An Age of Tireless Creativity", unit="Exploring Society &middot; Tapestry of the Past", build=ch7),
    dict(number=8, file="08 - How the Land Becomes Sacred.pdf",
         title="How the Land Becomes Sacred", unit="Exploring Society &middot; Cultural Heritage", build=ch8),
    dict(number=9, file="09 - From the Rulers to the Ruled - Types of Governments.pdf",
         title="From the Rulers to the Ruled: Types of Governments", unit="Exploring Society &middot; Governance and Democracy", build=ch9),
    dict(number=10, file="10 - The Constitution of India — An Introduction.pdf",
         title="The Constitution of India — An Introduction", unit="Exploring Society &middot; Governance and Democracy", build=ch10),
    dict(number=11, file="11 - From Barter to Money.pdf",
         title="From Barter to Money", unit="Exploring Society &middot; Economic Life", build=ch11),
    dict(number=12, file="12 - Understanding Markets.pdf",
         title="Understanding Markets", unit="Exploring Society &middot; Economic Life", build=ch12),
]
