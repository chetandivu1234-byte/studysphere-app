# -*- coding: utf-8 -*-
"""Class 9 Social Science — "Understanding Society: India and Beyond" (English,
Part II): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (iest201 to iest206, Grade 9 Part 2)
that were downloaded and read. The Quick Summary opens with a short "what this
chapter teaches" explanation, then the key points and words. The Question Bank
uses pick / blanks / ask. A literal percent sign in any string is written %%
(the sheet builder uses %s formatting); the text here uses the words "per cent"
to avoid that entirely.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Oceans and Life
        teach="This chapter explores the human-ocean connection — the hidden landforms of the ocean floor, "
              "the movement of ocean water through waves, tides and currents, the hazards of cyclones and "
              "tsunamis and the early warning systems that fight them, marine resources and the Blue Economy, "
              "and the maritime zones and rules that govern the seas.",
        points=[("\U0001F30A", "Submarine relief includes the continental shelf, ridges, trenches and seamounts."),
                ("\U0001F319", "Waves, tides and currents keep ocean water constantly moving."),
                ("⚠️", "Early warning systems detect cyclones and tsunamis to save lives."),
                ("\U0001F6A2", "Maritime zones and UNCLOS set the 'rules of the sea'.")],
        words=[("\U0001F30A", "submarine relief"), ("\U0001F319", "tides"), ("\U0001F300", "cyclone"), ("\U0001F6A2", "EEZ"),
               ("\U0001F41F", "marine resources"), ("⚓", "nautical mile"), ("\U0001F4DC", "UNCLOS"), ("\U0001F310", "high seas")],
        remember="Oceans shape climate, life and trade across the world — and they need our protection.",
        pick=[("The deepest place on Earth is the Mariana Trench / Mid-Ocean Ridge.", "Mariana Trench"),
              ("An Exclusive Economic Zone extends up to 200 / 100 nautical miles.", "200"),
              ("The Indian Ocean tsunami struck on 26 December / 26 January.", "26 December"),
              ("The high seas cover about 64 / 44 per cent of the oceans.", "64")],
        blanks=[("\U0001F319", "Tides rise and fall about twice a %s in most places.", "day"),
                ("\U0001F6A2", "An Exclusive Economic Zone reaches 200 nautical %s from the coast.", "miles"),
                ("\U0001F300", "Giant waves caused by undersea earthquakes are called %s.", "tsunamis"),
                ("\U0001F4DC", "The law of the sea that defines maritime zones is called %s.", "UNCLOS")],
        ask=[("What is submarine relief?", "The landforms of the <b>ocean floor</b> — the shelf, slope, ridges, trenches and seamounts."),
             ("What is innocent passage?", "A rule letting a foreign ship <b>pass peacefully</b> through another country's territorial waters."),
             ("Why are maritime rules important?", "Rules like <b>UNCLOS, COLREGs and MARPOL</b> keep the seas safe, clean and open for trade.")]),
    2: dict(  # Life on Earth
        teach="This chapter studies biomes — the great natural regions of the Earth, both terrestrial (forest, "
              "grassland, desert and tundra) and aquatic. It looks at biodiversity and its hotspots, how forest "
              "dwellers depend on and protect forests, GI-tagged forest products, and the shared ecological "
              "commons that communities manage together.",
        points=[("\U0001F30D", "Biomes are large natural regions with similar climate, plants and animals."),
                ("\U0001F333", "Terrestrial biomes are forest, grassland, desert and tundra."),
                ("\U0001F98B", "Biodiversity hotspots like the Himalaya and Western Ghats need protection."),
                ("\U0001F91D", "Forest dwellers protect forests and the shared ecological commons.")],
        words=[("\U0001F30D", "biome"), ("\U0001F333", "forest"), ("\U0001F3DC️", "desert"), ("❄️", "tundra"),
               ("\U0001F98B", "biodiversity"), ("\U0001F33F", "GI tag"), ("\U0001FAB5", "forest dweller"), ("\U0001F4A7", "commons")],
        remember="India's varied biomes and rich biodiversity sustain life — and depend on our care.",
        pick=[("The coldest biome is the tundra / savanna.", "tundra"),
              ("The Forest Rights Act was passed in 2006 / 1996.", "2006"),
              ("Mendha Lekha is a forest village in Maharashtra / Kerala.", "Maharashtra"),
              ("Aquatic biomes cover about three-fourths / one-fourth of the Earth.", "three-fourths")],
        blanks=[("\U0001F333", "Forests are often called the lungs of the %s.", "Earth"),
                ("❄️", "The coldest biome, found near the poles, is the %s.", "tundra"),
                ("\U0001F98B", "The variety of all life on Earth is called %s.", "biodiversity"),
                ("\U0001F33F", "A label tying a product to its region of origin is a %s tag.", "GI")],
        ask=[("What is a biome?", "A large <b>natural region</b> where similar plants and animals live under a similar climate."),
             ("Name the four terrestrial biomes.", "<b>Forest, grassland, desert and tundra</b>."),
             ("How do forest dwellers help conserve forests?", "Through <b>traditional knowledge</b>, sustainable use and community management.")]),
    3: dict(  # Resistance and Resilience (1000-1700 CE)
        teach="This chapter shows how, between 1000 and 1700 CE, Indian rulers and communities resisted "
              "invasions through warfare, alliances, forts and guerrilla tactics — the Rajputs, Ahoms, "
              "Vijayanagara, Marathas, Sikhs and Jats. It also traces the resilience of the Bhakti tradition, "
              "the role of temples, and a dynamic economy of agriculture and Indian Ocean trade.",
        points=[("⚔️", "Rajputs, Ahoms, Vijayanagara, Marathas, Sikhs and Jats resisted invaders."),
                ("\U0001F64F", "The Bhakti tradition spread devotion, equality and resilience."),
                ("\U0001F3DB️", "Temples were economic, cultural and political centres."),
                ("\U0001F6A2", "Agriculture, trade and the hundi kept the economy strong.")],
        words=[("⚔️", "resistance"), ("\U0001F6E1️", "resilience"), ("\U0001F40E", "Maratha"), ("\U0001F64F", "Bhakti"),
               ("\U0001F3F0", "fort"), ("\U0001F3DB️", "temple"), ("\U0001F6A2", "trade"), ("\U0001F4DC", "hundi")],
        remember="From 1000 to 1700 CE, Indians resisted threats and adapted to preserve their way of life.",
        pick=[("The Delhi Sultanate was established in 1206 / 1526.", "1206"),
              ("Maharana Pratap fought the Battle of Haldighati / Plassey.", "Haldighati"),
              ("Lachit Borphukan led the Ahoms at the Battle of Saraighat / Panipat.", "Saraighat"),
              ("The Vijayanagara Empire was founded in 1336 / 1526.", "1336")],
        blanks=[("\U0001F64F", "The path of personal devotion to the divine is the %s tradition.", "Bhakti"),
                ("\U0001F3F0", "Chhatrapati Shivaji built hill forts and championed the ideal of %s.", "swarajya"),
                ("\U0001F6E1️", "The capacity to endure hardship and adapt is called %s.", "resilience"),
                ("\U0001F4DC", "A bill of exchange used by traders to move money safely was the %s.", "hundi")],
        ask=[("What is the difference between resistance and resilience?", "<b>Resistance</b> is actively opposing a threat; <b>resilience</b> is enduring and adapting while keeping one's traditions."),
             ("How did the Ahoms defend Assam?", "By using the land, rivers and fast boats — their commander <b>Lachit Borphukan</b> won the Battle of Saraighat (1671)."),
             ("How did the Bhakti tradition stay resilient?", "Through <b>nam kirtan</b> and community singing in local languages, which needed no temple.")]),
    4: dict(  # Governance and Public Policy
        teach="This chapter explains governance — how it differs from government, how India's ideas of "
              "governance evolved, and what makes governance 'good', including e-governance. It then explores "
              "public policy: what makes it public, the stages of the policy cycle, the difference between "
              "policy, programme and scheme, and the role citizens play in good governance.",
        points=[("\U0001F3DB️", "Government is the institutions; governance is how decisions are made and carried out."),
                ("✅", "Good governance means transparency, accountability and participation."),
                ("\U0001F4DC", "Public policy turns governance into planned action."),
                ("\U0001F91D", "Citizens shape policy by voting, participating and giving feedback.")],
        words=[("\U0001F3DB️", "governance"), ("✅", "accountability"), ("\U0001F4BB", "e-governance"), ("\U0001F4DC", "public policy"),
               ("\U0001F501", "policy cycle"), ("\U0001F5F3️", "participation"), ("⚖️", "rule of law"), ("\U0001F91D", "citizen")],
        remember="Good governance is a partnership between the government and active, participating citizens.",
        pick=[("Satyamev Jayate is taken from the Mundaka Upanishad / Rigveda.", "Mundaka Upanishad"),
              ("The National Education Policy was approved in 2020 / 1986.", "2020"),
              ("National Good Governance Day is 25 December / 2 October.", "25 December"),
              ("The overall direction and goal is set by a policy / scheme.", "policy")],
        blanks=[("\U0001F3DB️", "The process of making and carrying out decisions for people's welfare is %s.", "governance"),
                ("\U0001F4BB", "Using technology to deliver public services is called %s.", "e-governance"),
                ("\U0001F4DC", "A planned course of action by government to solve public problems is public %s.", "policy"),
                ("\U0001F501", "A policy sets direction, a programme gives the plan, and a %s delivers it.", "scheme")],
        ask=[("How do government and governance differ?", "<b>Government</b> is the institutions of authority; <b>governance</b> is how decisions are made and carried out."),
             ("Name four features of good governance.", "<b>Transparency, accountability, participation</b> and the rule of law."),
             ("How can citizens strengthen good governance?", "By <b>voting</b>, following laws, raising concerns and giving feedback.")]),
    5: dict(  # Managing Your Personal Finances
        teach="This chapter teaches personal finance — its five pillars of income, budgeting, saving, investing "
              "and protection. It explains budgeting and saving, investing and the power of compounding, common "
              "investment options, insurance and risk sharing, the trade-off between risk and return, and how "
              "income tax works through a progressive slab system.",
        points=[("\U0001F4B0", "Personal finance plans income, budgeting, saving, investing and protection."),
                ("\U0001F4C8", "Investing and compounding grow wealth and beat inflation."),
                ("\U0001F6E1️", "Insurance protects income and assets through risk sharing."),
                ("\U0001F9FE", "Income tax follows a progressive slab system.")],
        words=[("\U0001F4B0", "income"), ("\U0001F9EE", "budgeting"), ("\U0001F416", "saving"), ("\U0001F4C8", "investing"),
               ("\U0001F3E6", "fixed deposit"), ("\U0001F6E1️", "insurance"), ("\U0001F9FE", "income tax"), ("\U0001F4B9", "compounding")],
        remember="Managing money wisely builds security — the rule is to save first, then spend.",
        pick=[("The safest common investment is a fixed deposit / share.", "fixed deposit"),
              ("A tax paid directly on income is a direct / indirect tax.", "direct"),
              ("GST is a direct / indirect tax.", "indirect"),
              ("Earning returns on earlier returns is called compounding / inflation.", "compounding")],
        blanks=[("\U0001F9EE", "A written plan that balances income and expenses is a %s.", "budget"),
                ("\U0001F6E1️", "The regular amount paid to an insurance company is the %s.", "premium"),
                ("\U0001F4C8", "Putting savings into assets to earn returns is called %s.", "investing"),
                ("\U0001F4B9", "Earning returns on earlier returns is called %s.", "compounding")],
        ask=[("What are the five pillars of personal finance?", "<b>Income, budgeting, saving, investing and protection</b>."),
             ("Why is saving alone often not enough?", "<b>Inflation</b> lowers money's value, so investing helps it grow faster than prices."),
             ("What is progressive taxation?", "A slab system where the <b>tax rate rises as income rises</b>.")]),
    6: dict(  # From Ideas to Startups
        teach="This chapter is about entrepreneurship — how individuals turn ideas into business ventures, shown "
              "through pioneers like the Lijjat women and Mohan Singh Oberoi. It explains the business plan and "
              "the four functional areas of a business, how profit is calculated, and how startups create jobs, "
              "innovation and self-reliance for the nation.",
        points=[("\U0001F4A1", "Entrepreneurs turn ideas into ventures, take risks and create value."),
                ("\U0001F4CB", "A business plan is a roadmap of goals and steps."),
                ("\U0001F3ED", "A business runs on four functional areas."),
                ("\U0001F680", "Startups create jobs, innovation and self-reliance.")],
        words=[("\U0001F4A1", "entrepreneur"), ("\U0001F4CB", "business plan"), ("\U0001F3ED", "operations"), ("\U0001F4B5", "finance"),
               ("\U0001F9D1‍\U0001F91D‍\U0001F9D1", "human resources"), ("\U0001F4E3", "marketing"), ("\U0001F680", "startup"), ("\U0001F984", "unicorn")],
        remember="Entrepreneurship drives jobs, innovation and the vision of a self-reliant India.",
        pick=[("Profit equals Revenue minus / plus Expenses.", "minus"),
              ("Lijjat Papad began as a cooperative / company.", "cooperative"),
              ("India is the third / first largest startup ecosystem in the world.", "third"),
              ("A startup valued over one billion dollars is a unicorn / dragon.", "unicorn")],
        blanks=[("\U0001F4CB", "A written blueprint of a business's goals and steps is a business %s.", "plan"),
                ("\U0001F3ED", "One of the four functional areas is management and %s.", "operations"),
                ("\U0001F4B5", "Profit equals total revenue minus total %s.", "expenses"),
                ("\U0001F680", "A young, innovative early-stage company is called a %s.", "startup")],
        ask=[("What is entrepreneurship?", "Turning a <b>potential idea into a business venture</b> by spotting opportunities and taking risks."),
             ("Name the four functional areas of a business.", "<b>Management and operations, finance and accounting, human resources, and marketing and sales</b>."),
             ("How do businesses help the nation?", "By <b>creating jobs</b>, producing goods, paying taxes and driving innovation.")]),
}

SUMMARY, QBANK = sheets("class9_sst2", DATA, "en")
