"""Class 6 Science — "Curiosity" (English): illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (fecu1 series, Reprint 2026-27) that were
downloaded and read. The "Let us enhance our learning" exercises and the
chapter text are the source of truth; questions that depend on the student's
own observation, experiment or local place are marked own(...) instead of
inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "What is science?", "1 to 3",
        do("\U0001F52C", "Answer about science and curiosity."),
        answers((("What is science?", "a way of " + key("thinking, observing and doing") + " things to understand the world and uncover the secrets of the universe"),
                 ("Where does the title of this book, 'Curiosity', come from?", "the most important thing in science is to have " + key("curiosity")),
                 ("Science is compared to what kind of puzzle?", "a giant, " + key("unending jigsaw puzzle") + " — each new discovery adds a piece"),
                 ("Where do we begin our exploration in this book?", "with our home, planet " + key("Earth") + " — the only planet we know that supports life"))),
        tip("Science is everywhere:", "from the depths of the ocean to outer space, from the kitchen to the playground — there is always something new to discover.")))
    s.append(card(2, "The scientific method", "5 to 7",
        do("\U0001F9EA", "List the steps of the scientific method in order."),
        answers(((" 1.", "We " + key("observe") + " something interesting or puzzling"),
                 (" 2.", "It makes us wonder and ask a " + key("question")),
                 (" 3.", "We " + key("guess") + " a possible answer"),
                 (" 4.", "We " + key("test") + " the guess with experiments or more observations"),
                 (" 5.", "We " + key("analyse the results") + " to see if they answer our question"))),
        tip("The pen example:", "if your pen stops writing you guess the ink is finished, then open it and check — that is exactly how science works.")))
    s.append(card(3, "Everyone can be a scientist", "6 to 8",
        do("\U0001F469‍\U0001F52C", "Answer about scientists in daily life."),
        answers((("Who is a scientist?", "anyone who " + key("follows the scientific method") + " to solve problems or discover new things"),
                 ("How is a cook like a scientist?", "by wondering " + key("why the dal spilled") + " — was there too much water? — and testing the idea"),
                 ("Why is science rarely done alone?", "scientists " + key("work together in teams") + "; it is more fun to discover things together"),
                 ("What is the first thing needed to learn science well?", "to be " + key("curious") + " and observe your surroundings keenly"))),
        tip("A whys person:", "to be a wise person, you must be a 'whys' person — keep asking how and why.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Grouping plants", "15 to 20",
        do("\U0001F33F", "Answer about how we group plants."),
        answers((("How are plants grouped by height and stem?", "as " + key("herbs") + " (small, soft green stem), " + key("shrubs") + " (bushy, hard stems near the ground) and " + key("trees") + " (tall, thick woody stems)"),
                 ("What is the pattern of veins on a leaf called?", key("venation") + " — it is either " + key("reticulate") + " (net-like) or " + key("parallel")),
                 ("Name the two types of roots.", key("taproot") + " (one main root, as in mustard) and " + key("fibrous roots") + " (a bunch of thin roots, as in grass)"),
                 ("What are dicots and monocots?", "seeds with " + key("two cotyledons") + " are dicots; seeds with " + key("one cotyledon") + " are monocots"))),
        tip("The pattern:", "dicots usually have reticulate venation and taproots; monocots usually have parallel venation and fibrous roots.")))
    s.append(card(2, "Grouping animals; habitat", "21 to 28",
        do("\U0001F43E", "Answer about animals, habitats and adaptations."),
        answers((("How can animals be grouped by movement?", "by how they move and the body parts used — " + key("legs") + " to walk, " + key("wings") + " to fly, " + key("fins") + " to swim"),
                 ("What is an adaptation?", "the " + key("special features") + " that help a plant or animal survive in a particular region"),
                 ("What is a habitat?", "the " + key("place where a plant or animal lives") + " — it gives food, water, air and shelter"),
                 ("What are terrestrial and aquatic habitats?", key("terrestrial") + " habitats are on land (forest, desert); " + key("aquatic") + " habitats are in water (pond, lake, river, ocean)"),
                 ("What is the variety of living things in a region called?", key("biodiversity")))),
        tip("Amphibians:", "animals like the frog that can live both on land and in water are called amphibians.")))
    s.append(card(3, "Match the animal to its adaptation", "24 to 27",
        do("\U0001F9E9", "Match each living thing to the feature that helps it survive."),
        match([("\U0001F42A", "Hot-desert camel"), ("\U0001F332", "Deodar tree"), ("\U0001F335", "Cactus"), ("\U0001F41F", "Fish")],
              [("", "One hump, long legs, wide hooves"), ("", "Conical shape, sloping branches"), ("", "Thick fleshy stem stores water"), ("", "Streamlined body and fins")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Fit to survive:", "the conical deodar lets snow slide off, and the camel's wide hooves keep it from sinking in sand.")))
    s.append(card(4, "Group animals by habitat", "31",
        do("\U0001F30D", "Group the animals by where they live (Let us enhance our learning, Q2)."),
        answers((("Which of these are aquatic (live in water)?", key("Dolphin") + " and " + key("Whale")),
                 ("Which are terrestrial (live on land)?", key("Horse, Sheep, Squirrel, Earthworm") + " and " + key("Pigeon")),
                 ("Which live in both land and water?", key("Frog, Crocodile") + " and " + key("Tortoise")),
                 ("What type of root does a radish have (Q3)?", "it is a " + key("taproot") + "; its leaves show " + key("reticulate venation")))),
        tip("Why protect habitats:", "when a habitat is damaged, plants and animals lose their home and food — this leads to loss of biodiversity.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Food and its components", "40 to 42",
        do("\U0001F35B", "Answer about the nutrients in our food."),
        answers((("Which nutrients give us energy?", key("carbohydrates") + " (rice, wheat, potato) and " + key("fats") + " (ghee, oil, nuts) — the energy-giving foods"),
                 ("Which nutrient builds the body?", key("proteins") + " (pulses, beans, milk, egg, fish) — the body-building foods"),
                 ("Which nutrients protect the body?", key("vitamins and minerals") + " — the protective nutrients"),
                 ("What is glucose, and why does a runner drink it?", "glucose is a " + key("carbohydrate") + " that gives " + key("instant energy")))),
        tip("Protective nutrients:", "vitamins and minerals are needed only in small amounts, but they keep us healthy and fight disease.")))
    s.append(card(2, "Deficiency diseases", "42 to 46",
        do("\U0001FA7A", "Match each disease to the food component that is missing."),
        answers((("Scurvy (bleeding gums) is caused by a lack of...", key("Vitamin C") + " — eat amla, guava, orange, lemon"),
                 ("Night blindness is caused by a lack of...", key("Vitamin A") + " — eat carrot, papaya, mango, milk"),
                 ("Rickets (soft, bent bones) is caused by a lack of...", key("Vitamin D") + " — sunlight, milk, fish, eggs"),
                 ("Goitre (swelling in the neck) is caused by a lack of...", key("iodine") + " — eat iodised salt, seaweed"),
                 ("Anaemia (weakness) is caused by a lack of...", key("iron") + " — eat green leafy vegetables, beetroot"))),
        tip("Calcium:", "calcium keeps bones and teeth strong (milk, curd, paneer); Vitamin D helps the body absorb that calcium.")))
    s.append(card(3, "Testing food for nutrients", "48 to 50",
        do("\U0001F9EB", "Answer about the simple tests for nutrients."),
        answers((("What is the test for starch?", "a few drops of " + key("iodine solution") + " turn the food " + key("blue-black")),
                 ("What is the test for fat?", "the food leaves an " + key("oily patch") + " on paper that light shines through"),
                 ("What is the test for protein?", "with copper sulfate and caustic soda, the food turns " + key("violet")),
                 ("Which common food shows both proteins and fats?", key("peanuts")))),
        own("When you do the iodine, oily-patch and protein tests on potato, rice, bread, peanuts and butter, record what each food actually shows in your own table.")))
    s.append(card(4, "Balanced diet, millets and food miles", "51 to 55",
        do("\U0001F33E", "Answer about healthy eating."),
        answers((("What is a balanced diet?", "a diet with " + key("all the nutrients, roughage and water") + " in the right amounts for growth and health"),
                 ("What is roughage, and why do we need it?", key("dietary fibre") + " from plant foods; it helps the body get rid of undigested food"),
                 ("Why are millets (jowar, bajra, ragi) called nutri-cereals?", "they are rich in " + key("vitamins, minerals and fibre") + " and grow easily in many climates"),
                 ("What are food miles?", "the " + key("distance food travels") + " from the producer to our plate — we should keep it low"))),
        tip("Junk food:", "chips, candy and fizzy drinks are high in sugar and fat but low in nutrients — eating them often is unhealthy.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Magnetic and non-magnetic materials", "62 to 63",
        do("\U0001F9F2", "Answer about what magnets attract."),
        answers((("What are magnetic materials?", "materials that are " + key("attracted to a magnet") + " — " + key("iron, nickel and cobalt")),
                 ("What are non-magnetic materials?", "materials " + key("not attracted") + " to a magnet, such as wood, plastic, rubber and glass"),
                 ("What are naturally occurring magnets called?", key("lodestones")),
                 ("Name some shapes of magnets.", key("bar") + " magnet, " + key("U-shaped") + " magnet and " + key("ring") + " magnet"))),
        tip("Fill in the blanks (Q1):", "the materials attracted to a magnet are called magnetic materials; a magnet always has two poles.")))
    s.append(card(2, "The poles of a magnet", "64 to 65",
        do("\U0001F9ED", "Answer about the poles of a magnet."),
        answers((("Where do iron filings stick the most?", "near the " + key("two ends (poles)") + " of the magnet"),
                 ("What are the two poles called?", "the " + key("North pole") + " and the " + key("South pole")),
                 ("Can we get a magnet with a single pole?", key("No") + " — poles always exist in pairs, even in the smallest broken piece"),
                 ("In which direction does a freely suspended magnet rest?", "the " + key("north-south") + " direction, because the Earth itself acts like a giant magnet"))),
        tip("True or False (Q2):", "a magnet cannot be broken to give a single pole (F); like poles repel (T); a free magnet aligns north-south (T).")))
    s.append(card(3, "Attraction, repulsion and the compass", "66 to 71",
        do("\U0001F9ED", "Answer about how magnets interact."),
        answers((("What happens between like poles (N-N or S-S)?", "they " + key("repel") + " (push away) each other"),
                 ("What happens between unlike poles (N-S)?", "they " + key("attract") + " (pull towards) each other"),
                 ("Which property surely proves a bar is a magnet?", key("repulsion") + " — only two magnets can repel each other"),
                 ("What does a magnetic compass needle do?", "it is a tiny magnet that rests along the " + key("north-south") + " direction to show direction"),
                 ("Can the magnetic effect act through wood, plastic or glass?", key("Yes") + " — it acts through non-magnetic materials"))),
        tip("Match the interaction (Q3):", "N-N is repulsion, S-N is attraction; the matsya-yantra was an old Indian fish-shaped compass.")))
    s.append(card(4, "Caring for magnets", "73, 77",
        do("\U0001F9F2", "Answer about keeping magnets safe."),
        answers((("Name two things that can weaken or spoil a magnet.", key("heating, dropping or hammering") + " it, and keeping it near mobile phones or remote controls"),
                 ("How should a pair of bar magnets be stored?", "in pairs with " + key("unlike poles") + " together, a " + key("wooden piece") + " between them and soft iron pieces across the ends"),
                 ("How can a mechanic stop steel screws from falling off the screwdriver (Q9)?", "by using a " + key("magnetised screwdriver") + " so the screws stick to the tip"))),
        tip("No matter the shape:", "whatever a magnet's shape, its poles always occur in pairs.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Units and standard measurement", "80 to 83",
        do("\U0001F4CF", "Answer about measuring length."),
        answers((("Why are body parts like the handspan not good units?", "a handspan " + key("differs from person to person") + ", so measurements do not match"),
                 ("What system of standard units do we use?", "the " + key("International System of Units") + " (SI units)"),
                 ("What is the SI unit of length and its symbol?", "the " + key("metre") + ", symbol " + key("m")),
                 ("Complete the relations.", key("1 km = 1000 m") + ", " + key("1 m = 100 cm") + ", " + key("1 cm = 10 mm")))),
        tip("1.5 km in metres (Q5):", "1.5 km = 1.5 × 1000 = 1500 m.")))
    s.append(card(2, "The correct way to measure", "84 to 86",
        do("\U0001F50D", "Answer about using a scale correctly."),
        answers((("How should the scale be placed?", "in " + key("contact with the object") + ", along its length"),
                 ("Where should the eye be while reading?", "directly " + key("above the mark") + " being read (position B), not at an angle"),
                 ("A scale with a broken zero end — how do you use it?", "start from a " + key("full mark") + " (say 1.0 cm) and " + key("subtract") + " it from the other reading"),
                 ("How do you measure a curved line?", "lay a " + key("thread") + " along it, then straighten the thread and measure it with a scale"))),
        tip("Match the unit (Q1):", "Delhi-Lucknow → kilometre; coin thickness → millimetre; eraser → centimetre; school ground → metre.")))
    s.append(card(3, "Reference point and motion", "87 to 91",
        do("\U0001F68C", "Answer about position and motion."),
        answers((("What is a reference point?", "a " + key("fixed object or point") + " from which distance is stated (like a kilometre stone from Delhi)"),
                 ("When is an object in motion?", "when its " + key("position changes") + " with respect to a reference point with time"),
                 ("When is an object at rest?", "when its position " + key("does not change") + " with time with respect to the reference point"),
                 ("A bus passenger — at rest or in motion?", key("at rest") + " compared with the bus, but " + key("in motion") + " compared with a building outside"))),
        tip("True or False (Q2):", "a car on a straight road shows linear motion (T); 1 km = 100 cm is False (1 km = 100000 cm).")))
    s.append(card(4, "Types of motion", "91 to 95",
        do("\U0001F504", "Match each example to its type of motion."),
        match([("\U0001F697", "Car on a straight road"), ("\U0001F3A1", "Merry-go-round"), ("\U0001F6DD", "A swing"), ("⏱️", "A whirling eraser on a thread")],
              [("", "Linear motion"), ("", "Circular motion"), ("", "Oscillatory motion"), ("", "Circular motion")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Periodic motion:", "circular and oscillatory motion both repeat after a fixed time, so they are periodic. Handspan is not a standard unit (Q3).")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Materials and grouping", "101 to 105",
        do("\U0001F9F1", "Answer about materials and classification."),
        answers((("What is a material?", "any " + key("substance used to make an object") + " — paper, wood, glass, metal, plastic, clay, and so on"),
                 ("What is classification?", "the method of " + key("arranging objects into groups") + " based on a common property"),
                 ("What decides which material is used for an object?", "its " + key("properties") + " and the " + key("purpose") + " for which the object is used"),
                 ("Can one object be made of many materials?", key("Yes") + " — a pen is made of plastic, metal and ink"))),
        tip("Why group things:", "grouping helps us study and spot patterns in the properties of things, living and non-living.")))
    s.append(card(2, "Appearance, hardness and transparency", "106 to 109",
        do("✨", "Answer about the properties of materials."),
        answers((("What are lustrous materials?", "materials with a " + key("shiny surface") + " — usually " + key("metals") + " like iron, copper, gold"),
                 ("What are hard and soft materials?", key("hard") + " materials are difficult to scratch or compress; " + key("soft") + " ones are easy (these are relative)"),
                 ("Name the three types by how much we see through them.", key("transparent") + " (see clearly), " + key("translucent") + " (see unclearly) and " + key("opaque") + " (cannot see)"),
                 ("Give an example of each.", "glass is " + key("transparent") + ", butter paper/frosted glass is " + key("translucent") + ", wood is " + key("opaque")))),
        tip("Air and a door (Q7):", "air is transparent and a wooden door is opaque — option (i).")))
    s.append(card(3, "Soluble, mass and volume", "110 to 115",
        do("\U0001F4A7", "Answer about dissolving, mass and volume."),
        answers((("What does soluble and insoluble mean?", key("soluble") + " materials (sugar, salt) dissolve in water; " + key("insoluble") + " ones (sand, chalk powder, sawdust) do not"),
                 ("What is mass?", "the measure of " + key("how heavy") + " an object is / the quantity of matter in it (units g and kg)"),
                 ("What is volume?", "the " + key("space occupied") + " by matter (units L and mL)"),
                 ("What is matter?", "anything that " + key("occupies space and has mass")))),
        tip("Unscramble (Q2):", "TREMAT → matter, ULSBELO → soluble, TNERPASNART → transparent, ERUSTL → lustre.")))
    s.append(card(4, "Match the material to its property", "118",
        do("\U0001F9E9", "Match each material to the property it shows (Let us play, Q1)."),
        match([("\U0001FA9F", "Glass"), ("\U0001FAB5", "Wood"), ("\U0001F7E0", "Copper"), ("\U0001F9CA", "Salt")],
              [("", "Transparent"), ("", "Opaque"), ("", "Lustrous"), ("", "Soluble in water")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("True or False (Q4):", "wood is translucent and glass opaque (F — it is the other way); aluminium foil has lustre (T); sugar dissolves but sawdust does not (T).")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Hot, cold and temperature", "123 to 125",
        do("\U0001F321️", "Answer about hotness and temperature."),
        answers((("Can we rely on touch to tell how hot a body is?", key("No") + " — the same water can feel warm to one hand and cool to the other"),
                 ("What is a reliable measure of hotness?", "its " + key("temperature") + " — a hotter body has a higher temperature"),
                 ("What device measures temperature?", "a " + key("thermometer")),
                 ("Name the two kinds you will meet.", key("clinical") + " thermometers (for body temperature) and " + key("laboratory") + " thermometers"))),
        tip("Trust the thermometer:", "'Wrong measurements are worse than no measurements at all.' — Anna Mani, the Weather Woman of India.")))
    s.append(card(2, "Scales and the clinical thermometer", "126 to 129",
        do("\U0001F912", "Answer about the clinical thermometer and scales."),
        answers((("What is the normal temperature of a healthy human body?", key("37.0 °C") + ", which is the same as " + key("98.6 °F")),
                 ("Name the three temperature scales.", key("Celsius") + " (°C), " + key("Fahrenheit") + " (°F) and " + key("Kelvin") + " (K)"),
                 ("What is the SI unit of temperature?", key("kelvin") + " (K)"),
                 ("Why are mercury thermometers being replaced by digital ones?", "mercury is " + key("toxic") + " and dangerous if the thermometer breaks"))),
        tip("MCQs:", "normal body temperature is 37.0 °C (Q1); 37 °C = 98.6 °F (Q2); a fever of '101 degrees' means the Fahrenheit scale (Q14).")))
    s.append(card(3, "The laboratory thermometer", "130 to 133",
        do("\U0001F52C", "Answer about the laboratory thermometer."),
        answers((("What is the usual range of a laboratory thermometer?", key("−10 °C to 110 °C")),
                 ("Why can't a clinical thermometer measure boiling water or ice?", "their temperatures are " + key("outside its range")),
                 ("How do you read it correctly?", "hold it " + key("vertically") + ", keep the bulb " + key("in the water") + ", and read with the eye " + key("in line") + " with the liquid level"),
                 ("A thermometer with 50 divisions between 0 °C and 100 °C — what does each read (Q12)?", "100 ÷ 50 = " + key("2 °C") + " per division"))),
        tip("Reading the scale:", "the smallest value is the gap between two big marks divided by the number of small divisions in it.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Water disappears: evaporation", "143 to 146",
        do("\U0001F4A8", "Answer about water turning into vapour."),
        answers((("Are ice and water the same substance?", key("Yes") + " — they are two " + key("states") + " of the same substance, water"),
                 ("What is evaporation?", "the process of water changing into its " + key("vapour (gaseous) state")),
                 ("Does evaporation need boiling?", key("No") + " — it happens continuously, even at " + key("room temperature")),
                 ("Give everyday examples of evaporation.", "drying of " + key("wet clothes, a mopped floor and sweat") + " on the body"))),
        tip("Water vapour:", "water vapour is invisible; it is the tiny water droplets in steam that we can actually see.")))
    s.append(card(2, "Water droplets: condensation", "147 to 150",
        do("\U0001F4A7", "Answer about vapour turning back into water."),
        answers((("Why do water drops form on a cold glass of ice water?", "water vapour in the air touches the " + key("cold surface") + " and turns into droplets"),
                 ("What is this process called?", key("condensation") + " — water vapour changing into its liquid state"),
                 ("Give another example of condensation.", key("dew drops") + " on plants in the morning"),
                 ("Did the water seep through the glass?", key("No") + " — the water level inside stays the same; the outside water came from the air"))),
        tip("Humidity:", "the amount of water vapour in the air is called humidity; it is higher on rainy days.")))
    s.append(card(3, "States of water and changing them", "150 to 152",
        do("❄️", "Answer about the three states and how they change."),
        answers((("How do the three states differ?", key("ice") + " keeps its shape; " + key("water") + " takes the container's shape and flows; " + key("water vapour") + " spreads to fill all space"),
                 ("What is melting?", "the change of a " + key("solid into liquid") + " on heating (ice → water)"),
                 ("What is freezing?", "the change of a " + key("liquid into solid") + " on cooling (water → ice)"),
                 ("Fill the diagram (Activity 8.6).", "solid melts to " + key("liquid") + ", liquid " + key("evaporates") + " to gas, gas " + key("condenses") + " to liquid, liquid " + key("freezes") + " to solid"))),
        tip("Faster evaporation:", "a larger exposed area, more heat (sunlight), and moving air (wind) all make water evaporate faster; high humidity makes it slower.")))
    s.append(card(4, "Cooling effect, clouds and the water cycle", "156 to 159",
        do("☁️", "Answer about cooling, rain and the water cycle."),
        answers((("Why is water cool in an earthen pot (matka)?", "water seeps out and " + key("evaporates") + ", and evaporation causes a " + key("cooling effect")),
                 ("How do clouds form?", "rising air cools, its water vapour " + key("condenses") + " around dust into droplets that float as " + key("clouds")),
                 ("How does it rain?", "many droplets join into " + key("bigger, heavier drops") + " that fall as rain, hail or snow"),
                 ("What is the water cycle?", "the " + key("circulation of water") + " between the Earth's surface and the atmosphere"))),
        tip("Use water wisely:", "most of Earth's water is salty ocean water; only a small part is usable, so we must not waste it.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Separating solids from solids", "163 to 167",
        do("\U0001F33E", "Answer about separating a solid-solid mixture."),
        answers((("What is handpicking?", "picking out bits " + key("by hand") + " using differences in size, colour and shape (when the amount is small)"),
                 ("What is threshing?", key("beating the stalks") + " to separate grain from the harvested crop"),
                 ("What is winnowing?", "separating " + key("heavier grain from lighter husk") + " by letting the wind blow the husk away"),
                 ("What is sieving?", "using a " + key("sieve") + " so fine particles pass through while bigger ones (bran, stones) stay behind"))),
        tip("Which to use:", "sieving works when the components are of different sizes; winnowing works when they differ in weight.")))
    s.append(card(2, "Separating solids from liquids", "167 to 172",
        do("\U0001F375", "Answer about separating from a liquid."),
        answers((("How is salt obtained from seawater?", "by " + key("evaporation") + " — the water evaporates in the sun, leaving the salt behind"),
                 ("What is sedimentation and decantation?", key("sedimentation") + " is heavier bits settling at the bottom; " + key("decantation") + " is gently pouring off the liquid"),
                 ("What is filtration?", "passing a mixture through a " + key("filter") + " so the insoluble solid stays as residue and clear liquid passes through"),
                 ("What stays on the filter paper, and what passes through?", "mud stays as the " + key("residue") + "; clear water passes as the " + key("filtrate")))),
        tip("Churning:", "butter is lighter than buttermilk, so churning curd makes the butter float up and separate.")))
    s.append(card(3, "Magnetic separation; mixtures", "174 to 179",
        do("\U0001F9F2", "Answer about magnetic separation and method matching."),
        answers((("What is magnetic separation?", "using a " + key("magnet") + " to pull out magnetic substances (like iron nails) from a mixture"),
                 ("Which method separates cream from milk (Q2)?", key("churning")),
                 ("What is essential for filtration (Q3)?", "the right " + key("pore size")),
                 ("Match the mixture (Q5): chalk powder in water → ?, iron powder in sawdust → ?", key("decantation") + " / " + key("filtration") + "; and " + key("magnetic separation")))),
        tip("True or False (Q4):", "salt can be got from salt solution in the Sun (T); puffed rice and rice cannot be separated by threshing (F).")))
    s.append(card(4, "Match the mixture to its method", "178",
        do("\U0001F9E9", "Match each everyday job to the separation method."),
        match([("\U0001F9C2", "Salt from seawater"), ("\U0001F9F2", "Iron nails from sawdust"), ("\U0001F9C8", "Butter from curd"), ("\U0001F33E", "Husk from grain")],
              [("", "Evaporation"), ("", "Magnetic separation"), ("", "Churning"), ("", "Winnowing")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Combinations:", "a mixture of more than two things (like nails, sand, salt and water) needs several methods used one after another.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Living and non-living", "184 to 188",
        do("\U0001F331", "Answer about the characteristics of living beings."),
        answers((("List the characteristics of all living beings.", "they " + key("move, need food, grow, respire, excrete, respond to stimuli, reproduce") + " and finally die"),
                 ("Do plants move?", key("Yes") + " — flowers open, climbers wind around supports, and Drosera traps insects"),
                 ("What is a stimulus?", "anything that makes a living being " + key("respond") + " (a thorn prick, a hot cup, touch on a chhui-mui plant)"),
                 ("Why is reproduction necessary?", "for the " + key("continuity of life")))),
        tip("Breathing and respiration:", "plants respire too — they take air in and out through tiny pores on their leaves called stomata.")))
    s.append(card(2, "Germination of a seed", "188 to 191",
        do("\U0001F33F", "Answer about what a seed needs to germinate."),
        answers((("What is germination?", "when a seed " + key("turns into a sprout") + " (a tiny plant)"),
                 ("Which conditions are essential for bean-seed germination?", "the right amount of " + key("water and air")),
                 ("Is sunlight needed for germination?", key("No") + " — most seeds do not need light to germinate, but a seedling needs it to grow"),
                 ("What does water do for the seed?", "it " + key("softens the seed coat") + " and helps the embryo inside develop into a plant"))),
        own("In Activity 10.2 (pots A-D), record which pots actually sprouted: the seed with water and air but no light, with excess water, in the dark, and in moist soil and sunlight.")))
    s.append(card(3, "Growth and movement in plants", "191 to 194",
        do("☀️", "Answer about how plant parts grow."),
        answers((("When a plant is upright, which way do root and shoot grow?", "the " + key("root grows downwards") + " and the " + key("shoot grows upwards")),
                 ("When a plant is turned upside down, what happens?", "the root still " + key("bends and grows down") + ", and the shoot still bends and grows up"),
                 ("If light comes from only one side, what does the shoot do?", "the shoot " + key("grows towards the light") + ", while the root keeps growing downwards"),
                 ("Who studied how plants respond to stimuli?", key("Jagadish Chandra Bose") + ", using a machine called the crescograph"))),
        tip("Life cycle of a plant:", "a seed germinates, grows leaves, flowers and fruits; the fruit's seeds grow into new plants and the cycle continues.")))
    s.append(card(4, "Life cycles of animals", "196 to 201",
        do("\U0001F438", "Put the life-cycle stages in order."),
        answers((("Name the four stages of a mosquito's life cycle.", key("egg → larva → pupa → adult")),
                 ("Where does a mosquito lay its eggs?", "on or near " + key("stagnant water")),
                 ("Name the four stages of a frog's life cycle.", key("egg (spawn) → tadpole → froglet → adult frog")),
                 ("Why does a tadpole have a tail?", "the tail helps it " + key("swim") + " in water; it is lost as the frog grows"))),
        tip("Stop mosquitoes:", "spraying kerosene oil on stagnant water forms a layer that stops larvae and pupae from breathing air, so they die.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Air and water", "208 to 213",
        do("\U0001F4A8", "Answer about air and water."),
        answers((("What is air made of?", "a mixture of gases — " + key("78% nitrogen, 21% oxygen") + " and " + key("1% argon, carbon dioxide and others")),
                 ("Why do we need oxygen?", "our body needs it to " + key("perform its functions") + "; we cannot survive without it for even a few minutes"),
                 ("What is moving air called, and one use?", key("wind") + " — a windmill uses it to pump water or " + key("generate electricity")),
                 ("Why must we conserve water?", "only a " + key("small fraction") + " of Earth's water is usable freshwater, and it is limited"))),
        tip("Rainwater harvesting:", "collecting and storing rainwater (as in the stepwells — Bawadi, Vav) is an age-old way to save water in India.")))
    s.append(card(2, "Energy from the Sun; forests", "214 to 218",
        do("☀️", "Answer about the Sun and forests."),
        answers((("Why is the Sun the main source of energy?", "plants use sunlight to " + key("make food") + ", animals eat plants, and we eat both — all energy traces back to the Sun"),
                 ("How is the Sun's energy captured for electricity?", "by " + key("solar panels")),
                 ("What are forests?", "large areas with " + key("dense growth of plants") + " that give food and shelter to many animals"),
                 ("What was the Chipko movement?", "people, led by local women, " + key("hugged trees") + " to stop them being cut down (Uttarakhand, 1970s)"))),
        tip("Van Mahotsav:", "a week-long July festival for planting trees and raising awareness to increase the green cover.")))
    s.append(card(3, "Soil, rocks, minerals and fossil fuels", "218 to 223",
        do("\U0001FAA8", "Answer about the Earth's treasures."),
        answers((("How is soil formed?", "by the " + key("breaking apart of rocks") + " by the Sun, water and living things over thousands of years"),
                 ("What are rocks made of, and what comes from them?", "rocks are made of " + key("minerals") + "; metals like aluminium, gold, copper and iron are taken from them"),
                 ("What are fossil fuels?", key("petroleum, natural gas and coal") + ", formed over millions of years from buried remains of living things"),
                 ("Why is burning fossil fuels a problem?", "it makes " + key("smoke and carbon dioxide") + " that pollute the air; they are also limited"))),
        tip("Cleaner fuels:", "CNG and electric vehicles pollute less than petrol or diesel.")))
    s.append(card(4, "Renewable and non-renewable resources", "223 to 228",
        do("♻️", "Answer about natural resources."),
        answers((("What are natural resources?", "resources we get " + key("from nature") + " — air, water, sunlight, forests, soil, rocks, minerals, fossil fuels"),
                 ("What are renewable resources?", "those that nature " + key("renews or restores") + " in a reasonable time — air, water and forests"),
                 ("What are non-renewable resources?", "those in " + key("limited amounts") + " that do not renew in time — coal, petroleum, natural gas, minerals, rocks, soil"),
                 ("Which fuel is used in two-wheelers (Q3)?", key("petrol") + "; and water is an example of a renewable resource"))),
        tip("True or False (Q2):", "machines are NOT found in nature (F — they are human-made); natural gas is non-renewable (T); air is renewable (T).")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Stars and constellations", "233 to 236",
        do("⭐", "Answer about stars and their patterns."),
        answers((("How do stars shine?", "stars shine with their " + key("own light")),
                 ("What is a constellation?", "a " + key("defined region of the sky") + " that often includes a recognisable " + key("pattern of stars")),
                 ("How were constellations useful long ago?", "for " + key("navigation") + " — finding directions at sea or on land"),
                 ("What is the Pole Star (Polaris) special for?", "it appears nearly " + key("stationary in the North") + ", so it helps locate the north direction"))),
        tip("Indian names:", "the Big Dipper is called Saptarishi and the Pole Star is Dhruva tara; Sirius, in Canis Major, is the brightest star in the night sky.")))
    s.append(card(2, "The Sun and the planets", "238 to 242",
        do("☀️", "Answer about the Sun and the planets."),
        answers((("What is the Sun?", "a " + key("star") + " — the one closest to us — a hot ball of gases and our main source of energy"),
                 ("What is a planet?", "a large, nearly spherical object that " + key("revolves around the Sun")),
                 ("Name the eight planets in order from the Sun.", key("Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune")),
                 ("Why is Earth called the Blue Planet, and Mars the Red Planet?", "Earth is mostly covered with " + key("water") + "; Mars has " + key("reddish soil")))),
        tip("Morning/Evening Star:", "Venus is so bright it is called the Morning or Evening Star, though it is a planet, not a star. Pluto is now a dwarf planet.")))
    s.append(card(3, "Moons, asteroids, comets and galaxies", "244 to 247",
        do("\U0001F30C", "Answer about the other objects in space."),
        answers((("What is a satellite?", "an object that " + key("moves around a planet") + "; moons are natural satellites"),
                 ("How long does the Moon take to revolve around the Earth?", "about " + key("27 days") + "; it is about a quarter of Earth's size"),
                 ("What are asteroids and comets?", key("asteroids") + " are small rocky, irregular objects (mostly between Mars and Jupiter); " + key("comets") + " are icy objects with long tails"),
                 ("What is our home galaxy called?", "the " + key("Milky Way Galaxy") + " (Akasha Ganga), which has millions to billions of stars"))),
        tip("Chandrayaan-3:", "in August 2023 India became the first country to land near the Moon's south pole; 23 August is now National Space Day.")))
    s.append(card(4, "Identify the space objects", "248 to 250",
        do("\U0001F9E9", "Match each description to the right object (Let us enhance our learning, Q1)."),
        match([("\U0001F311", "Moon"), ("\U0001F534", "Mars"), ("⭐", "Orion"), ("\U0001F31F", "Venus")],
              [("", "Satellite of Earth"), ("", "The Red planet"), ("", "A constellation"), ("", "The evening star")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Not in the Solar System (Q3):", "Sirius is a star, not a member of our Solar System; Pluto is not a planet (Q4). Sirius is brighter than the Pole Star (Q5).")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Wonderful World of Science.pdf",
         title="The Wonderful World of Science", unit="Curiosity &middot; Thinking like a Scientist", build=ch1),
    dict(number=2, file="02 - Diversity in the Living World.pdf",
         title="Diversity in the Living World", unit="Curiosity &middot; The Living World", build=ch2),
    dict(number=3, file="03 - Mindful Eating - A Path to a Healthy Body.pdf",
         title="Mindful Eating: A Path to a Healthy Body", unit="Curiosity &middot; Food and Health", build=ch3),
    dict(number=4, file="04 - Exploring Magnets.pdf",
         title="Exploring Magnets", unit="Curiosity &middot; Magnets", build=ch4),
    dict(number=5, file="05 - Measurement of Length and Motion.pdf",
         title="Measurement of Length and Motion", unit="Curiosity &middot; Measurement and Motion", build=ch5),
    dict(number=6, file="06 - Materials Around Us.pdf",
         title="Materials Around Us", unit="Curiosity &middot; Materials", build=ch6),
    dict(number=7, file="07 - Temperature and its Measurement.pdf",
         title="Temperature and its Measurement", unit="Curiosity &middot; Temperature", build=ch7),
    dict(number=8, file="08 - A Journey through States of Water.pdf",
         title="A Journey through States of Water", unit="Curiosity &middot; States of Water", build=ch8),
    dict(number=9, file="09 - Methods of Separation in Everyday Life.pdf",
         title="Methods of Separation in Everyday Life", unit="Curiosity &middot; Separation", build=ch9),
    dict(number=10, file="10 - Living Creatures - Exploring their Characteristics.pdf",
         title="Living Creatures: Exploring their Characteristics", unit="Curiosity &middot; Living Creatures", build=ch10),
    dict(number=11, file="11 - Nature's Treasures.pdf",
         title="Nature’s Treasures", unit="Curiosity &middot; Natural Resources", build=ch11),
    dict(number=12, file="12 - Beyond Earth.pdf",
         title="Beyond Earth", unit="Curiosity &middot; Space", build=ch12),
]
