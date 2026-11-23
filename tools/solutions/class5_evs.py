"""Class 5 The World Around Us — "Our Wondrous World" (English): illustrated
solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (eeev1 series, Reprint 2026-27) that were
downloaded and read. The "Let us reflect" matching exercises and the factual
"Do you know?" / activity findings are the source of truth; questions that
depend on the child's own place, journal or observation are marked own(...)
instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Forms and sources of water", "3 to 10",
        do("\U0001F4A7", "Answer about the forms of water and where freshwater is found."),
        answers((("What are the three forms of water?", key("liquid") + " (rain), " + key("solid") + " (ice) and " + key("vapour") + " (steam)"),
                 ("Why can most of Earth's water not be used for drinking?", "most of it is in the oceans and is " + key("salty") + "; only a small part is freshwater"),
                 ("Name some natural sources of freshwater.", key("rivers, ponds, lakes") + " and " + key("groundwater")),
                 ("What is water stored deep underground called?", key("groundwater") + " — we draw it with wells, borewells and handpumps"))),
        tip("Freshwater is precious:", "if all Earth's water were one glass, the freshwater would be only about a teaspoon.")))
    s.append(card(2, "The water cycle and groundwater recharge", "7 to 9",
        do("☀️", "Explain how water keeps moving in nature."),
        answers((("What does the Sun's heat do to water?", "it turns the water into " + key("water vapour")),
                 ("What happens when the vapour cools?", "it forms " + key("clouds") + ", which come down as " + key("rain, snow and hail")),
                 ("What is this constant circular movement called?", "the " + key("water cycle")),
                 ("What helps rainwater soak back into the ground?", key("open ground, soak pits, ponds") + " and planting more " + key("trees")),
                 ("Why does little water seep down in cities?", "many " + key("cemented (concrete) surfaces") + " stop the rain from going into the ground"))),
        tip("Why recharge matters:", "groundwater is refilled only when rain can sink into open soil, so covering land with concrete dries up our wells.")))
    s.append(card(3, "Match the form of water", "20",
        do("\U0001F9E9", "Match each one to the right description (Let us reflect, Q1)."),
        match([("\U0001F30A", "Ocean water"), ("❄️", "Snow"), ("♨️", "Steam"), ("\U0001F327️", "Rainwater")],
              [("", "Not fit for drinking"), ("", "Solid form of water"), ("", "Vapour form of water"), ("", "Freshwater")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Remember:", "snow is frozen (solid) water and steam is water as vapour; rain gives us freshwater, but ocean water is too salty to drink.")))
    s.append(card(4, "Life in and around water", "14 to 19",
        do("\U0001F41F", "Answer about plants and animals that live in water."),
        answers((("How do animals that live in water move and breathe?", "they have " + key("fins") + " to swim and " + key("gills") + "; most cannot breathe in air the way we do"),
                 ("Why do so many living beings live near water bodies?", "they need water to " + key("drink, find food and make their homes")),
                 ("Why is a lotus leaf not harmed by water?", "its " + key("waxy coating") + " makes it waterproof and keeps too much water out"))),
        tip("Habitats:", "aquatic plants and animals have special features — floating leaves, fins, long roots — that help them survive in water.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The story of the Godavari", "21 to 25",
        do("\U0001F30A", "Answer about the river Godavari's journey."),
        answers((("Where does the Godavari begin?", "at " + key("Trimbakeshwar") + " in the Western Ghats, " + key("Maharashtra")),
                 ("Where does it end its journey?", "it joins the " + key("Bay of Bengal") + ", spreading into the Coringa mangrove delta"),
                 ("How long is it, and what is its rank?", key("1,465 km") + " — the " + key("second longest") + " river in India after the Ganga"),
                 ("What are the small rivers that join it called?", "its " + key("tributaries") + " (Indravati, Sabari, Manjira)"),
                 ("A river that flows all year is a...", key("perennial") + " river; one that flows only in the rains is a " + key("seasonal") + " river"))),
        tip("Dakshina Ganga:", "the Godavari flows through southern India and is called the Dakshina Ganga.")))
    s.append(card(2, "Dams and what pollutes a river", "26 to 30",
        do("\U0001F3DE️", "Answer about dams and river pollution."),
        answers((("What is a dam?", "a giant " + key("wall that blocks the flow") + " and stores water in a large body called a " + key("reservoir")),
                 ("How does stored dam water help people?", "to " + key("drink, grow crops and make electricity") + ", even in dry seasons"),
                 ("What is a problem caused by building a dam?", "it " + key("floods land") + ", so people and animals must leave their homes"),
                 ("What pollutes a river?", key("waste, plastic and dirty water") + "; fertilisers make a " + key("green blanket") + " that chokes the life inside"))),
        tip("Think:", "when you open a tap, remember the long journey the water took — use it wisely and never waste it.")))
    s.append(card(3, "Match the flood problem", "32",
        do("\U0001F9E9", "Match each flood problem to what it affects (Activity 5)."),
        match([("\U0001F4A7", "Dirty water"), ("\U0001F6E3️", "Broken roads"), ("\U0001F33E", "Lost crops"),
               ("\U0001F4A1", "No electricity"), ("\U0001F3E0", "Damaged homes"), ("\U0001F3EB", "Schools shut")],
              [("", "Safe drinking"), ("", "Travel and transport"), ("", "Food supply"),
               ("", "Lights, fans, phones"), ("", "Shelter for people"), ("", "Learning")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        tip("Floods harm in many ways:", "one problem, like dirty water, can affect both safe drinking and people's health.")))
    s.append(card(4, "Saving and sharing water", "28, 36",
        do("\U0001F6B0", "Answer about keeping water clean and using it wisely."),
        answers((("List three ways you can save water.", key("turn off the tap") + " while brushing, " + key("fix leaking taps") + " (with an adult) and " + key("reuse clean water") + " for plants"),
                 ("Which dissolves in water — sugar or oil?", key("sugar") + " dissolves; " + key("oil") + " does not (Activity 3)"),
                 ("Why did people build homes near rivers?", "for " + key("water to drink, farm, wash and travel") + " — and rivers are still important today"))),
        tip("Every drop counts:", "small daily actions — fixing a leak, closing the tap — save a surprising amount of water.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Why food spoils — microbes", "40 to 43",
        do("\U0001F50D", "Help detective Disha solve the mystery of spoiled food."),
        answers((("What were the coloured patches on Disha's uttapam?", key("mould") + " — a colony of tiny living things called " + key("microbes")),
                 ("Where are microbes found?", key("everywhere") + " — in soil, water, air, plants, animals and even inside us"),
                 ("What do microbes need to grow?", key("moisture, air and the right temperature") + "; removing any one stops them"),
                 ("Name a way good microbes help us.", "they help make " + key("curd") + ", raise " + key("idli batter") + " and " + key("digest our food")))),
        tip("Not all microbes are bad:", "some spoil food, but others help us make and digest it.")))
    s.append(card(2, "Ways to preserve food", "43 to 47",
        do("\U0001FAD9", "Match each method to how it keeps microbes away."),
        answers((("How does drying chillies in the Sun help?", "it removes the " + key("moisture") + ", so microbes cannot grow"),
                 ("Why is oil poured over pickles?", "oil " + key("keeps out air") + ", so microbes cannot grow"),
                 ("How does a fridge keep food safe?", "the " + key("cold temperature") + " slows the microbes down"),
                 ("Name some older ways to preserve food.", "using " + key("salt, sugar and spices") + " like pepper, and air-tight " + key("canning")))),
        tip("The common idea:", "take away moisture, air or warmth and the microbes cannot spoil the food.")))
    s.append(card(3, "Teeth, chewing and oral care", "50 to 52",
        do("\U0001F9B7", "Answer about teeth and healthy eating."),
        answers((("What are the four kinds of teeth and their jobs?", key("incisors") + " cut, " + key("canines") + " tear, " + key("premolars") + " crush and " + key("molars") + " grind"),
                 ("Why should we chew food properly?", "it breaks food down and releases " + key("saliva") + ", which helps digestion"),
                 ("How do we keep our teeth healthy?", key("brush regularly, rinse") + " after eating and " + key("eat fewer sweets")),
                 ("How can we avoid choking?", "take " + key("small mouthfuls, chew well") + " and do not talk or laugh with food in the mouth"))),
        tip("Good microbes help too:", "curd and buttermilk carry friendly microbes that aid digestion when your stomach is upset.")))
    s.append(card(4, "Match food to its preserved product", "54",
        do("\U0001F9E9", "Match each item to the product made from it (Let us reflect, Q4)."),
        match([("\U0001F96D", "Mango"), ("\U0001F34B", "Lemon"), ("\U0001F9C8", "Butter"), ("\U0001F336️", "Chillies"), ("\U0001F41F", "Fish")],
              [("", "Aam papad"), ("", "Lemon pickle"), ("", "Ghee"), ("", "Chilli powder"), ("", "Dried fish")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Preserving changes the food:", "mango is sun-dried into aam papad, butter is heated into ghee, and chillies are dried and ground into powder.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "A green school and managing waste", "55 to 61",
        do("\U0001F333", "Answer about making the school a green, clean place."),
        answers((("What is a green school?", "one where we " + key("manage waste, save water, use electricity carefully") + " and plant and care for trees"),
                 ("Which bin is for wet waste, and which for dry?", key("green") + " bin for wet waste, " + key("blue") + " bin for dry waste"),
                 ("What is done with old newspapers?", "they are kept aside and given to the " + key("recyclers") + ", not thrown in the bins"),
                 ("Why should we separate our waste?", "it keeps surroundings clean and makes the work of " + key("sanitation workers") + " easier and safer"))),
        tip("The 3 words:", "reduce what we use, reuse what we can, and recycle the rest.")))
    s.append(card(2, "Keeping cool and saving water", "62 to 64",
        do("\U0001F3E0", "Answer about keeping rooms cool and not wasting water."),
        answers((("Which roof stays cooler — white or black?", "a " + key("white") + " roof, because it " + key("reflects") + " the Sun's heat; a black surface absorbs heat"),
                 ("How do trees help keep a place cool?", "they give " + key("shade") + ", keep the air clean and lower the temperature"),
                 ("Why does a dripping tap matter?", "even a small leak " + key("wastes a lot of water") + ", drop by drop, over time"),
                 ("Name ways to save water at school.", key("fix leaking taps") + " and " + key("collect rainwater")))),
        tip("Matka magic:", "a clay pot cools water without any electricity — a smart, simple design.")))
    s.append(card(3, "Staying safe — traffic and fire", "67 to 69",
        do("\U0001F6A6", "Answer about safety near the school."),
        answers((("Why do many road accidents happen?", "because people do not " + key("follow the traffic rules")),
                 ("Name traffic-safety habits near school.", "use the " + key("pedestrian crossing") + ", do not let vehicles " + key("speed") + ", and wear a " + key("helmet") + " on two-wheelers"),
                 ("What should you do in a fire drill?", "move " + key("calmly to the nearest exit") + " (do not run or panic), " + key("crawl low under smoke") + " and go to the " + key("assembly point")),
                 ("After reaching the assembly point, what next?", "stay with your group and " + key("tell a teacher") + " if anyone is missing or hurt — never go back inside"))),
        tip("Be prepared:", "fires are rare, but knowing the safe steps keeps everyone calm and confident.")))
    s.append(card(4, "Kindness makes a happy place", "70, 71",
        do("\U0001F49B", "Answer about behaving well at school."),
        answers((("How do we show respect and kindness?", "by " + key("waiting for our turn, using kind words, helping others") + " and keeping our place clean"),)),
        own("For the 'nicest classroom', the happiness tree, a letter to your teacher, and the one-minute 'My Dream School' speech, write from your own school and your own feelings — these are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The National Flag and our special days", "73 to 79",
        do("\U0001F1EE\U0001F1F3", "Answer about Republic Day and the tricolour."),
        answers((("When is Republic Day, and why?", key("26 January") + " — the day in " + key("1950") + " we adopted the Constitution, our book of rules"),
                 ("What do the flag's three colours stand for?", key("saffron") + " — strength and courage; " + key("white") + " — peace and truth; " + key("green") + " — growth and prosperity"),
                 ("What is the blue wheel at the centre?", "the " + key("Ashoka Chakra") + ", which stands for duty (dharma)"),
                 ("When did India become independent?", key("15 August 1947")))),
        tip("Two national days:", "15 August is Independence Day; 26 January is Republic Day.")))
    s.append(card(2, "The currency note and National Emblem", "80 to 82",
        do("\U0001F4B5", "Answer about what we find on a currency note."),
        answers((("Whose image is on every Indian currency note?", key("Mahatma Gandhi") + " — there are actually two images, one seen when held to the light"),
                 ("What do the small round spectacles stand for?", "the " + key("Swachh Bharat Abhiyan") + " (Clean India Mission)"),
                 ("What is the National Emblem?", "the " + key("three lions") + " on a platform — standing for strength, courage and confidence"),
                 ("What is seen below the lions?", "the " + key("Ashoka Chakra")))),
        tip("Clean India:", "the spectacles honour Gandhi ji's belief that everyone should keep their surroundings clean.")))
    s.append(card(3, "National symbols and our diversity", "83 to 89",
        do("\U0001F405", "Guess the symbols and recall India's rich variety."),
        answers((("'Orange with black stripes, I rule the land' — who am I?", "the " + key("tiger") + ", our National animal"),
                 ("'Green and blue feathers, a crown, I dance in the rain' — who am I?", "the " + key("peacock") + ", our National bird"),
                 ("How many languages are spoken in India?", "more than " + key("a thousand") + " languages"),
                 ("Name some traditional headgear.", "the " + key("saafa or pagri") + " of Rajasthan and the " + key("topi") + " of Himachal Pradesh"))),
        tip("Diversity makes us strong:", "like a forest with many kinds of plants and animals, India's variety makes it stronger and more self-sufficient.")))
    s.append(card(4, "Monuments on the currency notes", "91",
        do("\U0001F3DB️", "Match each note to the monument on it (Let us reflect, Q2)."),
        match([(R + "10", "Konark"), (R + "20", "Ellora"), (R + "50", "Hampi"), (R + "100", "Rani ki Vav"), (R + "200", "Sanchi"), (R + "500", "Red Fort")],
              [("", "Sun Temple, Odisha"), ("", "Ellora Caves"), ("", "Stone Chariot, Hampi"), ("", "Stepwell, Gujarat"), ("", "Sanchi Stupa"), ("", "Lal Qila, Delhi")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        tip("Look at a real note:", "the book shows the " + R + "10 note's Konark Sun Temple; hold your own notes to spot each monument and the many languages printed on them.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Islands of India", "94 to 99",
        do("\U0001F3DD️", "Answer about Shanti's trip to the Andaman and Nicobar Islands."),
        answers((("What is the southernmost tip of India?", key("Indira Point") + ", in the Andaman and Nicobar Islands"),
                 ("What is an island?", "a piece of " + key("land surrounded by water on all sides")),
                 ("Name birds found only on these islands.", "the " + key("Andaman wood pigeon") + " and the " + key("Andaman hornbill")),
                 ("Why must everyone wear a life jacket on the ferry?", "it keeps you " + key("afloat") + " if you fall into the water — even if you can swim"))),
        tip("North Sentinel Island:", "its people live like ancient hunter-gatherers, want no visitors, and may have survived the 2004 tsunami by reading signs in nature.")))
    s.append(card(2, "Sundarbans and the Northeast", "99 to 104",
        do("\U0001F333", "Answer about mangroves and the Northeast of India."),
        answers((("What is the Sundarbans?", "the world's " + key("largest mangrove forest") + ", where the Ganga meets the sea in muddy, salty land"),
                 ("Why are mangroves important?", "their " + key("roots hold the soil") + " together and " + key("stop waves") + " from washing the land away"),
                 ("Which states make up the Northeast?", "the " + key("Seven Sisters") + " plus " + key("Sikkim")),
                 ("Why do people there wear a mask on the back of the head?", "tigers attack from behind, so the mask may " + key("confuse the tiger")))),
        tip("Living root bridges:", "in Meghalaya, people guide tree roots across streams until they grow strong enough to walk on.")))
    s.append(card(3, "The Western Ghats", "105 to 109",
        do("⛰️", "Answer about the Western Ghats hotspot."),
        answers((("What are the Western Ghats?", "a long chain of " + key("forested hills (a mountain range)") + " with very rich plant and animal life"),
                 ("Name an animal found only here.", "the " + key("lion-tailed macaque")),
                 ("Why are these hills important for water?", "several of India's " + key("rivers begin") + " from them"),
                 ("What was the 'Save Silent Valley Movement'?", "people joined together and " + key("stopped a dam") + " from flooding the Silent Valley rainforest in Kerala"))),
        tip("Nature's hotspot:", "many plants and animals of the islands and the Ghats are found nowhere else on Earth, so these places need our care.")))
    s.append(card(4, "Match the sea animal to its feature", "110",
        do("\U0001F9E9", "Match each aquatic animal to its feature (Let us reflect, Q4)."),
        match([("⭐", "Starfish"), ("\U0001F40E", "Seahorse"), ("\U0001F419", "Octopus"), ("\U0001F42C", "Dolphin"), ("\U0001FABC", "Jellyfish"), ("\U0001F420", "Clownfish")],
              [("", "No brain, regrows arms"), ("", "Upright, horse-like face"), ("", "Eight arms, changes colour"), ("", "Smart mammal, breathes air"), ("", "Soft body, stings"), ("", "Lives among sea anemones")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        tip("Corals matter:", "tiny coral animals build reefs that give shelter and homes to many sea creatures.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "What is energy?", "114 to 117",
        do("⚡", "Answer about energy and the simple activities."),
        answers((("What is energy?", "what makes things " + key("move, light up, make sound, do work and change temperature")),
                 ("Why does a released balloon shoot forward?", "the rushing air pushes it — showing energy of " + key("movement")),
                 ("What do plucked rubber bands make?", "they vibrate and make " + key("sound energy")),
                 ("Why is water warmer in the Sun than in the shade?", "the Sun gives it " + key("heat energy")))),
        tip("The great giver:", "the Sun is the main source of energy for life on Earth.")))
    s.append(card(2, "Where energy comes from", "118 to 122",
        do("\U0001F35A", "Answer about the sources of energy."),
        answers((("Where do people and animals get energy?", "from the " + key("food") + " we eat"),
                 ("What gives energy to cars and scooters?", key("fuels") + " such as petrol and diesel"),
                 ("Name fuels used for cooking at home.", key("cooking gas") + ", and in some places " + key("wood or coal") + " (which make smoke)"),
                 ("What can electricity be used for?", key("movement, sound, light and heat")))),
        tip("Stored energy:", "a battery holds stored energy, and our body stores energy from food for later use.")))
    s.append(card(3, "Clean energy and staying safe", "123 to 126",
        do("\U0001F31E", "Answer about clean energy and electrical safety."),
        answers((("What is clean energy?", "electricity made from the " + key("Sun, wind or water") + " — it does not pollute with smoke or waste"),
                 ("How do we get electricity from these?", key("solar panels") + " from sunlight, " + key("windmills") + " from wind, and " + key("falling water") + " from rivers"),
                 ("Why is burning coal a problem?", "it makes " + key("smoke and harmful gases") + " that pollute the air"),
                 ("Name two electrical safety rules.", "do not " + key("touch wires") + " or put fingers in " + key("sockets") + "; tell an adult about broken wires"))),
        tip("Use less, waste less:", "energy efficiency means doing the same work with less energy — like LED bulbs for the same light.")))
    s.append(card(4, "Saving energy wisely", "129, 130",
        do("\U0001F4A1", "Answer the reflection questions on energy."),
        answers((("Why use solar or wind energy instead of coal?", "they are " + key("clean") + " and do not pollute the air with smoke"),
                 ("Give two examples of stored energy.", "a " + key("battery") + " and the energy our " + key("body stores") + " from food"),
                 ("Name one way to save energy at home.", "turn off " + key("lights and fans") + " when no one is using them"))),
        tip("Choose clean:", "pick clean sources of energy whenever possible, and use energy carefully.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Weaving — threads into cloth", "131 to 135",
        do("\U0001F9F5", "Answer about weaving."),
        answers((("What is weaving?", "crossing threads " + key("over and under") + " each other to make a patterned fabric"),
                 ("How are the two sets of thread placed?", "one set goes " + key("vertically") + " and the other " + key("horizontally")),
                 ("Which bird weaves a hanging nest from grass?", "the male " + key("baya weaverbird")),
                 ("What is cloth woven by hand on a loom called?", key("handloom") + " fabric"))),
        tip("Natural weaves:", "people weave coconut fibre, bamboo, grass, jute, cotton and silk into mats, baskets and cloth.")))
    s.append(card(2, "Making thread and fibre", "135 to 138",
        do("\U0001F9F6", "Answer about spinning thread and kinds of fibre."),
        answers((("What is spinning?", key("twisting cotton fibres together") + " to make thread or yarn"),
                 ("What helps us spin thread from cotton?", "a " + key("charkha") + " (spinning wheel)"),
                 ("Name some natural fibres.", key("cotton, silk, wool, linen") + " and bamboo"),
                 ("Where does silk come from?", "the " + key("cocoon") + " of the silk moth"),
                 ("Name some synthetic (man-made) fibres.", key("nylon, polyester, rayon") + " and terylene"))),
        tip("Khadi:", "cloth hand-spun and hand-woven from cotton became a symbol of the freedom struggle and of being atmanirbhar (self-reliant).")))
    s.append(card(3, "Stitching and embroidery", "138 to 143",
        do("\U0001FAA1", "Answer about stitching and India's embroideries."),
        answers((("Which bird stitches leaves into a nest?", "the " + key("tailorbird") + ", using its beak like a needle"),
                 ("How is a running stitch made?", "the needle goes " + key("up, down, up, down") + " in a straight line"),
                 ("Match some embroideries to their home state.", key("Chikankari") + " — Lucknow (UP); " + key("Phulkari") + " — Punjab; " + key("Kantha") + " — West Bengal; " + key("Toda") + " — Tamil Nadu"),
                 ("What do people do with old clothes?", "give them to a " + key("younger sibling") + " or make something new, like a " + key("quilt")))),
        tip("Each stitch tells a story:", "India's many embroidery styles carry the story of a place, its people and their tradition.")))
    s.append(card(4, "Life cycle of the silk moth", "137, 143",
        do("\U0001F41B", "Put the stages in the right order (Let us reflect, Q6)."),
        answers(((" 1.", "Silk moth " + key("lays eggs")),
                 (" 2.", "Eggs hatch into tiny " + key("caterpillars")),
                 (" 3.", "Caterpillars " + key("eat mulberry leaves") + " and grow big"),
                 (" 4.", "Caterpillars " + key("spin cocoons") + " around themselves"),
                 (" 5.", "The adult " + key("moth comes out") + " of the cocoon"),
                 (" 6.", "The " + key("cycle begins again")))),
        tip("A life cycle:", "every living thing — a silk moth or a mango tree — grows and changes in a repeating pattern.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Day and night", "149 to 151",
        do("\U0001F310", "Answer about why we have day and night."),
        answers((("Where does the Sun seem to rise and set?", "it seems to rise in the " + key("east") + " and set in the " + key("west")),
                 ("Is the Sun really moving around us?", key("No") + " — the Sun stays in place; it is the " + key("Earth that rotates (spins)")),
                 ("In the torch-and-globe demo, which side has day?", "the side where the " + key("light falls") + " has day; the dark side has night"),
                 ("What is a globe?", "a " + key("model of the Earth") + ", shaped like a ball; its blue part is the seas and oceans (about three-fourths of Earth)"))),
        tip("Why night comes:", "as the Earth spins, each part turns towards and then away from the Sun, giving us day and night.")))
    s.append(card(2, "Changes and the seasons", "148, 156",
        do("\U0001F342", "Answer about changes around us and India's seasons."),
        answers((("Name a change that takes years, and one that takes minutes.", "growing " + key("taller") + " takes years; the " + key("sky changing colour") + " takes minutes"),
                 ("What is a season?", "a " + key("repeating pattern (rhythm)") + " of change in nature that comes back every year"),
                 ("How many seasons does India have, by this book?", key("six") + " seasons"),
                 ("Name the six seasons.", key("Vasanta, Grishma, Varsha, Sharad, Hemant, Shishir") + " (Spring, Summer, Monsoon, Autumn, Pre-winter, Winter)"))),
        tip("Nature's rhythm:", "the weather warms, gets hot, rains, then cools — the same pattern repeating year after year.")))
    s.append(card(3, "Match the festival to its season", "158",
        do("\U0001F9E9", "Match each festival to its season (page 158)."),
        match([("\U0001F33E", "Pongal, Makar Sankranti"), ("\U0001F3A8", "Holi"), ("\U0001FA94", "Diwali"), ("\U0001F33B", "Baisakhi, Gudi Padwa")],
              [("", "Winter"), ("", "Spring — flowers bloom"), ("", "Autumn — after harvest"), ("", "New year and harvest")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Festivals follow nature:", "many of our festivals mark a change of season or the harvest of crops.")))
    s.append(card(4, "Seasons shape our lives", "155 to 157",
        do("\U0001F30D", "Answer about how seasons differ and affect us."),
        answers((("Why is winter in Kerala different from winter in Kashmir?", "the two places are in " + key("different parts of India") + ", so their weather and climate differ"),
                 ("When it is daytime in India, what is it on the opposite side of the globe?", key("night time")))),
        own("For your seasons' journal — the food you eat, clothes you wear, festivals you celebrate and nature around you each season — fill it from your own place and observations.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The Blue Planet", "161 to 164",
        do("\U0001F30E", "Answer about seeing the Earth from space."),
        answers((("Who was the first Indian to see Earth from space?", key("Rakesh Sharma") + ", who called India 'Saare Jahaan Se Achcha'"),
                 ("Who was the first Indian to reach the International Space Station?", key("Shubhanshu Shukla")),
                 ("What do we NOT see on Earth from space?", key("borders") + " or lines between countries — nature has no boundaries"),
                 ("What does 'nature has no boundaries' mean?", "air, water, clouds, seeds and animals " + key("move freely") + " across the world"))),
        tip("One home:", "from space the Earth looks like one whole — our shared home.")))
    s.append(card(2, "Things that travelled TO India", "164 to 170",
        do("\U0001F6EC", "Answer about things that came to India from far away."),
        answers((("Where do rosy starlings fly from each winter?", "from " + key("Russia, Mongolia") + " and nearby countries, to enjoy India's warm weather"),
                 ("How do the starlings help farmers?", "they eat " + key("locusts and grasshoppers") + " — the pests on crops"),
                 ("Where did chillies come from, and who brought them?", "from " + key("South America") + ", brought by the " + key("Portuguese") + " 400-500 years ago"),
                 ("Which flower came to India from Mexico?", "the " + key("marigold")))),
        tip("Before chilli:", "Indians used black pepper to add spice to their food before the chilli arrived.")))
    s.append(card(3, "Things that travelled FROM India", "166 to 172",
        do("\U0001F30F", "Answer about India's gifts to the world."),
        answers((("Which Indian practice is now loved worldwide?", key("yoga") + " — the UN made 21 June the International Day of Yoga"),
                 ("Which sweet knowledge began in India?", "making " + key("jaggery, then sugar") + ", from sugarcane"),
                 ("Which Indian cows went to Brazil?", key("Gir, Kankrej and Ongole") + " — they now give most of Brazil's milk"),
                 ("Which important idea in mathematics was first written in India?", key("zero") + " — the idea of 'nothing'"))),
        tip("Our meals are travellers:", "the foods on our plates carry stories and flavours from all around the globe.")))
    s.append(card(4, "Vasudhaiva Kutumbakam", "173 to 176",
        do("\U0001F91D", "Answer about caring for our shared Earth."),
        answers((("What does 'Vasudhaiva Kutumbakam' mean?", key("the world is one family")),
                 ("What does this idea teach us?", "to live with " + key("respect, care and love") + " for one another and for the Earth"),
                 ("Why is Earth so special?", "it is the " + key("only planet we know that has life")),
                 ("Why is caring for the Earth caring for each other?", "because we are all " + key("part of the same family")))),
        tip("Our shared home:", "Earth is a living web of life where people, animals, plants and ideas travel, mix and grow together.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Water — The Essence of Life.pdf",
         title="Water — The Essence of Life", unit="Our Wondrous World &middot; Life Around Us", build=ch1),
    dict(number=2, file="02 - Journey of a River.pdf",
         title="Journey of a River", unit="Our Wondrous World &middot; Life Around Us", build=ch2),
    dict(number=3, file="03 - The Mystery of Food.pdf",
         title="The Mystery of Food", unit="Our Wondrous World &middot; Health and Well-being", build=ch3),
    dict(number=4, file="04 - Our School — A Happy Place.pdf",
         title="Our School — A Happy Place", unit="Our Wondrous World &middot; Health and Well-being", build=ch4),
    dict(number=5, file="05 - Our Vibrant Country.pdf",
         title="Our Vibrant Country", unit="Our Wondrous World &middot; Incredible India", build=ch5),
    dict(number=6, file="06 - Some Unique Places.pdf",
         title="Some Unique Places", unit="Our Wondrous World &middot; Incredible India", build=ch6),
    dict(number=7, file="07 - Energy — How Things Work.pdf",
         title="Energy — How Things Work", unit="Our Wondrous World &middot; Things Around Us", build=ch7),
    dict(number=8, file="08 - Clothes — How Things are Made.pdf",
         title="Clothes — How Things are Made", unit="Our Wondrous World &middot; Things Around Us", build=ch8),
    dict(number=9, file="09 - Rhythms of Nature.pdf",
         title="Rhythms of Nature", unit="Our Wondrous World &middot; Our Amazing Planet", build=ch9),
    dict(number=10, file="10 - Earth — Our Shared Home.pdf",
         title="Earth — Our Shared Home", unit="Our Wondrous World &middot; Our Amazing Planet", build=ch10),
]
