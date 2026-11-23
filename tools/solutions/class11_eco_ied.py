# -*- coding: utf-8 -*-
"""Class 11 Economics - "Indian Economic Development" (NCERT code keec1):
illustrated solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT chapter PDFs (keec101-keec108, Reprint 2026-27) that were downloaded and
read. The chapter "Exercises" are the source of truth; questions that depend on
the student's own survey, discussion, graph, map or project work are marked
own(...) instead of inventing an answer. This is a senior-secondary book, so the
answers are written in clear, exam-ready prose rather than for a young child.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The colonial economy and agriculture", "4 to 7",
        do("\U0001F3DB️", "Answer about the colonial economy and its agricultural sector."),
        answers((
            ("What was the focus of the colonial government's economic policies, and their impact? (Q1)", "they aimed at the " + key("protection and promotion of Britain's own economic interests") + " rather than India's development; they turned India into a " + key("supplier of raw materials") + " and a market for British finished goods, leaving her economy underdeveloped"),
            ("Name some economists who estimated India's per capita income in the colonial period. (Q2)", key("Dadabhai Naoroji") + ", William Digby, Findlay Shirras, " + key("V.K.R.V. Rao") + " and R.C. Desai; Rao's estimate was the most significant, and aggregate output grew " + key("less than two per cent") + " a year"),
            ("What were the main causes of India's agricultural stagnation? (Q3)", "the " + key("land settlement systems") + " (especially the zamindari system), under which profit went to " + key("zamindars, not cultivators") + "; plus low technology, lack of irrigation and negligible use of fertilisers"))),
        tip("A telling contrast:", "the French traveller Bernier called 17th-century Bengal richer than Egypt, yet two centuries of colonial rule left its agriculture stagnant.")))
    s.append(card(2, "Industry, de-industrialisation and foreign trade", "7 to 9",
        do("\U0001F3ED", "Answer about industry and foreign trade under colonial rule."),
        answers((
            ("Name some modern industries operating at the time of independence. (Q4)", key("cotton textile mills") + " (in Maharashtra and Gujarat), " + key("jute mills") + " (in Bengal), the iron and steel industry (" + key("TISCO, 1907") + "), and some sugar, cement and paper units"),
            ("What was the two-fold motive behind British de-industrialisation? (Q5)", "first, to reduce India to an " + key("exporter of cheap raw materials") + " for British industries; second, to make India a " + key("market for Britain's finished goods")),
            ("Were India's traditional handicrafts ruined under British rule? (Q6)", "yes - the " + key("world-famous handicrafts declined") + " with no modern industry to replace them, causing massive " + key("unemployment") + " and a demand that was then met by cheap British imports"),
            ("What is meant by the 'drain of Indian wealth'? (Q9)", "India's large " + key("export surplus brought no gold or silver") + " home; it was used to pay for the colonial office in Britain, British war expenses and imported invisibles"),
            ("What was the volume and direction of India's trade at independence? (Q15)", "India exported " + key("primary products") + " (silk, cotton, jute, indigo, sugar) and imported finished goods; there was a large export surplus, and more than half the trade was with " + key("Britain")))),
        tip("The Suez Canal:", "its opening in 1869 cut shipping costs and tightened Britain's control over India's foreign trade.")))
    s.append(card(3, "Demography, occupation and infrastructure", "9 to 12",
        do("\U0001F4CA", "Answer about population, work and infrastructure at independence."),
        answers((
            ("Which year marks India's demographic transition from the first to the second stage? (Q10)", key("1921") + " - before 1921 India was in the first stage of demographic transition; the second stage began after it"),
            ("When was India's first official census taken? (Q14)", "in " + key("1881") + ", after which a census was held every ten years"),
            ("Give a quantitative picture of India's demographic profile then. (Q11)", "overall literacy was " + key("under 16 per cent") + " (female literacy about seven per cent), infant mortality about " + key("218 per thousand") + ", and life expectancy only about " + key("32 years")),
            ("What were the features of the occupational structure? (Q12)", "agriculture employed about " + key("70-75 per cent") + " of the workforce, manufacturing about 10 per cent and services 15-20 per cent, with growing regional variation"),
            ("What did the British aim to achieve through infrastructure development? (Q7)", "not people's welfare but " + key("colonial interests") + " - moving the army, carrying raw materials to the ports, and maintaining law and order"))),
        tip("A costly railway:", "introduced in 1850, the railways broke geographical barriers but chiefly served British trade, so their social benefit was outweighed by the economic loss.")))
    s.append(card(4, "More exercises", "14",
        do("\U0001F4DD", "Answer the remaining chapter questions."),
        answers((
            ("Appraise the shortfalls of British industrial policy. (Q8)", "progress was slow and narrow (mostly cotton and jute), there was " + key("no capital-goods industry") + " to build further industry, and the public sector stayed confined to railways, power, communication and ports"),
            ("What were India's main economic challenges at independence? (Q13)", "an agrarian sector with " + key("surplus labour and low productivity") + ", an industrial sector needing modernisation, trade oriented to Britain, and widespread " + key("poverty and unemployment")),
            ("Were there any positive British contributions? (Q16)", "a few, though driven by selfish motives - the " + key("railways") + ", and some roads, ports, posts and the telegraph; the railways let people travel long distances and broke some barriers"))),
        own("The Suggested Additional Activities (comparing past and present consumption, old photographs of your town, a class debate on whether the zamindari system has truly ended, and future occupations) are for your own research and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Planning and its goals", "17 to 22",
        do("\U0001F5FA️", "Answer about why India planned and the goals of the plans."),
        answers((
            ("Define a plan. (Q1)", "a plan " + key("spells out how a nation's resources should be used") + ", with general goals and specific objectives to be reached in a set time; India's were " + key("five year plans")),
            ("Why did India opt for planning? (Q2)", "to build the nation on a " + key("mixed-economy") + " path combining socialism and capitalism, with the state leading in key sectors; the " + key("Planning Commission") + " was set up in 1950 with the PM as chair"),
            ("Why should plans have goals? (Q3)", "because resources are limited, so each plan must choose priorities; India's four goals were " + key("growth, modernisation, self-reliance and equity")),
            ("Explain 'growth with equity' as a planning objective. (Q8)", key("growth") + " raises the country's capacity to produce (a bigger GDP 'cake'), while " + key("equity") + " ensures its benefits reach the poor so everyone can meet basic needs"),
            ("Does modernisation conflict with employment generation? (Q9)", "it can - new " + key("technology can reduce the need for labour") + " even as it raises output; but modernisation also means social change, like equal rights for women"),
            ("Why did India need self-reliance? (Q10)", "to " + key("avoid dependence on imports") + ", especially of food, and to protect its new sovereignty from foreign interference"))),
        tip("Architect of planning:", "the statistician P.C. Mahalanobis shaped the Second Five Year Plan and is regarded as the architect of Indian planning.")))
    s.append(card(2, "Agriculture: land reforms and the Green Revolution", "22 to 27",
        do("\U0001F33E", "Answer about land reforms and the Green Revolution."),
        answers((
            ("What are High Yielding Variety (HYV) seeds? (Q4)", "specially bred " + key("seeds (mainly wheat and rice)") + " that give far more output, but need assured irrigation and the right amounts of fertiliser and pesticide"),
            ("What is marketed (marketable) surplus? (Q5)", "the part of farm produce that is " + key("sold in the market") + " rather than consumed by the farmers themselves"),
            ("Explain the land reforms in the agriculture sector. (Q6)", "two main steps: " + key("abolition of intermediaries") + " (zamindars) to make tillers the owners, and " + key("land ceilings") + " to cap how much one person could hold; they worked best in Kerala and West Bengal"),
            ("What was the Green Revolution and how did it benefit farmers? (Q7)", "the big rise in food-grain output from " + key("HYV seeds") + "; it made India " + key("self-sufficient in food") + ", lowered food prices for the poor, and let the government build buffer stocks"),
            ("How did the Green Revolution help build food stocks? (Q13)", "the large " + key("marketed surplus") + " of wheat and rice let the government " + key("procure and store grain") + ", to be used in times of shortage"),
            ("Why did 65 per cent still depend on agriculture till 1990? (Q15)", "because the " + key("industry and service sectors did not absorb") + " the surplus farm workers - many economists call this a failure of the 1950-90 policies"))),
        tip("A risk made safe:", "subsidised inputs and cheap loans let small farmers share the gains, so the Green Revolution did not end up favouring only big farmers.")))
    s.append(card(3, "Industry, trade and the public sector", "27 to 33",
        do("\U0001F3ED", "Answer about industrial policy, trade and the public sector."),
        answers((
            ("Why was the public sector given a leading role in industry? (Q12)", "at independence private industrialists " + key("lacked the capital") + " and the market was small; on socialist lines the state took the " + key("'commanding heights' of the economy")),
            ("Were public sector undertakings worth it despite losses? (Q16)", "they built a " + key("diversified industrial base") + " and essential infrastructure, but many ran at a " + key("loss") + ", draining resources - so the state is urged to leave areas the private sector can manage"),
            ("How does import substitution protect domestic industry? (Q17)", "by replacing imports with home production, using " + key("tariffs") + " (taxes that make imports costly) and " + key("quotas") + " (limits on import quantity) to shield local firms from foreign competition"),
            ("How was the private sector regulated under IPR 1956? (Q18)", "industries were split into " + key("three categories") + ", and private firms needed a " + key("licence") + " to start, expand or diversify - a system used to steer industry to backward regions"))),
        tip("The permit-licence raj:", "big firms often took licences just to block rivals, and protection removed the incentive to improve quality - problems that led to the 1991 reforms.")))
    s.append(card(4, "Match the terms, then answer", "34, 35",
        do("\U0001F9E9", "Match each term with its meaning (Q19), then answer the remaining questions."),
        match([("", "Prime Minister"), ("", "Gross Domestic Product"), ("", "Quota"), ("", "Land Reforms"), ("", "HYV Seeds"), ("", "Subsidy")],
              [("", "Chairperson of the Planning Commission"), ("", "Money value of all final goods in a year"), ("", "Quantity of goods that can be imported"), ("", "Improvements to raise farm productivity"), ("", "Seeds that give a large output"), ("", "Money the government gives for production")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        answers((
            ("What is the sectoral composition of an economy? Must services contribute the most? (Q11)", "it is the " + key("share of agriculture, industry and services") + " in GDP; services contributing the most is typical of developed nations, but it is " + key("not necessary") + " - healthy growth of all sectors matters"),
            ("Are agricultural subsidies useful despite burdening government finances? (Q14)", "they were " + key("needed to get farmers to adopt") + " risky new technology; some say they should now be " + key("phased out") + " as they burden finances and help the fertiliser industry and big farmers, while others say poor farmers still need them"))),
        own("The Suggested Additional Activities (pie charts of GDP and the occupational structure, and a class debate on public sector undertakings) are for your own charts and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The 1991 crisis and the reforms", "39 to 41",
        do("\U0001F4B8", "Answer about the 1991 crisis and why reforms were introduced."),
        answers((
            ("Why were reforms introduced in India? (Q1)", "because of a 1991 " + key("balance-of-payments crisis") + " - foreign exchange reserves fell to barely a fortnight's imports, prices were rising, and India could not repay foreign debt; it borrowed from the " + key("World Bank and IMF") + " and launched the New Economic Policy"),
            ("What is meant by devaluation of the rupee? (Q5)", "officially " + key("lowering the rupee's value") + " against foreign currencies (done in 1991), which raised the inflow of foreign exchange and made exports cheaper"),
            ("What are quantitative restrictions? (Q8)", key("limits on the quantity") + " of goods that may be imported or exported (quotas); the reforms removed most of these"),
            ("Why are tariffs imposed? (Q7)", "a tariff is a " + key("tax on imports") + "; it makes imported goods costlier, discouraging them and protecting domestic industry"))),
        tip("Two kinds of measures:", "the reforms had short-term stabilisation measures and long-term structural reforms, grouped as liberalisation, privatisation and globalisation.")))
    s.append(card(2, "Liberalisation", "41 to 44",
        do("\U0001F513", "Answer about the liberalisation measures."),
        answers((
            ("Why did the RBI change from controller to facilitator? (Q3)", "so the " + key("financial sector could take many decisions itself") + "; private and foreign banks were allowed and the RBI eased its direct control, keeping only key safeguards"),
            ("How does the RBI control the commercial banks? (Q4)", "it sets the amount of money banks must " + key("keep in reserve") + ", fixes " + key("interest rates") + " and rules on lending, to protect account-holders and the nation"),
            ("What were the main tax reforms? (from 3.3)", "a steady " + key("cut in direct taxes") + " (income and corporation tax) to curb evasion and encourage saving, and reform of indirect taxes leading to the " + key("GST") + " ('one nation, one tax, one market')"),
            ("What were the trade and investment reforms? (from 3.3)", "removing " + key("quantitative restrictions") + " and import licensing, cutting tariff rates, and scrapping export duties to make Indian goods more competitive"))),
        tip("Industrial licensing:", "it was abolished for almost all industries; only a few (like atomic energy and parts of railways) stay reserved for the public sector.")))
    s.append(card(3, "Privatisation and globalisation", "44 to 48",
        do("\U0001F310", "Answer about privatisation, outsourcing and the WTO."),
        answers((
            ("Should profit-making PSUs be privatised? (Q9)", "many argue " + key("no") + " - profitable public enterprises like the maharatnas and navratnas should be kept and helped to grow as " + key("global players") + ", not sold off cheaply through disinvestment"),
            ("Does the navratna policy help PSUs perform better? (Q12)", "yes - granting " + key("maharatna, navratna and miniratna") + " status gives PSUs greater " + key("managerial and financial autonomy") + ", which has improved their performance and profits"),
            ("Is outsourcing good for India, and why do developed countries oppose it? (Q10)", "it brings India " + key("jobs and foreign income") + " in IT-enabled services; developed countries oppose it because it moves " + key("their own jobs") + " to lower-wage India"),
            ("What makes India a favourite outsourcing destination? (Q11)", "its " + key("low wage rates") + ", a large pool of " + key("skilled, English-speaking manpower") + ", and good IT and telecom links"),
            ("Why become a member of the WTO? (Q2)", "to share in a " + key("rule-based trading system") + " with equal access to world markets, and to help frame fair global trade rules in the interest of developing nations"))),
        tip("What is the WTO?", "founded in 1995 as successor to GATT, it works to remove tariff and non-tariff barriers and ensure a rule-based trade regime among member nations.")))
    s.append(card(4, "An assessment of the reforms", "48 to 53",
        do("\U0001F4C8", "Answer about how the economy fared during the reforms."),
        answers((
            ("What drove the high growth of the service sector? (Q13)", "growth concentrated in services like " + key("IT, telecom, finance and hospitality") + ", helped by outsourcing, cheap skilled labour and rising foreign investment"),
            ("Why was agriculture adversely affected by the reforms? (Q14)", "because " + key("public investment in agriculture fell") + ", fertiliser subsidies were cut, and cheaper imports and lower support prices exposed farmers to " + key("international competition")),
            ("Why did the industrial sector perform poorly in the reform period? (Q15)", key("cheaper imports") + " replaced demand for home-made goods, and inadequate " + key("investment in infrastructure") + " (like power) held industry back"),
            ("Distinguish between tariff and non-tariff barriers. (Q6)", "a " + key("tariff barrier") + " is a tax on imports that raises their price; a " + key("non-tariff barrier") + " restricts trade by other means, such as quotas or quality rules, without a tax"),
            ("Appraise the reforms in the light of social justice and welfare. (Q16)", "growth rose, but critics say it " + key("widened inequalities") + ", helped mainly high-income groups and the services sector, and limited welfare spending - so the gains were uneven"))),
        own("The line-graph, dual-system and Suggested Additional Activities (listing multinational companies before and after 1991, and WTO meetings) are for your own graphs and research.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Human capital and its sources", "59 to 63",
        do("\U0001F9D1‍\U0001F3EB", "Answer about human capital and where it comes from."),
        answers((
            ("What are the two major sources of human capital? (Q1)", key("investment in education") + " and " + key("investment in health") + " (along with on-the-job training, migration and information)"),
            ("What factors contribute to human capital formation? (Q6)", "spending on " + key("education, health, on-the-job training, migration and information") + " - each raises a person's future earning capacity"),
            ("What is human capital? (from 4.2)", "turning " + key("human resources") + " (students, workers) into skilled, trained people - " + key("engineers, doctors, teachers") + " - through investment in education and health"),
            ("Why is on-the-job training needed for a person? (Q15)", "firms train workers (in-house or off-campus) because the resulting " + key("rise in productivity") + " is worth " + key("more than the cost") + "; they often require workers to stay a set period afterwards"))),
        tip("Physical vs human capital:", "physical capital (a machine) is separable from its owner and mobile; human capital is built into a person, is inseparable from the owner, and brings benefits to society too.")))
    s.append(card(2, "Human capital and human development", "63 to 67",
        do("\U0001F331", "Answer about the difference between human capital and human development."),
        answers((
            ("Bring out the difference between human capital and human development. (Q4)", key("human capital") + " treats education and health as a " + key("means to raise productivity") + "; " + key("human development") + " treats them as part of " + key("well-being and a right") + ", valuable in themselves"),
            ("How is human development a broader term than human capital? (Q5)", "it sees people as " + key("ends in themselves") + ", holding that every person has a " + key("right to basic education and health") + " even if it does not raise output"),
            ("How does investment in human capital contribute to growth? (Q11)", "an educated, healthy worker is " + key("more productive") + ", earns more and adds more to national income; it also spurs " + key("innovation") + " and the adoption of new technology"),
            ("Does human capital cause economic growth? (from 4.3)", "the link runs " + key("both ways") + " and is hard to prove because of measurement problems, but the two sectors have clearly " + key("grown together")))),
        tip("Causality runs both ways:", "higher income builds human capital, and a higher stock of human capital raises income.")))
    s.append(card(3, "The education sector and the government's role", "67 to 71",
        do("\U0001F4DA", "Answer about education and why the government must step in."),
        answers((
            ("What are the indicators of educational achievement? (Q2)", "the " + key("adult literacy rate") + ", the " + key("primary completion rate") + " and the " + key("youth literacy rate")),
            ("Why are there regional differences in educational attainment? (Q3)", "because states spend very differently - per-capita public spending on elementary education ranges from very high in " + key("Sikkim") + " to very low in " + key("Bihar")),
            ("How do government organisations help schools and hospitals? (Q7)", "bodies like " + key("NCERT, UGC and AICTE") + " regulate and support education, while the " + key("National Medical Commission and ICMR") + " do so for health, setting standards and ensuring fair prices"),
            ("Why is education an important input for a nation's development? (Q8)", "it raises " + key("productivity and earning capacity") + ", helps people make better choices and understand change, and " + key("stimulates innovation") + " and the use of new technology"))),
        tip("A target not yet met:", "the Education Commission (1964-66) urged spending six per cent of GDP on education; India is still at a little over four per cent.")))
    s.append(card(4, "Future prospects and more exercises", "70 to 73",
        do("\U0001F4DD", "Answer the remaining chapter questions."),
        answers((
            ("Discuss health infrastructure and expenditure on migration as sources of human capital. (Q9)", key("health infrastructure") + " keeps the labour force fit and productive; " + key("migration") + " to better-paid jobs raises earnings - and both give returns worth more than their cost"),
            ("Why should women's education be promoted in India? (Q17)", "it improves women's " + key("economic independence and social status") + ", and has a favourable effect on the " + key("fertility rate and the health") + " of women and children"),
            ("What are the main problems of human capital formation in India? (Q19)", "inadequate " + key("spending on education and health") + ", a steep education pyramid with few reaching higher education, " + key("unemployment among educated youth") + ", and wide regional and gender gaps"),
            ("Why does the government intervene in education and health? (Q18)", "these services create " + key("social benefits") + ", involve long-term hard-to-reverse decisions, and buyers lack full information - so the state must " + key("set standards and fair prices") + " and provide free services for the poor"))),
        own("The Suggested Additional Activities (calculating the Human Development Index and India's rank, interpreting Table 4.2, and an 'each one teach one' pledge) are for your own research and activity.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Rural development and credit", "76 to 80",
        do("\U0001F33E", "Answer about rural development and the role of credit."),
        answers((
            ("What is rural development, and what are its key issues? (Q1)", "an " + key("all-round plan to develop lagging village areas") + "; the key issues are human resources (literacy, health), " + key("land reforms") + ", infrastructure (credit, marketing, transport) and " + key("poverty alleviation")),
            ("Discuss the importance of credit in rural development. (Q2)", "farming has a long gap between sowing and income, so farmers need " + key("capital/credit") + "; after 1969 India adopted " + key("social banking") + ", and " + key("NABARD") + " (1982) became the apex rural-credit body"),
            ("Explain the role of micro-credit in meeting the poor's credit needs. (Q3)", key("Self-Help Groups (SHGs)") + " pool small savings from members and lend to the needy at reasonable rates in small instalments; this " + key("micro-credit") + " also empowers women"),
            ("Critically evaluate the rural banking system. (Q6)", "it expanded credit and helped end famines and achieve " + key("food security") + ", but suffers from poor deposit mobilisation, " + key("high loan defaults") + " and weak recovery; schemes like Jan-Dhan Yojana aim to improve it"))),
        tip("The poor woman's bank:", "Kerala's Kudumbashree, a women's thrift-and-credit network, is among the largest informal banks in Asia.")))
    s.append(card(2, "Agricultural marketing", "80 to 82",
        do("\U0001F69C", "Answer about how farm produce reaches the market."),
        answers((
            ("What do you mean by agricultural marketing? (Q7)", "the process of " + key("assembling, storing, processing, transporting, grading and distributing") + " farm produce across the country"),
            ("Mention some obstacles that hinder agricultural marketing. (Q8)", "faulty weighing and " + key("manipulated accounts") + ", lack of price information forcing low-price sales, and poor " + key("storage") + " (over 10 per cent of produce is wasted)"),
            ("What alternative marketing channels are available? Give examples. (Q9)", "farmers selling " + key("directly to consumers") + " - Apni Mandi (Punjab, Haryana), " + key("Rythu Bazars") + " (Andhra Pradesh, Telangana) and Uzhavar Sandies (Tamil Nadu)"),
            ("What four steps did the government take to improve marketing? (from 5.4)", key("regulation of markets") + ", better " + key("physical infrastructure") + " (roads, storage), " + key("cooperative marketing") + ", and policy tools like " + key("MSP, buffer stocks and the PDS")))),
        tip("Cooperatives at work:", "the success of milk cooperatives transformed the rural economy of Gujarat and other states.")))
    s.append(card(3, "Diversification of livelihoods", "82 to 86",
        do("\U0001F404", "Answer about diversifying rural livelihoods."),
        answers((
            ("Why is agricultural diversification essential for sustainable livelihoods? (Q5)", "it " + key("reduces the risk") + " of depending only on farming and gives " + key("extra work in the lean (Rabi) season") + ", through allied activities and non-farm jobs"),
            ("Explain the role of non-farm employment in rural diversification. (Q12)", "it absorbs the " + key("surplus farm labour") + "; dynamic areas include " + key("agro-processing, food processing, leather and tourism") + ", while pottery, crafts and handlooms have potential but lack support"),
            ("Bring out the importance of animal husbandry, fisheries and horticulture. (Q13)", key("animal husbandry") + " (dairy, via Operation Flood) gives stable income to millions; " + key("fisheries") + " and " + key("horticulture") + " provide food, exports and much employment, especially for women"),
            ("What is Operation Flood? (from 5.5)", "a dairying system in which farmers " + key("pool their milk") + ", which is graded, processed and marketed to cities through " + key("cooperatives") + ", assuring farmers a fair price"))),
        tip("A leading producer:", "India is a world leader in milk and in fruits like mangoes and bananas, and the second largest producer of fruits and vegetables.")))
    s.append(card(4, "Organic farming and more exercises", "86 to 90",
        do("\U0001F957", "Answer about organic farming and the remaining questions."),
        answers((
            ("What is organic farming and how does it promote sustainable development? (Q15)", "farming that uses " + key("natural, local inputs") + " instead of chemicals, restoring the ecological balance; it gives " + key("pesticide-free, nutritious food") + " in an environmentally sustainable way"),
            ("Identify the benefits and limitations of organic farming. (Q16)", "benefits: " + key("cheaper local inputs, healthy pesticide-free food and export income") + "; limitations: " + key("lower yields at first") + ", more blemished produce, shorter shelf life and marketing problems"),
            ("How does IT help achieve sustainable development and food security? (Q14)", "it helps " + key("predict food-insecure areas") + " and spreads information on " + key("prices, weather, soil and technology") + ", and can generate rural employment"),
            ("Does Jan-Dhan Yojana help rural development? (Q18)", "yes - it brings millions into " + key("banking") + ", with no minimum balance, accident insurance and " + key("direct benefit transfers") + " of wages and pensions, promoting thrift"))),
        own("Question 10 (Green vs Golden Revolution), Question 17 and the Suggested Additional Activities (listing organic products and comparing them in shops) are for your own research and observation.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Workers and employment", "94 to 97",
        do("\U0001F477", "Answer about who is a worker and how we measure employment."),
        answers((
            ("Who is a worker? (Q1)", "anyone " + key("engaged in an economic activity") + " that contributes to the gross national product - including the " + key("self-employed") + " and those who help the main workers, even if temporarily absent due to illness"),
            ("Define the worker-population ratio. (Q2)", "the number of " + key("workers divided by the total population") + ", times 100 - it shows the share of people actively producing goods and services"),
            ("Who is a casual wage labourer? (Q21)", "a worker " + key("casually engaged") + " in others' farms or enterprises (like a construction worker) who gets " + key("remuneration only for the work done") + ", with no job security"),
            ("Are a beggar, thief, smuggler or gambler workers? (Q3)", key("No") + " - their activities are " + key("not legal economic activities") + " that add to the gross national product, so they are not counted as workers"),
            ("Meena helps run her husband's cloth shop besides housework - is she a worker? (Q9)", key("Yes") + " - working in the shop is an " + key("economic activity") + ", so she is a worker (her unpaid housework, though, is not counted)"))),
        tip("Women's unpaid work:", "much of the work women do at home and on family farms is unpaid and so not counted, which underestimates the number of women workers.")))
    s.append(card(2, "Kinds of workers and the sectors", "96 to 100",
        do("\U0001F454", "Answer about the status of workers and where they work."),
        answers((
            ("Name the three categories of workers by status. (from 6.4)", key("self-employed") + " (own and run an enterprise), " + key("casual wage labourers") + ", and " + key("regular salaried employees") + " paid regular wages"),
            ("Why are regular salaried employees more in urban than in rural areas? (Q13)", "urban " + key("factories, shops and offices need workers regularly") + ", while in villages most people own small plots and work as " + key("self-employed") + " cultivators"),
            ("Why are fewer women found in regular salaried employment? (Q14)", "where men earn enough, families often " + key("discourage women from jobs") + ", and much of women's work is " + key("unpaid and unrecognised")),
            ("Analyse the recent sectoral distribution of the workforce. (Q15)", "the " + key("primary sector") + " (farming) still employs the most (about 46 per cent), but its share is " + key("falling") + " while the secondary and " + key("service sectors") + " are rising"))),
        tip("A shift under way:", "between 1972-73 and today the primary sector's share of workers fell from about 74 to 46 per cent, as non-farm work grew.")))
    s.append(card(3, "Informalisation, jobless growth and unemployment", "100 to 108",
        do("\U0001F6FA", "Answer about the informal sector, jobless growth and unemployment."),
        answers((
            ("What are the formal and informal sectors? (from 6.7)", "the " + key("formal (organised) sector") + " is public establishments and private ones with " + key("10 or more hired workers") + ", with social security; all other workers form the " + key("informal (unorganised) sector")),
            ("Is it necessary to generate employment in the formal rather than the informal sector? (Q18)", "yes - " + key("formal-sector jobs") + " give regular income and " + key("social security") + ", while informal workers lack protection, regular pay and regulation"),
            ("What is 'jobless growth'? (from 6.6)", "when the economy " + key("produces more goods and services without creating enough jobs") + " - GDP grows but employment barely grows"),
            ("Victor gets work only two hours a day and seeks work the rest of the day - is he unemployed? (Q19)", "yes - an unemployed person cannot get even " + key("one hour's work in half a day") + "; people like him do odd, casual or unpleasant jobs"))),
        tip("Three kinds of joblessness:", "India has open unemployment, seasonal unemployment, and disguised unemployment - where more people work on a farm than it really needs.")))
    s.append(card(4, "Government, employment and more exercises", "104 to 112",
        do("\U0001F3DB️", "Answer the remaining chapter questions."),
        answers((
            ("Find the odd one out: saloon owner, cobbler, cashier in a milk cooperative, tuition master, transport operator, construction worker. (Q4)", "the " + key("cashier in the milk cooperative") + " - the others are " + key("self-employed") + ", while the cashier is a regular salaried employee"),
            ("Find the odd one out: rickshaw puller (under an owner), mason, mechanic-shop worker, shoeshine boy. (Q10)", "the " + key("shoeshine boy") + " - he is " + key("self-employed") + ", while the other three are hired workers"),
            ("The newly emerging jobs are found mostly in the ___ sector. (Q5)", "the " + key("service") + " sector"),
            ("An establishment with four hired workers is a ___ sector establishment. (Q6)", "the " + key("informal") + " sector (a formal establishment needs ten or more hired workers)"),
            ("Raj goes to school and also works on the family farm - is he a worker? (Q7)", key("Yes") + " - when he works on the farm he does an " + key("economic activity") + ", so for that work he is a worker (and a child labourer)"))),
        own("Questions 8, 11, 12, 16, 17, 20, 22 and the Suggested Additional Activities (worker surveys, estimating the workforce from tables, and reading Employment News) are for your own reasoning, calculation and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Environment and its functions", "116 to 120",
        do("\U0001F30D", "Answer about what the environment is and what it does."),
        answers((
            ("What is meant by environment? (Q1)", "the " + key("total planetary inheritance") + " and the totality of all resources - all " + key("biotic (living)") + " and " + key("abiotic (non-living)") + " elements that influence each other"),
            ("What are the functions of the environment? (Q6)", "it " + key("supplies resources") + ", " + key("assimilates waste") + ", " + key("sustains life") + " (genetic and bio-diversity) and provides " + key("aesthetic services") + " like scenery"),
            ("What happens when resource extraction exceeds regeneration? (Q2)", "the environment can no longer " + key("sustain life") + " or absorb waste, which results in an " + key("environmental crisis")),
            ("Is the environmental crisis a recent phenomenon? If so, why? (Q11)", "yes - earlier, demand for resources was " + key("less than supply") + "; with " + key("population explosion and industrialisation") + ", demand overtook the environment's regeneration and absorptive capacity"))),
        tip("Carrying capacity:", "the environment performs its functions only while demand stays within its carrying capacity - resource use below regeneration, and waste below absorption.")))
    s.append(card(2, "The state of India's environment", "120 to 124",
        do("\U0001F3ED", "Answer about India's resources and its environmental concerns."),
        answers((
            ("Classify as renewable or non-renewable: trees, fish, petroleum, coal, iron-ore, water. (Q3)", key("Renewable") + ": trees, fish and water. " + key("Non-renewable") + ": petroleum, coal and iron-ore"),
            ("'India has abundant natural resources' - substantiate. (Q10)", "India has " + key("rich soil, many rivers, forests and minerals") + " - the black soil of the Deccan, the fertile Indo-Gangetic plains, and large deposits of " + key("iron-ore, coal and natural gas")),
            ("Identify six factors contributing to land degradation in India. (Q7)", key("deforestation") + ", unsustainable fuelwood and fodder extraction, " + key("shifting cultivation") + ", overgrazing and forest fires, " + key("over-use of agro-chemicals") + ", and over-extraction of groundwater"),
            ("State any four pressing environmental concerns of India. (Q13)", key("air pollution") + " (especially vehicular), " + key("water contamination") + ", " + key("soil erosion and land degradation") + ", and deforestation with wildlife loss"))),
        tip("The Chipko and Appiko movements:", "villagers hugged trees to stop felling - Chipko in the Himalayas, and Appiko ('to hug') in Karnataka in 1983.")))
    s.append(card(3, "Sustainable development", "124 to 126",
        do("♻️", "Answer about the meaning of sustainable development."),
        answers((
            ("What is sustainable development? (Q17)", "development that " + key("meets the needs of the present generation") + " without compromising the " + key("ability of future generations") + " to meet their own needs (the Brundtland definition)"),
            ("Explain the relevance of intergenerational equity in sustainable development. (Q19)", "we have a " + key("moral obligation") + " to hand the earth to the next generation in good order, leaving them a stock of " + key("'quality of life' assets no less than we inherited")),
            ("Outline the steps involved in attaining sustainable development in India. (Q9)", "limit population to the " + key("carrying capacity") + ", use " + key("input-efficient technology") + ", extract renewables " + key("within their regeneration rate") + ", find renewable substitutes for non-renewables, and correct pollution"),
            ("What must the development strategy be compatible with? (from 7.4)", "it must conserve " + key("natural assets") + ", preserve the " + key("regenerative capacity") + " of ecosystems, and avoid imposing added " + key("costs or risks on future generations")))),
        tip("A moral issue:", "because 'needs' concern how resources are shared, meeting everyone's basic needs is as much a moral question as a technical one.")))
    s.append(card(4, "Strategies and more exercises", "125 to 130",
        do("\U0001F31E", "Answer about strategies for sustainable development."),
        answers((
            ("Describe any four strategies of sustainable development. (Q18)", "use " + key("non-conventional energy") + " (wind, solar), " + key("LPG and gobar gas") + " in villages and " + key("CNG") + " in cities, revive " + key("traditional knowledge") + ", and practise bio-composting and bio-pest control"),
            ("Two major environmental issues facing the world today are ___ and ___. (Q4)", key("global warming") + " and " + key("ozone depletion")),
            ("Explain how the opportunity costs of negative environmental impact are high. (Q8)", "degradation forces huge spending to " + key("find new resources") + " and on " + key("health") + " (from polluted air and water), plus the cost of tackling global warming and ozone loss"),
            ("How does the supply-demand reversal explain the current environmental crisis? (Q15)", "once the " + key("supply of environmental resources exceeded demand") + "; now " + key("demand exceeds the limited supply") + " due to overuse and misuse, causing the crisis"))),
        own("Questions 5, 12, 14, 16 and the Suggested Additional Activities (recyclable items, a soil-erosion chart, and a role-play on a paper factory) are for your own examples, discussion and activities.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Comparing the three paths", "135 to 138",
        do("\U0001F30F", "Answer about how India, China and Pakistan began their development."),
        answers((
            ("Why are regional and economic groupings formed? (Q1)", "to " + key("strengthen domestic economies") + " and compete better in the limited world economic space; examples are " + key("SAARC, the EU, ASEAN, BRICS and the G-20")),
            ("What similar developmental strategies did India and Pakistan follow? (Q3)", "both adopted the " + key("mixed economy") + " model, created a large " + key("public sector") + ", raised public spending on social development, and used " + key("import substitution")),
            ("Explain China's Great Leap Forward campaign of 1958. (Q4)", "a campaign to " + key("industrialise China on a massive scale") + " - people set up backyard industries and, in rural areas, " + key("collectively farmed in communes") + "; it ran into severe drought and other problems"),
            ("Describe the path of Pakistan's developmental initiatives. (Q6)", "a " + key("regulated, import-substituting") + " framework in the 1950s-60s, the Green Revolution, " + key("nationalisation") + " of capital-goods industries in the 1970s, then " + key("denationalisation and private-sector encouragement") + " from the late 1970s; reforms began in 1988"))),
        tip("A shared start:", "India and Pakistan became free in 1947 and the People's Republic of China was established in 1949; all three began five year plans in the early 1950s.")))
    s.append(card(2, "China's reforms, demography and GDP", "136 to 140",
        do("\U0001F4C8", "Answer about China's reforms and the demographic and GDP indicators."),
        answers((
            ("Can China's rapid industrial growth be traced to its 1978 reforms? (Q5)", "yes - from 1978 China reformed in phases: " + key("commune land was divided among households") + ", private and township-village enterprises were allowed, state enterprises faced competition, " + key("dual pricing") + " was used, and special economic zones drew foreign investment"),
            ("What is the important implication of China's 'one-child norm'? (Q7)", "it sharply " + key("slowed population growth") + ", but lowered the " + key("sex ratio") + " and left China with more elderly in proportion to the young - so couples were later allowed two children"),
            ("Mention the salient demographic indicators of the three countries. (Q8)", "Pakistan has the " + key("highest population growth and fertility") + "; China has the " + key("lowest density and highest urbanisation") + "; the sex ratio is biased against females in all three"),
            ("Comment on the growth-rate trends in China and India in the last two decades. (Q16)", "China grew at " + key("near double digits in the 1980s") + " then slowed; India saw a " + key("moderate rise") + "; China's GDP (PPP) is now the second largest in the world, with India's about 42 per cent of it"))),
        tip("Who farms the land:", "only about 10 per cent of China's land is cultivable, yet it feeds a huge population - its total cultivable area is about 40 per cent of India's.")))
    s.append(card(3, "Sectors and human development", "140 to 143",
        do("\U0001F4CA", "Answer about the sectors and human development indicators."),
        answers((
            ("Compare India's and China's sectoral contribution to GVA/GDP. What does it indicate? (Q9)", "in both, " + key("services contribute the most") + "; but China's " + key("industry adds 38 per cent of GDP") + " (against India's 28), showing China followed the classic shift from farm to industry to services while India shifted " + key("directly to services")),
            ("Mention the various indicators of human development. (Q10)", "the " + key("Human Development Index") + ", life expectancy, mean years of schooling, " + key("GNI per capita") + ", the poverty ratio, and mortality, sanitation and nutrition levels"),
            ("Define the liberty indicator and give examples. (Q11)", "measures of " + key("democratic and political freedom") + " - such as the extent of " + key("constitutional protection of citizens' rights") + " and of the independence of the judiciary and the rule of law"),
            ("Compare the three countries on human development indicators. (Q15)", key("China leads") + " on most indicators (income, poverty, mortality, sanitation); India and Pakistan lag, especially on " + key("maternal mortality") + " - though all three report good access to drinking water"))),
        tip("Not the reforms alone:", "China's strong human-development record is credited to its pre-reform investment in health, education and land reform, not only to the reforms.")))
    s.append(card(4, "Appraisal and more exercises", "143 to 148",
        do("\U0001F4DD", "Answer the remaining chapter questions."),
        answers((
            ("Evaluate the factors behind China's rapid economic growth. (Q12)", "early " + key("investment in education, health and land reform") + ", a decentralised commune system, and reforms that were " + key("tested at a small scale first") + " then scaled up, giving broad-based rural prosperity"),
            ("Give reasons for the slow growth and re-emergence of poverty in Pakistan. (Q14)", key("over-dependence on remittances and foreign loans") + ", agriculture based on good harvests rather than lasting technical change, and " + key("political instability")),
            ("Group these features (one-child norm, low fertility, high urbanisation, very high fertility, growth from manufacturing, growth from services) under the right country. (Q13)", key("China") + ": one-child norm, low fertility, high urbanisation, growth from manufacturing. " + key("Pakistan") + ": very high fertility. " + key("India") + ": growth from the service sector"),
            ("Fill in the blanks (Q17): first plan in 1956; high maternal mortality; more below the poverty line; 1978 reforms.", "(a) " + key("Pakistan") + "; (b) " + key("Pakistan") + "; (c) " + key("India") + "; (d) " + key("China")))),
        own("The Work-These-Out trade-table calculations, and the Suggested Additional Activities (debates on free trade and population policy, and a chart on structural change) are for your own calculation and discussion.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Indian Economy on the Eve of Independence.pdf",
         title="Indian Economy on the Eve of Independence", unit="Indian Economic Development &middot; Development Policies and Experience (1947-90)", build=ch1),
    dict(number=2, file="02 - Indian Economy 1950-1990.pdf",
         title="Indian Economy 1950-1990", unit="Indian Economic Development &middot; Development Policies and Experience (1947-90)", build=ch2),
    dict(number=3, file="03 - Liberalisation, Privatisation and Globalisation - An Appraisal.pdf",
         title="Liberalisation, Privatisation and Globalisation: An Appraisal", unit="Indian Economic Development &middot; Economic Reforms since 1991", build=ch3),
    dict(number=4, file="04 - Human Capital Formation in India.pdf",
         title="Human Capital Formation in India", unit="Indian Economic Development &middot; Current Challenges facing the Indian Economy", build=ch4),
    dict(number=5, file="05 - Rural Development.pdf",
         title="Rural Development", unit="Indian Economic Development &middot; Current Challenges facing the Indian Economy", build=ch5),
    dict(number=6, file="06 - Employment - Growth, Informalisation and Other Issues.pdf",
         title="Employment: Growth, Informalisation and Other Issues", unit="Indian Economic Development &middot; Current Challenges facing the Indian Economy", build=ch6),
    dict(number=7, file="07 - Environment and Sustainable Development.pdf",
         title="Environment and Sustainable Development", unit="Indian Economic Development &middot; Current Challenges facing the Indian Economy", build=ch7),
    dict(number=8, file="08 - Comparative Development Experiences of India and its Neighbours.pdf",
         title="Comparative Development Experiences of India and its Neighbours", unit="Indian Economic Development &middot; Current Challenges facing the Indian Economy", build=ch8),
]

SOLUTIONS = CHAPTERS
