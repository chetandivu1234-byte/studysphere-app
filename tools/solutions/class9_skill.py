# -*- coding: utf-8 -*-
"""Class 9 Skill Education — "Kaushal Vikas" (English): illustrated solution
cards.

Kaushal Vikas is a NEP vocational / activity book for Grade 9. The learner
actually DOES the work — keeps a crop calendar, builds a rooftop garden, sets up
a precision-farming nursery, shapes wood, metal, clay and cloth, lays bricks,
runs a water-wise health camp and a local tourism walk. So every "visit",
"build", "measure", "survey", "design", "interview" and "fill the table" task is
the child's own hands-on project work and is marked own(...); no specific answer
is invented for it.

Where the book STATES facts — the cropping seasons and soil and seed tests,
rooftop gardening and potting mixture, precision farming and its tools, the
additional life-form / machine / human-service vocations and their keywords, the
shaping processes and measurement, the parts of a building and brick bonds,
apparel making and stitches, service orientation and the service environment,
healthcare parameters and remedies, and tourism services and maps — the cards
give those facts, read from the official NCERT chapter PDFs (iekv101 to iekv112).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Introduction to Agricultural Practices (Work with Life Forms)
def ch1():
    s = []
    s.append(card(1, "Farming through the year", "4 to 8",
        answers((("What is a crop calendar?",
                  "a " + key("structured schedule of farming activities") + " through the year — when to sow, care for and harvest each crop"),
                 ("Which crops are grown in the Rabi (winter) season?",
                  key("wheat, barley, gram, peas and mustard") + " — sown in October to November and harvested in March to April"),
                 ("Which crops are grown in the Kharif (monsoon) season?",
                  key("rice, maize, bajra, cotton and groundnut") + ", which need heat and heavy rain"),
                 ("What is the Zaid (summer) season for?",
                  "short summer crops like " + key("watermelon, cucumber and muskmelon") + ", grown between the Rabi and Kharif seasons"))),
        tip("Right crop, right season:", "matching a crop to its season means it gets the temperature and water it needs, so the harvest is healthy and plentiful.")))
    s.append(card(2, "Reading the weather", "9 to 12",
        answers((("Why does climate matter so much in farming?",
                  "temperature, rainfall and humidity decide " + key("which crops grow well") + " in a place and when to sow them"),
                 ("What is a meteorological observatory?",
                  "a set of simple instruments that " + key("measure the weather") + " — rainfall, temperature, humidity and wind"),
                 ("What does a rain gauge measure, and what does a wind vane show?",
                  "a " + key("rain gauge measures rainfall") + "; a " + key("wind vane shows the direction of the wind")),
                 ("How does a dry-and-wet-bulb thermometer tell you the humidity?",
                  "from the " + key("difference between the two readings") + " — a small gap means humid air, a big gap means dry air"))),
        tip("Which body collects this data?", "the India Meteorological Department (IMD) records weather across the country and shares forecasts and farming advice through apps and Krishi Vigyan Kendras.")))
    s.append(card(3, "Knowing your soil", "13 to 16",
        answers((("Which three kinds of particles make up soil?",
                  key("sand (the largest), silt (medium) and clay (the smallest)") + ", along with organic matter, water and air"),
                 ("What does the mason-jar test show?",
                  "soil is shaken in water and left to settle — " + key("sand sinks to the bottom, silt rests in the middle and clay floats on top") + ", showing the soil's texture"),
                 ("What is soil pH, and what is best for most plants?",
                  "pH tells you if soil is " + key("acidic or basic") + "; most plants grow best in " + key("slightly acidic to neutral soil, about pH 6 to 7")),
                 ("How can you correct very acidic soil?",
                  "add " + key("compost, wood ash or lime") + " to raise the pH towards neutral"))),
        tip("Test before you plant:", "healthy soil has the right texture and pH; testing first tells you what to add, so roots get air, water and nutrients.")))
    s.append(card(4, "Good seeds, natural food", "17 to 20",
        answers((("Why test seeds before sowing?",
                  "to make sure they are " + key("healthy and alive") + ", so that most of them will germinate"),
                 ("How does the salt-water float test sort seeds?",
                  "seeds are put in salty water — " + key("damaged or hollow seeds float and are removed") + ", while good heavy seeds sink"),
                 ("What is seed dormancy?",
                  "a natural resting state in which a seed " + key("stays alive but does not germinate") + " until conditions are right"),
                 ("What is vermicompost?",
                  "an organic fertiliser made by " + key("earthworms breaking down farm and kitchen waste") + " into rich manure"))),
        tip("Nature's own inputs:", "testing seeds and using compost, biofertilisers and plant-based pesticides keeps farming healthy and safe for the soil.")))
    s.append(card(5, "Match the test to its job", "9 to 20",
        match([("", "Rain gauge"), ("", "Wind vane"), ("", "Mason-jar test"), ("", "Salt-water test")],
              [("", "Measures rainfall"), ("", "Shows wind direction"), ("", "Checks soil texture"), ("", "Sorts out bad seeds")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Each tells you something:", "weather, soil and seed tests each give the farmer facts, and good decisions come from putting all of them together.")))
    s.append(card(6, "Your own agriculture work", "3 to 22",
        own("Keeping a crop calendar for your area, setting up and reading the school meteorological observatory, doing the mason-jar soil-texture "
            "and pH tests, running the salt-water seed-float and germination tests, and preparing vermicompost and plant-based pesticides are all "
            "your own hands-on work — do them and record your readings using the pages in your book. Always work under your teacher's supervision.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Rooftop Gardening (Work with Life Forms)
def ch2():
    s = []
    s.append(card(1, "A garden on the roof", "30, 31",
        answers((("What is rooftop gardening?",
                  key("growing plants on the roof") + " of a house, school or building, which is useful where there is little land"),
                 ("How does a rooftop garden help the building and the family?",
                  "it keeps the building " + key("cooler, improves air quality and gives fresh home-grown vegetables")),
                 ("What three things do you plan for in the layout?",
                  key("space between pots, enough sunlight (about 5 to 6 hours) and the weight the roof can safely carry")),
                 ("Why must the roof be protected from water?",
                  "water from the pots can " + key("seep into the roof") + ", so pots are kept on trays, tiles or stands"))),
        tip("Sunlight and safety first:", "a rooftop garden needs good sunlight and a roof strong enough for the pots, water and soil — plan both before you plant.")))
    s.append(card(2, "The right mix in a pot", "32, 33",
        answers((("Why is garden soil alone not used in pots?",
                  "it is too " + key("heavy and dense") + " for a pot and holds too little air for the roots"),
                 ("What is a good potting mixture?",
                  key("cocopeat, compost or vermicompost and soil") + " in about a 1:1:1 proportion, which stays light and airy"),
                 ("What is a seed germination test?",
                  "sowing a counted number of seeds and later " + key("counting how many sprout") + " to find the germination rate"),
                 ("How do you adjust a pot's soil pH?",
                  "add " + key("lime to acidic soil or sulphur to alkaline soil") + " to bring it near a neutral pH of 6.5 to 7.0"))),
        tip("Light and living:", "a good potting mix is light, drains well and is full of compost, so roots can breathe and feed in the small space of a pot.")))
    s.append(card(3, "Caring for the plants", "32, 34",
        answers((("Why must you water pots with care?",
                  "too little water causes " + key("water stress") + ", while too much water can " + key("suffocate the roots")),
                 ("What is Water Holding Capacity (WHC)?",
                  "the " + key("maximum amount of water the potting mix can hold") + ", found from the wet and dry weight of the mix"),
                 ("Name some common garden pests and a safe way to manage them.",
                  key("snails, beetles and whiteflies") + " — managed by hand picking, salt lines and a " + key("neem or soap-water spray")),
                 ("What is mulching, and how does it help?",
                  "covering the soil with " + key("straw, dry leaves or wood chips") + " to stop weeds and keep the soil moist"))),
        tip("Just enough water:", "pots cannot drain like open ground, so water them gently and only when needed; neem spray and mulch keep pests and weeds down without chemicals.")))
    s.append(card(4, "Harvest and store", "35, 36",
        answers((("Why is timely harvesting important?",
                  "picking produce at the right time keeps its " + key("quality and freshness") + "; delay makes it overripe or spoilt"),
                 ("How should leafy vegetables be stored?",
                  "kept " + key("cool and moist") + ", or wrapped in damp cloth, so they do not wilt"),
                 ("How are tomatoes best stored?",
                  "at " + key("room temperature") + " until they are fully ripe"),
                 ("Why use baskets or perforated containers for storage?",
                  "they " + key("let air circulate") + ", which keeps the produce fresh longer"))),
        tip("The reward of gardening:", "harvesting at the right time and storing produce in cool, airy containers means the food you grew stays fresh and tasty.")))
    s.append(card(5, "Match the garden idea", "30 to 36",
        match([("", "Potting mixture"), ("", "Mulching"), ("", "Neem spray"), ("", "Germination test")],
              [("", "Light mix for pots"), ("", "Covers soil, stops weeds"), ("", "Natural pest control"), ("", "Checks how many seeds sprout")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Small space, real food:", "each of these simple techniques helps a rooftop garden give healthy plants and a good harvest in a limited space.")))
    s.append(card(6, "Your own rooftop garden work", "30 to 37",
        own("Checking the roof for sunlight, space and safe load, mixing your own potting media, testing seed germination, sowing and watering "
            "the pots, measuring the Water Holding Capacity, spotting and managing pests with neem and soap sprays, mulching, and harvesting and "
            "storing the produce are all your own hands-on work — do them and fill the tables from your own garden using the pages in your book. "
            "Always check the roof's safety with an adult before you begin.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Precision Farming (Work with Life Forms)
def ch3():
    s = []
    s.append(card(1, "What is precision farming?", "39, 40",
        answers((("What is precision farming?",
                  "using " + key("science and technology to improve the harvest") + " while caring for the environment"),
                 ("What does the word 'precision' mean here?",
                  key("exactly as required and the same every time") + " — giving plants the right amount of water, nutrients and care at the right time"),
                 ("How is precision farming different from traditional farming?",
                  "it uses " + key("sensors, drip irrigation and data-based decisions") + " instead of guessing by experience"),
                 ("Why is it useful in small nurseries?",
                  "it " + key("saves water and reduces waste") + " of fertiliser and pesticide, where space and resources are limited"))),
        tip("Exactly what the plant needs:", "precision farming gives each plant just the right amount of water and food at the right time, so nothing is wasted and plants stay healthy.")))
    s.append(card(2, "Protecting the crop", "44, 45",
        answers((("What does a greenhouse do?",
                  key("lowers the temperature and protects plants from rain and frost")),
                 ("What is a low-tunnel used for?",
                  "a small tunnel of hoops and polythene that " + key("traps heat to raise the temperature") + " and extends the growing season"),
                 ("What is a humidity chamber for?",
                  "it keeps the air " + key("very humid") + ", which helps young nursery seedlings and cuttings grow"),
                 ("What does a shade-net protect plants from?",
                  key("high temperature and scorching sunlight")))),
        tip("Change the weather in a small space:", "greenhouses, low-tunnels, humidity chambers and shade-nets let a farmer create the exact conditions a crop needs, whatever the season outside.")))
    s.append(card(3, "Watering and feeding with care", "51, 53",
        answers((("What is drip irrigation?",
                  "a system that delivers water " + key("drop by drop straight to the roots") + " through small drippers, saving water"),
                 ("What does a soil-moisture sensor do?",
                  "it tells the system " + key("when the soil needs water") + ", so water is given only when required"),
                 ("What is fertigation?",
                  "supplying " + key("fertiliser dissolved in the irrigation water") + ", so water and nutrients reach the roots together"),
                 ("How much organic carbon should healthy soil have?",
                  "about " + key("1.5 to 2.0 per cent") + " — tested by adding hydrogen peroxide and watching for fizzing"))),
        tip("Measured water, measured food:", "drip irrigation with sensors gives water drop by drop only when needed, and fertigation feeds the plant through the same water — precise and thrifty.")))
    s.append(card(4, "Biofertiliser, pests and harvest", "55, 57, 58",
        answers((("What is a biofertiliser like LAB culture?",
                  "a fertiliser of " + key("helpful living micro-organisms") + "; LAB culture is made by fermenting rice-rinse water and milk"),
                 ("How does a light trap help with pests?",
                  "its light " + key("attracts and traps insect pests") + ", which helps identify them and reduce their number"),
                 ("Why should pests be managed, not wiped out?",
                  "insects are " + key("part of the ecosystem") + ", so we balance crop protection with environmental health"),
                 ("How do sensors and QR codes help after harvest?",
                  "sensors watch " + key("temperature and humidity") + " in storage and transport, and a QR code label records the produce's origin and harvest date"))),
        tip("Smart all the way to market:", "precision farming uses living biofertilisers, light traps and data right up to storage and packaging, keeping produce fresh and reducing losses.")))
    s.append(card(5, "Match the method to its idea", "44 to 58",
        match([("", "Low-tunnel"), ("", "Humidity chamber"), ("", "Drip irrigation"), ("", "Light trap")],
              [("", "Traps heat for crops"), ("", "Keeps air very humid"), ("", "Water drop by drop"), ("", "Attracts insect pests")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Technology serving the plant:", "each precision tool meets one exact need — warmth, humidity, water or pest control — so the whole crop gets consistent, careful care.")))
    s.append(card(6, "Your own precision farming work", "40 to 60",
        own("Visiting a precision farm or Krishi Vigyan Kendra and questioning the expert, collecting weather data, building a humidity chamber, "
            "low-tunnel and drip-irrigation system, testing the soil's organic carbon, preparing LAB-culture biofertiliser, setting up a light trap, "
            "and harvesting, labelling and storing the produce are all your own hands-on work — do them and record them using the pages in your book. "
            "Always work under your teacher's supervision and wear safety gear when using chemicals and tools.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Additional Vocations (Life Forms)
def ch4():
    s = []
    s.append(card(1, "Growing mushrooms", "61, 62",
        answers((("How do mushrooms grow?",
                  "from " + key("spores, not seeds") + ", spreading a root-like network called " + key("mycelium") + " through the substrate"),
                 ("What conditions do mushrooms need?",
                  key("the right temperature (about 25 to 30 degrees), high humidity, ventilation and clean, hygienic surroundings")),
                 ("What is spawn, and what is inoculation?",
                  key("spawn is substrate full of growing mycelium") + "; inoculation is " + key("adding spawn into a larger sterilised substrate")),
                 ("Why is sterilisation important?",
                  "it " + key("removes germs and other organisms") + " from the growing medium, so only the mushroom grows"))),
        tip("A crop that needs no soil:", "mushrooms grow from spores in a clean, moist, airy space — hygiene at every step keeps harmful moulds away.")))
    s.append(card(2, "Aquaponics and fish farming", "63, 64, 65",
        answers((("What is aquaponics?",
                  "a system that combines " + key("fish (aquaculture) and plants (hydroponics)") + " so both grow together"),
                 ("What is the nitrogen cycle in aquaponics?",
                  "the process where " + key("bacteria turn fish waste into nutrients") + " that the plants can use"),
                 ("What is pisciculture?",
                  key("rearing fish in ponds or tanks") + ", keeping the water clean and well oxygenated"),
                 ("What do 'spawn' and 'juveniles' mean in fish farming?",
                  key("spawn are newly hatched baby fish") + "; juveniles are " + key("older, stronger young fish")))),
        tip("Life helping life:", "in aquaponics the fish feed the plants and the plants clean the water; both fish and plants need clean water, oxygen and the right temperature.")))
    s.append(card(3, "Backyard poultry", "65, 66, 67",
        answers((("Does poultry farming need a lot of space?",
                  "no — it can be managed in " + key("small spaces like courtyards, verandas or simple sheds")),
                 ("What does the well-being of poultry depend on?",
                  key("suitable housing, balanced feed, clean drinking water and protection from predators")),
                 ("What is a coop, and what is a brooder?",
                  key("a coop is the shelter where chickens are kept safe") + "; a brooder is a " + key("special warm house for very young chicks")),
                 ("Why must wet bedding be removed?",
                  "damp litter can " + key("spread disease") + ", so it is cleared to keep the coop dry and healthy"))),
        tip("Small flock, big care:", "clean dry housing, good feed, clean water and a predator-proof coop keep backyard birds healthy and laying well.")))
    s.append(card(4, "Non-Timber Forest Produce", "67, 68",
        answers((("What is Non-Timber Forest Produce (NTFP)?",
                  key("forest products other than wood") + " — honey, medicinal plants, resins, gums, fruits, seeds and bamboo"),
                 ("What does sustainable harvesting mean here?",
                  "collecting " + key("without uprooting or harming the host trees") + ", so the forest keeps producing for the future"),
                 ("What is lac?",
                  "a " + key("natural resin made by a tiny insect") + " on trees like ber and kusum, used for varnish, dyes and polishes"),
                 ("Where are NTFPs processed?",
                  "collection happens in the forest, but " + key("drying, sorting and extraction") + " can be done in community spaces"))),
        tip("Wealth without felling trees:", "NTFPs give food, medicine and income from the forest; careful, partial harvesting keeps both the forest and the livelihood alive.")))
    s.append(card(5, "Match the vocation word", "61 to 68",
        match([("", "Mycelium"), ("", "Nitrogen cycle"), ("", "Brooder"), ("", "Lac")],
              [("", "Mushroom's root network"), ("", "Fish waste to plant food"), ("", "Warm house for chicks"), ("", "Resin from an insect")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Many ways to work with life:", "mushrooms, fish, poultry and forest produce are all living things — each needs clean conditions, the right care and ethical, sustainable handling.")))
    s.append(card(6, "Your own life-form vocation work", "61 to 68",
        own("Choosing one vocation and designing its space, sterilising substrate and raising mushrooms, building and running an aquaponics or "
            "fish-rearing system, setting up a coop and caring for chicks, or sustainably collecting and drying forest produce are all your own "
            "hands-on project work — do them and record your observations using the pages in your book. Always work under adult supervision and "
            "handle animals and tools gently and safely.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Shaping Materials (Work with Machines and Materials)
def ch5():
    s = []
    s.append(card(1, "From raw material to product", "74, 75",
        answers((("What does 'shaping materials' mean?",
                  "gathering " + key("raw materials and turning them into finished products") + " through different processes"),
                 ("Name some processes used to shape metal.",
                  key("smelting, forging, casting, moulding, machining, welding") + " and finishing"),
                 ("What is value addition?",
                  "each process " + key("increases the value of the material") + " — for example, cotton to fabric to garment"),
                 ("Give an example of a material with an unexpected property.",
                  key("obsidian, a natural glass from lava") + ", can make a blade far sharper than a steel scalpel"))),
        tip("Idea to creation:", "every object around us began as a raw material and was shaped, joined and finished — each step adding value and usefulness.")))
    s.append(card(2, "Choosing the right material", "78, 79",
        answers((("Why is choosing the right material important?",
                  "a material's " + key("characteristics decide what it suits") + " — steel for hot cooking pots, not plastic, which melts"),
                 ("Name some characteristics of materials.",
                  key("hardness, elasticity, thermal and electrical conductivity, ductility, corrosion resistance") + " and transparency"),
                 ("Why can one material be used in many ways?",
                  "by using its different properties — clay can be " + key("soft for craft or fired hard for pots and bricks")),
                 ("What are the three basic skills common to all this work?",
                  key("following safety protocols, taking measurements and making technical drawings")))),
        tip("Match the material to the job:", "a sturdy stool needs wood or metal, a shopping bag needs light flexible jute — knowing a material's properties is the key to good making.")))
    s.append(card(3, "Measuring accurately", "80, 82, 83",
        answers((("What is the least count of an instrument?",
                  "the " + key("smallest value it can measure accurately") + " — a metre scale 1 mm, vernier callipers 0.02 mm"),
                 ("Which tool measures the thickness of a small object?",
                  key("vernier callipers") + ", because its least count is very small"),
                 ("What is tolerance?",
                  "the " + key("amount of error allowed") + " in a measurement — low for joining pipes, higher for cutting cloth"),
                 ("What is safety signage?",
                  key("standard colours, symbols and text") + " that warn of hazards and show safety equipment and exits"))),
        tip("Measure twice, cut once:", "picking an instrument by its least count, and knowing how much error is acceptable, is what makes a product fit and work well.")))
    s.append(card(4, "Reading a technical drawing", "87, 88",
        answers((("What is a technical drawing?",
                  "a drawing with " + key("symbols, dimensions and a scale") + " that shows exactly how to make a product"),
                 ("Which views does a technical drawing usually show?",
                  "the " + key("top view, front view and side view") + " of the object"),
                 ("What does a scale of 1:10 mean?",
                  key("one unit on the drawing equals ten units in real life") + " — so a 20 cm bottle is drawn 2 cm tall"),
                 ("How does CAD software help?",
                  "it lets you draw " + key("quickly and accurately, make 2D and 3D views and fix mistakes without waste")))),
        tip("A plan on paper:", "reading and drawing to scale lets a maker see the real size and shape before cutting anything, so there are fewer mistakes.")))
    s.append(card(5, "Match the shaping word", "74 to 88",
        match([("", "Smelting"), ("", "Least count"), ("", "Tolerance"), ("", "Scale 1:10")],
              [("", "Melting ore into metal"), ("", "Smallest value measured"), ("", "Error allowed"), ("", "Drawing ten times smaller")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Common skills, many materials:", "the same core skills — safety, measurement and technical drawing — serve every material, from cloth and wood to metal and clay.")))
    s.append(card(6, "Your own shaping-materials work", "76 to 89",
        own("Finding products around you and their raw materials, choosing materials by their characteristics, practising safe measurement with the "
            "right instrument, reading and drawing technical drawings to scale, and exploring and mapping a vocation you can take up are all your own "
            "hands-on work — do them and record them using the pages in your book. Always follow safety protocols and work under supervision.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Construction (Work with Machines and Materials)
def ch6():
    s = []
    s.append(card(1, "The parts of a building", "93",
        answers((("Why does a building need a strong foundation?",
                  "to " + key("carry the load, avoid cracks and stay safe in earthquakes") + "; its depth depends on the load"),
                 ("What do beams and columns do?",
                  key("beams are horizontal and carry the load of the floor or roof") + "; " + key("columns are vertical and pass the weight to the foundation")),
                 ("What are rafters and trusses used for?",
                  "they " + key("make up the roof") + " and support its load while keeping out the weather"),
                 ("What are windows and doors in a wall?",
                  key("structural openings") + " that give entry, ventilation, natural light and a pleasing look"))),
        tip("Every part has a job:", "foundation, walls, beams, columns and roof each carry or enclose part of a building — together they make it strong and safe.")))
    s.append(card(2, "Mortar, concrete and curing", "99, 104, 105",
        answers((("What is the difference between mortar and concrete?",
                  key("mortar binds bricks and tiles together") + "; " + key("concrete forms and supports the structure") + ", like a foundation or ramp"),
                 ("What is RCC?",
                  key("concrete reinforced with steel bars") + ", used to support huge, heavy structures"),
                 ("What is curing, and why is it needed?",
                  "keeping the mortar " + key("wet for 14 to 28 days") + " so the chemical reaction finishes and the bond grows strong"),
                 ("What happens if curing is stopped too early?",
                  "the structure becomes " + key("weak and cracks may appear")))),
        tip("Strength takes time:", "mortar and concrete gain their strength slowly as they cure; keeping them wet with water or damp jute bags is what stops cracks.")))
    s.append(card(3, "Estimating and brick bonds", "101, 105",
        answers((("What is the standard size of a brick in India?",
                  key("190 by 90 by 90 mm") + "; with 10 mm of mortar it is taken as 200 by 100 by 100 mm for estimating"),
                 ("Why add about ten per cent extra when counting bricks?",
                  "to allow for " + key("bricks that break or must be cut") + " to size"),
                 ("What is a stretcher bond and a header bond?",
                  key("stretcher bond shows the brick's length") + " (thin walls); " + key("header bond shows its width") + " (thick or curved walls)"),
                 ("Which brick bond is among the strongest?",
                  "the " + key("English bond") + ", with alternate rows of stretchers and headers, used for load-bearing walls"))),
        tip("Count and lay with care:", "estimating the right number of bricks avoids waste, and choosing the right bond pattern makes the wall strong and stable.")))
    s.append(card(4, "Materials, tools and repair", "99, 101, 104",
        answers((("What is cement used for?",
                  "as a " + key("binding material to hold bricks, sand and stones together")),
                 ("What is a water level tube used for?",
                  "a water-filled transparent tube used to " + key("check that a surface is horizontal (level)")),
                 ("How do you make mortar for a minor repair?",
                  "mix " + key("one part cement with three parts sand") + ", add water to a smooth paste and apply with a trowel"),
                 ("What is done after applying mortar to a repair?",
                  key("press, level and smoothen it") + ", then keep it moist so it cures and sets hard"))),
        tip("Right tools, safe work:", "cement, sand, water and simple tools let you build and repair; a mask against dust and gloves keep the work safe.")))
    s.append(card(5, "Match the construction word", "93 to 105",
        match([("", "Beam"), ("", "Column"), ("", "Curing"), ("", "English bond")],
              [("", "Horizontal, carries the load"), ("", "Vertical, carries weight down"), ("", "Keeping mortar wet"), ("", "A very strong brick pattern")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("From plan to strong wall:", "knowing each part, material and bond, and curing the work well, is what turns a pile of bricks into a safe, lasting structure.")))
    s.append(card(6, "Your own construction work", "94 to 106",
        own("Visiting a construction site and questioning a mason or engineer, making a scaled drawing with elevation, side view and plan, estimating "
            "the bricks and preparing a bill of materials, mixing mortar and carrying out a small repair, and building a simple structure such as a "
            "tree guard, bench or flower bed are all your own hands-on work — do them and record them using the pages in your book. Always work under "
            "adult supervision and wear protective gear.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Apparel (Work with Machines and Materials)
def ch7():
    s = []
    s.append(card(1, "Planning an apparel", "115, 117",
        answers((("What is the first step in making apparel?",
                  "to " + key("visualise the design") + " — the shape, fabric, colour and accessories like buttons or zips"),
                 ("Why is accurate measurement important?",
                  "so the apparel is the " + key("right size and shape") + " and fits the wearer well"),
                 ("What are standard sizes used for?",
                  "making apparel " + key("in bulk") + ", when there is no single person to measure"),
                 ("What is upcycling?",
                  "giving " + key("new life to old clothes") + " by creatively redesigning them, like turning old jeans into a bag"))),
        tip("Design first, then cut:", "picturing the finished apparel and measuring carefully means the fabric is cut right the first time, with little waste.")))
    s.append(card(2, "Measuring and seam allowance", "117, 118",
        answers((("Which body measurements are taken for apparel?",
                  key("chest or bust, waist, hips, shoulder, sleeve and length")),
                 ("What should you keep in mind while measuring?",
                  "the person stands " + key("straight and relaxed") + ", wears thin clothing, and the tape is " + key("not too loose or too tight")),
                 ("What is seam allowance?",
                  "the " + key("extra fabric left for seams and finishing") + " when marking the cloth"),
                 ("What is the difference between bespoke and ready-made apparel?",
                  key("bespoke is custom-made for one person") + "; ready-made is made in standard sizes"))),
        tip("A little extra cloth:", "leaving seam allowance and measuring on a relaxed body is what lets the pieces be joined neatly into a well-fitting garment.")))
    s.append(card(3, "Tools and fabric", "121",
        answers((("Name some tools used for making apparel.",
                  key("tailoring tape, scissors, sewing machine, pins, needles, iron") + " and tailor's chalk"),
                 ("What is a thimble used for?",
                  "a small hard cap worn on the finger to " + key("protect it while pushing the needle") + " through cloth"),
                 ("What are fasteners in apparel?",
                  key("buttons and zips") + " that open and close the garment"),
                 ("How is fabric usually sold?",
                  "in " + key("rolls about 1 to 1.5 metres wide") + "; the length you buy depends on the width and your need"))),
        tip("The right tool for each step:", "measuring tape, scissors, pins, needle and machine each have a safe way to use them — handling sharp tools with care keeps the work injury-free.")))
    s.append(card(4, "Stitches for every job", "123",
        answers((("When is a running stitch used?",
                  "for " + key("temporary stitching and simple seams") + ", like joining layers of cloth"),
                 ("When is a backstitch used?",
                  "for " + key("strong seams and repairs") + ", such as stitching apron straps or a torn bag"),
                 ("What is a buttonhole stitch for?",
                  "making " + key("buttonholes and stopping the fabric edge from fraying")),
                 ("What is a hemming stitch for?",
                  key("finishing the hems") + " of garments, such as the bottom edge of an apron or skirt"))),
        tip("A stitch for each need:", "choosing the right stitch — temporary, strong, decorative or finishing — is what makes the apparel neat, firm and long-lasting.")))
    s.append(card(5, "Match the stitch to its use", "123",
        match([("", "Running stitch"), ("", "Backstitch"), ("", "Buttonhole stitch"), ("", "Hemming stitch")],
              [("", "Temporary, simple seams"), ("", "Strong seams and repairs"), ("", "Buttonholes, stops fraying"), ("", "Finishes a hem")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Hand skills matter:", "even with a machine, good hand stitching is needed; keeping stitches straight, even and firm is the heart of apparel making.")))
    s.append(card(6, "Your own apparel work", "114 to 125",
        own("Visiting a tailor, boutique or garment worker and questioning the expert, choosing and testing a fabric, taking body measurements and "
            "making a technical drawing, drafting a pattern with seam allowance, cutting the cloth, and stitching and finishing a product such as a "
            "cushion cover, apron or simple dress are all your own hands-on work — do them and record them using the pages in your book. Always use "
            "scissors, pins, needles and the sewing machine under supervision.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# Additional Vocations (Machines and Materials)
def ch8():
    s = []
    s.append(card(1, "Sheet metal work", "133, 134",
        answers((("What is sheet metal work?",
                  "shaping " + key("thin metal sheets like steel, aluminium and copper") + " into useful products"),
                 ("Name the main processes of sheet metal work.",
                  key("cutting, bending, forming, joining and finishing")),
                 ("What is 'forming', and what is a 'burr'?",
                  key("forming is shaping metal without cutting it") + "; a " + key("burr is the sharp unwanted edge left after cutting")),
                 ("What is a rivet and what is a gauge?",
                  key("a rivet is a fastener that joins metal sheets") + "; the " + key("gauge is the thickness of a sheet")))),
        tip("Mind the sharp edges:", "sheet metal is shaped by cutting, bending and joining; filing off burrs and wearing gloves and goggles keeps the work safe.")))
    s.append(card(2, "Plumbing and food processing", "134, 136",
        answers((("What is plumbing?",
                  "installing, maintaining and repairing " + key("pipes that carry water, gases, fluids or waste")),
                 ("What is a valve and a joint in plumbing?",
                  key("a valve controls the flow of water") + "; a " + key("joint is where two pipes connect")),
                 ("What is food processing?",
                  "turning " + key("raw food into safe, longer-lasting products") + " by cleaning, drying, cooking, fermenting and preserving"),
                 ("What does 'preservation' mean?",
                  "methods used to " + key("increase the shelf life of food")))),
        tip("Careful, clean work:", "plumbing keeps the water shut off and joints leak-free, while food processing depends on clean hands, tools and hygiene at every step.")))
    s.append(card(3, "Furniture making", "137, 138",
        answers((("What is furniture making?",
                  "designing and building useful objects like " + key("stools, tables, shelves and benches")),
                 ("What is joinery?",
                  "the " + key("methods used to join two or more parts") + " of furniture together"),
                 ("What is seasoned wood?",
                  "wood that has been " + key("dried to reduce its moisture") + ", so it is stable and does not warp"),
                 ("What is finishing in furniture making?",
                  "the " + key("final surface treatment") + " such as sanding, polishing or painting"))),
        tip("Measure, join, finish:", "good furniture needs seasoned wood, strong joints and a smooth finish — and a prototype first to check the design.")))
    s.append(card(4, "Pottery", "139, 140",
        answers((("What is pottery?",
                  "preparing clay, " + key("shaping it, drying, firing and finishing") + " it into useful or decorative items"),
                 ("What is wedging?",
                  key("kneading the clay to remove air bubbles") + " and make the moisture even"),
                 ("What is firing?",
                  key("heating the clay in a kiln or open fire") + " to make it hard and durable"),
                 ("What is slip?",
                  key("clay mixed with water") + ", used to join parts or decorate the surface"))),
        tip("From soft clay to hard pot:", "wedging removes air, shaping gives form, and firing turns soft clay into a strong, lasting object.")))
    s.append(card(5, "Match the vocation word", "133 to 140",
        match([("", "Burr"), ("", "Valve"), ("", "Seasoned wood"), ("", "Wedging")],
              [("", "Sharp edge after cutting"), ("", "Controls water flow"), ("", "Dried, stable wood"), ("", "Kneading clay, removes air")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Many trades, shared care:", "metal, pipes, food, wood and clay each have their own words and tools, but all need measurement, the right method and safe handling.")))
    s.append(card(6, "Your own machines-and-materials vocation work", "133 to 140",
        own("Choosing one vocation and making a cardboard prototype, then shaping a sheet-metal item, fixing a simple plumbing task, processing and "
            "packing a food product, building a small piece of furniture, or making a clay item and firing it are all your own hands-on project work — "
            "do them and record them using the pages in your book. Always work under adult supervision and wear the right safety gear.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# Personal and Lifestyle Services (Work in Human Services)
def ch9():
    s = []
    s.append(card(1, "The spirit of service", "146, 148",
        answers((("What makes human services special?",
                  "they are " + key("deeply personal and aim at the well-being of self and others")),
                 ("What is service orientation?",
                  key("valuing people's needs, acting with care") + " and finding satisfaction in serving others"),
                 ("What are the four qualities of a service orientation?",
                  key("keeping the user at the centre, fair and ethical decisions, contribution to society") + " and organisation and teamwork"),
                 ("Which Indian ideas connect to service?",
                  key("seva (selfless service) and sahabhagita (working together)")))),
        tip("Serving strengthens all:", "when we meet others' needs with care and fairness, we serve them well and strengthen our community at the same time.")))
    s.append(card(2, "Fair and user-centred", "148, 150",
        answers((("What does 'being centred on the user' mean?",
                  "always asking " + key("who am I serving and what do they really need") + " before starting"),
                 ("What is fair and ethical decision-making?",
                  "choosing actions that are " + key("fair, safe, trustworthy and inclusive") + " for everyone, like serving people by their turn"),
                 ("How is a person's dignity and privacy respected?",
                  "by " + key("treating everyone with respect") + " and, for example, closing the door while a patient is treated"),
                 ("What is confidentiality in service?",
                  key("not sharing anyone's data or photos") + " without telling them how it will be used and taking their permission"))),
        tip("Fair for everyone:", "a queue, a token system and keeping data private all make sure every person is treated fairly and with dignity.")))
    s.append(card(3, "Teamwork and the service space", "152, 154",
        answers((("Why is teamwork important in a service?",
                  "many services run on a " + key("chain of service") + ", where one person's work affects the next, like a waiter and the kitchen"),
                 ("What does 'organisation' involve?",
                  key("planning, keeping tools ready, scheduling and assigning responsibility") + " so the same quality is given each time"),
                 ("What makes a good physical environment?",
                  "a space that is " + key("clean, well-organised, ventilated and safe") + ", with basic amenities and a first-aid kit"),
                 ("What is the social environment of a service?",
                  "the " + key("warm, respectful way the service user is treated") + " — a cold response drives people away"))),
        tip("How and where matter:", "good service needs both a clean, ready space and a warm, respectful welcome — people remember how they were treated.")))
    s.append(card(4, "Consent and quality", "158, 160",
        answers((("Why is consent important?",
                  "it respects a person's " + key("right to control what happens to their body and data")),
                 ("Can consent be withdrawn?",
                  "yes — consent " + key("can be withdrawn at any point")),
                 ("What does a service go through before, during and after?",
                  key("input (before), process (during) and output (after)") + " — each with its own quality checks"),
                 ("Name two things to do while delivering a service.",
                  key("let the other person finish speaking") + " and " + key("follow a set schedule and fixed rules") + " so it is fair for all"))),
        tip("Ask, then serve:", "taking informed consent and checking quality at every stage builds the trust that good human services depend on.")))
    s.append(card(5, "Match the service idea", "146 to 160",
        match([("", "Service orientation"), ("", "Chain of service"), ("", "Consent"), ("", "Social environment")],
              [("", "Caring for people's needs"), ("", "One role affects the next"), ("", "Permission that can be withdrawn"), ("", "Warm, respectful treatment")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("People at the centre:", "every idea here keeps the person being served at the centre — their needs, dignity, consent and comfort guide the work.")))
    s.append(card(6, "Your own human-service work", "146 to 160",
        own("Observing services around you and how they add value, developing a service orientation, planning fair and user-centred service with your "
            "team, creating a clean and welcoming service environment, preparing a consent form, and choosing and mapping a vocation you can take up "
            "are all your own hands-on work — do them and record them using the pages in your book. Always work with your team under your teacher's "
            "guidance and respect everyone's privacy.")))
    return s


# ---------------------------------------------------------------- Chapter 10 --
# Healthcare (Work in Human Services)
def ch10():
    s = []
    s.append(card(1, "Healthcare for the community", "163, 164, 165",
        answers((("What is the purpose of a health camp?",
                  "to " + key("check general health, support vaccination and spread awareness") + " of preventive healthcare"),
                 ("Who are ASHA and ANM workers?",
                  key("ASHA are community health volunteers, usually women from the village") + "; " + key("ANMs focus on maternal and child health and immunisation")),
                 ("What is the one thing students must NOT do?",
                  key("diagnose illness or give medicines or treatment") + " — their role is only support, awareness and safe measurement"),
                 ("Which ancient Indian text described healthy living?",
                  "the " + key("Charaka-Samhita") + ", on disease prevention, diet, routine and the balance of mind and body"))),
        tip("Support, not treatment:", "a student health service is about awareness and safe measurement; any health concern is always passed to a teacher or a trained practitioner.")))
    s.append(card(2, "Measuring health safely", "169, 172, 173",
        answers((("What does a thermometer measure, and what is normal?",
                  key("body temperature") + "; normal is about " + key("97 to 99 degrees Fahrenheit") + ", and above 99 is a fever"),
                 ("What does a pulse oximeter measure?",
                  key("oxygen saturation (SpO2)") + "; normal is 98 to 100 per cent, and below 94 per cent needs urgent attention"),
                 ("What does a sphygmomanometer measure?",
                  key("blood pressure") + "; a normal reading is less than 120 by 80 mmHg"),
                 ("What is a glucometer used for here?",
                  "to " + key("show the blood sugar level") + " — used for demonstration only, never to diagnose"))),
        tip("Read, record, report:", "students may learn to measure vital signs under supervision, but if any reading looks abnormal they call a teacher or practitioner at once.")))
    s.append(card(3, "Home remedies and healthy work", "173, 174, 175",
        answers((("What are home remedies, and what do they NOT replace?",
                  "simple natural preparations for minor complaints — they " + key("do not replace a doctor")),
                 ("Give an example of a home remedy and its use.",
                  key("turmeric milk for immunity") + ", tulasi-ginger tea as a herbal drink, or aloe vera gel for dry skin"),
                 ("What is an occupational hazard? Give an example.",
                  "a " + key("health risk from one's work") + " — like eye strain for computer users or back pain from sitting long"),
                 ("What is the 20-20-20 rule for screen users?",
                  "every 20 minutes, " + key("look about 20 metres away for 20 seconds") + " to rest the eyes"))),
        tip("Prevention is care:", "sharing safe home remedies, good posture, stretches and breathing routines helps people stay healthy and avoid strain from their work.")))
    s.append(card(4, "Safety, consent and first aid", "170, 171, 177",
        answers((("What is the first rule of hand hygiene?",
                  key("wash hands with soap or use a 70 per cent alcohol sanitiser") + " before and after handling any tool"),
                 ("Why is a consent form taken at a health camp?",
                  "to " + key("explain the service, agree on safety") + " and take permission for health data and photographs"),
                 ("What must you remember about first aid?",
                  "it is " + key("only the first response") + " — always call an adult first and never give medicines"),
                 ("Name a health or well-being app students can explore.",
                  key("e-Sanjeevani for doctor consultation, CoWIN for vaccination") + " or MANODARPAN for mental well-being"))),
        tip("Clean, kind and careful:", "hand hygiene, consent, correct waste disposal and knowing the limits of first aid keep both the helpers and the visitors safe.")))
    s.append(card(5, "Match the tool to what it measures", "169, 172, 173",
        match([("", "Thermometer"), ("", "Pulse oximeter"), ("", "Sphygmomanometer"), ("", "Glucometer")],
              [("", "Body temperature"), ("", "Oxygen saturation"), ("", "Blood pressure"), ("", "Blood sugar level")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Know your instruments:", "each health tool reads one vital sign; using it correctly and only for awareness is what makes a student health service safe and useful.")))
    s.append(card(6, "Your own healthcare service work", "164 to 183",
        own("Surveying what health service is needed, visiting a clinic, PHC or ASHA worker and questioning the expert, learning to measure vital signs "
            "under supervision, collecting home remedies and demonstrating them, mapping occupational hazards and preventive exercises, preparing a "
            "consent form and promotional posters, and running and cleaning up the health camp are all your own hands-on work — do them and record them "
            "using the pages in your book. A teacher, nurse or practitioner must be present, and you must never diagnose or give medicines.")))
    return s


# ---------------------------------------------------------------- Chapter 11 --
# Tourism (Work in Human Services)
def ch11():
    s = []
    s.append(card(1, "Welcoming the traveller", "186, 187",
        answers((("Why does India offer so much to tourists?",
                  "every few kilometres the " + key("land, language, food and stories change") + ", so each place has something unique"),
                 ("Which Indian idea guides how we treat guests?",
                  key("Atithi Devo Bhava") + " — the guest is treated as equal to a god"),
                 ("Name some kinds of travel experience.",
                  key("homestays, cultural heritage tours, walking trails, nature trips") + " and spiritual and wellness journeys"),
                 ("What is responsible tourism?",
                  key("leaving no waste, keeping noise low and protecting the habitat")))),
        tip("Behind every journey:", "guides, drivers, artisans and hosts make travel possible; welcoming guests warmly and protecting the place is the way ahead for tourism.")))
    s.append(card(2, "Planning a tourism service", "188, 189, 190",
        answers((("Who can you learn from on a tourism site visit?",
                  "a " + key("tourist guide, travel agent, homestay or hotel staff member, museum attendant") + " or local artisan"),
                 ("What goes into a tourism process chart?",
                  key("gathering information, making a route map, preparing materials, promoting, delivering") + " and taking feedback"),
                 ("Why must you plan for accessibility?",
                  "so " + key("persons with disabilities can take part fully") + " — checking for ramps and accessible toilets and easy paths"),
                 ("What tools help on a tour?",
                  "a " + key("tablet or smartphone, a map or GPS, and a speaker") + " to guide and address the group"))),
        tip("Plan the whole journey:", "a clear route map, the right tools and arrangements for every visitor, including those with disabilities, make a tour smooth and welcoming.")))
    s.append(card(3, "Maps and promotion", "195, 197",
        answers((("What does a tourism map show?",
                  key("places of interest, useful facilities and safe routes") + " — drawn with clear symbols, colours and labels"),
                 ("What facilities should a tourism map mark?",
                  key("washrooms, drinking water, parking, bus stops and eateries")),
                 ("What information does a visitor brochure carry?",
                  key("toilets and water points, first aid, emergency numbers") + " and nearby hotels, and it must be verified and authentic"),
                 ("In what forms can a brochure be made?",
                  key("handmade, printed or as audio-visual content") + ", so tourists can choose what suits them"))),
        tip("Help people find their way:", "a clear map and an honest brochure let visitors move safely and comfortably and enjoy a place without getting lost.")))
    s.append(card(4, "Serving tourists well", "186 to 197",
        answers((("What is the heart of a tourism service?",
                  key("welcoming and guiding visitors") + " so they feel comfortable, safe and respected"),
                 ("Why keep emergency numbers ready?",
                  "so help from " + key("police, ambulance or fire services") + " can be reached quickly if needed"),
                 ("Why collect feedback after a tour?",
                  "to learn " + key("what went well and what to improve") + " next time"),
                 ("What should you do about waste on a tour?",
                  key("carry bins, collect dry and wet waste") + " and dispose of it responsibly, keeping the site clean"))),
        tip("A safe, happy visit:", "clear guidance, ready help, clean surroundings and honest feedback together make a tour that visitors remember fondly.")))
    s.append(card(5, "Match the tourism idea", "186 to 197",
        match([("", "Atithi Devo Bhava"), ("", "Responsible tourism"), ("", "Tourism map"), ("", "Brochure")],
              [("", "Guest treated as a god"), ("", "No waste, protect habitat"), ("", "Shows sites and facilities"), ("", "Verified visitor information")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Share your place with pride:", "welcoming guests, protecting the place and giving them clear, honest information are what make local tourism a true service.")))
    s.append(card(6, "Your own tourism work", "186 to 198",
        own("Choosing a site of interest in your locality and visiting a guide, travel agent or homestay host to question them, gathering information "
            "and making a route map and tourism map, preparing a brochure and a narration script, planning for accessibility and safety, guiding a "
            "walk, and collecting feedback are all your own hands-on project work — do them and record them using the pages in your book. Always work "
            "with your group under your teacher's guidance and take permission before photographing people.")))
    return s


# ---------------------------------------------------------------- Chapter 12 --
# Additional Vocations (Human Services)
def ch12():
    s = []
    s.append(card(1, "Hospitality", "207, 208",
        answers((("What does work in hospitality involve?",
                  key("welcoming, guiding and caring for visitors") + " so they feel comfortable, respected and safe"),
                 ("What is the 'guest experience'?",
                  key("how comfortable and supported a guest feels") + " during the visit"),
                 ("What is etiquette?",
                  key("polite behaviour that shows respect") + " — greeting, tone, posture and listening"),
                 ("Name some roles in a hospitality team.",
                  key("greeters, guides, water servers, queue managers") + " and a cleanliness team"))),
        tip("Make everyone welcome:", "good hospitality means clean spaces, clear guidance and respectful care — especially for children, elders and persons with disabilities.")))
    s.append(card(2, "Event management", "209, 210",
        answers((("What is event management?",
                  key("planning, organising and managing events") + " that bring people together for a purpose"),
                 ("What is 'ambience'?",
                  "the " + key("overall mood of an event") + ", created through decor, lighting, music and arrangement"),
                 ("What is 'programme flow'?",
                  "the " + key("sequence in which activities take place") + " during an event"),
                 ("What is 'logistics'?",
                  key("planning and managing materials, equipment, people and time")))),
        tip("A plan that flows:", "a good event is planned to the last detail — ambience, programme flow and logistics all kept ready so the day runs smoothly and safely.")))
    s.append(card(3, "Data-based services", "210, 211",
        answers((("What are data-based services?",
                  key("collecting, organising, analysing and using information") + " to support decisions for people and communities"),
                 ("What is a survey?",
                  "a way of " + key("collecting information from people using questions")),
                 ("What is an 'insight'?",
                  key("a meaningful understanding drawn from data") + " that helps decision-making"),
                 ("What must you do before collecting someone's data?",
                  key("take their consent and protect their privacy") + " — never share personal details or OTPs"))),
        tip("Data used responsibly:", "collected carefully and with consent, data helps schools and communities understand problems and plan improvements.")))
    s.append(card(4, "Interior design and public information", "211, 213, 214",
        answers((("What is interior design?",
                  "planning indoor spaces so they are " + key("comfortable, functional, safe and pleasing")),
                 ("What do 'layout' and 'theme' mean?",
                  key("layout is the arrangement of furniture and elements") + "; theme is the " + key("overall style of the space")),
                 ("What is a public information service?",
                  "helping citizens " + key("get information, fill forms and track requests") + ", especially for online services"),
                 ("What is e-Governance?",
                  "using " + key("digital technology to provide government services") + " and information"))),
        tip("Serving everyday needs:", "whether arranging a room or helping someone fill a form, these services use care, honesty and respect to make daily life easier.")))
    s.append(card(5, "Match the service word", "207 to 214",
        match([("", "Etiquette"), ("", "Ambience"), ("", "Survey"), ("", "Grievance")],
              [("", "Polite, respectful behaviour"), ("", "Overall mood of an event"), ("", "Collecting answers to questions"), ("", "A complaint for action")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Human services, many forms:", "hospitality, events, data, design and public information all serve people — each with its own words, but all built on care and trust.")))
    s.append(card(6, "Your own human-service vocation work", "207 to 214",
        own("Choosing one vocation and planning the service and roles, then welcoming and guiding guests at an event, organising a small event, "
            "running a survey and presenting the data with consent and privacy, redesigning an indoor space, or helping people access a government "
            "service are all your own hands-on project work — do them and record them using the pages in your book. Always work with your team under "
            "your teacher's guidance and protect everyone's personal information.")))
    return s


_UNIT_LIFE = "Kaushal Vikas &middot; Work with Life Forms"
_UNIT_MACH = "Kaushal Vikas &middot; Work with Machines and Materials"
_UNIT_HUMAN = "Kaushal Vikas &middot; Work in Human Services"

CHAPTERS = [
    dict(number=1, file="01 - Introduction to Agricultural Practices.pdf",
         title="Introduction to Agricultural Practices", unit=_UNIT_LIFE, build=ch1),
    dict(number=2, file="02 - Rooftop Gardening.pdf",
         title="Rooftop Gardening", unit=_UNIT_LIFE, build=ch2),
    dict(number=3, file="03 - Precision Farming.pdf",
         title="Precision Farming", unit=_UNIT_LIFE, build=ch3),
    dict(number=4, file="04 - Additional Vocations (Life Forms).pdf",
         title="Additional Vocations (Life Forms)", unit=_UNIT_LIFE, build=ch4),
    dict(number=5, file="05 - Shaping Materials.pdf",
         title="Shaping Materials", unit=_UNIT_MACH, build=ch5),
    dict(number=6, file="06 - Construction.pdf",
         title="Construction", unit=_UNIT_MACH, build=ch6),
    dict(number=7, file="07 - Apparel.pdf",
         title="Apparel", unit=_UNIT_MACH, build=ch7),
    dict(number=8, file="08 - Additional Vocations (Machines and Materials).pdf",
         title="Additional Vocations (Machines and Materials)", unit=_UNIT_MACH, build=ch8),
    dict(number=9, file="09 - Personal and Lifestyle Services.pdf",
         title="Personal and Lifestyle Services", unit=_UNIT_HUMAN, build=ch9),
    dict(number=10, file="10 - Healthcare.pdf",
         title="Healthcare", unit=_UNIT_HUMAN, build=ch10),
    dict(number=11, file="11 - Tourism.pdf",
         title="Tourism", unit=_UNIT_HUMAN, build=ch11),
    dict(number=12, file="12 - Additional Vocations (Human Services).pdf",
         title="Additional Vocations (Human Services)", unit=_UNIT_HUMAN, build=ch12),
]

# A convenience alias: the full set of worked solution chapters for this book.
SOLUTIONS = CHAPTERS
