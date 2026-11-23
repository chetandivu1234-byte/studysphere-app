"""Class 6 Social Science — "Exploring Society: India and Beyond" (English):
illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (fees1 series) that were downloaded and read.
The "Questions, activities and projects", "Let's explore" and "Think about it"
exercises are the source of truth; questions that depend on the student's own
place, observation, discussion or project work are marked own(...) instead of
inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Maps and their components", "8 to 12",
        do("\U0001F5FA️", "Answer about maps, scale and direction."),
        answers((("What is a map?", "a " + key("drawing (representation) of an area") + " seen as if from the top — of a village, a district, a country or the whole world"),
                 ("What are the three main components of a map?", key("distance, direction") + " and " + key("symbols")),
                 ("What does the scale of a map tell us?", "how a distance on the map matches the real distance on the ground, e.g. " + key("1 cm = 500 m")),
                 ("Name the four cardinal directions.", key("north, east, south, west") + " (north at the top; clockwise to east, south, west)"),
                 ("What is an atlas?", "a " + key("book or collection of maps")))),
        tip("Three kinds of maps:", "physical maps show natural features, political maps show countries and states, and thematic maps show one special kind of information.")))
    s.append(card(2, "Latitude and longitude", "12 to 17",
        do("\U0001F30D", "Answer about the grid lines on the globe."),
        answers((("What is latitude?", "the distance of a place " + key("from the Equator") + ", measured in degrees; the Equator is " + key("0°")),
                 ("What are the latitudes of the two poles?", key("90°N") + " (North Pole) and " + key("90°S") + " (South Pole)"),
                 ("What is the Prime Meridian?", "the reference line for longitude, " + key("0°") + ", passing through " + key("Greenwich") + " (fixed in 1884)"),
                 ("How do the two coordinates help us?", key("latitude and longitude together") + " can locate any place on Earth, e.g. Delhi at about 29°N, 77°E"))),
        tip("An older prime meridian:", "centuries before Greenwich, India used the madhya rekhā passing through Ujjayinī (Ujjain), a great centre of astronomy.")))
    s.append(card(3, "Time zones and IST", "20 to 23",
        do("\U0001F552", "Answer about longitude and time."),
        answers((("The Earth turns 360° in 24 hours, so how much is that each hour?", key("15° per hour") + " (15 × 24 = 360)"),
                 ("Why is it 5:30 pm in India when it is 12 noon in London?", "Indian Standard Time (IST) is " + key("5 hours 30 minutes ahead") + " of Greenwich Mean Time (GMT)"),
                 ("Why do large countries have more than one time zone?", "they are too wide for one local time — the " + key("USA has 6") + " time zones and " + key("Russia has 11")),
                 ("What is the International Date Line?", "the line at about " + key("180° longitude") + ", opposite the Prime Meridian; crossing it changes the date by one day"))),
        tip("Local vs standard time:", "every meridian has its own local time, but a country picks one standard time so clocks match across it.")))
    s.append(card(4, "True or false, and the crossword", "24, 25",
        do("✅", "Mark each statement true or false (Question 7), and the crossword answers (Question 8)."),
        answers((("All parallels of latitude have the same length.", key("False") + " — they grow smaller towards the poles; only the Equator is the longest"),
                 ("The length of a meridian of longitude is half that of the Equator.", key("True") + " — a meridian is a half-circle, the Equator a full circle"),
                 ("The South Pole has a latitude of 90°S.", key("True")),
                 ("In Assam, the local time and the IST are identical.", key("False") + " — Assam is in the east, so its local time runs ahead of IST"),
                 ("Lines separating the time zones are identical with meridians of longitude.", key("False") + " — they bend to follow country borders"),
                 ("The Equator is also a parallel of latitude.", key("True") + " — it is the 0° parallel"))),
        tip("Crossword answers:", "Across — 1 scale, 4 globe, 5 Equator, 6 Greenwich, 8 map, 10 latitude. Down — 2 longitude, 3 coordinates, 6 grid, 7 IST, 9 North, 11 IDL.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The blue planet: water and land", "28 to 31",
        do("\U0001F30A", "Answer about oceans and continents."),
        answers((("Why does Earth look blue from space?", "about " + key("three-fourths") + " of its surface is covered with " + key("water") + "; land is a little over one-fourth"),
                 ("What is an ocean? And a continent?", "an ocean is a " + key("very large body of water") + "; a continent is a " + key("large continuous expanse of land")),
                 ("Where is freshwater found?", "in " + key("glaciers, rivers, lakes") + ", the atmosphere and underground as " + key("groundwater") + " — only a small part of Earth's water"),
                 ("Which hemisphere has more land?", "the " + key("Northern Hemisphere") + " has more land; the Southern has more water"))),
        tip("Planet's lungs:", "ocean plants make more than half the world's oxygen, which is why the oceans are called the lungs of the planet.")))
    s.append(card(2, "The five oceans", "31, 32",
        do("\U0001F5FA️", "Name and rank the oceans."),
        answers((("Name the five oceans.", key("Pacific, Atlantic, Indian, Southern (Antarctic)") + " and " + key("Arctic")),
                 ("Which is the largest ocean? And the smallest?", "the " + key("Pacific") + " is largest; the " + key("Arctic") + " is smallest"),
                 ("Are the oceans separate?", key("No") + " — they are all connected; the dividing lines on maps are only conventions"),
                 ("What are the two parts of the Indian Ocean beside India?", "the " + key("Arabian Sea") + " to the west and the " + key("Bay of Bengal") + " to the east"))),
        tip("Order by size:", "Pacific, then Atlantic, Indian, Southern, and the Arctic the smallest.")))
    s.append(card(3, "Continents and islands", "34 to 37",
        do("\U0001F30F", "Answer about continents, islands and the 2004 tsunami."),
        answers((("How many continents are there?", "most commonly " + key("seven") + ": Asia, Africa, North America, South America, Antarctica, Europe, Australia"),
                 ("What is an island?", "a piece of " + key("land surrounded by water on all sides") + " (smaller than a continent)"),
                 ("Which is the largest island in the world?", key("Greenland")),
                 ("Name India's two major island groups.", key("Andaman and Nicobar") + " Islands (Bay of Bengal) and " + key("Lakshadweep") + " Islands (Arabian Sea)"),
                 ("What struck the Indian Ocean on 26 December 2004?", "a powerful " + key("tsunami") + " caused by an earthquake near Indonesia; more than two lakh people died"))),
        tip("Olympic rings:", "the five rings stand for the five inhabited continents — Africa, America, Asia, Australia and Europe.")))
    s.append(card(4, "Explain the terms, and the crossword", "39, 40",
        do("\U0001F4DA", "Explain the terms (Question 1) and solve the crossword (Question 4)."),
        answers((("Continent", "a large continuous " + key("landmass") + ", such as Asia or Africa"),
                 ("Ocean", "a " + key("very large body of salty water") + " — the Pacific is the largest"),
                 ("Island", key("land surrounded by water") + " on all sides, like Greenland or the Andamans"))),
        tip("Crossword answers:", "Across — 1 oxygen, 3 continent, 6 Asia, 8 plastic, 10 Antarctica. Down — 2 Greenland, 4 tsunami, 5 Australia, 7 Pacific, 9 island.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The three landforms", "42 to 57",
        do("⛰️", "Answer about mountains, plateaus and plains."),
        answers((("What are the three main landforms?", key("mountains, plateaus") + " and " + key("plains")),
                 ("How do we recognise a mountain?", "by a " + key("broad base, steep slopes and a narrow summit") + "; lower, rounded highlands are called hills"),
                 ("What is a plateau?", "a landform that " + key("rises above the surrounding land with a flat top") + " and often steep sides; called the 'storehouse of minerals'"),
                 ("What are plains, and why are they good for farming?", "flat or gently rolling land (usually under 300 m); rivers deposit " + key("sediments") + " that make the soil " + key("fertile")))),
        tip("Young and old:", "the Himalayas are 'young' mountains with sharp peaks and still rising; the Aravallis are 'old' and rounded by erosion.")))
    s.append(card(2, "Mountains and plateaus of the world", "45 to 52",
        do("\U0001F3D4️", "Answer about famous mountains and plateaus."),
        answers((("Which is the highest mountain in the world?", key("Mount Everest") + " (8,848 m), between Nepal and Tibet"),
                 ("Name the great mountain ranges.", "the " + key("Himalayas") + " (Asia), the " + key("Alps") + " (Europe) and the " + key("Andes") + " (South America)"),
                 ("Which is the highest plateau, and the 'Roof of the World'?", "the " + key("Tibetan Plateau")),
                 ("Which minerals come from the Chhota Nagpur Plateau?", key("iron, coal") + " and " + key("manganese")),
                 ("Who was the first Indian woman to climb Everest?", key("Bachendri Pal") + ", in 1984"))),
        tip("Many names:", "Everest is called Chomolungma ('Mother Goddess of the World') in Tibet and Sagarmatha in Nepal.")))
    s.append(card(3, "Life in the plains", "53 to 56",
        do("\U0001F33E", "Answer about rivers and life in the plains."),
        answers((("Which river is the largest from the Himalayas?", "the " + key("Ganga") + " (about 2,500 km), with tributaries like the Yamuna"),
                 ("How many people live in India's Ganga plain?", "about " + key("40 crore") + " — more than one-fourth of India's population"),
                 ("Name some crops grown in the Ganga plain.", "food crops like " + key("rice, wheat, maize, barley, millets") + " and fibre crops like " + key("cotton, jute, hemp")),
                 ("Name a hot desert and a cold desert.", "hot: the " + key("Thar") + " (India) or Sahara; cold: the " + key("Gobi") + " in Asia"))),
        tip("Terrace farming:", "on steep mountain slopes, farmers cut steps into the land so they can grow crops.")))
    s.append(card(4, "True or false, and match the pairs", "57, 58",
        do("\U0001F9E9", "Mark true or false (Q4) and match the pairs (Q5)."),
        answers((("The Himalayas are young mountains with rounded tops.", key("False") + " — young, but with sharp, tall peaks"),
                 ("Mountains and hills belong to the same type of landform.", key("True")),
                 ("Ganga is a tributary of the Yamuna.", key("False") + " — the Yamuna is a tributary of the Ganga"),
                 ("All deserts are hot.", key("False") + " — the Gobi is a cold desert"),
                 ("Melting snow feeds rivers.", key("True")))),
        match([("\U0001F3D4️", "Mount Everest"), ("\U0001F30D", "Mount Kilimanjaro"), ("\U0001F3DE️", "Roof of the world"), ("\U0001F42A", "Camels"), ("\U0001F35A", "Rice fields"), ("\U0001F6A3", "Yamuna")],
              [("", "Climbing"), ("", "Africa"), ("", "Plateau"), ("", "Desert"), ("", "Ganga plains"), ("", "Tributary")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        tip("Remember:", "the Tibetan plateau is the 'roof of the world', and the Ganga plains are famous for rice fields.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Who studies the past", "60, 61",
        do("\U0001F50D", "Answer about history and those who study it."),
        answers((("What is history?", "the " + key("study of the human past")),
                 ("What do archaeologists do?", "study the past by " + key("digging up remains") + " — tools, pots, beads, bones, bricks, burnt grains"),
                 ("What do palaeontologists study?", "the remains of plants, animals and humans from millions of years ago, as " + key("fossils")),
                 ("What do anthropologists study?", key("human societies and cultures") + " from the oldest times to the present"))),
        tip("Geologists too:", "geologists study the physical Earth — its soil, stones, hills, rivers, seas and oceans.")))
    s.append(card(2, "Measuring historical time", "61 to 65",
        do("\U0001F4C5", "Answer about CE, BCE, centuries and millenniums."),
        answers((("What do CE and BCE stand for?", key("Common Era") + " (once 'AD') and " + key("Before Common Era") + " (once 'BC')"),
                 ("How many years are in a century? A millennium?", "a century is " + key("100 years") + "; a millennium is " + key("1,000 years")),
                 ("Which century are we in now?", "the " + key("21st century CE") + " (2001 to 2100)"),
                 ("How do you count years between a BCE and a CE date?", key("add them and subtract 1") + " (because there is no 'year zero')"))),
        tip("Indian calendars:", "a pañchānga uses the positions of the sun and moon to list months and predict eclipses, sunrise, sunset and festivals.")))
    s.append(card(3, "Sources of history and early humans", "67 to 73",
        do("\U0001F3FA", "Answer about sources and the earliest humans."),
        answers((("Name some sources of history.", key("archaeological finds, inscriptions, literature, coins") + ", foreign accounts, oral sources and artistic works"),
                 ("How long have modern humans (Homo sapiens) been on Earth?", "about " + key("300,000 (three lakh) years")),
                 ("How did early humans get their food?", "they were " + key("hunters and gatherers") + ", living in bands in caves or rock shelters and using fire"),
                 ("What changed after the last Ice Age (ended about 12,000 years ago)?", "people began " + key("settling down, farming cereals") + " and " + key("domesticating animals") + " near rivers"))),
        tip("Like detectives:", "historians gather clues from many sources, match them like a jigsaw, and decide which to trust — just as detectives do.")))
    s.append(card(4, "Working with dates", "74",
        do("\U0001F5D3️", "Solve the date exercises (Question 3)."),
        answers((("Put these in order: 323 CE, 323 BCE, 100 CE, 100 BCE, 1900 BCE, 1090 CE, 2024 CE.", key("1900 BCE, 323 BCE, 100 BCE, 100 CE, 323 CE, 1090 CE, 2024 CE")),
                 ("King Chandragupta was born in 320 CE — which century?", "the " + key("4th century CE")),
                 ("Rani of Jhansi was born in 1828 — which century, and how long before 1947?", "the " + key("19th century CE") + "; " + key("119 years") + " before Independence"),
                 ("Turn '12,000 years ago' into a date.", "about " + key("10,000 BCE")))),
        tip("Why subtract 1:", "there is no year zero, so from 2 BCE to 2 CE only 3 years pass (2 + 2 − 1 = 3).")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The names Indians gave India", "77 to 80",
        do("\U0001F4DC", "Answer about India's ancient Indian names."),
        answers((("What is India's most ancient text, and what did it call the northwest?", "the " + key("Ṝig Veda") + " called it " + key("Sapta Sindhava") + ", the 'land of the seven rivers'"),
                 ("What does 'Bhāratavarṣha' mean?", "the " + key("country of the Bharatas") + "; 'Bharata' first appears in the Ṝig Veda"),
                 ("What does 'Jambudvīpa' mean?", "the " + key("island of the jamun tree") + "; Emperor Aśhoka used it for the whole of India"),
                 ("What does the Viṣhṇu Purāṇa say Bhārata is?", "the land " + key("north of the ocean and south of the snowy mountains")))),
        tip("In the Constitution:", "it opens with 'India, that is Bharat'; the Hindi version says 'Bhārat arthāth India'.")))
    s.append(card(2, "The names foreigners gave India", "81 to 83",
        do("\U0001F30F", "Answer about India's names from abroad."),
        answers((("Which foreigners first named India, and what did they call it?", "the " + key("Persians") + ", about the 6th century BCE, called it " + key("Hind, Hidu or Hindu") + " (from Sindhu)"),
                 ("Did the Persian word 'Hindu' mean the Hindu religion?", key("No") + " — it was only a " + key("geographical name") + " for the land of the Sindhu (Indus)"),
                 ("What did the ancient Greeks call India?", key("Indoi or Indike") + " (they dropped the 'h' of Hindu), which became 'India'"),
                 ("Who was Xuanzang?", "a " + key("Chinese traveller") + " who came to India in the 7th century CE and took Buddhist texts back to China"))),
        tip("One source, many names:", "Hindu, Indoi, India and the Chinese Yindu all grew from 'Sindhu', the name of the Indus River.")))
    s.append(card(3, "True or false", "83",
        do("✅", "Mark each statement true or false (Question 2)."),
        answers((("The Ṝig Veda describes the entire geography of India.", key("False") + " — it names only the northwest, the Sapta Sindhava"),
                 ("The Viṣhṇu Purāṇa describes the entire Subcontinent.", key("True")),
                 ("In Aśhoka's time, 'Jambudvīpa' included today's India and parts of Afghanistan, Bangladesh and Pakistan.", key("True")),
                 ("The Mahābhārata lists many regions, including Kashmir, Kutch and Kerala.", key("True")),
                 ("In ancient Persian, the word 'Hindu' refers to the Hindu religion.", key("False") + " — it was purely geographical"),
                 ("'Bhārata' is a name given to India by foreign travellers.", key("False") + " — it was an Indian name"))),
        tip("Remember:", "'Hindustān' first appeared in a Persian inscription about 1,800 years ago, not a Greek one.")))
    s.append(card(4, "Why travellers came to India", "84",
        do("\U0001F9ED", "Think about the journeys to ancient India."),
        own("For Question 1 (the quotation), Question 3 (a name you would choose), and Question 4 (why people travelled to India), these are for your own imagination and class discussion. Possible motivations to travel to India included trade, learning and knowledge, pilgrimage, curiosity, and sometimes conquest — discuss and add your own.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What is a civilisation?", "86 to 88",
        do("\U0001F3DB️", "Answer about the idea of civilisation."),
        answers((("Name a few features of a civilisation.", key("government, towns and cities, crafts, trade, writing") + ", cultural ideas and a " + key("productive agriculture")),
                 ("Which was India's earliest civilisation, and when?", "the " + key("Indus–Sarasvatī (Harappan)") + " civilisation, about " + key("2600 to 1900 BCE")),
                 ("Why are its people called 'Harappans'?", key("Harappa") + " (today in Pakistan) was the " + key("first city of this civilisation to be excavated")),
                 ("Where did civilisation first begin in the world?", "in " + key("Mesopotamia") + " (modern Iraq and Syria), about 6,000 years ago"))),
        tip("First Urbanisation:", "the rise of these planned cities is called the 'First Urbanisation of India'.")))
    s.append(card(2, "Harappan cities and water", "90 to 95",
        do("\U0001F3D9️", "Answer about town-planning and water management."),
        answers((("How were the larger Harappan cities planned?", "with " + key("wide streets") + " along the cardinal directions, fortifications, and an " + key("'upper town' and 'lower town'")),
                 ("What were the houses made of?", key("bricks") + " — and small and big houses had the " + key("same quality of construction")),
                 ("What is the famous tank at Mohenjo-daro called?", "the " + key("Great Bath") + ", lined with waterproof bitumen (tar)"),
                 ("How did Dholavira manage water?", "with large " + key("reservoirs") + " cut into rock (the largest 33 m long), joined by underground drains"))),
        tip("Clean cities:", "Harappans built covered drains under their streets to carry away waste water — a sign of a high civic sense.")))
    s.append(card(3, "Food, trade and the end", "96 to 103",
        do("\U0001F33E", "Answer about Harappan life, trade and decline."),
        answers((("What did the Harappans grow and eat?", key("barley, wheat, millets") + ", sometimes rice, pulses and vegetables; they were the first in Eurasia to grow " + key("cotton")),
                 ("What did the Harappans trade?", "they exported ornaments, " + key("carnelian beads") + " and shell bangles, and used land, river and " + key("sea routes") + " (the Lothal dockyard)"),
                 ("What were the small Harappan seals used for?", "made of steatite, they showed animals and " + key("writing (still undeciphered)") + " and were used in trade"),
                 ("Why did the civilisation decline around 1900 BCE?", "mainly a " + key("climate change (less rainfall)") + " and the " + key("drying up of the Sarasvatī River") + "; there is no sign of war"))),
        tip("A peaceful people:", "the Harappans seem to have kept no army or weapons of war; much of their culture passed on to later India.")))
    s.append(card(4, "Match the city to its region", "90",
        do("\U0001F9E9", "Match each Harappan city to its modern state or region (Let's explore, page 90)."),
        match([("\U0001F3DB️", "Dholavira"), ("\U0001F3DB️", "Harappa"), ("\U0001F3DB️", "Kalibangan"), ("\U0001F3DB️", "Mohenjo-daro"), ("\U0001F3DB️", "Rakhigarhi")],
              [("", "Gujarat"), ("", "Punjab (Pakistan)"), ("", "Rajasthan"), ("", "Sindh (Pakistan)"), ("", "Haryana")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Many names:", "it is called Indus, Harappan, Indus–Sarasvatī or Sindhu–Sarasvatī because its cities grew along both the Indus and the Sarasvatī rivers.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The Vedas and Vedic culture", "106 to 109",
        do("\U0001F4DC", "Answer about the Vedas."),
        answers((("What does the word 'Veda' mean, and how many Vedas are there?", "'Veda' means " + key("knowledge") + "; there are " + key("four") + " — Ṝig, Yajur, Sāma and Atharva"),
                 ("How were the Vedas passed down?", "as thousands of hymns " + key("recited orally (memorised)") + ", not written, with hardly any change"),
                 ("Who composed the Vedic hymns?", "the " + key("rishis (male seers)") + " and " + key("rishikās (female seers)")),
                 ("What does 'ekam sat viprā bahudhā vadanti' mean?", "'The Existent is " + key("one") + ", but sages give it many names'"))),
        tip("A world honour:", "in 2008 UNESCO recognised Vedic chanting as a masterpiece of the oral and intangible heritage of humanity.")))
    s.append(card(2, "Upanishads, Vedanta and Yoga", "109, 110",
        do("\U0001F9D8", "Answer about the schools of thought from the Vedas."),
        answers((("What new ideas did the Upaniṣhads introduce?", key("rebirth") + " (being born again) and " + key("karma") + " (our actions and their results)"),
                 ("What does the Vedanta school teach?", "that everything is one divine essence called " + key("brahman") + " — 'aham brahmāsmi', I am brahman"),
                 ("What is the ātman?", "the " + key("Self") + " — the divine essence in every being, ultimately one with brahman"),
                 ("What is Yoga, as a school of thought?", "a method to " + key("realise brahman") + " in one's own consciousness"))),
        tip("Foundations of Hinduism:", "together, Vedanta, Yoga and the other Vedic schools became the base of what we call Hinduism today.")))
    s.append(card(3, "Buddhism and Jainism", "110 to 116",
        do("☸️", "Answer about the Buddha and Mahāvīra."),
        answers((("Who was the Buddha, and what does the name mean?", key("Siddhārtha Gautama") + ", born at Lumbini; 'Buddha' means the " + key("enlightened (awakened) one")),
                 ("What did the Buddha realise was the source of suffering?", key("avidyā (ignorance)") + " and " + key("attachment")),
                 ("Who was Mahāvīra?", "Prince " + key("Vardhamāna") + ", born near Vaiśhālī; 'Mahāvīra' means 'great hero'"),
                 ("Name the three central Jain teachings.", key("ahimsa") + " (non-hurting), " + key("anekāntavāda") + " (truth has many sides) and " + key("aparigraha") + " (non-possession)"))),
        tip("A shared trunk:", "Vedic, Buddhist and Jain schools differ, yet share ideas like dharma, karma, rebirth and the search to end suffering.")))
    s.append(card(4, "Folk and tribal roots; true or false", "120 to 123",
        do("✅", "Answer about tribal traditions and mark the true/false statements."),
        answers((("How many tribes did India have in 2011?", "about " + key("705 tribes") + ", some 104 million people"),
                 ("The Vedic hymns were written on palm-leaf manuscripts.", key("False") + " — they were recited and memorised orally"),
                 ("The Vedas are India's oldest texts.", key("True")),
                 ("Buddhism is older than the Vedas.", key("False") + " — the Vedas are far older"),
                 ("Jainism emerged as a branch of Buddhism.", key("False") + " — Jainism is a separate, very ancient school"),
                 ("Tribal belief systems are limited to spirits and minor deities.", key("False") + " — many also have a supreme being, like Donyipolo or Singbonga"))),
        tip("Give and take:", "folk, tribal and Hindu beliefs have enriched each other for millenniums — the banyan tree is a fine symbol of this living culture.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Unity in diversity", "126",
        do("\U0001F91D", "Answer about India's unity in diversity."),
        answers((("What is India's population, roughly?", "over " + key("1.4 billion") + " — about 18 percent of the world's people"),
                 ("What did the 'People of India' project count?", key("4,635 communities") + ", " + key("325 languages") + " and 25 scripts"),
                 ("What is meant by 'unity in diversity'?", "beneath India's great variety (the 'many') there is a shared " + key("underlying unity") + " (the 'one')"))),
        tip("Diversity enriches:", "Indian culture celebrates diversity because it does not divide us — it enriches us.")))
    s.append(card(2, "Food and clothing", "127 to 131",
        do("\U0001F35B", "Answer about staple foods and the sari."),
        answers((("Which food grains are common across India?", "cereals like " + key("rice, wheat, barley") + ", millets like " + key("bajra, jowar, ragi") + ", and " + key("pulses") + " (dals, grams)"),
                 ("What is the sari?", "a single unstitched " + key("length of cloth") + " worn across most of India, in cotton, silk or synthetic fabric"),
                 ("Name a few famous silk saris.", key("Banarasi, Kanjivaram, Paithani, Patan Patola, Muga") + " and Mysore"),
                 ("How does the sari show unity in diversity?", "it is " + key("one dress") + " (unity) worn and woven in " + key("hundreds of ways") + " (diversity)"))),
        tip("Famous cotton:", "India once made the world's finest cotton; a printed cloth called 'chintz' grew so popular that England and France banned its import.")))
    s.append(card(3, "Festivals and epics", "131 to 135",
        do("\U0001FA94", "Answer about shared festivals and literature."),
        answers((("Which harvest festival is celebrated across India around 14 January?", key("Makara Sankrānti") + " — called Pongal, Lohri, Magh Bihu, Uttarayan and more"),
                 ("What is the Pañchatantra?", "an ancient Sanskrit " + key("collection of animal stories") + " (2,200+ years old) with about 200 versions in 50+ languages"),
                 ("Name India's two great epics.", "the " + key("Rāmāyaṇa") + " and the " + key("Mahābhārata")),
                 ("In the Rāmāyaṇa, whom does Rāma defeat, with whose help?", "the demon " + key("Rāvaṇa") + ", with his brother Lakṣhmaṇa and " + key("Hanuman")))),
        tip("Many retellings:", "the two epics have countless regional and tribal versions, weaving a shared culture across India and much of Asia.")))
    s.append(card(4, "Discuss and explore", "136",
        do("\U0001F5E3️", "The chapter's questions are for discussion and project work."),
        own("Questions 1 to 5 (discussing the quotations, choosing Pañchatantra and folk stories, finding art based on a story, and Nehru's quotation) are for your own reflection and class discussion. Base your answers on the stories, art and festivals you know from your own region.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "The family", "137 to 139",
        do("\U0001F46A", "Answer about families."),
        answers((("Why is the family important?", "it is the " + key("fundamental and most ancient unit") + " of any society"),
                 ("What is a joint family?", "one where " + key("several generations live together") + " — grandparents, parents, uncles, aunts, cousins"),
                 ("What is a nuclear family?", "just a " + key("couple and their children") + " (or one parent and children)"),
                 ("Why is there no word for 'cousin' in most Indian languages?", "because cousins are simply counted as " + key("brothers and sisters") + ", showing the deep family bond"))),
        tip("Many kinship words:", "Indian languages have far more family terms than English — like bua, tau, tai, chacha, mausi, nana and nani.")))
    s.append(card(2, "Roles, responsibilities and values", "139 to 143",
        do("\U0001F49B", "Answer about roles and values in the family."),
        answers((("What are family relationships based on?", key("love, care, cooperation") + " and interdependence; cooperation means working together"),
                 ("How is the family a 'school'?", "children learn values there such as " + key("ahimsa, dāna (giving), sevā (service)") + " and tyāga (sacrifice)"),
                 ("What does following our dharma mean?", key("doing our duty") + " — an important principle of Indian culture"))),
        tip("Sharing:", "in Shalini's story, the family bought festival clothes for everyone, showing how families support each other and share what they have.")))
    s.append(card(3, "Community", "143 to 148",
        do("\U0001F3D8️", "Answer about communities."),
        answers((("What is a community?", "a group of " + key("connected families and people") + " who come together and support each other"),
                 ("Why do communities make rules about shared resources?", "to share " + key("water, grazing land and forest produce") + " fairly, and give everyone secure access"),
                 ("What is the halma tradition of the Bhil community?", "coming together to help in a crisis — they " + key("planted trees and harvested rainwater") + " near Jhabua, without pay"),
                 ("Give an example of an urban community.", "a " + key("Residents' Welfare Association") + ", which makes its own rules on waste, cleanliness and pets"))),
        tip("Interdependence:", "communities depend on one another — a Residents' Welfare Association still needs traders for supplies and workers for waste.")))
    s.append(card(4, "Rules and community support", "148",
        do("\U0001F91D", "The chapter's questions are for reflection and observation."),
        own("Questions 1 to 3 (rules in your family and neighbourhood, whether some rules are unfair, and situations where community support helped) are your own answers — write or draw them from what you have seen around you.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Governance and government", "150, 153",
        do("\U0001F4DC", "Answer about why we need rules and government."),
        answers((("What is governance?", "the process of " + key("taking decisions, making rules") + " and making sure they are followed"),
                 ("What is a government?", "the " + key("system or group that makes the rules") + " and ensures they are followed"),
                 ("What are the more important rules called?", key("laws")),
                 ("Why do we need rules in a society?", "to keep " + key("order and harmony") + " — without them, society could not function"))),
        tip("A say for citizens:", "rules are not fixed forever — citizens also have a say in the laws and rules that govern society.")))
    s.append(card(2, "The three organs of government", "153 to 157",
        do("⚖️", "Answer about the branches of government."),
        answers((("What does the legislature do?", "it " + key("makes (and changes) laws") + ", through an assembly of the people's representatives"),
                 ("What does the executive do?", "it " + key("implements the laws") + " — the head of state, ministers and enforcement agencies"),
                 ("What does the judiciary do?", "the " + key("system of courts") + " decides if a law is broken and the action to take"),
                 ("What is the 'separation of powers'?", "keeping the three organs " + key("separate") + ", so each provides " + key("checks and balances") + " on the others"))),
        tip("Mottoes of wisdom:", "the Government of India's motto is Satyameva Jayate, 'Truth alone triumphs'; the Supreme Court's is 'Where there is dharma, there is victory'.")))
    s.append(card(3, "The three levels of government", "155 to 159",
        do("\U0001F3DB️", "Answer about the tiers of government in India."),
        answers((("What are the three levels of government in India?", key("local, State") + " and " + key("Central (Union)")),
                 ("Which two houses form the national legislature?", "the " + key("Lok Sabha") + " and the " + key("Rajya Sabha")),
                 ("Who is the executive head at the Centre, and who is the nominal head?", "the " + key("Prime Minister") + " is the executive head; the " + key("President") + " is the nominal head"),
                 ("Who was Dr. A.P.J. Abdul Kalam?", "the " + key("11th President of India") + " (2002–2007), the scientist called the 'Missile Man of India'"))),
        tip("Why three levels:", "a small flood is handled locally, a bigger one by the State, and a massive one by the Centre — each level deals with different matters.")))
    s.append(card(4, "Democracy", "159 to 161",
        do("\U0001F5F3️", "Answer about democracy (Questions 1 and 2)."),
        answers((("What does 'democracy' mean?", "from the Greek dēmos (people) and kratos (rule) — the " + key("rule of the people")),
                 ("What is the difference between direct and representative democracy?", "in " + key("direct") + " democracy people vote on issues themselves; in " + key("representative") + " democracy they elect members (MLAs, MPs) to decide for them"),
                 ("What kind of democracy is India, and how large?", "a " + key("representative democracy") + " — the " + key("world's largest") + ", with about 970 million voters in 2024"),
                 ("What is grassroots democracy?", "a system that lets " + key("ordinary citizens take part") + " in the decisions that affect them"))),
        own("Question 4 (the COVID-19 lockdown project — listing the actions taken and which tiers and organs of government were involved) is for your own research and class work.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "The Panchayati Raj system", "163 to 165",
        do("\U0001F3D8️", "Answer about rural local government."),
        answers((("What is a Panchayat?", "a " + key("village council") + " — a form of local " + key("self-government") + " that brings decisions close to the people"),
                 ("What are the three tiers of Panchayati Raj?", "the " + key("village (Gram Panchayat)") + ", the " + key("block (Panchayat Samiti)") + " and the " + key("district (Zila Parishad)")),
                 ("How many villages, towns and cities does India have?", "about " + key("600,000 villages") + ", 8,000 towns and over 4,000 cities, with about two-thirds of people in rural areas"))),
        tip("The real India:", "Gandhi said 'the real India lives in its villages', which is why grassroots self-government matters.")))
    s.append(card(2, "The Gram Panchayat", "165 to 167",
        do("\U0001F5F3️", "Answer about the village-level council."),
        answers((("Who elects the members of the Gram Panchayat?", "the " + key("Gram Sabha") + " — all the adult voters of the village"),
                 ("What is the head of a Gram Panchayat called?", "the " + key("Sarpanch") + " or Pradhan"),
                 ("Who assists the Gram Panchayat?", "a " + key("Panchayat Secretary") + " (meetings and records) and a " + key("Patwari") + " (land records)"),
                 ("What is the Child-Friendly Panchayat Initiative?", "it lets " + key("children's voices be heard") + " through Bal Sabhas and Bal Panchayats"))),
        tip("Women leading:", "one-third of the seats are reserved for women, and more and more women are now becoming Sarpanchs.")))
    s.append(card(3, "Block and district levels", "169 to 171",
        do("\U0001F3E2", "Answer about the higher tiers."),
        answers((("What does the Panchayat Samiti (block level) do?", "it is the " + key("link between the Gram Panchayat and the Zila Parishad") + ", coordinating development plans"),
                 ("What fraction of seats is reserved for women at all levels?", key("one-third")),
                 ("Who controls the Panchayati Raj institutions?", "the " + key("States") + ", so their structure differs a little from State to State"),
                 ("Which ancient text described a village-to-capital administration?", "the " + key("Arthaśhāstra") + " by Kauṭilya (Chāṇakya), about 2,300 years ago"))),
        tip("A rural road scheme:", "the Pradhan Mantri Gram Sadak Yojana builds all-weather roads to connect villages.")))
    s.append(card(4, "Name the three tiers", "171",
        do("\U0001F4DD", "Name the tiers and their key work (Question 1)."),
        answers(((" 1.", key("Gram Panchayat") + " (village) — handles local needs: water, roads, school, sanitation"),
                 (" 2.", key("Panchayat Samiti") + " (block) — links villages and coordinates their development plans"),
                 (" 3.", key("Zila Parishad") + " (district) — plans and oversees development across the whole district"))),
        own("Questions 2 to 4 (a letter to the Sarpanch, the kind of person a member should be, and solving the highway-crossing problem) are for your own writing and discussion.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Urban local bodies", "174 to 177",
        do("\U0001F3D9️", "Answer about local government in towns and cities."),
        answers((("What are 'urban local bodies'?", "the " + key("local government structures in towns and cities")),
                 ("What does it mean that they are 'decentralised'?", "local people have a " + key("direct say") + " in how their area is managed, instead of a distant central authority"),
                 ("What is a ward?", "a " + key("small unit") + " a city is divided into; ward committees run health camps, campaigns and report local problems"),
                 ("Name some functions of urban local bodies.", key("garbage collection, infrastructure, local taxes") + ", running schemes and burial grounds"))),
        tip("Citizens' duty:", "if people segregate waste and report a leak quickly, the local body can do its work far better — that is participatory democracy.")))
    s.append(card(2, "Three kinds of urban body", "177 to 179",
        do("\U0001F3DB️", "Answer about the types of urban local bodies."),
        answers((("Which body governs a city of over 10 lakh people?", "a " + key("Municipal Corporation") + " (also called Mahanagar Nigam)"),
                 ("Which body governs a town of 1 to 10 lakh people?", "a " + key("Municipal Council") + " (also called Nagar Palika)"),
                 ("Which body governs a smaller town?", "a " + key("Nagar Panchayat")),
                 ("Which is the oldest municipal institution in India?", "the " + key("Madras Corporation") + " (now Greater Chennai Corporation), set up in 1688"))),
        tip("Cleanest city:", "Indore has been named India's cleanest city under Swachh Survekshan for seven years in a row — helped by its citizens.")))
    s.append(card(3, "Compare rural and urban", "180, 181",
        do("\U0001F504", "Answer on how urban and rural local government compare."),
        answers((("How is an urban local body like a village Panchayat?", "both have " + key("elected members") + " who represent local people and take decisions for them"),
                 ("Why is urban governance more complex?", "a city is " + key("bigger, busier and more diverse") + " than a village, so its system must be more complex too"),
                 ("How do urban local bodies get their funds?", "mainly from " + key("local taxes, fees and charges") + " — such as property tax and water charges"))),
        tip("Same idea:", "as Anita and Sameer agreed, city or village, the idea is the same — everyone's voice matters.")))
    s.append(card(4, "Act and explore", "181, 182",
        do("\U0001F4A7", "The chapter's questions are for discussion and action."),
        own("Questions 1 to 5 (what to do about a leaking pipe, inviting a local-body member, listing people's expectations, the marks of a good urban body, and comparing rural and urban systems) are for your own observation and class discussion.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Economic and non-economic activities", "185 to 187",
        do("\U0001F4BC", "Answer about the two kinds of activity."),
        answers((("What is an economic activity?", "one done " + key("in exchange for money") + " or money's worth — like a farmer selling produce or a lawyer earning a fee"),
                 ("What is a non-economic activity?", "one that " + key("does not earn money") + ", done out of " + key("love, care, gratitude or respect") + " — like parents cooking for the family"),
                 ("Is a salaried Air Force pilot doing an economic activity?", key("Yes") + " — she serves the country and is paid a salary"),
                 ("When Rohan teaches computer skills free at the weekend, what is it?", "a " + key("non-economic activity") + ", done voluntarily without pay"))),
        tip("Both matter:", "non-economic activities earn no money, but they build the care and welfare that hold families and society together.")))
    s.append(card(2, "How people are paid", "188 to 190",
        do("\U0001F4B0", "Answer about the ways work is paid for."),
        answers((("What is a salary?", "a " + key("fixed regular payment") + " (usually monthly) from an employer to an employee"),
                 ("What is a wage?", "a payment for a " + key("specific period of work") + ", such as a daily wage for a farm labourer"),
                 ("What is a fee?", "a payment for " + key("professional advice or services") + ", as paid to a doctor or lawyer"),
                 ("What is 'payment in kind'?", "a " + key("non-cash payment") + " for work — like Sahil getting part of his pay in mangoes"))),
        tip("Value addition:", "a carpenter buys wood for ₹600 and sells a chair for ₹1,000; the extra ₹400 is the value his skill and effort added.")))
    s.append(card(3, "The value of non-economic work", "191 to 193",
        do("\U0001F91D", "Answer about selfless service and community work."),
        answers((("What is sevā?", key("selfless service") + " — such as the free langar (community kitchen) at a gurudwara"),
                 ("What is the Swachh Bharat Abhiyan?", "the " + key("collective effort of all citizens to keep surroundings clean")),
                 ("What is Van Mahotsav?", "the " + key("festival of forests") + ", with tree-planting drives to value and protect trees"))),
        tip("Why it counts:", "serving others without expecting anything in return builds gratitude, satisfaction and a stronger community.")))
    s.append(card(4, "Economic vs non-economic", "193",
        do("\U0001F4D6", "Answer the chapter questions."),
        answers((("How are economic activities different from non-economic ones?", "economic ones are done " + key("for money or money's worth") + "; non-economic ones are done " + key("without earning money") + ", out of love or service"),
                 ("What kinds of economic activities do people do?", key("selling goods, farming, services and jobs") + " — any work done for payment"),
                 ("In what ways are people paid for economic activities?", "by " + key("salary, wage, fee") + " or " + key("payment in kind")))),
        tip("Remember:", "the same person may do both — a pilot earns a salary (economic) and may also teach children for free (non-economic).")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "The three economic sectors", "196 to 201",
        do("\U0001F3ED", "Answer about how economic activities are grouped."),
        answers((("Into which three sectors are economic activities grouped?", key("primary, secondary") + " and " + key("tertiary")),
                 ("What is the primary sector?", "activities that depend " + key("directly on nature") + " — farming, mining, fishing, forestry, raising livestock"),
                 ("What is the secondary sector?", "activities that " + key("transform raw materials into goods") + " — manufacturing, construction, electricity"),
                 ("What is the tertiary (service) sector?", "activities that " + key("provide services") + " — transport, banking, communication, healthcare, trade"))),
        tip("From raw to ready:", "grain becomes flour (secondary), iron ore becomes steel for cars, and cotton becomes cloth.")))
    s.append(card(2, "The AMUL story", "202 to 205",
        do("\U0001F95B", "Answer about the AMUL dairy cooperative."),
        answers((("What is a cooperative?", "a group who " + key("voluntarily come together") + " to meet their needs, own it jointly and decide collectively"),
                 ("Why did the Anand farmers form a cooperative?", "to stop depending on " + key("middlemen") + " who paid them very little; Sardar Vallabhbhai Patel advised it"),
                 ("When was AMUL set up, and by whom?", "in " + key("1946") + ", led by " + key("Tribhuvandas Patel") + " and Dr. " + key("Varghese Kurien")),
                 ("How does the AMUL story show all three sectors?", "milking cows (" + key("primary") + "), making butter and powder (" + key("secondary") + "), and transport and retail (" + key("tertiary") + ")"))),
        tip("Many cooperatives:", "others include Nandini (Karnataka), Mother Dairy (Delhi-NCR), Aavin (Tamil Nadu) and Verka (Punjab).")))
    s.append(card(3, "The sectors question", "208",
        do("\U0001F4D6", "Answer the chapter questions."),
        answers((("What is the primary sector, and how does it differ from the secondary?", "primary " + key("takes raw materials from nature") + " (farming, mining); secondary " + key("processes them into products") + " (flour, furniture)"),
                 ("How does the secondary sector depend on the tertiary sector?", "factories need " + key("transport, banking and trade") + " to get raw materials and to sell their goods"))),
        tip("Recycling paper:", "recycling one tonne of paper saves 17 trees and uses about 70 percent less energy and water than making new paper.")))
    s.append(card(4, "Show the interdependence", "208",
        do("\U0001F501", "The flow-diagram question is yours to draw."),
        own("Question 3 (a flow diagram showing how primary, secondary and tertiary sectors depend on each other) and the neighbourhood activity are your own work. Example: cotton farm (primary) → cloth factory (secondary) → shop selling clothes (tertiary).")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Locating Places on the Earth.pdf",
         title="Locating Places on the Earth", unit="Exploring Society &middot; India and the World", build=ch1),
    dict(number=2, file="02 - Oceans and Continents.pdf",
         title="Oceans and Continents", unit="Exploring Society &middot; India and the World", build=ch2),
    dict(number=3, file="03 - Landforms and Life.pdf",
         title="Landforms and Life", unit="Exploring Society &middot; India and the World", build=ch3),
    dict(number=4, file="04 - Timeline and Sources of History.pdf",
         title="Timeline and Sources of History", unit="Exploring Society &middot; Tapestry of the Past", build=ch4),
    dict(number=5, file="05 - India, That Is Bharat.pdf",
         title="India, That Is Bharat", unit="Exploring Society &middot; Tapestry of the Past", build=ch5),
    dict(number=6, file="06 - The Beginnings of Indian Civilisation.pdf",
         title="The Beginnings of Indian Civilisation", unit="Exploring Society &middot; Tapestry of the Past", build=ch6),
    dict(number=7, file="07 - India's Cultural Roots.pdf",
         title="India’s Cultural Roots", unit="Exploring Society &middot; Cultural Heritage", build=ch7),
    dict(number=8, file="08 - Unity in Diversity, or 'Many in the One'.pdf",
         title="Unity in Diversity, or ‘Many in the One’", unit="Exploring Society &middot; Cultural Heritage", build=ch8),
    dict(number=9, file="09 - Family and Community.pdf",
         title="Family and Community", unit="Exploring Society &middot; Governance and Democracy", build=ch9),
    dict(number=10, file="10 - Grassroots Democracy – Part 1 - Governance.pdf",
         title="Grassroots Democracy – Part 1: Governance", unit="Exploring Society &middot; Governance and Democracy", build=ch10),
    dict(number=11, file="11 - Grassroots Democracy – Part 2 - Local Government in Rural Areas.pdf",
         title="Grassroots Democracy – Part 2: Local Government in Rural Areas", unit="Exploring Society &middot; Governance and Democracy", build=ch11),
    dict(number=12, file="12 - Grassroots Democracy – Part 3 - Local Government in Urban Areas.pdf",
         title="Grassroots Democracy – Part 3: Local Government in Urban Areas", unit="Exploring Society &middot; Governance and Democracy", build=ch12),
    dict(number=13, file="13 - The Value of Work.pdf",
         title="The Value of Work", unit="Exploring Society &middot; Economic Life Around Us", build=ch13),
    dict(number=14, file="14 - Economic Activities Around Us.pdf",
         title="Economic Activities Around Us", unit="Exploring Society &middot; Economic Life Around Us", build=ch14),
]
