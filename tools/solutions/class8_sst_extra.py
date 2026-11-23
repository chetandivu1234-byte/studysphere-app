# -*- coding: utf-8 -*-
"""Class 8 Social Science — "Exploring Society: India and Beyond" (English,
Part I): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hees101-hees107, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation, then
the key points and words. The Question Bank uses pick / blanks / ask (questions
with answers).
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Natural Resources and Their Use
        teach="This chapter explains when Nature becomes a 'resource', how we categorise resources (by use, and "
              "as renewable or non-renewable), how unevenly they are distributed, and why we must be wise "
              "stewards who let renewables regenerate and use non-renewables responsibly.",
        points=[("\U0001F30D", "Nature becomes a 'resource' when humans use it for their needs."),
                ("♻️", "Renewables (sun, wind, timber) regenerate; non-renewables (coal, metals) do not."),
                ("\U0001F5FA️", "Resources are spread unevenly, shaping trade, settlements and conflicts."),
                ("\U0001F331", "We must be stewards — using resources without exhausting them.")],
        words=[("\U0001F30D", "resource"), ("♻️", "renewable"), ("⛏️", "non-renewable"), ("\U0001F333", "ecosystem"),
               ("\U0001F4A7", "groundwater"), ("\U0001F31E", "solar energy"), ("\U0001F9F1", "stewardship"), ("\U0001F33E", "sustainable")],
        remember="Use renewables only as fast as they regenerate, and non-renewables sparingly and wisely.",
        pick=[("Coal and petroleum are renewable / non-renewable resources.", "non-renewable"),
              ("Solar energy is a renewable / non-renewable resource.", "renewable"),
              ("India's coal reserves may last another 50 / 500 years.", "50"),
              ("In 2016 Sikkim became India's first fully organic / solar state.", "organic")],
        blanks=[("\U0001F333", "A mature tree gives out about 275 litres of %s a day.", "oxygen"),
                ("\U0001F30A", "The sharing of the %s river is disputed among four states.", "Kaveri"),
                ("\U0001F4A7", "About 80%% of Punjab is classified as over-%s for groundwater.", "exploited"),
                ("\U0001F4B0", "Having plenty of resources but staying poor is called the paradox of %s.", "plenty")],
        ask=[("When does a part of Nature become a 'resource'?", "When humans <b>use it for their needs</b> and it is accessible, affordable and culturally acceptable."),
             ("How are renewable resources different from non-renewable ones?", "Renewables can be <b>naturally replenished</b> if used wisely; non-renewables <b>cannot</b> be replaced at the rate we use them."),
             ("What is 'stewardship' of natural resources?", "Using resources so renewables can <b>regenerate</b> and non-renewables are used <b>responsibly</b>.")]),
    2: dict(  # Reshaping India's Political Map
        teach="This chapter follows how invasions and new dynasties reshaped India's political map from the 11th "
              "to the 17th centuries — the Delhi Sultanate, the Vijayanagara Empire, the Mughals, and the many "
              "kingdoms (Rajputs, Ahoms, Sikhs and others) that resisted them.",
        points=[("\U0001F5FA️", "Invasions from beyond the Hindu Kush reshaped India's map."),
                ("\U0001F3F0", "The Delhi Sultanate had five Turkic-Afghan dynasties."),
                ("\U0001F451", "Vijayanagara rose in the south; the Mughals rose in the north."),
                ("⚔️", "Rajputs, Ahoms, Sikhs and others resisted these powers.")],
        words=[("\U0001F3F0", "Sultanate"), ("\U0001F451", "Vijayanagara"), ("\U0001F54C", "Mughals"), ("\U0001F9D4", "Akbar"),
               ("\U0001F5E1️", "Rajputs"), ("\U0001F6F6", "Ahoms"), ("\U0001FA9C", "Sikhs"), ("\U0001F4DC", "mansabdari")],
        remember="From the 11th to the 17th century, warfare and new dynasties constantly reshaped India's map.",
        pick=[("The Delhi Sultanate was established in 1206 / 1526.", "1206"),
              ("The Vijayanagara Empire's capital was Hampi / Delhi.", "Hampi"),
              ("The First Battle of Panipat (1526) was won by Babur / Akbar.", "Babur"),
              ("Lachit Borphukan led the Ahoms at the Battle of Saraighat / Talikota.", "Saraighat")],
        blanks=[("\U0001F3F0", "The Delhi Sultanate was established after the defeat of King %s Chauhan.", "Prithviraj"),
                ("\U0001F451", "The greatest Vijayanagara ruler was %s.", "Krishnadevaraya"),
                ("\U0001F54C", "Akbar promoted the policy of sulh-i-kul, meaning peace with %s.", "all"),
                ("\U0001F5E1️", "Maharana Pratap fought the Mughals at the pass of %s in 1576.", "Haldighati")],
        ask=[("Name the five dynasties of the Delhi Sultanate.", "The <b>Mamluks, Khiljis, Tughlaqs, Sayyids and Lodis.</b>"),
             ("Who founded the Vijayanagara Empire?", "The brothers <b>Harihara and Bukka Raya</b>, at Hampi."),
             ("How did the Mughal Empire begin?", "<b>Babur</b> defeated Ibrahim Lodi at the <b>First Battle of Panipat (1526)</b>.")]),
    3: dict(  # The Rise of the Marathas
        teach="This chapter traces the rise of the Marathas — Chhatrapati Shivaji and his vision of Swarājya, his "
              "navy and guerrilla warfare, the Maratha administration and forts, the Peshwas' pan-Indian "
              "expansion, and the great Maratha women.",
        points=[("\U0001F6A9", "Chhatrapati Shivaji founded the Maratha kingdom in the 17th century."),
                ("⚓", "He built a navy and used guerrilla warfare and forts."),
                ("\U0001F3DB️", "The Peshwas led a pan-Indian Maratha expansion."),
                ("\U0001F451", "The British took India mostly from the Marathas.")],
        words=[("\U0001F6A9", "Marathas"), ("\U0001F451", "Shivaji"), ("\U0001F3DE️", "Swarājya"), ("⚓", "navy"),
               ("\U0001F3F0", "forts"), ("\U0001F4DC", "Peshwa"), ("\U0001F4B0", "chauth"), ("\U0001F469", "Ahilyabai")],
        remember="Driven by the ideal of Swarājya, the Marathas built the largest Indian empire before the British.",
        pick=[("Chhatrapati Shivaji was born in 1630 / 1674.", "1630"),
              ("Shivaji was crowned at the fort of Raigad / Agra.", "Raigad"),
              ("The Peshwa was the Maratha prime minister / general.", "prime minister"),
              ("The Marathas were defeated at Panipat in 1761 / 1526.", "1761")],
        blanks=[("\U0001F3DE️", "Shivaji's vision of a sovereign kingdom was called %s.", "Swarājya"),
                ("\U0001F3F0", "Shivaji's finance minister wrote that %s were 'the core of the state'.", "forts"),
                ("\U0001F469", "%s Holkar rebuilt the Kashi Vishwanath temple at Varanasi.", "Ahilyabai"),
                ("⚓", "In the 18th century %s Angre led the Marathas to many naval victories.", "Kanhoji")],
        ask=[("Who founded the Maratha kingdom, and what was his vision?", "<b>Chhatrapati Shivaji</b>, whose vision was <b>Swarājya</b> (self-rule)."),
             ("Why were forts so important to the Marathas?", "They controlled routes, <b>sheltered the army</b> and helped a smaller force survive bigger enemies."),
             ("From whom did the British really take India?", "Mostly from the <b>Marathas</b>, after three Anglo-Maratha wars.")]),
    4: dict(  # The Colonial Era in India
        teach="This chapter explains colonialism and how it came to India — the Portuguese, Dutch and French, and "
              "then the British, who turned from traders into rulers through 'divide and rule', caused terrible "
              "famines, drained India's wealth, and faced growing resistance up to the Great Rebellion of 1857.",
        points=[("\U0001F30D", "Colonialism is one country taking control of another."),
                ("\U0001F6A2", "The Portuguese, Dutch and French came before the British."),
                ("\U0001F3F4", "The British used 'divide and rule' to turn from traders into rulers."),
                ("\U0001F4B8", "Famines and the 'drain of wealth' made India poor.")],
        words=[("\U0001F30D", "colonialism"), ("⛵", "Vasco da Gama"), ("\U0001F3F4", "East India Company"), ("\U0001F91D", "divide and rule"),
               ("\U0001F35A", "famine"), ("\U0001F4B8", "drain of wealth"), ("\U0001F4DA", "Macaulay"), ("⚔️", "1857 Rebellion")],
        remember="Drawn by India's wealth, the British drained it, ruined her industries, and ruled by divide and rule.",
        pick=[("Vasco da Gama reached India in 1498 / 1857.", "1498"),
              ("The Battle of Plassey was fought in 1757 / 1526.", "1757"),
              ("Before colonisation India produced about one-fourth / one-tenth of world GDP.", "one-fourth"),
              ("The Great Rebellion took place in 1857 / 1947.", "1857")],
        blanks=[("⛵", "Vasco da Gama reached Kappad near Kozhikode in the year %s.", "1498"),
                ("\U0001F91D", "At Plassey, %s Jafar betrayed the Nawab of Bengal.", "Mir"),
                ("\U0001F4DA", "The 1835 Minute on Indian Education was written by %s.", "Macaulay"),
                ("\U0001F451", "In 1858 the British %s took direct control, starting the British Raj.", "Crown")],
        ask=[("What is colonialism?", "When one country <b>takes control of another region</b> and imposes its systems."),
             ("What was the 'divide and rule' policy?", "Setting Indian rulers and communities <b>against one another</b> so the British could take power."),
             ("What does 'Indians funded their own subjugation' mean?", "India's <b>railways and telegraph</b> were built with Indian taxes but served British needs.")]),
    5: dict(  # Universal Franchise and India's Electoral System
        teach="This chapter explains universal adult franchise — the right of every adult citizen to one equal "
              "vote — the Election Commission of India that runs our elections, the secret ballot and EVMs, and "
              "the different kinds of elections (Lok Sabha, Rajya Sabha, President and Vice President).",
        points=[("\U0001F5F3️", "Every Indian aged 18 and above has one equal vote."),
                ("\U0001F3DB️", "The Election Commission of India runs free and fair elections."),
                ("\U0001F512", "We vote by secret ballot, on EVMs with a VVPAT paper record."),
                ("\U0001F4CA", "India uses the 'First-Past-the-Post' system for Lok Sabha seats.")],
        words=[("\U0001F5F3️", "franchise"), ("\U0001F3DB️", "Lok Sabha"), ("\U0001F3DB️", "Rajya Sabha"), ("\U0001F5F3️", "ECI"),
               ("\U0001F512", "secret ballot"), ("\U0001F4F1", "EVM"), ("❌", "NOTA"), ("\U0001F4DC", "constituency")],
        remember="Universal adult franchise — one adult, one vote of equal value — is the cornerstone of Indian democracy.",
        pick=[("Every Indian aged 18 / 21 and above can vote.", "18"),
              ("The Election Commission of India was set up in 1950 / 1947.", "1950"),
              ("Lok Sabha members are elected directly / indirectly.", "directly"),
              ("India uses the First-Past-the-Post / proportional system for the Lok Sabha.", "First-Past-the-Post")],
        blanks=[("\U0001F5F3️", "Universal adult franchise means every adult citizen gets %s vote.", "one"),
                ("\U0001F3DB️", "The Rajya Sabha, or Council of %s, is never dissolved.", "States"),
                ("❌", "The option to reject all candidates is called %s.", "NOTA"),
                ("\U0001F4F1", "After voting on an EVM you can check the paper slip in the %s.", "VVPAT")],
        ask=[("What is universal adult franchise?", "Every adult citizen gets <b>one vote of equal value</b>, whatever their caste, gender or income."),
             ("How is the Rajya Sabha election different from the Lok Sabha?", "Lok Sabha members are elected <b>directly</b>; Rajya Sabha members are elected <b>indirectly</b> by the MLAs."),
             ("Why is a secret ballot important?", "So <b>no one knows who voted for whom</b>, keeping voting private and fair.")]),
    6: dict(  # The Parliamentary System: Legislature and Executive
        teach="This chapter explains India's parliamentary system — the two houses of Parliament, how a bill "
              "becomes a law, the legislature, executive and judiciary and the checks and balances between them, "
              "and how the same structure is repeated at the state level.",
        points=[("\U0001F3DB️", "Parliament has the President and two houses — Lok Sabha and Rajya Sabha."),
                ("\U0001F4DC", "The legislature makes laws; the executive carries them out."),
                ("⚖️", "The judiciary guards the Constitution and checks the other organs."),
                ("\U0001F1EE\U0001F1F3", "The same structure is repeated at the state level.")],
        words=[("\U0001F3DB️", "Parliament"), ("\U0001F465", "bicameral"), ("\U0001F4DC", "bill"), ("\U0001F3DB️", "legislature"),
               ("\U0001F468‍\U0001F4BC", "executive"), ("⚖️", "judiciary"), ("\U0001F5E3️", "Speaker"), ("\U0001F1EE\U0001F1F3", "federalism")],
        remember="The legislature, executive and judiciary check and balance one another so no organ grows too powerful.",
        pick=[("A legislature with two houses is called bicameral / unicameral.", "bicameral"),
              ("The Lok Sabha is presided over by the Speaker / Vice President.", "Speaker"),
              ("A Money Bill can be introduced only in the Lok Sabha / Rajya Sabha.", "Lok Sabha"),
              ("The real head of the executive is the Prime Minister / President.", "Prime Minister")],
        blanks=[("\U0001F3DB️", "The two houses of Parliament are the Lok Sabha and the %s Sabha.", "Rajya"),
                ("\U0001F4DC", "A draft of a proposed law is called a %s.", "bill"),
                ("\U0001F5E3️", "The Rajya Sabha is chaired by the %s President.", "Vice"),
                ("⚖️", "The %s interprets laws and guards the Constitution.", "judiciary")],
        ask=[("Name the three organs of government and their work.", "The <b>legislature</b> (makes laws), the <b>executive</b> (implements them) and the <b>judiciary</b> (interprets them)."),
             ("What is the difference between a bill and an act?", "A <b>bill</b> is a draft law; once passed and given the President's assent it becomes an <b>act</b>."),
             ("Why did the Constitution make the Executive responsible to the Legislature?", "So the government stays <b>answerable to the people's representatives</b>.")]),
    7: dict(  # Factors of Production
        teach="This chapter explains the factors of production — land, labour, capital and entrepreneurship, with "
              "technology as an enabler — how they combine to make goods and services, the special role of human "
              "capital, and the responsibilities producers have towards resources and workers.",
        points=[("\U0001F3ED", "The four factors are land, labour, capital and entrepreneurship."),
                ("\U0001F9D1‍\U0001F3EB", "Human capital is the skills and knowledge behind labour."),
                ("\U0001F4A1", "An entrepreneur has the idea, takes risks and combines the factors."),
                ("⚙️", "Technology is an enabler that makes production more efficient.")],
        words=[("\U0001F3DE️", "land"), ("\U0001F6E0️", "labour"), ("\U0001F3E6", "capital"), ("\U0001F4A1", "entrepreneurship"),
               ("⚙️", "technology"), ("\U0001F9D1‍\U0001F3EB", "human capital"), ("\U0001F4C8", "productivity"), ("\U0001F91D", "CSR")],
        remember="Land, labour, capital and entrepreneurship combine — helped by technology — to produce goods and services.",
        pick=[("There are four / six main factors of production.", "four"),
              ("In economics, 'land' includes all natural resources / only farmland.", "natural resources"),
              ("The skills and knowledge of people are called human / physical capital.", "human"),
              ("Technology is an enabler / a factor of production.", "an enabler")],
        blanks=[("\U0001F3ED", "The four factors of production are land, labour, capital and %s.", "entrepreneurship"),
                ("\U0001F6E0️", "Labour is the physical and mental %s used in production.", "effort"),
                ("\U0001F4A1", "A person who takes risks and starts a new enterprise is an %s.", "entrepreneur"),
                ("\U0001F91D", "India was the first nation to make a law on Corporate Social %s, in 2014.", "Responsibility")],
        ask=[("Name the four factors of production.", "<b>Land, labour, capital and entrepreneurship.</b>"),
             ("How does human capital differ from physical capital?", "<b>Human capital</b> is people's skills and health; <b>physical capital</b> is machines and buildings."),
             ("How does technology help production?", "It is the <b>application of scientific knowledge</b> that makes work faster and easier.")]),
}

SUMMARY, QBANK = sheets("class8_sst", DATA, "en")
