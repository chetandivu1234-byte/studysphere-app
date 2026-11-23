# -*- coding: utf-8 -*-
"""Class 7 Vocational Education — "Kaushal Bodh" (English): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (gekb101-gekb107, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" line, then the
key points and words. The Question Bank uses pick / blanks / ask (questions with
answers). Kaushal Bodh is a project book, so the facts here are the ones the book
states — plant needs and propagation, nursery tools, animal needs and
sanctuaries, resist-dye techniques and dye colours, AI, machine learning, data
and algorithms, puppets and scripts, health factors, sleep hours, the ORS recipe
and emergency numbers — not answers to the hands-on "do it" tasks.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Plant Nursery
        teach="This project teaches how to raise young plants in a plant nursery. You learn what plants "
              "need to grow, the ways plants are propagated (seeds, stem cuttings and tubers), the nursery "
              "tools and growing media, how to test seed germination, and how to sow seeds and grow plants "
              "from cuttings.",
        points=[("🌱", "Plants need air, sunlight, nutrients and water, plus the right humidity and temperature."),
                ("🪴", "A plant nursery is a protected space where young plants are raised before planting out."),
                ("✂️", "Plants are propagated from seeds, stem cuttings and tubers."),
                ("🧪", "The seed germination rate tells how many seeds are likely to sprout.")],
        words=[("🌱", "seedling"), ("🌰", "seed"), ("🪴", "nursery"), ("💧", "water"),
               ("☀️", "sunlight"), ("✂️", "shears"), ("🧤", "gloves"), ("🌿", "cutting")],
        remember="Cocopeat is a growing media used in seedling trays to hold moisture around the roots.",
        pick=[("A plant nursery raises young / old plants before planting out.", "young"),
              ("Plants are propagated from seeds, cuttings and tubers / stones.", "tubers"),
              ("Cocopeat is used as a growing media / fertiliser.", "growing media"),
              ("The germination rate tells how many seeds will sprout / rot.", "sprout")],
        blanks=[("🌱", "Plants need air, sunlight, nutrients and %s to grow.", "water"),
                ("🪴", "A %s is a protected space where young plants are raised.", "nursery"),
                ("✂️", "A stem %s is dipped in rooting hormone before planting.", "cutting"),
                ("🧪", "The seed %s rate tells how many seeds are likely to sprout.", "germination")],
        ask=[("What do plants need for growth?", "<b>Air, sunlight, nutrients and water</b>, plus the right humidity and temperature."),
             ("Name the three ways of propagating plants.", "<b>Seeds, stem cuttings and tubers</b>."),
             ("What is a plant nursery?", "A protected space where <b>young plants are raised</b> before planting out.")]),
    2: dict(  # School Habitat Garden
        teach="This project teaches how to make a habitat garden that attracts animals. You learn the four "
              "things every animal needs — space, shelter, food and water — which animals live around us, and "
              "about wildlife sanctuaries and national parks that keep animals safe.",
        points=[("🏡", "Every animal's habitat needs space, shelter, food and water."),
                ("🌼", "A habitat garden attracts animals by providing these four needs."),
                ("🐦", "Animals like pigeons, sparrows, squirrels and butterflies live around us."),
                ("🛡️", "A sanctuary is a safe place where an animal's needs are met.")],
        words=[("🐦", "bird"), ("🦋", "butterfly"), ("🐿️", "squirrel"), ("🕸️", "spider"),
               ("🏡", "habitat"), ("💧", "water"), ("🪺", "nest"), ("🛡️", "sanctuary")],
        remember="Kaziranga is famous for the one-horned rhinoceros; Kanha protects the barasingha (swamp deer).",
        pick=[("Every animal's habitat needs space, shelter, food and water / money.", "water"),
              ("Pigeons naturally live on cliffs / rivers.", "cliffs"),
              ("A sanctuary is a safe / crowded place where needs are met.", "safe"),
              ("Kaziranga is famous for the one-horned rhinoceros / tiger.", "one-horned rhinoceros")],
        blanks=[("🏡", "Every animal's habitat needs space, shelter, %s and water.", "food"),
                ("🐦", "House sparrows like to shelter in dense trees and %s.", "bushes"),
                ("🛡️", "A %s is a safe place where an animal's needs are met.", "sanctuary"),
                ("🦏", "Kaziranga National Park is famous for the one-horned %s.", "rhinoceros")],
        ask=[("What four things does every animal need?", "<b>Space, shelter, food and water</b>."),
             ("What does the word 'sanctuary' mean?", "A <b>safe place where one's needs are met</b>."),
             ("Which animal is Kaziranga National Park famous for?", "The <b>one-horned rhinoceros</b>.")]),
    3: dict(  # Tie and Dye
        teach="This project teaches tie and dye — a resist-dye craft. You learn what resist dyeing is, the "
              "techniques of Bandhani, Batik, Leheriya and Shibori, how to make natural dyes from vegetables, "
              "fruits and spices, and how fixers set the colour.",
        points=[("🎨", "Tie and dye is a resist-dye technique — the tied parts resist the dye and stay uncoloured."),
                ("🧵", "Bandhani means 'to bind or tie' and is practised in Rajasthan and Gujarat."),
                ("🌀", "Leheriya makes a wave pattern; Shibori is a Japanese technique meaning 'to wring or squeeze'."),
                ("🥬", "Natural dyes come from turmeric, beetroot, spinach and flowers; salt or vinegar fixes the colour.")],
        words=[("🎨", "dye"), ("🧵", "thread"), ("🌀", "pattern"), ("🟡", "turmeric"),
               ("🔴", "beetroot"), ("🧂", "fixer"), ("🧣", "fabric"), ("💍", "nakhli")],
        remember="A fixer such as salt or vinegar sets the colour so it does not wash out or bleed.",
        pick=[("In tie and dye, the tied part resists / absorbs the dye.", "resists"),
              ("Bandhani literally means to bind or tie / cut and sew.", "bind or tie"),
              ("Beetroot gives a pink-red / blue dye.", "pink-red"),
              ("Shibori is a Japanese / Indian tie and dye technique.", "Japanese")],
        blanks=[("🎨", "In a %s-dye technique, the tied parts stay uncoloured.", "resist"),
                ("🧵", "Bandhani literally means 'to bind or %s'.", "tie"),
                ("🟡", "Turmeric or marigold flowers give a %s dye.", "yellow"),
                ("🧂", "A fixer such as %s or vinegar sets the colour.", "salt")],
        ask=[("What is a resist-dye technique?", "A way of dyeing that <b>stops the dye colouring some parts</b>, leaving a pattern."),
             ("What does 'Bandhani' mean?", "It means <b>'to bind or tie'</b>."),
             ("Which natural dye gives a yellow colour?", "<b>Turmeric or marigold flowers</b>.")]),
    4: dict(  # AI Assistant
        teach="This project teaches how to build an AI Assistant. You learn what intelligence, Artificial "
              "Intelligence and Machine Learning are, what data and a prompt are, what AI can and cannot do, "
              "and how to collect data and train a model using tools like Teachable Machine.",
        points=[("🧠", "Intelligence is the ability to learn and use what you have learnt in new situations."),
                ("🤖", "AI is when machines become intelligent; Machine Learning teaches them to recognise data."),
                ("🗂️", "Data is any information we can see, hear or record — words, numbers, pictures or sounds."),
                ("💡", "AI can be taught to see, listen and speak, but it can never feel emotions.")],
        words=[("🤖", "AI"), ("🧠", "learning"), ("🗂️", "data"), ("💬", "prompt"),
               ("📷", "image"), ("🔍", "Google Lens"), ("🧩", "model"), ("📝", "algorithm")],
        remember="An algorithm is a detailed, step-by-step list of instructions for getting work done through a machine.",
        pick=[("Intelligence is the ability to learn / forget and use it in new situations.", "learn"),
              ("Machine Learning teaches a machine to recognise / ignore data.", "recognise"),
              ("Data is information we can see, hear or record / smell.", "record"),
              ("AI can / cannot feel emotions like humans.", "cannot")],
        blanks=[("🤖", "When machines become intelligent, it is called Artificial %s.", "Intelligence"),
                ("🗂️", "Any information we can see, hear or record is called %s.", "data"),
                ("💬", "A set of instructions you give an AI tool is called a %s.", "prompt"),
                ("📝", "A detailed step-by-step list of instructions for a machine is an %s.", "algorithm")],
        ask=[("What is intelligence?", "The ability to <b>learn and use what you have learnt</b> in new situations."),
             ("What is data?", "Any information we can <b>see, hear or record</b> — words, numbers, pictures or sounds."),
             ("What is one thing AI cannot do?", "It can never <b>feel emotions</b> the way humans do.")]),
    5: dict(  # Storytime with Puppets
        teach="This project teaches storytelling with puppets. You learn what a puppet and puppetry are, how "
              "to write a script with scenes, dialogues and effects, what props and a character sketch are, and "
              "how to make puppets from everyday materials and put on a show.",
        points=[("🎭", "A puppet is a human or animal figure moved by a puppeteer, by hand, rods or strings."),
                ("📜", "A script gives the step-by-step scenes, dialogues, movements and light-and-sound effects."),
                ("🪅", "Props are objects other than puppets used on stage, like a throne or a sword."),
                ("🧦", "Puppets can be made from socks, spoons, balls, vegetables, leaves and cardboard.")],
        words=[("🎭", "puppet"), ("🧵", "string"), ("📜", "script"), ("🪅", "props"),
               ("🧦", "sock"), ("🎬", "scene"), ("🔦", "light"), ("🎵", "sound")],
        remember="Puppetry is the art of moving puppets by hand, rods or strings to narrate a story.",
        pick=[("A puppet is moved by a puppeteer / motor.", "puppeteer"),
              ("A script gives the scenes, dialogues and effects / recipes.", "effects"),
              ("Props are objects other than / the same as the puppets.", "other than"),
              ("A sock puppet is moved by wearing it over your hand / foot.", "hand")],
        blanks=[("🎭", "A puppet is a human or animal figure moved by a %s.", "puppeteer"),
                ("📜", "The step-by-step flow of scenes and dialogues is called a %s.", "script"),
                ("🪅", "Objects other than puppets used on stage are called %s.", "props"),
                ("🧦", "A %s puppet is moved by wearing it over your hand.", "sock")],
        ask=[("What is a puppet?", "A <b>human or animal figure</b> that is moved by a puppeteer."),
             ("What is a script?", "The <b>step-by-step flow</b> of scenes, dialogues, movements and effects."),
             ("What are props?", "<b>Objects other than puppets</b> used on stage, like a throne or a sword.")]),
    6: dict(  # Family Health Handbook
        teach="This project teaches how to care for your family's health. You learn what family health is and "
              "the factors that affect it, healthy habits for diet, sleep and fitness, basic first-aid and the "
              "ORS recipe, and whom to ask for help, including the emergency numbers.",
        points=[("❤️", "Family health is the physical, mental and emotional well-being of every family member."),
                ("🥗", "Health depends on diet, physical fitness, sleep, mental well-being and the environment."),
                ("😴", "Students aged 6–13 need about 9–11 hours of sleep; drink 6–8 glasses of water a day."),
                ("🩹", "First-aid is emergency help given before taking the patient to a doctor.")],
        words=[("❤️", "health"), ("🥗", "diet"), ("😴", "sleep"), ("🏃", "fitness"),
               ("💧", "water"), ("🩹", "first-aid"), ("🧂", "ORS"), ("🏥", "clinic")],
        remember="ORS is made from 1 litre of water, half a teaspoon of salt and 8 teaspoons of sugar, stirred well.",
        pick=[("Family health is physical, mental and emotional / only physical well-being.", "emotional"),
              ("Students aged 6–13 need about 9–11 / 3–4 hours of sleep.", "9–11"),
              ("You should drink about 6–8 / 1–2 glasses of water a day.", "6–8"),
              ("The national emergency number is 112 / 100 only.", "112")],
        blanks=[("❤️", "Family health is the physical, mental and %s well-being of a family.", "emotional"),
                ("😴", "Our body repairs itself when we %s.", "sleep"),
                ("🧂", "ORS is made from water, half a teaspoon of salt and 8 teaspoons of %s.", "sugar"),
                ("🚑", "The national number for an ambulance is %s.", "108")],
        ask=[("What is family health?", "The <b>physical, mental and emotional well-being</b> of every family member."),
             ("How do you prepare an ORS solution?", "In 1 litre of water add <b>half a teaspoon of salt and 8 teaspoons of sugar</b>, then stir."),
             ("What are the emergency numbers to remember?", "<b>112</b> (police, ambulance, fire) and <b>108</b> (ambulance).")]),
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

SUMMARY, QBANK = sheets("class7_voc", DATA, "en")
