# -*- coding: utf-8 -*-
"""Class 10 Social Science — "Contemporary India II" (Geography, NCERT jess1
series): illustrated solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT chapter pages (jess101-jess107) that were downloaded and read. The textbook
EXERCISES (multiple choice, match, 30-word and 120-word answers) are the source
of truth; map work, project and "discuss"/survey items that depend on the
student's own place, observation or atlas are marked own(...) instead of
inventing an answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "What a resource is, and its kinds", "1 to 3",
        answers((("What is a 'resource'?", "everything in our environment that can be used to satisfy our needs, provided it is " + key("technologically accessible") + ", economically feasible and culturally acceptable"),
                 ("Are resources free gifts of nature?", "no — they are a " + key("function of human activity") + "; people transform materials in the environment into resources using technology and institutions"),
                 ("How are resources classified?", "by " + key("origin") + " (biotic / abiotic), by " + key("exhaustibility") + " (renewable / non-renewable), by " + key("ownership") + " (individual, community, national, international) and by " + key("development") + " (potential, developed stock, reserves)"),
                 ("What is sustainable development?", "development that takes place " + key("without damaging the environment") + ", and that does not compromise the needs of future generations"))),
        tip("A line from Gandhiji:", "'There is enough for everybody's need and not for anybody's greed' — he saw greed and exploitative technology as the root cause of resource depletion.")))
    s.append(card(2, "Resource planning and land use", "3 to 6",
        answers((("Why is resource planning essential in India?", "because resources are " + key("very unevenly distributed") + " — some regions are rich (Jharkhand, Chhattisgarh in minerals), others deficient (Ladakh, Rajasthan in water)"),
                 ("What are the three stages of resource planning?", "(i) " + key("identification and inventory") + " of resources by surveying and mapping, (ii) an appropriate " + key("planning structure") + " with technology and skills, and (iii) " + key("matching") + " resource plans with national development plans"),
                 ("How is India's land used (relief)?", "about " + key("43% plains") + " (farming and industry), " + key("30% mountains") + " (perennial rivers, tourism) and " + key("27% plateau") + " (minerals, fossil fuels, forests)"),
                 ("Why has the land under forest not reached the desired 33%?", "because of the heavy pressure of a growing " + key("population") + " and the demand for farmland, settlement and industry, so forests have not increased much since 1960-61"))),
        tip("Net vs gross sown area:", "net sown area is land on which crops are actually grown; add the area sown more than once in a year and you get the gross cropped area.")))
    s.append(card(3, "Soils of India", "7 to 10",
        answers((("Name India's major soil types.", key("alluvial") + ", " + key("black") + " (regur), " + key("red and yellow") + ", " + key("laterite") + ", " + key("arid (desert)") + " and " + key("forest / mountain") + " soils"),
                 ("Where is alluvial soil found, and why does it matter?", "across the " + key("northern plains") + " and river deltas; it is very fertile, rich in potash and lime, and supports " + key("intensive farming") + " of wheat, rice and sugarcane"),
                 ("Which soil suits cotton, and where is it found?", key("black soil (regur)") + ", made from lava and found over the " + key("Deccan trap") + " (Maharashtra, Gujarat, Madhya Pradesh); it holds moisture well"),
                 ("How does laterite soil form?", "by " + key("intense leaching") + " in a hot, wet monsoon climate; it is used for bricks and, when manured, grows tea, coffee and cashew"))),
        tip("Red soil's colour:", "red soil looks red because of iron spread through it; it turns yellow when it occurs in a hydrated (watery) form.")))
    s.append(card(4, "Soil erosion, and the exercises", "10 to 12",
        answers((("What is soil erosion?", "the " + key("removal of the topsoil cover") + " faster than it forms — by running water (gullies, ravines, sheet erosion), wind, and wrong ploughing up and down the slope"),
                 ("How can soil erosion in hilly areas be controlled? (Q2iii)", "by " + key("contour ploughing") + " (ploughing along the contour lines) and " + key("terrace farming") + " (cutting steps into the slope), which slow the flow of water downhill"),
                 ("MCQ: main cause of land degradation in Punjab (Q1i)", "(c) " + key("over-irrigation") + ", which causes waterlogging and salinity"),
                 ("MCQ: a state where terrace cultivation is practised (Q1ii)", "(d) " + key("Uttarakhand")),
                 ("MCQ: a state where black soil predominates (Q1iii)", "(b) " + key("Maharashtra")),
                 ("Name three states with black soil and its main crop. (Q2i)", key("Maharashtra, Gujarat and Madhya Pradesh") + " (also parts of Chhattisgarh); the main crop is " + key("cotton")))),
        own("The project items (a survey on resource use and conservation in your locality, a class discussion on conserving school resources, imagining exhausted oil supplies, and solving the word-search puzzle) are for your own work.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Biodiversity and why we conserve it", "13 to 14",
        answers((("What is biodiversity?", "the " + key("immense variety of living things") + " — plants, animals and micro-organisms — closely linked through a web of interdependence; India is one of the world's richest countries in biodiversity"),
                 ("Why must we conserve forests and wildlife? (Q3i)", "they preserve our " + key("life-support systems") + " (air, water, soil) and the " + key("genetic diversity") + " of plants and animals on which farming, fisheries and breeding depend"),
                 ("When was the Indian Wildlife (Protection) Act passed?", "in " + key("1972") + ", banning hunting, protecting habitats and restricting the wildlife trade"),
                 ("What is Project Tiger, and when did it start?", "a famous conservation campaign launched in " + key("1973") + " to save the tiger, whose numbers had crashed from about 55,000 to 1,827"))),
        tip("An IUCN word list:", "species are grouped as normal, endangered, vulnerable, rare, endemic (found only in one area) and extinct.")))
    s.append(card(2, "How flora and fauna are depleted", "15 to 16",
        answers((("How have human activities depleted flora and fauna? (Q3ii)", "through " + key("deforestation") + " for farming and industry, " + key("mining") + ", large dam projects, over-grazing, hunting and poaching, and spreading " + key("pollution")),
                 ("How did colonial forestry and the 'enrichment plantation' harm forests?", "it replaced diverse natural forest with " + key("single commercially valuable species") + " (like teak or pine), wiping out other trees and the habitats of many creatures"),
                 ("Give examples of grave habitat loss.", "the near-extinction of the " + key("cheetah") + ", pink-headed duck and others; large projects (dams, mining) have submerged or cleared vast forests"),
                 ("Who is worst affected when forests go?", "the " + key("poorest and forest-dwelling communities") + ", especially women, who must walk further for fuel, fodder and water"))),
        tip("The Himalayan Yew:", "this medicinal tree yields 'Taxol', used against cancer; over-harvesting has put it in danger — a reminder of why diversity matters.")))
    s.append(card(3, "How communities protect forests", "16 to 17",
        answers((("How have communities conserved forests and wildlife? (Q4i)", "villagers of " + key("Sariska") + " fought mining under Wildlife Protection laws; the people of " + key("Bishnoi") + " villages protect blackbuck, chinkara and khejri trees as part of their faith"),
                 ("What is the Chipko Movement?", "a community forest movement in the " + key("Himalayas") + " where people hugged trees to stop felling, and showed that community afforestation can succeed"),
                 ("What is the Beej Bachao Andolan / JFM?", key("Beej Bachao Andolan") + " (Tehri) revived crop diversity without chemicals; " + key("Joint Forest Management") + " lets villages help manage and restore degraded forest in return for its produce"),
                 ("MCQ: which strategy does NOT directly involve community participation? (Q1i)", "(d) " + key("demarcation of wildlife sanctuaries")))),
        tip("Sacred groves:", "many communities protect patches of forest (sacred groves) and certain trees and animals as sacred — an old and effective form of conservation.")))
    s.append(card(4, "Match the forest types", "18",
        match([("", "Reserved forests"), ("", "Protected forests"), ("", "Unclassed forests")],
              [("", "Most valuable; over half of forest land, best protected"), ("", "Protected from any further depletion"), ("", "Other forests and wastelands — govt, private and community")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("Why it matters:", "reserved and protected forests (permanent forest estate) together are over 90% of India's forest area, kept for forest produce and protection.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Water scarcity and why water is renewable", "19 to 21",
        answers((("How does water become a renewable resource? (Q2i)", "all water keeps moving through the " + key("hydrological (water) cycle") + " — evaporation, rain, run-off and groundwater — so freshwater is continually renewed and recharged"),
                 ("What is water scarcity, and what causes it? (Q2ii)", "a " + key("shortage of usable water") + "; it is caused not only by low rainfall but mainly by " + key("over-exploitation") + ", a large and growing population, over-use for irrigation and industry, and " + key("pollution")),
                 ("Can a region have plenty of water yet still face scarcity?", "yes — many cities do; water may be enough but it is " + key("over-used, unequally shared or badly polluted") + ", so it is not fit to use"),
                 ("MCQ: classify water scarcity (Q1i)", "high rainfall = " + key("not scarce") + "; high rainfall + large population = " + key("scarce") + "; high rainfall but polluted = " + key("scarce") + "; low rainfall + low population = " + key("not scarce")))),
        tip("A warning figure:", "it is predicted that by 2025 nearly two billion people will live in conditions of absolute water scarcity.")))
    s.append(card(2, "Multi-purpose river projects", "21 to 25",
        answers((("What is a multi-purpose river project?", "a dam built to serve " + key("many purposes at once") + " — irrigation, hydroelectricity, flood control, water supply, fishing and recreation; e.g. Bhakra-Nangal and Hirakud"),
                 ("Compare the advantages and disadvantages. (Q2iii)", "they give " + key("irrigation, power and flood control") + ", but also cause " + key("displacement of people") + ", submerge forests, block fish movement, worsen floods with silt and trigger protests"),
                 ("MCQ: which is NOT an argument IN FAVOUR of these projects? (Q1ii)", "(c) that they lead to " + key("large-scale displacement and loss of livelihood") + " — that is a drawback, not a benefit"),
                 ("What is the Narmada Bachao Andolan?", "a people's movement against the " + key("Sardar Sarovar Dam") + " on the Narmada, over the displacement of tribal people and the submerging of land and forest"))),
        tip("'Temples of modern India':", "Jawaharlal Nehru proudly called dams this, as they were meant to drive farming and industry — but today many are questioned for their social and ecological cost.")))
    s.append(card(3, "Correct the false statements", "29",
        answers((("Rewrite: 'Dense urban populations have helped proper utilisation of water.' (Q1iii-a)", "dense urban populations and urban lifestyles have led to " + key("over-use and shortage") + " of water, not its proper utilisation"),
                 ("Rewrite: 'Damming rivers does not affect flow or sediment.' (Q1iii-b)", "regulating and damming rivers " + key("does affect") + " the river's natural flow and its sediment (silt) flow"),
                 ("Rewrite: 'Rooftop harvesting is popular in Rajasthan despite the Indira Gandhi Canal.' (Q1iii-c)", "in Rajasthan rooftop rainwater harvesting is " + key("declining") + " where tap water from the Indira Gandhi Canal is available"))),
        tip("Why it matters:", "big dams change the river for everyone downstream — the water that reaches farms and fish, and the silt that keeps the soil fertile.")))
    s.append(card(4, "Rainwater harvesting", "26 to 29",
        answers((("How is rainwater harvested in semi-arid Rajasthan? (Q3i)", "households build underground " + key("tankas") + " to store rooftop rainwater (and canal water) for drinking in the dry season; " + key("khadins") + " and " + key("johads") + " store water in the fields"),
                 ("Give modern and regional harvesting methods. (Q3ii)", key("rooftop rainwater harvesting") + " is common in Shillong; in Gendathur (Karnataka) homes collect rooftop water; Rajasthan's " + key("tankas") + " store it underground"),
                 ("What is bamboo drip irrigation?", "a 200-year-old method in " + key("Meghalaya") + " where stream water is carried to plants through " + key("bamboo pipes") + ", dripping at the roots"),
                 ("What are guls and kuls?", "channels in the " + key("Western Himalayas") + " that divert river and stream water to the fields for irrigation"))),
        own("The map/field items — enacting a local water-dispute scene and surveying water use — are for your own activity.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Farming types and cropping seasons", "31 to 33",
        answers((("Name India's main types of farming.", key("primitive subsistence") + " (slash-and-burn / shifting), " + key("intensive subsistence") + " (small plots, much labour) and " + key("commercial") + " farming (including plantation agriculture)"),
                 ("MCQ: a single crop grown on a large area is... (Q1i)", "(b) " + key("plantation agriculture")),
                 ("Name India's three cropping seasons.", key("rabi") + " (sown Oct-Dec, harvested Apr-Jun: wheat, gram, mustard), " + key("kharif") + " (monsoon: paddy, maize, cotton, jute) and " + key("zaid") + " (summer: watermelon, cucumber, fodder)"),
                 ("MCQ: which is a rabi crop? (Q1ii)", "(b) " + key("gram")))),
        tip("Western cyclones help rabi:", "winter rain from western temperate cyclones, and the success of the green revolution, make the north-west India's rabi (wheat) bowl.")))
    s.append(card(2, "The staple food crops: rice and wheat", "33 to 35",
        answers((("Describe the conditions rice needs. (Q3ii)", "rice is a " + key("kharif crop") + " needing " + key("high temperature (above 25°C)") + ", high humidity and " + key("rainfall above 100 cm") + "; in drier areas (Punjab, Haryana) it grows with irrigation"),
                 ("Name a staple crop and where it is grown. (Q2ii)", key("rice") + " is the staple of most Indians, grown in the northern and north-eastern plains, coastal and deltaic regions; India is the world's second largest producer after China"),
                 ("What conditions does wheat need?", "a " + key("cool growing season") + ", bright sunshine at ripening and 50-75 cm rain; grown in the " + key("Ganga-Satluj plains") + " and the black-soil Deccan"),
                 ("MCQ: which is a leguminous crop? (Q1iii)", "(a) " + key("pulses") + " — being legumes, they help fix nitrogen in the soil"))),
        tip("Pulses and the soil:", "pulses are mostly grown in rotation with other crops because, as legumes, they restore the soil's fertility.")))
    s.append(card(3, "Beverage and other crops", "35 to 40",
        answers((("Name a beverage crop and its conditions. (Q2i)", key("tea") + " needs a warm, moist, frost-free climate with " + key("deep, fertile, well-drained soil") + " rich in humus, and frequent, evenly-spread showers; it grows on hill slopes (Assam, Darjeeling, the Nilgiris)"),
                 ("What are the four major fibre crops?", key("cotton") + ", " + key("jute") + ", hemp and natural " + key("silk") + "; rearing silkworms for silk is called sericulture"),
                 ("Where does cotton grow best?", "in the drier " + key("black (regur) soil") + " of the Deccan; it needs high temperature, light rain, 210 frost-free days and bright sunshine — a kharif crop taking 6-8 months"),
                 ("What is the difference between kharif and rabi crops?", key("kharif") + " crops are sown with the monsoon and harvested in autumn (paddy, cotton); " + key("rabi") + " crops are sown in winter and harvested in summer (wheat, gram)"))),
        tip("The two revolutions:", "the Green Revolution raised food-grain output with new seeds and fertiliser; the White Revolution (Operation Flood) did the same for milk.")))
    s.append(card(4, "Reforms and the exercise", "38 to 41",
        answers((("List the institutional reforms for farmers. (Q2iii)", key("abolition of zamindari") + ", " + key("consolidation of holdings") + ", collectivisation and cooperation, land reform (First Plan), " + key("crop insurance") + ", Grameen banks and cooperative societies"),
                 ("What steps did government take to raise production? (Q3i)", "the " + key("Green and White Revolutions") + ", crop insurance, " + key("Kisan Credit Card (KCC)") + " and PAIS, loans at low interest, farm bulletins on radio/TV, and a " + key("minimum support price (MSP)") + " for important crops"),
                 ("What was the Bhoodan-Gramdan movement?", key("Vinoba Bhave's") + " movement, following Gandhiji's gram swarajya, in which landowners gifted " + key("land to the landless") + " (it began at Pochampally in Telangana)"))),
        own("The project items (a group discussion on literacy among farmers, marking wheat areas on an outline map, and the word-search puzzle) are for your own work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "What minerals are, and how they occur", "42 to 46",
        answers((("What is a mineral? (Q2ii)", "a " + key("homogeneous, naturally-occurring substance") + " with a definable internal structure; minerals are usually found in ores (rocks with enough of the mineral to be worth mining)"),
                 ("How are minerals formed in igneous and metamorphic rocks? (Q2iii)", "in " + key("cracks, crevices, faults or joints") + "; the smaller deposits are called " + key("veins") + " and the larger are called " + key("lodes") + ", formed as molten/gaseous minerals cool while being forced up"),
                 ("MCQ: mineral formed by decomposition of rocks, leaving a residual weathered mass (Q1i)", "(b) " + key("bauxite")),
                 ("MCQ: minerals deposited in the strata of which rocks? (Q1iii)", "(a) " + key("sedimentary rocks") + ", where minerals occur in beds or layers (like coal and some iron ore)"))),
        tip("A caution:", "minerals take millions of years to form but are used up quickly — we have only a fixed stock, so they must be used sparingly.")))
    s.append(card(2, "Ferrous, non-ferrous and famous mines", "46 to 51",
        answers((("Distinguish ferrous and non-ferrous minerals. (Q2i-a)", key("ferrous") + " minerals contain iron (iron ore, manganese, chromite); " + key("non-ferrous") + " minerals do not (copper, bauxite, lead, zinc, gold)"),
                 ("MCQ: Koderma, Jharkhand, is the leading producer of... (Q1ii)", "(b) " + key("mica") + ", a mineral vital to the electrical and electronics industry"),
                 ("MCQ: which mineral is contained in Monazite sand? (Q1iv)", "(c) " + key("thorium") + ", used as atomic (nuclear) fuel"),
                 ("Why must we conserve mineral resources? (Q2iv)", "because minerals are " + key("non-renewable") + " and take millions of years to form; good ores are shrinking, and mining ever-poorer deposits costs more — so we must recycle and use substitutes"))),
        tip("Khetri and Koderma:", "Khetri (Rajasthan) is famous for copper, and Koderma (Jharkhand) for mica — handy names for the crossword.")))
    s.append(card(3, "Conventional and non-conventional energy", "51 to 56",
        answers((("Distinguish conventional and non-conventional sources. (Q2i-b)", key("conventional") + " sources are long-used — firewood, coal, petroleum, natural gas and electricity; " + key("non-conventional") + " sources are newer and cleaner — solar, wind, tidal, geothermal, nuclear, biogas"),
                 ("Describe the distribution of coal in India. (Q3i)", key("Gondwana coal") + " (metallurgical) lies in the Damodar valley (Jharia, Raniganj, Bokaro) and the Godavari, Mahanadi, Son and Wardha valleys; younger " + key("tertiary coal") + " is in the north-east (Meghalaya, Assam, Arunachal, Nagaland)"),
                 ("Why does solar energy have a bright future in India? (Q3ii)", "India is a " + key("tropical country") + " with plenty of sunshine; " + key("photovoltaic") + " technology turns sunlight straight into electricity, it is clean and ideal for remote rural areas, and it reduces reliance on firewood and dung"))),
        tip("Tidal and geothermal:", "the Gulfs of Khambhat and Kachchh and the Sundarban delta suit tidal energy; geothermal plants tap the Earth's inner heat (as at Manikaran, Himachal Pradesh).")))
    s.append(card(4, "Ferrous minerals and conservation", "47 to 56",
        answers((("Where is the best iron ore found?", "in the " + key("Bailadila") + " range (Chhattisgarh) and in Odisha, Jharkhand and Karnataka; India has good reserves of high-grade " + key("haematite and magnetite")),
                 ("Aluminium is obtained from which ore?", key("bauxite") + ", which is used in the aluminium-smelting industry"),
                 ("How can we conserve minerals and energy?", "by " + key("using them efficiently") + ", recycling metals, finding substitutes and shifting to " + key("renewable energy") + " (solar, wind, biogas) so non-renewable stocks last longer"))),
        own("The crossword puzzle (finding mineral names) is for your own activity.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What manufacturing is", "59 to 61",
        answers((("What is manufacturing? (Q2i)", "the " + key("production of goods in large quantities") + " by processing raw materials into more valuable finished products — e.g. turning iron ore into steel, or cotton into cloth"),
                 ("What are basic industries? Give an example. (Q2ii)", "industries whose products are " + key("raw materials for other industries") + "; an example is the " + key("iron and steel industry") + ", which supplies metal to many other industries"),
                 ("MCQ: which industry uses bauxite as a raw material? (Q1i)", "(a) " + key("aluminium smelting")),
                 ("MCQ: which industry makes telephones and computers? (Q1ii)", "(b) " + key("electronic") + " industry"))),
        tip("Why manufacturing matters:", "it is the backbone of development — it creates jobs, uses up farm and mineral produce, and brings in foreign money through exports.")))
    s.append(card(2, "Kinds of industries", "61 to 66",
        answers((("How are industries classified by raw material?", key("agro-based") + " (cotton, jute, sugar, vegetable oil — raw materials from farming) and " + key("mineral-based") + " (iron and steel, cement, aluminium)"),
                 ("What is jute also known as?", "the " + key("'Golden Fibre'") + "; India is a leading producer, and most jute mills are in the Hugli basin of West Bengal"),
                 ("Name the chief raw materials of the iron and steel industry.", key("iron ore, coking coal and limestone") + " (in roughly 4:2:1 ratio), plus manganese"),
                 ("Name a public-sector steel plant in Chhattisgarh.", "the " + key("Bhilai") + " Steel Plant"))),
        tip("Sugar belt shift:", "the sugar industry is steadily moving from the north to the southern and western states, where the cane is richer in sucrose and the crushing season is longer.")))
    s.append(card(3, "Industry and the environment", "66 to 69",
        answers((("How do industries pollute the environment? (Q3i)", "they cause " + key("air pollution") + " (smoke and gases), " + key("water pollution") + " (chemical and organic effluents into rivers), " + key("land pollution") + " (solid waste), and " + key("noise and thermal") + " pollution"),
                 ("What steps minimise this degradation? (Q3ii)", key("treating effluents") + " before release, reusing and recycling water, " + key("rainwater harvesting") + ", fitting smokestacks with filters and scrubbers, and controlling noise with silencers"),
                 ("Give an example of a factory cleaning up.", "the " + key("NTPC") + " power company reduces pollution by using ash ponds, treating water and preserving ecology where it sets up plants"))),
        tip("The Ganga and industry:", "the stretch of the Ganga between Kanpur and Varanasi has long been badly polluted by industrial and other waste — a reason clean-up drives matter.")))
    s.append(card(4, "Industry word clues", "69 to 70",
        answers((("Used to drive machinery (5) (P___)", key("Power")),
                 ("People who work in a factory (6) (W___)", key("Worker")),
                 ("Where the product is sold (6) (M___)", key("Market")),
                 ("A person who sells goods (8) (R___)", key("Retailer")),
                 ("The thing produced (7) (P___)", key("Product")),
                 ("To make or produce (11) (M___)", key("Manufacture")),
                 ("Land, water and air degraded (9) (P___)", key("Pollution")))),
        own("The project (studying a local agro-based and a mineral-based industry) and the word-search puzzle are for your own work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Roadways and railways", "71 to 76",
        answers((("State any three merits of roadways. (Q2i)", "roads cost " + key("less to build than railways") + ", can cross " + key("hilly and uneven land") + " and steep slopes, are economical over short distances, and give " + key("door-to-door service")),
                 ("Where and why is rail transport most convenient? (Q2ii)", "in the " + key("northern plains") + ", because their vast " + key("level land") + ", dense population and rich farming make it easy and worthwhile to lay and run railway lines"),
                 ("MCQ: the east-west corridor connects... (Q1i)", "(b) " + key("Silchar and Porbandar")),
                 ("MCQ: the most important mode of transportation in India (Q1v)", "(c) " + key("roadways") + ", which carry most of India's passengers and much of its freight"))),
        tip("The Golden Quadrilateral:", "super-highways link Delhi-Kolkata-Chennai-Mumbai, with North-South (Srinagar to Kanniyakumari) and East-West (Silchar to Porbandar) corridors.")))
    s.append(card(2, "Pipelines, ports and border roads", "76 to 79",
        answers((("MCQ: which mode reduces trans-shipment losses and delays? (Q1ii)", "(c) " + key("pipelines") + ", which carry crude oil, petroleum products and natural gas straight to their destination"),
                 ("MCQ: which state is NOT on the H.V.J. pipeline? (Q1iii)", "(b) " + key("Maharashtra") + " — the Hazira-Vijaipur-Jagdishpur line runs through Gujarat, Madhya Pradesh and Uttar Pradesh"),
                 ("MCQ: the deepest land-locked, well-protected port on the east coast (Q1iv)", "(d) " + key("Vishakhapatnam")),
                 ("What is the significance of border roads? (Q2iii)", "built by the " + key("Border Roads Organisation") + " (1960) in the northern and north-eastern border areas, they improve " + key("access in difficult terrain") + ", aid defence and help develop remote regions"))),
        tip("A riverine port:", "Kolkata is a river port on the Hugli, while Vishakhapatnam, Paradip and Chennai are major sea ports on the east coast.")))
    s.append(card(3, "Trade and the lifelines of the economy", "79 to 82",
        answers((("What is trade, and how do international and local trade differ? (Q2iv)", "trade is the " + key("exchange of goods and services") + "; " + key("local trade") + " happens within a town or region, while " + key("international trade") + " is carried on between different countries"),
                 ("MCQ: trade between two or more countries is called... (Q1vi)", "(b) " + key("international trade")),
                 ("Why are transport and communication called the lifelines of the economy? (Q3i)", "like blood vessels in a body, they " + key("link places, people and resources") + " — moving raw materials, goods and people, connecting producers to markets, and binding the nation together"),
                 ("How has international trade changed recently? (Q3ii)", "trade in " + key("commodities") + " has given way to a fast-growing exchange of " + key("information and knowledge-based services") + " (like IT), and tourism has become a major earner"))),
        tip("Trade is the economic barometer:", "the balance of trade — the difference between a country's exports and imports — is a key measure of a nation's economic health.")))
    s.append(card(4, "Quiz drive", "82 to 83",
        answers((("Northern terminal of the North-South corridor.", key("Srinagar")),
                 ("Headquarters of the Southern Railway zone.", key("Chennai")),
                 ("The rail gauge with a track width of 1.676 m.", key("Broad gauge")),
                 ("A riverine port.", key("Kolkata")),
                 ("Busiest railway junction in northern India.", key("Mughalsarai") + " (now Pt. Deen Dayal Upadhyaya Junction)"))),
        own("The word-search activity (finding transport destinations across the country) is for your own work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Resources and Development.pdf",
         title="Resources and Development", unit="Contemporary India II &middot; Resources", build=ch1),
    dict(number=2, file="02 - Forest and Wildlife Resources.pdf",
         title="Forest and Wildlife Resources", unit="Contemporary India II &middot; Resources", build=ch2),
    dict(number=3, file="03 - Water Resources.pdf",
         title="Water Resources", unit="Contemporary India II &middot; Resources", build=ch3),
    dict(number=4, file="04 - Agriculture.pdf",
         title="Agriculture", unit="Contemporary India II &middot; Resources", build=ch4),
    dict(number=5, file="05 - Minerals and Energy Resources.pdf",
         title="Minerals and Energy Resources", unit="Contemporary India II &middot; Resources", build=ch5),
    dict(number=6, file="06 - Manufacturing Industries.pdf",
         title="Manufacturing Industries", unit="Contemporary India II &middot; Manufacturing and Economy", build=ch6),
    dict(number=7, file="07 - Lifelines of National Economy.pdf",
         title="Lifelines of National Economy", unit="Contemporary India II &middot; Manufacturing and Economy", build=ch7),
]

SOLUTIONS = CHAPTERS
