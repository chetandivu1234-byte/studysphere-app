# -*- coding: utf-8 -*-
"""Class 8 Vocational Education — "Kaushal Bodh" (English): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hekb101-hekb107, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" line, then the
key points and words. The Question Bank uses pick / blanks / ask (questions with
answers). Kaushal Bodh is a project book, so the facts here are the ones the book
states — what hydroponics is and its methods, livestock needs and animal
husbandry, wood and bamboo, joints and carpentry, automation and its components
and cycle, the water audit and primary/secondary data, and the elements of an
advertisement — not answers to the hands-on "do it" tasks.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Hydroponics: Growing Plants without Soil
        teach="This project teaches how to grow plants without soil, using hydroponics. You learn what "
              "hydroponics is, how a plant's needs are met in water instead of soil, the wick, Deep Water "
              "Culture and Nutrient Film Technique systems, how to make compost tea, and how to keep the "
              "water pH right for healthy growth.",
        points=[("🌱", "Hydroponics means growing plants in nutrient-rich water instead of soil."),
                ("🪣", "The wick, DWC and NFT methods each give roots water, oxygen and nutrients."),
                ("🍵", "Compost tea is liquid compost that lets roots absorb nutrients faster."),
                ("💧", "Nutrients move best when the water pH is between 6.0 and 7.0.")],
        words=[("🌱", "hydroponics"), ("💧", "water"), ("🧪", "pH"), ("🪢", "wick"),
               ("🫧", "aerator"), ("🥬", "microgreens"), ("🍵", "compost tea"), ("🧫", "nutrients")],
        remember="Growth media such as cocopeat, coco coir, sand or gravel are used in place of soil to support the roots.",
        pick=[("Hydroponics grows plants in water / sand instead of soil.", "water"),
              ("In the DWC method roots hang in aerated water / dry air.", "aerated water"),
              ("Nutrients move best when the water pH is 6.0 to 7.0 / 1 to 2.", "6.0 to 7.0"),
              ("Compost tea is a liquid / solid compost for plant roots.", "liquid")],
        blanks=[("🌱", "Hydroponics grows plants in nutrient-rich %s instead of soil.", "water"),
                ("🪢", "In the wick method, water rises to the roots through a %s.", "wick"),
                ("🫧", "An aerator adds %s to the water in the DWC method.", "oxygen"),
                ("🧪", "A weak acid like vinegar is added to lower the %s of the water.", "pH")],
        ask=[("What is hydroponics?", "A method of growing plants in a <b>nutrient-rich water solution instead of soil</b>."),
             ("Name the three hydroponic systems.", "The <b>wick method, Deep Water Culture (DWC) and Nutrient Film Technique (NFT)</b>."),
             ("What is the best pH range for hydroponic water?", "Between <b>6.0 and 7.0</b>, when nutrients move best.")]),
    2: dict(  # Feeding and Caring for Farm Animals
        teach="This project teaches how to feed and care for farm animals. You learn what livestock and "
              "animal husbandry are, the four things livestock need, how to check an animal's health, and how "
              "to prepare feed such as green and dry fodder and silage.",
        points=[("🐄", "Livestock are the domestic animals on a farm; their care is called animal husbandry."),
                ("🏠", "Livestock need proper housing, feed, healthcare and a safe environment."),
                ("🩺", "A healthy animal has bright eyes, glossy skin and a normal breathing rate."),
                ("🌾", "Silage is green fodder preserved by airless fermentation.")],
        words=[("🐄", "livestock"), ("🐐", "goat"), ("🌾", "fodder"), ("🫙", "silage"),
               ("💉", "vaccine"), ("🩺", "health"), ("🥛", "milk"), ("🌱", "green fodder")],
        remember="Normal respiration is about 25 to 50 breaths a minute for cattle and 12 to 25 for goats.",
        pick=[("The care and management of livestock is called animal husbandry / agriculture.", "animal husbandry"),
              ("Livestock need housing, feed, healthcare and a safe / crowded environment.", "safe"),
              ("Silage is preserved green / dry fodder.", "green"),
              ("The FMD vaccine is given every six months / ten years.", "six months")],
        blanks=[("🐄", "The domestic animals kept on a farm are called %s.", "livestock"),
                ("🏠", "Livestock need housing, feed, healthcare and a safe %s.", "environment"),
                ("🌾", "Silage is green fodder preserved by fermentation without %s.", "air"),
                ("🩺", "An animal's breathing is counted as the rises or falls of its %s.", "flank")],
        ask=[("What is animal husbandry?", "The <b>management and care of livestock</b>."),
             ("What four things do livestock need?", "<b>Proper housing, feed, healthcare and a safe environment</b>."),
             ("What is silage?", "<b>Preserved green fodder</b>, kept fresh by airless fermentation.")]),
    3: dict(  # Working with Wood and Bamboo
        teach="This project teaches how to make useful products from wood and bamboo. You learn why wood is a "
              "renewable resource, the difference between hard and soft wood, the common joints, the carpentry "
              "tools, and the steps of making a prototype and finishing a product.",
        points=[("🌳", "Wood is renewable because new trees can replace the ones cut; bamboo is a grass that regrows."),
                ("🪵", "Hardwood is strong for construction; softwood is easy to shape for beginners."),
                ("🔩", "Joints such as butt, lap, mitre and mortise-and-tenon join the parts."),
                ("📐", "A prototype is the first model, made to check the design before building.")],
        words=[("🌳", "wood"), ("🎋", "bamboo"), ("🪚", "saw"), ("🔨", "hammer"),
               ("🔩", "joint"), ("📐", "prototype"), ("🪵", "softwood"), ("✨", "varnish")],
        remember="In the fingernail test, a scratch means softwood and no scratch means hardwood.",
        pick=[("Bamboo is a grass / stone that grows back when cut.", "grass"),
              ("Softwood is easier / harder for a beginner to work with.", "easier"),
              ("The strongest joint named is the mortise and tenon / butt joint.", "mortise and tenon"),
              ("A prototype is the first / final model made to check the design.", "first")],
        blanks=[("🌳", "Wood is called a renewable %s because new trees can be planted.", "resource"),
                ("🪵", "Plywood and MDF are kinds of engineered %s.", "wood"),
                ("🔩", "A tenon fits into a slot called a %s in a strong joint.", "mortise"),
                ("✨", "Varnish forms a protective layer that makes wood %s-resistant.", "scratch")],
        ask=[("Why is wood a renewable resource?", "Because <b>new trees can be planted</b> to replace the ones that are cut."),
             ("What is the fingernail test?", "Pull your thumbnail along the wood: <b>a scratch means softwood, no scratch means hardwood</b>."),
             ("What is a prototype?", "The <b>first model of a product</b>, made from cardboard or waste wood to check the design.")]),
    4: dict(  # Home Automation
        teach="This project teaches how to build simple home-automation systems. You learn what automation is, "
              "the electronic parts and sensors used, the input-process-output cycle, and how a microcontroller "
              "like Arduino acts as the brain of a circuit.",
        points=[("🤖", "Automation uses technology to control devices automatically with sensors and programmes."),
                ("🧠", "A microcontroller such as Arduino is the brain that processes signals and decides."),
                ("🔁", "Automation follows a cycle: input (sensing), processing (deciding) and output (action)."),
                ("🔌", "Beginners use DC batteries only, never the 230 V AC mains.")],
        words=[("🤖", "automation"), ("🧠", "microcontroller"), ("📡", "sensor"), ("💡", "LED"),
               ("🔔", "buzzer"), ("🔋", "battery"), ("🧰", "breadboard"), ("🔁", "cycle")],
        remember="The automation cycle is input (sensing), processing (deciding) and output (action).",
        pick=[("Automation controls devices automatically / by hand.", "automatically"),
              ("The microcontroller is the brain / battery of the circuit.", "brain"),
              ("A breadboard lets you connect parts without soldering / cutting.", "soldering"),
              ("A motion sensor senses infrared heat / sound of a moving person.", "infrared heat")],
        blanks=[("🤖", "Automation uses sensors and controllers to work on its %s.", "own"),
                ("🧠", "A microcontroller like Arduino is the %s of the circuit.", "brain"),
                ("🔁", "The automation cycle is input, processing and %s.", "output"),
                ("🔌", "Beginners should build circuits using DC %s only.", "batteries")],
        ask=[("What is automation?", "Using technology to <b>control everyday devices automatically</b> with sensors, controllers and programmes."),
             ("Name the three steps of the automation cycle.", "<b>Input (sensing), processing (decision) and output (action)</b>."),
             ("Why is the microcontroller called the brain of the circuit?", "It <b>processes the sensor's information and tells the output devices to act</b>.")]),
    5: dict(  # Water Audit for Water Management
        teach="This project teaches how to carry out a water audit. You learn what a water audit and data are, "
              "why water must be managed, how to measure water and its flow rate, the difference between primary "
              "and secondary data, and simple ways to save and reuse water.",
        points=[("🔍", "A water audit is a systematic study of how water is used and wasted."),
                ("📊", "Data is information collected for a purpose; it must be accurate and reliable."),
                ("🚰", "Water used equals the tap's flow rate multiplied by the time it is kept on."),
                ("♻️", "Greywater from sinks and baths can be reused for gardens and flushing.")],
        words=[("🔍", "audit"), ("📊", "data"), ("🚰", "tap"), ("🪣", "bucket"),
               ("💧", "litre"), ("♻️", "greywater"), ("🌧️", "rainwater"), ("⏱️", "flow rate")],
        remember="One cubic metre of water equals 1,000 litres; a tap left running five minutes can waste 45 litres.",
        pick=[("A water audit studies how water is used and wasted / sold.", "wasted"),
              ("Primary data is collected first-hand / from a website.", "first-hand"),
              ("One cubic metre of water equals 1,000 / 100 litres.", "1,000"),
              ("Greywater comes from sinks and baths / rain clouds.", "sinks and baths")],
        blanks=[("🔍", "A water %s studies how water is used and wasted.", "audit"),
                ("🚰", "Water used equals the tap's flow rate times the %s it is kept on.", "time"),
                ("📊", "Data collected first-hand is called %s data.", "primary"),
                ("♻️", "Waste water from sinks and baths is called %s.", "greywater")],
        ask=[("What is a water audit?", "A <b>systematic study of how water is used and wasted</b> in a building or household."),
             ("What is the difference between primary and secondary data?", "<b>Primary data is collected first-hand</b>; <b>secondary data is taken from other reliable sources</b>."),
             ("How do you calculate the water a tap uses?", "<b>Flow rate (litres per minute) multiplied by the time the tap is kept on</b>.")]),
    6: dict(  # Creating Advertisements
        teach="This project teaches how advertisements are made. You learn what advertising is and its two "
              "kinds, the main categories of advertisement, the key elements such as logo, tagline, jingle and "
              "call to action, and what ethical advertising means.",
        points=[("📣", "An advertisement is meant to persuade you to buy something or act on a message."),
                ("🏷️", "Advertising can be commercial (selling) or social (a message)."),
                ("✨", "Key elements are the logo, tagline, visuals, jingle, emotion and call to action."),
                ("⚖️", "Ethical advertising is truthful, fair and socially responsible.")],
        words=[("📣", "advertisement"), ("🏷️", "logo"), ("💬", "tagline"), ("🎵", "jingle"),
               ("🖼️", "visuals"), ("👉", "call to action"), ("⚖️", "ethics"), ("🧠", "branding")],
        remember="The first newspaper advertisements in India appeared in 1780 in Hicky's Bengal Gazette.",
        pick=[("An advertisement is meant to persuade / confuse you.", "persuade"),
              ("A logo is a visual symbol / long paragraph for a brand.", "visual symbol"),
              ("A jingle is a short catchy rhyme / silent image.", "short catchy rhyme"),
              ("Ethical advertising must be truthful / false.", "truthful")],
        blanks=[("📣", "An advertisement is meant to %s you to do something.", "persuade"),
                ("🏷️", "A %s is a short, memorable phrase for a brand.", "tagline"),
                ("👉", "The part that tells the audience what to do is the call to %s.", "action"),
                ("⚖️", "Copying content as your own without crediting the source is called %s.", "plagiarism")],
        ask=[("What is an advertisement meant to do?", "To <b>persuade you to do something</b> — buy a product, use a service or act on a message."),
             ("What are the two broad kinds of advertising?", "<b>Commercial</b> (selling) and <b>social</b> (sharing a message)."),
             ("What is a call to action?", "The part that <b>tells the audience what to do</b> after seeing the advertisement.")]),
    7: dict(  # Planning for Kaushal Mela
        teach="This short chapter teaches how to plan the Kaushal Mela, the event where you share your project "
              "work with family and guests. You learn why planning matters and how to divide the jobs and work "
              "together as a team.",
        points=[("🎪", "The Kaushal Mela is an event where you share your project work with others."),
                ("🗓️", "Planning helps you decide what to do and when, so everything goes smoothly."),
                ("♻️", "Good planning prevents wastage of time and materials."),
                ("🤝", "Responsibilities are shared and everyone works together as a team.")],
        words=[("🎪", "Mela"), ("🗓️", "plan"), ("🎟️", "invite"), ("🛖", "stall"),
               ("🪧", "signboard"), ("🤝", "team"), ("🎤", "anchor"), ("🧹", "clean-up")],
        remember="Planning means deciding what needs to be done and when, so time and resources are not wasted.",
        pick=[("The Kaushal Mela is where you share / hide your project work.", "share"),
              ("Planning helps decide what to do and when / never.", "when"),
              ("Good planning prevents wastage / saving of time and materials.", "wastage"),
              ("For a big event, responsibilities are shared / ignored.", "shared")],
        blanks=[("🎪", "The Kaushal %s is where you share your project work with others.", "Mela"),
                ("🗓️", "Planning helps you decide what to do and %s.", "when"),
                ("♻️", "Good planning prevents %s of time and materials.", "wastage"),
                ("🤝", "Everyone works together as a %s for the Mela.", "team")],
        ask=[("What is the Kaushal Mela?", "An event where you <b>share your project work</b> with family, guests and students."),
             ("Why is planning important?", "It helps you decide <b>what to do and when</b>, so everything goes smoothly."),
             ("How does planning save resources?", "It prevents <b>wastage of time and materials</b>.")]),
}

SUMMARY, QBANK = sheets("class8_voc", DATA, "en")
