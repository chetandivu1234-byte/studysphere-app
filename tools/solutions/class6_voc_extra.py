# -*- coding: utf-8 -*-
"""Class 6 Vocational Education — "Kaushal Bodh" (English): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (fekb101-fekb106, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" line, then the
key points and words. The Question Bank uses pick / blanks / ask (questions with
answers). Kaushal Bodh is a project book, so the facts here are the ones the book
states — tools, glossary terms, machine and bicycle parts, Scratch, museums and
cooking methods — not answers to the hands-on "do it" tasks.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # School Kitchen Garden
        teach="This project teaches how to grow food in a school kitchen garden. You learn the common "
              "gardening tools and their uses, how to prepare soil and make vermicompost, how to sow, "
              "water, mulch and protect plants with an organic neem pesticide, and how to harvest.",
        points=[("🪴", "A kitchen garden is a vegetable garden where fruits, vegetables and herbs are grown."),
                ("🧰", "Tools like the trowel, hand cultivator, shears and spade each have a special use."),
                ("🪱", "Vermicompost is made by red earthworms turning kitchen and garden waste into rich compost."),
                ("💧", "Plants need nutrients (nitrogen, phosphorus, potash), water, sunlight and care to grow.")],
        words=[("🌱", "seedling"), ("🪴", "pot"), ("💧", "water"), ("🪱", "earthworm"),
               ("🌿", "herb"), ("🧤", "gloves"), ("🌾", "harvest"), ("🌰", "seed")],
        remember="Manure is natural fertiliser from animal dung; urea is an inorganic fertiliser.",
        pick=[("A kitchen garden is a vegetable / flower garden.", "vegetable"),
              ("Manure is made from the dung of farm animals / factory chemicals.", "dung of farm animals"),
              ("Vermicompost is made using red earthworms / honey bees.", "red earthworms"),
              ("The best time to water plants is early morning / midday.", "early morning")],
        blanks=[("🪏", "A garden %s is used for digging soil and planting seedlings.", "trowel"),
                ("🪱", "Vermicompost is made by red %s from waste.", "earthworms"),
                ("🌿", "A %s pesticide is made by soaking neem leaves in water.", "neem"),
                ("🍃", "Mulching helps the soil to retain %s and suppress weeds.", "moisture")],
        ask=[("What is a kitchen garden?", "A <b>vegetable garden</b> where fruits, vegetables and herbs are grown."),
             ("What is manure?", "A natural fertiliser made from the <b>dung of farm animals</b>."),
             ("Which three nutrients do plants mainly need?", "<b>Nitrogen, phosphorus and potash</b>.")]),
    2: dict(  # Biodiversity Register
        teach="This project teaches what biodiversity is and how to keep a biodiversity register. You learn "
              "the terms used in it — scientific name, variety, host, pest, pesticide, weedicide and the GI "
              "tag — and how to observe and record the living things around you.",
        points=[("🦋", "Biodiversity is the variety of all living things — plants, animals, birds, fish and microbes."),
                ("📓", "A biodiversity register documents the living things, habitat and names in an area."),
                ("🔬", "A scientific name is the same across all languages, unlike local names."),
                ("🏷️", "A GI tag shows a product comes from a special region and is of high standard.")],
        words=[("🦋", "insect"), ("🐦", "bird"), ("🌳", "tree"), ("🔬", "scientist"),
               ("🥭", "variety"), ("🏷️", "GI tag"), ("🐛", "pest"), ("📓", "register")],
        remember="A pesticide controls pests; a weedicide controls weeds.",
        pick=[("Biodiversity means the variety / scarcity of living things.", "variety"),
              ("A scientific name is the same / different across all languages.", "same"),
              ("Insects harmful to plants are called pests / hosts.", "pests"),
              ("A GI tag is given by the government / a shopkeeper.", "government")],
        blanks=[("🌏", "The variety of all living things is called %s.", "biodiversity"),
                ("🔬", "A %s name stays the same in every language.", "scientific"),
                ("🐛", "Insects, birds or animals harmful to plants are called %s.", "pests"),
                ("🥭", "The Alphonso mango has a %s tag from Maharashtra.", "GI")],
        ask=[("What is biodiversity?", "The <b>variety of all living things</b> on earth."),
             ("Why is a scientific name useful?", "It is the <b>same in every language</b>, so everyone means the same living thing."),
             ("What is the difference between a pesticide and a weedicide?", "A pesticide controls <b>pests</b>; a weedicide controls <b>weeds</b>.")]),
    3: dict(  # Maker Skills
        teach="This project teaches simple machines — the lever, wheel and axle, pulley and inclined plane — "
              "and how they make work easier. You make toys from waste using them, and learn the parts of a "
              "bicycle (a complex machine) and how to maintain and repair it.",
        points=[("⚙️", "Simple machines make work easier and help us do things beyond our capacity."),
                ("🔩", "A lever moves around a fixed point called the fulcrum; a wheel and axle turn together."),
                ("🧸", "Toys like the catapult, robotic arm, boat and windmill are built from simple machines."),
                ("🚲", "A bicycle is a complex machine made of wheels, levers and pulleys that need upkeep.")],
        words=[("🚲", "bicycle"), ("🛞", "wheel"), ("⚙️", "machine"), ("🔗", "chain"),
               ("🪝", "pulley"), ("🛠️", "repair"), ("🧰", "tools"), ("🌬️", "windmill")],
        remember="The fixed point a lever turns around is called the fulcrum (hinge).",
        pick=[("Simple machines make our work easier / harder.", "easier"),
              ("A lever turns around a fixed point called the fulcrum / wheel.", "fulcrum"),
              ("A bicycle chain transfers power to the rear wheel / handlebar.", "rear wheel"),
              ("A flat tyre is fixed by checking the air pressure / chain.", "air pressure")],
        blanks=[("⚙️", "Simple machines make our work %s.", "easier"),
                ("🔩", "A lever moves around a fixed point called the %s.", "fulcrum"),
                ("🔗", "The bicycle %s transfers power to the rear wheel.", "chain"),
                ("🌬️", "A working windmill uses a propeller and a %s and axle.", "wheel")],
        ask=[("What do simple machines do?", "They <b>make our work easier</b> and let us do things beyond our capacity."),
             ("What is a lever?", "A bar or handle that moves around a fixed point called the <b>fulcrum</b>."),
             ("Which simple machines make up a bicycle?", "<b>Wheels, wheels and axles, levers and pulleys</b>.")]),
    4: dict(  # Animation and Games
        teach="This project teaches how to make animations and games using Scratch, a visual programming "
              "language. You learn what coding, a programme and a programmer are, how to use Sprites, "
              "backdrops, costumes and blocks, and how to plan a game with a storyboard.",
        points=[("💻", "Coding is how we give computers and smartphones instructions."),
                ("🧩", "Scratch is a visual programming language that uses blocks instead of typed code."),
                ("🐱", "A Sprite is a character; a backdrop is the background; a costume changes its look."),
                ("🗺️", "A storyboard plans the characters, scenes and actions before you start coding.")],
        words=[("💻", "computer"), ("🐱", "sprite"), ("🎮", "game"), ("🧩", "block"),
               ("🎬", "animation"), ("🎵", "sound"), ("🖼️", "backdrop"), ("🐛", "bug")],
        remember="A programme is a series of instructions; JavaScript, Python and C++ are programming languages.",
        pick=[("Coding lets us communicate with computers / plants.", "computers"),
              ("Scratch is a visual / spoken programming language.", "visual"),
              ("A character in a Scratch game is called a Sprite / backdrop.", "Sprite"),
              ("Loops and if-else rules are in the Control / Looks blocks.", "Control")],
        blanks=[("💻", "A series of instructions given to a computer is a %s.", "programme"),
                ("🧩", "Scratch joins %s together instead of typing code.", "blocks"),
                ("🐱", "A character in your game is called a %s.", "Sprite"),
                ("🗺️", "A plan of what shows on the screen is called a %s.", "storyboard")],
        ask=[("What is a programme?", "A <b>series of instructions</b> given to a computer or smartphone."),
             ("Why is Scratch called a visual programming language?", "You join <b>blocks</b> instead of writing complicated code."),
             ("What is a storyboard?", "A <b>plan of what will appear on the screen</b>, made before coding.")]),
    5: dict(  # School Museum
        teach="This project teaches about museums and artefacts, and how to set up your own school museum. "
              "You learn what an artefact, an archaeologist and a curator are, and how AI tools like Google "
              "Lens and Bhashini Anuvaad can read and translate information about artefacts.",
        points=[("🏺", "An artefact is a human-made object, old or special, linked to our culture."),
                ("🏛️", "A museum keeps artefacts and helps us understand history and culture."),
                ("⛏️", "Archaeologists excavate ancient sites; a curator looks after a museum's artefacts."),
                ("🔍", "OCR tools like Google Lens read text from images so it can be copied or translated.")],
        words=[("🏛️", "museum"), ("🏺", "artefact"), ("📜", "manuscript"), ("🔍", "Google Lens"),
               ("🗿", "Shilalekh"), ("🧹", "preserve"), ("🖼️", "exhibit"), ("🌐", "translate")],
        remember="A curator selects and looks after artefacts; a Shilalekh is an inscription on stone.",
        pick=[("An artefact is an object made by humans / nature.", "humans"),
              ("Ancient sites are dug up by archaeologists / astronauts.", "archaeologists"),
              ("The person who looks after a museum's artefacts is the curator / cashier.", "curator"),
              ("Google Lens uses OCR to read text / cook food.", "read text")],
        blanks=[("🏺", "A human-made object old or special is called an %s.", "artefact"),
                ("🏛️", "A place where artefacts are kept is a %s.", "museum"),
                ("⛏️", "Ancient sites are dug up and studied by %s.", "archaeologists"),
                ("🗿", "Writing carved on stone or cave walls is called a %s.", "Shilalekh")],
        ask=[("What is an artefact?", "A human-made object that is old, unique or special to our culture."),
             ("Who looks after the artefacts in a museum?", "The <b>curator</b>."),
             ("What does an OCR tool like Google Lens do?", "It <b>reads text from an image</b> so it can be read, copied or translated.")]),
    6: dict(  # Cooking without Fire
        teach="This project teaches how to prepare tasty, healthy dishes without using fire. You learn why "
              "food is heated, why raw food keeps its nutrition, what a recipe is, the no-fire techniques of "
              "mixing, spreading and assembling, how to measure ingredients, and how to stay safe and manage waste.",
        points=[("🥗", "Cooking without fire uses fresh, raw ingredients that keep their full nutrition."),
                ("📋", "A recipe is a set of instructions — a list of ingredients and the steps to follow."),
                ("🥄", "No-fire techniques are mixing, spreading and assembling food."),
                ("🔪", "Handle knives safely, store food in airtight containers and segregate the waste.")],
        words=[("🥗", "salad"), ("🥤", "beverage"), ("🔪", "knife"), ("🥄", "spoon"),
               ("📋", "recipe"), ("🍋", "lemon"), ("♻️", "recycle"), ("🫙", "airtight jar")],
        remember="A teaspoon is about 5 ml, a tablespoon about 15 ml and a cup about 250 ml.",
        pick=[("Raw food keeps more / less of its nutrition than cooked food.", "more"),
              ("A recipe is a set of instructions / a cooking pot.", "a set of instructions"),
              ("A beverage is any drink besides water / a solid food.", "any drink besides water"),
              ("Organic kitchen waste can be used for composting / recycling.", "composting")],
        blanks=[("📋", "A %s lists the ingredients and the steps to make a dish.", "recipe"),
                ("🥄", "A tablespoon holds about %s ml of liquid.", "15"),
                ("🥤", "Any drink besides water is called a %s.", "beverage"),
                ("♻️", "Bottles, jars and cardboard are kept for %s.", "recycling")],
        ask=[("Why does raw food keep its full nutrition?", "It is <b>not heated</b>, and heat can break down nutrients."),
             ("What is a recipe?", "A set of instructions — the <b>list of ingredients and the steps</b> to make a dish."),
             ("Name the three no-fire techniques.", "<b>Mixing, spreading and assembling</b>.")]),
}

SUMMARY, QBANK = sheets("class6_voc", DATA, "en")
