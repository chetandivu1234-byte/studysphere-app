# -*- coding: utf-8 -*-
"""Class 8 Vocational Education — "Kaushal Bodh" (English): illustrated
solution cards.

Kaushal Bodh is a PROJECT / activity book. The learner actually does the
projects — builds a hydroponic unit, cares for farm animals, makes wood and
bamboo products, builds a home-automation circuit, carries out a water audit,
creates an advertisement, and plans the Kaushal Mela. So every "visit",
"build", "measure", "survey", "design", "interview" and "fill the table" task is
the child's own hands-on work and is marked own(...); no specific answer is
invented for them.

Where the book STATES facts — what hydroponics is and its methods, livestock
needs and animal husbandry, wood and bamboo, joints and carpentry tools,
automation and its components and the input-process-output cycle, the water
audit and primary/secondary data, and the elements of an advertisement — the
cards give those facts, read from the official NCERT chapter PDFs (hekb101 to
hekb107, Reprint 2026-27).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Project 1: Hydroponics — Growing Plants without Soil (Work with Life Forms)
def ch1():
    s = []
    s.append(card(1, "What is hydroponics?", "4, 5",
        answers((("What is hydroponics?",
                  "a method of growing plants in a " + key("nutrient-rich water solution instead of soil")),
                 ("Where do the Greek words 'hydro' and 'ponos' come from?",
                  key("'hydro' means water") + " and " + key("'ponos' means labour or toil")),
                 ("Why is hydroponics called a 'precision farming technique'?",
                  "the farmer can give plants the " + key("exact amount of nutrients") + " they need through the water"),
                 ("What is 'urban farming'?",
                  "growing crops " + key("in cities") + ", which hydroponics makes possible in small spaces"))),
        tip("Food without soil:", "hydroponics lets plants get food straight from the water, so crops can be grown in less space, even stacked up vertically in a polyhouse.")))
    s.append(card(2, "Growing plants without soil", "8, 9",
        answers((("What do plants need to grow?",
                  key("air, temperature, humidity, carbon dioxide, nutrients, soil and water")),
                 ("How are nutrients given in hydroponics instead of soil?",
                  key("minerals are added to the water") + " in the right quantity and absorbed by the roots"),
                 ("What holds the plant up when there is no soil?",
                  "plants rest on " + key("floating sheets or net pots") + " above the water"),
                 ("What is a growth media? Name some.",
                  "a material used " + key("in place of soil") + " — e.g., " + key("cocopeat, coco coir, gravel, sand, pebbles, rockwool") + " and vermicompost"))),
        tip("Same needs, new way:", "a hydroponic unit must still meet every need a plant has — water, light, nutrients and support — only without ordinary soil.")))
    s.append(card(3, "The three hydroponic systems", "16, 19, 22",
        answers((("What is the Wick method?",
                  "a simple system made from a " + key("PET bottle") + " where water rises to the roots through a " + key("cotton wick")),
                 ("What is capillary action?",
                  "the way liquid " + key("moves up through a narrow space") + ", like the fibres of a wick, without any outside force"),
                 ("What is Deep Water Culture (DWC)?",
                  "plant roots are " + key("suspended in water") + "; a float (styrofoam) holds the plants and an " + key("aerator") + " adds oxygen"),
                 ("What is the Nutrient Film Technique (NFT)?",
                  "plants stand in a " + key("thin flowing film of water") + " in pipes, so it needs no air pump and uses vertical space"))),
        tip("Pick by space and effort:", "the wick method is the easiest, DWC suits standing water with an aerator, and NFT saves water and goes vertical.")))
    s.append(card(4, "Compost tea and water pH", "25, 27",
        answers((("What is compost tea?",
                  key("liquid compost") + " — made by brewing good compost in water so roots can absorb nutrients faster"),
                 ("Why is jaggery or sugar added to compost tea?",
                  "it acts as " + key("food for the microbes") + " in the compost"),
                 ("What is pH, and what is the best range for plants?",
                  "pH is the " + key("acidity or basicity of water") + "; nutrients move best when the pH is " + key("6.0 to 7.0")),
                 ("How do you lower the pH if the water is alkaline?",
                  "add a weak acid like " + key("vinegar (acetic acid) or citric acid")))),
        tip("Mind the water:", "healthy hydroponics depends on good water — the right pH and enough dissolved oxygen keep roots white and plants growing well.")))
    s.append(card(5, "Match the method to its idea", "16, 19, 22",
        match([("", "Wick method"), ("", "DWC"), ("", "NFT"), ("", "Compost tea")],
              [("", "Water rises through a wick"), ("", "Roots hang in aerated water"), ("", "Thin film flows in pipes"), ("", "Liquid compost for nutrients")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Many ways, one goal:", "each system gives roots water, oxygen and nutrients in a different way — all of them grow plants without ordinary soil.")))
    s.append(card(6, "Your own hydroponics work", "10 to 28",
        own("Visiting a hydroponic farm or KVK and questioning the expert, growing microgreens, building the wick, DWC and NFT "
            "systems from waste bottles and pipes, making compost tea, testing and adjusting the water pH, and filling Tables 1.1 "
            "to 1.11 with your own readings are all your own hands-on work — do them and record them from your own unit using the "
            "pages in your book. Always work under your teacher's supervision when using sharp tools, drills and electric pumps.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Project 2: Feeding and Caring for Farm Animals (Work with Life Forms)
def ch2():
    s = []
    s.append(card(1, "Livestock and animal husbandry", "32, 33",
        answers((("What is livestock?",
                  "the " + key("domestic animals kept on a farm") + " — a large part of a farmer's wealth"),
                 ("What is animal husbandry?",
                  "the " + key("management and care of livestock")),
                 ("Name some animals reared by farmers.",
                  key("cattle, buffaloes, bulls, sheep, goats, yaks, mithun, pigs, camels") + " and poultry birds"),
                 ("What do ethical farming practices mean?",
                  "treating animals " + key("with respect") + " and giving them good housing, feed, water and timely medical care"))),
        tip("Partners, not just property:", "animals respond to love and care and become part of the family, so looking after them well is a key part of a farmer's work.")))
    s.append(card(2, "What livestock need", "34, 35, 38",
        answers((("What four things do livestock need to stay healthy?",
                  key("proper housing, feed (clean water and fodder), healthcare") + " and a safe environment"),
                 ("In which two things does India rank first in the world?",
                  "its " + key("cow and goat population") + "; India is also the largest producer of milk"),
                 ("How many registered native cow breeds does India have?",
                  key("43 registered native breeds")),
                 ("Why is a breed chosen for a particular job?",
                  "different breeds suit different work — e.g., " + key("Siri cattle have strong legs for the mountains") + " and are used as draught animals"))),
        tip("Good care, good yield:", "clean shelter, nutritious feed, clean water and regular vaccination keep livestock healthy and productive.")))
    s.append(card(3, "Checking an animal's health", "43, 44",
        answers((("What does a healthy animal's eyes and skin look like?",
                  "eyes " + key("bright, moist and clean") + "; skin " + key("glossy, clean and free of parasites")),
                 ("How do you measure an animal's respiration rate?",
                  "count the " + key("rises or falls of the flank") + " (not both) in one minute with a stopwatch"),
                 ("What is the normal respiration rate of cattle and of goats?",
                  "cattle about " + key("25 to 50 breaths per minute") + "; goats about " + key("12 to 25 per minute")),
                 ("How often is the Foot and Mouth Disease (FMD) vaccine given?",
                  key("every six months")))),
        tip("Watch and record:", "animals cannot tell us how they feel, so a good owner regularly checks their eyes, skin, breathing and temperature and keeps a record.")))
    s.append(card(4, "Feeding, fodder and silage", "40, 47, 49",
        answers((("What is green fodder and dry fodder? Give examples.",
                  key("green fodder") + " — maize, Napier, berseem, lucerne; " + key("dry fodder") + " — jowar, bajra, wheat and paddy straw"),
                 ("What is Dry Matter (DM)?",
                  "the " + key("non-water part of feed") + "; an adult animal needs DM equal to about " + key("2 to 3 per cent of its body weight") + " each day"),
                 ("What is silage?",
                  key("preserved green fodder") + ", kept without losing its food value by fermentation without air"),
                 ("How is silage made?",
                  key("chop green fodder, pack it tightly into an airtight bag") + " to remove air, and seal it for 2–3 weeks"))),
        tip("A pickle for animals:", "silage is like a pickle of green fodder — airless fermentation turns its sugar into acid, which keeps it fresh for the lean season.")))
    s.append(card(5, "Match the care to the animal's need", "35, 44, 49",
        match([("", "Vaccination"), ("", "Fodder and water"), ("", "Clean shelter"), ("", "Silage")],
              [("", "Protects from disease"), ("", "Gives food and nutrition"), ("", "Safe housing"), ("", "Stores green fodder")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("All of it together:", "housing, feed, water and healthcare are not separate tasks — together they keep a farm animal healthy and happy.")))
    s.append(card(6, "Your own farm-animal work", "35 to 56",
        own("Visiting a farm, gaushala or veterinary clinic and questioning the expert, recording an animal's health parameters, "
            "estimating its weight from body measurements, preparing a feeding chart, making silage and treated dry fodder, offering "
            "the feed and noting the response, and preparing home remedies and a first-aid box are all your own hands-on work — do "
            "them and record them, with your group, using the pages in your book. Always work beside a teacher, farmer or vet, and "
            "never stand behind a large animal.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Project 3: Working with Wood and Bamboo (Work with Machines and Materials)
def ch3():
    s = []
    s.append(card(1, "Wood and bamboo", "63, 64",
        answers((("Why is wood called a renewable resource?",
                  "because " + key("new trees can be planted") + " to replace the ones that are cut"),
                 ("Why must wood still be used carefully?",
                  "its use is not sustainable if we " + key("cut more than we replant") + "; in some places whole forests can disappear"),
                 ("What is bamboo?",
                  "a " + key("perennial grass that grows back when cut") + ", grown mostly in north-eastern India"),
                 ("What is engineered wood? Name two kinds.",
                  "a substitute made from recycled wood and sawdust — e.g., " + key("plywood and Medium Density Fibreboard (MDF)")))),
        tip("Use it wisely:", "wood and bamboo keep rooms cool in summer and warm in winter; using bamboo and the wood of trees that have finished their life is the sustainable way.")))
    s.append(card(2, "Hard wood and soft wood", "65, 66",
        answers((("What is hardwood used for? Give examples.",
                  "for construction — e.g., " + key("babool and mango") + " for houses, bridges and frames; teak for ships and outdoor furniture"),
                 ("What is softwood used for? Give examples.",
                  "for lightweight furniture, shelves and boxes — e.g., " + key("pine and deodar")),
                 ("Which type is easier for a beginner to work with?",
                  key("softwood") + " — it is easier to cut, shape and finish than hardwood"),
                 ("What is the fingernail test?",
                  "press and pull your thumbnail along the wood — " + key("a scratch means softwood, no scratch means hardwood")))),
        tip("Match wood to the job:", "the kind of tree decides the wood — hard woods are strong for building, soft woods are easy to shape for your first projects.")))
    s.append(card(3, "Joining the parts", "68, 69",
        answers((("What is a butt joint?",
                  key("straight edges joined at the corners") + " — used for simple frames and small tables"),
                 ("What is a mitre joint?",
                  "two pieces meeting at a " + key("45-degree angle") + ", as in a picture frame"),
                 ("What is the strongest joint named here?",
                  "the " + key("mortise and tenon joint") + " — a tenon fits into a matching slot (mortise) for doors and heavy furniture"),
                 ("What are fasteners, and how are they fixed?",
                  key("nails, screws, nuts and bolts") + "; nails go in with a hammer and screws with a screwdriver"))),
        tip("Strong where it counts:", "hinges let doors and lids move, while mortise-and-tenon or nuts and bolts give the strength heavy objects need.")))
    s.append(card(4, "Tools, prototype and finishing", "64, 70, 75",
        answers((("Name some tools used for woodworking.",
                  key("tri-square, hand saw, wood file, plane, claw hammer, measuring tape, bench vice, clamps, hand drill") + " and cutter"),
                 ("What is a prototype?",
                  "the " + key("first model of the product") + ", made from cardboard or waste softwood to check the design cheaply"),
                 ("Name the basic skills for working with wood.",
                  key("sketching, measuring and marking, cutting (sawing), sanding") + " and finishing"),
                 ("What is varnish and why is it used?",
                  "a solution of " + key("resins, oil and solvents") + " applied to protect the surface and make it scratch-resistant and attractive"))),
        tip("Plan, then build:", "sketching and making a prototype first means fewer mistakes and less wasted wood when you build the real object.")))
    s.append(card(5, "Match the joint to its idea", "68",
        match([("", "Butt joint"), ("", "Lap joint"), ("", "Mitre joint"), ("", "Mortise & tenon")],
              [("", "Edges meet at corners"), ("", "Pieces overlap"), ("", "Meet at 45 degrees"), ("", "Tenon fits into a slot")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Different joints, different strength:", "the joint you choose decides how strong the object will be — simple joints for frames, strong joints for furniture that carries weight.")))
    s.append(card(6, "Your own wood and bamboo work", "66 to 81",
        own("Visiting a carpenter's or bamboo workshop and questioning the expert, examining a wooden object and its joints, making a "
            "prototype from cardboard, building a product like a coaster or phone stand from softwood or bamboo, costing it, and doing "
            "basic repairs around the school are all your own hands-on work — do them and record them using the pages in your book. "
            "Always work under adult supervision and wear a mask and safety goggles against wood dust.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Project 4: Home Automation (Work with Machines and Materials)
def ch4():
    s = []
    s.append(card(1, "What is automation?", "84, 85",
        answers((("What is automation?",
                  "using technology to " + key("control everyday devices automatically") + ", with sensors, controllers and simple programmes"),
                 ("How does an automatic classroom light save energy?",
                  "a " + key("motion sensor") + " turns the lights off when no movement is detected"),
                 ("How is automation already found in nature?",
                  "the " + key("heart beats, lungs breathe and the stomach digests") + " on their own, and the water cycle runs by itself"),
                 ("What does a thermostat do?",
                  "it " + key("automatically adjusts the heating or cooling") + " to keep a room's temperature steady"))),
        tip("Nature did it first:", "just as the body senses and reacts without our thinking, an automation system uses sensors and controllers to act on its own.")))
    s.append(card(2, "Parts of an automation system", "86, 87",
        answers((("What is a breadboard used for?",
                  "to " + key("connect components without soldering") + ", so a circuit can be tested and changed easily"),
                 ("What is a microcontroller? Name two for beginners.",
                  "a tiny computer that is the " + key("brain of the circuit") + " — e.g., " + key("Arduino Uno and Raspberry Pi")),
                 ("What is an LED, and which leg is positive?",
                  "a component that " + key("lights up when current flows") + "; the " + key("longer leg is positive") + " (anode)"),
                 ("What does an adapter do?",
                  "it " + key("converts high-voltage AC from the socket into low-voltage DC") + " that electronics can safely use"))),
        tip("Build safely:", "home appliances use 230 V AC, but these circuits run on DC — a beginner should only use DC batteries and never connect to the AC mains.")))
    s.append(card(3, "Sensors and the automation cycle", "88, 95, 96",
        answers((("What does a motion detection sensor sense?",
                  "the " + key("infrared heat") + " of a moving person or animal, and sends a signal when it changes"),
                 ("Name the three steps of the automation cycle.",
                  key("input (sensing), processing (decision) and output (action)")),
                 ("Give the cycle for a motion-controlled light.",
                  "the sensor " + key("detects movement (input)") + ", the microcontroller " + key("decides (process)") + ", the light " + key("turns on (output)")),
                 ("What is a 'programme'?",
                  "the " + key("set of instructions") + " given to a microcontroller to get the response you want"))),
        tip("Sense, decide, act:", "every automation follows the same loop — a sensor senses, the microcontroller decides, and an output device carries out the action.")))
    s.append(card(4, "The brain and the breadboard", "96, 97",
        answers((("Why is the microcontroller called the brain of the circuit?",
                  "it " + key("processes the sensor's information and tells the output devices to act")),
                 ("Name some output devices.",
                  key("LEDs, buzzers, DC motors, servo motors, relays, LCD") + " and speakers"),
                 ("Why is a breadboard good for prototyping?",
                  "parts can be " + key("rearranged without soldering") + ", so the circuit is quick to test"),
                 ("What must you do once the circuit works?",
                  key("solder the components") + " to make the circuit permanent"))),
        tip("Test first, then fix:", "a breadboard lets you try a circuit and correct mistakes; once it works, soldering makes it last.")))
    s.append(card(5, "Match the part to its job", "86, 87, 88",
        match([("", "Microcontroller"), ("", "Motion sensor"), ("", "Buzzer"), ("", "Breadboard")],
              [("", "Brain that decides"), ("", "Senses movement"), ("", "Makes a sound"), ("", "Test circuit, no soldering")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Each has a role:", "input parts sense, the microcontroller decides, and output parts act — knowing each one's job is the heart of designing a system.")))
    s.append(card(6, "Your own automation work", "90 to 105",
        own("Looking for automated systems around you, building and testing circuits on a simulation platform like Tinkercad, making "
            "real circuits on a breadboard, connecting sensors and a microcontroller, writing and uploading the programme, and "
            "designing your own automation system are all your own project work — do them and record them using the pages in your "
            "book. Work only with DC batteries, take care while soldering, and ask your teacher before using the Internet.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Project 5: Water Audit for Water Management (Work in Human Services)
def ch5():
    s = []
    s.append(card(1, "What is a water audit?", "109, 110",
        answers((("What is a water audit?",
                  "a " + key("systematic study of how water is used and wasted") + " in a building or household"),
                 ("What is data?",
                  "any " + key("information collected for a purpose") + " — facts, figures, photographs or videos"),
                 ("Why is data useful?",
                  "once organised, it lets us " + key("interpret, draw conclusions and make decisions") + " — like predicting rain from past records"),
                 ("What makes data trustworthy?",
                  "it should be " + key("accurate, reliable and from a source that can be trusted")))),
        tip("Measure to manage:", "you cannot manage what you do not measure — a water audit turns everyday water use into data you can act on.")))
    s.append(card(2, "Water, a precious resource", "111, 112",
        answers((("How much of the world's freshwater and population does India have?",
                  "about " + key("four per cent of the freshwater") + " but nearly " + key("eighteen per cent of the people")),
                 ("How much water can a tap left running for five minutes waste?",
                  "about " + key("45 litres")),
                 ("What human activities cause droughts?",
                  key("deforestation, poor farming and over-extraction of groundwater") + ", plus misuse of water"),
                 ("Name two government water missions.",
                  "the " + key("Jal Jeevan Mission and the Jal Shakti Abhiyan")))),
        tip("Share it fairly:", "while some people walk far for a single bucket, others waste thousands of litres — careful use means a fair share for all.")))
    s.append(card(3, "Measuring water", "114, 115",
        answers((("In which units is water measured?",
                  key("millilitres for small amounts, litres for household use, and cubic metres for large amounts")),
                 ("How many litres are there in one cubic metre?",
                  key("1,000 litres")),
                 ("What is the water flow rate, and how is it found?",
                  "the litres a tap gives per minute — " + key("let the tap fill a bucket for one minute") + " and measure it"),
                 ("How do you work out the water a tap uses?",
                  key("flow rate (litres per minute) multiplied by the time the tap is kept on")))),
        tip("Everyday tools work:", "you do not need lab equipment — a one-litre bottle, a bucket and a stopwatch let you measure most household water use.")))
    s.append(card(4, "Data and saving water", "113, 128, 130",
        answers((("What is primary data and secondary data?",
                  key("primary") + " is collected first-hand by survey or experiment; " + key("secondary") + " is taken from other reliable sources"),
                 ("Name some ways to save and recharge water.",
                  key("fixing leaks, using flow caps and aerators, rainwater harvesting") + " and recharging groundwater"),
                 ("What is greywater?",
                  "waste water from " + key("sinks, baths, washing machines and kitchens") + ", which can be reused for gardens or flushing"),
                 ("How do contour bunds and check dams help?",
                  "they " + key("hold water and slow its run-off") + " so more of it soaks into the ground"))),
        tip("Every drop counts:", "a dripping tap, a flow cap, a reed bed or a check dam each save water — small fixes add up to a big difference.")))
    s.append(card(5, "Match the term to its meaning", "113, 114, 130",
        match([("", "Primary data"), ("", "Secondary data"), ("", "Greywater"), ("", "1 cubic metre")],
              [("", "Collected first-hand"), ("", "From a reliable source"), ("", "Reusable waste water"), ("", "Equals 1,000 litres")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Know your data:", "knowing where your figures come from, and in what units, is what makes a water audit reliable.")))
    s.append(card(6, "Your own water audit work", "112 to 133",
        own("Measuring taps, containers and tanks, interviewing a water-supply official, surveying families' water use, collecting "
            "rainfall and population data from reliable sources, finding and fixing wastage points, reusing greywater, and estimating "
            "future water needs are all your own field work — do them and fill Tables 5.1 to 5.7 from your own survey using the pages "
            "in your book. Always take permission before entering a home and stay safe around water.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Project 6: Creating Advertisements (Work in Human Services)
def ch6():
    s = []
    s.append(card(1, "What is advertising?", "136, 137",
        answers((("What is an advertisement meant to do?",
                  "to " + key("persuade you to do something") + " — buy a product, use a service or act on a message"),
                 ("What are the two broad kinds of advertising?",
                  key("commercial") + " (selling a product or service) and " + key("social") + " (sharing a message)"),
                 ("Where and when did the first newspaper advertisements in India appear?",
                  "in " + key("1780, in the Bengal Gazette") + " (Hicky's Bengal Gazette), India's first English newspaper"),
                 ("What was 'Dhindhora Pitna'?",
                  "an old way of advertising where " + key("town criers beat drums") + " to announce news and goods"))),
        tip("Old idea, many forms:", "from drum-beating criers to hoardings, radio and social media, advertising has always carried messages from sellers to people.")))
    s.append(card(2, "Kinds of advertisement", "142",
        answers((("Name the main categories of advertisement.",
                  key("print, social media, radio and television") + ", and outdoor advertising"),
                 ("Give examples of print advertising.",
                  key("newspapers, flyers and magazines")),
                 ("What is outdoor advertising?",
                  key("displays on buildings, vehicles and public transport") + ", billboards and posters"),
                 ("Why is time kept short in a radio or TV advertisement?",
                  "so the listener or viewer " + key("does not get bored") + " or irritated"))),
        tip("Right medium, right reach:", "each medium reaches people differently, so advertisers choose the one that best fits the product and the audience.")))
    s.append(card(3, "The elements of an advertisement", "143, 145, 148",
        answers((("What is a logo, and what is a tagline?",
                  "a " + key("logo is a visual symbol") + " for a brand; a " + key("tagline is a short, memorable phrase")),
                 ("What is branding?",
                  "creating a " + key("unique identity") + " for a product or service, often with the same logo and tagline"),
                 ("What is a jingle?",
                  "a " + key("short, catchy rhyme or tune") + " that describes a brand in an easy-to-remember way"),
                 ("What is a 'call to action'?",
                  "the part that " + key("tells the audience what to do") + " after seeing the advertisement"))),
        tip("Parts that stick:", "logo, tagline, visuals, music and a call to action work together to connect with emotions and make an advertisement memorable.")))
    s.append(card(4, "Ethical advertising", "139",
        answers((("What does ethical advertising mean?",
                  "being " + key("truthful, fair and socially responsible")),
                 ("What is plagiarism?",
                  key("copying someone's content as your own") + " without permission or without naming the source"),
                 ("What is fake advertising?",
                  "making " + key("false claims") + " about a product; an advertisement should show its real features and benefits"),
                 ("What should advertisements avoid?",
                  key("stereotypes and offensive content") + " — they must respect cultural and gender sensitivities"))),
        tip("Honest and fair:", "a good advertisement persuades without lying, copying or offending — truthfulness builds the trust that sells.")))
    s.append(card(5, "Match the element to its meaning", "143, 145, 148",
        match([("", "Logo"), ("", "Tagline"), ("", "Jingle"), ("", "Call to action")],
              [("", "Visual brand symbol"), ("", "Short memorable phrase"), ("", "Catchy rhyme or tune"), ("", "Tells you what to do")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Each does a job:", "the logo marks the brand, the tagline sums it up, the jingle makes it catchy, and the call to action moves the audience.")))
    s.append(card(6, "Your own advertisement work", "140 to 160",
        own("Spotting and sorting the advertisements around you, meeting an advertising expert, choosing a local small business as your "
            "client and signing the contract, interviewing the owner, and designing and reviewing a poster, digital or animated "
            "advertisement are all your own creative work — do them and record them, with your group, using the pages in your book. "
            "Always visit a business with a known adult, take permission before photographing, and keep your advertisement honest.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Planning for Kaushal Mela (sharing your work)
def ch7():
    s = []
    s.append(card(1, "Planning for the Kaushal Mela", "162, 163",
        answers((("What is the Kaushal Mela?",
                  "an event where you " + key("share your project work") + " with family, guests, other students and teachers"),
                 ("Why is planning essential?",
                  "it helps you decide " + key("what needs to be done and when") + ", so everything goes smoothly"),
                 ("How does planning save resources?",
                  "it prevents " + key("wastage of time and materials") + " — everything is ready in one place, in the right quantity"),
                 ("What must be done so the work is shared well?",
                  key("responsibilities are assigned") + " for each activity and everyone works together as a team"))),
        tip("Plan the work, then work the plan:", "deciding the date, venue, stalls and jobs in advance is what lets a big event like the Kaushal Mela run smoothly.")))
    s.append(card(2, "Your own Kaushal Mela planning", "162, 163",
        own("Fixing the date, time and venue, deciding who will attend and what you will present, setting up the stalls, displays, "
            "signboards and stage, inviting and registering guests, arranging a first-aid station, collecting feedback and cleaning "
            "up afterwards are all your own team planning — do them and fill Table 7.1 from your own group's decisions using the pages "
            "in your book.")))
    return s


_UNIT_LIFE = "Kaushal Bodh &middot; Work with Life Forms"
_UNIT_MACH = "Kaushal Bodh &middot; Work with Machines and Materials"
_UNIT_HUMAN = "Kaushal Bodh &middot; Work in Human Services"
_UNIT_MELA = "Kaushal Bodh &middot; Kaushal Mela"

CHAPTERS = [
    dict(number=1, file="01 - Hydroponics - Growing Plants without Soil.pdf",
         title="Hydroponics: Growing Plants without Soil", unit=_UNIT_LIFE, build=ch1),
    dict(number=2, file="02 - Feeding and Caring for Farm Animals.pdf",
         title="Feeding and Caring for Farm Animals", unit=_UNIT_LIFE, build=ch2),
    dict(number=3, file="03 - Working with Wood and Bamboo.pdf",
         title="Working with Wood and Bamboo", unit=_UNIT_MACH, build=ch3),
    dict(number=4, file="04 - Home Automation.pdf",
         title="Home Automation", unit=_UNIT_MACH, build=ch4),
    dict(number=5, file="05 - Water Audit for Water Management.pdf",
         title="Water Audit for Water Management", unit=_UNIT_HUMAN, build=ch5),
    dict(number=6, file="06 - Creating Advertisements.pdf",
         title="Creating Advertisements", unit=_UNIT_HUMAN, build=ch6),
    dict(number=7, file="07 - Planning for Kaushal Mela.pdf",
         title="Planning for Kaushal Mela", unit=_UNIT_MELA, build=ch7),
]

# A convenience alias: the full set of worked solution chapters for this book.
SOLUTIONS = CHAPTERS
