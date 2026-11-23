"""Class 11 Business Studies — "Business Studies" (NCERT, kebs1 series): illustrated
solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT pages (kebs101-kebs111, Reprint 2026-27) that were downloaded and read. The
"Short Answer", "Long Answer", "Application" and case-study questions printed in each
chapter's EXERCISES are the source of truth; questions that depend on the student's own
project, survey, discussion or local observation are marked own(...) instead of
inventing an answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Business and economic activities", "8 to 12",
        do("\U0001F3EC", "Answer about business as an economic activity."),
        answers((("State the meaning of business. (Short Q4)", "an " + key("economic activity") + " involving the " + key("production and sale of goods and services") + " undertaken regularly with the motive of earning " + key("profit") + " by satisfying human needs"),
                 ("Why is business considered an economic activity? (Short Q1)", "because it is carried on to " + key("earn money or a livelihood") + ", not out of love, sympathy or emotion — so it is an economic, not a non-economic, activity"),
                 ("How do business, profession and employment differ?", key("business") + " provides goods and services for profit; a " + key("profession") + " renders expert personal service for a fee; " + key("employment") + " is working for another under a service contract for a salary or wage"),
                 ("How does business contribute to a country's economic development? (Short Q2)", "it creates " + key("goods, services, jobs and income") + ", uses resources productively, earns foreign exchange through trade and is regarded as the " + key("backbone of the economy")))),
        tip("A long history:", "between the 1st and 7th centuries CE India had one of the world's largest economies, and hundis (like the Surat hundi) were early instruments of safe money transfer.")))
    s.append(card(2, "Classifying industry and commerce", "12 to 17",
        do("\U0001F527", "Answer about the types of industry and the parts of commerce."),
        answers((("How would you classify business activities? (Short Q5)", "into " + key("industry") + " (producing or processing goods) and " + key("commerce") + " (trade plus the auxiliaries that help exchange)"),
                 ("What are the various types of industries? (Short Q6)", key("primary") + " (extractive and genetic), " + key("secondary") + " (manufacturing and construction) and " + key("tertiary") + " (service industries that support the others)"),
                 ("Explain two auxiliaries to trade. (Short Q7)", key("transport") + " removes the hindrance of place by moving goods; " + key("insurance") + " covers business risks such as fire and theft on a small premium (others are banking, warehousing and advertising)"),
                 ("What does commerce include?", key("trade") + " (buying and selling of goods) and the " + key("auxiliaries to trade") + " — transport, banking, insurance, warehousing and advertising — which remove the hindrances of person, place, time, risk, finance and information"))),
        tip("Industry vs commerce:", "mining iron ore is a primary industry, making steel from it is a secondary industry, and moving and selling the steel is commerce.")))
    s.append(card(3, "Profit, objectives and business risk", "17 to 21",
        do("\U0001F4B0", "Answer about why business exists and the risks it runs."),
        answers((("What is the role of profit in business? (Short Q8)", "profit is a " + key("source of income and finance for growth") + ", an index of " + key("efficiency") + ", society's approval of the firm's utility and the builder of its reputation — but it cannot be the only objective"),
                 ("Name some objectives of business besides profit. (Long Q6)", key("market standing") + ", " + key("innovation") + ", " + key("productivity") + ", acquiring " + key("physical and financial resources") + ", earning profit and meeting " + key("social responsibility")),
                 ("What is meant by business risk? (Short Q9)", "the possibility of " + key("inadequate profit or loss") + " due to uncertainties or unexpected events; risks are " + key("speculative") + " (gain or loss) or " + key("pure") + " (loss or no loss)"),
                 ("State the causes of business risk. (Short Q10)", key("natural") + " causes (flood, earthquake), " + key("human") + " causes (negligence, strikes, dishonesty), " + key("economic") + " causes (demand, competition, price, higher interest or taxes) and other causes (political trouble, machine failure)"))),
        tip("No risk, no gain:", "profit is the reward for risk taking — the greater the risk a firm bears, the higher its chance of profit.")))
    s.append(card(4, "Starting a business, and the case", "21 to 25",
        do("\U0001F4DD", "Answer about the factors in starting a business, then the case study."),
        answers((("What factors are to be considered while starting a business? (Long Q8)", key("selection of the type") + " of business, its " + key("size") + ", the " + key("location") + ", " + key("financing") + ", " + key("physical facilities") + ", a " + key("competent workforce") + ", " + key("tax planning") + " and finally " + key("launching the enterprise")),
                 ("Which objective of business is discussed in the Dipak Bharali case? (Case Q1)", key("innovation") + " — Dipak invented the eco-friendly 'Chaneki' device that made weft insertion about 40 times faster"),
                 ("Why does a business need multiple objectives? (Case Q3)", "because it must balance many needs — customers, workers, finance and society — so no single objective, not even profit, can ensure its " + key("survival and sustainable growth")))),
        own("The Activities (visiting a closed shop, the 'Make in India' investment project, the Try-it-yourself economic-activity exercise) are for your own research, project work and class discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Sole proprietorship and Joint Hindu family", "27 to 33",
        do("\U0001F3EA", "Answer about the two simplest forms of organisation."),
        answers((("What is a sole proprietorship? (Long Q1)", "a business " + key("owned, managed and controlled by one individual") + " who takes all the profit and bears all the risk; its chief merits are quick decisions, secrecy and direct incentive, and its limitation is " + key("unlimited liability") + " and limited funds and life"),
                 ("Why do many prefer sole proprietorship despite its limits? (Long Q6)", "it is " + key("easy to form and close") + ", gives the owner full control and all profits, keeps business secrets and suits small, personalised services like a local shop or salon"),
                 ("Who is the Karta in a Joint Hindu family business? (Short Q6c)", "the " + key("eldest member") + " (male or female) of the family, who manages the business and has " + key("unlimited liability") + " while the other coparceners' liability is limited to their share"),
                 ("Compare the status of a minor in a Joint Hindu family business and a partnership. (Short Q1)", "a minor is a " + key("coparcener by birth") + " in a Joint Hindu family business with liability limited to his share; in a partnership a minor can only be " + key("admitted to the benefits") + " with the consent of all partners"))),
        tip("Membership by birth:", "a Joint Hindu family business is governed by Hindu law, and under the Hindu Succession (Amendment) Act a married daughter has equal coparcenary rights.")))
    s.append(card(2, "Partnership — partners, types and deed", "33 to 40",
        do("\U0001F91D", "Answer about the partnership form of organisation."),
        answers((("Name the types of partners.", key("active") + ", " + key("sleeping (dormant)") + ", " + key("secret") + ", " + key("nominal") + " and " + key("partner by estoppel") + " — they differ in whether they bring capital, manage, share profit and how far they are liable"),
                 ("What is meant by 'partner by estoppel'? (Short Q5)", "a person who, by his own " + key("conduct or behaviour") + ", gives others the impression that he is a partner; he is then held " + key("liable for the firm's debts") + " to third parties even though he brings no capital and takes no part in management"),
                 ("What is a partnership deed?", "the " + key("written agreement") + " stating the terms of partnership — the firm's name, business, capital, " + key("profit-sharing ratio") + ", duties, salaries, interest and the way to admit, retire or settle disputes"),
                 ("Why do firms register although registration is optional? (Short Q2)", "because an " + key("unregistered firm") + " cannot sue third parties or other partners to enforce its claims, so firms register to gain these " + key("legal rights")))),
        tip("Two tests:", "partnerships are classed by duration (partnership at will / particular partnership) and by liability (general / limited).")))
    s.append(card(3, "Cooperative societies and companies", "40 to 51",
        do("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "Answer about cooperatives and the joint stock company."),
        answers((("How does a cooperative society show democracy? (Short Q4)", "it is a " + key("voluntary association") + " run on " + key("'one member, one vote'") + " regardless of capital, with an elected managing committee — so control is democratic and open to all, serving members' welfare, not just profit"),
                 ("Name the types of cooperative societies.", key("consumers'") + ", " + key("producers'") + ", " + key("marketing") + ", " + key("farmers'") + ", " + key("credit") + " and " + key("cooperative housing") + " societies"),
                 ("Briefly explain perpetual succession and common seal. (Short Q6a, 6b)", key("perpetual succession") + " means a company's existence is unaffected by the death or exit of members; the " + key("common seal") + " was the company's official signature on documents (now optional)"),
                 ("State the privileges of a private company. (Short Q3)", "it can be formed by just " + key("two members") + " (seven for public), needs no " + key("prospectus") + ", can start business on incorporation, needs only " + key("two directors") + " (three for public) and keeps no index of members"))),
        tip("Who owns a company:", "a private company has 2 to 200 members; a public company needs at least 7 members and has no upper limit, and may raise capital from the public.")))
    s.append(card(4, "Choosing a form, and the cases", "51 to 56",
        do("⚖️", "Answer the application questions on choosing a form."),
        answers((("In which form is one owner's trade agreement binding on the others? (App Q1)", "a " + key("partnership") + " — every partner is an agent of the firm, so an act done by one partner in the ordinary course of business " + key("binds all the partners")),
                 ("Creditors are owed Rs 80,000 but assets are only Rs 50,000 — what can they do? (App Q2)", "because liability is " + key("unlimited") + ", creditors can recover the shortfall from the owners' " + key("personal property") + "; in a partnership the liability is " + key("joint and several") + ", so either Anthony or Akbar can be made to pay the full amount and then recover from the other"),
                 ("Why is choosing the right form important? (Long Q3)", "the form fixes the " + key("liability, continuity, control, funds and legal formalities") + "; the choice weighs initial cost, liability, continuity, capital need, managerial ability, control and the nature of business"))),
        own("Application Q3 (Kiran's retail chain going nationwide), the Projects on neighbourhood shops and societies, and the Assignment on drafting a partnership deed are for your own case analysis and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Public sector and private sector", "59 to 62",
        do("\U0001F3DB️", "Answer about the two sectors of the economy."),
        answers((("Explain the concept of public sector and private sector. (Short Q1)", "the " + key("private sector") + " is owned and run by private individuals for profit; the " + key("public sector") + " is owned and run by the " + key("government") + " for public welfare and national development"),
                 ("State the types of organisation in the private sector. (Short Q2)", key("sole proprietorship") + ", " + key("joint Hindu family business") + ", " + key("partnership") + ", " + key("cooperative societies") + " and " + key("joint stock companies")),
                 ("What kinds of organisation come under the public sector? (Short Q3)", key("departmental undertakings") + ", " + key("statutory (public) corporations") + " and " + key("government companies")),
                 ("What is a government company? (Short Q5)", "a company registered under the " + key("Companies Act, 2013") + " in which at least " + key("51 per cent of the paid-up capital") + " is held by the central and/or state government; it is preferred because it is easy to form, has autonomy and can compete with private firms"))),
        tip("A government company's identity:", "it keeps a separate legal status and business freedom, yet the government holds the controlling stake and answers for it in Parliament.")))
    s.append(card(2, "Forms of public enterprise", "62 to 68",
        do("\U0001F3ED", "Answer about departmental undertakings and statutory corporations."),
        answers((("What is a departmental undertaking?", "the " + key("oldest form") + ", run as a " + key("department of a ministry") + " (like the Railways and Post); it is financed from the government budget and is fully controlled by the ministry, but lacks flexibility"),
                 ("What is a statutory corporation?", "a public enterprise set up by a " + key("special Act of Parliament or a state legislature") + " that defines its powers; it is a " + key("body corporate") + " with its own name, autonomy in finance and management, yet publicly accountable"),
                 ("How does the government maintain regional balance? (Short Q6)", "by deliberately setting up " + key("public enterprises in backward regions") + " to bring industry, jobs, infrastructure and income to areas the private sector avoids"),
                 ("What was the role of the public sector before 1991? (Long Q2)", "to build " + key("basic and heavy industries") + ", infrastructure and self-reliance, create employment, reduce inequality and regional imbalance, and occupy the 'commanding heights' of the economy"))),
        tip("Fewer reserved areas:", "the 1956 policy reserved 17 industries for the public sector; the 1991 policy cut this to 8, and by 2001 only 3 remained — atomic energy, arms and rail transport.")))
    s.append(card(3, "Global enterprises, joint ventures and PPP", "68 to 74",
        do("\U0001F30D", "Answer about multinationals and partnerships with private firms."),
        answers((("Why are global enterprises (MNCs) considered superior? (Long Q4)", "because of their " + key("huge capital and advanced technology") + ", worldwide " + key("marketing and brand network") + ", professional management and expansion through subsidiaries that let them dominate many markets"),
                 ("What is a joint venture, and its two types? (Long Q5)", "two or more firms " + key("pooling resources for a common purpose") + "; it may be a " + key("contractual joint venture") + " (no new entity) or an " + key("equity-based joint venture") + " (a jointly-owned company is formed)"),
                 ("What are the benefits of a joint venture? (Long Q5)", "access to " + key("more money, new technology, markets and skills") + ", " + key("shared risk") + ", economies of scale and a faster entry into foreign markets"),
                 ("State the meaning of public private partnership. (Short Q7)", "a long-term arrangement in which a " + key("government body and a private firm") + " jointly provide a public service or build infrastructure (like a road or airport), sharing the investment, risk and returns"))),
        tip("The 1991 shift:", "the New Industrial Policy of 1991 opened most industries to the private sector, began disinvestment and made public enterprises compete rather than monopolise.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Services and banking", "79 to 90",
        do("\U0001F4BC", "Answer about the nature of services and the banks that provide them."),
        answers((("Define services and goods. (Short Q1)", key("goods") + " are tangible physical products that can be stored and owned; " + key("services") + " are " + key("intangible") + " activities (like banking or transport) that are produced and consumed together and cannot be stored"),
                 ("What are the distinct characteristics of services? (Long Q1)", key("intangibility") + ", " + key("inconsistency") + " (not standardised), " + key("inseparability") + " from the provider, " + key("inventory") + " problems (cannot be stored) and " + key("involvement") + " of the customer in their delivery"),
                 ("Name the types of banks.", key("commercial banks") + ", " + key("cooperative banks") + ", " + key("specialised banks") + " and the " + key("central bank") + " (the RBI, which controls the whole banking system)"),
                 ("What is e-banking, and its advantages? (Short Q2)", "banking done " + key("electronically over the internet") + "; it offers " + key("24-hour, anywhere banking") + ", faster transfers, lower cost, convenience for the customer and a wider reach for the bank"))),
        tip("Everyday banking words:", "commercial banks accept deposits and lend, giving overdraft and cash-credit facilities, discounting bills and remitting funds.")))
    s.append(card(2, "Match the bank account to its description", "90, 91",
        do("\U0001F9E9", "Match each type of account with what it offers (textbook Column A to Column B)."),
        match([("", "Escrow Account"), ("", "Multiple Option Deposit"), ("", "Savings Account"), ("", "Current Account"), ("", "Fixed Deposit Account")],
              [("", "A temporary pass-through account held by a third party until a transaction between two parties is complete"), ("", "Surplus in the savings account is moved to a fixed deposit, giving term-deposit interest with the freedom of partial withdrawal"), ("", "A modest account giving free cheque books and internet banking; students can even open it with zero balance"), ("", "Allows unlimited transactions with an overdraft facility and internet banking, suited to businesses"), ("", "A deposit kept for a fixed term, from 7 days up to a maximum of 10 years")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("One more account:", "a Demat account holds shares and securities in electronic form, so you can buy and sell them without paper certificates.")))
    s.append(card(3, "Insurance and its principles", "92 to 100",
        do("\U0001F6E1️", "Answer about insurance and the types of risk it covers."),
        answers((("Explain the principles of insurance. (Short Q4)", key("utmost good faith") + " (disclose all material facts), " + key("insurable interest") + " (you must gain by the subject's safety and lose by its loss) and " + key("indemnity") + " (compensation only for the actual loss, so you do not profit)"),
                 ("Describe the types of insurance. (Long Q4)", key("life insurance") + " covers the risk to human life and is not a contract of indemnity; " + key("fire insurance") + " covers loss by fire; " + key("marine insurance") + " covers ships, cargo and freight against sea perils"),
                 ("Why is life insurance not a contract of indemnity?", "because the " + key("value of a human life cannot be measured in money") + ", so the insurer pays the agreed sum assured rather than the 'actual loss'"))),
        tip("Good faith matters:", "every insurance contract rests on utmost good faith — a buyer must reveal, for example, past illness for life cover or fire-safety details for fire cover.")))
    s.append(card(4, "Communication and warehousing", "100 to 108",
        do("\U0001F4EE", "Answer about postal, telecom and warehousing services, then the project."),
        answers((("Write a note on telecom services for business. (Short Q3)", key("cellular mobile, fixed-line, cordless, VSAT and internet") + " services that let firms " + key("communicate quickly") + " with suppliers and customers anywhere, place orders and provide after-sales support"),
                 ("Explain warehousing and its functions. (Short Q5)", key("storing goods") + " safely from production until they are needed, which creates " + key("time utility") + "; its functions are consolidation, breaking bulk, stockpiling, price stabilisation, financing and grading of goods"),
                 ("Name the types of warehouses.", key("private") + ", " + key("public") + ", " + key("bonded") + " (holding imported goods until duty is paid), " + key("government") + " and " + key("cooperative") + " warehouses"))),
        own("The Projects (listing services you use, visiting a bank to collect scheme leaflets, and the account-matching field activity) are for your own survey and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "e-business versus traditional business", "113 to 120",
        do("\U0001F4BB", "Answer about electronic business and how it differs from the old way."),
        answers((("State three differences between e-business and traditional business. (Short Q1)", "e-business runs on an " + key("electronic network") + " not a physical shop, works " + key("24x7 across the globe") + " not in fixed local hours, and needs " + key("little physical setup") + " while traditional business needs premises and face-to-face contact"),
                 ("Describe two applications of e-business. (Short Q2)", key("B2B commerce") + " (business buying from business, e.g. a firm ordering parts online) and " + key("B2C commerce") + " (business selling to consumers, e.g. online shopping); others are " + key("C2C") + " and intra-B commerce"),
                 ("Discuss the salient aspects of B2C commerce. (Long Q4)", "a " + key("business sells directly to consumers") + " online, handling browsing, ordering, payment and delivery, plus pre-sale information and " + key("after-sales support") + " through the website"),
                 ("Why are e-business and outsourcing called the emerging modes of business? (Long Q1)", "because " + key("digital technology and the internet") + " have made them fast-growing new ways of doing business, driven by lower cost, global reach, speed and the wish to " + key("focus on core competence")))),
        tip("Doing business online:", "e-business is wider than e-commerce — it covers not only buying and selling but also internal firm processes done electronically.")))
    s.append(card(2, "Online trading, outsourcing and risks", "120 to 132",
        do("\U0001F310", "Answer about online transactions and the security they need."),
        answers((("Elaborate the steps in online trading. (Long Q2)", key("register") + " on the site and create an account, " + key("place an order") + " by adding items to the cart, choose a " + key("payment mode") + " (card, net-banking, UPI or cash-on-delivery) and receive " + key("delivery") + " of the goods"),
                 ("Evaluate the need for outsourcing. (Long Q3)", "firms outsource to " + key("focus on their core business") + ", cut cost, use expert external agencies and gain quality; its limits are " + key("loss of control") + ", confidentiality risks and possible ethical concerns"),
                 ("Describe the data storage and transmission risks in e-business. (Short Q3)", key("transaction risks") + ", data stolen or altered in transit (" + key("hacking and tampering") + "), viruses, and threats to " + key("privacy and security") + " of stored customer information"))),
        tip("Stay safe online:", "e-business needs passwords, encryption and secure gateways to guard against fraud, and 'KPO' is higher-skill knowledge work outsourced along with routine 'BPO' tasks.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Social responsibility of business", "137 to 145",
        do("\U0001F91D", "Answer about a business's duty to society."),
        answers((("What is social responsibility of business, and how is it different from legal responsibility? (Short Q1)", "the " + key("obligation to act in ways that benefit society") + " beyond the owners' interest; " + key("legal responsibility") + " is only obeying the law, while social responsibility is a " + key("voluntary, wider duty") + " to all stakeholders"),
                 ("What are the major areas of social responsibility? (Short Q5)", "responsibility towards " + key("owners") + " (fair return), " + key("workers") + " (fair wages, good conditions), " + key("consumers") + " (quality at fair prices), the " + key("government") + " (paying taxes, obeying law) and the " + key("community") + " (environment and welfare)"),
                 ("Give arguments for and against social responsibility. (Long Q1)", key("For") + ": firms use society's resources, need public image and can prevent regulation. " + key("Against") + ": it raises costs, dilutes the profit motive and firms may lack the social skills to do it"))),
        tip("A social institution:", "a business depends on society for resources, labour and markets, so it is more than a profit-making unit.")))
    s.append(card(2, "The environment and business ethics", "145 to 154",
        do("♻️", "Answer about pollution and ethical conduct in business."),
        answers((("What is environmental pollution? (Short Q2)", "the " + key("injection of harmful substances or energy") + " into the environment, damaging air, water and land and harming living things"),
                 ("Briefly explain air, water and land pollution. (Short Q4)", key("air pollution") + " from smoke and gases of factories and vehicles; " + key("water pollution") + " from dumping chemicals and waste into rivers; " + key("land pollution") + " from solid waste and chemicals that spoil the soil"),
                 ("What is business ethics, and its basic elements? (Short Q3)", "the " + key("moral principles and standards of right conduct") + " in business; its elements are " + key("top-management commitment") + ", a " + key("code of conduct") + ", a compliance mechanism, ethics training and " + key("involvement of employees")),
                 ("What does the Companies Act 2013 say about CSR? (Short Q6 / Long Q7)", "companies with net worth of " + key("Rs 500 crore") + " or turnover of " + key("Rs 1,000 crore") + " or net profit of " + key("Rs 5 crore") + " or more must spend at least " + key("2 per cent of their average net profit") + " of the last three years on CSR"))),
        own("The Projects (writing a classroom code of ethics, naming socially responsible and irresponsible companies, and a report on a company's CSR) are for your own research and class work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Promotion — the first stage", "155 to 158",
        do("\U0001F4A1", "Answer about how a company is promoted."),
        answers((("Name the stages in the formation of a company. (Short Q1)", key("promotion") + ", " + key("incorporation") + " (registration) and " + key("subscription of capital") + "; a public company must also raise capital before starting business"),
                 ("What is meant by 'promotion'? (Long Q1)", "the first stage, where a " + key("promoter conceives the business idea") + ", investigates its feasibility, assembles resources and prepares the documents to get the company registered"),
                 ("Discuss the legal position of promoters. (Long Q1)", "a promoter is " + key("neither an agent nor a trustee") + " of the yet-to-be-formed company, but stands in a " + key("fiduciary position") + " — he must act in good faith and not make a secret profit"),
                 ("What are the steps a promoter takes? (Long Q2)", "identify the " + key("business opportunity") + ", do a feasibility study, name the company and get it approved, and prepare the " + key("Memorandum, Articles and other documents") + " for registration"))),
        tip("Who starts it:", "the promoter does the groundwork, but is personally liable for pre-incorporation contracts unless the company later adopts them.")))
    s.append(card(2, "Incorporation and its documents", "158 to 164",
        do("\U0001F4DC", "Answer about registering the company and its key documents."),
        answers((("What is the Memorandum of Association, and its clauses? (Long Q3)", "the company's " + key("charter defining its powers and scope") + "; its clauses are the " + key("name") + ", " + key("registered office") + ", " + key("objects") + ", " + key("liability") + ", " + key("capital") + " and " + key("association (subscription)") + " clauses"),
                 ("Distinguish the Memorandum from the Articles of Association. (Long Q4)", "the " + key("Memorandum") + " governs the company's relation with the " + key("outside world") + " and defines its objects; the " + key("Articles") + " are the " + key("internal rules") + " for management, and must stay within the Memorandum"),
                 ("What is the Certificate of Incorporation? (Long Q5)", "the certificate the " + key("Registrar issues on registration") + "; it is the company's " + key("'birth certificate'") + ", proving it is now a legal person that can own property, sue and be sued"),
                 ("List the documents for incorporation. (Short Q2)", "the " + key("Memorandum") + " and " + key("Articles of Association") + ", the agreement with any proposed director, a " + key("statutory declaration") + ", and details of the registered office and directors"))),
        tip("The objects clause:", "it is the most important clause — a company cannot legally do anything beyond the objects stated in it.")))
    s.append(card(3, "Capital subscription and SEBI", "164 to 169",
        do("\U0001F4C8", "Answer about raising capital from the public."),
        answers((("At which stage does a company interact with SEBI? (Short Q5)", "at the " + key("capital subscription stage") + ", when a public company plans to raise money from the public — it must follow " + key("SEBI's guidelines") + " before issuing a prospectus"),
                 ("What is a prospectus, and is it always needed? (Short Q3)", "an " + key("invitation to the public to buy shares or debentures") + "; it is needed only when a public company raises capital from the public — a " + key("private company") + " never issues one"),
                 ("Briefly explain 'Return of Allotment'. (Short Q4)", "a " + key("statement filed with the Registrar") + " after shares are allotted, giving the number of shares allotted, the allottees' names and the amount received"))),
        own("The Project (visiting the Registrar of Companies to learn the actual registration procedure and the obstacles firms face) is for your own field research.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Business finance and owners' funds", "171 to 180",
        do("\U0001F4B0", "Answer about why finance is needed and the owners' own sources."),
        answers((("What is business finance, and why do firms need funds? (Short Q1)", "the " + key("money required to run a business") + "; funds are needed for " + key("fixed capital") + " (land, buildings, machinery), " + key("working capital") + " (day-to-day costs) and for growth and modernisation"),
                 ("What is the difference between internal and external sources? (Short Q3)", key("internal sources") + " are generated within the firm (retained earnings, surplus), while " + key("external sources") + " come from outside — shares, debentures, loans, deposits and trade credit"),
                 ("What preferential rights do preference shareholders enjoy? (Short Q4)", "a " + key("fixed rate of dividend") + " paid before equity, and a " + key("prior right to repayment of capital") + " if the company is wound up — but normally no voting rights"),
                 ("What advantages do debentures have over equity shares? (Long Q3)", "debentures carry a " + key("fixed interest") + " and do not dilute " + key("control or ownership") + ", interest is a " + key("tax-deductible") + " expense, and they are safer and cheaper to serve when earnings are stable"))),
        tip("Owners vs borrowers:", "equity shares are owners' funds (no fixed return, full risk), while debentures and loans are borrowed funds (fixed interest, repayable).")))
    s.append(card(2, "Borrowed funds and global sources", "180 to 196",
        do("\U0001F3E6", "Answer about short-term credit and international finance."),
        answers((("Explain trade credit and bank credit as short-term finance. (Long Q1)", key("trade credit") + " is credit a supplier gives a buyer for goods bought, needing no security; " + key("bank credit") + " is short-term finance from banks as " + key("cash credit, overdraft, loans or discounting of bills")),
                 ("State the merits and demerits of public deposits and retained earnings. (Long Q4)", key("public deposits") + " are simple and need no security but are unreliable for long-term needs; " + key("retained earnings") + " are a cost-free, permanent cushion but depend on profits and may displease shareholders"),
                 ("Name three special financial institutions and their aim. (Short Q5)", key("IFCI, IDBI and ICICI") + " (and SFCs) — set up to provide " + key("medium and long-term finance") + " to industry for setting up, expansion and modernisation where banks fell short"),
                 ("What is the difference between GDR and ADR? (Short Q6)", "both are ways to raise money abroad against a company's shares; a " + key("GDR (Global Depository Receipt)") + " is issued in several countries, while an " + key("ADR (American Depository Receipt)") + " is issued and traded only in the " + key("United States")))),
        tip("Choosing a source:", "a firm weighs cost, risk, control, the period of need and the state of the capital market before picking a source of finance.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "What is an MSME?", "202 to 206",
        do("\U0001F3EA", "Answer the short questions on micro, small and medium enterprises."),
        answers((("In which year was the MSMED Act passed? (Very Short Q1)", "the " + key("MSMED Act was passed in 2006") + " and came into force in October 2006"),
                 ("What is a micro enterprise? (Very Short Q2)", "under the revised definition, one with investment in plant and machinery up to " + key("Rs 1 crore") + " and turnover up to " + key("Rs 5 crore")),
                 ("What are the parameters used to measure the size of an MSME? (Short Q5)", "the " + key("investment in plant and machinery or equipment") + " and the " + key("annual turnover") + " of the enterprise"),
                 ("What is meant by Village and Khadi industry? (Short Q6)", key("village industries") + " are units in rural areas making goods or services with low per-head investment; " + key("khadi") + " is hand-spun and hand-woven cloth — both are promoted for " + key("rural employment")))),
        tip("The new yardstick:", "small enterprises go up to Rs 10 crore investment and Rs 50 crore turnover; medium enterprises up to Rs 50 crore investment and Rs 250 crore turnover.")))
    s.append(card(2, "MSMEs, entrepreneurship and problems", "206 to 212",
        do("\U0001F680", "Answer about the role of small business and entrepreneurship."),
        answers((("State the meaning of entrepreneurship. (Short Q2)", "the " + key("process of setting up and running one's own enterprise") + " — spotting an opportunity, taking risks, organising resources and innovating to create value"),
                 ("Are MSME and entrepreneurship connected? (Short Q3)", "yes — MSMEs are usually " + key("started and run by entrepreneurs") + ", and they give entrepreneurship a low-cost platform to " + key("innovate, create jobs and grow")),
                 ("State the role of MSMEs in a country's development. (Short Q4)", "they " + key("create large-scale employment") + " with little capital, use local resources and skills, support balanced " + key("regional development") + ", feed big industries and boost exports"),
                 ("State three major problems faced by MSMEs. (Short Q7)", "shortage of " + key("finance") + ", difficulty in " + key("marketing") + " their products, and problems of " + key("raw material, technology, power and competition") + " from large firms"))),
        own("The Projects (profiling a local MSME with a questionnaire, and charting your state's GI-tag products) are for your own field survey and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Internal trade and wholesalers", "216 to 224",
        do("\U0001F6D2", "Answer about internal trade and the role of the wholesaler."),
        answers((("What is meant by internal trade? (Short Q1)", "the " + key("buying and selling of goods and services within the boundaries of a country") + "; it is of two kinds — " + key("wholesale trade") + " and " + key("retail trade")),
                 ("How does market information from wholesalers benefit manufacturers? (Short Q4)", "wholesalers are close to the market, so they pass on " + key("information about customer tastes, demand and competition") + ", helping the manufacturer plan " + key("production and pricing")),
                 ("How does the wholesaler help a manufacturer enjoy economies of scale? (Short Q5)", "by placing " + key("large, bulk orders") + ", the wholesaler lets the maker produce " + key("continuously on a large scale") + ", lowering cost per unit"),
                 ("What services do wholesalers offer manufacturers? (Short Q8)", "they " + key("grant large orders and finance") + ", bear " + key("marketing risk") + ", store goods, provide market information and " + key("distribute") + " goods so the maker can focus on production"))),
        tip("The chain of trade:", "goods flow from manufacturer to wholesaler to retailer to the final consumer, each middleman adding a useful service.")))
    s.append(card(2, "Retailers — itinerant and fixed shop", "224 to 232",
        do("\U0001F3EA", "Answer about the small retailers of internal trade."),
        answers((("What are the characteristics of fixed shop retailers? (Short Q2)", "they trade from a " + key("permanent premises") + ", deal in larger stock and variety, enjoy more " + key("customer trust and credit standing") + ", and may offer services like home delivery and after-sales support"),
                 ("How would you differentiate street traders from street shops? (Short Q7)", key("street traders (hawkers)") + " are mobile, carrying goods to busy spots with no fixed place; " + key("street shops") + " sit at a fixed roadside spot and sell low-price goods to passers-by"),
                 ("Why do itinerant traders survive despite big retailers? (Long Q1)", "they take " + key("goods to the customer's doorstep") + ", need little capital, deal in daily-use items, offer bargaining and credit, and reach " + key("areas large shops ignore")),
                 ("Distinguish single line stores from speciality stores. (Short Q6)", "a " + key("single line store") + " keeps many varieties within " + key("one line of products") + " (say all stationery); a " + key("speciality store") + " deals in " + key("one type of product") + " of a line (say only school uniforms)"))),
        tip("Two tests for a retailer:", "retailers are classed by whether they have a fixed shop, and by the scale of their operation (small or large).")))
    s.append(card(3, "Large retailers and trade promotion", "232 to 244",
        do("\U0001F3EC", "Answer about large-scale retailing and the bodies that promote trade."),
        answers((("Discuss the features of a departmental store, and how it differs from chain stores. (Long Q2)", "a " + key("departmental store") + " sells " + key("many kinds of goods under one roof") + " in separate departments, centrally located; " + key("chain (multiple) stores") + " are many " + key("identical shops in different localities") + " each selling one line of goods"),
                 ("Why are consumer cooperative stores less expensive? (Long Q3)", "they " + key("buy directly from producers") + ", cutting out middlemen, run on " + key("low overheads") + " and aim at member welfare, not profit, so they can sell cheaper"),
                 ("Explain the usefulness of mail-order houses. (Long Q5)", "they sell " + key("by post without a shop") + ", reaching distant customers cheaply; they best suit " + key("graded, branded, low-weight goods") + " that do not need inspection before buying"),
                 ("What services do retailers offer consumers? (Short Q9)", "a " + key("ready supply of varied goods") + " in small lots near home, " + key("information and advice") + ", credit, home delivery and after-sales service"))),
        own("The Projects (classifying local retailers, studying second-hand sellers, comparing two stores, and the GST-rate classification activity) are for your own survey and class work; GST was rolled out on 1 July 2017.")))
    return s


# ---------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "International business and its modes", "247 to 260",
        do("\U0001F30F", "Answer about trade and business across borders."),
        answers((("Differentiate international trade from international business. (Short Q1)", key("international trade") + " is only the " + key("export and import of goods and services") + " between countries; " + key("international business") + " is wider — it also covers foreign investment, licensing, joint ventures and production abroad"),
                 ("What is the major reason underlying trade between nations? (Short Q3)", "the " + key("unequal distribution of resources") + " — no country can produce all it needs as cheaply as others, so nations " + key("specialise and exchange") + " for mutual gain"),
                 ("Discuss three advantages of international business. (Short Q2)", "it earns " + key("foreign exchange") + ", lets firms use " + key("surplus capacity and earn more") + ", widens the market and prospects for growth, and improves the country's " + key("standard of living") + " through variety of goods"),
                 ("Differentiate contract manufacturing from a wholly owned subsidiary. (Short Q4)", "in " + key("contract manufacturing") + " a firm gets another country's producer to make goods to its specification; a " + key("wholly owned subsidiary") + " is a company the firm " + key("fully owns and controls abroad") + ", needing heavy investment and risk"))),
        tip("Many ways in:", "a firm can enter global markets by exporting/importing, contract manufacturing, licensing or franchising, joint ventures, or setting up a wholly owned subsidiary.")))
    s.append(card(2, "Export and import documents", "260 to 276",
        do("\U0001F4E6", "Answer about the key documents of foreign trade."),
        answers((("What is a bill of lading, and how does it differ from a bill of entry? (Short Q6)", "a " + key("bill of lading") + " is the shipping company's receipt and document of title for goods sent by sea; a " + key("bill of entry") + " is a form the " + key("importer fills for customs") + " to clear and assess duty on arriving goods"),
                 ("What is a letter of credit, and why does an exporter need it? (Short Q7)", "a " + key("guarantee by the importer's bank") + " to pay the exporter up to a stated amount; the exporter needs it as " + key("assurance of payment") + " and to raise pre-shipment finance"),
                 ("Why must an export firm go for pre-shipment inspection? (Short Q5)", "because the government requires that goods meet " + key("quality standards") + " before export; the " + key("Export Inspection Council") + " inspects and certifies them to protect the country's trade reputation"),
                 ("Discuss the process of securing payment for exports. (Short Q8)", "the exporter sends the " + key("shipping documents and a bill of exchange") + " through a bank; the importer pays (sight draft) or accepts (usance draft), and on " + key("retirement of documents") + " the bank releases them and remits the money"))),
        tip("A document for each step:", "trade enquiry, proforma invoice, letter of credit, shipping bill, mate's receipt, bill of lading and bill of exchange each carry the deal forward.")))
    s.append(card(3, "Executing export and import orders", "260 to 276",
        do("\U0001F6A2", "Answer the long questions on the trade procedures."),
        answers((("Describe the procedure Rekha Garments follows to export trousers. (Long Q4)", "receive the order and an " + key("enquiry, then send a proforma invoice") + "; obtain the " + key("IEC number and registration") + ", arrange a letter of credit, get goods made and " + key("pre-shipment inspected") + ", clear excise and customs, load the goods against a " + key("mate's receipt and bill of lading") + ", send a shipment advice and claim payment"),
                 ("Describe the procedure to import textile machinery from Canada. (Long Q5)", "make a " + key("trade enquiry and receive a proforma invoice") + ", obtain an " + key("import licence and foreign exchange") + ", place an " + key("indent (order)") + ", arrange a letter of credit, receive the " + key("shipment advice and documents") + ", and clear the goods through customs with a " + key("bill of entry")),
                 ("Why is exporting a better entry route than a wholly owned subsidiary? (Long Q3)", "exporting needs " + key("far less investment and risk") + ", can be started quickly and withdrawn easily, while a subsidiary ties up " + key("heavy capital") + " and exposes the firm to the foreign country's full political and business risk"))),
        own("Long Answer Q6 (IMF) and Q7 (WTO) ask about international institutions that are not covered in the pages of this reprinted chapter, so read your current edition's institutional section before answering them.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Business, Trade and Commerce.pdf",
         title="Business, Trade and Commerce", unit="Business Studies &middot; Nature and Purpose of Business", build=ch1),
    dict(number=2, file="02 - Forms of Business Organisation.pdf",
         title="Forms of Business Organisation", unit="Business Studies &middot; Forms of Business Organisation", build=ch2),
    dict(number=3, file="03 - Private, Public and Global Enterprises.pdf",
         title="Private, Public and Global Enterprises", unit="Business Studies &middot; Public, Private and Global Enterprises", build=ch3),
    dict(number=4, file="04 - Business Services.pdf",
         title="Business Services", unit="Business Studies &middot; Business Services", build=ch4),
    dict(number=5, file="05 - Emerging Modes of Business.pdf",
         title="Emerging Modes of Business", unit="Business Studies &middot; Emerging Modes of Business", build=ch5),
    dict(number=6, file="06 - Social Responsibilities of Business and Business Ethics.pdf",
         title="Social Responsibilities of Business and Business Ethics", unit="Business Studies &middot; Social Responsibility and Business Ethics", build=ch6),
    dict(number=7, file="07 - Formation of a Company.pdf",
         title="Formation of a Company", unit="Business Studies &middot; Formation of a Company", build=ch7),
    dict(number=8, file="08 - Sources of Business Finance.pdf",
         title="Sources of Business Finance", unit="Business Studies &middot; Sources of Business Finance", build=ch8),
    dict(number=9, file="09 - MSME and Business Entrepreneurship.pdf",
         title="MSME and Business Entrepreneurship", unit="Business Studies &middot; MSME and Entrepreneurship", build=ch9),
    dict(number=10, file="10 - Internal Trade.pdf",
         title="Internal Trade", unit="Business Studies &middot; Internal Trade", build=ch10),
    dict(number=11, file="11 - International Business.pdf",
         title="International Business", unit="Business Studies &middot; International Business", build=ch11),
]

SOLUTIONS = CHAPTERS
