# -*- coding: utf-8 -*-
"""Class 10 Social Science — "Understanding Economic Development" (Economics):
notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (jess201-jess205, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Literal percent signs in blank sentences are written
as %% because those sentences are used as format strings.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Development
        teach="This chapter explains that development means different things to different people, how we compare "
              "countries and states using per capita (average) income, why averages hide inequality, why health and "
              "education matter through the UNDP's Human Development Index, and why development must be sustainable.",
        points=[("\U0001F331", "Development means different things to different people."),
                ("\U0001F4B0", "The World Bank compares countries by per capita (average) income."),
                ("\U0001F4CA", "The UNDP's HDI also uses health and education, not just income."),
                ("♻️", "Development must be sustainable for future generations.")],
        words=[("\U0001F331", "development"), ("\U0001F4B0", "per capita income"), ("\U0001F4C9", "average"), ("\U0001F3E6", "World Bank"),
               ("\U0001F4CA", "HDI"), ("\U0001F30D", "UNDP"), ("\U0001F476", "infant mortality"), ("♻️", "sustainability")],
        remember="Income matters, but so do health, education and the sustainable use of resources.",
        pick=[("The average income of a country is also called its per capita / total income.", "per capita"),
              ("The World Bank classifies countries mainly by per capita income / literacy level.", "per capita income"),
              ("The Human Development Index is published by the World Bank / UNDP.", "UNDP"),
              ("Kerala has a lower / higher Infant Mortality Rate than Haryana.", "lower")],
        blanks=[("\U0001F4CA", "The HDI, published by the UNDP, ranks countries on income, health and %s.", "education"),
                ("\U0001F4B0", "A country's total income divided by its population is its %s income.", "per capita"),
                ("\U0001F3E5", "Kerala's low Infant %s Rate shows its good public health.", "Mortality"),
                ("♻️", "Using resources without exhausting them for the future is called %s.", "sustainability")],
        ask=[("What is per capita income?", "The <b>total income of a country divided by its population</b> — the average income."),
             ("How does the UNDP's HDI differ from the World Bank's measure?", "The HDI uses <b>health and education</b> as well as per capita income."),
             ("Why is sustainability important for development?", "Because resources can be <b>exhausted</b>, which would harm <b>future generations</b>.")]),
    2: dict(  # Sectors of the Indian Economy
        teach="This chapter groups economic activities into primary, secondary and tertiary sectors, explains GDP and "
              "the rise of the tertiary sector, why most Indians still work in agriculture (underemployment), and two "
              "more ways of grouping work — organised/unorganised and public/private.",
        points=[("\U0001F3ED", "Activities are grouped into primary, secondary and tertiary sectors."),
                ("\U0001F4CA", "GDP is the value of all final goods and services in a year."),
                ("\U0001F33E", "Most Indians still work in the primary sector (agriculture)."),
                ("\U0001F454", "Work is also split into organised/unorganised and public/private.")],
        words=[("\U0001F33E", "primary sector"), ("\U0001F3ED", "secondary sector"), ("\U0001F3E6", "tertiary sector"), ("\U0001F4CA", "GDP"),
               ("\U0001F4A4", "underemployment"), ("\U0001F4CB", "organised"), ("\U0001F6D2", "unorganised"), ("\U0001F4DC", "MGNREGA")],
        remember="The tertiary sector produces the most value, but the primary sector still employs the most people.",
        pick=[("Farming and fishing belong to the primary / tertiary sector.", "primary"),
              ("GDP counts only final / intermediate goods and services.", "final"),
              ("Banking and transport belong to the secondary / tertiary sector.", "tertiary"),
              ("Most workers in India are in the organised / unorganised sector.", "unorganised")],
        blanks=[("\U0001F3ED", "Changing natural products into other forms by manufacturing is the %s sector.", "secondary"),
                ("\U0001F33E", "When people appear to work but work below their potential it is disguised %s.", "unemployment"),
                ("\U0001F4DC", "MGNREGA 2005 guaranteed rural adults %s days of work in a year.", "100"),
                ("\U0001F3DB️", "In the %s sector the government owns the assets and the aim is not just profit.", "public")],
        ask=[("Name the three sectors of the economy.", "The <b>primary, secondary and tertiary</b> sectors."),
             ("What is disguised unemployment?", "When people <b>appear to work but work less than their potential</b>, as on an overcrowded small farm."),
             ("How do the organised and unorganised sectors differ?", "The organised sector has <b>registered, secure jobs with benefits</b>; the unorganised has <b>small, insecure, low-paid jobs</b>.")]),
    3: dict(  # Money and Credit
        teach="This chapter explains modern money and how it removes the double coincidence of wants, the role of the "
              "Reserve Bank and banks, how credit can either help production or trap a borrower in debt, the terms of "
              "credit and collateral, formal and informal sources, and Self-Help Groups for the poor.",
        points=[("\U0001FA99", "Money is a medium of exchange that ends the double coincidence of wants."),
                ("\U0001F3E6", "The Reserve Bank of India issues currency and supervises the banks."),
                ("\U0001F4C8", "Credit can help production or trap a borrower in debt."),
                ("\U0001F91D", "Self-Help Groups bring cheap credit to the poor.")],
        words=[("\U0001FA99", "money"), ("\U0001F504", "barter"), ("\U0001F4B3", "demand deposit"), ("\U0001F3E6", "RBI"),
               ("\U0001F4C8", "credit"), ("\U0001F3E1", "collateral"), ("\U0001F3DB️", "formal credit"), ("\U0001F465", "SHG")],
        remember="Cheap, formal credit at reasonable rates is crucial for development; costly informal loans can trap the poor.",
        pick=[("In barter, both people must want each other's goods — the double coincidence of wants / money.", "double coincidence of wants"),
              ("In India, currency is issued by the RBI / SBI.", "RBI"),
              ("Loans from banks and cooperatives are formal / informal credit.", "formal"),
              ("A typical Self-Help Group has 15-20 / 50-60 members.", "15-20")],
        blanks=[("\U0001FA99", "Money works as a %s of exchange.", "medium"),
                ("\U0001F3E1", "An asset a borrower pledges until a loan is repaid is called %s.", "collateral"),
                ("\U0001F4C9", "When a loan cannot be repaid and keeps growing, the borrower falls into a debt %s.", "trap"),
                ("\U0001F465", "Members of a Self-Help %s pool their savings and lend to one another.", "Group")],
        ask=[("How does money solve the double coincidence of wants?", "It is a <b>medium of exchange</b>, so you sell for money and then buy what you want."),
             ("Why do lenders ask for collateral?", "As a <b>guarantee</b> they can sell if the loan is not repaid."),
             ("What is the basic idea behind SHGs?", "Poor people, usually women, <b>pool their savings</b> and get cheap loans, later borrowing from a bank <b>without collateral</b>.")]),
    4: dict(  # Globalisation and the Indian Economy
        teach="This chapter explains how multinational corporations spread production across countries, how foreign "
              "trade and investment integrate markets, what globalisation is and what has enabled it, India's "
              "liberalisation around 1991, the role of the WTO, and the uneven impact of globalisation.",
        points=[("\U0001F30D", "MNCs own or control production in more than one country."),
                ("\U0001F6A2", "Foreign trade and investment integrate markets across countries."),
                ("\U0001F3F7️", "Around 1991 India liberalised, removing many trade barriers."),
                ("⚖️", "Globalisation's benefits have not reached everyone equally.")],
        words=[("\U0001F30D", "globalisation"), ("\U0001F3E2", "MNC"), ("\U0001F6A2", "foreign trade"), ("\U0001F4B5", "foreign investment"),
               ("\U0001F3F7️", "liberalisation"), ("\U0001F30F", "WTO"), ("\U0001F6AB", "trade barrier"), ("\U0001F3ED", "SEZ")],
        remember="Globalisation integrates countries through trade, investment and technology, but its benefits must be shared more fairly.",
        pick=[("A company that controls production in more than one nation is an MNC / SEZ.", "MNC"),
              ("India began far-reaching liberalisation around 1991 / 1947.", "1991"),
              ("A tax or quota on imports is a trade barrier / foreign investment.", "trade barrier"),
              ("The WTO was started at the initiative of developed / developing countries.", "developed")],
        blanks=[("\U0001F30D", "The rapid integration or interconnection of countries is called %s.", "globalisation"),
                ("\U0001F4B5", "The money an MNC spends on assets in another country is foreign %s.", "investment"),
                ("\U0001F3F7️", "Removing government barriers on trade and investment is called %s.", "liberalisation"),
                ("\U0001F3ED", "Industrial zones with world-class facilities set up to attract investment are Special Economic %s.", "Zones")],
        ask=[("What is a multinational corporation (MNC)?", "A company that <b>owns or controls production in more than one country</b>."),
             ("What is globalisation?", "The <b>rapid integration or interconnection</b> of countries through trade, investment and technology."),
             ("Why has globalisation's impact not been uniform?", "It helped <b>well-off consumers and skilled producers</b> but hurt many <b>small producers and workers</b>.")]),
    5: dict(  # Consumer Rights
        teach="This chapter explains why consumers are often in a weak position and get exploited, how the consumer "
              "movement grew, the Consumer Protection Act (COPRA) and the six consumer rights, the three-tier consumer "
              "courts that settle disputes, and the standard marks like ISI, Agmark and Hallmark.",
        points=[("\U0001F6D2", "Individual consumers are often in a weak position in the market."),
                ("⚖️", "COPRA 1986 gives consumers six rights."),
                ("\U0001F3DB️", "A three-tier system of consumer commissions settles disputes."),
                ("✅", "Marks like ISI, Agmark and Hallmark assure quality.")],
        words=[("\U0001F6D2", "consumer"), ("\U0001F6AB", "exploitation"), ("\U0001F4DC", "COPRA"), ("\U0001F6E1️", "right to safety"),
               ("\U0001F4F0", "right to information"), ("⚖️", "redressal"), ("✅", "ISI"), ("\U0001F48D", "Hallmark")],
        remember="A conscious, well-informed consumer who knows the six rights can get a fair deal in the market.",
        pick=[("The Consumer Protection Act was passed in 1986 / 2019.", "1986"),
              ("The right to know a product's details is the right to information / safety.", "right to information"),
              ("Gold jewellery carries the Hallmark / Agmark.", "Hallmark"),
              ("National Consumers' Day is observed on 24 December / 24 October.", "24 December")],
        blanks=[("\U0001F4DC", "The Consumer Protection Act 1986 is popularly known as %s.", "COPRA"),
                ("⚖️", "The right to seek %s lets a consumer claim compensation for damage.", "redressal"),
                ("\U0001F3DB️", "The District Consumer Commission deals with claims up to Rs 1 %s.", "crore"),
                ("✅", "Edible oils and cereals carry the %s quality mark.", "Agmark")],
        ask=[("Name any three rights of a consumer.", "The rights to <b>safety, information and choice</b> (also redressal, representation and education)."),
             ("What is COPRA, and when was it passed?", "The <b>Consumer Protection Act, passed in 1986</b> and amended in 2019."),
             ("What three-tier machinery settles consumer disputes?", "The <b>District, State and National</b> Consumer Disputes Redressal Commissions.")]),
}

SUMMARY, QBANK = sheets("class10_eco", DATA, "en")
