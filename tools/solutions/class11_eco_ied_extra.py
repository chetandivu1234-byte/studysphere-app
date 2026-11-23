# -*- coding: utf-8 -*-
"""Class 11 Economics - "Indian Economic Development" (NCERT code keec1):
notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (keec101-keec108, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). File names, titles and units line up with the
class11_eco_ied solutions module.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Indian Economy on the Eve of Independence
        teach="This chapter describes the state of India's economy at independence, shaped by two centuries of "
              "British colonial rule - stagnant agriculture under the zamindari system, ruined handicrafts and a "
              "weak industrial base, trade oriented to Britain, a poor demographic profile, and infrastructure "
              "built to serve colonial, not Indian, interests.",
        points=[("\U0001F3DB️", "British policy served Britain's interests, not India's development."),
                ("\U0001F33E", "Agriculture stagnated under the zamindari land-settlement system."),
                ("\U0001F3ED", "Handicrafts were ruined and no modern industry replaced them."),
                ("\U0001F682", "Railways and infrastructure were built to serve colonial trade.")],
        words=[("\U0001F3DB️", "colonial"), ("\U0001F33E", "zamindari"), ("\U0001F9F5", "handicrafts"), ("\U0001F3ED", "de-industry"),
               ("\U0001F4B8", "drain of wealth"), ("\U0001F682", "railways"), ("\U0001F4CA", "census"), ("⚓", "Suez Canal")],
        remember="Two centuries of British rule left India with a stagnant, underdeveloped and agrarian economy.",
        pick=[("India's first official census was taken in 1881 / 1921.", "1881"),
              ("The zamindari system mainly benefited the zamindars / cultivators.", "zamindars"),
              ("The iron and steel firm TISCO was set up in 1907 / 1850.", "1907"),
              ("At independence agriculture employed about 70-75 / 40 per cent of workers.", "70-75")],
        blanks=[("\U0001F682", "The British introduced the %s in India in 1850.", "railways"),
                ("\U0001F33E", "India's second stage of demographic transition began after %s.", "1921"),
                ("\U0001F4B8", "The export surplus was used abroad, leading to the %s of Indian wealth.", "drain"),
                ("⚓", "The Suez Canal opened in 1869 and tightened British control over India's %s trade.", "foreign")],
        ask=[("What was the focus of the colonial government's economic policies?", "The <b>protection and promotion of Britain's economic interests</b>, not India's development."),
             ("What caused India's agricultural stagnation?", "The <b>zamindari land-settlement system</b>, low technology and lack of irrigation."),
             ("What is meant by the 'drain of Indian wealth'?", "India's <b>export surplus</b> brought no gold home; it paid for British expenses.")]),
    2: dict(  # Indian Economy 1950-1990
        teach="This chapter explains India's planned, mixed-economy development from 1950 to 1990 - the goals of "
              "the five year plans, land reforms and the Green Revolution in agriculture, and the public-sector-led, "
              "import-substituting industrial policy, with their achievements and drawbacks.",
        points=[("\U0001F4CB", "India planned its mixed economy through five year plans from 1951."),
                ("\U0001F33E", "Land reforms and the Green Revolution made India food self-sufficient."),
                ("\U0001F3ED", "The public sector led industry under the licence system (IPR 1956)."),
                ("\U0001F6A7", "Import substitution protected industry but reduced the push for quality.")],
        words=[("\U0001F4CB", "planning"), ("\U0001F3AF", "four goals"), ("\U0001F33E", "land reforms"), ("\U0001F331", "HYV seeds"),
               ("\U0001F69C", "Green Revolution"), ("\U0001F3ED", "public sector"), ("\U0001F4DC", "licence raj"), ("\U0001F6A7", "import substitution")],
        remember="Planning made India food self-sufficient and diversified industry, but over-regulation held back efficiency.",
        pick=[("The Planning Commission was set up in 1950 / 1991.", "1950"),
              ("The architect of Indian planning was Mahalanobis / Nehru.", "Mahalanobis"),
              ("The Green Revolution used HYV seeds for wheat and rice / tea and coffee.", "wheat and rice"),
              ("IPR 1956 classified industries into three / five categories.", "three")],
        blanks=[("\U0001F3AF", "The four goals of the plans were growth, modernisation, self-reliance and %s.", "equity"),
                ("\U0001F33E", "Making the tiller the owner of land meant abolishing the %s.", "intermediaries"),
                ("\U0001F331", "The Green Revolution made India self-sufficient in %s grains.", "food"),
                ("\U0001F69C", "Produce sold in the market rather than eaten is the marketed %s.", "surplus")],
        ask=[("What were the four goals of the five year plans?", "<b>Growth, modernisation, self-reliance and equity.</b>"),
             ("What was the Green Revolution?", "The big rise in food-grain output from <b>HYV seeds</b>, making India self-sufficient in food."),
             ("What is import substitution?", "Replacing imports with <b>home production</b>, protected by tariffs and quotas.")]),
    3: dict(  # Liberalisation, Privatisation and Globalisation
        teach="This chapter explains the 1991 balance-of-payments crisis and the New Economic Policy that followed "
              "- liberalisation, privatisation and globalisation - describing the main reforms and appraising their "
              "uneven effects on growth, services, agriculture and industry.",
        points=[("\U0001F4B8", "A 1991 balance-of-payments crisis triggered the reforms."),
                ("\U0001F513", "Liberalisation ended industrial licensing and freed many controls."),
                ("\U0001F310", "Privatisation and globalisation opened India to the world economy."),
                ("\U0001F4C8", "Growth rose, led by services, but agriculture and industry lagged.")],
        words=[("\U0001F4B8", "1991 crisis"), ("\U0001F513", "liberalisation"), ("\U0001F3E2", "privatisation"), ("\U0001F310", "globalisation"),
               ("\U0001F4C9", "disinvestment"), ("\U0001F4BB", "outsourcing"), ("\U0001F30D", "WTO"), ("\U0001F9FE", "GST")],
        remember="The 1991 reforms raised growth through the service sector, but agriculture and industry benefited less.",
        pick=[("Economic reforms were introduced in India in 1991 / 1950.", "1991"),
              ("To manage the crisis India borrowed from the World Bank and IMF / WTO.", "World Bank and IMF"),
              ("The WTO was founded in 1995 / 1948 as successor to GATT.", "1995"),
              ("Growth after 1991 was driven mainly by the service / agriculture sector.", "service")],
        blanks=[("\U0001F4B8", "In 1991 foreign exchange reserves fell to barely a %s of imports.", "fortnight"),
                ("\U0001F3E2", "Selling part of the equity of a public enterprise is called %s.", "disinvestment"),
                ("\U0001F4BB", "Hiring services such as call centres from another country is called %s.", "outsourcing"),
                ("\U0001F9FE", "GST aims to create one nation, one tax and one %s.", "market")],
        ask=[("Why were the 1991 reforms introduced?", "Because of a <b>balance-of-payments crisis</b> - reserves fell to about a fortnight's imports."),
             ("What is outsourcing?", "Hiring <b>services from another country</b> (like call centres); India attracts it with low-cost skilled labour."),
             ("Why was agriculture hurt by the reforms?", "<b>Public investment fell</b>, subsidies were cut and cheap imports increased competition.")]),
    4: dict(  # Human Capital Formation in India
        teach="This chapter explains human capital - the skills and health built into people through investment in "
              "education, health, training, migration and information - its link with economic growth, how it "
              "differs from human development, and the government's role in education and health.",
        points=[("\U0001F9D1‍\U0001F3EB", "Human capital is the skill and health built into people."),
                ("\U0001F4A1", "Its sources are education, health, training, migration and information."),
                ("⚖️", "Human development is broader - education and health as a right."),
                ("\U0001F3DB️", "The government must invest in education and health for all.")],
        words=[("\U0001F9D1‍\U0001F3EB", "human capital"), ("\U0001F4DA", "education"), ("\U0001FA7A", "health"), ("\U0001F3C3", "migration"),
               ("\U0001F331", "human development"), ("\U0001F4C8", "productivity"), ("\U0001F3EB", "NCERT, UGC"), ("\U0001F4CA", "literacy rate")],
        remember="Investment in education and health turns people into human capital and drives both growth and well-being.",
        pick=[("The two major sources of human capital are education and health / land and capital.", "education and health"),
              ("Human development treats education and health as a right / a cost.", "a right"),
              ("The Education Commission urged spending 6 / 2 per cent of GDP on education.", "6"),
              ("Per-capita elementary education spending is highest in Sikkim / Bihar.", "Sikkim")],
        blanks=[("\U0001F9D1‍\U0001F3EB", "Turning human resources into skilled people is human %s formation.", "capital"),
                ("\U0001F4DA", "Investment in education and health raises a worker's %s.", "productivity"),
                ("\U0001FA7A", "A healthy worker can give uninterrupted labour, so %s is a source of human capital.", "health"),
                ("\U0001F4CA", "Educational achievement is measured by the adult %s rate.", "literacy")],
        ask=[("What are the two major sources of human capital?", "<b>Education and health</b> (plus training, migration and information)."),
             ("How does human development differ from human capital?", "<b>Human development</b> treats education and health as a right and an end, not just a means to productivity."),
             ("Why must the government invest in education and health?", "They create <b>social benefits</b>, and the poor cannot otherwise afford them.")]),
    5: dict(  # Rural Development
        teach="This chapter looks at rural development - improving credit and agricultural marketing, diversifying "
              "livelihoods into allied and non-farm activities, and promoting organic farming - so that India's "
              "villages, where most of the poor live, can prosper sustainably.",
        points=[("\U0001F33E", "Most of India's poor live in villages that need all-round development."),
                ("\U0001F3E6", "Credit (NABARD, SHGs) and better marketing are vital for farmers."),
                ("\U0001F404", "Diversifying into dairy, fisheries and horticulture spreads risk."),
                ("♻️", "Organic farming offers a sustainable, pesticide-free path.")],
        words=[("\U0001F33E", "rural development"), ("\U0001F3E6", "NABARD"), ("\U0001F46D", "Self-Help Groups"), ("\U0001F9FA", "marketing"),
               ("\U0001F95B", "Operation Flood"), ("\U0001F41F", "diversification"), ("\U0001F345", "horticulture"), ("♻️", "organic farming")],
        remember="Credit, fair marketing, diversification and organic farming are the keys to sustainable rural development.",
        pick=[("NABARD, the apex rural-credit body, was set up in 1982 / 1991.", "1982"),
              ("Micro-credit to the poor comes mainly through Self-Help Groups / stock markets.", "Self-Help Groups"),
              ("Operation Flood transformed the dairy / fishing sector.", "dairy"),
              ("Organic farming uses natural / chemical inputs.", "natural")],
        blanks=[("\U0001F3E6", "The apex body for rural credit, set up in 1982, is %s.", "NABARD"),
                ("\U0001F46D", "Small savings are pooled and lent to members in %s groups.", "self-help"),
                ("\U0001F95B", "The success of pooling and marketing milk is called Operation %s.", "Flood"),
                ("\U0001F345", "Growing fruits, vegetables and flowers is called %s.", "horticulture")],
        ask=[("What is rural development?", "An <b>all-round plan</b> to develop lagging village areas - credit, marketing, infrastructure and poverty relief."),
             ("How does micro-credit help the poor?", "<b>Self-Help Groups</b> pool small savings and lend to members at reasonable rates."),
             ("What is organic farming?", "Farming with <b>natural, local inputs</b> instead of chemicals, giving sustainable, pesticide-free food.")]),
    6: dict(  # Employment: Growth, Informalisation and Other Issues
        teach="This chapter explains employment in India - who counts as a worker, the worker-population ratio, the "
              "self-employed, casual and regular categories, the informal sector and jobless growth, the kinds of "
              "unemployment, and how the government generates jobs.",
        points=[("\U0001F477", "A worker is anyone in an economic activity that adds to national product."),
                ("\U0001F9D1‍\U0001F33E", "Most workers are self-employed and in the primary sector."),
                ("\U0001F3DA️", "About nine in ten workers are in the informal sector."),
                ("\U0001F4C9", "Growth has not created enough jobs - 'jobless growth'.")],
        words=[("\U0001F477", "worker"), ("\U0001F4CA", "worker ratio"), ("\U0001F9D1‍\U0001F33E", "self-employed"), ("\U0001F528", "casual labour"),
               ("\U0001F3E2", "formal sector"), ("\U0001F3DA️", "informal sector"), ("\U0001F4C9", "jobless growth"), ("\U0001F33E", "disguised")],
        remember="Most Indian workers are self-employed and informal, and growth has not generated enough jobs.",
        pick=[("A worker is anyone in an economic / illegal activity.", "economic"),
              ("Most Indian workers are self-employed / regular salaried.", "self-employed"),
              ("A formal establishment has 10 or more / 4 or more hired workers.", "10 or more"),
              ("MGNREGA guarantees 100 / 50 days of rural wage employment.", "100")],
        blanks=[("\U0001F4CA", "Workers divided by population, times 100, is the worker-%s ratio.", "population"),
                ("\U0001F33E", "Having more people on a farm than it needs is %s unemployment.", "disguised"),
                ("\U0001F3E2", "Public establishments and those with 10+ hired workers form the %s sector.", "formal"),
                ("\U0001F4C9", "Producing more goods without creating jobs is called %s growth.", "jobless")],
        ask=[("Who is a worker?", "Anyone <b>engaged in an economic activity</b> that adds to national product, including the self-employed."),
             ("What is disguised unemployment?", "When <b>more people work</b> on a farm (or job) than it actually needs."),
             ("What is 'jobless growth'?", "When the economy <b>grows without creating enough jobs</b>.")]),
    7: dict(  # Environment and Sustainable Development
        teach="This chapter explains the four functions of the environment, how population and industrialisation "
              "have caused an environmental crisis in India, the meaning of sustainable development, and the "
              "strategies - like non-conventional energy and organic practices - for achieving it.",
        points=[("\U0001F30D", "The environment supplies resources, absorbs waste and sustains life."),
                ("⚠️", "Population and industry have caused an environmental crisis."),
                ("♻️", "Sustainable development meets today's needs without harming the future."),
                ("\U0001F31E", "Wind, solar, CNG and gobar gas are strategies for sustainability.")],
        words=[("\U0001F30D", "environment"), ("\U0001F331", "renewable"), ("⛏️", "non-renewable"), ("⚖️", "carrying capacity"),
               ("\U0001F3ED", "pollution"), ("\U0001F525", "global warming"), ("\U0001F31E", "solar energy"), ("♻️", "sustainable")],
        remember="Sustainable development meets present needs without compromising future generations' ability to meet theirs.",
        pick=[("The environment has four / two main functions.", "four"),
              ("Trees and fish are renewable / non-renewable resources.", "renewable"),
              ("Two major global issues are ozone depletion and global warming / inflation.", "global warming"),
              ("The Chipko movement aimed at protecting forests / rivers.", "forests")],
        blanks=[("⚖️", "The environment works well only within its %s capacity.", "carrying"),
                ("\U0001F525", "A gradual rise in the earth's temperature is called global %s.", "warming"),
                ("\U0001F31E", "In cities buses use CNG, and in villages LPG and %s gas.", "gobar"),
                ("♻️", "Development that protects the future generation is called %s development.", "sustainable")],
        ask=[("What are the four functions of the environment?", "It <b>supplies resources, assimilates waste, sustains life and gives aesthetic services</b>."),
             ("What is sustainable development?", "Development that <b>meets present needs</b> without compromising future generations' ability to meet theirs."),
             ("Name two strategies for sustainable development.", "<b>Non-conventional energy</b> (wind, solar) and <b>CNG or gobar gas</b>.")]),
    8: dict(  # Comparative Development Experiences of India and its Neighbours
        teach="This chapter compares India's development with its neighbours China and Pakistan - their reform paths "
              "(1978, 1988 and 1991), demographic and GDP indicators, sectoral shares and human development - "
              "showing how China pulled ahead through early investment in its people.",
        points=[("\U0001F30F", "India, China and Pakistan began planned development around the same time."),
                ("\U0001F504", "Reforms came in China (1978), Pakistan (1988) and India (1991)."),
                ("\U0001F3ED", "China grew through manufacturing; India through services."),
                ("\U0001F4C8", "China leads on most human development indicators.")],
        words=[("\U0001F30F", "neighbours"), ("\U0001F409", "China"), ("\U0001F54C", "Pakistan"), ("\U0001F69C", "Great Leap Forward"),
               ("\U0001F476", "one-child norm"), ("\U0001F3ED", "manufacturing"), ("\U0001F4CA", "HDI"), ("⚖️", "liberty")],
        remember="China pulled ahead by investing early in health, education and land reform before its 1978 reforms.",
        pick=[("Reforms began in China in 1978 / 1991.", "1978"),
              ("The Great Leap Forward was launched in China in 1958 / 1988.", "1958"),
              ("China's growth is led by manufacturing / agriculture.", "manufacturing"),
              ("China leads India and Pakistan on most human development indicators / none.", "human development indicators")],
        blanks=[("\U0001F409", "China's economic reforms were introduced in the year %s.", "1978"),
                ("\U0001F476", "China slowed its population growth with the %s norm.", "one-child"),
                ("\U0001F3ED", "China's growth is led by manufacturing, India's by the %s sector.", "service"),
                ("⚖️", "Measures of political freedom are called %s indicators.", "liberty")],
        ask=[("When did reforms begin in China, Pakistan and India?", "<b>China in 1978, Pakistan in 1988 and India in 1991.</b>"),
             ("Why did China pull ahead on human development?", "It invested early in <b>health, education and land reform</b> before its reforms."),
             ("What are liberty indicators?", "Measures of <b>democratic and political freedom</b>, like protection of citizens' rights.")]),
}

SUMMARY, QBANK = sheets("class11_eco_ied", DATA, "en")
