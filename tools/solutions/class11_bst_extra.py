# -*- coding: utf-8 -*-
"""Class 11 Business Studies — "Business Studies" (NCERT, kebs1 series): notes for
the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (kebs101-kebs111, Reprint 2026-27). The
Quick Summary opens with a short "what this chapter teaches" explanation, then the key
points and words. The Question Bank uses pick / blanks / ask (questions with answers).
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Business, Trade and Commerce
        teach="This chapter explains what business is as an economic activity, how it differs from profession and "
              "employment, how business activities are classified into industry and commerce (with their types), the "
              "objectives of business beyond profit, the nature and causes of business risk, and the factors to "
              "consider while starting a business.",
        points=[("\U0001F3EC", "Business is an economic activity carried on regularly to earn profit."),
                ("\U0001F527", "Business splits into industry (making goods) and commerce (trade + auxiliaries)."),
                ("\U0001F4B0", "Profit is one objective; firms also need innovation, productivity and social duty."),
                ("⚠️", "Profit is the reward for bearing business risk, which can be reduced but not removed.")],
        words=[("\U0001F3EC", "business"), ("\U0001F527", "industry"), ("\U0001F6D2", "commerce"), ("\U0001F504", "trade"),
               ("\U0001F69A", "auxiliaries"), ("\U0001F4B0", "profit"), ("⚠️", "risk"), ("\U0001F4BC", "entrepreneur")],
        remember="Business means producing and selling goods and services regularly for profit by satisfying needs.",
        pick=[("Industry that extracts products from nature is primary / tertiary.", "primary"),
              ("Buying and selling of goods is called trade / transport.", "trade"),
              ("Speculative risk involves gain or loss / only loss.", "gain or loss"),
              ("Profit is the reward for risk taking / capital only.", "risk taking")],
        blanks=[("\U0001F527", "Making steel from iron ore is a secondary %s.", "industry"),
                ("\U0001F69A", "Transport, banking and insurance are auxiliaries to %s.", "trade"),
                ("\U0001F6E1️", "The risk of fire or theft, which brings loss or no loss, is called a pure %s.", "risk"),
                ("\U0001F4BC", "The process of setting up one's own business is called %s.", "entrepreneurship")],
        ask=[("State the meaning of business.", "An <b>economic activity</b> involving the <b>production and sale of goods and services</b> done regularly to earn <b>profit</b>."),
             ("What are the three types of industries?", "<b>Primary</b> (extractive and genetic), <b>secondary</b> (manufacturing and construction) and <b>tertiary</b> (service)."),
             ("Why is profit not the only objective of business?", "Because a firm must also serve <b>customers, workers and society</b> to survive and grow in the long run.")]),
    2: dict(  # Forms of Business Organisation
        teach="This chapter explains the main forms of business organisation — sole proprietorship, Joint Hindu "
              "family business, partnership, cooperative society and joint stock company — with their features, "
              "merits and limitations, the types of partners and partnerships, the partnership deed, the private and "
              "public company, and the factors that decide the right form.",
        points=[("\U0001F3EA", "A sole proprietor owns, runs and bears all risk alone, with unlimited liability."),
                ("\U0001F91D", "A partnership shares capital, management and unlimited liability among partners."),
                ("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "A cooperative society is a voluntary group run on one-member-one-vote."),
                ("\U0001F3E2", "A company is a separate legal person with limited liability and perpetual succession.")],
        words=[("\U0001F3EA", "sole trader"), ("\U0001F46A", "Karta"), ("\U0001F91D", "partnership"), ("\U0001F4DC", "deed"),
               ("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "cooperative"), ("\U0001F3E2", "company"), ("♾️", "perpetual succession"), ("\U0001F4C8", "shares")],
        remember="Each form trades off ease of forming, liability, control, funds and continuity differently.",
        pick=[("A sole proprietor's liability is limited / unlimited.", "unlimited"),
              ("The head of a Joint Hindu family business is the Karta / promoter.", "Karta"),
              ("A cooperative society works on one-member-one-vote / one-share-one-vote.", "one-member-one-vote"),
              ("A private company has a minimum of 2 / 7 members.", "2")],
        blanks=[("\U0001F3EA", "A business owned and run by a single person is a sole %s.", "proprietorship"),
                ("\U0001F4DC", "The written agreement among partners is called the partnership %s.", "deed"),
                ("\U0001F575️", "A partner who gives the impression of being a partner is a partner by %s.", "estoppel"),
                ("♾️", "A company's unaffected continuity despite members leaving is called perpetual %s.", "succession")],
        ask=[("Name the five forms of business organisation.", "<b>Sole proprietorship, Joint Hindu family business, partnership, cooperative society and joint stock company.</b>"),
             ("What is a partner by estoppel?", "A person who, by his <b>own conduct</b>, makes others believe he is a partner and is then <b>held liable</b> for the firm's debts."),
             ("How many members and directors can a private company have?", "A minimum of <b>2 members</b> (maximum 200) and at least <b>2 directors</b>.")]),
    3: dict(  # Private, Public and Global Enterprises
        teach="This chapter explains the private and public sectors, the three forms of public enterprise "
              "(departmental undertaking, statutory corporation and government company), the changing role of the "
              "public sector after the 1991 policy, global enterprises (MNCs), and joint ventures and public private "
              "partnerships.",
        points=[("\U0001F3DB️", "The public sector is government-owned for welfare; the private sector works for profit."),
                ("\U0001F3ED", "Public enterprises take three forms: departmental, statutory and government company."),
                ("\U0001F30D", "Global enterprises (MNCs) have huge capital, technology and worldwide markets."),
                ("\U0001F91D", "Joint ventures and PPPs let firms pool resources and share risk.")],
        words=[("\U0001F3DB️", "public sector"), ("\U0001F3E2", "private sector"), ("\U0001F4CB", "departmental undertaking"), ("⚖️", "statutory corporation"),
               ("\U0001F3E6", "government company"), ("\U0001F30D", "MNC"), ("\U0001F91D", "joint venture"), ("\U0001F6E3️", "PPP")],
        remember="A government company has at least 51 per cent of its capital held by the government.",
        pick=[("A government company must have at least 51 / 75 per cent government capital.", "51"),
              ("A statutory corporation is set up by a special Act / private deed.", "Act"),
              ("By 2001 only 3 / 8 industries were reserved for the public sector.", "3"),
              ("An equity-based joint venture forms a new company / contract only.", "new company")],
        blanks=[("\U0001F3E6", "A company with 51 per cent or more government capital is a government %s.", "company"),
                ("⚖️", "A public enterprise created by a special Act of Parliament is a statutory %s.", "corporation"),
                ("\U0001F30D", "A firm operating across many countries is a %s enterprise.", "global"),
                ("\U0001F6E3️", "A long-term tie-up of a government body with a private firm is a public private %s.", "partnership")],
        ask=[("Name the three forms of public enterprise.", "<b>Departmental undertaking, statutory corporation and government company.</b>"),
             ("What is a government company?", "A company under the <b>Companies Act 2013</b> with at least <b>51 per cent</b> of its capital held by the government."),
             ("What is a joint venture?", "Two or more firms <b>pooling their resources</b> for a common business purpose and sharing risk and return.")]),
    4: dict(  # Business Services
        teach="This chapter explains the nature of services and how they differ from goods, the main business "
              "services — banking and e-banking, insurance and its principles, and transport, warehousing and "
              "communication — covering the types of banks, bank accounts, insurance and warehouses.",
        points=[("\U0001F4BC", "Services are intangible, inseparable, inconsistent and cannot be stored."),
                ("\U0001F3E6", "Banks accept deposits and lend; e-banking gives 24-hour online banking."),
                ("\U0001F6E1️", "Insurance shares risk on the principles of good faith, insurable interest and indemnity."),
                ("\U0001F4E6", "Warehousing stores goods and creates time utility until they are needed.")],
        words=[("\U0001F4BC", "service"), ("\U0001F3E6", "bank"), ("\U0001F4BB", "e-banking"), ("\U0001F6E1️", "insurance"),
               ("\U0001F91D", "insurable interest"), ("\U0001F4B5", "indemnity"), ("\U0001F4E6", "warehousing"), ("\U0001F4EE", "communication")],
        remember="Services are intangible and are produced and consumed at the same time, so they cannot be stored.",
        pick=[("Services are tangible / intangible.", "intangible"),
              ("Life insurance is / is not a contract of indemnity.", "is not"),
              ("A bonded warehouse holds imported goods until duty is paid / sold.", "duty is paid"),
              ("The central bank of India is the RBI / SBI.", "RBI")],
        blanks=[("\U0001F6E1️", "The principle that you must disclose all material facts is utmost good %s.", "faith"),
                ("\U0001F4B5", "Paying only for the actual loss, so you do not profit, is the principle of %s.", "indemnity"),
                ("\U0001F4BB", "Banking done online over the internet is called e-%s.", "banking"),
                ("\U0001F4E6", "Storing goods safely until needed creates time %s.", "utility")],
        ask=[("What are the distinct characteristics of services?", "<b>Intangibility, inconsistency, inseparability, inventory</b> (cannot be stored) and <b>involvement</b> of the customer."),
             ("Name the principles of insurance.", "<b>Utmost good faith, insurable interest</b> and <b>indemnity</b>."),
             ("Name the types of warehouses.", "<b>Private, public, bonded, government</b> and <b>cooperative</b> warehouses.")]),
    5: dict(  # Emerging Modes of Business
        teach="This chapter explains the emerging modes of business — e-business and outsourcing. It shows how "
              "e-business differs from traditional business, its applications (B2B, B2C, C2C), the steps in online "
              "trading, the benefits and limitations of the electronic mode, and the need and risks of outsourcing.",
        points=[("\U0001F4BB", "E-business runs on electronic networks, 24x7 and across the globe."),
                ("\U0001F6D2", "Its applications include B2B, B2C and C2C commerce."),
                ("\U0001F310", "Online trading means registering, ordering, paying and getting delivery online."),
                ("\U0001F517", "Outsourcing (BPO/KPO) lets firms focus on their core work, but risks control.")],
        words=[("\U0001F4BB", "e-business"), ("\U0001F6D2", "B2C"), ("\U0001F3E2", "B2B"), ("\U0001F310", "online trading"),
               ("\U0001F517", "outsourcing"), ("\U0001F4DE", "BPO"), ("\U0001F9E0", "KPO"), ("\U0001F512", "security")],
        remember="E-business is wider than e-commerce — it covers a firm's internal processes done electronically too.",
        pick=[("E-business works in fixed local hours / 24x7 globally.", "24x7 globally"),
              ("A business selling online to consumers is B2C / B2B commerce.", "B2C"),
              ("Outsourcing lets a firm focus on its core / every activity.", "core"),
              ("KPO handles knowledge-based / only routine work.", "knowledge-based")],
        blanks=[("\U0001F4BB", "Doing business over an electronic network is called e-%s.", "business"),
                ("\U0001F3E2", "A business buying from another business online is %s commerce.", "B2B"),
                ("\U0001F517", "Getting work done by an outside agency is called %s.", "outsourcing"),
                ("\U0001F512", "Hacking and tampering of data in transit is a transmission %s.", "risk")],
        ask=[("Give three differences between e-business and traditional business.", "E-business uses an <b>electronic network</b>, works <b>24x7 globally</b> and needs <b>little physical setup</b>."),
             ("What is B2C commerce?", "A <b>business selling directly to consumers</b> online, handling ordering, payment, delivery and after-sales support."),
             ("Why do firms outsource?", "To <b>focus on their core business</b>, cut cost and use expert outside agencies.")]),
    6: dict(  # Social Responsibilities of Business and Business Ethics
        teach="This chapter explains the social responsibility of business towards different groups, the arguments "
              "for and against it, the business's responsibility towards the environment and the kinds of pollution, "
              "the meaning and elements of business ethics, and the CSR rules under the Companies Act 2013.",
        points=[("\U0001F91D", "Social responsibility is a voluntary duty to society beyond obeying the law."),
                ("\U0001F465", "Business owes duties to owners, workers, consumers, government and the community."),
                ("♻️", "Business must control air, water and land pollution to protect the environment."),
                ("⚖️", "Business ethics is right conduct; CSR is a legal duty under the Companies Act 2013.")],
        words=[("\U0001F91D", "social responsibility"), ("\U0001F465", "stakeholders"), ("♻️", "environment"), ("\U0001F4A8", "pollution"),
               ("⚖️", "business ethics"), ("\U0001F4DC", "code of conduct"), ("\U0001F4B8", "CSR"), ("\U0001F30F", "community")],
        remember="Under the Companies Act 2013, qualifying firms must spend at least two per cent of net profit on CSR.",
        pick=[("Social responsibility is a voluntary / purely legal duty.", "voluntary"),
              ("Smoke and gases from factories cause air / water pollution.", "air"),
              ("CSR is required by the Companies Act 2013 / 1956.", "2013"),
              ("Qualifying firms must spend 2 / 10 per cent of net profit on CSR.", "2")],
        blanks=[("\U0001F465", "A business owes its first responsibility to its owners, workers, consumers, government and the %s.", "community"),
                ("\U0001F4A8", "Dumping chemicals into rivers causes water %s.", "pollution"),
                ("⚖️", "The moral principles of right conduct in business are called business %s.", "ethics"),
                ("\U0001F4DC", "A written statement of a firm's ethical rules is a code of %s.", "conduct")],
        ask=[("What is social responsibility of business?", "The <b>obligation to act in ways that benefit society</b> beyond the owners' interest and the letter of the law."),
             ("Name the three kinds of pollution.", "<b>Air, water</b> and <b>land</b> pollution."),
             ("What does the Companies Act 2013 require for CSR?", "Qualifying firms must spend at least <b>2 per cent of their average net profit</b> of the last three years on CSR.")]),
    7: dict(  # Formation of a Company
        teach="This chapter explains the stages in forming a company — promotion, incorporation and capital "
              "subscription — the role and position of promoters, the key documents (Memorandum and Articles of "
              "Association, prospectus), the Certificate of Incorporation, and how a company deals with SEBI while "
              "raising capital.",
        points=[("\U0001F4A1", "Promotion is conceiving the idea and preparing the documents to register a company."),
                ("\U0001F4DC", "The Memorandum defines the company's objects; the Articles give its internal rules."),
                ("\U0001F4C4", "The Certificate of Incorporation is the company's birth certificate."),
                ("\U0001F4C8", "At capital subscription a public company follows SEBI rules and issues a prospectus.")],
        words=[("\U0001F4A1", "promoter"), ("\U0001F680", "promotion"), ("\U0001F4DC", "Memorandum"), ("\U0001F4CB", "Articles"),
               ("\U0001F4C4", "incorporation"), ("\U0001F4E2", "prospectus"), ("\U0001F3DB️", "SEBI"), ("\U0001F4C8", "subscription")],
        remember="The objects clause is the most important clause — a company cannot act beyond it.",
        pick=[("The first stage of company formation is promotion / allotment.", "promotion"),
              ("The company's charter with the outside world is the Memorandum / Articles.", "Memorandum"),
              ("A private company does / does not issue a prospectus.", "does not"),
              ("The 'birth certificate' of a company is the certificate of incorporation / commencement.", "incorporation")],
        blanks=[("\U0001F4A1", "The person who conceives the idea and sets up a company is the %s.", "promoter"),
                ("\U0001F4DC", "The document defining a company's powers and objects is the %s of Association.", "Memorandum"),
                ("\U0001F4C4", "The Registrar's certificate proving a company is born is the certificate of %s.", "incorporation"),
                ("\U0001F4E2", "The invitation to the public to buy shares is called a %s.", "prospectus")],
        ask=[("Name the stages in the formation of a company.", "<b>Promotion, incorporation</b> and <b>capital subscription.</b>"),
             ("What are the clauses of the Memorandum of Association?", "The <b>name, registered office, objects, liability, capital</b> and <b>association (subscription)</b> clauses."),
             ("What is the Certificate of Incorporation?", "The certificate the <b>Registrar issues on registration</b> — the company's <b>birth certificate</b> as a legal person.")]),
    8: dict(  # Sources of Business Finance
        teach="This chapter explains business finance and why firms need funds, how sources are classified by period, "
              "ownership and generation, the owners' funds (equity and preference shares, retained earnings) and "
              "borrowed funds (debentures, loans, trade credit, public deposits), and the international sources GDR, "
              "ADR and IDR.",
        points=[("\U0001F4B0", "Finance is the money a business needs for fixed and working capital and growth."),
                ("\U0001F4C8", "Owners' funds (equity, retained earnings) carry no fixed return but full risk."),
                ("\U0001F3E6", "Borrowed funds (debentures, loans, deposits) carry fixed interest and must be repaid."),
                ("\U0001F30F", "GDR, ADR and IDR let firms raise money from foreign markets.")],
        words=[("\U0001F4B0", "finance"), ("\U0001F4C8", "equity share"), ("\U0001F4CB", "preference share"), ("\U0001F4C4", "debenture"),
               ("\U0001F504", "retained earnings"), ("\U0001F91D", "trade credit"), ("\U0001F3E6", "public deposit"), ("\U0001F30F", "GDR")],
        remember="Equity shares are owners' funds with no fixed dividend; debentures are borrowed funds with fixed interest.",
        pick=[("Equity shareholders are owners / lenders of the company.", "owners"),
              ("Preference shares get a fixed / variable dividend before equity.", "fixed"),
              ("Debenture holders are paid interest / dividend.", "interest"),
              ("An ADR is issued in the United States / many countries.", "United States")],
        blanks=[("\U0001F4C8", "The owners' main capital, bearing full risk, comes from %s shares.", "equity"),
                ("\U0001F4C4", "A fixed-interest loan instrument issued by a company is a %s.", "debenture"),
                ("\U0001F91D", "Credit a supplier gives a buyer for goods bought is called trade %s.", "credit"),
                ("\U0001F504", "Profit kept back in the business for growth is called %s earnings.", "retained")],
        ask=[("Why do businesses need funds?", "For <b>fixed capital</b> (land, machinery), <b>working capital</b> (daily costs) and for growth and modernisation."),
             ("What rights do preference shareholders enjoy?", "A <b>fixed dividend</b> paid before equity and a <b>prior right to repayment</b> of capital."),
             ("What is the difference between GDR and ADR?", "A <b>GDR</b> is issued in several countries; an <b>ADR</b> is issued and traded only in the <b>United States</b>.")]),
    9: dict(  # MSME and Business Entrepreneurship
        teach="This chapter explains micro, small and medium enterprises (MSMEs) under the MSMED Act 2006 and the "
              "revised investment-and-turnover classification, cottage, village and khadi industries, the meaning of "
              "entrepreneurship, the role of MSMEs in development, and the problems small businesses face.",
        points=[("\U0001F3EA", "MSMEs are classed by investment in plant and machinery and by turnover."),
                ("\U0001F4DC", "The MSMED Act was passed in 2006 to define and support these enterprises."),
                ("\U0001F680", "Entrepreneurship is setting up and running one's own enterprise and taking risk."),
                ("\U0001F33E", "MSMEs create jobs with little capital and help balanced regional growth.")],
        words=[("\U0001F3EA", "MSME"), ("\U0001F4CF", "micro enterprise"), ("\U0001F3E0", "cottage industry"), ("\U0001F9F5", "khadi"),
               ("\U0001F680", "entrepreneurship"), ("\U0001F4B0", "finance problem"), ("\U0001F33E", "rural"), ("\U0001F3F7️", "GI tag")],
        remember="A micro enterprise has investment up to Rs 1 crore and turnover up to Rs 5 crore.",
        pick=[("The MSMED Act was passed in 2006 / 1991.", "2006"),
              ("A micro enterprise has turnover up to 5 / 50 crore.", "5"),
              ("MSMEs are measured by investment and turnover / exports.", "investment and turnover"),
              ("Khadi is hand-spun hand-woven cloth / machine cloth.", "hand-spun hand-woven cloth")],
        blanks=[("\U0001F4DC", "The law that defines micro, small and medium enterprises is the %s Act, 2006.", "MSMED"),
                ("\U0001F4CF", "A micro enterprise has investment in plant and machinery up to Rs 1 %s.", "crore"),
                ("\U0001F680", "Setting up and running one's own enterprise is called %s.", "entrepreneurship"),
                ("\U0001F33E", "MSMEs are important for creating jobs and balanced %s development.", "regional")],
        ask=[("In which year was the MSMED Act passed?", "In <b>2006</b> (it came into force in October 2006)."),
             ("What parameters measure the size of an MSME?", "The <b>investment in plant and machinery or equipment</b> and the <b>annual turnover</b>."),
             ("State the role of MSMEs in development.", "They <b>create employment</b> with little capital, use local resources and support <b>balanced regional growth</b>.")]),
    10: dict(  # Internal Trade
        teach="This chapter explains internal trade — wholesale and retail trade within a country — the services of "
              "wholesalers and retailers, the types of retailers (itinerant and fixed shop, small and large scale), "
              "large retailers such as departmental stores, chain stores, mail-order houses and consumer "
              "cooperatives, and the role of GST and chambers of commerce.",
        points=[("\U0001F6D2", "Internal trade is buying and selling of goods within a country."),
                ("\U0001F69A", "Wholesalers link makers and retailers, giving bulk orders, finance and storage."),
                ("\U0001F3EA", "Retailers sell in small lots to consumers, from hawkers to departmental stores."),
                ("\U0001F9FE", "GST, rolled out on 1 July 2017, is a single tax on goods and services.")],
        words=[("\U0001F6D2", "internal trade"), ("\U0001F69A", "wholesaler"), ("\U0001F3EA", "retailer"), ("\U0001F6B6", "itinerant trader"),
               ("\U0001F3EC", "departmental store"), ("\U0001F517", "chain store"), ("\U0001F4EE", "mail-order house"), ("\U0001F9FE", "GST")],
        remember="Goods flow from manufacturer to wholesaler to retailer to the final consumer.",
        pick=[("Internal trade takes place within / across the country's borders.", "within"),
              ("A hawker who carries goods to customers is an itinerant / fixed shop trader.", "itinerant"),
              ("A departmental store sells many goods under one roof / one line only.", "many goods under one roof"),
              ("GST was rolled out on 1 July 2017 / 2007.", "2017")],
        blanks=[("\U0001F69A", "The trader who buys in bulk from makers and sells to retailers is the %s.", "wholesaler"),
                ("\U0001F6B6", "A mobile trader with no fixed shop is an %s trader.", "itinerant"),
                ("\U0001F3EC", "A store selling many kinds of goods in separate departments is a %s store.", "departmental"),
                ("\U0001F9FE", "The single tax on goods and services rolled out in 2017 is %s.", "GST")],
        ask=[("What is meant by internal trade?", "The <b>buying and selling of goods and services within a country</b> — wholesale and retail trade."),
             ("Why do itinerant traders survive despite big retailers?", "They take <b>goods to the customer's doorstep</b>, need little capital and reach areas big shops ignore."),
             ("How does a departmental store differ from chain stores?", "A departmental store sells <b>many goods under one roof</b>; chain stores are <b>many identical shops</b> each selling one line.")]),
    11: dict(  # International Business
        teach="This chapter explains international business and how it differs from international trade, why nations "
              "trade, the benefits of going global, the modes of entering international markets (exporting/importing, "
              "contract manufacturing, licensing, joint ventures, wholly owned subsidiaries) and the main documents "
              "and procedures of export and import.",
        points=[("\U0001F30F", "International business is wider than trade; it also covers investment and production abroad."),
                ("⚖️", "Nations trade because resources are unequally spread, so they specialise and exchange."),
                ("\U0001F6A2", "Firms enter global markets by exporting, licensing, joint ventures or subsidiaries."),
                ("\U0001F4E6", "Export and import follow set procedures using documents like the bill of lading.")],
        words=[("\U0001F30F", "international business"), ("\U0001F504", "international trade"), ("\U0001F4E4", "exporting"), ("\U0001F4E5", "importing"),
               ("\U0001F3ED", "contract manufacturing"), ("\U0001F4DC", "letter of credit"), ("\U0001F6F3️", "bill of lading"), ("\U0001F4CB", "bill of entry")],
        remember="International business is more than international trade — it includes investment, licensing and production abroad.",
        pick=[("International business is narrower / wider than international trade.", "wider"),
              ("Nations trade mainly because resources are unequally / equally spread.", "unequally"),
              ("A bill of lading is used by the exporter / importer for customs clearance.", "exporter"),
              ("A letter of credit guarantees payment / delivery to the exporter.", "payment")],
        blanks=[("\U0001F504", "The export and import of goods between countries is international %s.", "trade"),
                ("\U0001F3ED", "Getting another country's firm to make goods to your design is contract %s.", "manufacturing"),
                ("\U0001F6F3️", "The shipping company's receipt and document of title for sea cargo is the bill of %s.", "lading"),
                ("\U0001F4CB", "The form an importer fills for customs clearance is the bill of %s.", "entry")],
        ask=[("How does international business differ from international trade?", "<b>Trade</b> is only export and import; <b>international business</b> also covers investment, licensing, joint ventures and production abroad."),
             ("Why do nations trade with each other?", "Because <b>resources are unequally distributed</b>, so nations specialise and exchange for mutual gain."),
             ("What is a letter of credit?", "A <b>guarantee by the importer's bank</b> to pay the exporter up to a stated amount, assuring payment.")]),
}

SUMMARY, QBANK = sheets("class11_bst", DATA, "en")
