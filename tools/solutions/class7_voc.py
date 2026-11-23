# -*- coding: utf-8 -*-
"""Class 7 Vocational Education — "Kaushal Bodh" (English): illustrated
solution cards.

Kaushal Bodh is a PROJECT / activity book. The learner actually does the
projects — raises a plant nursery, builds a habitat garden, tie-dyes fabric,
trains an AI Assistant, makes puppets and a show, builds a family health
handbook, and plans the Kaushal Mela. So the "visit", "make", "survey",
"train", "perform" and "fill the table" tasks are the child's own work and are
marked own(...); no specific answer is invented for them.

Where the book STATES facts — what plants need and the propagation methods, the
nursery tools, the four needs of animals, the sanctuaries, the resist-dye
techniques and natural-dye colours, what AI, machine learning, data and an
algorithm are, what a puppet, a script and props are, the health factors, sleep
hours, the ORS recipe and emergency numbers, and why we plan a Mela — the cards
give those facts, read from the official NCERT chapter PDFs (gekb101-gekb107,
Reprint 2026-27).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Project 1: Plant Nursery (Work with Life Forms)
def ch1():
    s = []
    s.append(card(1, "What a plant needs to grow", "4, 84",
        answers((("What four things do plants need for growth?",
                  key("air, sunlight, nutrients and water")),
                 ("Besides these, what else do plants need?",
                  "a " + key("favourable environment") + " — the right " + key("humidity and temperature")),
                 ("What is humidity?",
                  "the amount of " + key("water vapour in the air") + "; a lot makes the air feel humid, a little makes it dry"),
                 ("Why do more plants grow near a pond or stream?",
                  "they get the right " + key("temperature, humidity and moisture") + " in the soil"))),
        tip("Like us:", "just as we are uncomfortable in too much heat or dryness, plants also grow best at their own ideal temperature and moisture.")))
    s.append(card(2, "What is a plant nursery?", "4, 5",
        answers((("What is plant propagation?",
                  "the way plants " + key("reproduce themselves") + " — through seeds, stems or tubers"),
                 ("Name the three main ways of propagating plants.",
                  key("seeds, stem cuttings and tubers") + " (e.g., potato)"),
                 ("What is a plant nursery?",
                  "a small protected space where " + key("young plants are raised") + " before they are planted out"),
                 ("Why are nurseries useful?",
                  "they " + key("protect young plants") + " from pests, heavy rain and heat, and plants can be grown at any time, not only in season"))),
        tip("A safe start:", "a nursery is like a cradle for plants — it gives tender seedlings care and shelter until they are strong enough to be moved outside.")))
    s.append(card(3, "Nursery tools and growing media", "6, 18, 19",
        answers((("Name some gardening tools used in a nursery.",
                  key("garden shovel, spade, hand cultivator, grafting knife, pruning shears (secateurs) and watering can")),
                 ("Why wear gardening gloves?",
                  "to " + key("protect the hands") + " and get a firm grip on tools"),
                 ("What is cocopeat used for?",
                  "it is a " + key("growing media") + " used in seedling trays to hold moisture around the roots"),
                 ("Name other growing media besides cocopeat.",
                  key("sphagnum moss, coco husk, vermiculite and bentonite")))),
        tip("The right media:", "growing media manages moisture around roots better than plain soil, helps avoid disease, and feeds the young plant.")))
    s.append(card(4, "Germination and stem cuttings", "14, 20, 21",
        answers((("What does the seed germination rate tell you?",
                  "how " + key("many seeds are likely to sprout") + ", so you know how many to sow"),
                 ("How is germination percentage found?",
                  "count the " + key("germinated seeds") + " out of the total sown, then work out the percentage"),
                 ("Name the three kinds of stem cutting.",
                  key("softwood, semi-hardwood and hardwood") + " cuttings"),
                 ("How is a stem cutting prepared?",
                  "make a " + key("slant (45°) cut") + " with 2–3 nodes and dip the end in " + key("rooting hormone")))),
        tip("Don't waste seeds:", "knowing the germination rate means you sow just enough seeds — saving space, effort and time.")))
    s.append(card(5, "Match the tool to its job", "6",
        match([("", "Pruning shears"), ("", "Hand cultivator"), ("", "Watering can"), ("", "Gardening gloves")],
              [("", "Cut branches and twigs"), ("", "Loosen soil, remove weeds"), ("", "Water the beds"), ("", "Protect the hands")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Stay safe:", "always use the right tool for the job, handle sharp cutters and heavy spades with care, and wash your hands after working with soil.")))
    s.append(card(6, "Your own nursery work", "8 to 23",
        own("Visiting a nearby nursery and questioning the expert, planning and measuring the layout, fixing the shade-net and "
            "fence, doing the germination test, sowing seeds on raised-beds and trays, raising plants from cuttings, keeping the "
            "growth record and calculating the cost are all your own hands-on work — do them and record them from your own nursery "
            "using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Project 2: School Habitat Garden (Work with Life Forms)
def ch2():
    s = []
    s.append(card(1, "What every animal needs", "27",
        answers((("What four things does every animal's habitat need?",
                  key("space, shelter, food and water")),
                 ("What is a habitat garden?",
                  "a garden made to " + key("attract animals") + " by giving them shelter, water, food and space"),
                 ("Do all animals need the same amount of space?",
                  key("No") + " — a carpenter ant needs a few square centimetres, a spider spins a web larger than itself"),
                 ("How do small animals find water?",
                  "butterflies and ants sip " + key("dew drops") + "; birds drink from " + key("puddles or shallow pools")))),
        tip("A tiny sanctuary:", "even a small habitat garden in a backyard can act like a miniature wildlife sanctuary for birds, butterflies and insects.")))
    s.append(card(2, "Animals that live around us", "26",
        answers((("Name some animals that share our towns and cities.",
                  key("crows, sparrows, pigeons, owls, kites, bats, squirrels, butterflies") + " and moths"),
                 ("Where do pigeons naturally live, and where do we see them now?",
                  "their natural home is " + key("cliffs and rocky hills") + ", so they perch on " + key("building ledges")),
                 ("Where do house sparrows like to shelter?",
                  "in " + key("dense trees and bushes") + ", and in nests under roofs and streetlights"),
                 ("What is 'dustbathing'?",
                  "birds rubbing " + key("dry earth or sand") + " through their feathers to clean off tiny insects"))),
        tip("Adapt or leave:", "animals that can adapt to human spaces stay with us; those that cannot, like the house sparrow as bushes vanish, slowly disappear.")))
    s.append(card(3, "Sanctuaries and national parks", "28",
        answers((("What does the word 'sanctuary' mean?",
                  "a " + key("safe place where one's needs are met")),
                 ("Which animal is Kaziranga National Park famous for?",
                  "the " + key("one-horned rhinoceros") + " (Assam)"),
                 ("What is Periyar Tiger Reserve for, and where is it?",
                  key("tiger conservation") + ", in Kerala"),
                 ("Which animal does Kanha National Park protect?",
                  "the " + key("barasingha") + " (swamp deer), in Madhya Pradesh"))),
        tip("Safe homes for wildlife:", "sanctuaries and national parks are large, well-cared-for areas where experts protect animals and their habitats.")))
    s.append(card(4, "Match the park to its animal", "28",
        match([("", "Kaziranga"), ("", "Bharatpur Sanctuary"), ("", "Periyar"), ("", "Kanha")],
              [("", "One-horned rhinoceros"), ("", "Migratory birds"), ("", "Tiger"), ("", "Barasingha (swamp deer)")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Each a refuge:", "different parks protect different species, together keeping India's rich wildlife safe.")))
    s.append(card(5, "Your own habitat garden work", "30 to 36",
        own("Listing the animals around your school, talking with a naturalist or gardener, observing natural habitats early in the "
            "morning, filling tables 2.1 to 2.5 with each animal's space, food, water and shelter needs, and designing and building "
            "the bird baths, feeders and shelters are all your own field work — do them and record them from your own surroundings "
            "using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Project 3: Tie and Dye (Work with Machines and Materials)
def ch3():
    s = []
    s.append(card(1, "What is tie and dye?", "52",
        answers((("What is a resist-dye technique?",
                  "a way of dyeing that " + key("stops the dye from colouring some parts") + ", so a pattern is left"),
                 ("What does the word 'Bandhani' literally mean?",
                  key("'to bind or tie'")),
                 ("In which states is Bandhani mainly practised?",
                  key("Rajasthan and Gujarat")),
                 ("Why is every tie and dye piece unique?",
                  "it is made " + key("by hand") + ", and no two artisans tie the fabric in exactly the same way"))),
        tip("Tie, then dye:", "wherever the cloth is tied, the dye cannot reach — that untied pattern against the dyed cloth is what makes the design.")))
    s.append(card(2, "Other resist-dye techniques", "54, 56",
        answers((("What is Batik?",
                  "a " + key("wax-resist") + " method — wax or starchy paste is applied before dyeing (Madhya Pradesh, West Bengal, Rajasthan)"),
                 ("What is Leheriya, and what does 'leher' mean?",
                  "fabric folded and tied to make a " + key("wave-like pattern") + "; 'leher' means " + key("'wave'")),
                 ("What is Shibori, and what does the word mean?",
                  "an " + key("ancient Japanese") + " technique; the word means to " + key("'wring, squeeze or press'")),
                 ("What is the nakhli (nakhlo)?",
                  "a " + key("metal ring with a blunt edge") + " that artisans use to pick up the fabric while tying"))),
        tip("Many ways to resist:", "tying, folding, stitching or waxing all 'resist' the dye in different ways, giving each technique its own look.")))
    s.append(card(3, "Natural dyes and fixers", "55, 68",
        answers((("Which natural things give a yellow dye?",
                  key("turmeric or marigold flowers")),
                 ("Which gives a pink/red dye, and which gives green?",
                  key("beetroot") + " gives pink/red; " + key("spinach") + " gives green"),
                 ("Which flowers give a blue dye?",
                  key("blue pea flower, hibiscus or blueberry")),
                 ("What is a fixer, and name one.",
                  "something that " + key("sets the colour") + " so it does not wash out or bleed — e.g., " + key("salt or vinegar")))),
        tip("Kinder colours:", "natural dyes from vegetables, fruits and spices are more environment-friendly than chemical dyes.")))
    s.append(card(4, "Match the dye to its colour", "68",
        match([("🟡", "Turmeric / marigold"), ("🔴", "Beetroot"), ("🟢", "Spinach"), ("🔵", "Blue pea flower")],
              [("", "Yellow"), ("", "Pink / red"), ("", "Green"), ("", "Blue")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Colour from plants:", "the part of the plant you choose decides the colour — so you can plan your pattern before you even start dyeing.")))
    s.append(card(5, "Your own tie and dye work", "57 to 80",
        own("Visiting a cloth shop or dyeing workshop and questioning the expert, choosing your fabric, drawing and tying your own "
            "Bandhani, Shibori or Leheriya samples, preparing the natural dye, dyeing and drying the cloth, and making a final product "
            "are all your own hands-on work — do them and record them, with your group, using the pages in your book. Always wear "
            "gloves, apron, mask and goggles and work in a well-ventilated place.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Project 4: AI Assistant (Work with Machines and Materials)
def ch4():
    s = []
    s.append(card(1, "Intelligence and AI", "84",
        answers((("What is intelligence?",
                  "the ability to " + key("learn and use what you have learnt") + " in new situations"),
                 ("What is Artificial Intelligence (AI)?",
                  "when " + key("machines become intelligent") + ", learning to do things like humans do"),
                 ("What is Machine Learning?",
                  "teaching a machine to " + key("recognise data") + " by showing it many examples with the right names"),
                 ("What is one thing AI cannot do?",
                  "it can never " + key("feel emotions") + " the way humans do"))),
        tip("Learns like you:", "just as your brain learns a new face after meeting someone a few times, a machine learns an object after it is shown many pictures of it.")))
    s.append(card(2, "Data and prompts", "95, 92",
        answers((("What is 'data'?",
                  "any information we can " + key("see, hear or record") + " — words, numbers, pictures, sounds or videos"),
                 ("Why collect many different images of the same object?",
                  "so the machine has " + key("enough examples") + " (different angles, backgrounds, brightness and sizes) to learn well"),
                 ("What is an AI 'prompt'?",
                  "a set of " + key("instructions or questions") + " you give an AI tool to get the reply you want"),
                 ("What is an algorithm?",
                  "a " + key("detailed list of instructions") + ", written step by step, for getting work done through a machine"))),
        tip("Good data, good AI:", "an AI Assistant is only as good as the data you feed it — clear, varied examples make it recognise things correctly.")))
    s.append(card(3, "What AI can do, and the tools", "86, 89, 90",
        answers((("Name three things AI can be taught to do for people.",
                  key("see, listen and speak") + " — e.g., AI glasses, smart hearing aids and voice tools"),
                 ("Which AI tools help you build the AI Assistant?",
                  key("Teachable Machine") + " and " + key("Scratch")),
                 ("What does Google Lens do, and what does Photomath do?",
                  key("Google Lens") + " scans and identifies objects; " + key("Photomath") + " scans a maths problem and solves it step by step"),
                 ("What is Bhashini used for?",
                  "to " + key("translate") + " a sentence from one Indian language into another"))),
        tip("A helpful tool:", "AI can take over repetitive tasks and help people see, hear and speak — but it works alongside you, it does not replace your own thinking.")))
    s.append(card(4, "Match the AI tool to its job", "90, 97",
        match([("", "Teachable Machine"), ("", "Google Lens"), ("", "Photomath"), ("", "Bhashini")],
              [("", "Train a model to recognise images"), ("", "Scan and identify an object"), ("", "Solve a maths problem"), ("", "Translate between languages")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Different tools, different jobs:", "each AI tool is built for one kind of task — picking the right one is part of designing a good AI Assistant.")))
    s.append(card(5, "Your own AI Assistant work", "87 to 103",
        own("Playing the human-vs-machine games, deciding what your locality's visitors should know, collecting and sorting your own "
            "image data into categories, training the model in Teachable Machine, testing and improving it, and sharing it through "
            "Scratch / MIT AI Raise Playground are all your own project work — do them and record them using the pages in your book. "
            "Get permission before taking photos, and limit your screen time as your book advises.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Project 5: Storytime with Puppets (Work in Human Services)
def ch5():
    s = []
    s.append(card(1, "Puppets and puppetry", "110, 111",
        answers((("What is a puppet?",
                  "a " + key("human or animal figure") + " that is moved by a puppeteer"),
                 ("Is a clockwork doll a puppet?",
                  key("No") + " — it moves by itself; a puppet moves only " + key("with the puppeteer")),
                 ("What is puppetry?",
                  "the art of " + key("moving puppets by hand, rods or strings") + " to narrate a story"),
                 ("Why are puppet shows good for sharing social messages?",
                  "since the " + key("puppet is speaking, not a person") + ", the audience will listen and laugh about difficult topics"))),
        tip("A small, movable show:", "a puppet show needs only one or two people and a few puppets, and can be carried from place to place to tell many kinds of stories.")))
    s.append(card(2, "Writing the script", "117, 119",
        answers((("What is a script?",
                  "the " + key("step-by-step flow") + " of scenes, dialogues and the emotions of the characters"),
                 ("What else does a script note down?",
                  "the " + key("position and movement") + " of the puppets, plus the " + key("light and sound effects")),
                 ("What are 'props'?",
                  key("objects other than puppets") + " used on stage — like a throne, a sword or a fish"),
                 ("What is a character sketch?",
                  "deciding a puppet's " + key("characteristics") + " — tall or short, cheerful or grumpy — before you make it"))),
        tip("Plan before you perform:", "a script is the show's roadmap — with the dialogue, movements and effects written down, the performers always know what comes next.")))
    s.append(card(3, "Making puppets", "121 to 125",
        answers((("Name some things you can make puppets from.",
                  key("socks, spoons and forks, slippers, balls, vegetables, leaves and cardboard")),
                 ("How do you move a sock puppet?",
                  "by " + key("wearing it over your hand")),
                 ("What is used to move a ball or cardboard puppet?",
                  "a " + key("broomstick or sticks") + " pushed into it"),
                 ("What can a puppet head be made of?",
                  key("papier-mâché") + " — paper dipped in a water-glue solution over a husk ball"))),
        tip("Waste into wonder:", "old socks, spoons, leaves and cardboard all become lively puppets — a puppet is imaginary, so its colours and shape can be anything you like.")))
    s.append(card(4, "Match the puppet to how it moves", "122, 123",
        match([("🧦", "Sock puppet"), ("🥄", "Spoon puppet"), ("⚽", "Ball puppet"), ("🧵", "String puppet")],
              [("", "Worn over the hand"), ("", "Held by the handle"), ("", "Moved with a broomstick"), ("", "Moved by pulling strings")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Many ways to move:", "a puppet can be worked by hand, by a stick or by strings — the way it moves is what brings the story to life.")))
    s.append(card(5, "Your own puppet show work", "113 to 131",
        own("Watching or inviting a puppeteer, choosing and shaping your own story, writing your script, making your character "
            "sketches and puppets, setting up the stage, backdrop, light and sound, rehearsing and finally performing the show are "
            "all your own creative work — do them and record them, with your group, using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Project 6: Family Health Handbook (Work in Human Services)
def ch6():
    s = []
    s.append(card(1, "What is family health?", "139, 140",
        answers((("What is family health?",
                  "the overall " + key("physical, mental and emotional well-being") + " of every member of a family"),
                 ("Name the main factors that affect our health.",
                  key("diet, physical fitness, sleep, mental well-being") + " and environmental factors"),
                 ("Why is sleep so important?",
                  "our " + key("body repairs itself when we sleep") + ", so we wake up refreshed"),
                 ("What helps our mental well-being?",
                  "a balanced diet, exercise, hygiene, " + key("positive thoughts, kindness") + " and time with loved ones"))),
        tip("All joined up:", "physical and mental health affect each other — eating well, moving, sleeping and feeling happy all work together to keep a family healthy.")))
    s.append(card(2, "Healthy habits by the numbers", "142",
        answers((("About how much water should you drink each day?",
                  key("6 to 8 glasses")),
                 ("How many hours of sleep do students aged 6–13 need?",
                  "about " + key("9 to 11 hours") + " (adults need about 8–9, children under 5 need more than 11)"),
                 ("How many meals and snacks are recommended in a day?",
                  key("three main meals and 1–2 healthy snacks") + " at regular times"),
                 ("Why should you avoid screens before sleeping?",
                  "screen time, loud music and heavy meals before bed " + key("make it harder to fall asleep")))),
        tip("Routine matters:", "going to bed and waking at the same time every day sets the body's internal clock and keeps it working well.")))
    s.append(card(3, "First-aid and emergencies", "145, 147",
        answers((("What is first-aid?",
                  key("emergency treatment given first") + ", before the patient is taken to a doctor"),
                 ("How do you give first-aid for a minor wound?",
                  key("clean the area") + ", place gauze over it, and tie a bandage"),
                 ("How do you give first-aid for a minor burn?",
                  key("wash under running tap water") + ", apply ointment, and cover with a loose bandage"),
                 ("How do you prepare an ORS solution?",
                  "in " + key("1 litre of water") + " add " + key("half a teaspoon of salt and 8 teaspoons of sugar") + ", then stir well"))),
        tip("Help fast, help right:", "first-aid is only the first step — give it calmly, then take the person to a doctor or health centre.")))
    s.append(card(4, "Health helpers and numbers", "140, 144, 145",
        answers((("Which health workers can you ask for help?",
                  key("doctors, nurses, ASHA workers") + " and Anganwadi workers"),
                 ("What do PHC and CHC stand for?",
                  key("Primary Health Centre") + " and " + key("Community Health Centre")),
                 ("What is the national emergency number (police, ambulance, fire)?",
                  key("112")),
                 ("What is the national number for an ambulance?",
                  key("108")))),
        tip("Know whom to call:", "keeping emergency numbers like 112 and 108 and your nearest health centre handy can save precious time in an emergency.")))
    s.append(card(5, "Your own health handbook work", "141 to 151",
        own("Noting the factors affecting your family's health, visiting a hospital, PHC or CHC and questioning the experts, holding "
            "a workshop to build your first-aid kit, collecting each family member's health data by age group, observing the "
            "environment around your home and writing your action plan are all your own work — do them and record them, for your own "
            "family, using the pages in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Planning for Kaushal Mela (sharing your work)
def ch7():
    s = []
    s.append(card(1, "Planning for the Kaushal Mela", "162",
        answers((("What is the Kaushal Mela?",
                  "an event where you " + key("share the project work") + " you did with family, guests and other students"),
                 ("Why is planning important?",
                  "it helps you decide " + key("what to do and when") + ", so everything goes smoothly"),
                 ("How does planning save resources?",
                  "it prevents " + key("wastage of time and materials") + " — everything is ready in one place, in the right quantity"),
                 ("What must be done so the work is shared well?",
                  key("responsibilities are assigned") + " for each activity and everyone works together as a team"))),
        tip("Plan the work, then work the plan:", "deciding the date, venue, stalls and jobs in advance is what lets a big event like the Kaushal Mela run smoothly.")))
    s.append(card(2, "Your own Kaushal Mela planning", "162, 163",
        own("Fixing the date, time and venue, deciding who will attend and what you will present, setting up the stalls, displays, "
            "signboards and stage, inviting and registering guests, arranging a first-aid station, collecting feedback and cleaning "
            "up afterwards are all your own team planning — do them and fill table 7.1 from your own group's decisions using the pages "
            "in your book.")))
    return s


_UNIT_LIFE = "Kaushal Bodh &middot; Work with Life Forms"
_UNIT_MACH = "Kaushal Bodh &middot; Work with Machines and Materials"
_UNIT_HUMAN = "Kaushal Bodh &middot; Work in Human Services"
_UNIT_MELA = "Kaushal Bodh &middot; Kaushal Mela"

CHAPTERS = [
    dict(number=1, file="01 - Plant Nursery.pdf",
         title="Plant Nursery", unit=_UNIT_LIFE, build=ch1),
    dict(number=2, file="02 - School Habitat Garden.pdf",
         title="School Habitat Garden", unit=_UNIT_LIFE, build=ch2),
    dict(number=3, file="03 - Tie and Dye.pdf",
         title="Tie and Dye", unit=_UNIT_MACH, build=ch3),
    dict(number=4, file="04 - AI Assistant.pdf",
         title="AI Assistant", unit=_UNIT_MACH, build=ch4),
    dict(number=5, file="05 - Storytime with Puppets.pdf",
         title="Storytime with Puppets", unit=_UNIT_HUMAN, build=ch5),
    dict(number=6, file="06 - Family Health Handbook.pdf",
         title="Family Health Handbook", unit=_UNIT_HUMAN, build=ch6),
    dict(number=7, file="07 - Planning for Kaushal Mela.pdf",
         title="Planning for Kaushal Mela", unit=_UNIT_MELA, build=ch7),
]

# A convenience alias: the full set of worked solution chapters for this book.
SOLUTIONS = CHAPTERS
