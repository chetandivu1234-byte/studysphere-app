"""Class 8 Social Science — "Exploring Society: India and Beyond" (English,
Part I): illustrated solution cards.

Same house style as class7_sst.py. Every answer is checked against the official
NCERT pages (hees1 series, Reprint 2026-27) that were downloaded and read. The
"Big Questions", "Questions and activities", "Let's Explore" and "Think about it"
sections are the source of truth; questions that depend on the student's own
place, observation, discussion or project work are marked own(...) instead of
inventing an answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "When Nature becomes a resource", "2 to 4",
        do("\U0001F30D", "Answer about natural resources and their categories."),
        answers((("When does a part of Nature become a 'resource'?", "when humans " + key("use it for their needs") + " or make things from it; it must be " + key("technologically accessible") + ", economically feasible and culturally acceptable"),
                 ("What are 'natural resources'?", "materials and substances that " + key("occur in Nature") + " and are valuable to humans — like water, air, soil, coal, petroleum and timber"),
                 ("How can we categorise resources by their use?", "as resources " + key("essential for life") + " (air, water, food), resources for " + key("materials") + " (wood, marble, metals) and resources for " + key("energy") + " (coal, petroleum, sunlight, wind)"),
                 ("What is the difference between ecosystem functions and ecosystem services?", "a function is " + key("Nature's own working") + " (a forest filters water); it becomes a " + key("service") + " when humans benefit from it (we get clean water)"))),
        tip("A useful figure:", "a mature tree gives out about 275 litres of oxygen a day, while a person needs about 350 litres a day.")))
    s.append(card(2, "Renewable and non-renewable resources", "5 to 8",
        do("♻️", "Answer about the two great categories of resources."),
        answers((("What are renewable resources?", "resources that Nature can " + key("restore and regenerate") + " over time — solar energy, wind, flowing water and timber — as long as we use them sustainably"),
                 ("What condition keeps a renewable resource renewable?", "the " + key("natural rhythm of restoration and regeneration must not be disturbed") + "; if we harvest timber faster than the forest grows, the forest is depleted"),
                 ("What are non-renewable resources?", "resources created over " + key("very long periods") + " that cannot be replenished at the rate we use them — " + key("fossil fuels (coal, petroleum)") + " and metals like iron, copper and gold"),
                 ("How long may India's coal reserves last?", "it has been estimated at about " + key("another 50 years") + ", so we must use coal judiciously until sustainable options spread"))),
        tip("Restore vs regenerate:", "restoration returns something to its healthy state; regeneration is Nature creating new life, as a forest recovers after a fire.")))
    s.append(card(3, "Distribution, the resource curse and stewardship", "8 to 19",
        do("\U0001F5FA️", "Answer about where resources are and how to use them wisely."),
        answers((("Why does the uneven distribution of resources matter?", "it shapes " + key("settlements, trade and international relations") + ", and has even led to conflicts and wars over resources"),
                 ("Give an example of a dispute over sharing a resource.", "the sharing of " + key("Kaveri River water") + " among Karnataka, Tamil Nadu, Kerala and Puducherry, which needed careful negotiation"),
                 ("What is the 'paradox of plenty' (resource curse)?", "that having " + key("abundant resources") + " does not guarantee prosperity; India avoided it by investing in industries and skills"),
                 ("What is 'stewardship' of natural resources?", "respecting Nature and using resources so that renewables can " + key("restore and regenerate") + " and non-renewables are used " + key("responsibly") + " to last longer"),
                 ("How did Sikkim set an example?", "in " + key("2016") + " it became India's first " + key("100 per cent organic") + " state, with all its farmland certified organic"))),
        tip("A caution from Punjab:", "about 80% of Punjab is 'over-exploited' — groundwater has been drawn far faster than it can be replenished.")))
    s.append(card(4, "Questions and activities", "19",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What can make a renewable resource non-renewable tomorrow? (Q1)", "using it " + key("faster than it can regenerate") + " — over-harvesting timber or over-pumping water; we can prevent this by using it sustainably and letting Nature recover"),
                 ("Name some ecosystem functions that serve humans. (Q2)", "trees " + key("produce oxygen") + ", forests " + key("filter water") + ", prevent " + key("soil erosion") + ", provide " + key("habitat") + " for animals and help " + key("pollinate crops")),
                 ("How are renewable resources different from non-renewable ones? (Q3)", "renewables (solar, wind, timber) can be " + key("naturally replenished") + " if used wisely; non-renewables (coal, petroleum, metals) " + key("cannot be replaced") + " at the rate we use them"))),
        own("Questions 4 and 5 (cultural practices in your home and neighbourhood that show mindful use of resources, and the considerations to keep in mind while producing goods) are for your own observation and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The medieval period and the invasions", "22 to 24",
        do("\U0001F5FA️", "Answer about the start of this period."),
        answers((("What does 'medieval' mean in this chapter?", "literally 'between two ages'; here it simply means the period from the " + key("11th to the 17th centuries")),
                 ("What reshaped India's political map from the early 11th century?", "a wave of " + key("invasions from beyond the Hindu Kush") + ", mostly by Central Asian Turkic and Afghan peoples"),
                 ("Why were the invaders drawn to India?", "for her " + key("reputed riches") + " and territorial ambitions, and often to spread " + key("their own religion") + " by force"),
                 ("When was the Delhi Sultanate established, and after whose defeat?", "in " + key("1206") + ", after the defeat (1192) of King " + key("Prithviraj Chauhan")))),
        tip("A reference point:", "keep revisiting the chapter's timelines and maps — they show the geography crossed by armies, traders, scholars and spiritual figures.")))
    s.append(card(2, "The Delhi Sultanate and its resistance", "25 to 31",
        do("\U0001F3F0", "Answer about the Sultanate and those who resisted it."),
        answers((("Name the five dynasties of the Delhi Sultanate.", "the " + key("Mamluks (Slave dynasty)") + ", the " + key("Khiljis") + ", the " + key("Tughlaqs") + ", the " + key("Sayyids") + " and the " + key("Lodis")),
                 ("Why was a sultan's reign usually short?", "successions were often " + key("violent") + " — almost two sultans in three seized power by eliminating the last, so an average reign was barely " + key("nine years")),
                 ("Which schemes of Muhammad bin Tughlaq misfired?", "moving his capital from Delhi to " + key("Daulatabad") + " and back, and his " + key("token (copper) currency") + ", which caused confusion and counterfeiting"),
                 ("Who resisted the Sultanate in the east and the south?", "the " + key("Eastern Gangas") + " of Kalinga under Narasimhadeva I (who built the Konark Sun temple) and the " + key("Hoysalas") + " of the south"),
                 ("Who attacked Delhi at the end of the 14th century?", key("Timur") + ", a brutal Turkic-Mongol conqueror, who plundered the city and left it in ruins"))),
        tip("A tax on faith:", "some sultans imposed the jizya, a tax on non-Muslims; Akbar later abolished it and Aurangzeb brought it back.")))
    s.append(card(3, "Vijayanagara, the Mughals and other powers", "31 to 53",
        do("\U0001F451", "Answer about the empires and kingdoms of this age."),
        answers((("Who founded the Vijayanagara Empire, and where?", "the brothers " + key("Harihara and Bukka Raya") + ", with their capital at " + key("Hampi") + " on the Tungabhadra"),
                 ("Who was the greatest Vijayanagara ruler?", key("Krishnadevaraya") + ", under whom the empire reached its peak; he was a patron of Sanskrit, Telugu and Kannada and wrote the Āmuktamālyada"),
                 ("How did the Mughal Empire begin?", key("Babur") + " defeated Ibrahim Lodi at the " + key("First Battle of Panipat (1526)") + ", using gunpowder and field artillery"),
                 ("How did Akbar change over his reign?", "a ruthless conqueror in his youth, he grew tolerant — he abolished the " + key("jizya") + " and promoted " + key("sulh-i-kul") + " ('peace with all')"),
                 ("Name some who resisted the Mughals.", "the " + key("Rajputs") + " (Maharana Pratap at Haldighati), the " + key("Ahoms") + " (Lachit Borphukan at Saraighat, 1671), " + key("Rani Durgavati") + " and the " + key("Sikhs")))),
        tip("Akbar's administration:", "he ran the empire through the mansabdari system of ranked officers (mansabdars) and Todar Mal's efficient revenue system.")))
    s.append(card(4, "Match the ruler to the deed", "39, 59",
        do("\U0001F9E9", "Match each ruler with what they are remembered for, then answer the questions."),
        match([("", "Narasimhadeva I"), ("", "Krishnadevaraya"), ("", "Babur"), ("", "Lachit Borphukan"), ("", "Maharana Pratap")],
              [("", "Built the Konark Sun temple"), ("", "Vijayanagara's peak; wrote Āmuktamālyada"), ("", "Won the First Battle of Panipat (1526)"), ("", "Led the Ahoms at the Battle of Saraighat"), ("", "Fought the Mughals from the Aravalli hills")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("Why did Vijayanagara and the Ahoms resist conquest longer than others? (Q2)", "their " + key("difficult geography") + " (hills, forests, rivers), strong " + key("forts and armies") + ", and the unity and loyalty of their people"),)),
        own("Questions 1, 3, 4, 5, 6 and 7 (comparing Sultanate and Mughal strategies, a scholar's letter, why Akbar grew tolerant, imagining a Talikota victory, a Sikh value today, and a trader's account) are for your own writing and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Who were the Marathas?", "62 to 64",
        do("\U0001F6A9", "Answer about the Marathas and their roots."),
        answers((("Who are the Marathas?", "a people native to the " + key("Deccan plateau") + " (present-day Maharashtra), identified with the " + key("Marathi") + " language and its rich literary history"),
                 ("How did the bhakti saints prepare the ground?", "saints like " + key("Dnyaneshwar, Namdev, Tukaram and Ramdas") + " composed devotion in Marathi and gave society a " + key("solid cultural foundation")),
                 ("When and to whom was Chhatrapati Shivaji born?", "in " + key("1630") + ", in the " + key("Bhonsle clan") + ", to Shahji and Jijabai"),
                 ("What was Shivaji's great vision?", "a sovereign kingdom, or " + key("'Swarājya'") + ", covering political, economic and cultural life"))),
        tip("An early start:", "at just 16, Shivaji began capturing and strengthening neglected forts around Pune.")))
    s.append(card(2, "The rise of Chhatrapati Shivaji", "65 to 69",
        do("⚔️", "Answer about Shivaji's struggles and coronation."),
        answers((("Why was the Maratha navy a revolutionary step?", "neither the " + key("Bijapur Sultanate") + " nor even the Mughals kept a full-time naval force, so Shivaji built one to " + key("secure the west coast")),
                 ("How did Shivaji defeat Afzal Khan?", "lured to a one-on-one meeting at " + key("Pratapgad") + ", Shivaji killed him (with the wāgh nakh), and the hidden Marathas routed his army with " + key("guerrilla warfare")),
                 ("How did Shivaji escape from Agra?", "under house arrest, he and his son Sambhaji " + key("hid in baskets") + " of sweets and fruit being sent out as gifts"),
                 ("When and where was Shivaji crowned?", "in " + key("1674") + ", with full Vedic rites, at the fortress of " + key("Raigad") + "; he took the title 'Shri Raja Shiva Chhatrapati'"))),
        tip("A caring ruler:", "Shivaji forbade the Dutch from trading slaves and, when sacking Surat, spared religious places and a charitable man's house.")))
    s.append(card(3, "Administration, the navy and culture", "69 to 80",
        do("\U0001F3DB️", "Answer about how the Marathas ruled and grew."),
        answers((("How did the Marathas expand after Shivaji?", "though Sambhaji was captured and executed by Aurangzeb, the Marathas fought on; " + key("Tarabai") + " led large inroads north, and the " + key("Peshwas") + " drove a pan-Indian expansion"),
                 ("What was Shivaji's council of ministers called?", "the " + key("aṣhṭa pradhāna manḍala") + " — a council of eight ministers"),
                 ("What were chauth and sardeshmukhi?", "taxes the Marathas levied on provinces not directly under them — " + key("chauth (25%)") + " and an additional " + key("sardeshmukhi (10%)") + " — in return for protection"),
                 ("Name two remarkable Maratha women and their work.", key("Ahilyabai Holkar") + " rebuilt temples like Kashi Vishwanath and promoted the Maheshwar handloom; " + key("Tarabai") + " was the architect of the northward expansion"),
                 ("From whom did the British really take India?", "effectively from the " + key("Marathas") + " — the chief Indian rivals of the British — after three Anglo-Maratha wars (1775-1818)"))),
        tip("Forts were the core:", "Shivaji controlled and built a great many forts; as his minister wrote, it was 'due to forts that the Maratha state survived'.")))
    s.append(card(4, "Questions and activities", "81",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("How did geography guide Maratha strategy? (Q1)", "the " + key("mountains and forts") + " suited guerrilla warfare and defence, while the " + key("coastline") + " led Shivaji to build a navy to protect trade"),
                 ("What does 'the British took India from the Marathas' mean? (Q4)", "the Marathas held the " + key("largest Indian empire") + " before the British, so defeating them in the Anglo-Maratha wars is what gave Britain control of India"),
                 ("Why were forts so important to the Marathas? (Q6)", "they controlled key routes, " + key("sheltered the army") + " during guerrilla warfare and let a smaller force survive decades of attack by bigger armies"))),
        own("Questions 2, 3, 5, 7 and 8 (a biography of a Maratha leader, choosing a fort to visit, comparing the Marathas' treatment of other faiths, designing a Maratha coin, and their most important contribution) are for your own writing and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The age of colonialism", "84 to 91",
        do("\U0001F30D", "Answer about colonialism and the first Europeans in India."),
        answers((("What is colonialism?", "when one country " + key("takes control of another region") + ", settling there and imposing its political, economic and cultural systems"),
                 ("What drew European powers to India?", "India's great " + key("wealth") + " — she produced about " + key("one-fourth of the world's GDP") + " — plus new markets and trade routes, and the wish to spread Christianity"),
                 ("Who began European colonisation in India, and how?", key("Vasco da Gama") + ", a Portuguese navigator, reached Kappad near Kozhikode in " + key("1498") + "; the Portuguese later seized Goa (1510)"),
                 ("How were the Dutch and the French checked?", "the Dutch were defeated at the " + key("Battle of Colachel (1741)") + " by Travancore; the French were checked in the " + key("Carnatic Wars") + " and reduced to Pondicherry"))),
        tip("A grim mark on Goa:", "the Portuguese set up the Goa Inquisition in 1560, persecuting Hindus, Muslims, Jews and converts until it was abolished in 1812.")))
    s.append(card(2, "The British: from traders to rulers", "92 to 95",
        do("\U0001F3F4", "Answer about how a trading company became a ruler."),
        answers((("How did the English East India Company begin?", "as a " + key("trading company") + " with a royal charter from Queen Elizabeth I that let it raise a private army; it built posts at Surat, Madras, Bombay and Calcutta"),
                 ("What was the 'divide and rule' policy?", "the British " + key("played on rivalries") + " between Indian rulers and communities, backing one side to insert themselves as power brokers"),
                 ("How did the Battle of Plassey (1757) show this?", "Robert Clive conspired with " + key("Mir Jafar") + ", who betrayed the Nawab of Bengal — 'Mir Jafar' still means 'traitor' in India"),
                 ("What were the Doctrine of Lapse and the subsidiary alliance?", "the " + key("Doctrine of Lapse") + " annexed any state whose ruler died without a natural male heir; the " + key("subsidiary alliance") + " put a British 'Resident' in a court and made the ruler pay for British troops"))),
        tip("An empire on the cheap:", "these alliances let the British control vast lands without the cost of direct rule, while Indians paid for their own subjugation.")))
    s.append(card(3, "Famines, the drain of wealth and its impact", "95 to 113",
        do("\U0001F4B8", "Answer about the damage colonial rule did to India."),
        answers((("How did British revenue policy cause famine?", "harsh " + key("cash tax") + " demands, kept up even during crop failure, caused the Bengal famine of " + key("1770-72") + ", which killed about a third of the population (around 10 million)"),
                 ("What is meant by the 'drain of wealth'?", "the colonisers " + key("extracted billions") + " from India; one recent estimate (Utsa Patnaik) for 1765-1938 is about " + key("45 trillion dollars") + " in today's value"),
                 ("What happened to India's industries?", "heavy duties on Indian textiles and cheap British imports " + key("ruined India's manufacturing") + "; India's share of world GDP fell to about " + key("5 per cent") + " by Independence"),
                 ("What was Macaulay's 1835 'Minute on Education' meant to do?", "to create a class of Indians " + key("'Indian in blood and colour, but English in taste'") + ", sidelining India's own schools and languages"),
                 ("What was the Great Rebellion of 1857?", "a huge uprising (once called the 'Sepoy Mutiny') sparked by the " + key("greased cartridges") + " rumour; it failed, and in " + key("1858") + " the British Crown took direct control (the British Raj)"))),
        tip("A flow the other way:", "even as Britain ruled, translated Sanskrit texts flowed to the West — a reminder that cultural influence can move opposite to political power.")))
    s.append(card(4, "Match the power, then answer", "115",
        do("\U0001F9E9", "Match each European power with a feature, then answer the questions."),
        match([("", "Portuguese"), ("", "Dutch"), ("", "French"), ("", "British")],
              [("", "Goa Inquisition and the cartaz pass"), ("", "Defeated at the Battle of Colachel (1741)"), ("", "Dupleix, sepoys and Pondicherry"), ("", "Doctrine of Lapse and the Battle of Plassey")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        answers((("What does 'Indians funded their own subjugation' mean? (Q4)", "India's " + key("railways and telegraph") + " were paid for by Indian taxes but built to serve " + key("British trade and troops") + ", not the people's needs"),
                 ("What does 'divide and rule' mean? (Q5)", "setting Indians " + key("against one another") + " — backing one ruler or community over another — so the British could take power, as at Plassey"))),
        own("Questions 1, 2, 3, 6, 7, 8, 9 and 10 (three definitions of colonialism, whether it was a 'civilising mission', the British vs other powers, an area of life affected, an 1857 news report, an alternate history, a role-play and a local resistance movement) are for your own writing and research.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Universal adult franchise", "118 to 122",
        do("\U0001F5F3️", "Answer about India's right to vote."),
        answers((("What is universal adult franchise?", "every adult citizen gets " + key("one vote of equal value") + "; every Indian aged " + key("18 and above") + " can vote, whatever their caste, creed, gender, education or income"),
                 ("Which Article makes elections rest on universal franchise?", key("Article 326") + " of the Constitution"),
                 ("Why was India's choice remarkable?", "it gave " + key("everyone the vote from the outset") + " (women included) — before Independence only about 13% could vote, and some countries gave women the vote much later"),
                 ("How does the ECI help no voter be left behind?", "officials travel to " + key("remote areas") + ", and there is " + key("home voting") + " for the elderly and disabled, postal voting, braille cards and wheelchair access"))),
        tip("Everyone's voice matters:", "universal franchise means no discrimination — the power to decide the nation's future belongs to all citizens equally.")))
    s.append(card(2, "The Election Commission and how we vote", "123 to 131",
        do("\U0001F9FE", "Answer about who runs elections and the voting process."),
        answers((("What is the Election Commission of India (ECI)?", "an " + key("independent constitutional body") + " set up in " + key("1950") + " that conducts free and fair elections to the Lok Sabha, Rajya Sabha, assemblies and the offices of President and Vice President"),
                 ("Why is a 'secret ballot' important?", "so " + key("no one knows who voted for whom") + " — this keeps voting private, free and fair"),
                 ("What is NOTA?", "'None Of The Above' — it lets a voter " + key("reject all candidates") + "; it does not change the result but sends a message"),
                 ("What is the Model Code of Conduct?", "the " + key("dos and don'ts") + " for parties and candidates during elections — e.g. the ruling party cannot announce new schemes or offer gifts for votes"))),
        tip("Checked by paper:", "after pressing the EVM button you can check the printed slip in the VVPAT, which gives a paper record of your vote.")))
    s.append(card(3, "Kinds of elections in India", "132 to 137",
        do("\U0001F3DB️", "Answer about the different elections and who wins."),
        answers((("Who are MPs and MLAs?", "MPs are " + key("Members of Parliament") + " (Lok Sabha), elected directly; MLAs are " + key("Members of Legislative Assembly") + ", elected to a state assembly"),
                 ("What electoral system does India use for these?", "'" + key("First-Past-the-Post") + "' — the candidate with the " + key("most votes") + " wins, even without crossing 50%"),
                 ("How is the Rajya Sabha elected?", "mostly " + key("indirectly") + " — of 245 members, 233 are elected by the " + key("MLAs") + " (single transferable vote) and 12 are nominated by the President"),
                 ("How is the President of India elected?", "not by the people directly, but by an " + key("electoral college") + " of elected MPs and MLAs, using the single transferable vote"))),
        tip("A permanent house:", "the Rajya Sabha is never dissolved — one-third of its members retire every two years, so it gives continuity.")))
    s.append(card(4, "Match the election terms, then answer", "138",
        do("\U0001F9E9", "Match each term with its meaning, then answer the questions."),
        match([("", "Lok Sabha"), ("", "Rajya Sabha"), ("", "ECI"), ("", "NOTA"), ("", "VVPAT")],
              [("", "House of the People, directly elected"), ("", "Council of States, indirectly elected"), ("", "Conducts free and fair elections"), ("", "Option to reject all candidates"), ("", "Paper record of an EVM vote")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("How is the election to the Lok Sabha different from that to the Rajya Sabha? (Q4)", "Lok Sabha members are elected " + key("directly by the people") + "; Rajya Sabha members are elected " + key("indirectly") + " by the MLAs (with 12 nominated by the President)"),
                 ("Why is a proportion of Lok Sabha seats reserved for SCs and STs? (Q7)", "to make sure these communities get " + key("fair representation") + " — 84 seats are reserved for scheduled castes and 47 for scheduled tribes"))),
        own("Questions 6, 8 and 9 (reasons for falling urban voter turnout, social media's effect on elections, and exploring constituency results online) are for your own survey, discussion and research.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Parliament and its two houses", "141 to 144",
        do("\U0001F3DB️", "Answer about the structure of Parliament."),
        answers((("What makes up the Parliament of India?", "the " + key("President") + " and two houses — the " + key("Lok Sabha") + " (House of the People / Lower House) and the " + key("Rajya Sabha") + " (Council of States / Upper House)"),
                 ("What is a 'bicameral' system?", "a legislature with " + key("two houses") + " ('bi' means two, 'cameral' means chamber)"),
                 ("Who presides over each house?", "the " + key("Speaker") + " (elected by members) presides over the Lok Sabha; the " + key("Vice President") + " chairs the Rajya Sabha"),
                 ("What inspired India's parliamentary system?", "chiefly " + key("Britain's system") + ", together with India's own memory of the ancient republics (mahājanapadas) and village panchayats"))),
        tip("Federal spirit:", "the Rajya Sabha was created so a 'Council of States' could represent the states — part of India's federalism.")))
    s.append(card(2, "What Parliament does", "145 to 151",
        do("\U0001F4DC", "Answer about the functions of Parliament."),
        answers((("Name the four broad functions of Parliament.", key("constitutional functions") + ", " + key("lawmaking") + ", " + key("executive accountability") + " and " + key("financial accountability")),
                 ("What is the difference between a bill and an act?", "a " + key("bill") + " is a draft of a proposed law; once passed by Parliament and given the President's assent it becomes an " + key("act")),
                 ("How does Parliament hold the executive accountable?", "through the " + key("Question Hour") + ", when MPs question ministers, and through committees that make ministries explain their actions"),
                 ("What is a Money Bill?", "a bill on " + key("financial matters") + " (like taxation and borrowing) that can be introduced " + key("only in the Lok Sabha") + ", on the President's recommendation"))),
        tip("A real example:", "the Right to Education (RTE) Act, 2009 grew from Article 21A and shows a bill's long journey into a law.")))
    s.append(card(3, "Executive, judiciary and the states", "151 to 159",
        do("⚖️", "Answer about the other organs and the state level."),
        answers((("Who makes up the Union Executive?", "the " + key("President") + ", the " + key("Vice President") + ", and the " + key("Council of Ministers headed by the Prime Minister")),
                 ("Who is the real head of the executive?", "the " + key("Prime Minister") + " (de facto); the President is the nominal head who appoints the PM — the leader of the majority in the Lok Sabha"),
                 ("What is the role of the Judiciary?", "to " + key("interpret and apply laws") + " and act as " + key("custodian of the Constitution") + ", checking that the legislature and executive stay within it"),
                 ("What are the Union, State and Concurrent Lists?", "subjects on which only the " + key("Union") + ", only the " + key("State") + ", or " + key("both") + " may make laws; if the Union legislates on a Concurrent subject, the state must follow"),
                 ("What is a state legislature called?", "the " + key("Vidhan Sabha") + " (Legislative Assembly); some states also have a " + key("Vidhan Parishad") + " (Legislative Council)"))),
        tip("Checks and balances:", "the legislature, executive and judiciary check one another so that no single organ becomes too powerful.")))
    s.append(card(4, "Match the organ to its work", "161",
        do("\U0001F9E9", "Match each organ or officer with its role, then answer the questions."),
        match([("", "Legislature"), ("", "Executive"), ("", "Judiciary"), ("", "Speaker"), ("", "Vice President")],
              [("", "Makes the laws"), ("", "Implements the laws"), ("", "Interprets laws and guards the Constitution"), ("", "Presides over the Lok Sabha"), ("", "Chairs the Rajya Sabha")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("Why did the Constitution make the Executive responsible to the Legislature? (Q3)", "so the government stays " + key("answerable to the people's representatives") + " and must justify its actions — keeping power in check"),
                 ("What is the role of the Judiciary, and why must it be independent? (Q10)", "it " + key("interprets laws and protects the Constitution") + "; an independent judiciary can check unfair laws or actions without pressure"))),
        own("Questions 1, 2, 4, 5, 6, 7, 8 and 9 (your state's representatives, the 'voice of the people', why a bicameral system, tracking a bill, a model-Parliament skit, the Women's Reservation Bill, the impact of disruptions, and questions for your MP/MLA) are for your own research and activities.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The factors of production", "164 to 166",
        do("\U0001F3ED", "Answer about the inputs that make goods and services."),
        answers((("What are 'factors of production'?", "the " + key("resources or inputs") + " used to produce goods and services — businesses combine them to make a final product"),
                 ("Name the four factors of production.", key("land") + ", " + key("labour") + ", " + key("capital") + " and " + key("entrepreneurship")),
                 ("What does 'land' mean in economics?", "not just geographical land but all " + key("natural resources") + " — soil, forests, water, air, sunlight, minerals, oil and natural gas"),
                 ("What is labour?", "the " + key("physical and mental effort") + " used in production — by carpenters, farmers, teachers, doctors and others"))),
        tip("A fifth helper:", "technology is a facilitator that lets enterprises produce more goods with the same or fewer inputs.")))
    s.append(card(2, "Human capital and its facilitators", "166 to 171",
        do("\U0001F9D1‍\U0001F3EB", "Answer about people as a resource."),
        answers((("What is the difference between labour and human capital?", key("labour") + " is the effort itself; " + key("human capital") + " is the specialised skills, knowledge and expertise that make that labour better"),
                 ("What are the facilitators of human capital?", key("education and training") + ", " + key("healthcare") + ", and " + key("social and cultural influences") + " (like Japan's kaizen or 'continuous improvement')"),
                 ("What is India's 'demographic dividend'?", "the benefit of having a " + key("large young, working population") + " — about 65% of Indians are under 35 — who can grow the economy if given education and skills"),
                 ("Give an example of India's ancient skill heritage.", key("stitched shipbuilding") + " (planks sewn with cords, over 2000 years old) and the " + key("śhilpa śhāstras") + ", ancient texts of design"))),
        tip("Work as worship:", "generations of temple sculptors pursued excellence, treating their craft as an offering — a blend of kalā (art) and vidyā (knowledge).")))
    s.append(card(3, "Capital, entrepreneurship and technology", "172 to 181",
        do("\U0001F4A1", "Answer about capital, entrepreneurs and technology."),
        answers((("What is capital?", key("money plus human-made resources") + " — machinery, tools, vehicles, computers, shops and factories — used to produce goods and services"),
                 ("Where do businesses get capital?", "from " + key("personal savings, family and friends") + ", " + key("bank loans") + " (paid back with interest), and large firms raise money from the public through the " + key("stock market")),
                 ("What is an entrepreneur?", "a person who has an " + key("idea, takes risks") + ", gathers the other factors of production and works to make a new enterprise succeed — like " + key("J.R.D. Tata")),
                 ("How does technology help production?", "it is the " + key("application of scientific knowledge") + " — tools like UPI, GPS and online courses (SWAYAM) make work easier and remove geographic barriers"),
                 ("What is Corporate Social Responsibility (CSR)?", "businesses addressing " + key("social and environmental concerns") + "; India was the first nation to make a CSR law (2014), requiring firms to spend 2% of profits on it"))),
        tip("Use resources wisely:", "producers must reduce waste and pollution and use natural resources sustainably, so future generations can meet their needs too.")))
    s.append(card(4, "Match the factor of production", "182, 183",
        do("\U0001F9E9", "Match each factor with what it means, then answer the questions."),
        match([("", "Land"), ("", "Labour"), ("", "Capital"), ("", "Entrepreneurship"), ("", "Technology")],
              [("", "Natural resources — soil, water, minerals"), ("", "Physical and mental effort of people"), ("", "Money and machines used to produce"), ("", "Starting an enterprise and taking risks"), ("", "Applying scientific knowledge (an enabler)")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("How does human capital differ from physical capital? (Q2)", key("human capital") + " is people's skills, knowledge and health; " + key("physical capital") + " is machines, tools and buildings"),
                 ("How do education and skill training affect human capital? (Q7)", "they " + key("raise skills and productivity") + "; education gives knowledge and training gives hands-on practice, so they " + key("complement each other")))),
        own("Questions 1, 3, 4, 5, 6, 8, 9 and 10 (classifying the factors, technology and skills, a skill you would learn, whether entrepreneurship is the 'driving force', technology replacing labour, a steel-bottle business, interviewing an entrepreneur, and thinking like Ratna) are for your own reasoning and activities.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Natural Resources and Their Use.pdf",
         title="Natural Resources and Their Use", unit="Exploring Society &middot; India and the World: Land and the People", build=ch1),
    dict(number=2, file="02 - Reshaping India's Political Map.pdf",
         title="Reshaping India’s Political Map", unit="Exploring Society &middot; Tapestry of the Past", build=ch2),
    dict(number=3, file="03 - The Rise of the Marathas.pdf",
         title="The Rise of the Marathas", unit="Exploring Society &middot; Tapestry of the Past", build=ch3),
    dict(number=4, file="04 - The Colonial Era in India.pdf",
         title="The Colonial Era in India", unit="Exploring Society &middot; Tapestry of the Past", build=ch4),
    dict(number=5, file="05 - Universal Franchise and India's Electoral System.pdf",
         title="Universal Franchise and India’s Electoral System", unit="Exploring Society &middot; Governance and Democracy", build=ch5),
    dict(number=6, file="06 - The Parliamentary System - Legislature and Executive.pdf",
         title="The Parliamentary System: Legislature and Executive", unit="Exploring Society &middot; Governance and Democracy", build=ch6),
    dict(number=7, file="07 - Factors of Production.pdf",
         title="Factors of Production", unit="Exploring Society &middot; Economic Life Around Us", build=ch7),
]

SOLUTIONS = CHAPTERS
