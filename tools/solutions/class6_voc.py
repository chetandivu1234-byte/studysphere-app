# -*- coding: utf-8 -*-
"""Class 6 Vocational Education — "Kaushal Bodh" (English): illustrated
solution cards.

Kaushal Bodh is a PROJECT / activity book. The learner actually does the
projects — grows a kitchen garden, records biodiversity, makes toys, codes a
game, sets up a museum, cooks without fire. So the "do it", "visit", "make",
"survey" and "fill the table" tasks are the child's own work and are marked
own(...); no specific answer is invented for them.

Where the book STATES facts — the names and uses of tools, the glossary terms,
the parts of a bicycle and the simple machines in it, what Scratch and a
storyboard are, what an artefact or a curator is, the cooking methods and
kitchen measures — the cards give those facts, read from the official NCERT
chapter PDFs (fekb101-fekb106, Reprint 2026-27).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Project 1: School Kitchen Garden (Work with Life Forms)
def ch1():
    s = []
    s.append(card(1, "What is a kitchen garden?", "4 to 7",
        answers((("What is a kitchen garden?",
                  "a " + key("vegetable garden") + " where fruits, vegetables and herbs are grown; the "
                  + key("produce (yield)") + " is usually enough for a family's needs"),
                 ("What does a plant get from manure and fertiliser?",
                  key("nutrients") + " — mainly " + key("nitrogen, phosphorus and potash")),
                 ("What is manure?",
                  "a " + key("natural fertiliser") + " made from the " + key("dung of farm animals")),
                 ("Name an organic and an inorganic fertiliser.",
                  key("compost / vermicompost") + " is organic; " + key("urea / superphosphate") + " is inorganic"))),
        tip("Grow it fast:", "quick herbs and leafy vegetables like coriander, mint and spinach let you use the produce soon, and they are rich in vitamins and minerals.")))
    s.append(card(2, "Gardening tools and their uses", "5 to 7",
        answers((("What is a garden trowel used for?",
                  key("digging up soil") + " and planting seedlings"),
                 ("What does a hand cultivator do?",
                  key("loosens soil, removes weeds") + " and mixes manure into the soil"),
                 ("Why wear gardening gloves (made of rubber)?",
                  "to " + key("protect the hands") + " and give a firm grip on tools"),
                 ("What are gardening shears for?",
                  key("cutting branches, twigs and stems")),
                 ("What is a spade used for?",
                  key("digging, edging and moving soil") + " or other material"))),
        tip("Stay safe:", "lift heavy pots with help (never alone), follow instructions for each tool, and clean and dry tools after use so they do not rust.")))
    s.append(card(3, "Making vermicompost", "14 to 16",
        answers((("Which worms are used to make vermicompost?",
                  key("red earthworms") + " (Eisenia fetida)"),
                 ("What are the layers of waste in the bin called?",
                  key("bedding material") + " — kitchen waste, fallen leaves and other biodegradable waste"),
                 ("Which foods must you NOT add to the worm bin?",
                  key("meat, dairy, oily foods and citrus fruits") + " — they can attract pests or harm the worms"),
                 ("How do you know the vermicompost is ready?",
                  "when it turns " + key("dark, crumbly and earthy-smelling") + ", usually after a few months"))),
        tip("Why worms help:", "earthworms eat the waste and turn it into nutrient-rich compost that feeds the garden — turning rubbish into food for plants.")))
    s.append(card(4, "Taking care of the plants", "21 to 24",
        answers((("Why do tall or weak plants need staking?",
                  "a " + key("stake") + " supports them so they do not become top-heavy and fall over (tomatoes, peas, beans)"),
                 ("When is the best time to water, and why?",
                  key("early morning or late afternoon") + " — to reduce water lost by " + key("evaporation")),
                 ("What does mulching do?",
                  key("retains moisture, suppresses weeds") + " and keeps the soil temperature steady"),
                 ("How is an organic pesticide made, and what does neem control?",
                  key("neem leaves soaked in water for about 14 days") + "; it controls caterpillars, grasshoppers, whitefly and aphids"))),
        tip("Not too much water:", "soil should be moist but not waterlogged — overwatering is generally harmful to plants.")))
    s.append(card(5, "Match the tool to its job", "5 to 7",
        match([("", "Garden trowel"), ("", "Hand cultivator"), ("", "Watering can"), ("", "Gardening shears"), ("", "Plant labels")],
              [("", "Dig soil, plant seedlings"), ("", "Loosen soil, remove weeds"), ("", "Water beds and plants"), ("", "Cut branches and stems"), ("", "Name each plant")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("The right tool:", "each gardening tool has one main job — using the correct tool makes the work easier and safer.")))
    s.append(card(6, "Your own kitchen garden work", "9 to 30",
        own("Visiting a farm or nursery and writing what you learnt, planning and measuring your garden, filling the "
            "seed-depth and plant-spacing tables, drawing your growing plants week by week, making the fence, harvesting "
            "your crop, the vegetable-market price chart and setting a price are all things you do yourself — write them "
            "from your own garden, visit and observations using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Project 2: Biodiversity Register (Work with Life Forms)
def ch2():
    s = []
    s.append(card(1, "Biodiversity and the register", "35",
        answers((("What is biodiversity?",
                  "the " + key("variety of all living things") + " on earth — plants, animals, birds, fish, insects and even microorganisms"),
                 ("What is a biodiversity register?",
                  "a record that " + key("documents the living things of an area") + " — their habitat, names, what they eat and more"),
                 ("Why is recording biodiversity important?",
                  "habitats change and many species become " + key("endangered or extinct") + "; losing one plant or animal harms the whole ecosystem, including humans"),
                 ("How can you find out about a living thing you do not know?",
                  "ask " + key("teachers, elders and experts") + ", look in " + key("library books") + ", or search the Internet and mobile apps"))),
        tip("Everything is linked:", "each plant supports a tiny world of insects, birds and animals that feed and shelter on it — that is why every species matters.")))
    s.append(card(2, "Words used in the register", "35, 36",
        answers((("What is a scientific name?",
                  "a name that is the " + key("same across all languages") + ", so everyone knows the exact living thing"),
                 ("What does 'variety' mean?",
                  key("differences within the same kind of plant") + " — e.g. mango varieties Alphonso, Kesar, Dasheri and Langra"),
                 ("What is a 'host'?",
                  "a plant or animal " + key("on which other living things live") + " — a dog is a host for fleas"),
                 ("What are pests, and what controls them?",
                  key("pests") + " are insects, birds or animals harmful to plants; a " + key("pesticide") + " controls pests and a " + key("weedicide") + " controls weeds"))),
        tip("Name once, know everywhere:", "local names change from place to place, but the scientific name stays the same — so scientists anywhere mean the same plant.")))
    s.append(card(3, "The GI tag", "36",
        answers((("What is a GI (Geographical Indication) tag?",
                  "a mark " + key("given by the government") + " and recognised worldwide, showing a product comes from a " + key("particular place") + " and is of high standard"),
                 ("Give some GI-tagged examples.",
                  key("Navara rice (Kerala), Basmati (Uttarakhand), Gobind Bhog rice (West Bengal)") + " and Jalgaon bananas (Maharashtra)"),
                 ("Which mango has a GI tag, and from where?",
                  "the " + key("Alphonso") + ", from Ratnagiri and Sindhudurg in Maharashtra"))),
        tip("A badge of place:", "a GI tag is like an address for a product — it tells you it truly grew in that special region.")))
    s.append(card(4, "Match the plant to its scientific name", "43 to 45",
        match([("🧅", "Onion"), ("🥭", "Mango"), ("🌾", "Napier grass"), ("🌿", "Bermuda grass")],
              [("", "Allium cepa"), ("", "Mangifera indica"), ("", "Pennisetum purpureum"), ("", "Cynodon dactylon")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Two names:", "the onion's local names are Kanda, Vengayam or Pyaaz, but its one scientific name — Allium cepa — is understood everywhere.")))
    s.append(card(5, "Your own register work", "38 to 47",
        own("Listing the living things you see and where, inviting and questioning an expert (a forest officer, farmer, "
            "conservationist or Vaidya), planning and making your survey visits, and filling tables 2.1 to 2.7 with the "
            "crops, fruit, fodder, weeds and pests you observe are all your own field work — record them from your own "
            "surroundings and sketches, as shown in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Project 3: Maker Skills (Work with Machines and Materials)
def ch3():
    s = []
    s.append(card(1, "What are simple machines?", "58, 62, 66, 67",
        answers((("What do simple machines do?",
                  key("make our work easier") + " and let us do things beyond our capacity, like lifting heavy loads"),
                 ("Name some simple machines.",
                  key("lever, wheel and axle, pulley") + " and the inclined plane"),
                 ("What is a lever?",
                  "a fixed bar or handle that moves around a fixed point called the " + key("fulcrum (hinge)") + " — like a seesaw or a spoon opening a tin lid"),
                 ("What is a wheel and axle?",
                  "wheels held together by a " + key("rod (axle)") + " so they turn together — like car wheels"),
                 ("What is a propeller?",
                  "a " + key("wheel with blades") + " that pushes through water or air to make movement"))),
        tip("Old and clever:", "ancient temple builders used inclined planes, levers and pulleys — the same simple machines — to move and lift huge stones.")))
    s.append(card(2, "Making toys from waste", "62 to 71",
        answers((("Which simple machine is a catapult built from?",
                  "a single " + key("lever") + " (ice-cream sticks and a spoon)"),
                 ("Which machines does a robotic arm use?",
                  key("many levers") + " joined together so they move freely"),
                 ("What makes a propeller boat move in water?",
                  "a wound " + key("rubber band") + " spins the " + key("propeller") + ", pushing the boat along"),
                 ("Which simple machines make up a working windmill?",
                  "a " + key("propeller") + " together with a " + key("wheel and axle")))),
        tip("Trash to toys:", "a car, boat or windmill made from waste shows how a few simple machines, combined, can do real work.")))
    s.append(card(3, "The parts of a bicycle", "73, 74",
        answers((("A bicycle is a complex machine made of which simple machines?",
                  key("wheels, wheels and axles, levers and pulleys")),
                 ("What does the chain do?",
                  "it " + key("transfers power to the rear wheel")),
                 ("What are the brakes and handlebars for?",
                  "the " + key("brakes") + " slow down or stop the cycle; the " + key("handlebars") + " hold and steer it"),
                 ("What do the spokes do?",
                  "they " + key("connect the rim to the hub") + " and give the wheel strength and stability"),
                 ("What are the pedals and the saddle?",
                  "the " + key("pedals") + " are where the feet apply force; the " + key("saddle") + " is where the rider sits"))),
        tip("Many parts, one job:", "all the parts of a bicycle work together to turn the rider's effort into motion.")))
    s.append(card(4, "Match the bicycle problem to its fix", "74, 75",
        match([("", "Rusted parts"), ("", "Loose parts"), ("", "Wheel won't turn freely"), ("", "Flat tyre")],
              [("", "Rub with sandpaper, oil/paint"), ("", "Tighten with the right tool"), ("", "Oil the moving parts"), ("", "Check the air pressure")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Keep it running:", "a bicycle lasts longer when its parts are checked, cleaned and oiled regularly; a mechanic can help with bigger repairs.")))
    s.append(card(5, "Your own maker work", "61 to 80",
        own("Listing the simple machines around you, actually building the catapult, robotic arm, boat, cars and windmill, "
            "writing the instructions for each, fixing a real bicycle (table 3.3), visiting a repair shop and organising the "
            "toy exhibition are all your own making and doing — carry them out and record them using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Project 4: Animation and Games (Work with Machines and Materials)
def ch4():
    s = []
    s.append(card(1, "Coding and programming", "82, 83",
        answers((("What is coding?",
                  "the way we " + key("communicate with computers and smartphones") + "; a click is turned into instructions the machine understands"),
                 ("What is a programme?",
                  "a " + key("series of instructions") + " given to a computer or smartphone"),
                 ("Who writes these instructions?",
                  "a " + key("programmer")),
                 ("Name some programming languages.",
                  key("JavaScript, Python and C++")))),
        tip("Everyday coding:", "games, animojis and moving characters on a screen are all made by programmers who code the instructions behind them.")))
    s.append(card(2, "Scratch — a visual programming language", "82, 83, 88",
        answers((("What is Scratch?",
                  "a " + key("visual programming language") + " where you join " + key("blocks") + " instead of writing complicated code"),
                 ("What is a Sprite?",
                  "a " + key("character or object") + " in your game or animation"),
                 ("What is a backdrop?",
                  "the " + key("background") + " behind the Sprites on the stage"),
                 ("What is a costume?",
                  "a " + key("different look") + " of a Sprite; changing costumes helps it look like it is moving"))),
        tip("Blocks, not typing:", "Scratch clubs instructions into coloured blocks you drag together — that is why it is called a visual language.")))
    s.append(card(3, "Scratch blocks and the storyboard", "92, 95, 96, 97",
        answers((("Which blocks animate a Sprite's movement and looks?",
                  key("'Motion' and 'Looks'") + " blocks"),
                 ("Which blocks hold the loops and if-else (conditional) statements?",
                  key("'Control'") + " blocks; 'Events' blocks trigger actions and 'Sound' blocks add music"),
                 ("What is a storyboard?",
                  "a " + key("plan of what will appear on the screen") + " — like a roadmap for the game or animation"),
                 ("What is a 'bug', and how do you share a finished game?",
                  "a " + key("mistake or problem") + " to be removed; you publish the game with the " + key("'Share' button")))),
        tip("Plan first:", "a storyboard — characters, scenes, dialogue and actions — is made before coding so you do not have to stop and think while building.")))
    s.append(card(4, "Match the Scratch block to its job", "92, 96",
        match([("", "Motion"), ("", "Looks"), ("", "Sound"), ("", "Events"), ("", "Control")],
              [("", "Move the Sprite"), ("", "Change how it looks"), ("", "Add music / effects"), ("", "Trigger an action"), ("", "Loops and if-else rules")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Blocks do different jobs:", "combining Motion, Looks, Sound, Events and Control blocks is how a Scratch game comes alive.")))
    s.append(card(5, "Your own game and animation", "84 to 98",
        own("Thinking about your favourite games, making a model and a storyboard, creating an account, building Sprites, "
            "backdrops and costumes, coding and testing your own game and animated birthday card, and sharing them are all "
            "your own creative work — do them and keep your records using the pages in your book. Remember to limit your "
            "screen time, as your book advises.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Project 5: School Museum (Work in Human Services)
def ch5():
    s = []
    s.append(card(1, "Artefacts and museums", "106, 107",
        answers((("What is an artefact?",
                  "an " + key("object made by humans") + " that is old, unique or beautiful and linked to our traditions and culture"),
                 ("What is a museum?",
                  "a " + key("place where artefacts are kept") + "; it helps us understand our history and culture"),
                 ("What do museums show us?",
                  "what ancient people " + key("wore, did, created and wrote") + " — clothes, artwork, sculptures and manuscripts"),
                 ("What curious object spins on water at the National Science Centre, Delhi?",
                  "a " + key("1200 kg granite ball")))),
        tip("A window to the past:", "museums let us see things we could never see otherwise — from dinosaurs that no longer exist to the daily life of long ago.")))
    s.append(card(2, "The people and places of history", "108, 109",
        answers((("What is an archaeological site?",
                  "a place where the " + key("evidence of ancient societies") + " is preserved"),
                 ("Who digs up and studies these sites?",
                  key("archaeologists") + ", who carefully excavate and analyse the artefacts"),
                 ("Who selects and looks after the artefacts in a museum?",
                  "the " + key("curator")),
                 ("What is a Shilalekh?",
                  "an " + key("inscription") + " — writing or engraving carved on stone or the walls of caves or buildings"))),
        tip("Dig and discover:", "artefacts found during an excavation are often kept in a museum near the site, like those from Dholavira of the Sindhu-Sarasvati civilisation.")))
    s.append(card(3, "AI tools that help the museum", "109, 115, 119",
        answers((("What can Google Lens (an OCR tool) do?",
                  "read " + key("text from an image") + " so you can read, copy or translate it — OCR means Optical Character Recognition"),
                 ("Name some other OCR tools.",
                  key("Microsoft Office Lens, Adobe Scan and Text Fairy")),
                 ("What is Bhashini Anuvaad?",
                  "a set of AI tools that " + key("translate spoken words") + " between Indian languages — translation, transcription and transliteration"),
                 ("What does Google Translate do?",
                  "instantly translates words, phrases and web pages into " + key("over 100 languages")))),
        tip("Reading the unreadable:", "OCR tools can read faint or old writing on an artefact, and translation tools let every visitor hear its story in their own language.")))
    s.append(card(4, "Match the museum to what it shows", "106, 107",
        match([("", "National Science Centre, Delhi"), ("", "Tribal Museum, Bhopal"), ("", "Kisama Heritage Village, Nagaland")],
              [("", "Science, dinosaurs, granite ball"), ("", "Tribal art, craft and culture"), ("", "Open-air tribal houses")],
              [(0, 0), (1, 1), (2, 2)], row=70),
        tip("Many kinds of museum:", "some museums focus on science, others on tribal art or traditional homes — each preserves a different part of our shared heritage.")))
    s.append(card(5, "Your own museum work", "108 to 121",
        own("Visiting a real or virtual museum, learning your family's and area's history, identifying and describing at "
            "least five artefacts from your home, keeping them safe, preparing a presentation and organising the exhibition "
            "are all your own work — do them and record them, from your own family and neighbourhood, using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Project 6: Cooking without Fire (Work in Human Services)
def ch6():
    s = []
    s.append(card(1, "Cooking without fire", "126",
        answers((("Name some ways of cooking with heat.",
                  key("boiling, baking, steaming, grilling and frying")),
                 ("Why is food heated?",
                  "it " + key("changes the food, kills germs") + " and improves its texture and flavour"),
                 ("Why does raw food keep its full nutrition?",
                  "it is " + key("not exposed to heat") + ", which can break down nutrients"),
                 ("Can every vegetable be eaten raw?",
                  key("No") + " — only those that do not need cooking (you cannot eat a raw potato)"))),
        tip("Who works in a kitchen:", "cooking needs teamwork — a chef, cook, specialist cook, dish washer and kitchen porter all work together.")))
    s.append(card(2, "Recipes and no-fire techniques", "128, 129, 144",
        answers((("What is a recipe?",
                  "a set of instructions with the " + key("list of ingredients") + " and the " + key("steps to follow")),
                 ("What is 'mixing'?",
                  key("combining ingredients together") + ", as in a salad or a beverage"),
                 ("What is 'spreading' and 'assembling'?",
                  key("spreading") + " is putting a soft food over a surface (butter on bread); " + key("assembling") + " is putting ready foods together (Bhel Puri, sprouts Chaat)"),
                 ("What is a beverage?",
                  "any " + key("drink besides water") + " — like lemonade, buttermilk, jaljeera or kokam sherbet"))),
        tip("Read it all first:", "before cooking, read the whole recipe, check you have every ingredient, gather the tools, and do the steps in order.")))
    s.append(card(3, "Measuring the ingredients", "139, 140",
        answers((("About how much liquid is a teaspoon and a tablespoon?",
                  "a teaspoon is about " + key("5 ml") + " and a tablespoon about " + key("15 ml")),
                 ("About how much does one cup hold?",
                  "about " + key("250 ml")),
                 ("Give an example of a standard and a non-standard measure.",
                  key("10 grams of flour") + " is standard; a " + key("pinch of sugar") + " is non-standard"),
                 ("What is a Bar Code, and how do you read it?",
                  "the thick-and-thin black lines on a packet; a machine or " + key("Google Lens") + " reads its ingredients, nutrition and expiry date"))),
        tip("A rough idea helps:", "if you have no weighing scale, cups and spoons let you estimate quantities fairly well.")))
    s.append(card(4, "Kitchen safety, storage and waste", "128, 140, 141, 142",
        answers((("How do you use a knife safely?",
                  "use a " + key("chopping board") + ", cut " + key("away from the body") + " and keep fingers clear of the blade"),
                 ("How should grains, legumes and spices be stored?",
                  "in " + key("airtight containers") + ", away from pests, moisture, heat and light"),
                 ("How is kitchen waste segregated?",
                  key("organic waste") + " goes for composting; " + key("bottles, jars, cardboard and paper") + " are kept for recycling"),
                 ("What should you always do before and after handling food?",
                  key("wash your hands")))),
        tip("Waste into wealth:", "organic kitchen waste becomes compost or vermicompost — nutrient-rich soil that can feed your kitchen garden.")))
    s.append(card(5, "Match the measure to its amount", "139",
        match([("🥄", "One teaspoon"), ("🍶", "One tablespoon"), ("🥤", "One cup")],
              [("", "about 5 ml"), ("", "about 15 ml"), ("", "about 250 ml")],
              [(0, 0), (1, 1), (2, 2)], row=70),
        tip("Measure with care:", "the right amount of each ingredient is what makes a dish turn out tasty every time.")))
    s.append(card(6, "Your own cooking work", "138 to 150",
        own("Surveying what students like to eat, measuring and converting ingredient quantities, storing foods, actually "
            "preparing the beverages and no-fire dishes, disposing of the waste and running the food Mela are all your own "
            "hands-on work — do them with your group and record them using the pages in your book.")))
    return s


_UNIT_LIFE = "Kaushal Bodh &middot; Work with Life Forms"
_UNIT_MACH = "Kaushal Bodh &middot; Work with Machines and Materials"
_UNIT_HUMAN = "Kaushal Bodh &middot; Work in Human Services"

CHAPTERS = [
    dict(number=1, file="01 - School Kitchen Garden.pdf",
         title="School Kitchen Garden", unit=_UNIT_LIFE, build=ch1),
    dict(number=2, file="02 - Biodiversity Register.pdf",
         title="Biodiversity Register", unit=_UNIT_LIFE, build=ch2),
    dict(number=3, file="03 - Maker Skills.pdf",
         title="Maker Skills", unit=_UNIT_MACH, build=ch3),
    dict(number=4, file="04 - Animation and Games.pdf",
         title="Animation and Games", unit=_UNIT_MACH, build=ch4),
    dict(number=5, file="05 - School Museum.pdf",
         title="School Museum", unit=_UNIT_HUMAN, build=ch5),
    dict(number=6, file="06 - Cooking without Fire.pdf",
         title="Cooking without Fire", unit=_UNIT_HUMAN, build=ch6),
]

# A convenience alias: the full set of worked solution chapters for this book.
SOLUTIONS = CHAPTERS
