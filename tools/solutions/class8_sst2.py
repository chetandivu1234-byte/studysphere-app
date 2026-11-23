"""Class 8 Social Science — "Exploring Society: India and Beyond" (English,
Part II): illustrated solution cards.

Same house style as class8_sst.py (the Part I twin) and class7_sst2.py. Every
answer is checked against the official NCERT pages (hees2 series, Reprint
2026-27) that were downloaded and read. The "Big Questions", "Questions and
activities", "Let's Explore" and "Think About It" sections are the source of
truth; questions that depend on the student's own place, observation,
discussion, map work or project work are marked own(...) instead of inventing
an answer. Matching cards use match() only where the chapter has a real
"match the following" exercise; otherwise plain Q&A is used.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Mapping the Earth and the oceans", "2 to 9",
        do("\U0001F30D", "Answer about map projections and the world's oceans."),
        answers((("Why does every map have some distortion?", "because the Earth is a round " + key("oblate spheroid") + " and showing a curved surface on a flat sheet — a " + key("map projection") + " — always stretches either the shape or the size"),
                 ("What do the colours on a physical map stand for?", key("blue") + " = water, " + key("green") + " = plains, yellow/brown = plateaus, dark brown = high mountains, light yellow = deserts, white = ice and glaciers"),
                 ("How much of the Earth do the oceans cover, and why is it the 'blue planet'?", "about " + key("71 per cent") + " of the surface; the oceans hold " + key("97 per cent") + " of the Earth's water, so the planet looks blue from space"),
                 ("What is special about the Mariana Trench?", "it is the " + key("deepest part of the ocean") + "; its Challenger Deep reaches over " + key("11,000 metres") + " below sea level — deeper than Mount Everest is tall"),
                 ("Why are coral reefs called the 'rainforests of the sea'?", "they are among the " + key("most diverse ecosystems") + " on Earth, giving food and shelter to about " + key("one-quarter of all ocean species")))),
        tip("A living wonder:", "the Great Barrier Reef, off Australia's north-east coast, stretches over 2,000 km and is a UNESCO World Heritage Site.")))
    s.append(card(2, "The continents and their landforms", "10 to 19",
        do("\U0001F5FA️", "Answer about the continents of Asia and Europe."),
        answers((("How many continents are there, and which are they?", "most commonly " + key("seven") + " — Africa, Antarctica, Asia, Australia, Europe, North America and South America"),
                 ("What makes the Tibetan Plateau unique?", "it is the " + key("highest and largest plateau") + " on Earth, called the '" + key("Third Pole") + "', with the largest freshwater reserves outside the poles and the source of the Indus, Brahmaputra and Yangtze"),
                 ("What are the Eurasian Steppes?", "a vast " + key("grassland") + " stretching over 8,000 km that acts as a " + key("carbon sink") + ", storing carbon underground and giving resting spots to migratory birds like the Siberian crane"),
                 ("What do the Ural Mountains divide?", "they form the " + key("natural boundary between Europe and Asia") + " and are rich in minerals like iron ore, copper and gold"),
                 ("Why is the European Plain important?", "its " + key("fertile soils") + " make it one of the most productive farming regions, growing wheat, barley, rye and potatoes"))),
        tip("A crescent of peaks:", "the Alps form a natural barrier in south-central Europe, include Mont Blanc, and feed rivers like the Rhine and Danube.")))
    s.append(card(3, "Africa, the Americas and Australia", "19 to 30",
        do("\U0001F981", "Answer about the landforms of the other continents."),
        answers((("What is the Sahara, and what is a savannah?", "the Sahara is the " + key("largest hot desert") + " in the world; a " + key("savannah") + " is a tropical grassland of scattered trees, home to elephants, lions, zebras and giraffes"),
                 ("Why is the Amazon Rainforest called the 'Lungs of the Earth'?", "it releases huge amounts of " + key("oxygen") + " and absorbs enormous quantities of " + key("carbon dioxide") + ", helping to clean the world's air"),
                 ("Which are the great landforms of North America?", "the " + key("Rocky Mountains") + ", the ancient " + key("Appalachian Mountains") + " and the five freshwater " + key("Great Lakes")),
                 ("What covers much of Australia?", "a large " + key("desert") + " area called the Great Australian Desert, which includes the Great Victoria Desert"),
                 ("Which is the largest desert on Earth?", key("Antarctica") + " — a cold desert of over 14 million sq km, more than four times the area of India, and the coldest place on Earth"))),
        tip("Bringing back balance:", "in Yellowstone National Park, wolves were reintroduced in 1995; they controlled the elk and let the plants return — an example of ecosystem restoration.")))
    s.append(card(4, "Questions and activities", "31, 32",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why do all map projections have some amount of distortion? (Q1)", "because the round Earth cannot be flattened onto paper without stretching it — so " + key("every map is a compromise") + " between correct shape and correct size"),
                 ("What makes the Tibetan Plateau unique? (Q2)", "it is the " + key("highest and largest plateau") + ", the '" + key("Third Pole") + "' holding the most freshwater outside the polar regions, and the source of major rivers"),
                 ("Why are coral reefs called the 'rainforests of the sea'? (Q3)", "they are among the " + key("most diverse ecosystems") + ", sheltering about a quarter of all ocean species"),
                 ("How do the oceans help regulate the Earth's climate? (Q4)", "they " + key("absorb heat") + " and release it slowly, and add moisture to the air that forms " + key("clouds and rain")),
                 ("Why is the Great Barrier Reef under threat? (Q5)", "mainly because of human activities — " + key("overfishing, pollution and climate change") + ", which cause coral bleaching"),
                 ("Why is the Amazon Rainforest called the 'Lungs of the Earth'? (Q6)", "it produces a large share of the world's " + key("oxygen") + " and soaks up vast amounts of " + key("carbon dioxide")))),
        own("Questions 7 to 11 (paragraphs on how two features shape life, oceans and trade, an environmental issue and its solutions, advising a government on protecting a landscape, and the two-continent road-trip pitch with a blank map) are for your own writing, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Reforms, revival and the birth of the Congress", "38 to 46",
        do("\U0001F54A️", "Answer about the years after 1857 and the early Congress."),
        answers((("What did the Crown's 1858 royal proclamation promise?", "that the British would respect the " + key("princes") + " (about 560 princely states under '" + key("paramountcy") + "') and not force Christianity — though these promises were " + key("not kept in practice")),
                 ("Name two great reform movements and their founders.", "the " + key("Brahmo Samaj") + " of Raja Ram Mohan Roy (1828) and the " + key("Arya Samaj") + " of Swami Dayananda Saraswati (1875), which opposed child marriage and caste discrimination and backed women's education"),
                 ("Who composed 'Vande Mataram', and what is it now?", key("Bankim Chandra Chattopadhyay") + " composed the poem in 1875 (it appeared in his novel Anandamath); it is now India's " + key("National Song")),
                 ("Why is Swami Vivekananda remembered?", "for his 1893 " + key("Chicago speech") + " defending India's culture and his call to '" + key("Arise, awake") + ", and stop not till the goal is reached'; his birthday is National Youth Day"),
                 ("When and where was the Indian National Congress founded?", "in " + key("1885") + ", with its first session in " + key("Bombay") + "; W.C. Bonnerjee was its first president and A.O. Hume a key organiser"))),
        tip("A loyal beginning:", "the Congress began by professing faith in British rule and 'allegiance to the Crown'; the demand for Swaraj came only later.")))
    s.append(card(2, "Partition of Bengal, Swadeshi and the Nationalists", "47 to 59",
        do("\U0001F525", "Answer about the 1905 awakening and those who led it."),
        answers((("Why did the British partition Bengal in 1905, and what was the result?", "officially for 'efficient administration', but really to " + key("divide and rule") + " — splitting the mostly Muslim east from the mostly Hindu west; it sparked a huge " + key("national awakening")),
                 ("What were the Swadeshi and Boycott movements?", "people " + key("boycotted foreign goods") + " (burning foreign cloth) and used " + key("Indian-made products") + ", to strengthen India's own industries and reduce dependence on British goods"),
                 ("Who were the 'Lal-Bal-Pal' trio of Nationalists?", key("Lala Lajpat Rai") + " (the 'Lion of Punjab'), " + key("Bal Gangadhar Tilak") + " ('Swaraj is my birthright') and " + key("Bipin Chandra Pal")),
                 ("What was the 1907 Surat Split?", "the Congress divided between the " + key("Moderates") + ", who wanted gradual reform within the Empire, and the " + key("Nationalists") + " (led by Tilak), who wanted full independence"),
                 ("Name a young revolutionary of this time.", key("Khudiram Bose") + ", hanged at 18 for the attempt on a harsh British judge; also Bagha Jatin and Rash Behari Bose of the 'German Plot' and Ghadar efforts"))),
        tip("The Muslim League:", "the All-India Muslim League was founded at Dhaka in December 1906 to defend Muslim political interests; decades later this would feed the Two-Nation idea.")))
    s.append(card(3, "Gandhi, mass movements and Independence", "60 to 80",
        do("\U0001F9F5", "Answer about Gandhi's era and the road to 1947."),
        answers((("What was Gandhi's method of satyagraha?", "'" + key("insistence on truth") + "' — non-violent resistance (" + key("ahimsa") + ") and the acceptance of suffering; he returned from South Africa in 1915 and joined the Congress"),
                 ("What happened at Jallianwala Bagh in 1919?", "General Dyer's troops opened fire on an unarmed crowd in Amritsar, killing hundreds (Indian estimates over " + key("1,000") + "); it united the country against British rule"),
                 ("What were the three great Gandhian movements?", "the " + key("Non-Cooperation Movement") + " (1920-22, called off after Chauri Chaura), the " + key("Civil Disobedience Movement") + " (begun with the 1930 " + key("Salt March") + " to Dandi) and the " + key("Quit India Movement") + " (1942, 'Do or Die')"),
                 ("What did Subhas Chandra Bose do?", "he left the Congress, sought help from the Axis powers, and in " + key("1943") + " formed the " + key("Indian National Army (INA)") + " and the Azad Hind government to free India by armed struggle"),
                 ("How did Independence and Partition come in 1947?", "India became free on " + key("15 August 1947") + ", but the " + key("Radcliffe Line") + " split it into India and Pakistan, causing mass migration and violence; " + key("Sardar Patel") + " then integrated the princely states"))),
        tip("The Iron Man:", "Sardar Vallabhbhai Patel earned his title 'Sardar' in the Bardoli Satyagraha (1928) and later united over 560 princely states into one India.")))
    s.append(card(4, "True or False, and Who Am I?", "81 to 83",
        do("\U0001F9E9", "Answer the chapter's True/False and 'Who Am I?' questions."),
        answers((("Right from its start the Congress called for independence. (T/F 1)", key("False") + " — it began with full faith in British rule; the demand for independence came much later"),
                 ("Tilak turned a Shivaji festival into a popular event. (T/F 2)", key("True") + " — he used the Ganesh Chaturthi and Shivaji festivals to awaken national feeling"),
                 ("The 'Do or Die' call was given during the Non-Cooperation Movement of 1920. (T/F 6)", key("False") + " — Gandhi gave the 'Do or Die' call during the " + key("Quit India Movement") + " of 1942"),
                 ("I was the 'Lion of Punjab', injured in a lathi charge against the Simon Commission. (Who Am I 1)", key("Lala Lajpat Rai")),
                 ("I said 'Swaraj is my birthright, and I shall have it!' and used Kesari and festivals. (Who Am I 2)", key("Bal Gangadhar Tilak")),
                 ("A British lawyer, I was given five weeks to draw the partition boundary. (Who Am I 10)", key("Cyril Radcliffe")))),
        own("The other True/False items (3, 4, 5, 7, 8, 9, 10) and 'Who Am I?' figures (Aurobindo Ghose, Bagha Jatin, Rash Behari Bose, Khudiram Bose, Bhagat Singh, Mahatma Gandhi, Subhas Chandra Bose) can be checked against the chapter; the discussion, debate, news-report and speech questions are for your own writing and class work.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Harappan cities, stupas and rock-cut caves", "86 to 98",
        do("\U0001F3DB️", "Answer about the earliest Indian architecture."),
        answers((("What is 'architecture'?", "the " + key("art and technique of design and construction") + ", blending function and beauty — a field in which India has excelled for millennia"),
                 ("What marks Harappan architecture?", "the earliest " + key("urban planning") + " — carefully laid-out cities, standardised bricks and fine " + key("drainage and water management") + " (Mohenjo-daro, and Dholavira which used stone)"),
                 ("What is a stupa?", "a " + key("dome-shaped structure") + " housing relics of the Buddha or revered monks; the " + key("Sanchi Stupa") + ", patronised by Aśhoka, is the earliest monumental stone architecture in India"),
                 ("How was the Buddha first shown in art?", key("symbolically") + " — through footprints, the wheel of dharma or the stupa itself — rather than in human form"),
                 ("What is rock-cut architecture?", "carving directly " + key("into the rock") + " to make caves for worship or living — like the Udayagiri-Khandagiri Jain caves and Ellora's monolithic " + key("Kailaśha Temple")))),
        tip("Walking in devotion:", "pradakṣhiṇa means going around the shrine in a clockwise direction — a custom that began at stupas and continued in later temples.")))
    s.append(card(2, "Classical temples and mosques", "99 to 108",
        do("\U0001F6D5", "Answer about temple and mosque architecture."),
        answers((("What are a temple's main parts?", "a ceremonial entrance (" + key("gopuram") + " or toraṇa), one or more " + key("maṇḍapas") + " (pillared halls) and the " + key("garbhagṛiha") + " (inner chamber) crowned by a tower — a śhikhara in the north or vimāna in the south"),
                 ("What guided classical temple building?", "the " + key("śhilpaśhāstra") + " — the discipline of arts and crafts; a temple is even planned as the body of " + key("Puruṣha") + ", the cosmic being"),
                 ("What is special about the Bṛihadīśhvara Temple?", "built by " + key("Rājarāja Chola I") + " around " + key("1010") + " at Thanjavur, it has a vimāna over 60 m high and a huge Nandi carved from a single stone"),
                 ("What is a Jama Masjid?", "a large " + key("congregational mosque") + " for Friday prayers; its prayer hall faces " + key("Mecca") + ", with domes and minarets — Delhi's Jama Masjid (Shah Jahan, mid-17th century) is India's largest"),
                 ("What is Indo-Islamic architecture?", "a blend of " + key("Islamic building traditions with Indian craftsmanship") + " — domes, arches, jālis (latticed screens) and floral motifs"))),
        tip("Marble and terracotta:", "the Dilwara Jain temples at Mount Abu are carved in white marble, while the Bishnupur temples of Bengal are built of decorated terracotta (baked clay).")))
    s.append(card(3, "Forts, tombs, houses and colonial styles", "109 to 123",
        do("\U0001F3F0", "Answer about forts, mausoleums, houses and later styles."),
        answers((("Why were forts built, and where?", "to " + key("protect a kingdom from invaders") + "; they were placed near key routes, often " + key("atop a hill") + ", and housed palaces and garrisons — like the Mehrangarh Fort at Jodhpur"),
                 ("What is special about the Agra Fort?", "rebuilt by " + key("Akbar") + " in red sandstone; his grandson " + key("Shah Jahan") + " added marble palaces and was later imprisoned there by Aurangzeb"),
                 ("What is a mausoleum, and name two famous ones.", "a grand building housing a " + key("tomb") + "; " + key("Humayun's Tomb") + " (Delhi, by Bega Begum, 1558) and the " + key("Taj Mahal") + " (Shah Jahan, for Mumtaz Mahal, in white marble)"),
                 ("Why are there no ancient tombs of Hindu, Buddhist or Jain rulers?", "because their dead were " + key("cremated") + ", not buried; cenotaphs only marked the place of cremation"),
                 ("What is Indo-Saracenic architecture?", "a colonial style that blended " + key("Islamic, Hindu and Gothic") + " elements — seen in the Madras High Court and Kolkata's Victoria Memorial"))),
        tip("Saving the Taj:", "by the 1970s pollution was yellowing the Taj Mahal's marble; after a Supreme Court PIL, polluting industries around it were banned in the mid-1990s.")))
    s.append(card(4, "Match the structure, then answer", "124",
        do("\U0001F9E9", "Match each structure with its description, then answer the questions."),
        match([("", "Sanchi Stupa"), ("", "Bṛihadīśhvara Temple"), ("", "Jama Masjid, Delhi"), ("", "Taj Mahal"), ("", "Rani ki Vav")],
              [("", "Earliest monumental stone stupa"), ("", "Chola temple with a 60-m vimāna"), ("", "India's largest mosque"), ("", "Marble mausoleum for Mumtaz Mahal"), ("", "Stepwell with hundreds of statues")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("What is common to the different temples, and what differs? (Q5)", "common: a " + key("garbhagṛiha, maṇḍapa, tower and carvings") + "; differing: " + key("regional styles") + " (the pyramidal southern vimāna vs the curved northern śhikhara) and materials — granite, sandstone, marble or terracotta"),
                 ("What are the biggest threats to our heritage, and how can we protect it? (Q10)", "neglect, " + key("pollution") + ", encroachment and poor upkeep; we protect it through conservation and by " + key("valuing and caring for it") + " — a Fundamental Duty in the Constitution"))),
        own("Questions 1, 2, 3, 4, 6, 7, 8 and 9 (measuring the Mohenjo-daro house, imagining how to build a dome or carve a ceiling, why reservoirs have many stairways, which pillars are easier to sculpt, whether courtyards flood, choosing ten monuments for a museum, classifying a local monument, and the class exhibition) are for your own calculation, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Justice, law and the judiciary", "126 to 129",
        do("⚖️", "Answer about justice and the role of the judiciary."),
        answers((("What does the Preamble promise all citizens?", "social, economic and political " + key("justice")),
                 ("What is the judiciary?", "the institution that ensures the " + key("fair resolution of disputes") + " according to law; it is one of the three pillars of government, " + key("independent") + " of the legislature and the executive"),
                 ("What are substantive and procedural justice?", key("substantive justice") + " asks whether the final outcome is fair and reasonable; " + key("procedural justice") + " means every person gets a full hearing and is presumed innocent until proven guilty"),
                 ("What happened to discriminatory colonial laws?", "over " + key("1500 British-era laws") + " were repealed — such as the Criminal Tribes Act (1871) and the Vernacular Press Act (1878)"))),
        tip("Unjust laws elsewhere:", "the Jim Crow laws in the USA (repealed in the 1960s) and apartheid laws in South Africa (repealed in 1991) denied people dignity and equality.")))
    s.append(card(2, "The Supreme Court and the High Courts", "130 to 135",
        do("\U0001F3DB️", "Answer about India's higher courts."),
        answers((("How is India's judiciary structured?", "a single unified hierarchy — the " + key("Supreme Court") + " at the apex, the " + key("High Courts") + " at the state level and " + key("subordinate (district) courts") + " below them"),
                 ("What is the Supreme Court?", "the " + key("highest court") + " and " + key("final interpreter of the Constitution") + "; it came into being on " + key("26 January 1950") + " (Article 124), sits in New Delhi, and its judges are appointed by the President and retire at 65"),
                 ("What is a Public Interest Litigation (PIL)?", "a way for anyone to raise an issue of " + key("public concern") + "; the first PIL (by Kapila Hingorani) freed thousands of under-trial prisoners in Bihar"),
                 ("What is a writ petition?", "a citizen can file one directly in the " + key("Supreme Court (Article 32)") + " or a " + key("High Court (Article 226)") + " to enforce Fundamental Rights"),
                 ("What is a High Court?", "the highest court at the " + key("state level") + " (Article 214); there are 25 High Courts for 28 states (some shared), and their judges retire at 62"))),
        tip("The Court's motto:", "the Supreme Court bears the Sanskrit words 'yato dharmastato jayah' — 'Where there is dharma, there is victory.'")))
    s.append(card(3, "Subordinate courts, tribunals and dispute resolution", "136 to 140",
        do("\U0001F91D", "Answer about lower courts and other ways to settle disputes."),
        answers((("What are subordinate courts?", "the courts below the High Courts — " + key("District, Sessions, Revenue and Small Causes courts") + " — where the judiciary comes closest to the people"),
                 ("What are tribunals?", "specialised " + key("quasi-judicial bodies") + " for particular disputes — the National Green Tribunal (environment), the NCLT (companies), Consumer Fora and others"),
                 ("Which new laws replaced the old colonial codes in 2023?", "the IPC became the " + key("Bhāratiya Nyāya Sanhitā") + ", the CrPC the Bhāratiya Nāgarik Surakṣhā Sanhitā, and the Evidence Act the Bhāratiya Sākṣhya Adhiniyam"),
                 ("Name the main alternate modes of dispute resolution.", key("arbitration") + " (a binding arbitrator), " + key("mediation") + " (a neutral helper who cannot impose a decision), " + key("Lok Adalats") + " ('people's courts') and " + key("Gram Nyāyālayas") + " (mobile village courts)"))),
        tip("A digital court:", "e-filing, live streaming, the National Judicial Data Grid and the Virtual Justice Clock are making the courts faster and more transparent.")))
    s.append(card(4, "Match the court or term, then answer", "141",
        do("\U0001F9E9", "Match each court or term with its role, then answer the questions."),
        match([("", "Supreme Court"), ("", "High Court"), ("", "PIL"), ("", "Arbitration"), ("", "Lok Adalat")],
              [("", "Apex court; final interpreter of the Constitution"), ("", "Highest court at the state level"), ("", "Lets anyone raise a public-interest issue"), ("", "Dispute settled by a binding arbitrator"), ("", "People's court for amicable settlement")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        own("Questions 1 to 5 (a model letter to a High Court or the Supreme Court, innovative solutions for pending cases, the moot-court enactments, an essay on a judge from your state, and an interaction with someone in the judicial system) are for your own writing, role-play and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Who is a citizen, and what are rights?", "144 to 147",
        do("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "Answer about citizenship and rights."),
        answers((("Who is a citizen?", "someone who " + key("legally belongs to a country") + " and is a member of its political community, taking part in its decisions; citizenship is both a " + key("legal identity and a social responsibility")),
                 ("How is a resident different from a citizen?", "a resident simply " + key("lives in a place") + ", while a citizen has " + key("formal legal membership") + " — not every resident is a citizen"),
                 ("What are rights?", key("justified claims") + " to what we need to live with dignity, safety and respect — like education, a livelihood or free expression; actions that harm others are not rights"),
                 ("Which laws set India's citizenship rules?", "the " + key("Citizenship Act of 1955") + " and the Citizenship (Amendment) Act of 2019"))),
        tip("Equality vs equity:", "equality gives everyone the same support; equity gives each person the support they actually need — as in the Beti Bachao Beti Padhao campaign for girls' education.")))
    s.append(card(2, "The six Fundamental Rights", "147 to 155",
        do("\U0001F4DC", "Answer about the Fundamental Rights in the Constitution."),
        answers((("What is the Right to Equality (Articles 14-18)?", "everyone is " + key("equal before the law") + " with equal opportunity, no discrimination by religion, caste, gender or birth, and " + key("untouchability is abolished")),
                 ("What is the Right to Freedom (Articles 19-22)?", "the freedom of " + key("speech, movement and peaceful assembly") + " and to live and work as one chooses — with reasonable restrictions so it is not misused"),
                 ("What is the Right against Exploitation (Articles 23-24)?", "it bans " + key("human trafficking, bonded labour") + " and " + key("child labour") + " (children under 14 in hazardous work)"),
                 ("What do the Right to Freedom of Religion and the Cultural & Educational Rights protect?", "the freedom to " + key("practise and share any faith") + " (Articles 25-28) and the right of communities to keep their " + key("language, script and culture") + " and run their own schools (Articles 29-30)"),
                 ("What is the Right to Constitutional Remedies (Article 32)?", "the right to " + key("approach the courts") + " if a Fundamental Right is violated; Dr Ambedkar called it the '" + key("heart and soul of the Constitution") + "'"))),
        tip("A number to know:", "Childline 1098 helps children in distress, and Article 21A guarantees free and compulsory education for children aged 6 to 14.")))
    s.append(card(3, "Duties, discrimination and inclusion", "156 to 165",
        do("\U0001F91D", "Answer about duties and living together fairly."),
        answers((("What are the Fundamental Duties?", "the responsibilities of a citizen listed in " + key("Article 51A") + "; they were added in " + key("1976") + " (first 10, with an 11th — education for children aged 6-14 — added in 2002)"),
                 ("How are rights and duties related?", "they are " + key("two sides of the same coin") + " — rights let us live with dignity, duties remind us to use our freedom wisely; rights are enforced by law, duties are moral and social responsibilities"),
                 ("What is discrimination?", "mistreating a person or group because of their " + key("caste, religion, disability, appearance, gender or economic background") + " — it is unethical and illegal, and can be visible or invisible"),
                 ("What is inclusion?", "creating an environment where " + key("everyone feels welcomed and valued") + " with equal access — through ramps, braille books, regional-language books and support for those left out"))),
        tip("Courage against prejudice:", "Savitribai Phule opened a school for girls despite abuse, and Anandibai Joshi overcame discrimination to become one of India's first women doctors.")))
    s.append(card(4, "Match the Fundamental Right, then answer", "165, 166",
        do("\U0001F9E9", "Match each Fundamental Right with what it protects, then answer the questions."),
        match([("", "Right to Equality"), ("", "Right to Freedom"), ("", "Right against Exploitation"), ("", "Freedom of Religion"), ("", "Constitutional Remedies")],
              [("", "Equal before the law; ends untouchability"), ("", "Speech, movement and assembly"), ("", "Bans trafficking and child labour"), ("", "Freedom to practise any faith"), ("", "Approach the courts if rights are violated")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("Why is it important to respect others' religions? (Q1)", "India is deeply diverse and the Constitution keeps " + key("all faiths equal") + "; respect preserves harmony and everyone's freedom of religion"),
                 ("If rights are guaranteed, why do we still see discrimination? (Q3)", "because old " + key("prejudices and attitudes") + " linger; laws alone are not enough — people must actively choose fairness and inclusion"),
                 ("How does respecting diversity strengthen democracy? (Q5)", "it lets " + key("everyone take part and feel valued") + ", so decisions reflect all voices and society stays united"))),
        own("Questions 2, 4, 6, 7, 8, 9 and 10 (how it feels to be left out, a conflict between rights and duties, technology and citizenship, a world without duties, practising inclusion at school, acting on two unfair situations, and making a classroom charter) are for your own reflection, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What is demography?", "168 to 172",
        do("\U0001F465", "Answer about the study of population."),
        answers((("What is demography?", "the study of the " + key("human population") + " — its size, structure and composition — and how it changes through " + key("births, deaths and migration")),
                 ("Why do governments study population?", "to plan " + key("schools, hospitals, roads, housing") + " and services to match the real needs of the people"),
                 ("What is a census?", "the official " + key("count of a country's people") + " and their characteristics; in India it is held about every " + key("10 years")),
                 ("How has population grown?", "in " + key("2023") + " India became the " + key("world's most populous country") + " (about 17% of all people); world population rose from 2.5 billion in 1950 to " + key("8.2 billion in 2025")))),
        tip("Why the surge:", "world population grew fast from the 1950s thanks to medical advances (antibiotics, vaccines, ORS) and better water and sanitation, which cut deaths.")))
    s.append(card(2, "What determines a country's population?", "172 to 177",
        do("\U0001F476", "Answer about the forces that change population."),
        answers((("What are the four key demographic indicators?", key("birth rate") + ", " + key("fertility rate") + ", " + key("death (mortality) rate") + " and " + key("migration")),
                 ("What is the replacement-level fertility rate?", key("2.1 children per woman") + " — the number needed to keep a population stable; above it the population grows, below it the population shrinks"),
                 ("How has India's fertility rate changed?", "it has fallen from " + key("5.7 in 1950 to 1.9 in 2025") + " — now below the replacement level"),
                 ("What progress has India made in health?", "child mortality fell from " + key("271 to 28") + " per 1,000 (1950-2023), and life expectancy rose from about " + key("30 at independence to 70 in 2024")),
                 ("What is migration?", "the " + key("movement of people") + " within or outside a country for work, study or safety; cities like Delhi, Mumbai and Bengaluru have grown through it"))),
        tip("Two big policies:", "China's One-Child Policy (1979, ended 2015) cut its fertility sharply, while India used the 'Hum do, humare do' campaign from 1952.")))
    s.append(card(3, "Demographic transition and the dividend", "177 to 187",
        do("\U0001F4CA", "Answer about how populations change and age."),
        answers((("What are the three stages of demographic transition?", key("Stage 1") + " — high birth and high death rates (slow growth); " + key("Stage 2") + " — death rate falls but birth rate stays high (rapid growth); " + key("Stage 3") + " — both low (growth slows, and may shrink)"),
                 ("What is the sex ratio, and how has it improved?", "the number of " + key("females per 1,000 males") + "; it rose from " + key("933 in 2001 to 943 in 2011")),
                 ("What is a population pyramid?", "a graph of people by " + key("age and gender") + "; a " + key("wide base") + " means a young, growing population, while a " + key("wide top") + " means an ageing one"),
                 ("What is India's demographic dividend?", "the economic boost from a large " + key("working-age population") + " (about 65% are aged 15-59); India's median age is just " + key("28")),
                 ("Why is this a limited window?", "the young population is expected to " + key("decline after 2050") + ", when India will begin to age like Japan and China"))),
        tip("An ageing challenge:", "an older population means more elderly to care for and fewer workers — straining healthcare and pensions, which Japan is managing with technology and a higher retirement age.")))
    s.append(card(4, "Match the demographic term, then answer", "187, 188",
        do("\U0001F9E9", "Match each term with its meaning, then answer the questions."),
        match([("", "Demography"), ("", "Census"), ("", "Fertility rate"), ("", "Sex ratio"), ("", "Demographic dividend")],
              [("", "Study of population and its change"), ("", "Official count, about every 10 years"), ("", "Average children per woman"), ("", "Females per 1,000 males"), ("", "Boost from a large working-age group")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("Why is it important to study population through demography? (Q1)", "to understand the people and " + key("plan resources, infrastructure and services") + " for their real needs"),
                 ("How can a low fertility rate affect a country's future economy? (Q2)", "fewer young workers and more elderly to support, which can " + key("slow growth") + " and strain pensions and healthcare"),
                 ("What is the demographic dividend, and what must India do? (Q8)", "the growth potential of a " + key("young, productive population") + "; India must invest in " + key("education, skilling and healthcare") + " to use it before 2050"))),
        own("Questions 3, 4, 5, 6, 7, 9, 10, 11 and 12 (whether a high birth rate is good, more vs fewer people, age structure and jobs, why families are smaller, reading the life-expectancy graph, comparing two countries, a migration questionnaire, and drawing and reading population pyramids) are for your own reasoning, graph work and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Urban and rural, and population density", "192 to 195",
        do("\U0001F3D9️", "Answer about cities, villages and how crowded they are."),
        answers((("What is an urban area?", "an area with a " + key("concentration of people, businesses") + ", institutions and transport, run by " + key("elected local bodies") + "; rural areas are villages with farming, run by gram panchayats"),
                 ("How do definitions of 'urban' differ?", "by population — a place is urban above " + key("220 in Denmark, 50,000 in Japan") + " and " + key("5,000 in India")),
                 ("What is population density?", "the number of " + key("people per square kilometre") + " — the total population divided by the area"),
                 ("How fast is the world becoming urban?", "by 2050 about " + key("68 per cent") + " of people will live in cities (55% now); India's urban share rose from 17% in 1951 to about " + key("40 per cent in 2025")))),
        tip("Where cities grow:", "a city often grows where location helps — near a river, coast or trade route, or close to raw materials.")))
    s.append(card(2, "How cities grow into economic and cultural hubs", "196 to 203",
        do("\U0001F3ED", "Answer about why and how cities develop."),
        answers((("How did Jamshedpur grow?", "the village of Sakchi became the site of " + key("Asia's first steel plant") + " (the Tatas); it was renamed " + key("Jamshedpur in 1919") + " and planned as a model industrial city"),
                 ("Why did Mumbai and Bengaluru grow?", "Mumbai became the " + key("financial capital") + " (Bombay Stock Exchange, 1875) and film hub by its port; Bengaluru became India's '" + key("Silicon Valley") + "', an IT hub"),
                 ("What do smaller specialised cities make?", key("Moradabad brass") + ", Ludhiana and Tirupur textiles, Jaipur handicrafts and gems, Channapatna wooden toys and " + key("Kanchipuram silk")),
                 ("How are cities cultural hubs?", "they mix cultures, foods and festivals — Mumbai's " + key("vada pav") + " and Kolkata's " + key("Durga Puja") + " (on UNESCO's Intangible Cultural Heritage list, 2021)"))),
        tip("The capital's growth:", "Delhi grew from the Iron Age through Rajput, Mughal and British builders; the National Capital Region with NOIDA, Ghaziabad and Gurugram eased its expansion.")))
    s.append(card(3, "Urban challenges and planning our cities", "203 to 211",
        do("\U0001F6A6", "Answer about city problems and how cities are planned."),
        answers((("What challenges do cities face?", "pressure on water, housing and energy, plus " + key("pollution") + " (the NCR's AQI often tops 400, far above the safe 50), " + key("traffic, slums") + ", heat islands and flooding"),
                 ("What are slums, and how are they tackled?", "overcrowded settlements with " + key("poor housing and few services") + "; schemes like the " + key("Pradhan Mantri Awas Yojana") + " provide affordable housing"),
                 ("What must urban planners think about?", "how many people live there, their jobs and " + key("transport") + ", where to place homes, parks, schools and hospitals, and " + key("public safety")),
                 ("What makes Jaipur and Singapore model planned cities?", "Jaipur, the '" + key("Pink City") + "', was planned on a grid by Vidyadhar Bhattacharya in 1727; Singapore uses a 40-year Concept Plan and a 5-yearly Master Plan as a '" + key("garden city") + "'"))),
        tip("Reviving water:", "Bengaluru once had about 1,000 lakes but rapid growth cut them to around 200; communities are now reviving them by desilting and replanting.")))
    s.append(card(4, "Match the city, then answer", "212, 213",
        do("\U0001F9E9", "Match each city with what it is known for, then answer the questions."),
        match([("", "Jamshedpur"), ("", "Mumbai"), ("", "Bengaluru"), ("", "Jaipur"), ("", "Kanchipuram")],
              [("", "Asia's first steel plant"), ("", "Financial capital; Bombay Stock Exchange"), ("", "India's 'Silicon Valley'"), ("", "The planned 'Pink City'"), ("", "Famous for silk sarees")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("What are some common features of cities? (Q1)", "a large, dense population, " + key("varied businesses and jobs") + ", government institutions and " + key("elaborate transport and communication") + ", run by elected local bodies"),
                 ("What is urban planning, and the risk of ignoring it? (Q5)", "designing how a city's " + key("land, transport, homes and services") + " are used; ignoring sustainable planning brings pollution, slums and " + key("loss of green space") + " as cities spread into villages and forests"))),
        own("Questions 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13 and 14 (reasons for urban migration, the makers of a city, how towns and villages depend on each other, signs of good or poor planning, planning an inclusive city, the map and density activities, Beijing's air-pollution lessons, interviewing a migrant, and the slum-rehabilitation study) are for your own observation, mapping and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "The bhakti and Sufi traditions", "218 to 223",
        do("\U0001F64F", "Answer about devotion and the saints of this age."),
        answers((("How did Indian culture survive the invasions?", "through its " + key("deep roots and adaptability") + " — it kept its own traditions while " + key("adopting the best") + " of outside cultural currents"),
                 ("What is the bhakti marga?", "the " + key("path of devotion") + " to mokṣha, needing no rituals or priests; its verses, sung in local languages, spoke of " + key("love, compassion and equality")),
                 ("Name some bhakti saints and their message.", key("Kabir and Ravidas") + " (one god, against caste and empty ritual), " + key("Guru Nanak") + " (one God and equality), and Mirabai, Chaitanya Mahaprabhu, Tukaram and Purandaradasa"),
                 ("What is Sufism?", "a path of Islam of " + key("inner devotion to god") + "; saints like Moinuddin Chishti and Nizamuddin Auliya used music and sang devotional " + key("qawwalis")))),
        tip("Overlapping paths:", "Amir Khusrau developed the qawwali by fusing Indian, Persian and Arabic singing, and the bhakti and Sufi traditions often overlapped in their message of unity.")))
    s.append(card(2, "Music, painting, gardens and women", "223 to 232",
        do("\U0001F3B5", "Answer about the arts and the women of this age."),
        answers((("What are India's two classical music streams?", key("Hindustani") + " in the North and " + key("Carnatic") + " in the South; dhrupad was raised to new heights under Raja Mansingh Tomar of Gwalior"),
                 ("Who was Tansen?", "a great musician, one of the " + key("nine ratnas") + " (gems) of Akbar's court; Purandaradasa is called the father of " + key("Carnatic music") + ", and the modern sitar and tabla evolved in this period"),
                 ("What were the two miniature painting styles?", key("Rajput painting") + " (Hindu themes) and " + key("Mughal miniature painting") + " (court scenes and portraits, with Persian influence); the two styles influenced each other"),
                 ("Which women held power in this age?", key("Razia Sultan") + ", the first and only woman ruler of the Delhi Sultanate, and " + key("Nur Jahan") + ", who helped govern Jahangir's empire and had coins minted in her name"))),
        tip("A four-part garden:", "the Mughals brought the Persian charbagh garden — four parts with water channels and fountains, as at Nishat Bagh in Kashmir.")))
    s.append(card(3, "Learning, literature, science and daily life", "233 to 247",
        do("\U0001F52C", "Answer about knowledge, language and everyday exchange."),
        answers((("How did learning continue after Nalanda was destroyed?", "through decentralised " + key("gurukulas, mathas, temple schools, madrasas") + " and pathshalas; the " + key("Kerala School") + " advanced mathematics"),
                 ("What great science came from this age?", "the first distillation of " + key("pure zinc") + " (a world first), Narayana Pandita's Gaṇitakaumudī, and Madhava's work on " + key("calculus and an infinite series for π") + "; Nilakantha's planetary model came before Copernicus (1543)"),
                 ("How did language and literature grow?", "regional languages like Bengali, Odia, Telugu and Marathi flourished; " + key("Urdu") + " grew from Hindavi, and Amir Khusrau is called the father of " + key("Urdu literature")),
                 ("How did food and clothing mix cultures?", "the " + key("samosa") + " (from the Persian sambūsa), the " + key("jalebi") + " (from zalabiyeh) and naan entered Indian food, while the jama, pyjama and angrakha entered dress"))),
        tip("Ideas travelling west:", "Dara Shikoh had 52 Upaniṣhads translated into Persian, and those translations later reached and influenced European thinkers.")))
    s.append(card(4, "Match the figure, then answer", "248, 249",
        do("\U0001F9E9", "Match each figure with what they are known for, then answer the questions."),
        match([("", "Kabir"), ("", "Amir Khusrau"), ("", "Tansen"), ("", "Madhava"), ("", "Razia Sultan")],
              [("", "Bhakti saint who sang of one god"), ("", "Developed qawwali; father of Urdu literature"), ("", "A navratna of Akbar's court"), ("", "Kerala School mathematician (calculus)"), ("", "First woman ruler of the Delhi Sultanate")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("What path to mokṣha became popular in this period? (Q1)", "the " + key("bhakti marga") + " — the path of devotion, which needed no rituals or priests"),
                 ("Name three bhakti saints from different regions and their message. (Q2)", key("Kabir") + " (north — one god, against empty ritual), " + key("Mirabai") + " (Rajasthan — loving devotion to Krishna) and " + key("Purandaradasa") + " (south — devotion through music); all taught equality and oneness"),
                 ("What cultural interactions created new art forms? (Q7)", "the " + key("qawwali") + " (Indian, Persian and Arabic music), " + key("Indo-Islamic architecture") + ", the sitar and tabla, and dishes like the samosa and jalebi"))),
        own("Questions 3, 4, 5, 6, 8 and 9 (why Kabir used the flour image, the strengths of local schools, why women's roles differed by region, why adaptation aids cultural survival, researching a saint, and the culture project) are for your own reflection, research and project work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - World Geography - Some Glimpses.pdf",
         title="World Geography: Some Glimpses", unit="Exploring Society &middot; India and the World: Land and the People", build=ch1),
    dict(number=2, file="02 - India's Long Road to Independence.pdf",
         title="India’s Long Road to Independence", unit="Exploring Society &middot; Tapestry of the Past", build=ch2),
    dict(number=3, file="03 - A Journey Through Indian Architecture.pdf",
         title="A Journey Through Indian Architecture", unit="Exploring Society &middot; Our Cultural Heritage and Knowledge Traditions", build=ch3),
    dict(number=4, file="04 - The Role of the Judiciary in Our Society.pdf",
         title="The Role of the Judiciary in Our Society", unit="Exploring Society &middot; Governance and Democracy", build=ch4),
    dict(number=5, file="05 - Citizenship - Rights and Duties.pdf",
         title="Citizenship: Rights and Duties", unit="Exploring Society &middot; Governance and Democracy", build=ch5),
    dict(number=6, file="06 - Dynamics of Population.pdf",
         title="Dynamics of Population", unit="Exploring Society &middot; Economic Life Around Us", build=ch6),
    dict(number=7, file="07 - India's Urban Landscape.pdf",
         title="India’s Urban Landscape", unit="Exploring Society &middot; Economic Life Around Us", build=ch7),
    dict(number=8, file="08 - Cultural Currents - 13th to 17th Centuries.pdf",
         title="Cultural Currents: 13th to 17th Centuries", unit="Exploring Society &middot; Our Cultural Heritage and Knowledge Traditions", build=ch8),
]

SOLUTIONS = CHAPTERS
