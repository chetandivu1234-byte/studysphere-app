# -*- coding: utf-8 -*-
"""Class 9 Social Science — "Understanding Society: India and Beyond" (English,
Part I): illustrated solution cards.

Class 9 is a new NEP textbook with no lower-grade twin, so every card is authored
directly from this book's own pages. Each answer is checked against the official
NCERT chapter PDFs (iest101-iest109) that were downloaded and read. The "Big
Questions", "Before we move on...", "Let's Explore/Recall" boxes and the
end-of-chapter "Questions and activities" are the source of truth; questions that
depend on the student's own place, observation, map work, drawing, discussion or
project are marked own(...) instead of inventing an answer. House style follows
class8_sst.py.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "What Social Science is", "1 to 4",
        do("\U0001F30D", "Answer about the meaning of Social Science."),
        answers((("What is Social Science?", "the " + key("systematic study of human society") + " — it explains not only what happened or where things are, but " + key("why events occur") + " and how people, environments, governments and economies are connected"),
                 ("How is Social Science different from the natural sciences?", "Physics, Chemistry and Biology study the " + key("natural world") + ", while Social Science studies " + key("society, institutions, cultures and human interactions")),
                 ("How does Social Science show up in everyday life?", "the house, food, roads, school and electricity you use all depend on " + key("systems of governance, economic production, social cooperation") + " and the natural environment"),
                 ("Which two old Indian ideas does the chapter give as examples?", "the " + key("Pañchamahābhūtas") + " (the five great elements) and " + key("vasudhaiva kuṭumbakam") + " — 'the world is one family'"))),
        tip("A long tradition:", "the Arthaśhāstra, attributed to Kauṭilya and composed about 2,300 years ago, shows that systematic thinking about governance and the economy is very old in India.")))
    s.append(card(2, "The four disciplines", "4 to 10",
        do("\U0001F4DA", "Answer about the branches of Social Science."),
        answers((("Which four core disciplines make up Social Science in Grades 9-10?", key("Geography") + ", " + key("History") + ", " + key("Political Science") + " and " + key("Economics")),
                 ("What does Geography study?", "the " + key("Earth, its environments") + " and the relationship between people and their surroundings — where things are, why they are there, and how places affect one another"),
                 ("What does History study?", "the " + key("human past") + " and how societies change over time, using sources and scientific methods such as carbon-14 dating and archaeology"),
                 ("What do Political Science and Economics study?", "Political Science studies " + key("governance, power, rights and responsibilities") + "; Economics studies how societies " + key("produce, distribute and use resources") + " to meet their needs"))),
        tip("Why four and not one:", "a single drought touches the environment, the economy, politics, society and culture at once, so society must be studied from many disciplines together.")))
    s.append(card(3, "How historians know the past", "6 to 8",
        do("\U0001F4DC", "Answer about the sources History uses."),
        answers((("What are literary sources?", "written records such as " + key("manuscripts, travelogues, memoirs, correspondence") + ", genealogical records, folklore and revenue documents — for example the Sāmaveda manuscript and the Tirukkuṟaḷ"),
                 ("What are archaeological sources?", key("material remains") + " — monuments, excavated sites, artefacts, sculptures and paintings, like a terracotta figurine of the Sindhu-Sarasvatī civilisation"),
                 ("What are epigraphic sources?", "texts and records " + key("inscribed on durable materials") + " like stone, metal plates or rock — such as a Brahmi inscription from the Gupta period"),
                 ("What are numismatic sources?", key("coins, currency and medals") + ", like a coin of King Samudragupta (4th century CE), which tell us about the economy, rulers, trade and culture"))),
        tip("Tools of Geography:", "Geography uses maps, globes, atlases and the Geographical Information System (GIS); you can even map your own village on NCERT's School Bhuvan portal.")))
    s.append(card(4, "Why we study Social Science", "10 to 12",
        do("\U0001F9ED", "Answer about the value of Social Science."),
        answers((("Why should we study Social Science?", "it helps us understand the " + key("systems society builds") + ", respect the diversity of languages and customs, take part responsibly in civic life, and ask informed questions about shared challenges"),
                 ("How does Social Science connect time?", "it links the " + key("past, present and future") + " — by understanding how past decisions shaped the present, we can make wiser choices for the future"),
                 ("What will the two-year journey (Grades 9-10) cover?", "how " + key("historical events") + " shaped the modern world, how " + key("geography") + " influences life, how " + key("political systems") + " work and how " + key("economies") + " organise production and development"))),
        own("The LET'S ANALYSE activity (observing a change in your locality over five years and presenting a report) and the LET'S EXPLORE map work are for your own observation and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The Earth's layers and its plates", "13 to 16",
        do("\U0001F30B", "Answer about the inside of the Earth and plate tectonics."),
        answers((("What are the three main layers of the Earth?", "the " + key("crust") + " (the outermost layer we live on), the " + key("mantle") + " (very thick and hot) and the " + key("core") + " (the innermost, extremely hot and heavy layer)"),
                 ("What is the lithosphere?", "the " + key("crust together with the upper part of the mantle") + "; it is broken into huge slabs called " + key("tectonic plates")),
                 ("What makes the tectonic plates move?", key("convection currents in the mantle") + " — heat from the Earth's core makes molten material rise while cooler material sinks, dragging the plates"),
                 ("What are the three kinds of plate boundaries?", key("convergent") + " (plates collide and raise fold mountains like the Himalayas), " + key("divergent") + " (plates move apart and magma forms new crust) and " + key("transform") + " (plates slide past each other, causing earthquakes, as at the San Andreas Fault)"))),
        tip("Why this matters:", "plate tectonics explains the big picture — how mountains, volcanoes, earthquakes and even continents are formed and shaped.")))
    s.append(card(2, "Internal and external forces", "17 to 24",
        do("⛰️", "Answer about the forces that shape the land."),
        answers((("What are internal (endogenic) forces?", "forces from " + key("inside the Earth") + " — earthquakes, volcanoes, folding and faulting — powered by the planet's internal heat; they build large features"),
                 ("What are external (exogenic) forces?", key("weathering and erosion") + " acting on the surface; they slowly wear down and carve smaller landforms"),
                 ("What is the difference between weathering and erosion?", key("weathering") + " is the breaking down of rock where it lies; " + key("erosion") + " is the wearing away and " + key("carrying off") + " of the broken material by an agent"),
                 ("Name the agents of gradation.", key("running water") + ", " + key("glaciers") + ", " + key("wind") + ", " + key("waves and tides") + " and " + key("underground water") + " — they level the land by erosion and deposition"))),
        tip("A balance of forces:", "internal forces build the land up, external forces wear it down; together they give the Earth its ever-changing surface.")))
    s.append(card(3, "Landforms made by water", "24 to 32",
        do("\U0001F30A", "Answer about landforms carved and built by rivers."),
        answers((("What is a meander?", "a " + key("winding curve or bend") + " in the middle or lower course of a river; cut-off meanders leave " + key("oxbow lakes")),
                 ("What is a delta?", "a " + key("fan-shaped or triangular") + " landform built where a river " + key("deposits sediment") + " at its mouth; deltas are very fertile and support dense settlement"),
                 ("How does underground water shape the land?", "it dissolves soft rock such as " + key("limestone") + " to make " + key("caves and sinkholes")),
                 ("Why are meandering rivers useful to people?", "they leave " + key("fertile soil") + " on their gentle slopes, so farms and towns grow there, and they help in navigation and irrigation"))),
        tip("Read the river:", "a young river in its upper course cuts valleys; in its middle and lower course it meanders and then builds deltas and floodplains.")))
    s.append(card(4, "Questions and activities", "37",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What energy drives the Earth's internal forces? (Q1)", "the Earth's own " + key("internal heat") + " — heat from the core sets up " + key("convection currents") + " in the mantle that move the plates"),
                 ("Why and where do earthquakes occur? Can they be predicted? (Q3)", "they occur mainly along " + key("plate boundaries") + ", where plates collide, move apart or slide past one another; the exact time of an earthquake " + key("cannot yet be reliably predicted")),
                 ("Why are plate movements linked to earthquakes and volcanoes? (Q4)", "the edges where plates meet are weak zones; as plates " + key("collide, separate or grind past") + " each other, the stress is released as earthquakes and lets magma rise as volcanoes"),
                 ("How are deforestation and erosion connected? (Q6)", "roots and plant cover " + key("hold the soil") + "; when forests are cut, bare soil is washed or blown away far faster, so " + key("deforestation speeds up erosion")))),
        own("Q2 (relating physiographic divisions to forces), Q5 (drawing a meander and delta), Q7-Q15 (erosion-protection plans, disaster mitigation, models, maps, posters, case studies and group projects) are for your own drawing, mapping and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The air around us", "39 to 48",
        do("\U0001F324️", "Answer about the atmosphere and its layers."),
        answers((("What is the atmosphere?", "the " + key("blanket of gases") + " surrounding the Earth; it supports life, forms clouds and causes rainfall"),
                 ("What are its two most abundant gases?", key("nitrogen (about 78%)") + " and " + key("oxygen (about 21%)") + ", with small amounts of argon, carbon dioxide, water vapour and dust"),
                 ("Name the five layers of the atmosphere, lowest first.", key("Troposphere") + ", " + key("Stratosphere") + ", " + key("Mesosphere") + ", " + key("Thermosphere") + " and " + key("Exosphere")),
                 ("Which layer holds our weather, and which protects us from the Sun's rays?", "the " + key("troposphere") + " holds nearly all weather; the " + key("stratosphere") + " contains the " + key("ozone layer") + " that filters harmful ultraviolet rays"))),
        tip("Why we don't feel the air's weight:", "air presses on us from every side and our bodies push back with an equal counter-pressure, so the two cancel out.")))
    s.append(card(2, "Weather, climate and India's seasons", "48 to 52",
        do("\U0001F321️", "Answer about weather, climate and the seasons."),
        answers((("What is the difference between weather and climate?", key("weather") + " is the hour-to-hour, day-to-day condition of the atmosphere; " + key("climate") + " is the " + key("average weather") + " of a place over a long period"),
                 ("What type of climate does India have?", "a " + key("tropical monsoon") + " climate, strongly shaped by the seasonal monsoon winds"),
                 ("Which four seasons does the India Meteorological Department (IMD) use?", key("Winter") + ", " + key("Summer") + " (pre-monsoon), " + key("Monsoon") + " (rainy) and " + key("Post-monsoon") + " (retreating monsoon)"),
                 ("In which layer do aeroplanes fly, and why?", "the " + key("stratosphere") + ", because it is " + key("free of clouds and weather disturbances") + ", giving a smooth, steady flight"))),
        tip("Who named the monsoon:", "Arab traders noticed the seasonal reversal of the winds and named it 'monsoon', from a word meaning season.")))
    s.append(card(3, "The monsoon and climate change", "52 to 56",
        do("\U0001F327️", "Answer about India's monsoon and a warming world."),
        answers((("What is a monsoon?", "a " + key("seasonal reversal of wind direction") + " through the year, caused mainly by the unequal heating of land and sea"),
                 ("How is the south-west (summer) monsoon formed?", "in summer the land heats faster than the sea, making " + key("low pressure over land") + "; moist winds then blow " + key("from sea to land") + " (June-September) and bring most of India's rain"),
                 ("How is the north-east (winter) monsoon different?", "in winter the land cools faster, making high pressure over it, so dry winds blow " + key("from land to sea") + " (October-February)"),
                 ("What is climate change, and how can we slow it?", "the " + key("long-term change in climate") + ", driven mainly by burning fuels and cutting trees (global warming); we can cut our " + key("carbon footprint") + " by saving energy, using renewables and planting trees"))),
        tip("Weather vs climate, once more:", "a rainy afternoon is weather; 'India has a monsoon climate' is a statement about climate.")))
    s.append(card(4, "Questions and activities", "57",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What is the atmosphere and what is it made of? (Q1)", "the " + key("envelope of gases") + " around the Earth — mainly " + key("nitrogen (78%)") + " and " + key("oxygen (21%)") + ", with small amounts of argon, carbon dioxide, water vapour and dust"),
                 ("Which are the four main seasons of India? (Q3)", key("Winter, Summer, Monsoon and Post-monsoon")),
                 ("Why do you not feel the pressure of the atmosphere? (Q4)", "because the air presses from all sides and our bodies exert an " + key("equal counter-pressure") + ", so the inside and outside pressures cancel"),
                 ("In which layer of the atmosphere do aeroplanes fly, and why? (Q5)", "in the " + key("stratosphere") + ", because it is " + key("cloud-free and calm") + ", with no weather disturbances"),
                 ("How do the troposphere and stratosphere differ? (Q6a)", "the " + key("troposphere") + " is the lowest layer, holds the weather and gets colder with height; the " + key("stratosphere") + " lies above it, is calm and holds the ozone layer"))),
        own("Q2 (drawing the atmosphere's structure), Q6b (comparing the monsoons in your own words) and Q7 (the temperature-rainfall graph work in Table 3.3) are for your own drawing, data study and reasoning.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Studying the earliest humans", "61 to 70",
        do("\U0001F9B4", "Answer about how we learn of early humans."),
        answers((("How do we study the time before writing?", "mainly through " + key("archaeological evidence") + " — tools, fossils and cave art — because written records did not yet exist"),
                 ("Where did humans evolve, and what happened next?", "early humans evolved in " + key("Africa") + " and gradually " + key("migrated") + " to different parts of the world; our species is " + key("Homo sapiens")),
                 ("Which early scripts began the 'historical' period?", "the " + key("cuneiform") + " of the Sumerians and the " + key("hieroglyphs") + " of Egypt (both deciphered); the " + key("Harappan (Sindhu) script") + " is still undeciphered"),
                 ("What is biological evolution versus cultural evolution?", key("biological evolution") + " is the slow physical and genetic change into modern humans; " + key("cultural evolution") + " is how humans learned to adapt — making tools, farming and building settlements"))),
        tip("A sense of scale:", "more than 99% of human history is the long age before writing; the last 5,000 years — the 'historical' period — are less than 1%.")))
    s.append(card(2, "The Stone Age and farming", "70 to 76",
        do("\U0001FAA8", "Answer about the ages of early humans."),
        answers((("Into which three stages is the Stone Age divided?", "the " + key("Palaeolithic") + " (Old Stone Age), the " + key("Mesolithic") + " (Middle) and the " + key("Neolithic") + " (New Stone Age)"),
                 ("How did Palaeolithic people live?", "as " + key("hunter-gatherers") + " who used stone tools such as " + key("handaxes, cleavers and scrapers") + " and lived in caves or open camps"),
                 ("What changed in the Neolithic period?", "the " + key("shift to farming") + " and the " + key("domestication of plants and animals") + " — the 'Neolithic Revolution' — leading to permanent villages, pottery and weaving"),
                 ("What came after the Stone Age?", "the " + key("Chalcolithic") + " period (copper used with stone), then the " + key("Bronze Age") + " civilisations with cities, writing and trade, and later the " + key("Iron Age")))),
        tip("An Indian landmark:", "Mehrgarh, in present-day Baluchistan, is one of the earliest Neolithic farming sites of the subcontinent.")))
    s.append(card(3, "The first river-valley civilisations", "76 to 92",
        do("\U0001F3DB️", "Answer about the earliest civilisations."),
        answers((("Which four early civilisations grew in river valleys?", "the " + key("Sindhu-Sarasvatī (Harappan)") + ", " + key("Mesopotamian") + ", " + key("Egyptian") + " and " + key("Chinese") + " — each developing independently about 5,000 years ago"),
                 ("What did the Sumerians of Mesopotamia achieve?", "they built temple-towers called " + key("ziggurats") + ", began " + key("cuneiform writing") + " around 3200 BCE, and invented the " + key("wheeled cart and the sailboat")),
                 ("What skill did the Harappans master?", key("water management") + " — check-dams ('gabarbands'), the great tanks of " + key("Dholavira") + " and the dockyard at " + key("Lothal")),
                 ("What features did these Bronze Age civilisations share?", key("urban centres") + ", " + key("writing") + ", " + key("trade") + ", organised " + key("administration") + " and clear social organisation"))),
        tip("Independent but alike:", "though these civilisations grew far apart, fertile river valleys led them to very similar inventions in farming, writing and city-building.")))
    s.append(card(4, "Questions and activities", "93",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why do historians divide early history into ages like Stone, Bronze and Iron? (Q3)", "because each age is marked by a major change in the " + key("materials and tools") + " people used; the classification tracks steady " + key("human progress") + " in technology and ways of life"),
                 ("Did life become easier or harder after farming began? (Q1)", "both — farming gave a " + key("steadier food supply") + " and permanent homes, but also brought " + key("hard labour") + ", dependence on good harvests and new diseases (give your own two reasons)"))),
        own("Q2, Q4-Q13 (explaining opportunities and challenges of early farming, imagining a Neolithic day, imagining the Harappan script deciphered, the Palaeolithic-Mesolithic-Neolithic table, comparing civilisations, the Code of Hammurabi, maps, scrapbooks and presentations) are for your own writing, research and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Vedic society and its assemblies", "96 to 108",
        do("\U0001F4DC", "Answer about early Indian society and governance."),
        answers((("How was society organised in the early Vedic period?", "people lived in " + key("janas") + " (clans bound by kinship); the Ṛigveda mentions about " + key("thirty janas") + ", and the word 'Bharata' appears as one of them"),
                 ("What was the role of the rājā?", "he was mainly a " + key("clan chief") + ", not an absolute ruler; he worked in " + key("consultation with assemblies") + ", ministers and officers"),
                 ("Which three assemblies guided early governance?", "the " + key("sabhā") + ", the " + key("samiti") + " and the " + key("vidhata") + " — bodies for collective discussion and decision"),
                 ("What is our earliest literary source for this age?", "the " + key("Ṛigveda") + ", whose hymns, read with archaeological evidence, reveal early political and social life"))),
        tip("Roots of democracy:", "the sabhā and samiti show that consultation and shared decision-making are very old ideas in India, echoed later in the Panchayati Raj.")))
    s.append(card(2, "Varṇa, jāti and ways of life", "108 to 122",
        do("⚖️", "Answer about the social order of early India."),
        answers((("Where does the idea of the four varṇas first appear?", "in the " + key("Puruṣhasūkta") + ", a hymn in Book 10 of the Ṛigveda; the four categories were " + key("brāhmaṇas, kṣhatriyas, vaiśhyas and śhūdras")),
                 ("Was varṇa originally fixed by birth?", "the chapter stresses it was a " + key("functional") + " division of roles; a Buddhist text even says 'No brāhmaṇa is such by birth... but only by his deeds' — this flexibility reduced over time"),
                 ("How was jāti different from varṇa?", "while varṇas were " + key("fixed at four") + ", " + key("jātis were many") + "; jāti grew from intermarriage, communities becoming endogamous, and territorial differences"),
                 ("What were the four āśhramas and the four puruṣhārthas?", "the āśhramas (stages of life) were " + key("brahmacharya, gṛihastha, vānaprastha and saṁnyāsa") + "; the puruṣhārthas (goals of life) were " + key("dharma, artha, kāma and mokṣha")))),
        tip("Women of the Vedic age:", "women took part in learning and gatherings; several Ṛigvedic hymns are attributed to women sages such as Apālā, Viśhvavārā, Ghoṣhā and Lopāmudrā.")))
    s.append(card(3, "From janapadas to empires", "100 to 130",
        do("\U0001F451", "Answer about the growth of states and the economy."),
        answers((("How did political units grow over time?", "from clans (janas) to kingdoms and republics (" + key("gaṇas or saṁghas") + "), then to " + key("janapadas and mahājanapadas") + ", and finally to great empires"),
                 ("Name the great empires of this period.", "the " + key("Mauryas") + " (founded by Chandragupta Maurya in " + key("321 BCE") + ") and the " + key("Guptas") + " in the north, and the " + key("Cholas") + " in the south"),
                 ("When did Aśhoka reign, and what did he spread?", "about " + key("272-232 BCE") + "; he is remembered for his philosophy of " + key("Dhamma")),
                 ("What was the base of the economy, and who helped trade?", "mainly " + key("agriculture") + " supported by irrigation, while " + key("trade networks, ports and guilds") + " grew commerce and crafts"))),
        tip("Guilds as banks:", "the Nāśhik cave inscription records money given to weavers' guilds as a perpetual endowment — guilds were trusted to hold deposits and pay interest.")))
    s.append(card(4, "Questions and activities", "134, 135",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("How did assemblies like the sabhā and samiti limit the rājā's power? Which modern body is like them? (Q6)", "they made the rājā " + key("rule by consultation") + " instead of alone; today's " + key("legislatures and panchayats") + " perform a similar role"),
                 ("What do varṇa and jāti mean, and how did they differ? (Q7)", "both ordered society; " + key("varṇa") + " was a four-fold functional division, while " + key("jāti") + " was a much larger set of groups formed by intermarriage, endogamy and regional differences"),
                 ("What does the Nāśhik inscription tell us about guilds? (Q12)", "that guilds had a strong " + key("economic role") + " — trusted to " + key("hold money deposits") + " and pay regular interest; the donor was Uṣhavadāta and the donees were the Buddhist Saṁgha"))),
        own("Q1-Q5, Q8-Q11, Q13 and Q14 (explaining administration, the king and officers, the most important features of early society, what texts reveal, education and values, trade routes, limits of sources, map work and presentations) are for your own writing, map and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What democracy means", "137 to 140",
        do("\U0001F5F3️", "Answer about the idea of democracy."),
        answers((("What is democracy?", "a system of " + key("self-governance") + " in which the " + key("source of power lies with the citizens") + ", who elect their representatives through free and fair elections; it is " + key("not limited to elections alone")),
                 ("On which principles does democracy rest?", key("freedom, equality, justice") + ", rights and duties, transparency, participation, inclusion, accountability and respect for diverse opinions"),
                 ("How old are democratic ideas in India?", "very old — the Vedic assemblies " + key("Sabhā, Samiti and Vidhata") + " and the early republics (gaṇas/saṁghas) practised collective decision-making"),
                 ("How did the Bauddha Saṁgha show democratic practice?", "it encouraged " + key("debate and discussion") + ", and members could " + key("choose their leader and decide by voting")))),
        tip("A Vedic verse:", "the Aikyamatya Sūktam of the Ṛigveda praises a shared assembly, a common mind and a single resolve — early words for consensus.")))
    s.append(card(2, "India's democracy and its Constitution", "140 to 150",
        do("\U0001F4DC", "Answer about the base of Indian democracy."),
        answers((("What is the foundation of India's democracy?", "the " + key("Constitution of India") + ", which was " + key("adopted on 26 November 1949") + " and " + key("came into force on 26 January 1950")),
                 ("What does the Constitution guarantee and protect?", "the " + key("Fundamental Rights") + " of all citizens, and it ensures no one is discriminated against on grounds of religion, race, caste, sex or place of birth"),
                 ("On what principles does the Constitution build democracy?", key("popular sovereignty") + ", " + key("universal adult franchise") + ", fundamental rights and duties, the " + key("rule of law") + " and the separation of powers"),
                 ("How long did the Constituent Assembly take to draft it?", "the Assembly, formed in " + key("1946") + ", took " + key("2 years, 11 months and 18 days") + " to write the world's longest written Constitution"))),
        tip("A living document:", "the makers wanted a Constitution that could evolve through lawful amendments without losing its core values.")))
    s.append(card(3, "The world's largest democracy", "150 to 158",
        do("\U0001F1EE\U0001F1F3", "Answer about the scale and spirit of Indian democracy."),
        answers((("Why is India called the world's largest democracy?", "because of the sheer " + key("scale of participation") + " — a population of over 140 crore and a voter base of over " + key("96.8 crore (2024)")),
                 ("Is voting alone enough to make a country democratic?", "no — democracy also needs " + key("rule of law, rights, accountability") + " and everyday civic participation; it is a way of life, not just an election"),
                 ("How do citizens contribute to democracy beyond voting?", "through " + key("civic awareness") + ", responsible use of media, taking part in " + key("community activities") + " and respecting democratic values in daily life"))),
        tip("Many forms, shared values:", "democracies around the world follow different systems, yet share common values like equality, participation and the rule of law.")))
    s.append(card(4, "Questions and activities", "158 to 160",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Which situation best reflects popular sovereignty? (Q3)", "(b) " + key("citizens vote to choose their representatives") + " — because in a democracy " + key("supreme power rests with the people")),
                 ("The Rule of Law is violated when... (Q4)", "(c) " + key("powerful individuals are treated above the law") + " — the rule of law means the law applies " + key("equally to everyone")),
                 ("From the school-cabinet passage: which democratic values are shown, and how does voting help? (Q1)", "it shows " + key("discussion, participation and respect for the majority") + "; voting " + key("resolves differences fairly") + " by letting the option with the most support be chosen"),
                 ("Is voting alone enough to make a country democratic? (Q6)", "no — a true democracy also needs the " + key("rule of law, rights, free institutions and active citizens") + ", not just elections"))),
        own("Q2, Q5, Q7-Q12 (effects of ignoring laws, why the rule of law protects democracy, social media, what democracy means to you, a model parliament, a note on a democratic institution, the Constitution's role and today's challenges) are for your own writing, discussion and activities.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The Election Commission of India", "163 to 168",
        do("\U0001F5F3️", "Answer about who runs India's elections."),
        answers((("What is the Election Commission of India (ECI)?", "an " + key("autonomous, permanent constitutional body") + " established on " + key("25 January 1950") + " that conducts elections to the Lok Sabha, Rajya Sabha, state assemblies and the offices of President and Vice President"),
                 ("Which Articles provide for the ECI?", key("Articles 324 to 329") + " of the Constitution set up the ECI and define its powers and duties"),
                 ("Why is casting a vote important?", "it is both a " + key("constitutional right and a duty") + "; elections are called the " + key("soul of democracy") + " because they give every citizen an equal voice"),
                 ("What is the Special Intensive Revision (SIR)?", "an exercise to " + key("update, verify and correct the electoral rolls") + " so that " + key("no eligible citizen is left out") + " (especially new 18-year-olds) and no ineligible name stays on"))),
        tip("A yearly reminder:", "25 January is celebrated as National Voters' Day, when citizens take a pledge to vote fearlessly and without inducement.")))
    s.append(card(2, "What the ECI does, and voting for all", "166 to 172",
        do("\U0001F9FE", "Answer about the ECI's work and inclusive voting."),
        answers((("What are the main functions of the ECI?", "it " + key("prepares the electoral roll") + ", " + key("fixes the election schedule") + ", " + key("registers political parties and allots symbols") + ", and works to ensure " + key("free and fair elections")),
                 ("How does the ECI make voting more inclusive?", "with " + key("wheelchairs, ramps and Braille") + " on EVMs, the " + key("Saksham app") + " for persons with disabilities, and other accessible facilities at polling stations"),
                 ("What new facility was extended in the 2024 General Elections?", key("home voting") + " for senior citizens above " + key("85 years") + " and for persons with disabilities (benchmark disability of 40%)"),
                 ("What is ETPBS?", "the " + key("Electronically Transmitted Postal Ballot System") + ", which lets " + key("service voters") + " receive and cast their postal ballot electronically from anywhere"))),
        tip("No voter left behind:", "with over 96.8 crore eligible voters, the ECI uses apps like the Voter Helpline and cVIGIL to reach and serve voters everywhere.")))
    s.append(card(3, "Political parties and their recognition", "172 to 178",
        do("\U0001F3DB️", "Answer about the parties that contest elections."),
        answers((("Why are political parties important?", "they " + key("organise public opinion") + ", offer voters " + key("meaningful choices") + ", form the government or opposition, and hold it accountable"),
                 ("How does the ECI classify parties?", "as recognised " + key("national parties") + ", recognised " + key("state/regional parties") + " or " + key("registered-unrecognised parties (RUPP)")),
                 ("What is the main difference between a national and a state party?", "a " + key("national party") + " meets the criteria across the whole country (for example, it is recognised as a state party in at least " + key("four states") + "), while a " + key("state party") + " meets them within a single state"),
                 ("What is defection, and what law checks it?", key("defection") + " is leaving the party on whose ticket one was elected; the " + key("Anti-Defection Law") + " (1985, 52nd Amendment) can disqualify such a member"))),
        tip("A multi-party country:", "India has a multi-party system that mirrors its great diversity of languages, cultures, religions and regions.")))
    s.append(card(4, "Questions and activities", "179, 180",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What reforms make voting more inclusive for different groups? (Q1)", "for " + key("persons with disabilities") + " — wheelchairs, ramps, Braille EVMs and the Saksham app; for " + key("senior citizens above 85") + " and PwDs — " + key("home voting") + "; for " + key("service voters") + " — the ETPBS postal-ballot system"),
                 ("What are the functions of the ECI, and which is most important? (Q2)", "preparing rolls, scheduling elections, registering parties and allotting symbols, and ensuring fairness; " + key("ensuring free and fair elections") + " is the most important, as it keeps public trust in democracy"),
                 ("Give differences between national and state/regional parties. (Q4)", "a national party is recognised across " + key("many states") + " (it has a nationwide presence and criteria), while a state party is recognised " + key("within one state") + " and focuses on that state's issues"),
                 ("What is the SIR initiative, and why is it needed? (Q6)", "the " + key("Special Intensive Revision") + " updates and cleans the electoral rolls; it is needed so every eligible voter is " + key("added") + " and names of the dead, shifted or duplicate voters are removed"))),
        own("Q3, Q5, Q7 (match party to symbol - picture based), Q8 (the case-study on Ishani's polling day) and the LET'S MAP party-symbol activities are for your own reasoning, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Choices and opportunity cost", "183 to 188",
        do("\U0001F9EE", "Answer about the central problem of economics."),
        answers((("What does Economics study?", "how individuals and societies make " + key("choices") + " to use " + key("limited resources") + " to satisfy their " + key("unlimited wants")),
                 ("What is the difference between a need and a want?", key("needs") + " are essentials like food, water and shelter; " + key("wants") + " are extras like gadgets or vacations — and human wants keep growing and changing"),
                 ("What is opportunity cost?", "when one option is chosen, the others are given up; the " + key("value of the next-best option given up") + " is the opportunity cost"),
                 ("What is a Production Possibility Curve (PPC)?", "a curve showing the different " + key("combinations of goods") + " that can be produced using " + key("all available resources")))),
        tip("A simple example:", "a farmer with limited land who grows wheat gives up the barley that same land could have grown — that given-up barley is the opportunity cost.")))
    s.append(card(2, "The three central questions", "188 to 192",
        do("❓", "Answer about what every economy must decide."),
        answers((("Because resources are scarce, what three questions must every economy answer?", key("what to produce") + ", " + key("how to produce") + " and " + key("for whom to produce")),
                 ("Why can't all our wants be satisfied?", "because " + key("wants are unlimited") + " but the " + key("resources to meet them are limited") + ", so we must always choose"),
                 ("What does 'resources' mean here?", "the " + key("factors used to produce") + " goods and services — natural ones like water and coal, and human-made ones like capital and technology"))),
        tip("Scarcity is the starting point:", "every economic choice — by a family, a firm or a government — exists only because resources are scarce and have alternative uses.")))
    s.append(card(3, "Three kinds of economy", "192 to 193",
        do("\U0001F3E6", "Answer about how societies organise their economies."),
        answers((("What is a market economy?", "one where " + key("private decisions") + " and the forces of " + key("demand and supply") + " decide what is produced and at what price"),
                 ("What is a planned economy?", "one where the " + key("government controls") + " and directs production and distribution"),
                 ("What is a mixed economy?", "one that " + key("combines both") + " — private enterprise together with government direction; most real economies are mixed"))),
        tip("Why pure systems are rare:", "a fully free market can be unfair and a fully planned one can be slow, so a mixed economy is usually the more practical choice.")))
    s.append(card(4, "Questions and activities", "193, 194",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("A student has Rs 100 and must choose a notebook or save for a racket. Which concept fits? (Q6)", "(b) " + key("opportunity cost") + " — choosing the notebook means giving up the racket (and the other way round), and the value of what is given up is the opportunity cost"),
                 ("Why cannot all our wants be satisfied? (Q1)", "because " + key("wants are unlimited and keep changing") + " while the " + key("resources to meet them are scarce")))),
        own("Q2-Q5 and Q7-Q10 (wants and the environment, scarce local resources, which economic system gives most freedom or best innovation, why pure systems are rare, how opportunity cost improves decisions, decisions without data, present choices shaping the future, and a newspaper example) are for your own reasoning, discussion and research.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Demand and the Law of Demand", "195 to 200",
        do("\U0001F6D2", "Answer about what buyers do."),
        answers((("What is demand?", "the quantity of a product that consumers are " + key("willing and able to buy") + " at a particular price — it is willingness backed by " + key("purchasing power") + ", not just a wish"),
                 ("What is the Law of Demand?", "an " + key("inverse relationship") + " between price and quantity demanded — " + key("as price falls, quantity demanded rises") + ", and as price rises, it falls (other things equal)"),
                 ("What is the difference between individual and market demand?", key("individual demand") + " is what one buyer will buy at each price; " + key("market demand") + " adds up the demand of all buyers"),
                 ("Name some things, besides price, that change demand.", key("income") + ", prices of " + key("substitutes and complements") + ", tastes, season, future expectations and population"))),
        tip("A demand schedule:", "a table of how much a buyer takes at each price becomes a 'demand curve' when drawn as a graph — it slopes downward.")))
    s.append(card(2, "Supply and the Law of Supply", "200 to 205",
        do("\U0001F3ED", "Answer about what sellers do."),
        answers((("What is supply?", "the quantity of a product that " + key("sellers are willing and able to offer") + " for sale at different prices"),
                 ("What is the Law of Supply?", "a " + key("direct relationship") + " between price and quantity supplied — " + key("as price rises, quantity supplied rises")),
                 ("What, besides price, affects supply?", "the prices of related goods, the " + key("number of sellers") + ", " + key("technology") + ", " + key("input costs") + " and other factors such as weather"),
                 ("How does better technology affect a producer's supply?", "it usually " + key("lowers the cost of production") + ", so the producer is " + key("willing to supply more") + " at each price, and overall market supply rises"))),
        tip("Mirror of demand:", "where the demand curve slopes down, the supply curve slopes up — higher prices tempt sellers to offer more.")))
    s.append(card(3, "Price, equilibrium and the government", "205 to 209",
        do("⚖️", "Answer about how price is settled."),
        answers((("What is market equilibrium?", "the point where " + key("quantity demanded equals quantity supplied") + "; the price that balances them is the " + key("equilibrium price")),
                 ("Why do market prices keep changing?", "because conditions — " + key("weather, trends, technology, income") + " — keep shifting demand and supply, so the market constantly adjusts toward a new equilibrium"),
                 ("When does the government step in?", "when " + key("markets fail") + " — essentials become unaffordable, public goods are under-provided, or monopolies form; but " + key("too much regulation") + " can also do harm"))),
        tip("A price ceiling:", "if the government fixes a price below the market price for an essential good, buyers want more than sellers will supply, so a shortage follows.")))
    s.append(card(4, "Questions and activities", "210, 211",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("If petrol prices double, what happens to demand for... (Q2)", "demand for " + key("diesel/petrol cars falls") + " and for " + key("electric cars rises") + " (they are substitutes); demand for " + key("car accessories falls") + " (a complement); demand for " + key("public transport rises")),
                 ("A farmer installs drip irrigation (less water, more yield). What happens? (Q3)", "his " + key("cost of production falls") + ", his " + key("willingness to supply rises") + " at each price, and if many farmers adopt it the " + key("overall market supply increases")),
                 ("If the government caps a vaccine's price below the market price, what follows? (Q5)", "(b) a " + key("shortage") + " — at the low price buyers want more than sellers are willing to supply"))),
        own("Q1, Q4 and Q6-Q9 (whether higher income always raises demand, festival-sale pricing, other goods under price control, whether too much regulation hurts markets, the guava demand survey and the vegetable-market visit) are for your own reasoning, survey and field work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Understanding Social Science.pdf",
         title="Understanding Social Science", unit="Understanding Society &middot; Introduction", build=ch1),
    dict(number=2, file="02 - Shaping of the Earth's Surface.pdf",
         title="Shaping of the Earth’s Surface", unit="Understanding Society &middot; Geography", build=ch2),
    dict(number=3, file="03 - Atmosphere and Climate.pdf",
         title="Atmosphere and Climate", unit="Understanding Society &middot; Geography", build=ch3),
    dict(number=4, file="04 - Early Humans and Beginning of Civilisation.pdf",
         title="Early Humans and Beginning of Civilisation", unit="Understanding Society &middot; History", build=ch4),
    dict(number=5, file="05 - State and Society up to 1000 CE.pdf",
         title="State and Society up to 1000 CE", unit="Understanding Society &middot; History", build=ch5),
    dict(number=6, file="06 - Democracy.pdf",
         title="Democracy", unit="Understanding Society &middot; Political Science", build=ch6),
    dict(number=7, file="07 - Elections.pdf",
         title="Elections", unit="Understanding Society &middot; Political Science", build=ch7),
    dict(number=8, file="08 - Building Blocks in Economics - The Problem of Choice.pdf",
         title="Building Blocks in Economics: The Problem of Choice", unit="Understanding Society &middot; Economics", build=ch8),
    dict(number=9, file="09 - The Price Puzzle - What Drives the Market.pdf",
         title="The Price Puzzle: What Drives the Market", unit="Understanding Society &middot; Economics", build=ch9),
]

SOLUTIONS = CHAPTERS
