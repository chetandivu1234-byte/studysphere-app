# -*- coding: utf-8 -*-
"""Class 8 Social Science — "Exploring Society: India and Beyond" (English,
Part II): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hees201-hees208, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). A literal percent sign is written %% in the `blanks`
sentences (which are %-formatted); elsewhere a single % is used.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # World Geography: Some Glimpses
        teach="This chapter takes a whirlwind tour of world geography — why maps distort the round Earth, the "
              "oceans and coral reefs, the seven continents and their landforms (plateaus, deserts, steppes, "
              "mountains and plains), and how human actions threaten these natural wonders.",
        points=[("\U0001F5FA️", "Every map projection distorts the round Earth, so each map is a compromise."),
                ("\U0001F30A", "Oceans cover about 71% of the Earth and help shape its climate."),
                ("\U0001F3D4️", "The seven continents hold plateaus, deserts, steppes, mountains and plains."),
                ("\U0001F333", "Human actions like pollution and deforestation threaten these features.")],
        words=[("\U0001F5FA️", "projection"), ("\U0001F30A", "ocean"), ("\U0001FAB8", "coral reef"), ("\U0001F3D4️", "Tibetan Plateau"),
               ("\U0001F3DC️", "Sahara"), ("\U0001F33E", "steppe"), ("\U0001F332", "Amazon"), ("\U0001F9ED", "continent")],
        remember="The Earth's landforms and oceans shape climate, life and human activity — and need our care.",
        pick=[("Oceans cover about 71% / 51% of the Earth.", "71%"),
              ("The Tibetan Plateau is called the Third / North Pole.", "Third"),
              ("The Amazon is called the Lungs of the Earth / Sea.", "Earth"),
              ("The largest hot desert is the Sahara / Gobi.", "Sahara")],
        blanks=[("\U0001F30A", "The oceans cover about 71%% of the Earth's %s.", "surface"),
                ("\U0001FAB8", "Coral reefs are called the rainforests of the %s.", "sea"),
                ("\U0001F3D4️", "The Tibetan Plateau is the highest and largest %s on Earth.", "plateau"),
                ("\U0001F9ED", "Most geographers count %s continents on Earth.", "seven")],
        ask=[("Why does every map have some distortion?", "Because the round Earth cannot be flattened without <b>stretching its shape or size</b>."),
             ("Why are coral reefs called the 'rainforests of the sea'?", "They are among the <b>most diverse ecosystems</b>, home to about a quarter of ocean species."),
             ("Why is the Amazon called the 'Lungs of the Earth'?", "It releases much <b>oxygen</b> and absorbs vast amounts of <b>carbon dioxide</b>.")]),
    2: dict(  # India's Long Road to Independence
        teach="This chapter traces India's long freedom struggle — the reform movements and rise of national "
              "feeling, the 1885 Congress, the 1905 partition of Bengal and the Swadeshi awakening, the "
              "Nationalists and revolutionaries, Gandhi's mass movements, and finally Independence and "
              "Partition in 1947.",
        points=[("\U0001F3DB️", "The Indian National Congress was founded in 1885."),
                ("\U0001F525", "The 1905 partition of Bengal sparked the Swadeshi movement."),
                ("\U0001F9C2", "Gandhi led the Non-Cooperation, Civil Disobedience and Quit India movements."),
                ("\U0001F1EE\U0001F1F3", "India won freedom on 15 August 1947, but was partitioned.")],
        words=[("\U0001F3DB️", "Congress"), ("\U0001F525", "Swadeshi"), ("\U0001F9C2", "Salt March"), ("\U0001F54A️", "satyagraha"),
               ("⚔️", "revolutionaries"), ("\U0001F5E3️", "Tilak"), ("\U0001F9F5", "khadi"), ("\U0001F1EE\U0001F1F3", "Independence")],
        remember="From 1857 to 1947, generations of Indians struggled and sacrificed to win freedom.",
        pick=[("The Indian National Congress was founded in 1885 / 1905.", "1885"),
              ("Bengal was partitioned in 1905 / 1911.", "1905"),
              ("The Salt March of 1930 went to Dandi / Delhi.", "Dandi"),
              ("'Do or Die' was the call of the Quit India / Non-Cooperation Movement.", "Quit India")],
        blanks=[("\U0001F9C2", "Gandhi's 1930 Salt March went to the coastal village of %s.", "Dandi"),
                ("\U0001F3DB️", "The Indian National Congress held its first session in %s in 1885.", "Bombay"),
                ("\U0001F1EE\U0001F1F3", "India became independent on 15 August %s.", "1947"),
                ("\U0001F5E3️", "Tilak declared, 'Swaraj is my %s, and I shall have it.'", "birthright")],
        ask=[("What was satyagraha?", "Gandhi's method of <b>non-violent resistance</b> and insistence on truth."),
             ("What happened at Jallianwala Bagh in 1919?", "Troops fired on an unarmed crowd in Amritsar, killing <b>hundreds</b>."),
             ("How did 1947 end?", "India won freedom but was <b>partitioned</b> into India and Pakistan, causing mass migration.")]),
    3: dict(  # A Journey Through Indian Architecture
        teach="This chapter journeys through Indian architecture — Harappan cities, Buddhist stupas and rock-cut "
              "caves, classical temples and their symbolism, mosques and the Indo-Islamic style, forts and "
              "palaces, tombs like the Taj Mahal, traditional houses, and colonial Indo-Saracenic buildings.",
        points=[("\U0001F3D9️", "Harappan cities show the earliest urban planning and drainage."),
                ("\U0001F6D5", "Classical temples have a garbhagṛiha, maṇḍapa and a towering śhikhara or vimāna."),
                ("\U0001F54C", "Indo-Islamic architecture blends Islamic forms with Indian craftsmanship."),
                ("\U0001F3F0", "Forts, palaces and marble tombs like the Taj Mahal adorn India.")],
        words=[("\U0001F3D9️", "Harappan"), ("\U0001F6D5", "temple"), ("\U0001F5FF", "stupa"), ("\U0001F573️", "rock-cut"),
               ("\U0001F54C", "mosque"), ("\U0001F3F0", "fort"), ("\U0001F54B", "Taj Mahal"), ("\U0001F3DB️", "Indo-Saracenic")],
        remember="India's architecture joins the human and the cosmic, and needs our care to survive.",
        pick=[("The Sanchi Stupa was patronised by Ashoka / Akbar.", "Ashoka"),
              ("The Bṛihadīśhvara Temple was built by Rajaraja Chola / Shah Jahan.", "Rajaraja Chola"),
              ("The Taj Mahal was built by Shah Jahan / Humayun.", "Shah Jahan"),
              ("Ellora's Kailasha Temple is rock-cut / brick-built.", "rock-cut")],
        blanks=[("\U0001F6D5", "The innermost chamber of a temple, holding the deity, is the %s.", "garbhagṛiha"),
                ("\U0001F54B", "Shah Jahan built the Taj Mahal as a tomb for his queen %s Mahal.", "Mumtaz"),
                ("\U0001F54C", "Delhi's Jama Masjid is India's largest %s.", "mosque"),
                ("\U0001F5FF", "A dome-shaped structure holding relics of the Buddha is a %s.", "stupa")],
        ask=[("What marks Harappan architecture?", "The earliest <b>urban planning</b>, with brick cities, drainage and water management."),
             ("What are a temple's main parts?", "A <b>garbhagṛiha</b> (inner shrine), a <b>maṇḍapa</b> (hall) and a tower (śhikhara or vimāna)."),
             ("What is Indo-Saracenic architecture?", "A colonial style blending <b>Islamic, Hindu and Gothic</b> elements.")]),
    4: dict(  # The Role of the Judiciary in Our Society
        teach="This chapter explains the role of the judiciary — justice, law and the Constitution, the hierarchy "
              "of courts (Supreme Court, High Courts and subordinate courts), writ petitions and PILs, tribunals, "
              "and alternate ways to settle disputes like arbitration, mediation and Lok Adalats.",
        points=[("⚖️", "The judiciary ensures fair justice and guards the Constitution."),
                ("\U0001F3DB️", "India has a unified hierarchy: Supreme Court, High Courts, district courts."),
                ("\U0001F4DC", "Citizens can file writ petitions and PILs to protect their rights."),
                ("\U0001F91D", "Disputes can also be settled by arbitration, mediation and Lok Adalats.")],
        words=[("⚖️", "justice"), ("\U0001F3DB️", "Supreme Court"), ("\U0001F4DC", "writ"), ("\U0001F9D1‍⚖️", "judge"),
               ("\U0001F33F", "tribunal"), ("\U0001F91D", "mediation"), ("\U0001F9FE", "PIL"), ("\U0001F3D8️", "Lok Adalat")],
        remember="An independent judiciary protects justice and keeps every organ within the Constitution.",
        pick=[("The Supreme Court began on 26 January 1950 / 15 August 1947.", "26 January 1950"),
              ("The highest court at the state level is the High / District Court.", "High"),
              ("A PIL lets anyone raise a public / private concern.", "public"),
              ("Supreme Court judges retire at 65 / 70.", "65")],
        blanks=[("\U0001F3DB️", "The %s Court of India is the highest court and final interpreter of the Constitution.", "Supreme"),
                ("\U0001F4DC", "A citizen files a %s petition to enforce Fundamental Rights.", "writ"),
                ("\U0001F9FE", "A Public Interest %s lets anyone raise an issue of public concern.", "Litigation"),
                ("\U0001F3D8️", "Lok %s are 'people's courts' that settle disputes amicably.", "Adalats")],
        ask=[("What is the judiciary?", "The institution that ensures <b>fair justice</b> and guards the Constitution, independent of the other organs."),
             ("What are substantive and procedural justice?", "Substantive asks if the <b>outcome is fair</b>; procedural ensures everyone gets a <b>full hearing</b>."),
             ("Name some alternate modes of dispute resolution.", "<b>Arbitration, mediation, Lok Adalats</b> and Gram Nyāyālayas.")]),
    5: dict(  # Citizenship: Rights and Duties
        teach="This chapter explores what it means to be a citizen of India — rights and the six Fundamental "
              "Rights in the Constitution, the Fundamental Duties, the harm of discrimination, and the importance "
              "of inclusion so that no one is left out.",
        points=[("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "A citizen has both a legal identity and a social responsibility."),
                ("\U0001F4DC", "The Constitution gives six Fundamental Rights to every citizen."),
                ("✅", "Fundamental Duties (Article 51A) remind us of our responsibilities."),
                ("\U0001F91D", "We must fight discrimination and work for inclusion.")],
        words=[("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "citizen"), ("\U0001F4DC", "rights"), ("✅", "duties"), ("⚖️", "equality"),
               ("\U0001F64F", "freedom"), ("\U0001F6D5", "religion"), ("\U0001F6AB", "discrimination"), ("\U0001F91D", "inclusion")],
        remember="Rights and duties are two sides of the same coin — we cannot have one while ignoring the other.",
        pick=[("The Constitution gives six / ten Fundamental Rights.", "six"),
              ("Fundamental Duties were added in 1976 / 1950.", "1976"),
              ("Untouchability is abolished by the Right to Equality / Freedom.", "Equality"),
              ("Approaching the courts for rights is the Right to Constitutional Remedies / Religion.", "Constitutional Remedies")],
        blanks=[("⚖️", "The Right to %s makes everyone equal before the law.", "Equality"),
                ("✅", "Fundamental Duties are listed in Article %sA of the Constitution.", "51"),
                ("\U0001F4DE", "Children in distress can call the helpline Childline %s.", "1098"),
                ("\U0001F91D", "Creating a space where no one is left out is called %s.", "inclusion")],
        ask=[("Who is a citizen?", "Someone who <b>legally belongs to a country</b> and takes part in its decisions."),
             ("Name the six Fundamental Rights.", "Equality, Freedom, against Exploitation, Freedom of Religion, Cultural & Educational, and <b>Constitutional Remedies</b>."),
             ("What is discrimination?", "<b>Unfair treatment</b> of a person because of caste, religion, gender, appearance or background.")]),
    6: dict(  # Dynamics of Population
        teach="This chapter studies demography — how population is counted and changes through births, deaths and "
              "migration, the growth of India and the world, the three stages of demographic transition, and "
              "India's demographic dividend, a limited window of opportunity.",
        points=[("\U0001F465", "Demography studies population size, structure and change."),
                ("\U0001F4C8", "India became the world's most populous country in 2023."),
                ("\U0001F504", "Populations pass through stages of demographic transition."),
                ("\U0001F9D1‍\U0001F3ED", "India's large young workforce is its demographic dividend.")],
        words=[("\U0001F465", "demography"), ("\U0001F9EE", "census"), ("\U0001F476", "birth rate"), ("⚰️", "death rate"),
               ("\U0001F6B6", "migration"), ("⚖️", "sex ratio"), ("\U0001F4CA", "pyramid"), ("\U0001F9D1‍\U0001F3ED", "dividend")],
        remember="India's young workforce is a dividend — but the window of opportunity closes after 2050.",
        pick=[("India became the world's most populous country in 2023 / 2011.", "2023"),
              ("The replacement-level fertility rate is 2.1 / 3.0.", "2.1"),
              ("A census in India is held every 10 / 5 years.", "10"),
              ("A wide-based population pyramid means a young / ageing population.", "young")],
        blanks=[("\U0001F9EE", "In India, a census is held about every %s years.", "10"),
                ("\U0001F476", "The replacement-level fertility rate is %s children per woman.", "2.1"),
                ("⚖️", "The sex ratio is the number of %s per 1,000 males.", "females"),
                ("\U0001F9D1‍\U0001F3ED", "India's large young workforce is called its demographic %s.", "dividend")],
        ask=[("What is demography?", "The study of the <b>human population</b> and how it changes through births, deaths and migration."),
             ("What is the demographic dividend?", "The growth boost from a large <b>working-age population</b>."),
             ("How has India's fertility rate changed?", "It has fallen from <b>5.7 in 1950 to 1.9 in 2025</b>, now below replacement.")]),
    7: dict(  # India's Urban Landscape
        teach="This chapter explores India's urban landscape — what makes an area urban, population density, how "
              "cities grow into centres of economy and culture, the challenges of pollution, slums and traffic, "
              "and how good urban planning (as in Jaipur and Singapore) can improve city life.",
        points=[("\U0001F3D9️", "Cities are dense centres of varied business, jobs and culture."),
                ("\U0001F4C8", "India's urban share rose from 17% in 1951 to about 40% in 2025."),
                ("\U0001F6A6", "Cities face pollution, slums, traffic and water scarcity."),
                ("\U0001F3DB️", "Good urban planning makes cities liveable and sustainable.")],
        words=[("\U0001F3D9️", "urban"), ("\U0001F3E1", "rural"), ("\U0001F465", "density"), ("\U0001F3ED", "industry"),
               ("\U0001F6A6", "traffic"), ("\U0001F3D8️", "slum"), ("\U0001F4D0", "planning"), ("\U0001F333", "green space")],
        remember="Cities grow through location and industry — but need careful planning to stay liveable.",
        pick=[("In India a place is urban above a population of 5,000 / 500.", "5,000"),
              ("Jamshedpur grew around Asia's first steel / cloth plant.", "steel"),
              ("Bengaluru is called India's Silicon / Steel Valley.", "Silicon"),
              ("Jaipur is known as the Pink / Blue City.", "Pink")],
        blanks=[("\U0001F465", "Population %s is the number of people per square kilometre.", "density"),
                ("\U0001F3ED", "The steel city of %s grew from the village of Sakchi.", "Jamshedpur"),
                ("\U0001F4CA", "By 2050 about 68%% of the world's people will live in %s.", "cities"),
                ("\U0001F3D8️", "Overcrowded settlements with poor housing and services are called %s.", "slums")],
        ask=[("What is population density?", "The number of <b>people per square kilometre</b> of an area."),
             ("Why do cities grow where they do?", "Often by a <b>good location</b> — near a river, coast, trade route or raw materials."),
             ("What are some challenges cities face?", "<b>Pollution, traffic, slums, water scarcity</b> and loss of green space.")]),
    8: dict(  # Cultural Currents: 13th to 17th Centuries
        teach="This chapter surveys Indian culture from the 13th to 17th centuries — how it endured invasions "
              "through the bhakti and Sufi traditions, classical music and miniature painting, decentralised "
              "learning and pioneering science, and the mingling of food, clothing and language.",
        points=[("\U0001F64F", "The bhakti and Sufi saints spread devotion, equality and unity."),
                ("\U0001F3B5", "Hindustani and Carnatic music and miniature painting flourished."),
                ("\U0001F522", "The Kerala School made pioneering advances in calculus."),
                ("\U0001F35B", "Food, clothing and language mingled across cultures.")],
        words=[("\U0001F64F", "bhakti"), ("\U0001F54B", "Sufism"), ("\U0001F3B6", "qawwali"), ("\U0001F3B5", "Carnatic"),
               ("\U0001F5BC️", "miniature"), ("\U0001F522", "calculus"), ("\U0001F957", "samosa"), ("\U0001F4DC", "Urdu")],
        remember="Through all the turmoil, Indian culture stayed strong by keeping its roots and adapting new ideas.",
        pick=[("Kabir and Ravidas were bhakti / Sufi saints.", "bhakti"),
              ("Tansen was a musician in Akbar's / Ashoka's court.", "Akbar's"),
              ("The samosa came to India from a Persian / Chinese dish.", "Persian"),
              ("Razia Sultan was the first woman ruler of the Delhi Sultanate / Mughal Empire.", "Delhi Sultanate")],
        blanks=[("\U0001F64F", "The path of devotion to mokṣha is the bhakti %s.", "mārga"),
                ("\U0001F3B6", "Amir Khusrau developed the Sufi devotional song called the %s.", "qawwali"),
                ("\U0001F522", "The %s School of Mathematics made early advances in calculus.", "Kerala"),
                ("\U0001F4DC", "The language %s grew from Hindavi, mixing Persian and Arabic words.", "Urdu")],
        ask=[("What is the bhakti marga?", "The <b>path of devotion</b> to mokṣha, needing no rituals or priests."),
             ("Name three bhakti saints and their message.", "<b>Kabir, Mirabai and Purandaradasa</b> — all taught devotion, equality and the oneness of god."),
             ("What is a qawwali?", "A <b>Sufi devotional song</b>, developed by Amir Khusrau, fusing Indian, Persian and Arabic music.")]),
}

SUMMARY, QBANK = sheets("class8_sst2", DATA, "en")
