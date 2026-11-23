"""Class 4 The World Around Us — "Our Wondrous World" (English): solution cards.

Same house style as the Class 2 modules (class2_maths_en / class2_english). Every
answer is based on the official NCERT chapter pages (deev1 series, Reprint
2026-27) that were downloaded and read. Conceptual questions are answered in the
book's own words; items that depend on the child's own observation, drawing or
locality are marked as own / "look at your book" instead of inventing specifics.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "What is a community?", "4 and 5",
        do("\U0001F3D8️", "Think about the shared places in your locality."),
        answers((("Why is it important to have parks, schools, hospitals and bus stops nearby?",
                  "they are " + key("public places") + " everyone shares — for playing, learning, getting well and travelling"),
                 ("What are public places used for?", key("playing, relaxing and meeting others")),
                 ("How can you keep these places clean and safe?",
                  "do not litter, " + key("throw waste in bins") + ", save water and care for the plants and benches"))),
        tip("A community:", "is the people and the shared places around them — we all depend on one another.")))
    s.append(card(2, "Van Mahotsav — the tree festival", "6",
        do("\U0001F333", "Read the 'Do you know?' box about Van Mahotsav."),
        answers((("What is Van Mahotsav?", "the " + key("Tree Planting Festival")),
                 ("When is it celebrated?", key("1 to 7 July") + ", during the rainy season"),
                 ("Why do people plant trees on this day?",
                  "to " + key("protect the environment") + " and make the earth greener"))),
        tip("Why plant in the rains:", "young saplings get plenty of water, so they grow well.")))
    s.append(card(3, "People who help the locality", "7 and 8",
        do("\U0001F9F0", "Match each job to the worker and the tool they use."),
        answers((("Who mends a wall with bricks and cement?", "a " + key("mason") + ", using a trowel"),
                 ("Who brings saplings and plants them?", "a " + key("gardener") + ", from a plant nursery"),
                 ("Who fixes benches, and who repairs a street light?",
                  "a " + key("carpenter") + " fixes benches; an " + key("electrician") + " repairs the light"))),
        tip("Every job matters:", "a locality works only when many different people do their part.")))
    s.append(card(4, "Guess the public place", "14 and 15",
        do("\U0001F9E9", "Solve each riddle about a public place."),
        answers((("Buses come and buses go, to places high and low — what am I?", "a " + key("bus stop")),
                 ("I keep letters with stamps and parcels; write a note and drop it in — what am I?",
                  "a " + key("post office")),
                 ("Full of colours and sounds, where people shop and meet, with fruits and vegetables — what am I?",
                  "a " + key("market")),
                 ("Swings and slides, laughter and play — what is my name?", "a " + key("park"))),),
        tip("Read the clues:", "the words in the riddle point to the main work the place does.")))
    s.append(card(5, "Working together", "9 to 13",
        do("\U0001F91D", "Recall how communities helped one another."),
        answers((("How did the people of Kanker cross the overflowing river?",
                  "they built a strong " + key("bamboo bridge") + " together in just two days"),
                 ("What happens to banana leaves buried in a pit after the feast?",
                  "they become " + key("manure") + " and improve the soil"),
                 ("In Sikkim, what are the farming helpers who join at harvest time called?", key("Khetala")))),
        tip("Togetherness:", "when people help one another, hard work becomes easy and joyful.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The post office and letters", "18 and 19",
        do("\U0001F4EE", "Follow a letter's journey."),
        answers((("Where do you drop a letter to send it?", "in a " + key("postbox")),
                 ("Who carries letters to the post office?", "the " + key("postman")),
                 ("What does the post office do with the letters?",
                  "it " + key("sorts them by region") + " and sends them to their destinations"))),
        tip("Post offices:", "do much more than letters — money orders, parcels and other services too.")))
    s.append(card(2, "How communication changed", "19 and 20",
        do("\U0001F4F1", "See how people shared news over time."),
        answers((("How did people communicate long, long ago?",
                  "with " + key("drumbeats and rock carvings") + ", then messengers and pigeons"),
                 ("What inventions came later?", key("letters, telegram, telephone, radio and television")),
                 ("How do we communicate today?",
                  "with " + key("mobile phones and the internet") + " — in seconds"))),
        tip("Faster each time:", "every new invention made sharing news quicker and easier.")))
    s.append(card(3, "Travelling around the city", "21 and 22",
        do("\U0001F687", "Look at the modern ways to travel."),
        answers((("What are the high roads that carry vehicles above busy crossings?", key("flyovers")),
                 ("Which fast train runs in big cities?", "the " + key("metro train")),
                 ("What is one problem these changes bring?",
                  "many " + key("trees, birds and animals") + " lose their homes — so we must plant trees"))),
        tip("Balance:", "we can build and still protect nature by planting trees and caring for animals.")))
    s.append(card(4, "Banks, money and saving", "24 to 26",
        do("\U0001F3E6", "Learn why we keep money in a bank."),
        answers((("What does ATM stand for?", key("Automated Teller Machine")),
                 ("Why do we keep money in a bank?",
                  "to keep it " + key("safe") + " and to " + key("save") + " for future needs"),
                 ("How did people trade before money was invented?",
                  "by the " + key("barter system") + " — exchanging goods, like wheat for milk"))),
        tip("Saving:", "putting money aside today helps us meet our needs tomorrow.")))
    s.append(card(5, "Directions and maps", "27 and 28",
        do("\U0001F9ED", "Find your way using directions and landmarks."),
        answers((("How do you find the East direction?", "it is where the " + key("Sun rises")),
                 ("On a map, which way is North?", key("upwards") + " (South is down, East right, West left)"),
                 ("What helps you find a place easily?", key("landmarks") + ", like a park, hospital or bus stop"))),
        tip("Reading a map:", "North up, South down, East right, West left — the rising Sun shows East.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Safety rules in a forest", "37",
        do("\U0001F6A6", "Remember the DOs and DON'Ts of a nature trail."),
        answers((("Should you feed or tease the animals?", key("No") + " — never feed, tease or harm them"),
                 ("Can you bring polythene bags or throw garbage in the forest?",
                  key("No") + " — keep the forest clean and bring nothing harmful"),
                 ("Why are these rules important?",
                  "to keep both " + key("you and the animals safe") + " and the forest unspoilt"))),
        tip("Be a kind visitor:", "a forest is the animals' home, so we must not disturb it.")))
    s.append(card(2, "Birds and their beaks", "44 and 45",
        do("\U0001F99C", "See how a bird's beak suits its food."),
        answers((("Why is the hornbill named so?", "it has a " + key("horn-like headgear") + " on its forehead"),
                 ("How does an eagle catch its prey?", "with a " + key("sharp, curved beak and sharp claws")),
                 ("How does a sunbird feed?", "with a " + key("long beak") + " to drink nectar from flowers"))),
        tip("Beaks tell us:", "we can guess what a bird eats by looking at its beak and claws.")))
    s.append(card(3, "Animals of land and water", "42 and 48",
        do("\U0001F422", "Match each water animal to its special feature."),
        answers((("What helps a fish swim?", key("fins")),
                 ("What helps a turtle?", "a strong " + key("shell") + " and " + key("webbed feet")),
                 ("A gharial is a kind of crocodile with what?",
                  "a " + key("long, narrow, pointed snout") + " to catch fish"),
                 ("Which animal can live both on land and in water?", "a " + key("frog")))),
        tip("Special features:", "each animal's body is suited to where it lives and what it eats.")))
    s.append(card(4, "Tiny animals — insects", "49",
        do("\U0001F41C", "Look closely at an insect's body."),
        answers((("How many pairs of legs does an insect have?", key("three pairs") + " (six legs in all)"),
                 ("What do its antennae do?", "they " + key("sense its surroundings")),
                 ("Name a few insects you might see.",
                  key("ants, bees, beetles, flies, butterflies and grasshoppers")))),
        tip("Insects:", "have three pairs of legs, one pair of antennae and sometimes two pairs of wings.")))
    s.append(card(5, "The Web of Life", "51 to 54",
        do("\U0001F578️", "Discover how all living things are linked."),
        answers((("What are the lines on a leaf called?", key("veins")),
                 ("What does the 'Web of Life' game show?",
                  "that all living things are " + key("connected") + " and depend on one another"),
                 ("What happens if one part of the web disappears?",
                  "the whole web " + key("weakens") + " — like a tiger left with no deer to eat"))),
        tip("Vasudhaiva Kutumbakam:", "the whole world is one family; every plant and animal has a role.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Houses and art from nature", "58 to 60",
        do("\U0001F3E1", "See how the village uses materials from nature."),
        answers((("What natural materials are the village houses made of?", key("clay, hay and cow dung")),
                 ("What is the Palash tree also called?",
                  "the " + key("flame of the forest") + " (Kesuda in Gujarat)"),
                 ("What is Gond art?",
                  "painting on walls with " + key("natural colours") + ", showing trees, animals and birds"))),
        tip("Natural homes:", "houses of clay and cow dung stay cool and are kind to the earth.")))
    s.append(card(2, "Storing grain the natural way", "61",
        do("\U0001FAB4", "Learn how grain is kept safe without chemicals."),
        answers((("How are the earthen pots protected inside?", "they are lined with " + key("neem leaves")),
                 ("How are the bamboo baskets coated outside?", "with " + key("cow dung")),
                 ("Why is this done?", "to keep the stored grain " + key("safe from insects and pests")))),
        tip("Old wisdom:", "neem and cow dung keep pests away, so the grain stays good for long.")))
    s.append(card(3, "Natural dye and neem", "60 and 63",
        do("\U0001F33F", "Make colours and medicine from plants."),
        answers((("Name a few things used to make a natural dye.",
                  key("beetroot, hibiscus and marigold") + ", boiled in water"),
                 ("What keeps mosquitoes away naturally?", key("neem oil") + " rubbed on hands and feet"),
                 ("Who are the Jenu Kurubas?",
                  "a tribe of " + key("Karnataka") + " who sing to apologise to the bees while taking honey"))),
        tip("Respect for nature:", "the Jenu Kurubas thank the bees — a lovely way to value nature.")))
    s.append(card(4, "Caring for nature", "65 to 67",
        do("\U0001F331", "List ways to protect plants and animals."),
        answers((("Name two ways to care for plants and animals.",
                  key("plant trees") + " and " + key("keep food and water for birds")),
                 ("What are Sacred Groves?", "small patches of " + key("forest protected by local communities")),
                 ("What happens if we overuse wood from nature?", "our " + key("forests deplete") + " (shrink)"))),
        tip("Use wisely:", "nature gives us food, water and air — we must not waste or overuse it.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The six tastes (Shad Rasa)", "73 and 74",
        do("\U0001F35B", "Taste the dish with all six flavours."),
        answers((("What are the six tastes?", key("sweet, sour, salty, pungent, bitter and astringent")),
                 ("What is this group of six tastes called in Ayurveda?", key("Shad Rasa")),
                 ("Name the traditional dish made with all six tastes.",
                  key("Ugadi Pachadi") + ", from the southern states"))),
        tip("Balance of tastes:", "a meal with all six tastes, in the right measure, is enjoyable and healthy.")))
    s.append(card(2, "The three food groups", "76 and 77",
        do("\U0001F957", "Sort foods by the work they do in the body."),
        answers((("Which foods give us energy?", key("rice, potato, wheat, banana, ghee and oil")),
                 ("Which foods build the body?", key("pulses, milk, eggs, fish, meat and nuts")),
                 ("Which foods protect us from diseases?",
                  key("fruits and vegetables") + ", like carrot, orange and spinach"))),
        tip("Eat a variety:", "no single food has everything, so we need all three groups each day.")))
    s.append(card(3, "Millets and junk food", "74 and 78",
        do("\U0001F33E", "Choose healthy food over junk food."),
        answers((("Name some millets — the 'super food'.", key("jowar, bajra, jau and ragi")),
                 ("What is junk food?",
                  "food high in " + key("oil, salt and sugar") + ", like chips, burgers and soft drinks"),
                 ("Which is better — fresh home food or packaged food?", key("fresh home-cooked food")))),
        tip("Say no to junk:", "too much oil, salt and sugar is not good for the body.")))
    s.append(card(4, "Water and cooking", "80 and 81",
        do("\U0001F4A7", "Know why water and good cooking matter."),
        answers((("Why is water important for the body?",
                  "it helps " + key("digest food") + " and removes waste through urine, sweat and faeces"),
                 ("Name some ways to cook food.", key("steaming, boiling, roasting, grilling, frying and baking")),
                 ("What cooks food using sunlight and makes no smoke?", "a " + key("solar cooker")))),
        tip("A balanced plate:", "most protective foods, then body-building foods, then some energy foods.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Journey of the grains", "86 to 88",
        do("\U0001F33E", "Follow a grain from the farm to your plate."),
        answers((("Where does a grain's journey begin and end?",
                  "from a " + key("seed on the farm") + " to the " + key("food on our plate")),
                 ("Who makes this long journey possible?", key("farmers, sellers and animals")),
                 ("Which parts of nature help a grain grow?", key("water, soil and sunlight"))),),
        tip("Be thankful:", "many people, animals and parts of nature work hard to bring us each grain.")))
    s.append(card(2, "What helps a grain grow?", "88",
        do("✔️", "Tick the things that help a grain on its journey."),
        answers((("Does soil help a grain grow?", key("Yes") + " — it holds the roots and gives food"),
                 ("Does an earthworm help?", key("Yes") + " — it loosens and enriches the soil"),
                 ("Do air, water and the farmer help?", key("Yes")),
                 ("Do a stone, fire or a tiger help?", key("No"))),),
        tip("Helpers of the grain:", "soil, air, water, the farmer and the earthworm all play a part.")))
    s.append(card(3, "Mindful eating", "91 and 92",
        do("\U0001F95C", "Eat slowly and notice every bite."),
        answers((("What does your tongue do while you eat?", "it " + key("tastes") + " the food"),
                 ("What do your teeth do to the food?", "they " + key("chew and break") + " it"),
                 ("What is mindful eating?",
                  "eating " + key("slowly and with full attention") + ", enjoying every bite"))),
        tip("Why mindful eating:", "it helps us enjoy food, make healthier choices and waste less.")))
    s.append(card(4, "Exercise, sleep and safety", "95 to 99",
        do("\U0001F938", "Keep the body strong, rested and safe."),
        answers((("Name some ways to keep the body strong.", key("running, jumping, cycling, skipping and yoga")),
                 ("Why does the body need sleep?", "good sleep " + key("takes away tiredness") + " and makes us fresh"),
                 ("What should you do about an unsafe touch?",
                  "say " + key("No") + " firmly and tell a " + key("trusted adult") + ", like a parent or teacher"))),
        tip("Stay safe:", "if any touch feels uncomfortable, it is always okay to say No and tell someone you trust.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Spinning things", "105 to 108",
        do("\U0001FA99", "Spin objects and notice what happens."),
        answers((("Name some things that spin well.", key("coins, bangles and tops")),
                 ("Where should a spinner's hole be so it spins upright?", "at the " + key("centre")),
                 ("How does a square card look while it is spinning?", "it appears " + key("circular")))),
        tip("Balance:", "a spinner that looks the same from all sides stays upright and spins well.")))
    s.append(card(2, "The charkha and the top", "108 and 109",
        do("\U0001F9F5", "Meet some famous spinning things."),
        answers((("What is a charkha (spinning wheel) used for?",
                  "to twist cotton fibre into " + key("thread")),
                 ("Who used the charkha to make handmade cloth?", key("Mahatma Gandhi")),
                 ("What is a popular wooden Indian spinning top called?", key("lattu")))),
        tip("Spinning around us:", "ceiling fans and the potter's wheel also spin.")))
    s.append(card(3, "Floating and sinking", "110 and 111",
        do("\U0001FAA3", "Guess, then check what floats and what sinks."),
        answers((("Does a heavy iron nail float or sink?", key("sink")),
                 ("Does a light leaf float or sink?", key("float")),
                 ("Is floating decided only by how heavy a thing is?",
                  key("No") + " — the shape matters too"))),
        tip("Not just weight:", "some heavy things can float and some light things can sink.")))
    s.append(card(4, "Shape changes everything", "112 and 116",
        do("\U0001F6F6", "See how shape decides floating and sinking."),
        answers((("Aluminium foil spread out or shaped like a cup —", "it " + key("floats")),
                 ("The same foil pressed into a tight ball —", "it " + key("sinks")),
                 ("Which of these float: cork, coin, leaf, marble?",
                  key("cork and leaf") + " float; the coin and marble sink"))),
        tip("Try it:", "by changing an object's shape we can make it float or sink.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Paper comes from trees", "118 and 122",
        do("\U0001F4F0", "Learn where paper comes from."),
        answers((("What is paper made from?", key("trees") + " (from wood pulp)"),
                 ("Why does recycling paper help?", "it " + key("saves trees") + ", water and energy"),
                 ("Name an earth-friendly material that can be used to make paper.", key("banana fibre")))),
        tip("Use paper wisely:", "making paper needs many trees, so we should use only as much as we need.")))
    s.append(card(2, "Make recycled paper", "119",
        do("\U0001F9FB", "Follow the steps to recycle old paper."),
        answers((("What do you soak with the torn newspaper?",
                  key("fenugreek (methi) seeds") + ", used as a binder"),
                 ("How long do you leave it to soak?", key("overnight")),
                 ("After blending into a paste, what do you do?",
                  "spread it into thin sheets and let it " + key("dry")))),
        tip("Binder:", "the fenugreek seeds help the paper paste stick together.")))
    s.append(card(3, "Colours and kinds of paper", "120 and 123",
        do("\U0001F3A8", "Colour paper naturally and learn its kinds."),
        answers((("What colour does turmeric give?",
                  key("yellow") + " (spinach gives green, beetroot gives pink-red)"),
                 ("Why is tissue paper used for cleaning?", "it is " + key("thin, soft and absorbs water")),
                 ("Why is cardboard used to make boxes?", "it is " + key("thick and hard")),
                 ("What helps visually challenged people read by touch?", key("Braille")))),
        tip("Right paper, right use:", "each kind of paper suits a different job.")))
    s.append(card(4, "The 5 Rs of waste", "124 and 125",
        do("♻️", "Reduce waste with the 5 Rs."),
        answers((("What are the 5 Rs of waste management?",
                  key("Refuse, Reduce, Reuse, Repurpose and Recycle")),
                 ("Saying no to a plastic straw is which R?", key("Refuse")),
                 ("Giving your old books to younger students is which R?", key("Reuse")),
                 ("Painting an old bottle to use as a flower vase is which R?", key("Repurpose")))),
        tip("Small changes:", "the 5 Rs save resources and reduce the pollution caused by waste.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "The plains — Amritsar, Punjab", "132 to 134",
        do("\U0001F33E", "Explore life in the fertile plains."),
        answers((("What is the soil of the plains like?", key("rich and fertile") + ", good for farming"),
                 ("Name a famous food of Punjab.",
                  key("makki di roti and sarson da saag") + ", with a glass of lassi"),
                 ("Which famous Gurudwara is in Amritsar?",
                  "the " + key("Golden Temple") + " (Sri Harmandir Sahib), with its free langar"))),
        tip("The plains:", "flat, fertile land means farming is the main work here.")))
    s.append(card(2, "The desert — Rajasthan", "136 to 138",
        do("\U0001F42A", "Discover how life survives in the sand."),
        answers((("What is a desert like?", key("dry, with very little rainfall")),
                 ("How does a cactus survive there?", "it " + key("stores water in its stem")),
                 ("Why is the camel called the 'ship of the desert'?",
                  "it can travel far across sand on " + key("very little water")),
                 ("Which golden sandstone fort stands in the desert?", key("Jaisalmer Fort")))),
        tip("Desert life:", "plants, animals and people here are all suited to little water.")))
    s.append(card(3, "The coast — Puri, Odisha", "139 to 143",
        do("\U0001F3D6️", "See life beside the sea."),
        answers((("How do many coastal people earn a living?", "by " + key("fishing")),
                 ("Which sea shell is blown during pooja?", "the " + key("shankh") + " (conch shell)"),
                 ("Which grand chariot festival is held at Puri?",
                  "the " + key("Rath Yatra") + " at the Jagannath Temple"),
                 ("Which strong storms often hit the coast?", key("cyclones")))),
        tip("The coast:", "the sea shapes the food, work and festivals of the people who live by it.")))
    s.append(card(4, "The mountains — Sikkim", "144 to 148",
        do("⛰️", "Climb up to life in the cold mountains."),
        answers((("What is the mountain weather like?", key("cold") + ", with snow-capped peaks"),
                 ("Name a Sikkimese food.", key("thukpa and sel roti")),
                 ("Which animal is used for travel in the mountains?", "the " + key("yak")),
                 ("Why do mountain houses have slanting roofs?", "so " + key("rain and snow slide off") + " easily"))),
        tip("Land shapes life:", "the landform decides what people eat, wear, build and celebrate.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The Sun in the sky", "153 and 154",
        do("☀️", "Watch the Sun's journey across the sky."),
        answers((("Which is the brightest object in the sky?", "the " + key("Sun")),
                 ("Where does the Sun appear to rise and to set?",
                  "it rises in the " + key("East") + " and sets in the " + key("West")),
                 ("Why can we not see the stars in the daytime?",
                  "the Sun is " + key("so bright") + " that the other stars cannot be seen"))),
        tip("The Sun:", "it gives us light and heat, and seems to travel from east to west each day.")))
    s.append(card(2, "Shadows through the day", "155 to 157",
        do("\U0001F526", "Explore how a shadow changes."),
        answers((("When is your shadow long?", "in the " + key("morning and evening") + ", when the Sun is low"),
                 ("When is your shadow short?", "at " + key("noon") + ", when the Sun is almost overhead"),
                 ("Move an object closer to the light — the shadow becomes", key("bigger")),
                 ("If the direction of the light changes, what happens to the shadow?",
                  "its " + key("direction changes") + " too"))),
        tip("A shadow:", "forms when an object blocks the light; its size and direction depend on the light.")))
    s.append(card(3, "Telling time by shadows", "158",
        do("\U0001F555", "Find out how shadows once told the time."),
        answers((("What device tells the time using a shadow?", "a " + key("sundial")),
                 ("Who built the Jantar Mantar?", key("Raja Jai Singh") + " of Jaipur"),
                 ("What is its accurate sundial called?", key("Samrat Yantra")))),
        tip("Ancient clocks:", "long ago, people read the moving shadow of a sundial to tell the time.")))
    s.append(card(4, "The Moon and the stars", "159 to 162",
        do("\U0001F319", "Learn why the Moon changes shape."),
        answers((("What is the full, round Moon called?", key("Poornima") + " (full Moon)"),
                 ("What is the night with no Moon called?", key("Amavasya") + " (new Moon)"),
                 ("On which day is Diwali celebrated?", "on the day of " + key("no Moon") + " (new Moon)"),
                 ("When did India's Vikram Lander reach the Moon?", key("23 August 2023")))),
        tip("The changing Moon:", "its shape helped ancient people count days and make the first calendars.")))
    s.append(card(5, "A sky riddle", "163",
        do("\U0001F9E9", "Solve the riddle from the chapter."),
        answers((("Only one colour, but not one size, appears with light, looks very nice — what is it?",
                  "a " + key("shadow")),),),
        tip("Why a shadow:", "it has no colour of its own, changes size, and needs light to appear.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Living Together.pdf",
         title="Living Together", unit="Our Wondrous World &middot; Our Community", build=ch1),
    dict(number=2, file="02 - Exploring Our Neighbourhood.pdf",
         title="Exploring Our Neighbourhood", unit="Our Wondrous World &middot; Our Community", build=ch2),
    dict(number=3, file="03 - Nature Trail.pdf",
         title="Nature Trail", unit="Our Wondrous World &middot; Life Around Us", build=ch3),
    dict(number=4, file="04 - Growing up with Nature.pdf",
         title="Growing up with Nature", unit="Our Wondrous World &middot; Life Around Us", build=ch4),
    dict(number=5, file="05 - Food for Health.pdf",
         title="Food for Health", unit="Our Wondrous World &middot; Health and Well-being", build=ch5),
    dict(number=6, file="06 - Happy and Healthy Living.pdf",
         title="Happy and Healthy Living", unit="Our Wondrous World &middot; Health and Well-being", build=ch6),
    dict(number=7, file="07 - How Things Work.pdf",
         title="How Things Work", unit="Our Wondrous World &middot; Things Around Us", build=ch7),
    dict(number=8, file="08 - How Things are Made.pdf",
         title="How Things are Made", unit="Our Wondrous World &middot; Things Around Us", build=ch8),
    dict(number=9, file="09 - Different Lands, Different Lives.pdf",
         title="Different Lands, Different Lives", unit="Our Wondrous World &middot; Our Environment", build=ch9),
    dict(number=10, file="10 - Our Sky.pdf",
         title="Our Sky", unit="Our Wondrous World &middot; Our Environment", build=ch10),
]
