"""Class 10 Social Science — "Democratic Politics II" (Civics, English):
illustrated solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT chapter PDFs (jess4 series, Reprint 2026-27) that were downloaded and read.
The chapter text and the end-of-chapter "Exercises" are the source of truth.
Questions that ask for the student's own opinion, discussion, cartoon reading,
survey, map or project work are marked own(...) instead of inventing an answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Belgium and Sri Lanka", "2 to 5",
        do("\U0001F30D", "Answer about two democracies and how they handled power-sharing."),
        answers((("What is Belgium's ethnic make-up?", "about " + key("59 per cent Dutch-speaking") + " (Flemish region), " + key("40 per cent French-speaking") + " (Wallonia) and " + key("1 per cent German-speaking") + "; in Brussels 80 per cent speak French and 20 per cent Dutch"),
                 ("What were Sri Lanka's two main social groups?", "the " + key("Sinhala-speakers (74 per cent)") + ", mostly Buddhist, and the " + key("Tamil-speakers (18 per cent)") + ", mostly Hindu or Muslim — split into Sri Lankan Tamils and Indian Tamils"),
                 ("What is majoritarianism, and how did Sri Lanka practise it?", "the belief that the " + key("majority community should rule as it wishes") + "; Sri Lanka made " + key("Sinhala the only official language") + " (1956), favoured Sinhalas in jobs and university, and fostered Buddhism"),
                 ("How did Belgium deal with its differences?", "its leaders " + key("amended the constitution four times (1970-93)") + " so that Dutch and French ministers are equal at the centre, powers went to the regions, and Brussels and the communities got their own governments"))),
        tip("Two opposite results:", "Belgium accommodated its communities and stayed united; Sri Lanka's majoritarianism alienated the Tamils and led to a civil war that ended only in 2009.")))
    s.append(card(2, "Why power sharing is desirable", "6 to 8",
        do("⚖️", "Answer about the two sets of reasons for sharing power."),
        answers((("What is a prudential reason for power sharing?", "it " + key("reduces conflict") + " between social groups and ensures the " + key("stability of the political order") + " — tyranny of the majority harms the minority and the majority alike"),
                 ("What is the moral reason for power sharing?", "power sharing is the " + key("very spirit of democracy") + "; people have a right to be consulted on how they are governed, and a legitimate government lets citizens share a stake in the system"),
                 ("What is the difference between prudential and moral reasons?", key("prudential reasons") + " stress the better outcomes power sharing brings; " + key("moral reasons") + " treat the act of sharing power as valuable in itself"))),
        tip("Remember the pair:", "prudential = practical gains (less conflict, more stability); moral = right in principle (democracy means sharing power with those it affects).")))
    s.append(card(3, "Forms of power-sharing", "8 to 9",
        do("\U0001F5FA️", "Answer about the common forms of power sharing."),
        answers((("What is horizontal power sharing?", "power shared among the " + key("legislature, executive and judiciary") + " at the same level, with a system of " + key("checks and balances") + " so no organ has unlimited power"),
                 ("What is vertical power sharing?", "power shared among " + key("different levels of government") + " — the Union, the States and local bodies — known as the " + key("federal division of power")),
                 ("How is power shared among social groups?", "through arrangements like the " + key("'community government' in Belgium") + " and " + key("reserved constituencies") + " for weaker sections and women, giving diverse groups a fair share"),
                 ("How do political parties and pressure groups share power?", "through free " + key("competition among parties") + "; two or more parties may form an alliance and run a " + key("coalition government") + ", and interest groups influence decisions too"))),
        tip("Horizontal vs vertical:", "horizontal = among organs at the same level; vertical = among higher and lower levels of government.")))
    s.append(card(4, "Exercises: the big questions", "10 to 12",
        do("\U0001F4DD", "Answer the main exercise questions."),
        answers((("State one prudential and one moral reason for power sharing. (Q2)", "prudential: giving power to " + key("panchayats reduces corruption") + " and increases efficiency; moral: reserved seats let weaker sections " + key("share in governance") + " as equal citizens"),
                 ("Three students drew conclusions — whose is right? (Q3)", key("Ouseph") + " is right: every society needs some form of power sharing even if it is small or has no social divisions; it is the spirit of democracy, not only a cure for divisions"),
                 ("Is the Merchtem mayor's ban on French in keeping with Belgium's spirit? (Q4)", "No — Belgium's model " + key("respects every language community") + "; banning French goes against its idea of accommodation and equal respect, so the ban is against that spirit"),
                 ("Pick a prudential reason from the panchayat passage. (Q5)", "giving power to panchayats is a way to " + key("reduce corruption and increase administrative efficiency") + " when people control their own schemes"))),
        own("The newspaper-clippings activity (classifying ongoing conflicts and finding which are power-sharing disputes) is for your own group project.")))
    s.append(card(5, "Exercises: choose the right option", "10 to 12",
        do("\U0001F9E9", "Pick the correct option, then match the forms of power sharing."),
        answers((("Which arguments favour power sharing? A-reduces conflict, B-less arbitrariness, C-delays decisions, D-accommodates diversity, E-instability, F-people's participation, G-undermines unity (Q6)", "option " + key("(a) A, B, D and F") + " — these four are the arguments in favour"),
                 ("Which statements about Belgium and Sri Lanka are correct? (Q7)", "option " + key("(d) B, C and D") + " — Belgium's Dutch majority did NOT impose domination (A is wrong)"),
                 ("A: power sharing is good for democracy. B: it reduces conflict between groups. (Q9)", "option " + key("(b) — both A and B are true")))),
        match([("", "Shared among organs of government"), ("", "Shared among levels of government"), ("", "Shared by different social groups"), ("", "Shared by two or more parties")],
              [("", "Separation of powers"), ("", "Federal government"), ("", "Community government"), ("", "Coalition government")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Q8 match answer:", "1-B (separation of powers), 2-D (federal government), 3-A (community government), 4-C (coalition government).")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "What is federalism?", "14 to 15",
        do("\U0001F3DB️", "Answer about the meaning and features of federalism."),
        answers((("What is federalism?", "a system in which power is " + key("divided between a central authority and constituent units") + " (states); usually there are two levels of government, each enjoying its power independently of the other"),
                 ("What are 'coming together' and 'holding together' federations?", "'" + key("coming together") + "' — independent states unite (USA, Switzerland, Australia), states strong and equal; '" + key("holding together") + "' — a big country divides power (India, Spain, Belgium), centre more powerful"),
                 ("Name two key features of federalism.", "there are " + key("two or more tiers of government") + "; each tier's jurisdiction is " + key("specified in the constitution") + " and cannot be changed by one level alone; courts settle disputes"),
                 ("How is a federal system different from a unitary one?", "in a " + key("unitary") + " system the central government can order the sub-units, which are subordinate; in a " + key("federal") + " system the centre cannot order the states, which have their own powers"))),
        tip("Dual objective:", "federalism tries to safeguard the unity of the country while also accommodating regional diversity — it needs mutual trust and an agreement to live together.")))
    s.append(card(2, "What makes India a federal country?", "16 to 18",
        do("\U0001F1EE\U0001F1F3", "Answer about India's three lists and special features."),
        answers((("What are the three lists of the Constitution?", "the " + key("Union List") + " (defence, foreign affairs, banking — only the Union legislates), the " + key("State List") + " (police, trade, agriculture — only States legislate), and the " + key("Concurrent List") + " (education, forests, marriage — both can)"),
                 ("Who decides if Union and State laws on a Concurrent subject clash?", "the law made by the " + key("Union Government prevails")),
                 ("Who legislates on 'residuary' subjects?", "the " + key("Union Government") + " — subjects like computer software that fall in none of the three lists"),
                 ("How can the sharing of powers be changed?", "not by Parliament alone — a change must be passed by " + key("both Houses with a two-thirds majority") + " and then " + key("ratified by at least half the States")))),
        tip("Unequal powers:", "as a 'holding together' federation, India's states do not all have identical powers — States like Nagaland, Mizoram and Assam enjoy special status under Article 371.")))
    s.append(card(3, "How is federalism practised?", "19 to 27",
        do("\U0001F5E3️", "Answer about linguistic states, language policy and local government."),
        answers((("Why were linguistic States created?", "so that people who " + key("spoke the same language") + " lived in the same State; feared at first, it actually made the country " + key("more united") + " and administration easier"),
                 ("What is India's language policy?", "no language is the national language; " + key("Hindi is the official language") + " with 21 other Scheduled Languages protected; " + key("English continues") + " alongside Hindi, and Hindi is not imposed on any State"),
                 ("What is decentralisation?", "taking power " + key("away from Central and State governments") + " and giving it to " + key("local government") + ", because many problems are best settled where people live"),
                 ("What did the 1992 amendment do for local government?", "made " + key("regular elections mandatory") + ", " + key("reserved seats for SC, ST, OBC and one-third for women") + ", set up a State Election Commission, and required States to share powers and revenue"))),
        tip("The three tiers:", "gram panchayat (village, with gram sabha) → panchayat samiti / block → zilla parishad (district); towns have municipalities, big cities municipal corporations led by a mayor.")))
    s.append(card(4, "Exercises: explain and fill in", "27 to 28",
        do("\U0001F4DD", "Answer the main exercise questions."),
        answers((("Main difference between federal and unitary government (Q4)", "in a " + key("federal") + " system power is divided between centre and states and each is independent; in a " + key("unitary") + " system the centre is supreme and can override the sub-units"),
                 ("Two differences in local government before and after 1992 (Q5)", "before: elections were " + key("not held regularly") + " and bodies had " + key("no powers or resources") + "; after: elections are regular, seats are reserved, and powers and revenue are shared"),
                 ("Fill in the blanks about the USA and India (Q6)", "the USA is a " + key("'coming together'") + " federation, States are " + key("strong") + " vis-à-vis the centre; India is a " + key("'holding together'") + " federation where the " + key("Central") + " government has more powers"))),
        own("Q1 (locate States on a map), Q2 (shade federal countries), Q3 (compare India and Belgium) and Q7 (three reactions to language policy) are map and discussion activities for your own work.")))
    s.append(card(5, "Exercises: choose and group", "27 to 28",
        do("\U0001F9E9", "Pick the right option and group the subjects under the three lists."),
        answers((("The distinguishing feature of a federal government is (Q8)", "option " + key("(d)") + " — governmental power is divided between different levels of government"),
                 ("Group the subjects under the three lists (Q9)", "Union: " + key("Defence, Banking, Communications") + "; State: " + key("Police, Agriculture, Trade") + "; Concurrent: " + key("Education, Forests, Marriages")),
                 ("Which pair is NOT correctly matched? (Q10)", "option " + key("(d)") + " — Local governments / Residuary powers is wrong; residuary powers belong to the Central government"),
                 ("Which statements are correct? (Q12)", "option " + key("(c) A and B only") + " — Sri Lanka is not a federation and India is still a federation"))),
        match([("", "Union of India"), ("", "State"), ("", "Municipal Corporation"), ("", "Gram Panchayat")],
              [("", "Prime Minister"), ("", "Governor"), ("", "Mayor"), ("", "Sarpanch")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Q11 match answer:", "1-A (Prime Minister), 2-C (Governor), 3-D (Mayor), 4-B (Sarpanch) — option (c).")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Gender and politics", "30 to 35",
        do("♀️", "Answer about gender division and women in politics."),
        answers((("Is gender division based on biology?", "no — it is based on " + key("social expectations and stereotypes") + ", seen in the " + key("sexual division of labour") + " where women are expected to do housework and men the work outside"),
                 ("In what ways are women in India disadvantaged?", "a lower " + key("literacy rate (54 per cent vs 76 per cent)") + ", fewer in higher studies, " + key("lower wages for equal work") + " despite the Equal Remuneration Act 1976, sex-selective abortion, and violence"),
                 ("What is the status of women in India's legislatures?", "very low — women were " + key("14.36 per cent of the Lok Sabha in 2019") + " and under " + key("5 per cent in State assemblies") + "; India is among the bottom group of nations"),
                 ("How has women's representation been improved?", "by reserving " + key("one-third of seats in panchayats and municipalities") + "; the " + key("Women's Reservation Act, 2023") + " (Nari Shakti Vandan Adhiniyam) provides 33 per cent reservation in the Lok Sabha and State assemblies"))),
        tip("A political gain:", "women's issues got attention only once gender inequality was raised in politics — proof that disadvantaged groups benefit when a social division becomes a political issue.")))
    s.append(card(2, "Religion, communalism and secularism", "36 to 38",
        do("\U0001F54A️", "Answer about religion in politics and the secular state."),
        answers((("What is communalism?", "using religion in politics in " + key("exclusive and partisan terms") + " — treating one religion as superior and pitting its followers against another, based on the idea that religion is the chief basis of social community"),
                 ("What forms can communalism take?", "everyday " + key("religious prejudices and stereotypes") + "; a quest for " + key("political dominance") + " of one's community; " + key("mobilisation on religious lines") + "; and, at its worst, " + key("communal violence and riots")),
                 ("What is a secular state?", "a state with " + key("no official religion") + ", which gives " + key("freedom to profess, practise and propagate") + " any religion or none, and prohibits discrimination on religious grounds"),
                 ("Can the Indian state intervene in religion?", "yes — it may step in to " + key("ensure equality within religious communities") + ", for example by " + key("banning untouchability")))),
        tip("Necessary but not sufficient:", "a secular constitution alone cannot defeat communalism — prejudice must be countered in everyday life and religion-based mobilisation countered in politics.")))
    s.append(card(3, "Caste and politics", "38 to 43",
        do("\U0001FA9C", "Answer about caste in India and its link with politics."),
        answers((("Why is the caste system special to India?", "because " + key("hereditary occupational division was sanctioned by rituals") + ", with castes marrying within the group and excluding and discriminating against 'outcaste' groups through untouchability"),
                 ("How do caste inequalities still continue?", "most people still " + key("marry within their caste") + ", untouchability has not fully ended, 'upper' castes are over-represented among the urban middle class, and caste stays " + key("linked to economic status")),
                 ("How does caste take forms in politics?", "parties weigh the " + key("caste composition") + " when choosing candidates, make " + key("appeals to caste sentiment") + ", and universal franchise brought new consciousness among lower castes"),
                 ("Give two reasons caste alone cannot decide elections.", "no constituency has a " + key("clear majority of one caste") + ", so parties need several; and " + key("no party wins all the votes") + " of any one caste, while ruling MPs often lose"))),
        tip("Both ways:", "caste shapes politics, but politics also shapes caste — caste politics has helped Dalits and OBCs gain access to power, yet caste-only politics can divert attention from poverty and development.")))
    s.append(card(4, "Exercises: the big questions", "44 to 45",
        do("\U0001F4DD", "Answer the main exercise questions."),
        answers((("Different forms of communal politics with examples (Q2)", "everyday " + key("prejudice") + " (jokes, stereotypes); seeking " + key("political dominance") + " of one's community; " + key("mobilisation on religious lines") + " using sacred symbols; and " + key("communal riots") + ", as at the Partition"),
                 ("How are caste inequalities still continuing? (Q3)", "marriage within caste, lingering " + key("untouchability") + ", 'upper'-caste dominance of good jobs, and caste still tied to " + key("economic status") + " (SC/ST poorest, upper castes best off)"),
                 ("Two reasons caste alone cannot decide results (Q4)", "no constituency has a " + key("single-caste majority") + ", and " + key("no party wins every vote") + " of a caste; voters also weigh party, leaders and the government's record"),
                 ("Two constitutional provisions that make India secular (Q6)", "there is " + key("no official religion") + ", and the Constitution gives " + key("freedom to profess, practise and propagate") + " any religion while banning religious discrimination"))),
        own("Q1 (aspects where women are disadvantaged) can be drawn from the chapter; the time-use survey and 'ideal woman' discussion are for your own work.")))
    s.append(card(5, "Exercises: choose the right option", "44 to 45",
        do("\U0001F9E9", "Pick the correct option, then match the terms."),
        answers((("'Gender division' usually refers to (Q7)", "option " + key("(b)") + " — the unequal roles assigned by society to men and women"),
                 ("In India seats are reserved for women in (Q8)", "option " + key("(d)") + " — Panchayati Raj bodies"),
                 ("Which statements describe communal politics? (Q9)", "option " + key("(c) A and C") + " — one religion is superior, and followers of a religion form one community"),
                 ("Which statement about the Constitution is wrong? (Q10)", "option " + key("(b)") + " — it does NOT give official status to any one religion"),
                 ("Social divisions based on ___ are peculiar to India. (Q11)", key("caste")))),
        match([("", "Believes in equal rights for women and men"), ("", "Says religion is the basis of community"), ("", "Thinks caste is the basis of community"), ("", "Does not discriminate on religion")],
              [("", "Feminist"), ("", "Communalist"), ("", "Casteist"), ("", "Secularist")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Q12 match answer:", "1-B (Feminist), 2-A (Communalist), 3-D (Casteist), 4-C (Secularist) — option (b).")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Why do we need political parties?", "47 to 50",
        do("\U0001F5F3️", "Answer about what parties are and what they do."),
        answers((("What is a political party?", "a group of people who come together to " + key("contest elections and hold power") + " in the government, agreeing on policies and programmes to promote the collective good"),
                 ("What are the three components of a party?", "the " + key("leaders") + ", the " + key("active members") + " and the " + key("followers")),
                 ("Name some functions parties perform.", "they " + key("contest elections") + ", put forward " + key("policies and programmes") + ", " + key("make laws") + ", form and run " + key("governments") + ", act as the " + key("opposition") + ", shape public opinion and give people access to welfare schemes"),
                 ("Why are parties a necessary condition for democracy?", "without them every candidate would be independent, " + key("no one would be responsible") + " for running the whole country, and large societies need parties to gather views and form a responsible government"))),
        tip("Partisanship:", "a party stands for a 'part' of society — it is known by which part it represents, which policies it supports and whose interests it upholds.")))
    s.append(card(2, "How many parties should we have?", "50 to 52",
        do("\U0001F522", "Answer about party systems around the world."),
        answers((("What is a one-party system?", "a system where " + key("only one party is allowed") + " to control the government, as the Communist Party in China; it is " + key("not a democratic option")),
                 ("What is a two-party system?", "power usually " + key("changes between two main parties") + ", as in the " + key("USA and the UK") + "; other parties may win a few seats only"),
                 ("What is a multiparty system?", "several parties compete and more than two can come to power " + key("on their own or in alliance") + "; India has a multiparty system, often forming " + key("coalition governments")),
                 ("Can a country simply choose its party system?", "no — a party system " + key("evolves over a long time") + " from a society's social and regional divisions and its history; India's diversity led naturally to a multiparty system"))),
        tip("Alliance or front:", "when several parties join to contest elections and win power together it is called an alliance or front — in 2004 India had the NDA, the UPA and the Left Front.")))
    s.append(card(3, "National parties and challenges", "53 to 60",
        do("⚠️", "Answer about recognised parties and the problems they face."),
        answers((("What is a 'recognised' national party?", "one that the Election Commission gives a reserved symbol; a party securing at least " + key("6 per cent of votes in Lok Sabha or assembly elections in four States") + " and winning " + key("four Lok Sabha seats") + " — there are six national parties (2023)"),
                 ("What are the four challenges political parties face?", "a lack of " + key("internal democracy") + ", " + key("dynastic succession") + ", the growing role of " + key("money and muscle power") + ", and a failure to " + key("offer a meaningful choice") + " to voters"),
                 ("What is the anti-defection law?", "a constitutional amendment under which an MLA or MP who " + key("changes parties loses the seat") + " — it cut defection but made dissent harder"),
                 ("Name some suggested reforms for parties.", "a law to " + key("regulate parties' internal affairs") + ", a mandatory " + key("one-third tickets to women") + ", " + key("state funding of elections") + ", plus public pressure and good people joining politics"))),
        tip("Two existing reforms:", "candidates must file an affidavit on their property and criminal cases, and parties must hold organisational elections and file income-tax returns.")))
    s.append(card(4, "Exercises: the big questions", "61 to 62",
        do("\U0001F4DD", "Answer the main exercise questions."),
        answers((("What is a political party? (Q4)", "a group of people who come together to " + key("contest elections and hold power") + ", agreeing on policies to promote the collective good"),
                 ("Characteristics of a political party (Q5)", "it has " + key("leaders, active members and followers") + ", agrees on " + key("policies and programmes") + ", and stands for a part of society (partisanship)"),
                 ("Various challenges faced by parties (Q2)", "lack of " + key("internal democracy") + ", " + key("dynastic succession") + ", " + key("money and muscle power") + ", and failing to offer a meaningful choice"),
                 ("Fill in the blank (Q6)", "a group of people who come together to contest elections and hold power is called a " + key("political party")))),
        own("Q1 (functions of parties) and Q3 (reforms) are answered in the cards above; the Muhammad Yunus passage (Q11) asks for your own opinion and discussion.")))
    s.append(card(5, "Exercises: choose the right option", "61 to 62",
        do("\U0001F9E9", "Pick the correct option, then match the parties to their alliance."),
        answers((("Founder of the Bahujan Samaj Party (Q8)", "option " + key("(A) Kanshi Ram")),
                 ("Guiding philosophy of the Bharatiya Janata Party (Q9)", "option " + key("(C) Integral humanism")),
                 ("Which statements on parties are correct? (Q10)", "option " + key("(b) A and B") + " — parties enjoy little trust and are often hit by scandals; C is wrong (parties ARE needed to run governments)"))),
        match([("", "Congress Party"), ("", "Bharatiya Janata Party"), ("", "Communist Party of India (Marxist)"), ("", "Telugu Desam Party")],
              [("", "United Progressive Alliance"), ("", "National Democratic Alliance"), ("", "Left Front"), ("", "State party")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Q7 match answer:", "1-C (UPA), 2-A (NDA), 3-D (Left Front), 4-B (State party) — option (c).")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "How do we assess democracy?", "64 to 66",
        do("\U0001F50D", "Answer about judging the outcomes of democracy."),
        answers((("Why is democracy a better form of government?", "it " + key("promotes equality") + ", enhances the " + key("dignity of the individual") + ", improves the " + key("quality of decision-making") + ", provides a way to " + key("resolve conflicts") + " and allows room to correct mistakes"),
                 ("Is a democratic government less efficient?", "it is slower because it is based on " + key("deliberation and negotiation") + ", but its decisions are " + key("more acceptable and effective") + " — the cost of time is worth it"),
                 ("What is transparency?", "that a citizen has the " + key("right and the means to examine") + " how a decision was taken and whether correct procedures were followed"),
                 ("Why is a democratic government the most legitimate?", "it may be slow or imperfect, but it is the " + key("people's own government") + " — chosen by them — which is why democracy enjoys overwhelming support worldwide"))),
        tip("A form of government:", "democracy only creates the conditions for good outcomes — citizens must take advantage of those conditions to achieve their goals.")))
    s.append(card(2, "Economic growth and inequality", "67 to 69",
        do("\U0001F4B0", "Answer about democracy's economic record."),
        answers((("Does democracy guarantee economic growth?", "no — between 1950 and 2000 dictatorships had a " + key("slightly higher growth rate") + ", but among poor countries the difference is " + key("negligible") + ", so democracy need not lag behind"),
                 ("Why should we still prefer democracy despite this?", "because the growth gap is small and democracy has " + key("several other positive outcomes") + " — dignity, legitimacy and the handling of conflict"),
                 ("Are democracies good at reducing inequality?", "not very — political equality (one-person-one-vote) exists alongside " + key("growing economic inequality") + ", with a few ultra-rich taking a large share while the poor struggle"))),
        tip("Political vs economic:", "democracies are based on political equality, but that has not automatically produced economic equality — reducing it remains a real challenge.")))
    s.append(card(3, "Diversity, dignity and freedom", "69 to 72",
        do("\U0001F91D", "Answer about social harmony and individual dignity."),
        answers((("Under what conditions do democracies accommodate diversity?", "the " + key("majority must work with the minority") + ", not simply rule by majority opinion; and " + key("rule by majority must not become rule by one majority community") + " of religion, race or language"),
                 ("How does democracy promote the dignity of women?", "it has made " + key("respect and equal treatment of women") + " a recognised principle, giving women a " + key("legal and moral basis") + " to struggle against what is now unacceptable"),
                 ("How has democracy helped disadvantaged castes?", "it has " + key("strengthened their claims") + " for equal status and opportunity; caste atrocities still occur but now " + key("lack moral and legal foundations")),
                 ("Why is people's complaining a sign of democracy's success?", "it shows citizens have the " + key("awareness and ability to expect more") + " and to examine power holders critically — it turns a subject into a " + key("citizen")))),
        tip("The exam never ends:", "as democracy passes one test it sets another — people keep raising new expectations, and that very dissatisfaction is a testimony to its success.")))
    s.append(card(4, "Exercises: the big questions", "73 to 74",
        do("\U0001F4DD", "Answer the main exercise questions."),
        answers((("How does democracy produce an accountable, responsive and legitimate government? (Q1)", "through " + key("regular free and fair elections") + ", open public debate, the " + key("right to information") + " and transparent procedures; it is legitimate because it is the " + key("people's own government")),
                 ("Conditions for accommodating social diversity (Q2)", "the " + key("majority must carry the minority along") + " (democracy is not only majority opinion), and " + key("majority rule must not mean one community's permanent rule")),
                 ("Identify the challenge: a temple ends separate entry for Dalits (Q4)", "the challenge of " + key("caste discrimination") + "; deepen democracy by firmly " + key("enforcing equality laws")),
                 ("Identify the challenge: farmers committing suicide (Q4)", "the challenge of " + key("economic distress") + "; help with fair prices, credit, insurance and other " + key("support for farmers")))),
        own("Q3 (support or oppose four assertions) and Q8 (what Nannu's RTI example shows) are for your own argument and discussion.")))
    s.append(card(5, "Exercises: choose the right option", "73 to 74",
        do("\U0001F9E9", "Pick the correct option for each question."),
        answers((("Democracies have successfully eliminated which of these? (Q5)", "option " + key("(D)") + " — the idea of political inequality (not conflict, economic inequality or differences of opinion)"),
                 ("Which is the odd one out — democracies need to ensure (Q6)", "option " + key("(C) majority rule") + " — democracy is far more than simple majority rule"),
                 ("Studies on inequality in democracy show that (Q7)", "option " + key("(B)") + " — inequalities exist in democracies"))),
        tip("Why these answers:", "one-person-one-vote removes political inequality; but conflict, economic inequality and social differences are not eliminated — and democracy means much more than just majority rule.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Power-sharing.pdf",
         title="Power-sharing", unit="Democratic Politics II &middot; Power Sharing", build=ch1),
    dict(number=2, file="02 - Federalism.pdf",
         title="Federalism", unit="Democratic Politics II &middot; Power Sharing", build=ch2),
    dict(number=3, file="03 - Gender, Religion and Caste.pdf",
         title="Gender, Religion and Caste", unit="Democratic Politics II &middot; Accommodating Social Diversity", build=ch3),
    dict(number=4, file="04 - Political Parties.pdf",
         title="Political Parties", unit="Democratic Politics II &middot; Democracy at Work", build=ch4),
    dict(number=5, file="05 - Outcomes of Democracy.pdf",
         title="Outcomes of Democracy", unit="Democratic Politics II &middot; Democracy at Work", build=ch5),
]

SOLUTIONS = CHAPTERS
