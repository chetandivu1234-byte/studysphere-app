"""Class 9 Social Science — "Understanding Society: India and Beyond"
(English, Part II): illustrated solution cards.

Class 9 is a new NEP textbook with no lower-grade twin, so every answer here
is authored from the real pages of this book's official NCERT PDFs (iest201 to
iest206, Grade 9 Part 2). The "Big Questions", "Questions and activities",
"Let's Explore", "Think About It" and case-study sections are the source of
truth. Questions that depend on the student's own place, observation, map work,
discussion, role-play or project work are marked own(...) instead of inventing
an answer. match() is used only where the chapter has a real matching exercise;
otherwise plain Q&A is used. Every date and figure was checked against the pages.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Ocean relief and the moving sea", "2 to 9",
        do("\U0001F30A", "Answer about the ocean floor and the movement of ocean water."),
        answers((("What is submarine (ocean) relief?", "the landforms of the " + key("ocean floor") + " — the continental shelf and slope, abyssal plains, the Mid-Ocean Ridge, trenches, seamounts and guyots"),
                 ("Which are the deepest and the longest ocean features?", "the " + key("Mariana Trench") + " in the Pacific is the deepest place on Earth, while the " + key("Mid-Ocean Ridge") + " is the world's longest mountain range, hidden under the sea"),
                 ("What are waves, tides and currents?", "three movements of ocean water — " + key("waves") + " (the surface rising and falling, caused by wind), " + key("tides") + " (the rhythmic rise and fall twice a day), and " + key("currents") + " (streams of water flowing in set directions)"),
                 ("What causes spring tides and neap tides?", key("spring tides") + " (very high and very low) occur on full-moon and new-moon days when the Sun, Earth and Moon are in a line; " + key("neap tides") + " (a smaller range) occur at the Moon's first and third quarters"),
                 ("What is a warm current and a cold current?", "a current flowing from " + key("warmer regions") + " (like the Gulf Stream, shown red on maps) is warm; one flowing from " + key("colder regions") + " (like the Labrador Current, shown blue) is cold"))),
        tip("A high tide fact:", "the Gulf of Khambhat has one of the world's highest tidal ranges, about 12 metres; high tides also help ships enter harbours and fish come closer to shore.")))
    s.append(card(2, "Hazards, warnings and marine resources", "9 to 15",
        do("\U0001F30A", "Answer about ocean hazards, early warning systems and marine resources."),
        answers((("What are cyclones and tsunamis?", key("cyclones") + " are large rotating storms formed over warm ocean water; " + key("tsunamis") + " are giant waves mostly caused by undersea earthquakes"),
                 ("How does a tsunami early warning system work?", "it uses four steps — " + key("detection") + " of undersea quakes by seismic stations, " + key("tracking") + " of sea level by tide gauges, " + key("confirmation") + " by Ocean Bottom Pressure Recorders, and warning " + key("dissemination") + " by satellite, SMS and display boards"),
                 ("How destructive was the 2004 Indian Ocean tsunami?", "on " + key("26 December 2004") + " it claimed around " + key("2,30,000 lives") + "; Tamil Nadu, Puducherry, Andhra Pradesh, Keralam and the Andaman & Nicobar Islands were badly hit"),
                 ("What is GEMINI?", "a handheld device for fishermen that receives " + key("GAGAN satellite") + " data and sends alerts about high waves, cyclones and fishing zones to their phones through Bluetooth"),
                 ("What are marine resources?", "the valuable materials of the sea — " + key("living resources") + " like fish and biodiversity, and " + key("non-living resources") + " like oil, natural gas, minerals and renewable 'blue energy' from tides and waves"))),
        tip("Blue Economy:", "the World Bank defines it as the sustainable use of ocean resources for growth, jobs and better livelihoods while keeping the marine ecosystem healthy — the aim of UN Sustainable Development Goal 14, Life Below Water.")))
    s.append(card(3, "Maritime zones and the rules of the sea", "16 to 19",
        do("\U0001F6A2", "Answer about who controls the oceans and the laws of the sea."),
        answers((("What are territorial waters and the contiguous zone?", key("territorial waters") + " reach 12 nautical miles from the coast, where a country has near-complete control (subject to innocent passage); the " + key("contiguous zone") + " reaches 24 nautical miles, with limited control over customs and immigration"),
                 ("What is an Exclusive Economic Zone (EEZ)?", "the zone up to " + key("200 nautical miles") + " from the baseline, defined by " + key("UNCLOS") + ", where a country has special rights to use resources like fish, oil and gas, though foreign ships may still pass peacefully"),
                 ("What are the high seas?", "the international waters beyond all EEZs, covering about " + key("64 per cent") + " of the oceans; they belong to no country and are part of the " + key("global commons")),
                 ("What is 'innocent passage'?", "a rule that lets a foreign ship " + key("pass peacefully") + " through another country's territorial waters without stopping, as long as it does not threaten that country's peace or security"),
                 ("Why are international maritime rules important?", "rules like " + key("UNCLOS") + ", " + key("COLREGs") + " (preventing collisions) and " + key("MARPOL") + " (preventing pollution) keep the seas safe, clean, fair and open for trade and travel"))),
        tip("A unit at sea:", "distances at sea are measured in nautical miles; one nautical mile is exactly 1,852 metres, based on one minute of latitude.")))
    s.append(card(4, "Questions and activities", "20",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("How do ocean-floor features affect human activities? (Q1)", "the " + key("continental shelf") + " is rich in fish, oil and gas for fishing and drilling; deep " + key("trenches and ridges") + " shape transport routes and make undersea exploration harder"),
                 ("How do waves, tides and currents influence life and people? (Q2)", "they shape coasts, support " + key("marine life") + ", move heat to regulate " + key("climate") + ", and aid fishing, navigation and even tidal energy"),
                 ("Describe the importance of marine resources. (Q3)", "they provide " + key("food and livelihoods") + " (fish, jobs in fishing and tourism), " + key("energy") + " (offshore oil, gas and blue energy) and minerals — vital for food security, the economy and the environment"),
                 ("A foreign ship sails through India's territorial sea — what principle lets it pass? (Q7)", "the principle of " + key("innocent passage") + ", as long as the ship moves on peacefully and does not threaten India's security"),
                 ("What rights does a country have in its EEZ? (Q8)", "special rights to " + key("explore and use the natural resources") + " — fish, oil, gas and minerals — up to 200 nautical miles, though it does not fully own the waters"))),
        own("Questions 4, 5, 6 and 9 (drawing a 'Save Our Seas' poster, marking five coastal states on a map, acting out a cyclone warning, and building a model ocean with ship routes and protected zones) are for your own drawing, map, role-play and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Biomes of the world", "21 to 29",
        do("\U0001F30D", "Answer about biomes and the great natural regions of the Earth."),
        answers((("What is a biome?", "a large " + key("natural region") + " where certain plants and animals live under similar climate; a biome is a broad environmental region, while an " + key("ecosystem") + " is like a neighbourhood within it"),
                 ("What are the two main groups of biomes?", key("terrestrial") + " (land-based) and " + key("aquatic") + " (water-based) biomes, decided by temperature, rainfall and the plants and animals they support"),
                 ("Name the four terrestrial biomes.", key("forest") + ", " + key("grassland") + ", " + key("desert") + " and " + key("tundra")),
                 ("What are aquatic biomes?", "they cover about " + key("three-fourths") + " of the Earth's surface and split into " + key("freshwater") + " (rivers, lakes, ponds, wetlands) and " + key("marine") + " (oceans, seas, coral reefs)"),
                 ("What is a biome pyramid?", "a graph showing energy, numbers or biomass — " + key("producers") + " (plants) at the base, then herbivores, carnivores and top predators, with energy and numbers " + key("decreasing") + " as you go up"))),
        tip("Deserts, hot and cold:", "the Sahara is a hot desert and the Gobi a cold one; the Rann of Kutch in Gujarat is one of the world's largest salt deserts — a marshy wetland in the monsoon and white salt in the dry season.")))
    s.append(card(2, "Biodiversity, forests and livelihoods", "29 to 40",
        do("\U0001F333", "Answer about biodiversity, forest dwellers and their lives."),
        answers((("What is biodiversity?", "the " + key("variety of life on Earth") + " — the number of species, the genetic differences within them and the variety of habitats — which keeps ecosystems healthy"),
                 ("Name some biodiversity hotspots of India.", "the " + key("Himalaya") + ", the " + key("Western Ghats") + ", " + key("North-East India") + " and the Andaman & Nicobar Islands, rich in species found nowhere else"),
                 ("How do forest dwellers depend on forests?", "for " + key("household needs") + " (firewood, fodder, wild fruits, medicine), " + key("livelihood and income") + " from non-timber forest produce (tendu leaves, mahua, honey, bamboo), and for cultural and spiritual life"),
                 ("What is a Geographical Indication (GI) tag?", "a label marking a product as coming from a " + key("particular region") + " whose quality is tied to that place — like Kandhamal Haldi (Odisha) and Khasi Mandarin (Meghalaya)"),
                 ("What is the Forest Rights Act, 2006?", "a law that recognises eligible communities' " + key("rights over forest land and resources") + ", letting them collect minor forest produce like bamboo, honey and medicinal plants"))),
        tip("Sacred groves:", "India has over 1,00,000 sacred groves — small forest patches protected by communities and known by names like Devrai, Kavu and Sarna — that shelter rare plants and often protect water sources.")))
    s.append(card(3, "Conservation and the ecological commons", "40 to 43",
        do("\U0001F91D", "Answer about protecting forests together and sharing common resources."),
        answers((("What is community forest management, shown at Mendha Lekha?", "a Gond village in " + key("Gadchiroli, Maharashtra") + " — the first in India to win forest rights under the 2006 Act — that follows '" + key("Mawa Nate Mawa Raj") + "' (our village, our rule) and manages 1,800 hectares through its Gram Sabha"),
                 ("What are the ecological commons?", "natural resources like " + key("forests, rivers, grazing lands, air and biodiversity") + " that are not owned by one person but " + key("shared by the whole community") + " and managed by traditional rules"),
                 ("How were water needs met collectively in the past?", "kings built thousands of tanks — the Chandella and Bundela kings built about " + key("8,000 tanks") + " in Bundelkhand (800-1200 CE), with keres in Karnataka, eri tanks in Tamil Nadu, ahar pynes in Bihar and " + key("katas") + " funded by the Gond kings"),
                 ("Name some challenges people in forests face.", "poor access to " + key("healthcare, education and clean water") + ", restrictions on forest use, " + key("human-wildlife conflict") + ", floods, landslides and forest fires, and low prices for their produce"))),
        tip("Guardians of the trees:", "the Bishnoi Movement in Rajasthan, led by Amrita Devi, and the later Chipko Movement in Uttarakhand, where women hugged trees, show how forest communities protect nature.")))
    s.append(card(4, "Questions and activities", "43",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why does India have diverse biomes? (Q1)", "because of its varied " + key("geography and climate") + " — snowy mountains, deserts, plains, plateaus, coasts and islands — so different regions support very different plants and animals"),
                 ("Why are forests often called the 'lungs of the Earth'? (Q5)", "because they release large amounts of " + key("oxygen") + " and absorb " + key("carbon dioxide") + ", helping balance the air and the Earth's climate"),
                 ("What would happen if large forest areas keep being destroyed? (Q6)", "less oxygen and more carbon dioxide would " + key("warm the climate") + ", along with loss of biodiversity, soil erosion, floods and droughts"),
                 ("How do forest dwellers help protect and conserve forests? (Q8)", "through " + key("traditional knowledge") + ", sustainable harvesting, sacred groves, community management (as at Mendha Lekha) and movements like Bishnoi and Chipko"))),
        own("Questions 2, 3, 4, 7 and 9 (listing valuable native plants of your region, mapping your state's parks and sanctuaries, studying the impact of forest fires, talking to elders about traditional conservation, and preparing a forest-fire prevention plan) are for your own observation, map and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Resistance, alliances and the kingdoms", "45 to 58",
        do("⚔️", "Answer about how Indian rulers resisted invasions between 1000 and 1700 CE."),
        answers((("What do resistance and resilience mean here?", key("resistance") + " is actively opposing a force or threat through war, alliances or diplomacy to protect power, land or identity; " + key("resilience") + " is the capacity to endure hardship and adapt while preserving one's traditions"),
                 ("How did early rulers resist the Turkish invasions?", "the Hindu Shahis, Chandellas, Solankis and Chauhans fought the invaders; in " + key("1178") + " Queen " + key("Naiki Devi") + " of the Chaulukyas defeated Muhammad Ghuri at Kasahrada, and peninsular India stayed free of Turkic control"),
                 ("How did Mewar resist the Mughals?", "under Rana Udai Singh and then " + key("Maharana Pratap") + ", who fought the Battle of " + key("Haldighati (1576)") + ", used guerrilla warfare in the Aravallis, and won back most of Mewar at the Battle of Dewair (1582)"),
                 ("How long did the Ahom kingdom of Assam endure?", "almost six centuries (" + key("1228-1826") + "); its commander " + key("Lachit Borphukan") + " defeated a Mughal fleet at the Battle of " + key("Saraighat (1671)") + ", using fast river boats called bachari"),
                 ("How did the Vijayanagara Empire rise?", "it was founded in " + key("1336") + " by " + key("Harihara and Bukka") + " near Hampi to check the Sultanate's expansion into the south; it grew rich and was later defeated at the Battle of Talikota (1565)"))),
        tip("The quest for Swarajya:", "the independent Maratha state was founded in 1674 with the rise of Chhatrapati Shivaji, who built hill forts like Raigad and Sinhagad and championed swarajya — self-rule free from outside control.")))
    s.append(card(2, "Faith, resilience and the Sikhs", "61 to 68",
        do("\U0001F54A️", "Answer about spiritual resilience and the Bhakti tradition."),
        answers((("How did the Sikhs show spiritual and political resilience?", "Sikhism, founded by " + key("Guru Nanak") + ", taught one God and equality; after the martyrdoms of Guru Arjan Dev and " + key("Guru Tegh Bahadur (1675)") + ", Guru Gobind Singh created the " + key("Khalsa (1699)") + " and the Sikhs organised into armed misals"),
                 ("What is mīrī-pīrī?", "the Guru's authority over both " + key("worldly (miri) and spiritual (piri)") + " affairs; in Amritsar the Harmandir Sahib (Golden Temple) stood for piri and the " + key("Akal Takht") + " for miri"),
                 ("Why did the Jats resist the Mughals?", "heavy taxes and Aurangzeb's policies led the Jat farmers of the Ganga-Yamuna Doab to rebel under " + key("Gokul Jat (1669)") + " and again in 1686"),
                 ("What is the Bhakti tradition?", "a path of " + key("personal devotion") + " to the divine, sung in local languages; it stressed " + key("equality, simplicity and inclusivity") + " and split into Nirguna (formless god) and Saguna (god with form) streams"),
                 ("How did Bhakti strengthen social resilience?", "through " + key("nam kirtan") + " and community singing (satsang, sankirtan) that needed no temple and could not easily be suppressed, and by translating the epics — Tulsidas wrote the " + key("Ramcharitmanas") + " in Awadhi"))),
        tip("Peace with all:", "in the later part of Akbar's reign the Mughal state adopted Sulh-i-kul — 'peace with all' or universal toleration — a relatively inclusive approach towards different communities.")))
    s.append(card(3, "Temples, trade and the Indian economy", "69 to 77",
        do("\U0001F3DB️", "Answer about sacred sites, agriculture and trade in this period."),
        answers((("What roles did temples play beyond worship?", "they were " + key("economic hubs") + " managing land grants and employing many workers, centres of " + key("education and culture") + ", and sources of political legitimacy — some rulers governed as the deity's deputy, like the Gajapatis for Jagannath"),
                 ("How did communities protect temples from destruction?", "local rulers, guilds and communities " + key("restored and rebuilt") + " them (like the Kashi Vishwanath Temple), and from the 16th century built " + key("haveli temples") + " that looked like ordinary houses, in quiet lanes without tall shikharas"),
                 ("How did the agrarian economy work?", "land revenue was the main state income; under Alauddin Khilji and Muhammad bin Tughlaq the land tax rose to as much as " + key("50 per cent") + " of produce, while tools like the " + key("Persian wheel") + " improved irrigation"),
                 ("What was a hunḍī?", "a " + key("bill of exchange") + ", a little like a modern cheque, that let traders move money over long distances safely, operated through money-changers called sarrafs"),
                 ("How important was Indian Ocean trade?", "India became a major centre of the " + key("Indian Ocean trading network") + "; Gujarati and other merchants worked as traders, bankers and brokers, and from the 16th century Europeans joined this established system"))),
        tip("A ruler's advice:", "Krishnadevaraya of Vijayanagara wrote in his Amuktamalyada that a wise king should manage his ports well, encourage commerce, and treat foreign traders fairly.")))
    s.append(card(4, "Questions and activities", "77 to 79",
        do("\U0001F9E9", "Answer the chapter questions."),
        answers((("Resistance and resilience are closely connected because: (Q1)", key("(b) resilience enables communities to endure difficulties and sustain resistance") + " — resilience is the backbone that lets resistance continue"),
                 ("How did the Sikhs, Marathas and Rajputs assert their power and identity? (Q2)", "through " + key("military resistance, alliances and confederacies") + ", knowledge of local terrain, guerrilla warfare and forts, and by protecting their faith and culture"),
                 ("Why did some Rajput rulers negotiate alliances with the Mughals? (Q3)", "for " + key("strategic reasons") + " — the Kachhwahas of Amber gained mansabs, status and stability, while the Mughals needed Rajput military strength and loyalty"),
                 ("What temple changes show resilience? (Q6)", "the rise of " + key("haveli temples") + " that looked like houses, placed in quiet lanes without tall shikharas, so worship could continue safely — showing adaptation"),
                 ("How can fertile land, local support and terrain knowledge aid resilience? (Q7)", "fertile land gives " + key("food and revenue") + " to sustain a long struggle, while local support and knowledge of the terrain allow " + key("guerrilla warfare") + " and safe retreats"))),
        own("Questions 4, 5, 8, 9 and 10 (imagining a foreign trader in a port town, watching the forts video, agreeing with a statement using Bhakti examples, writing first-person 'Voices from the Past', and designing a labelled fort) are for your own writing, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Government, governance and good governance", "81 to 88",
        do("\U0001F3DB️", "Answer about governance and what makes it good."),
        answers((("How do government and governance differ?", key("government") + " is the institutions that exercise political authority (legislature, executive, judiciary) and focuses on " + key("who governs") + "; " + key("governance") + " is the process of making, implementing and monitoring decisions and focuses on " + key("how governing is done")),
                 ("How has India's idea of governance evolved?", "from traditional ideas like the " + key("Sabha and Samiti") + ", Rajadharma and Gandhi's '" + key("Ram Rajya") + "' to a modern democracy based on the Constitution; India adopted '" + key("Satyamev Jayate") + "' from the Mundaka Upanishad as its national motto"),
                 ("What are the features of good governance?", key("transparency") + ", " + key("accountability") + ", " + key("participation") + ", the rule of law, responsiveness, effectiveness and inclusiveness"),
                 ("What is e-governance?", "the use of " + key("information and communication technology") + " by government to deliver services, share information and take feedback — through apps like UMANG, DigiLocker and CPGRAMS — making governance faster and more transparent"),
                 ("Name some challenges to good governance.", key("weak coordination") + " between departments, " + key("unequal access") + " to services, misuse of public offices, and " + key("misinformation and fake news")))),
        tip("A sacred duty:", "from the Vedic period to the Ramayana and Mahabharata, Indian tradition saw governance as a responsibility, not just power; Kautilya's Arthashastra says the ruler's happiness lies in the happiness of the people.")))
    s.append(card(2, "Public policy and how it is made", "90 to 100",
        do("\U0001F4DC", "Answer about public policy and the policy process."),
        answers((("What is public policy?", "a planned " + key("course of action") + " the government adopts to solve public problems and promote people's welfare, deciding what to do, why, who will do it and how its success is measured"),
                 ("What makes a policy 'public'?", "it is made for " + key("public benefit") + ", carried out by public institutions, often funded with " + key("public money (taxes") + "), and lets citizens participate — unlike a school or company policy that applies to a limited group"),
                 ("What are the stages of the policy process?", "problem identification (" + key("policy desirability") + "), " + key("formulation") + ", adoption, " + key("implementation") + ", monitoring and " + key("evaluation") + " — a continuous cycle improved by feedback"),
                 ("How do policy, programme and scheme differ?", "a " + key("policy") + " sets the direction and goal, a " + key("programme") + " gives the plan, and a " + key("scheme") + " is the specific action that delivers benefits to people"),
                 ("Who are the stakeholders in policy-making?", key("citizens") + ", elected representatives, government officials and ministries, civil society and the media, the " + key("private sector") + " and international organisations, all with connected roles"))),
        tip("Made with the people:", "the National Education Policy (NEP) 2020, chaired by Dr K. Kasturirangan, was shaped by huge public consultation and about 2 lakh suggestions before the Union Cabinet approved it in July 2020.")))
    s.append(card(3, "Policy coordination and the citizen's role", "101 to 103",
        do("\U0001F91D", "Answer about coordinating policy and the role of citizens."),
        answers((("Why is policy coordination important?", "because policies need " + key("multi-level planning") + " across many stakeholders; a policy like " + key("Khelo Bharat Niti 2025") + " succeeds only when the Centre, states, districts, blocks, schools, families and athletes all play their roles"),
                 ("How can citizens strengthen good governance?", "by " + key("voting") + ", following laws, raising concerns, participating in public affairs and giving " + key("feedback") + " on government services"),
                 ("Why is good governance important?", "it maintains law and order, protects rights, delivers public services, promotes " + key("justice and fairness") + ", and builds " + key("trust") + " between citizens and government — strengthening democracy and development"),
                 ("What links governance to everyday life?", key("public policy") + " — it turns governance into planned action, deciding how resources are used and how services such as roads, water, electricity and schools reach people"))),
        tip("A day to remember:", "25 December is celebrated as National Good Governance Day; good governance is a partnership in which the government and citizens work together for a just and prosperous nation.")))
    s.append(card(4, "Match the policy stage, then answer", "104 to 106",
        do("\U0001F9E9", "Match each action to its stage of the policy cycle, then answer the questions."),
        match([("", "Addressing a new need"), ("", "Consulting stakeholders"), ("", "Framing the legislation"), ("", "Putting policy into action"), ("", "Assessing the impact")],
              [("", "Policy desirability (problem identification)"), ("", "Policy formulation"), ("", "Policy adoption"), ("", "Policy implementation"), ("", "Policy evaluation")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("What is governance, and how is it different from government? (Q4a, 4b)", key("governance") + " is the process of making, implementing and monitoring decisions for people's welfare; " + key("government") + " is the institutions that hold political authority"),
                 ("What is public policy, and name four principles of good governance. (Q4c, 4d)", "public policy is the government's " + key("course of action to solve public problems") + "; four principles are " + key("transparency, accountability, participation and the rule of law")),
                 ("A tree-planting programme fails as saplings are not watered — which stage is weak? (Q8a)", "the " + key("implementation") + " stage (and its monitoring) — the plan was not carried out or looked after properly"),
                 ("Do you agree a good policy can fail if poorly implemented? (Q9a)", key("Agree") + " — even a well-designed policy fails without proper implementation, coordination and monitoring, as the tree example shows"))),
        own("Questions 1, 2, 3, 5, 6 and 10 (agreeing or disagreeing on whose responsibility governance is, five ways students can help, a chart on one public policy, tabular comparisons, choosing three priority areas, and designing your own policy proposal) are for your own writing, discussion and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Personal finance and its pillars", "107 to 111",
        do("\U0001F4B0", "Answer about personal finance, income, budgeting and saving."),
        answers((("What is personal finance?", "the " + key("planning and management of one's money") + " to meet needs and wants — deciding how much to spend, save, invest and set aside for the future"),
                 ("What are the pillars of personal finance?", key("income") + " (money earned), " + key("budgeting") + " (planning spending), " + key("saving") + " (setting money aside), " + key("investing") + " (growing wealth) and " + key("protection") + " (managing risk)"),
                 ("What is budgeting?", "making a " + key("written plan") + " to balance income and expenses; it controls unnecessary spending, helps prioritise important expenses and lets people live within their means"),
                 ("Why is saving important?", "because life is uncertain and " + key("emergencies") + " can arise anytime; savings also build a surplus for future investments like fixed deposits, stocks and real estate"),
                 ("What are the four steps in budgeting?", key("identify your expenses") + ", " + key("set a savings goal") + ", " + key("track your spending") + ", and " + key("review and adjust") + " the budget periodically"))),
        tip("Save first:", "financial experts often suggest the rule Expenses = Income - Savings — save a part first, then spend what is left, so future needs and emergencies are met.")))
    s.append(card(2, "Investing and growing wealth", "111 to 115",
        do("\U0001F4C8", "Answer about investment and common investment options."),
        answers((("What is investing?", "putting your " + key("savings into assets") + " to protect their value and earn returns; it helps money grow faster than " + key("inflation") + ", which otherwise lowers your purchasing power"),
                 ("What is compounding, and why invest early?", "earning returns " + key("on earlier returns") + " as well as on the principal; investing early gives money " + key("more time to grow") + ", so an early saver ends up with far more than a late starter"),
                 ("What are fixed deposits (FDs)?", "a " + key("safe") + " option where a lump sum is kept with a bank or post office for a fixed period at a " + key("fixed rate of interest") + " — assured returns, good for those who prefer safety"),
                 ("What are bonds and stocks?", key("bonds") + " are loans to a government or company that pay regular interest; " + key("stocks (shares") + ") are part-ownership of a company, with higher risk but the chance of higher returns"),
                 ("What are mutual funds?", "they " + key("pool money") + " from many investors into a basket of shares and bonds run by professional managers, spreading risk through " + key("portfolio diversification")))),
        tip("A common disclaimer:", "'Mutual fund investments are subject to market risks' — because their value depends on the market, so returns are not guaranteed and investors could face losses.")))
    s.append(card(3, "Protection, risk and taxes", "115 to 120",
        do("\U0001F6E1️", "Answer about insurance, risk, return and income tax."),
        answers((("What is insurance?", "a contract in which a person pays a regular " + key("premium") + " to an insurance company, which in return gives " + key("financial compensation") + " for covered losses; it works on the principle of risk sharing"),
                 ("Name the three types of insurance.", key("health insurance") + " (medical costs), " + key("life insurance") + " (support to a family if the earner dies) and " + key("general insurance") + " (motor, property, crop and cattle)"),
                 ("What four factors are considered before investing?", key("risk") + ", " + key("return") + ", " + key("time horizon") + " and " + key("liquidity") + "; in general, lower risk means lower return and higher risk may mean higher return"),
                 ("What are direct and indirect taxes?", key("direct taxes") + " are paid on income or profit, like " + key("income tax") + "; " + key("indirect taxes") + " are added to the price of goods and services, like " + key("GST")),
                 ("What is progressive taxation?", "a slab system where the " + key("tax rate rises as income rises") + ", so people with higher incomes pay a larger share — which helps reduce income inequality"))),
        tip("A tax example:", "under the new regime (FY 2025-26) income up to 4 lakh is taxed Nil, so a taxable income of 3,80,000 attracts no tax; above that, each slab is taxed at its own higher rate.")))
    s.append(card(4, "Questions and activities", "121 to 124",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why is managing money wisely important for everyone? (Q1)", "because " + key("careful decisions") + " about spending, saving, investing and protection build " + key("financial security and independence") + " at every income level — it is not only about earning more"),
                 ("How does budgeting balance present needs and future goals? (Q2)", "it plans income against expenses, " + key("controls unnecessary spending") + " and sets money aside — for example saving 500 a month to buy a 3,000 bicycle in six months"),
                 ("Why is saving alone often not enough to build wealth? (Q4)", "because " + key("inflation") + " eats into idle money; " + key("investing") + " earns returns and, through compounding, helps money grow faster than prices"),
                 ("How does inflation affect the value of money? (Q6)", "as prices rise, the same money buys " + key("fewer goods") + " — purchasing power falls — so people should invest to beat inflation while making financial decisions"),
                 ("Why do people buy insurance even if they may never face a big loss? (Q8)", "because it gives " + key("financial security") + " against uncertain events by risk sharing; a small premium protects savings from a large, sudden loss"))),
        own("Questions 3, 5, 7 and 9 (the School Reopening budget within 3,000, the investment-planning activity, deciding on a suitable investment, and the family budget with a compound-interest calculation) are for your own calculation and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Entrepreneurship and its pioneers", "125 to 129",
        do("\U0001F4A1", "Answer about entrepreneurship and some entrepreneurial journeys."),
        answers((("What is entrepreneurship?", "the process by which individuals turn a " + key("potential idea into a business venture") + " — spotting opportunities, innovating, taking risks and creating value for society"),
                 ("What does an entrepreneur do?", "identifies a " + key("problem") + " and solves it with innovation, combines the " + key("factors of production") + ", takes " + key("risks") + " of money and time, makes key decisions, and contributes to society's welfare"),
                 ("What is the lesson of the Lijjat Papad story?", "in 1959 seven women began making papads on a Mumbai rooftop with just " + key("80 rupees") + "; registered in 1962 as a " + key("cooperative") + " where every member is an equal owner, it grew to over 45,000 members and a turnover of 1,600 crore by 2023"),
                 ("What does Mohan Singh Oberoi's journey show?", "from a hotel clerk earning 50 a month, he mortgaged his wife's jewellery in " + key("1934") + " to buy a hotel and built one of the world's great hotel chains — showing " + key("planning, teamwork, decision-making and risk-taking")),
                 ("What is a traditional entrepreneurial community?", "one where business skills pass down generations — like the " + key("Chettiar") + " community of Tamil Nadu, known as traders and bankers with strong ethics, careful accounting and reinvestment in community welfare"))),
        tip("From a dead mouse to riches:", "the Jataka tale of a poor young man who built a fortune starting from a dead mouse shows that hard work, smart thinking and spotting opportunity are at the heart of entrepreneurship.")))
    s.append(card(2, "The business plan and functional areas", "129 to 136",
        do("\U0001F4CB", "Answer about business plans and the functional areas of a business."),
        answers((("What is a business plan?", "a written " + key("blueprint") + " explaining the goals of a business and the steps to reach them; it guides the entrepreneur from the idea stage to running the business and helps in decision-making"),
                 ("What should a business plan consider?", "the " + key("need and idea") + ", potential customers, location, people and skills, " + key("money and costs") + ", pricing and profits, " + key("promotion") + ", and challenges and risks"),
                 ("What are the four functional areas of a business?", key("management and operations") + ", " + key("finance and accounting") + ", " + key("human resources") + ", and " + key("marketing and sales")),
                 ("How is profit calculated?", key("Profit = Total Revenue - Total Expenses") + "; revenue is money earned from sales, while expenses include raw materials, rent, salaries, utilities, interest and taxes"),
                 ("What does human resources do?", "it manages " + key("people") + " — hiring and training staff, handling benefits and resolving conflicts — to build a strong, skilled team that helps the business grow"))),
        tip("Reading the accounts:", "a profit and loss account (income statement) shows whether a business made a profit or loss over a period, helping owners make informed decisions about spending and investment.")))
    s.append(card(3, "Startups and their contribution", "137 to 139",
        do("\U0001F680", "Answer about startups and how businesses help the nation."),
        answers((("What is a startup?", "a " + key("young, early-stage company") + " founded by entrepreneurs offering an innovative product or service"),
                 ("Where does India stand in the startup world?", "it is the " + key("third-largest startup ecosystem") + " in the world, with around " + key("120 unicorns") + " in 2025 in fields like e-commerce, fin-tech, health-tech and agri-tech"),
                 ("Which schemes and visions support entrepreneurship?", "the " + key("Startup India") + " scheme, which supports " + key("Atmanirbhar Bharat") + " (a self-reliant India), and the vision of " + key("Viksit Bharat 2047")),
                 ("How do businesses contribute to society and the economy?", "by " + key("creating jobs and income") + ", producing goods and services, " + key("paying taxes") + " that fund roads, schools and hospitals, making innovations, and doing corporate social responsibility"),
                 ("Why is failure not the end for an entrepreneur?", "because an honest attempt that fails still gives " + key("valuable lessons") + "; as Swami Vivekananda said, 'Arise, awake and stop not till the goal is reached'"))),
        tip("Startup hubs:", "cities like Bengaluru, Hyderabad, Mumbai and Delhi NCR have become major startup hubs, creating jobs, supporting sustainability and driving economic growth.")))
    s.append(card(4, "Questions and activities", "140 to 146",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why can a business fail even with a great idea if one functional area is weak? (Q1)", "because all four areas " + key("depend on each other") + " — weak finance, HR, operations or marketing can sink a good idea; in a bakery, good " + key("operations and quality") + " matter first, as fresh, consistent products keep customers"),
                 ("Is innovation alone enough to make a business successful? (Q2)", key("No") + " — innovation must be matched with " + key("planning, finance, people and marketing") + "; a great idea still needs good management to reach and satisfy customers"),
                 ("Why is a business plan a 'dynamic roadmap'? (Q3)", "it sets goals and steps but must be " + key("changed") + " as markets, costs, customer needs or competition change — so it keeps guiding the business over time"),
                 ("Should every entrepreneur think about the impact on society and environment? (Q4)", key("Yes") + " — businesses should create value responsibly, using " + key("eco-friendly practices") + " like recyclable packaging, so growth does not harm people or the planet"),
                 ("What qualities did the Dandekar brothers show, and what opportunity did they find? (Q5)", "perseverance, " + key("risk-taking") + " and a focus on quality; they saw that Indian artists lacked good art materials, travelled to Glasgow to study colour chemistry, and used " + key("research (operations") + ") to serve society with affordable, quality art supplies"))),
        own("Questions 6, 7, 8, 9, 10, 11 and 12 (why entrepreneurship matters for Viksit Bharat 2047, building a business plan from a template, researching government schemes, studying a popular brand, spotting problems in your routine, filling a startup-plan template, and visiting a factory) are for your own research, planning and project work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Oceans and Life.pdf",
         title="Oceans and Life", unit="Understanding Society &middot; Geography", build=ch1),
    dict(number=2, file="02 - Life on Earth.pdf",
         title="Life on Earth", unit="Understanding Society &middot; Geography", build=ch2),
    dict(number=3, file="03 - Resistance and Resilience (1000–1700 CE).pdf",
         title="Resistance and Resilience (1000–1700 CE)", unit="Understanding Society &middot; History", build=ch3),
    dict(number=4, file="04 - Governance and Public Policy.pdf",
         title="Governance and Public Policy", unit="Understanding Society &middot; Political Science", build=ch4),
    dict(number=5, file="05 - Managing Your Personal Finances.pdf",
         title="Managing Your Personal Finances", unit="Understanding Society &middot; Economics", build=ch5),
    dict(number=6, file="06 - From Ideas to Startups.pdf",
         title="From Ideas to Startups", unit="Understanding Society &middot; Economics", build=ch6),
]

SOLUTIONS = CHAPTERS
