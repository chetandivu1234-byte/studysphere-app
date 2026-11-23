# -*- coding: utf-8 -*-
"""Class 10 Social Science — "Understanding Economic Development" (Economics):
illustrated solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT pages (jess2 series, Reprint 2026-27) that were downloaded and read. The
"Let's Work These Out" discussions and the end-of-chapter EXERCISES are the
source of truth; questions that depend on the student's own place, survey,
project or creative work are marked own(...) instead of inventing an answer.
Figures (per capita incomes, HDI ranks, credit shares, COPRA limits, etc.) are
taken from the real 2026-27 reprint pages.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "What development means", "3 to 7",
        do("\U0001F331", "Answer about development and people's goals."),
        answers((("Why do different persons have different notions of development?", "because the " + key("life situations of persons are different") + "; each one seeks what fulfils their own aspirations, so a landless labourer, a farmer and a rich city student all want different things"),
                 ("Do people have different or conflicting developmental goals?", "both — two people can simply want " + key("different things") + ", but goals can also " + key("conflict") + " (more dams give industrialists electricity but submerge the land of displaced tribals)"),
                 ("Besides income, what else do people want for development?", "non-material goals like " + key("equal treatment") + ", freedom, security and " + key("respect of others") + "; these are sometimes more important than more income"),
                 ("What does 'national development' mean?", "thinking about what is a " + key("fair and just path for all") + " — whether an idea benefits a large number of people or only a small group"))),
        tip("Why it matters:", "what may be development for one person (a big dam for electricity) can be destructive for another (the family it displaces).")))
    s.append(card(2, "Comparing countries: income and averages", "7 to 9",
        do("\U0001F4B0", "Answer about per capita income and its limits."),
        answers((("What is per capita income (average income)?", "the " + key("total income of a country divided by its total population") + " — it tells us what an average person earns, so it can be compared across countries of different sizes"),
                 ("What criterion does the World Bank use to classify countries?", key("per capita income") + "; in 2024 countries with about US$ 66,500 or above are 'rich/high income' and those with about US$ 2,300 or less are 'low income'"),
                 ("Which category does India fall in?", "a " + key("low-middle income") + " country — its per capita income in 2024 was only about " + key("US$ 11,000") + " per year"),
                 ("What is the big weakness of using average income?", "it " + key("hides disparities") + "; two countries can have the same average, yet in one people are neither rich nor poor while in the other most are poor and one person is extremely rich"))),
        tip("The Country A / Country B story:", "both have the same average income, but most people prefer Country A because its income is shared far more equally.")))
    s.append(card(3, "Beyond income: HDI and sustainability", "12 to 16",
        do("\U0001F4CA", "Answer about human development and sustainability."),
        answers((("How does the UNDP's measure differ from the World Bank's?", "the UNDP's " + key("Human Development Index") + " uses not just per capita income but also " + key("health") + " (life expectancy) and " + key("education") + " (years of schooling)"),
                 ("What was India's HDI rank in the Human Development Report 2025?", "about " + key("130") + " out of 193 countries; a smaller neighbour, " + key("Sri Lanka") + " (rank 89), is ahead of India on every measure"),
                 ("How do Kerala and Haryana show income is not enough?", "Haryana has a " + key("higher per capita income") + ", yet Kerala has a far lower " + key("Infant Mortality Rate") + " (about 6 vs 28) because it provides good public health and schooling"),
                 ("Why is sustainability of development important?", "resources can be " + key("over-used and exhausted") + " — about one-third of India is over-using its groundwater, and the world's crude-oil stock may last only about 50 more years — so development must not rob future generations"))),
        tip("A borrowed world:", "the chapter quotes the idea that we have not inherited the Earth from our forefathers but borrowed it from our children.")))
    s.append(card(4, "Exercises", "15, 16",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Development of a country can generally be determined by... (Q1)", key("(iv) all the above") + " — per capita income, average literacy level and the health status of its people together"),
                 ("Which neighbour does better than India in human development? (Q2)", key("(ii) Sri Lanka") + ", which has a higher HDI rank, life expectancy and schooling than India"),
                 ("Average per capita income of four families is Rs 5000; three earn Rs 4000, Rs 7000 and Rs 3000. The fourth? (Q3)", key("(iv) Rs 6000") + " — total income is 4 &times; 5000 = 20000; subtract 14000, leaving 6000"),
                 ("Why do we use averages, and what is their limit? (Q6)", "averages let us " + key("compare groups of different sizes") + ", but they " + key("hide how income is shared") + " — a high average can still hide great inequality"))),
        own("Questions 7 to 13 (whether per capita income alone should rank states, India's future energy sources, examples of environmental degradation you have seen, reading Table 1.6 for the top and bottom country, and the state nutrition table) are for your own discussion, research and calculation.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The three sectors of the economy", "20 to 22",
        do("\U0001F3ED", "Answer about primary, secondary and tertiary sectors."),
        answers((("What is the primary sector?", "activities that produce a good by " + key("exploiting natural resources") + " — farming, dairy, fishing, forestry and mining; it is the base for all other products"),
                 ("What is the secondary sector?", "activities that " + key("change natural products into other forms") + " through manufacturing — spinning yarn into cloth, cane into sugar, earth into bricks; also called the industrial sector"),
                 ("What is the tertiary sector?", "activities that " + key("support") + " the other two and produce " + key("services") + ", not goods — transport, storage, communication, banking, trade, and services like teachers and doctors"),
                 ("What is GDP?", "the " + key("Gross Domestic Product") + " — the value of all " + key("final goods and services") + " produced within a country in a year; it shows how big the economy is"))),
        tip("Count only final goods:", "the value of biscuits already includes the wheat and flour used to make them, so counting those separately would be counting the same thing twice.")))
    s.append(card(2, "Employment and underemployment", "24 to 29",
        do("\U0001F33E", "Answer about where people work in India."),
        answers((("How has the importance of the sectors changed in India?", "the " + key("tertiary sector") + " is now the largest producer (of GVA), but " + key("most workers are still in the primary sector") + " (agriculture) producing only about one-sixth of the value"),
                 ("What is disguised unemployment (underemployment)?", "when people " + key("appear to be working but are working less than their potential") + " — like Laxmi's five family members on one small plot, where removing a few would not reduce output"),
                 ("How can more employment be created in rural areas?", "by giving farmers " + key("irrigation, cheap credit, storage and transport") + ", and by setting up industries and services (dal mills, cold storage, tourism) in " + key("semi-rural areas")),
                 ("What does the Right to Work law guarantee?", "under the " + key("MGNREGA 2005") + " (now the Viksit Bharat-G RAM G 2025), rural adults in need of work are guaranteed " + key("100 days of employment") + " a year, or an unemployment allowance"))),
        tip("A quiet shift that didn't happen:", "unlike developed countries, India's workers did not move out of farming, because not enough jobs were created in industry and services.")))
    s.append(card(3, "Organised, unorganised, public and private", "30 to 34",
        do("\U0001F454", "Answer about the other ways of grouping sectors."),
        answers((("How do the organised and unorganised sectors differ?", "the " + key("organised sector") + " has registered, secure jobs with fixed hours, paid leave, provident fund and pension; the " + key("unorganised sector") + " has small, scattered units with low-paid, insecure jobs and no benefits"),
                 ("Who are the vulnerable workers who need protection?", "in villages, " + key("landless labourers, small and marginal farmers and artisans") + "; in cities, " + key("casual construction, street vendors and small-scale workers") + ", often from scheduled castes and tribes"),
                 ("How do the public and private sectors differ?", "in the " + key("public sector") + " the government owns the assets and the aim is not just profit (Railways, post office); in the " + key("private sector") + " individuals or companies own them and work for " + key("profit") + " (TISCO, Reliance)"),
                 ("Why must the government spend on some activities?", "some things cost too much or cannot be charged easily — " + key("roads, bridges, dams, electricity") + " — and some are its basic duty, like " + key("health and education") + " for all"))),
        tip("A clue for identifying sectors:", "ask who owns it (public or private), what the activity is (primary, secondary, tertiary) and how the person is employed (organised or unorganised).")))
    s.append(card(4, "Match, then answer", "35, 36",
        do("\U0001F9E9", "Match each farming problem with a measure, then answer the questions."),
        match([("", "Unirrigated land"), ("", "Low crop prices"), ("", "Debt burden"), ("", "No off-season job"), ("", "Sold to local traders")],
              [("", "Canals built by the government"), ("", "Government procurement of grains"), ("", "Banks give low-interest credit"), ("", "Agro-based mills set up"), ("", "Cooperative marketing societies")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("GDP is the total value of... (Q2c)", key("(ii) all final goods and services") + " produced in a year"),
                 ("On what basis are sectors classified into public and private? (Q2a)", "the " + key("ownership of enterprises") + " — who owns the assets and delivers the services"))),
        own("Questions 4, 5, 7, 8, 9, 10, 11 and 12 (the odd one out, the Surat worker table, whether the classification is useful, listing adults' work, how the tertiary sector differs, disguised vs open unemployment, and the role of the tertiary sector) are for your own reasoning, survey and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Money as a medium of exchange", "39 to 41",
        do("\U0001FA99", "Answer about modern money."),
        answers((("What is the 'double coincidence of wants'?", "in barter, both people must want " + key("exactly what the other is selling") + " at the same time; money removes this difficulty"),
                 ("How does money solve this problem?", "money is a " + key("medium of exchange") + " — a shoe-maker sells shoes for money and then buys wheat, so he no longer needs to find a farmer who wants shoes"),
                 ("Who issues currency in India, and why is it accepted?", "the " + key("Reserve Bank of India") + " issues notes on behalf of the central government; the rupee is accepted because it is " + key("authorised by law") + " and no one may refuse it"),
                 ("What are demand deposits, and why are they money?", "money kept in bank accounts that can be " + key("withdrawn on demand") + "; because payments can be made against them by " + key("cheque") + ", they are accepted widely and count as money"))),
        tip("What the note says:", "a ten-rupee note carries the RBI Governor's promise 'I promise to pay the bearer the sum of ten rupees', backed by the central government.")))
    s.append(card(2, "Credit: help or trap", "43 to 45",
        do("\U0001F4C8", "Answer about how credit works."),
        answers((("What is credit (a loan)?", "an agreement where the lender gives the borrower " + key("money, goods or services") + " in return for a " + key("promise of future payment")),
                 ("How did credit help Salim, the shoe-maker?", "it met his " + key("working-capital needs") + " for a festival-season order, so he finished production on time, made a profit and repaid the loan — credit played a " + key("positive role")),
                 ("How did credit push Swapna into a debt trap?", "her " + key("crop failed") + ", so she could not repay; the debt grew and she had to " + key("sell part of her land") + " — credit left her worse off"),
                 ("What is collateral, and what are the terms of credit?", key("collateral") + " is an asset (land, deposits, livestock) the lender can sell if the loan is not repaid; the " + key("terms of credit") + " are the interest rate, collateral, documents and mode of repayment"))),
        tip("Risk is the key:", "whether credit helps or harms depends on the risk in the situation and whether there is support if a loss occurs.")))
    s.append(card(3, "Formal, informal credit and SHGs", "46 to 51",
        do("\U0001F3E6", "Answer about who lends and self-help groups."),
        answers((("What are formal and informal sources of credit?", key("formal") + " sources are banks and cooperatives (supervised by the RBI); " + key("informal") + " sources are moneylenders, traders, employers, relatives and friends, who are not supervised"),
                 ("How does the RBI supervise formal lenders?", "it makes banks keep a " + key("minimum cash balance") + ", and checks that they lend not just to the rich but to " + key("small farmers and small borrowers") + ", reporting how much they lend and at what rate"),
                 ("Why do we need to expand formal credit?", "informal loans carry " + key("very high interest") + " that traps the poor; cheap, affordable formal credit raises incomes and is " + key("crucial for development")),
                 ("What is the basic idea behind Self-Help Groups (SHGs)?", "15-20 members, usually women, " + key("pool their savings") + " and give each other small loans; after regular saving the group can borrow from a bank " + key("without collateral"), ))),
        tip("A success story:", "Bangladesh's Grameen Bank, founded by Professor Muhammad Yunus (2006 Nobel Peace Prize), reaches millions of poor women with reasonable credit.")))
    s.append(card(4, "Exercises", "52, 53",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why do banks ask for collateral, and why might they refuse some borrowers? (Q7)", "collateral is a " + key("guarantee") + " they can sell if the loan is unpaid; banks may refuse those with " + key("no collateral or papers") + ", which is why the poor often depend on moneylenders"),
                 ("In an SHG, who takes the decisions? (Q13 i)", key("(b) the members") + " decide the purpose, amount, interest and repayment, and the group ensures repayment"),
                 ("Which is NOT a formal source of credit? (Q13 ii)", key("(c) employers") + " — banks and cooperatives are formal; employers are an informal source"),
                 ("Fill: the ___ issues currency notes on behalf of the Central Government. (Q12 iii)", "the " + key("Reserve Bank of India") + "; and the majority of credit needs of " + key("poor") + " households are met from informal sources"))),
        own("Questions 2, 4, 6, 9, 10, 11 and the occupation-loan table (your own example of double coincidence, reading a ten-rupee note, the SHG idea in your words, the role of credit, and advising small farmers) are for your own observation and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "MNCs and production across countries", "56 to 59",
        do("\U0001F30F", "Answer about multinational corporations."),
        answers((("What is a multinational corporation (MNC)?", "a company that " + key("owns or controls production in more than one nation") + ", setting up where labour and resources are cheap so its costs are low and profits are high"),
                 ("What is foreign investment?", "the money an MNC spends to buy assets such as " + key("land, buildings and machines") + " in another country, in the hope of earning profits"),
                 ("In what ways do MNCs set up or control production abroad?", "by " + key("buying local companies") + " (Cargill bought Parakh Foods), forming " + key("joint partnerships") + ", or placing " + key("orders with small producers") + " (garments, footwear) to sell under their own brand"),
                 ("Give an Indian example of an MNC setting up here.", key("Ford Motors") + " came to India in 1995 and invested about Rs 1700 crore in a plant near Chennai, with Mahindra and Mahindra"))),
        tip("Why spread production:", "an MNC may design in the USA, make parts in China, assemble in Mexico and run customer-care from India — saving 50-60 per cent of its costs.")))
    s.append(card(2, "Foreign trade and globalisation", "59 to 63",
        do("\U0001F6A2", "Answer about trade and what globalisation is."),
        answers((("What does foreign trade do?", "it lets producers " + key("reach beyond their home markets") + " and lets buyers choose goods made abroad, so it " + key("connects (integrates) markets") + " of different countries"),
                 ("How does foreign trade integrate markets? (Chinese toys)", "when Chinese toys enter India, buyers get " + key("more choice at lower prices") + ", prices in the two markets tend to " + key("become equal") + ", and producers compete across borders"),
                 ("What is globalisation?", "the process of " + key("rapid integration or interconnection between countries") + " through greater foreign trade, investment and movement of technology"),
                 ("What factors have enabled globalisation?", key("rapid technology") + " (containers, cheaper transport, and especially " + key("IT") + " — telecom, computers, the Internet) and the " + key("liberalisation") + " of trade and investment"))),
        tip("A role for IT:", "a London magazine can be designed and printed in Delhi and the payment made instantly by e-banking — IT lets services be produced across countries.")))
    s.append(card(3, "Liberalisation, the WTO and its impact", "64 to 68",
        do("\U0001F3F7️", "Answer about policy change and who gains."),
        answers((("What is a trade barrier, and why did India use them?", "a restriction like a " + key("tax or quota on imports") + "; after Independence India used them to " + key("protect young home industries") + " from foreign competition"),
                 ("What is liberalisation, and when did India begin it?", key("removing government barriers") + " on trade and investment so businesses decide freely what to import or export; India began far-reaching liberalisation around " + key("1991")),
                 ("What is the World Trade Organisation (WTO)?", "a body (about 160 members) started at the initiative of the developed countries to " + key("liberalise international trade") + "; in practice developed countries often " + key("keep their own barriers") + " while developing ones must remove theirs"),
                 ("Has globalisation's impact been uniform?", "no — it has helped " + key("well-off consumers and skilled producers") + " and created new jobs, but many " + key("small producers and workers") + " have been hurt by rising competition"))),
        tip("Fair globalisation:", "it would create opportunities for all and share the benefits better — through help for small producers, support services and labour protection.")))
    s.append(card(4, "Match, then answer", "71, 72",
        do("\U0001F9E9", "Match each phrase with its example, then answer the questions."),
        match([("", "Buy cheap from small producers"), ("", "Quotas and taxes on imports"), ("", "Indian firms investing abroad"), ("", "IT spreads services"), ("", "MNC factories in India")],
              [("", "Garments, footwear, sports items"), ("", "Trade barriers"), ("", "Tata Motors, Infosys, Ranbaxy"), ("", "Call centres"), ("", "Automobiles")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("The past two decades of globalisation saw rapid movement in... (Q13 i)", key("(b) goods, services and investments") + " between countries (not a free movement of people)"),
                 ("The most common route for MNC investment is to... (Q13 ii)", key("(b) buy existing local companies") + " and then expand production"),
                 ("Globalisation has improved living conditions... (Q13 iii)", key("(d) none of the above") + " — its benefits have not reached all people equally"))),
        own("Questions 1 to 11 (globalisation in your words, why India raised and later removed barriers, flexible labour laws, responding to the two arguments, imagining the world in twenty years, and the fill-in passage) are for your own writing and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Why consumers need protection", "76 to 79",
        do("\U0001F6D2", "Answer about the consumer in the marketplace."),
        answers((("Why is the individual consumer in a weak position?", "sellers often " + key("shift all responsibility onto the buyer") + " after a sale, and a few powerful producers can manipulate a market where buyers are small and scattered"),
                 ("How are consumers exploited in the market?", "by " + key("underweighing") + ", adding hidden charges, selling " + key("adulterated or defective goods") + ", and passing on " + key("false information") + " (e.g. false claims about baby milk powder or hiding that cigarettes cause cancer)"),
                 ("What gave birth to the consumer movement in India?", "widespread " + key("food shortages, hoarding, black-marketing and adulteration") + " led to the movement in an organised form in the " + key("1960s")),
                 ("What major law protects consumers, and when was it passed?", "the " + key("Consumer Protection Act 1986") + " (COPRA), amended in " + key("2019") + " to include online buying and hold service providers responsible"))),
        tip("A global foundation:", "the UN adopted Guidelines for Consumer Protection in 1985; Consumers International is now an umbrella body of over 200 organisations from more than 100 countries.")))
    s.append(card(2, "The rights of a consumer", "79 to 82",
        do("⚖️", "Answer about consumer rights."),
        answers((("What is the right to safety?", "the right to be " + key("protected against goods and services hazardous to life and property") + " — makers of pressure-cooker safety valves, medicines and LPG must follow strict safety rules"),
                 ("What is the right to information?", "the right to know the " + key("particulars of a product") + " — ingredients, price (MRP), batch number, manufacture and expiry dates; the " + key("RTI Act, 2005") + " extends this to government services"),
                 ("What is the right to choose?", "any consumer has the right to " + key("choose whether to continue a service") + ", and should not be forced to buy one thing in order to buy another"),
                 ("What is the right to seek redressal?", "the right to seek " + key("compensation against unfair trade practices") + ", depending on the degree of damage, through an easy public system"))),
        tip("The six rights:", "safety, information, choice, redressal, representation and consumer education — all guaranteed by COPRA.")))
    s.append(card(3, "Consumer courts and standard marks", "82 to 86",
        do("\U0001F3DB️", "Answer about where to get justice and quality marks."),
        answers((("What three-tier machinery does COPRA set up?", "the " + key("District Commission") + " (claims up to Rs 1 crore), the " + key("State Commission") + " (Rs 1 crore to Rs 10 crore) and the " + key("National Commission") + " (above Rs 10 crore); a dismissed case can be appealed upward"),
                 ("What do ISI, Agmark and Hallmark mean?", "quality marks — " + key("ISI") + " (from the Bureau of Indian Standards) for industrial goods, " + key("Agmark") + " for edible oils and cereals, and " + key("Hallmark") + " for gold jewellery"),
                 ("When is National Consumers' Day, and why?", key("24 December") + " — the day the Indian Parliament enacted COPRA in 1986; India is one of the few countries with exclusive consumer-redressal authorities"),
                 ("How far has the consumer movement progressed?", "there are now more than " + key("2000 consumer groups") + ", but only about 50-60 are well organised, and the redressal process is still " + key("slow, costly and cumbersome")))),
        tip("Mandatory marks:", "certification is usually voluntary, but for goods that affect health and safety — LPG cylinders, food additives, packaged drinking water — it is compulsory.")))
    s.append(card(4, "Match, then answer", "15, 86, 87",
        do("\U0001F9E9", "Match each item with its meaning, then answer the questions."),
        match([("", "Agmark"), ("", "Faulty-engine accident"), ("", "District Commission"), ("", "Consumers International"), ("", "Bureau of Indian Standards")],
              [("", "Certifies edible oils and cereals"), ("", "Right to safety"), ("", "Deals with consumer cases"), ("", "Global body of consumer groups"), ("", "Develops standards for goods")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        answers((("True or False: COPRA applies only to goods. (Q13 i)", key("False") + " — it covers both goods and services"),
                 ("True or False: Hallmark is the certification for standardising jewellery. (Q13 v)", key("True") + " — Hallmark certifies the purity of gold jewellery"),
                 ("True or False: a consumer has the right to compensation by the degree of damage. (Q13 vii)", key("True") + " — this is the right to seek redressal"),
                 ("True or False: the consumer redressal process is very simple and quick. (Q13 vi)", key("False") + " — in practice it is slow, expensive and cumbersome"))),
        own("Questions 1 to 11 and the projects (a consumer-rights poster, Mrs Krishna's letter, a school consumer club, interviews, a locality survey and your duties as a consumer) are for your own writing, survey and activity.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Development.pdf",
         title="Development", unit="Understanding Economic Development &middot; Development", build=ch1),
    dict(number=2, file="02 - Sectors of the Indian Economy.pdf",
         title="Sectors of the Indian Economy", unit="Understanding Economic Development &middot; Sectors of the Indian Economy", build=ch2),
    dict(number=3, file="03 - Money and Credit.pdf",
         title="Money and Credit", unit="Understanding Economic Development &middot; Money and Credit", build=ch3),
    dict(number=4, file="04 - Globalisation and the Indian Economy.pdf",
         title="Globalisation and the Indian Economy", unit="Understanding Economic Development &middot; Globalisation and the Indian Economy", build=ch4),
    dict(number=5, file="05 - Consumer Rights.pdf",
         title="Consumer Rights", unit="Understanding Economic Development &middot; Consumer Rights", build=ch5),
]

SOLUTIONS = CHAPTERS
