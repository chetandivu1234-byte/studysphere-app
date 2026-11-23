# -*- coding: utf-8 -*-
"""Class 10 Social Science — "Contemporary India II" (Geography, NCERT jess1
series): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (jess101-jess107) that were
downloaded and read. The Quick Summary opens with a short "what this chapter
teaches" explanation, then the key points and words. The Question Bank uses
pick / blanks / ask (questions with answers). A literal percent sign is written
%% in the `blanks` sentences (which are %-formatted); elsewhere a single %.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Resources and Development
        teach="This chapter explains what makes something a 'resource', how resources are classified (by origin, "
              "exhaustibility, ownership and development) and why they must be planned and conserved. It then looks "
              "at India's land use, its major soil types, and how soil erosion happens and can be stopped.",
        points=[("\U0001F30D", "A resource is anything in nature we can use, if it is accessible and affordable."),
                ("♻️", "Resources are classed as renewable or non-renewable, biotic or abiotic, and so on."),
                ("\U0001F5FA️", "India's land is about 43% plains, 30% mountains and 27% plateau."),
                ("\U0001F33E", "Alluvial, black, red, laterite, arid and forest are India's main soils.")],
        words=[("\U0001F30D", "resource"), ("♻️", "renewable"), ("\U0001F6E2️", "non-renewable"),
               ("\U0001F31F", "sustainable"), ("\U0001F33E", "alluvial soil"), ("\U0001F311", "black soil"),
               ("\U0001F3DE️", "land use"), ("\U0001F30A", "soil erosion")],
        remember="Resources are a function of human activity; plan and conserve them so future generations are not deprived.",
        pick=[("Coal and petroleum are renewable / non-renewable resources.", "non-renewable"),
              ("Black soil is best suited for growing cotton / tea.", "cotton"),
              ("Terrace cultivation is practised in Punjab / Uttarakhand.", "Uttarakhand"),
              ("The main cause of land degradation in Punjab is over-irrigation / overgrazing.", "over-irrigation")],
        blanks=[("\U0001F30D", "Something becomes a resource only if it is technologically accessible, economically %s and culturally acceptable.", "feasible"),
                ("\U0001F31F", "Development that does not harm the environment or the needs of future generations is called %s development.", "sustainable"),
                ("\U0001F311", "Black soil, made from lava, is also called %s soil.", "regur"),
                ("\U0001F30A", "Ploughing along the contour lines to slow run-off is called %s ploughing.", "contour")],
        ask=[("What is a resource?", "Anything in our environment we can use to satisfy our needs, if it is <b>accessible, affordable and acceptable</b>."),
             ("How can soil erosion in hilly areas be controlled?", "By <b>contour ploughing</b> and <b>terrace farming</b>, which slow the flow of water down the slope."),
             ("Name three states with black soil and its main crop.", "<b>Maharashtra, Gujarat and Madhya Pradesh</b>; the main crop is <b>cotton</b>.")]),
    2: dict(  # Forest and Wildlife Resources
        teach="This chapter looks at India's rich biodiversity, why flora and fauna are declining, and how we "
              "conserve them. It covers the Wildlife Protection Act and Project Tiger, the three categories of "
              "forest, and the community movements (Chipko, Bishnoi, Joint Forest Management) that protect nature.",
        points=[("\U0001F333", "India is one of the world's richest countries in biodiversity."),
                ("\U0001F42F", "Deforestation, hunting and big projects deplete flora and fauna."),
                ("\U0001F6E1️", "The Wildlife Protection Act (1972) and Project Tiger (1973) protect wildlife."),
                ("\U0001F91D", "Communities like the Bishnois and the Chipko movement protect forests.")],
        words=[("\U0001F333", "biodiversity"), ("\U0001F42F", "Project Tiger"), ("\U0001F98C", "endangered"),
               ("\U0001F6E1️", "conservation"), ("\U0001F332", "reserved forest"), ("\U0001F91A", "Chipko"),
               ("\U0001FA93", "Beej Bachao"), ("\U0001F33F", "sacred groves")],
        remember="Conserving forests and wildlife preserves our air, water, soil and the genetic diversity of life.",
        pick=[("The Wildlife (Protection) Act was passed in 1972 / 1982.", "1972"),
              ("Project Tiger was launched in 1973 / 1993.", "1973"),
              ("The Bishnoi community protects the blackbuck / tiger.", "blackbuck"),
              ("Demarcation of sanctuaries does / does not directly involve the community.", "does not")],
        blanks=[("\U0001F42F", "Project Tiger, launched in %s, was one of the world's best-known wildlife campaigns.", "1973"),
                ("\U0001F91A", "In the %s movement, people of the Himalayas hugged trees to stop them being felled.", "Chipko"),
                ("\U0001F332", "Forests that are most valuable and best protected are called %s forests.", "reserved"),
                ("\U0001F48A", "The medicinal Himalayan Yew yields %s, a drug used against cancer.", "Taxol")],
        ask=[("What is biodiversity and why does it matter?", "The <b>variety of all living things</b>; it keeps our life-support systems (air, water, soil) and the genetic diversity of life."),
             ("How have human activities depleted flora and fauna?", "Through <b>deforestation</b>, mining, big dam projects, over-grazing and <b>hunting and poaching</b>."),
             ("Name the three categories of forest in India.", "<b>Reserved, protected and unclassed</b> forests.")]),
    3: dict(  # Water Resources
        teach="This chapter explains why water, though renewable, is becoming scarce, the role and the problems of "
              "multi-purpose river projects (and the movements against them), and how traditional and modern "
              "rainwater harvesting helps conserve and store water.",
        points=[("\U0001F4A7", "Water is renewed through the water cycle, yet scarcity is growing."),
                ("\U0001F3D7️", "Multi-purpose projects give irrigation and power but displace people."),
                ("\U0001F6AB", "Movements like the Narmada Bachao Andolan oppose big dams."),
                ("⛈️", "Rainwater harvesting (tankas, johads, bamboo pipes) stores water.")],
        words=[("\U0001F4A7", "water scarcity"), ("\U0001F504", "water cycle"), ("\U0001F3DE️", "dam"),
               ("⚡", "hydel power"), ("\U0001F6E2️", "Narmada Bachao"), ("\U0001F327️", "rainwater harvesting"),
               ("\U0001FAA3", "tanka"), ("\U0001F38B", "bamboo drip")],
        remember="Water is renewable but limited; conserve it, and harvest rainwater to meet growing needs.",
        pick=[("Water is a renewable / non-renewable resource.", "renewable"),
              ("Bhakra-Nangal is a multi-purpose project on the Satluj / Narmada.", "Satluj"),
              ("The Narmada Bachao Andolan opposed the Sardar Sarovar / Hirakud dam.", "Sardar Sarovar"),
              ("Tankas store rainwater underground in Rajasthan / Kerala.", "Rajasthan")],
        blanks=[("\U0001F504", "All water keeps moving through the %s cycle, which makes it renewable.", "water"),
                ("\U0001F3DE️", "Jawaharlal Nehru called dams the '%s of modern India'.", "temples"),
                ("\U0001FAA3", "In Rajasthan, rooftop rainwater is stored underground in a %s.", "tanka"),
                ("\U0001F38B", "In Meghalaya, stream water is carried to plants through %s pipes.", "bamboo")],
        ask=[("How does water become a renewable resource?", "It keeps circulating through the <b>water (hydrological) cycle</b>, so it is continually renewed."),
             ("What are the main causes of water scarcity?", "<b>Over-exploitation</b>, a large population, over-use for farming and industry, and <b>pollution</b>."),
             ("Give one advantage and one disadvantage of multi-purpose projects.", "They give <b>irrigation and power</b>, but cause <b>displacement</b> and submerge land and forest.")]),
    4: dict(  # Agriculture
        teach="This chapter covers India's types of farming and its three cropping seasons, the conditions needed by "
              "major crops such as rice, wheat, tea and cotton, and the institutional and technological reforms "
              "(from land reform and the Green Revolution to the MSP) that support farmers.",
        points=[("\U0001F33E", "India has three cropping seasons: rabi, kharif and zaid."),
                ("\U0001F35A", "Rice and wheat are India's two staple food crops."),
                ("☕", "Tea and coffee are important beverage crops grown on hill slopes."),
                ("\U0001F3E6", "Reforms like the Green Revolution and MSP support farmers.")],
        words=[("\U0001F33E", "agriculture"), ("❄️", "rabi"), ("\U0001F327️", "kharif"),
               ("\U0001F35A", "rice"), ("\U0001F33E", "wheat"), ("☕", "tea"),
               ("\U0001F9F5", "cotton"), ("\U0001F69C", "Green Revolution")],
        remember="India's farming depends on soil, climate and season; reforms and technology help feed a growing nation.",
        pick=[("Rice is a kharif / rabi crop.", "kharif"),
              ("Gram is a rabi / kharif crop.", "rabi"),
              ("Plantation agriculture grows a single crop on a large / small area.", "large"),
              ("Pulses are leguminous crops that add nitrogen / salt to the soil.", "nitrogen")],
        blanks=[("\U0001F35A", "Rice needs high temperature and annual rainfall above %s cm.", "100"),
                ("❄️", "Rabi crops are sown in winter and harvested in %s.", "summer"),
                ("\U0001F69C", "The strategy of new seeds and fertilisers that raised food output is called the %s Revolution.", "Green"),
                ("\U0001F9D1‍\U0001F33E", "Vinoba Bhave's movement to gift land to the landless was called %s.", "Bhoodan")],
        ask=[("Name India's three cropping seasons.", "<b>Rabi, kharif and zaid.</b>"),
             ("Describe the conditions rice needs.", "A <b>kharif crop</b> needing high temperature (above 25°C), high humidity and <b>rainfall above 100 cm</b>."),
             ("Name one beverage crop and a condition it needs.", "<b>Tea</b>, which needs a warm, moist, frost-free climate and <b>deep, well-drained fertile soil</b>.")]),
    5: dict(  # Minerals and Energy Resources
        teach="This chapter explains what minerals are and how they occur, the difference between ferrous and "
              "non-ferrous minerals, and why minerals must be conserved. It then covers conventional and "
              "non-conventional sources of energy, the distribution of coal, and the promise of solar power.",
        points=[("⛏️", "Minerals occur in veins, lodes and sedimentary beds."),
                ("\U0001F9F2", "Ferrous minerals contain iron; non-ferrous ones do not."),
                ("⛽", "Conventional energy (coal, oil) is being joined by solar, wind and tidal."),
                ("☀️", "Minerals are non-renewable, so they must be conserved.")],
        words=[("⛏️", "mineral"), ("\U0001FAA8", "ore"), ("\U0001F9F2", "iron ore"),
               ("\U0001F3D4️", "mica"), ("⚫", "coal"), ("\U0001F6E2️", "petroleum"),
               ("☀️", "solar energy"), ("\U0001F501", "non-conventional")],
        remember="Minerals and fossil fuels take millions of years to form but are used up fast, so conserve them.",
        pick=[("Bauxite is formed by decomposition / evaporation of rocks.", "decomposition"),
              ("Koderma in Jharkhand is the leading producer of mica / copper.", "mica"),
              ("Monazite sand contains thorium / gold.", "thorium"),
              ("Coal and petroleum are conventional / non-conventional sources of energy.", "conventional")],
        blanks=[("⛏️", "Smaller mineral deposits in cracks are called veins and larger ones are called %s.", "lodes"),
                ("\U0001FAA8", "A rock with enough of a mineral to be mined profitably is called an %s.", "ore"),
                ("⚫", "Metallurgical Gondwana coal is found mainly in the %s valley.", "Damodar"),
                ("☀️", "Technology that turns sunlight directly into electricity is called %s.", "photovoltaic")],
        ask=[("What is a mineral?", "A <b>homogeneous, naturally-occurring substance</b> with a definable internal structure."),
             ("Distinguish ferrous and non-ferrous minerals.", "<b>Ferrous</b> minerals contain iron (iron ore, manganese); <b>non-ferrous</b> ones do not (copper, bauxite, gold)."),
             ("Why does solar energy have a bright future in India?", "India is a <b>tropical country</b> with abundant sunshine, and solar power is clean and ideal for remote areas.")]),
    6: dict(  # Manufacturing Industries
        teach="This chapter explains manufacturing and why it is vital, how industries are classified (agro-based "
              "and mineral-based, basic and consumer), the iron and steel and textile industries, and how "
              "industries pollute air, water and land — and what can be done to reduce that damage.",
        points=[("\U0001F3ED", "Manufacturing turns raw materials into more valuable finished goods."),
                ("\U0001F33E", "Industries are agro-based or mineral-based."),
                ("\U0001F3D7️", "Iron and steel is a basic industry feeding many others."),
                ("\U0001F32B️", "Industries pollute air, water, land and noise, and must be controlled.")],
        words=[("\U0001F3ED", "manufacturing"), ("\U0001F33E", "agro-based"), ("⛏️", "mineral-based"),
               ("\U0001F9F2", "iron and steel"), ("\U0001F9F5", "textile"), ("\U0001F7E1", "jute"),
               ("\U0001F3D7️", "Bhilai"), ("\U0001F32B️", "pollution")],
        remember="Manufacturing drives development and jobs, but must be run without polluting air, water and land.",
        pick=[("Bauxite is the raw material for the aluminium smelting / cement industry.", "aluminium smelting"),
              ("Telephones and computers are made by the electronic / steel industry.", "electronic"),
              ("Jute is known as the Golden / Silver Fibre.", "Golden"),
              ("Bhilai is a public-sector steel plant in Chhattisgarh / Gujarat.", "Chhattisgarh")],
        blanks=[("\U0001F3ED", "The production of goods in large quantities from raw materials is called %s.", "manufacturing"),
                ("\U0001F9F2", "An industry whose products are raw materials for other industries is called a %s industry.", "basic"),
                ("\U0001F7E1", "Jute is also known as the %s Fibre.", "Golden"),
                ("\U0001F4A7", "To cut water pollution, factories should treat their %s before releasing them.", "effluents")],
        ask=[("What is manufacturing?", "The <b>production of goods in large quantities</b> by turning raw materials into more valuable products."),
             ("What are basic industries? Give an example.", "Industries whose products are <b>raw materials for other industries</b>; e.g. the <b>iron and steel</b> industry."),
             ("How do industries pollute the environment?", "They cause <b>air, water and land pollution</b>, plus noise and thermal pollution.")]),
    7: dict(  # Lifelines of National Economy
        teach="This chapter shows why transport and communication are the lifelines of the economy. It covers "
              "roadways, railways, pipelines, waterways, ports and airways, the communication network, and trade "
              "(local and international) — all of which tie the country's regions and markets together.",
        points=[("\U0001F6E3️", "Roadways are India's most important mode of transport."),
                ("\U0001F686", "Railways are easiest to build across the level northern plains."),
                ("\U0001F6E2️", "Pipelines carry oil and gas, reducing losses and delays."),
                ("\U0001F6A2", "Trade and transport link producers to markets across the nation.")],
        words=[("\U0001F6E3️", "roadways"), ("\U0001F686", "railways"), ("\U0001F6E2️", "pipeline"),
               ("⚓", "port"), ("✈️", "airways"), ("\U0001F6A2", "waterways"),
               ("\U0001F4E1", "communication"), ("\U0001F30F", "international trade")],
        remember="Transport and communication are the lifelines that link people, resources and markets across India.",
        pick=[("The East-West corridor connects Silchar and Porbandar / Mumbai and Nagpur.", "Silchar and Porbandar"),
              ("Pipelines reduce / increase trans-shipment losses and delays.", "reduce"),
              ("Vishakhapatnam is the deepest land-locked port on the east / west coast.", "east"),
              ("Trade between two or more countries is called international / local trade.", "international")],
        blanks=[("\U0001F6E3️", "The most important mode of transportation in India is %s.", "roadways"),
                ("\U0001F686", "The rail gauge with a track width of 1.676 m is the %s gauge.", "broad"),
                ("⚓", "A river port on the Hugli is %s.", "Kolkata"),
                ("\U0001F6E1️", "Roads in the border areas are built by the Border Roads %s.", "Organisation")],
        ask=[("State any three merits of roadways.", "They cost <b>less to build</b>, can cross <b>hilly land</b> and steep slopes, and give <b>door-to-door service</b>."),
             ("Why are transport and communication called the lifelines of the economy?", "They <b>link places, people and resources</b>, moving goods and people and joining producers to markets."),
             ("What is the difference between local and international trade?", "<b>Local trade</b> is within a region; <b>international trade</b> is carried on between countries.")]),
}

SUMMARY, QBANK = sheets("class10_geo", DATA, "en")
