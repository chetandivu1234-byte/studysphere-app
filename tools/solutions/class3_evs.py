"""Class 3 The World Around Us — "Our Wondrous World" (English): illustrated
solution cards.

Same house style as the Class 2 modules. Every answer is checked against the
official NCERT chapter PDFs (ceev1 series). This is an EVS reader, so much of
the book is narrative with reflection questions about the child's own family,
home and surroundings; those are marked as own / "your own answer" instead of
inventing a specific reply. The factual answers (plant types, materials, the
three R's, dustbin sorting, festival foods, etc.) come straight from the pages.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Bela's family", "3 to 9",
        answers((("Who are the members in Bela's family?",
                  "her " + key("mother and father") + ", two brothers " + key("Banku and little Bishu") +
                  ", her grandparents " + key("Dadiji and Dadaji") + ", and their pet dog " + key("Shiru")),
                 ("Would you call it a big or a small family?",
                  "a " + key("big family") + " - it has parents, children and grandparents all together"),
                 ("Can a pet be a member of the family?",
                  key("Yes") + " - Shiru the dog has a special place and is loved like family"))),
        tip("Types of families:", "a family can have a few members or many; it may have parents, children, grandparents and other elders.")))
    s.append(card(2, "Families and the animals we love", "8 and 9",
        answers((("Who can be part of a family?",
                  key("parents, children, grandparents") + " and other elders who love and care for each other"),
                 ("Which animals can also be part of a family?",
                  key("cows, buffaloes, dogs, parrots, cats and goats")),
                 ("Why should we not hurt or tease animals?",
                  "animals feel pain too; we should be " + key("loving and caring") + " towards them, just like Bela and Banku are with Shiru"))),
        tip("Caring together:", "our family, friends, neighbours and relatives love and support us, and we care for animals, trees and plants too.")))
    s.append(card(3, "Helping each other at home", "10 and 11",
        answers((("How does Dadiji help Bela in the morning?",
                  "she " + key("oils and braids Bela's hair") + " and hums a song"),
                 ("How do the parents help each other?",
                  "they share all the housework - " + key("cooking, cleaning and shopping")),
                 ("What work do Banku and Bela do?",
                  "Banku " + key("chops vegetables") + " and Bela " + key("helps Dadaji in the garden")))),
        own("Now fill in your own table - write what each person in your family does, and how you help the elders, small children or anyone who is sick.")))
    s.append(card(4, "Find and circle - game words", "18",
        answers((("Circle five words about games hidden in the grid",
                  key("BALL, BAT, TOP, CHESS") + " and " + key("TOYS")),)),
        tip("How to look:", "words can hide across a row or down a column - read left-to-right and top-to-bottom to spot them.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Getting ready and going to the mela", "19 to 23",
        answers((("How did Nita's family travel to the mela?",
                  "by " + key("bus") + " (bus number 401), because the mela was a little far"),
                 ("Where did Dadiji sit on the bus?",
                  "on a " + key("seat reserved for older people")),
                 ("The father asked for 'five full and four half tickets'. How many tickets is that?",
                  key("9 tickets") + " in all"))),
        tip("Travel safely:", "hold an elder's hand, cross carefully watching both directions, and never put your hands or head out of the bus window.")))
    s.append(card(2, "At the mela", "25 to 28",
        answers((("What did they see at the entrance?",
                  "a " + key("map of the mela ground") + ", an " + key("ambulance, police jeep and fire engine") + ", and a " + key("'Lost and Found' booth")),
                 ("What did the children buy and enjoy?",
                  "they bought " + key("spinning tops, puppets, phirkis and dolls") + ", rode the " + key("merry-go-round and giant wheel") + ", and watched a " + key("magic show")),
                 ("What did they do before eating, and with their waste?",
                  "they " + key("washed their hands") + " first, and put all the waste " + key("in the dustbin")))),
        tip("Good habits:", "wash your hands before eating and always throw your waste in a dustbin.")))
    s.append(card(3, "Thinking about the mela", "28 and 29",
        answers((("What is the purpose of the 'Lost and Found' booth?",
                  "to help " + key("people and things that get lost") + " in the crowd find each other again"),
                 ("What is the role of the police dog?",
                  "it helps the police " + key("keep the mela safe") + " and find things or people"),
                 ("Why are fire engines and ambulances kept at a mela?",
                  "to help quickly in an " + key("emergency") + " - if there is a fire or someone gets hurt or sick"))),
        tip("Kumbh Mela:", "the world's biggest gathering, held every 12 years on the banks of the Ganga, Yamuna, Godavari and Shipra at Haridwar, Prayagraj, Nashik and Ujjain.")))
    s.append(card(4, "Who does what at the mela", "32",
        answers((("Firefighter", "puts out " + key("fires")),
                 ("Halwai / Confectioner", "makes " + key("sweets")),
                 ("Toy seller / Bangle seller", "sells " + key("toys / bangles")),
                 ("Puppeteer", "shows the " + key("puppet show")),
                 ("Mehendi artist", "puts " + key("mehendi") + " on hands"),
                 ("Police officer / Volunteer", "keeps order / " + key("helps people") + " at the mela"))),
        own("Find and circle the houses on the mela map, and sketch your own route from home to school - that part depends on the picture in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Rishi's trip to the mountains", "34 to 37",
        answers((("Where is Rishi from, and whom does he visit?",
                  "from " + key("Jammu") + "; he visits his " + key("Mama, Mami and cousins Chiya and Nonikaa") + " in a village near the mountains"),
                 ("Which flowers could Rishi already name?",
                  key("rose, marigold and hibiscus")),
                 ("Which new flower did Nonikaa show him?",
                  "a " + key("tulip") + " - it was the time of the Kashmir Tulip Festival"))),
        tip("Spring:", "spring is a celebration of nature - flowers bloom, grass grows and new leaves come on the trees.")))
    s.append(card(2, "Spring flowers and festivals", "37 to 44",
        answers((("What are the red spring flowers of Rishi's place called?",
                  key("buransh") + " (Rhododendron)"),
                 ("Which flowers are used for Vishu Kani in Kerala?",
                  "yellow " + key("amaltas") + " flowers"),
                 ("What is haakh?",
                  "a Kashmiri " + key("leafy vegetable") + " eaten with hot rice"),
                 ("Where is the Sarhul spring festival celebrated?",
                  "in " + key("Jharkhand") + ", at the sakhua tree"))),
        tip("Himalayas:", "the Himalayas mean 'home of snow'; the highest peak, Mount Everest (about 8,848 m), lies in neighbouring Nepal.")))
    s.append(card(3, "Fill in the blanks", "42 and 43",
        answers((("Chiya and Nonikaa live in a small village near the ___",
                  fill("mountains")),
                 ("The bus went along the ___ roads where the hills were covered with flowers",
                  fill("hairpin")),
                 ("Rishi walked to his Mama's house through a narrow ___ road",
                  fill("mud")),
                 ("The red flowers that bloom in spring are called ___",
                  fill("buransh")),
                 ("___ is a kind of leafy vegetable eaten with hot rice",
                  fill("Haakh")))),
        tip("Read closely:", "the answer to each blank is hidden in the story - look back at the page to find it.")))
    s.append(card(4, "Match the food with its festival", "41",
        answers((("Thekua", key("Chhath Puja")),
                 ("Pitha", key("Bihu")),
                 ("Plum Cake", key("Christmas")),
                 ("Gujiya", key("Holi")),
                 ("Sadya", key("Onam")),
                 ("Holige", key("Ugadi")),
                 ("Seviyan", key("Eid-ul-Fitr")))),
        tip("Festivals bring us together:", "people enjoy special foods, new clothes and customs that celebrate their region and season.")))
    s.append(card(5, "Reading road signboards", "36",
        answers((("No Parking", "you " + key("cannot park") + " your vehicle here"),
                 ("Speed Breaker", "a " + key("bump ahead") + " - slow down"),
                 ("No Horn Please", "do " + key("not blow the horn") + " here"),
                 ("No U-Turn", "you " + key("cannot take a U-turn") + " here"),
                 ("Men at Work", "people are " + key("working ahead") + " - drive carefully"),
                 ("School Ahead", "a " + key("school is near") + " - go slow and watch for children"))),
        tip("Signs keep us safe:", "road signboards tell drivers and walkers what to do to stay safe.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Trees and shrubs", "48 to 50",
        answers((("What is a tree like?",
                  "it is " + key("tall") + ", with a big " + key("woody trunk") + ", many branches and roots deep in the soil (mango, banyan, peepal, neem)"),
                 ("What is a shrub like?",
                  "a " + key("medium-sized") + " plant with several " + key("woody stems") + " close to the ground (hibiscus, rose, tulsi)"))),
        tip("Look at the stem:", "the kind of stem - woody or soft, tall or short - helps us tell what type of plant it is.")))
    s.append(card(2, "Herbs, grasses, climbers and creepers", "50 to 53",
        answers((("What is a herb?",
                  "a " + key("small plant with soft stems") + " that do not become woody (mint, coriander, tomato)"),
                 ("What is special about grasses?",
                  "grasses are a kind of herb with " + key("thin, flat leaves and hollow stems") + "; bamboo is the tallest grass"),
                 ("What is a climber?",
                  "a plant with a thin, weak stem that " + key("climbs up a support") + " (money plant, jasmine)"),
                 ("What is a creeper?",
                  "a plant that " + key("creeps along the ground") + " (pumpkin, watermelon)"))),
        tip("Grains and pulses:", "grains like rice and wheat are seeds of large grasses; pulses like toor and moong are seeds of shrubs.")))
    s.append(card(3, "Parts of a plant", "58 and 59",
        pics(3, (("\U0001F331", "Roots", "hold the plant, take in water"),
                 ("\U0001F33F", "Stem", "holds it up, carries water"),
                 ("\U0001F342", "Leaves", "make the plant's food"),
                 ("\U0001F33C", "Flower", "grows into fruit"),
                 ("\U0001F345", "Fruit", "holds the seeds"),
                 ("\U0001F330", "Seed", "a new plant grows from it"))),
        tip("Bark:", "bark is the hard outer covering of a tree trunk.")))
    s.append(card(4, "Amazing plant facts", "59",
        answers((("Where does sugar come from?",
                  "from the " + key("sugarcane stem")),
                 ("Which is the tallest grass?",
                  key("bamboo")),
                 ("Which is the biggest flower (seen in Mizoram)?",
                  key("Rafflesia") + " - as big as an umbrella"),
                 ("What would happen if there were no plants?",
                  "we would have " + key("no food, clean air, wood or shade") + " - plants are needed for life"))),
        tip("Roots and stems:", "roots hold the plant and soak up water; the stem holds the plant up and carries water to the leaves.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Animals living with plants", "62 and 63",
        answers((("Which of these animals live under the ground?",
                  key("earthworms and ants") + " (and millipedes come out after it rains)"),
                 ("Name some animals you can see on and around plants",
                  key("frog, tailorbird, squirrel, caterpillar, butterfly, woodpecker") + " and ants"))),
        tip("Look closely:", "wherever there are plants, there are animals living on, around and even underneath them.")))
    s.append(card(2, "Life in the soil", "64 to 66",
        answers((("What is soil?",
                  "the " + key("topmost layer") + " of the Earth's surface"),
                 ("What is soil made of?",
                  key("tiny broken pieces of rock") + ", plus old leaves, roots, stems and living and dead insects"),
                 ("Which little creatures live in the soil?",
                  key("ants, termites, beetles and grasshoppers") + "; after rain, earthworms and millipedes appear"))),
        tip("After the rain:", "wet soil brings out more creatures and new plants - seeds that waited in the soil sprout.")))
    s.append(card(3, "How animals use plants", "67 and 68",
        answers((("Camels and caterpillars", "eat the " + key("leaves") + " of plants"),
                 ("Monkeys", "love eating the " + key("fruits") + " of plants"),
                 ("Sunbirds and butterflies", "drink " + key("nectar") + " from flowers"),
                 ("Tailorbirds", "stitch " + key("leaves") + " to build their nests"),
                 ("Owls", "use " + key("hollows in trees") + " to raise their young"),
                 ("Bats and leopards", "rest on the " + key("branches") + " of trees"))),
        tip("Food and shelter:", "animals, birds and insects use different parts of plants for food, shelter and resting.")))
    s.append(card(4, "A caterpillar becomes a butterfly", "71",
        steps((("\U0001F41B", "One day it stopped eating"),
               ("\U0001F9F5", "The caterpillar formed a cocoon"),
               ("\U0001F423", "It came out of the cocoon"),
               ("\U0001F98B", "Now it was a butterfly"),
               ("\U0001F343", "It flew away gently")), arrows=False, columns=5),
        tip("In order:", "a caterpillar eats and grows, rests inside a cocoon, and comes out as a butterfly.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The Mango Tree - we help each other", "75 to 77",
        answers((("A monkey ate a mango and threw out the seed. What can happen to the seed?",
                  "a " + key("new mango plant") + " can grow from it"),
                 ("How do animals help plants?",
                  "they " + key("spread (disperse) seeds") + " and make the soil " + key("fertile") + " with their waste"),
                 ("How do plants help animals?",
                  "they give " + key("food, shelter and shade")))),
        tip("Harmony:", "animals and plants depend on each other, and we depend on both.")))
    s.append(card(2, "What we get from plants and animals", "76 and 77",
        answers((("What do we get from plants?",
                  key("fruit, wood, shade, medicine, fibre") + " for clothes, fresh air and shelter for animals"),
                 ("What do we get from cows, buffaloes and goats?",
                  key("milk") + " and loving company"),
                 ("Why do we treat these animals with kindness?",
                  "because they " + key("give us so much") + ", so we respect and care for them"))),
        tip("We need each other:", "we give animals and plants care, food and shelter, and we depend on them for food, shelter, clothing and company.")))
    s.append(card(3, "Animals by their legs", "82",
        answers((("Animals with two legs", key("birds") + " - hen, pigeon, crow, sparrow"),
                 ("Animals with four legs", key("cow, dog, cat, goat")),
                 ("Animals with six legs", key("insects") + " - ant, housefly, grasshopper"),
                 ("Animals with eight legs", "a " + key("spider")))),
        tip("Count the legs:", "counting legs is one easy way to sort animals into groups.")))
    s.append(card(4, "A true story - the Grey Wagtails", "83",
        answers((("Which birds visit Valparai (Tamil Nadu) in winter?",
                  key("Grey Wagtails") + " (Vaalatti kuruvi), which come from the mountains"),
                 ("How do the children welcome them?",
                  "they put up " + key("welcome posters") + " and share sweets"),
                 ("How do squirrels accidentally plant trees?",
                  "they " + key("bury nuts and forget") + " where they hid them, and new trees grow"))),
        tip("Kindness to all:", "it is important to be kind to every living being and care for them.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Here comes the rain!", "86 to 89",
        answers((("Riddle: what comes down, but never goes up?",
                  key("Rain")),
                 ("Where does the rainwater go?",
                  "it " + key("soaks into the soil") + ", collects in puddles, ponds and lakes, or flows into streams, rivers and the sea"),
                 ("Where does the water in our wells come from?",
                  "from water stored " + key("underground") + ", between the rocks and the soil"))),
        tip("Under the soil:", "rainwater that sinks into the soil refills our underground water and helps plants grow.")))
    s.append(card(2, "How water reaches our homes", "90 and 91",
        answers((("Name some sources of water",
                  key("streams, rivers, ponds, lakes, wells") + " and groundwater"),
                 ("How does tap water reach the house?",
                  "through " + key("pipes") + ", often from a " + key("storage tank") + " on the roof"),
                 ("How is water drawn from a well?",
                  "using a " + key("pulley, a hand pump or an electric pump")))),
        tip("Say thank you:", "remember the people who bring us water from taps, wells, rivers or tankers.")))
    s.append(card(3, "Storing and saving water", "93 to 95",
        answers((("Why do people store water?",
                  "because we do " + key("not always get running water")),
                 ("Name some vessels used to store water",
                  key("clay pot, surahi, steel, brass or copper pot") + ", and plastic bucket or bottle"),
                 ("How can we save this precious gift?",
                  key("reduce") + " our use, " + key("reuse") + " wastewater for plants or flushing, and not add too much soap or chemicals"))),
        tip("Water is life:", "water is precious - we should not waste even a drop.")))
    s.append(card(4, "A birdbath for the summer", "96 and 97",
        answers((("What is a birdbath?",
                  "a " + key("shallow plate of water") + " kept for birds to drink from and cool down"),
                 ("How can we make it safe for birds and insects?",
                  "put in some " + key("stones and small pebbles") + " for them to perch on, and change the water often"))),
        own("Draw your own birdbath and write the names of the birds and insects that come to drink from it.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "The story of Shirin the runner", "101 to 103",
        answers((("Why did Shirin fall sick though she practised a lot?",
                  "she ate " + key("only rice and potatoes") + " - she needed a variety of food"),
                 ("What is a balanced diet?",
                  "eating " + key("many kinds of food") + " - vegetables, fruits, grains, pulses and nuts"),
                 ("Which food is always good to eat?",
                  "food " + key("cooked at home")))),
        tip("Eat a variety:", "different foods give the body different things it needs to be strong and healthy.")))
    s.append(card(2, "The parts of plants we eat", "106 and 107",
        answers((("Roots we eat", key("carrot, radish, beetroot")),
                 ("Leaves we eat", key("spinach (palak), methi, cabbage, coriander")),
                 ("Fruits we eat", key("apple, guava, mango, sapota")),
                 ("Stems we eat", key("potato, ginger, onion, bamboo shoots")),
                 ("Seeds we eat", key("grains, pulses and dry fruits")))),
        tip("One plant, many parts:", "we eat different parts of different plants - roots, stems, leaves, fruits and seeds.")))
    s.append(card(3, "Food, drinks and a puzzle", "105 to 107",
        answers((("Food we get from animals",
                  key("milk, curd, ghee, paneer, honey and eggs")),
                 ("Why do we drink more in summer, and what?",
                  "we " + key("sweat and lose water") + ", so we drink " + key("nimbu pani, buttermilk, aam panna and coconut water")),
                 ("Puzzle: two ingredients that come from neither plants nor animals",
                  key("salt and water")))),
        tip("Six tastes:", "food can be sweet, spicy, astringent, sour, salty and bitter - the chhappan bhog has all six.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Clean and healthy habits", "110",
        answers((("How many times a day should we brush our teeth?",
                  key("twice") + " - once after waking up and once before going to bed"),
                 ("When must we wash our hands with soap?",
                  "after using the " + key("toilet") + " and after coming home from " + key("outside")),
                 ("How much sleep and water do we need each day?",
                  "at least " + key("8 hours of sleep") + " and " + key("6-8 glasses of water")))),
        tip("Good routine:", "clean habits every day keep our body free from germs and disease.")))
    s.append(card(2, "Old ways of keeping clean", "111 to 113",
        answers((("What is datun?",
                  "cleaning the teeth with " + key("twigs") + " of neem, babool or karanj"),
                 ("How did the neem and babool twigs taste to Moyna?",
                  "the neem twig was " + key("bitter") + ", but the babool twig tasted " + key("better")),
                 ("Which natural things were used to wash hair?",
                  key("reetha and shikakai")),
                 ("How do animals keep themselves clean?",
                  "monkeys " + key("groom each other") + " and birds clean their feathers with their " + key("beaks")))),
        tip("Nature's cleaners:", "many traditional, eco-friendly cleaners come from plants, like neem, reetha and lemon peels.")))
    s.append(card(3, "Exercise and playing safely", "113 to 117",
        answers((("Why is exercise good for us?",
                  "it makes the " + key("heart work harder") + " and keeps the body fit and strong"),
                 ("Which places are safe to play?",
                  "a " + key("park") + " and a " + key("schoolground")),
                 ("Which places are unsafe to play?",
                  "a " + key("busy road") + ", a " + key("construction site") + " and a " + key("roof without railings")))),
        tip("Stay safe:", "pay attention to your surroundings while playing, and choose a safe place.")))
    s.append(card(4, "Games puzzle and stranger safety", "116 and 118",
        answers((("The games hidden in the 'I Spy' puzzle",
                  key("badminton, basketball, cricket, football, gymnastics, hockey, kabaddi, kho-kho, tennis") + " and volleyball"),
                 ("A stranger offers you sweets or a ride. What should you do?",
                  "say " + key("'No, thank you'") + " politely and do " + key("not go with them")))),
        tip("With a trusted adult:", "in public, do not talk to or go with strangers unless a parent or trusted adult is with you.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "What things are made of", "124 and 125",
        answers((("The table and chair are made of ___",
                  key("wood") + " (which comes from trees)"),
                 ("The door hinges and nails are made of ___",
                  key("metal")),
                 ("The windowpanes and the light bulb are made of ___",
                  key("glass")),
                 ("Where do metals come from?",
                  "they are dug out of the Earth from rock called " + key("ore")))),
        tip("Look around:", "everything around us is made of some material - wood, metal, glass, plastic, clay and more.")))
    s.append(card(2, "See-through or not?", "126 and 127",
        answers((("Transparent", "you can " + key("see through it clearly") + " (glass, water)"),
                 ("Translucent", "you can " + key("see through it only partly")),
                 ("Opaque", "you " + key("cannot see through it at all") + " (wood)"),
                 ("Glass is mostly made of ___", key("sand")))),
        tip("Never stare at the sun:", "do not look at the sun through any object or directly - it harms the eyes.")))
    s.append(card(3, "Solids, liquids and gases", "131 and 132",
        answers((("Solid", "it " + key("keeps its shape") + " - stone, spoon, ice, bottle"),
                 ("Liquid", "it " + key("flows") + " and takes the shape of its vessel - water, ink, honey"),
                 ("Gas", "it " + key("floats in and out") + " - air, smoke, steam"))),
        tip("Why walls are solid:", "we build walls from solid things like brick and stone because they keep their shape; water would just flow away.")))
    s.append(card(4, "Natural, artificial and a matching game", "133 and 134",
        answers((("Natural things", "made by " + key("nature") + " - tree, bird, rock, water, air"),
                 ("Artificial things", "made by " + key("people") + " - clothes, shoes, table"),
                 ("Match: a glass used in spectacles", key("Transparent")),
                 ("Match: a lamp shade made of paper", key("Translucent")),
                 ("Match: a plate", key("Opaque")))),
        tip("Two kinds of natural things:", "natural things may be alive (plants, animals) or not alive (rocks, water, air).")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "How a potter makes a pot", "136 and 137",
        steps((("\U0001FAA3", "Wet the clay and knead it like dough"),
               ("\U0001F3FA", "Shape it on the spinning stone wheel"),
               ("☀️", "Dry the shaped pot"),
               ("\U0001F525", "Bake it hard in the kiln")), arrows=True),
        answers((("What is a kiln?",
                  "the potter's " + key("oven") + ", where pots are baked"),
                 ("Why is the pot baked in a kiln?",
                  "the fire makes it " + key("hard and strong") + " so it is ready to use"))),
        tip("A potter makes:", "pots, piggy banks (gullak), kulhads, birdbaths and even statues - all from clay.")))
    s.append(card(2, "Patterns in nature", "139 and 140",
        answers((("Where do artists get ideas for their patterns?",
                  "from " + key("nature")),
                 ("Name some animals that have patterns",
                  key("leopard") + " (spots), " + key("zebra and tiger") + " (stripes), peacock, butterfly and fish"))),
        tip("Patterns everywhere:", "we see patterns on leaves, on animals, and in the art people make.")))
    s.append(card(3, "Bricks and houses", "142 to 145",
        answers((("How are bricks made?",
                  "from " + key("mud") + " shaped in " + key("moulds") + " and then baked hard in a kiln"),
                 ("What are bricks used for?",
                  "building " + key("houses, schools and hospitals")),
                 ("What are houses made of?",
                  key("bricks and cement") + "; some are mud houses made of grass, wood and " + key("cow dung") + ", which keep the house cool and keep insects out"))),
        tip("Mud houses:", "in warm areas, mud houses stay cool inside and are better for the environment.")))
    s.append(card(4, "Safety first", "146",
        answers((("What safety gear does a builder wear?",
                  "a " + key("helmet with a strap") + ", a " + key("safety vest") + " and " + key("sturdy footwear")),
                 ("Which brick wall is sturdier - bricks stacked in line, or overlapping?",
                  "the " + key("overlapping") + " wall is sturdier; a straight stack falls more easily when pushed"))),
        tip("Rules keep us safe:", "there are safety rules at a construction site, at home and at school - following them keeps us safe.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "How waste is created", "150 to 152",
        answers((("Name some of the waste we create every day",
                  key("peels, paper, old clothes, bottles, tins") + ", plastic wrappers and pencil shavings"),
                 ("Why is waste a problem?",
                  "animals can " + key("die eating plastic") + ", burning plastic makes " + key("harmful gases") + ", and garbage spreads " + key("disease") + " through mosquitoes and germs"),
                 ("When is National Cleanliness Day?",
                  key("30 January")))),
        tip("It is in our hands:", "each one of us has to learn to manage our own waste.")))
    s.append(card(2, "The three rules - Reduce, Reuse, Recycle", "153 to 155",
        answers((("Reduce", "create " + key("less waste") + " - use a cloth bag instead of plastic and buy only what you need"),
                 ("Reuse", "use things " + key("again") + " - make quilts from old sarees, and reuse paper and bottles"),
                 ("Recycle", "make " + key("new things") + " from old metal, glass, plastic or paper"))),
        tip("Want not, waste not:", "the less we buy and throw away, the less waste we create.")))
    s.append(card(3, "Green dustbin and blue dustbin", "158 and 159",
        answers((("What goes in the GREEN dustbin?",
                  key("wet waste") + " - leaves, fruit peels, vegetable waste and eggshells; these rot and become compost for plants"),
                 ("What goes in the BLUE dustbin?",
                  key("dry waste") + " - metal, glass, plastic and paper; these can be recycled into new things"))),
        tip("Zero-waste places:", "villages like Silluk and Chhota Narena and cities like Indore and Mysuru keep clean by sorting and recycling their waste.")))
    s.append(card(4, "Sort the waste", "159",
        answers((("Plastic bottles, light bulbs, paper, plastic milk packets, cloth",
                  "go in the " + key("blue (dry)") + " dustbin"),
                 ("Leaves, onion peels, rotten fruit, eggshells",
                  "go in the " + key("green (wet)") + " dustbin"))),
        tip("Swachh Bharat:", "sorting waste correctly helps keep our home, school, city and country clean.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Family and Friends.pdf",
         title="Family and Friends", unit="Our Wondrous World &middot; Our Families and Communities", build=ch1),
    dict(number=2, file="02 - Going to the Mela.pdf",
         title="Going to the Mela", unit="Our Wondrous World &middot; Our Families and Communities", build=ch2),
    dict(number=3, file="03 - Celebrating Festivals.pdf",
         title="Celebrating Festivals", unit="Our Wondrous World &middot; Our Families and Communities", build=ch3),
    dict(number=4, file="04 - Getting to Know Plants.pdf",
         title="Getting to Know Plants", unit="Our Wondrous World &middot; Life Around Us", build=ch4),
    dict(number=5, file="05 - Plants and Animals Live Together.pdf",
         title="Plants and Animals Live Together", unit="Our Wondrous World &middot; Life Around Us", build=ch5),
    dict(number=6, file="06 - Living in Harmony.pdf",
         title="Living in Harmony", unit="Our Wondrous World &middot; Life Around Us", build=ch6),
    dict(number=7, file="07 - Water — A Precious Gift.pdf",
         title="Water — A Precious Gift", unit="Our Wondrous World &middot; Gifts of Nature", build=ch7),
    dict(number=8, file="08 - Food We Eat.pdf",
         title="Food We Eat", unit="Our Wondrous World &middot; Gifts of Nature", build=ch8),
    dict(number=9, file="09 - Staying Healthy and Happy.pdf",
         title="Staying Healthy and Happy", unit="Our Wondrous World &middot; Gifts of Nature", build=ch9),
    dict(number=10, file="10 - This World of Things.pdf",
         title="This World of Things", unit="Our Wondrous World &middot; Things Around Us", build=ch10),
    dict(number=11, file="11 - Making Things.pdf",
         title="Making Things", unit="Our Wondrous World &middot; Things Around Us", build=ch11),
    dict(number=12, file="12 - Taking Charge of Waste.pdf",
         title="Taking Charge of Waste", unit="Our Wondrous World &middot; Things Around Us", build=ch12),
]
