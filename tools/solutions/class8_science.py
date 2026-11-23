"""Class 8 Science — "Curiosity" (English): illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (hecu1 series, Reprint 2026-27) that were
downloaded and read. The "Keep the curiosity alive" exercises and the chapter
text ("Snapshots") are the source of truth; questions that depend on the
student's own observation, drawing, experiment or local place are marked
own(...) instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The investigative world of science", "1 to 5",
        do("\U0001F52C", "Answer about what Grade 8 science is."),
        answers((("What new step does Grade 8 science take?", "it enters the " + key("Investigative World of Science") + " — we learn how to " + key("find new facts") + ", not just learn facts"),
                 ("What does investigation in science mean?", "asking " + key("focused questions") + ", designing simple " + key("experiments") + " to answer them, and using observations to improve our understanding"),
                 ("What do the root and the kite on the page numbers stand for?", "the " + key("root") + " stands for staying grounded in real observation; the " + key("kite") + " stands for letting curiosity and ideas take flight"),
                 ("What is systematic investigation?", "changing " + key("one thing at a time") + ", observing or measuring carefully, keeping notes, and asking new questions after each round"))),
        tip("The puri example:", "even a simple everyday puffing of a puri is investigated by asking what we can change (thickness, flour, oil temperature) and what we can observe (does it puff? how long?).")))
    s.append(card(2, "A tour of the year", "3 to 5",
        do("\U0001F9ED", "Answer about the journey ahead in Grade 8."),
        answers((("Where does this year's journey begin and end?", "from the " + key("tiny microbes") + " we cannot see to " + key("planet-wide challenges") + " like a warming Earth"),
                 ("Name a few stops on the journey.", key("microbes and health") + ", electricity's effects, forces and pressure, particles of matter, light, the sky, ecosystems and our planet"),
                 ("Why is the final chapter about the Earth?", "to put it all together and understand what makes Earth " + key("'just right' for life") + " and the challenges it now faces"),
                 ("Who is at the heart of both the problem and the solution?", key("us") + " — humans influence Earth's climate, and can use science to understand and guide our actions"))),
        tip("All connected:", "a discovery in one area of science inspires questions in another; physics, chemistry, biology and earth science are woven together.")))
    s.append(card(3, "Probe and ponder", "1",
        do("❓", "The opening question on page 1."),
        own("Write your own question that makes you curious about the world (page 1 asks you to). There are no wrong questions — a good scientist starts with wonder. To be a wise person, keep asking 'why' and 'what happens if...?'")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Cells — the microscope's discovery", "9 to 13",
        do("\U0001F52C", "Answer about cells and the microscope."),
        answers((("What is a cell?", "the " + key("basic unit of life") + " — the body of every living organism is made up of one or more cells"),
                 ("Who first used the word 'cell'?", key("Robert Hooke") + " (1665), who saw tiny empty boxes in a slice of cork, like a honeycomb"),
                 ("Who is the Father of Microbiology?", key("Antonie van Leeuwenhoek") + ", the first to clearly see bacteria and blood cells"),
                 ("Name the three basic parts of a cell.", "the " + key("cell membrane") + ", the " + key("cytoplasm") + ", and the " + key("nucleus")),
                 ("Which extra layer do plant cells have?", "a " + key("cell wall") + " outside the cell membrane, which gives the plant rigidity and strength"))),
        tip("Different shapes:", "a muscle cell is spindle-shaped and a nerve cell is long and branched — a cell's shape is suited to the job it does.")))
    s.append(card(2, "Microorganisms and their roles", "15 to 24",
        do("\U0001F9A0", "Answer about the tiny invisible living world."),
        answers((("What are microorganisms?", "living things too " + key("small to see with the naked eye") + "; four kinds are " + key("bacteria, fungi, protozoa and some algae")),
                 ("How do microbes clean the environment?", "fungi and bacteria " + key("decompose") + " dead plants, animals and waste into simple, nutrient-rich substances that go back to the soil"),
                 ("How does yeast make dough rise?", "yeast respires and releases " + key("carbon dioxide") + ", whose bubbles make the dough soft and fluffy (and a little alcohol gives the smell)"),
                 ("Which bacterium sets curd?", key("Lactobacillus") + " — it ferments milk and makes " + key("lactic acid") + ", which turns it sour"),
                 ("What do Rhizobium bacteria in root nodules do?", "they " + key("trap nitrogen from the air") + " and enrich the soil for legumes like beans and peas"))),
        tip("Unicellular vs multicellular:", "bacteria and protozoa are single-celled; fungi may be one-celled (yeast) or many-celled (mould); plants and animals are multicellular.")))
    s.append(card(3, "Keep the curiosity alive (I)", "25 to 26",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q2(i). Aanandi's balloon on test tube B (sugar + yeast) inflated. Why?", key("(c)") + " — the yeast produced a " + key("gas (carbon dioxide)") + " that inflated the balloon"),
                 ("Q2(ii). She bubbles that gas through lime water. What is she finding out?", "whether the gas is " + key("carbon dioxide") + " — lime water turns milky if it is"),
                 ("Q3. Why does the bean farmer skip nitrogen fertiliser?", "bean roots have " + key("Rhizobium") + " in their nodules that fix nitrogen from the air, so the soil is naturally enriched"),
                 ("Q5. Identify the microbes.", "(i) " + key("bacteria") + "; (ii) " + key("yeast") + "; (iii) " + key("Rhizobium bacteria")),
                 ("Q8. Why does curd left out become more sour?", "the " + key("Lactobacillus") + " keeps multiplying and making more lactic acid; warmth speeds up this fermentation"))),
        tip("Q9 (flask A + lime water B):", "sugar solution in A ferments and gives off carbon dioxide; the gas turns the lime water in B milky; with no yeast, nothing happens.")))
    s.append(card(4, "Keep the curiosity alive (II)", "25 to 26",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q4. Snehal's pits — A (peels + dried leaves), B (peels only). What is she testing?", "how " + key("decomposition / manure formation") + " differs, i.e. the effect of adding dried leaves on the breakdown of waste by microbes"),
                 ("Q7. Bread near the sink vs in the fridge after three days?", "the slice near the sink grows " + key("mould") + " (warm and moist); the fridge one stays fresh, as " + key("cold slows microbial growth")),
                 ("Q1. Label the cell diagram.", "picture item — write " + key("nucleus, cytoplasm, chloroplast, cell wall, cell membrane and nucleoid") + " in their correct places on the diagram in your book"),
                 ("Q6. Design a test that microbes need warmth, air and moisture.", "keep the same food in jars that differ in " + key("one condition at a time") + " (warm/cold, air/sealed, moist/dry) and see where microbes grow"))),
        tip("Microbes everywhere:", "they live in water, soil, air and even inside our gut, where friendly bacteria help us digest food.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Health and kinds of disease", "29 to 36",
        do("\U0001FA7A", "Answer about health and disease."),
        answers((("What does being healthy really mean?", "complete " + key("physical, mental and social well-being") + " — not just the absence of disease"),
                 ("What are communicable (infectious) diseases?", "diseases that " + key("spread") + ", caused by " + key("pathogens") + " like bacteria, viruses and worms"),
                 ("What are non-communicable diseases?", "diseases that do " + key("not spread") + " — like diabetes, asthma and cancer — linked to lifestyle, diet and environment"),
                 ("What is the difference between signs and symptoms?", key("symptoms") + " are what we feel (pain, tiredness); " + key("signs") + " are what can be seen or measured (fever, rash)"))),
        tip("Spread less:", "wash hands with soap, cover the mouth and nose when coughing, keep food and water clean, and rest at home when unwell.")))
    s.append(card(2, "Immunity, vaccines and medicines", "37 to 42",
        do("\U0001F489", "Answer about the body's defence."),
        answers((("What is immunity?", "the body's natural ability to " + key("fight disease") + ", using a special " + key("immune system")),
                 ("What does a vaccine do?", "it " + key("trains the immune system") + " to recognise and attack a germ, giving acquired immunity — it is " + key("preventive, not curative")),
                 ("Who discovered the first vaccine?", key("Edward Jenner") + ", who found that cowpox protected people from smallpox"),
                 ("What are antibiotics, and what are their limits?", "medicines that " + key("kill bacteria") + "; they do " + key("not work against viruses") + " (cold, flu) or protozoa"),
                 ("What is antibiotic resistance?", "when bacteria " + key("survive and multiply") + " despite the antibiotic, caused by its overuse or incomplete doses"))),
        tip("Use wisely:", "take antibiotics only when a doctor prescribes them, in the correct dose and for the full duration, to keep them effective.")))
    s.append(card(3, "Keep the curiosity alive (I)", "42 to 45",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Group the diseases.", key("Communicable") + ": cold and flu, typhoid, chickenpox. " + key("Non-communicable") + ": diabetes, asthma"),
                 ("Q2. Which are the non-communicable diseases?", key("(b) (ii) and (iii)") + " — asthma and diabetes"),
                 ("Q9. Why no antibiotic for a cold, cough or flu?", "these are " + key("viral") + " infections, and antibiotics only act on " + key("bacteria") + ", not viruses; needless use causes resistance"),
                 ("Q10. Which spread through water fouled by an infected person's excreta?", key("Hepatitis A, Poliomyelitis and Cholera") + " (not TB or chickenpox, which spread through air)"),
                 ("Q11. Why is the second response to a germ stronger?", "the immune system " + key("remembers") + " the germ from the first time (memory), so it responds faster and stronger"))),
        tip("Q6 (Saniya's claim):", "ask her — do antibiotics cure viral or protozoal diseases? They do not, so 'antibiotics cure any infection' is wrong.")))
    s.append(card(4, "Keep the curiosity alive (II)", "43 to 44",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q7. Dengue cases: Jan 10, Feb 12, Mar 15, Apr 18, May 22, Jun 40, Jul 65, Aug 65, Sep 65, Oct 30, Nov 30, Dec 20.", "(i) highest in " + key("July, August and September") + " (65 each); (ii) lowest in " + key("January") + " (10)"),
                 ("Q7(iii). Why do cases peak then?", "the " + key("monsoon rains") + " leave still water where mosquitoes breed, so dengue rises"),
                 ("Q3 and Q5. Flu at school; an uncle who smokes.", own("these ask you to respond kindly and sensibly — send sick students home, keep clean and masked; gently tell your uncle how smoking harms health. Answer in your own caring words")),
                 ("Q8. Health-campaign messages.", own("write your own key messages — e.g. wash hands, eat a balanced diet, exercise, say no to tobacco, get vaccinated, keep surroundings clean")))),
        tip("Q4 (travel to a malaria area):", "use mosquito nets and repellents, wear long sleeves, remove still water, and watch for fever after the trip.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Magnetic effect and electromagnets", "47 to 52",
        do("\U0001F9F2", "Answer about electricity making magnetism."),
        answers((("What is the magnetic effect of electric current?", "when current flows through a wire, it produces a " + key("magnetic field") + " around it"),
                 ("What is an electromagnet?", "a " + key("current-carrying coil") + " that behaves as a magnet; an " + key("iron core") + " (nail) makes it stronger"),
                 ("Does an electromagnet have poles?", key("Yes") + " — like a bar magnet it has a " + key("North and a South pole")),
                 ("How can you make an electromagnet stronger?", "use " + key("more cells") + " (more current) or " + key("more turns") + " of the coil, or both"),
                 ("How can its poles be reversed?", "by " + key("reversing the direction") + " of the current"))),
        tip("Lifting electromagnet:", "cranes in scrap yards switch a strong electromagnet ON to lift iron objects and OFF to drop them.")))
    s.append(card(2, "Heating effect and cells", "52 to 58",
        do("\U0001F525", "Answer about heat and sources of current."),
        answers((("What is the heating effect of electric current?", "a current-carrying wire " + key("gets hot") + ", because its " + key("resistance") + " turns electrical energy into heat"),
                 ("Why is nichrome used in heaters?", "it has " + key("high resistance") + ", so it " + key("generates more heat") + " for a given current"),
                 ("What does heat generated in a wire depend on?", "the " + key("material, thickness, length") + " of the wire and the " + key("time") + " the current flows"),
                 ("How does a Voltaic cell make electricity?", "a " + key("chemical reaction") + " between two different metal electrodes and an " + key("electrolyte") + " produces current"),
                 ("What is a dry cell?", "a cell whose electrolyte is a " + key("moist paste") + " — a zinc container (−) and a carbon rod (+); it is single-use"))),
        tip("Rechargeable:", "rechargeable batteries (phones, laptops, inverters, vehicles) can be charged and reused, but slowly wear out over time.")))
    s.append(card(3, "Keep the curiosity alive (I)", "58 to 60",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Fill the blanks.", "(i) the solution in a Voltaic cell is the " + key("electrolyte") + "; (ii) a current-carrying coil behaves like a " + key("magnet")),
                 ("Q2. True or False.", "(i) dry cells less portable than Voltaic cells — " + key("False") + "; (ii) a coil is an electromagnet only when current flows — " + key("True") + "; (iii) one cell attracts more clips than two — " + key("False")),
                 ("Q3. Nichrome wire warms AND deflects a compass. Which is correct?", key("(c)") + " — both the heating and the magnetic effect happen together"),
                 ("Q5. Why is nichrome used for heaters?", key("(ii)") + " — it generates more heat for a given current (high resistance)"))),
        tip("Q4 match:", "Voltaic cell – chemical reactions; Electric iron – heating effect; Nichrome wire – best for a heater; Electromagnet – magnetic effect.")))
    s.append(card(4, "Keep the curiosity alive (II)", "59 to 61",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q8. The lifting magnet stops lifting but the wire is still warm. Why?", "the cell has " + key("run down") + " from being left ON, so the current is now too weak to magnetise; the small current still heats the wire"),
                 ("Q9. In which case does the LED glow — lemon juice or pure water?", "with " + key("lemon juice") + " (an electrolyte that conducts); " + key("pure water") + " does not conduct, so it will not glow"),
                 ("Q10. Neha slides the iron nail out of the coil. Will it still deflect the compass?", key("Yes") + ", the coil alone still deflects it, but the deflection is " + key("less") + " without the iron core"),
                 ("Q11. Four coils of iron, copper, aluminium, nichrome — which deflect the compass?", key("(iv) all four") + " — every coil carries current, so each produces a magnetic field"))),
        tip("Q6 (electric heating):", "electric heaters are cleaner, give no smoke, are easy to switch on and off and control, and are safer indoors than burning firewood.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Forces — push and pull", "63 to 70",
        do("\U0001F4AA", "Answer about what a force does."),
        answers((("What is a force?", "a " + key("push or a pull") + " on an object that comes from its interaction with another object"),
                 ("What is the SI unit of force?", "the " + key("newton (N)")),
                 ("What can a force do?", "change an object's " + key("speed, direction") + " of motion, or both, and also change its " + key("shape")),
                 ("What are contact and non-contact forces?", key("contact") + ": muscular and frictional; " + key("non-contact") + ": magnetic, gravitational and electrostatic"),
                 ("What is friction?", "the force that " + key("opposes motion") + " when an object moves or tries to move over a surface"))),
        tip("Friction, friend and foe:", "friction lets us walk and grip, but also slows things down and wastes energy — that is why we slip on smooth, low-friction ice.")))
    s.append(card(2, "Gravity, weight and buoyancy", "71 to 77",
        do("\U0001F30D", "Answer about gravity and floating."),
        answers((("What is gravitational force?", "the force with which the Earth " + key("attracts objects towards itself") + "; it is always an " + key("attractive") + " force"),
                 ("What is the weight of an object?", "the " + key("gravitational pull") + " of the Earth on it, measured in " + key("newton (N)")),
                 ("How do mass and weight differ?", key("mass") + " (the amount of matter) stays the same everywhere; " + key("weight") + " can change from place to place"),
                 ("What is buoyant force (upthrust)?", "the " + key("upward force") + " a liquid applies on an object placed in it"),
                 ("When does an object float or sink?", "it " + key("floats") + " if the buoyant force balances its weight; it " + key("sinks") + " if its weight is more"))),
        tip("Moon weight:", "an object weighs about one-sixth as much on the Moon because the Moon's gravity is about one-sixth of the Earth's — but its mass is unchanged.")))
    s.append(card(3, "Keep the curiosity alive (I)", "77 to 78",
        do("\U0001F4DD", "Worked answers to the exercises."),
        match([("\U0001F392", "Muscular force"), ("\U0001F9F2", "Magnetic force"), ("\U0001F3CF", "Frictional force"), ("\U0001F34E", "Gravitational force"), ("\U0001F388", "Electrostatic force")],
              [("", "Child lifts a bag"), ("", "Compass points North"), ("", "Ball stops on its own"), ("", "Fruit falls from a tree"), ("", "Rubbed balloon pulls hair")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Q2 True/False:", "(i) a force is always needed to change speed — True; (ii) friction increases a rolling ball's speed — False (it slows it); (iii) no force between two charges nearby — False.")))
    s.append(card(4, "Keep the curiosity alive (II)", "78 to 79",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q3. Two rubbed balloons are brought near. What happens?", "they carry the " + key("same charge") + ", so they " + key("repel") + " each other (like charges repel)"),
                 ("Q4. A coin sinks but a wooden block floats. Explain.", "the coin is " + key("denser") + " than water (weight beats buoyancy), so it sinks; the wood is " + key("less dense") + ", so it floats"),
                 ("Q5. Forces on a ball thrown upward?", "throughout, " + key("gravity acts downward") + "; going up, air resistance also acts downward; coming down, air resistance acts upward"),
                 ("Q9. Why is weight on the Moon one-sixth?", "the Moon's " + key("gravitational pull") + " is about one-sixth of Earth's; the object's " + key("mass stays the same")),
                 ("Q10. Objects 1, 2, 3 dip to different depths in water. Which is heaviest?", key("w1 > w2 > w3") + " (option ii) — object 1 sinks deepest, so it is the heaviest"))),
        tip("Q6 and Q7:", "to stop the ball sooner, add friction (a rougher surface); to go farther, make it smoother. We slip on ice because its friction is very low.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Pressure", "81 to 86",
        do("\U0001F9F3", "Answer about force over area."),
        answers((("What is pressure?", key("force per unit area") + " (pressure = force ÷ area)"),
                 ("What is the SI unit of pressure?", "the " + key("newton per square metre (N/m²)") + ", also called the " + key("pascal (Pa)")),
                 ("Why do broad straps hurt less than narrow ones?", "the same force is spread over a " + key("larger area") + ", so the pressure on the shoulder is less"),
                 ("Do liquids and gases exert pressure?", key("Yes") + " — they press on the " + key("walls and base") + " of their container, in all directions"),
                 ("What is atmospheric pressure?", "the pressure exerted by the " + key("air around us")))),
        tip("Water tank high up:", "pressure from a liquid column depends on its height, so a tank placed higher gives water at greater pressure below.")))
    s.append(card(2, "Winds, storms and cyclones", "87 to 93",
        do("\U0001F300", "Answer about moving air and cyclones."),
        answers((("What causes winds to blow?", "differences in " + key("air pressure") + " — air moves from " + key("higher to lower pressure")),
                 ("How does warm air create low pressure?", "warm air " + key("rises") + ", leaving a low-pressure area that cooler, heavier air rushes in to fill"),
                 ("What is needed to form a thunderstorm?", key("moisture and strong winds") + "; up-and-down winds rub ice and water, building electric charges in the clouds"),
                 ("What causes lightning?", "the " + key("meeting of positive and negative charges") + " within a cloud, between clouds, or between a cloud and the ground"),
                 ("How does a cyclone form?", "warm moist sea air rises and condenses, releasing heat; this deepens a " + key("low-pressure") + " centre and, with Earth's rotation, a spinning cyclone forms"))),
        tip("The eye:", "the centre of a cyclone, the eye, is calm and has the lowest pressure, but the ring around it has violent winds and heavy rain.")))
    s.append(card(3, "Keep the curiosity alive (I)", "94 to 95",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1(i). Water poured into connected vessels P, Q, R settles at...", key("(d) equal in all three") + " — a liquid finds the same level in connected vessels"),
                 ("Q1(ii). Rubber sucker M on a smooth surface, N on a rough one?", key("(c)") + " — M sticks (air pushed out, atmosphere holds it); N does not (air leaks in)"),
                 ("Q1(iii). To get water at more pressure on the ground floor?", key("(a) increase the height H") + " of the tank"),
                 ("Q1(iv). Vessels A and B, water to the same level. Pressure and force at the base?", key("(b)") + " — pressures are equal, but the force is more on the wider base: F_A < F_B"),
                 ("Q2. True or False.", "(i) air flows high to low pressure — " + key("True") + "; (ii) liquids press only at the bottom — " + key("False") + "; (iii) the eye is stormy — " + key("False") + "; (iv) safer in a car — " + key("True")))),
        tip("Q3:", "standing on sand you sink more than lying down, because the small area of your feet gives greater pressure for the same weight.")))
    s.append(card(4, "Keep the curiosity alive (II)", "95 to 96",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q4. Elephant weight 20000 N, one foot 0.25 m², four feet. Pressure?", "area = 4 × 0.25 = 1 m²; pressure = 20000 ÷ 1 = " + key("20000 Pa")),
                 ("Q5. Boat A (7 m², 5 people) vs Boat B (3.5 m², 3 people), each 700 N. More pressure?", "A: 3500 ÷ 7 = 500 Pa; B: 2100 ÷ 3.5 = 600 Pa — " + key("Boat B by 100 Pa")),
                 ("Q6. Would lightning happen if air and clouds were good conductors?", key("No") + " — charge would leak away gradually; lightning needs air to be an " + key("insulator") + " so charge builds up and discharges"),
                 ("Q9. Trees along the coast lean toward A (a summer afternoon). Which side is land?", key("A is land") + " — by day a sea breeze blows from sea to land, toward A, so A is the land and B the sea"),
                 ("Q13. Why are holes made in banners and hoardings?", "to let " + key("air pass through") + ", lowering the wind's force on them so they are not torn or knocked over"))),
        tip("Q7 (two balloons in a bottle):", "both balloons bulge, and equally, because they are at the same depth and a liquid presses equally in all directions at the same depth.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Matter is made of particles", "99 to 109",
        do("\U0001F9F1", "Answer about the tiny particles of matter."),
        answers((("What is matter made of?", "extremely " + key("small particles") + " held together by " + key("forces of attraction")),
                 ("How strong are the attractions in solids, liquids and gases?", key("strongest in solids") + ", a little weaker in liquids, and " + key("weakest in gases")),
                 ("Is there space between particles?", key("Yes") + " — even closely-packed solids have small gaps; the spaces contain " + key("nothing at all")),
                 ("Why does sugar dissolve in water but sand does not?", "water particles can pull sugar particles apart and spread them; sand's particles are held too " + key("strongly") + " to be pulled out"))),
        tip("Thermal energy decides the state:", "low heat energy keeps particles close (solid); more energy lets them move around (liquid); lots of energy frees them (gas).")))
    s.append(card(2, "How particles move", "109 to 112",
        do("\U0001F4A8", "Answer about particle motion."),
        answers((("What does potassium permanganate in water show?", "its colour spreads until the whole water is uniform — proof that " + key("particles are always moving")),
                 ("Where does it spread fastest?", "in " + key("hot water") + ", because particles move faster when heated; slowest in ice-cold water"),
                 ("How does the smell of an incense stick reach you?", "its particles " + key("spread through the air") + ", because moving air particles knock them across the room"),
                 ("Compare the three states.", key("solids") + ": fixed shape and volume; " + key("liquids") + ": fixed volume, no fixed shape; " + key("gases") + ": no fixed shape or volume"))),
        tip("Interparticle spacing:", "the space between particles is smallest in solids, a little more in liquids, and largest in gases.")))
    s.append(card(3, "Keep the curiosity alive", "113 to 114",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. The main difference between solids and liquids is that the particles are...", key("(iv)") + " closely packed in solids and move past each other in liquids"),
                 ("Q2(vi). 'On heating camphor, the energy is released as a smell.' True?", key("False") + " — heat makes camphor change to vapour; the smell is its particles " + key("spreading") + ", not energy becoming smell"),
                 ("Q3. Remove all particles from a chair — what happens?", key("(iii) nothing of the chair remains") + " — the chair is made entirely of particles"),
                 ("Q4. Why do gases mix easily but solids do not?", "gas particles are " + key("far apart and move freely") + "; solid particles are tightly packed and cannot move about"),
                 ("Q9. Why does ocean water taste salty though salt is unseen?", "the salt has " + key("dissolved") + " — its tiny particles spread evenly among the water particles, too small to see but still tasted"))),
        tip("Q10:", "rice grains and flour are solids — each grain keeps its own shape; only the heap of many grains takes the shape of the jar.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Mixtures, elements and compounds", "117 to 125",
        do("\U0001F9EA", "Answer about the kinds of matter."),
        answers((("What is a mixture?", "two or more substances mixed together where each " + key("keeps its own properties") + " and they do not react chemically"),
                 ("What is a pure substance?", "one made of the " + key("same kind of particles") + " — it is either an " + key("element") + " or a " + key("compound")),
                 ("What is an element?", "the " + key("simplest substance") + ", which cannot be broken into simpler ones — the building block of matter"),
                 ("What is a compound?", "two or more elements " + key("chemically combined in a fixed ratio") + ", with properties different from its elements"))),
        tip("Uniform or not:", "salt or sugar in water is a uniform mixture; chalk, sand or sawdust in water is a non-uniform mixture.")))
    s.append(card(2, "The iron and sulfur experiment", "126 to 130",
        do("\U0001FA99", "Answer about the classic activity."),
        answers((("What is Sample A, the mixture of iron and sulfur?", "a " + key("mixture") + " — the black iron and yellow sulfur are still seen and keep their properties"),
                 ("How can iron be separated from Sample A?", "with a " + key("magnet") + ", which attracts the iron filings but not the sulfur"),
                 ("What is Sample B, formed on heating?", key("iron sulfide") + ", a " + key("compound") + " — uniform in colour, not attracted by a magnet, and cannot be separated"),
                 ("What are minerals?", "natural solid substances of fixed composition — mostly " + key("compounds") + ", but a few (gold, sulfur) are " + key("pure elements")))),
        tip("New properties:", "iron sulfide behaves nothing like iron or sulfur — forming a compound gives a substance entirely new properties.")))
    s.append(card(3, "Keep the curiosity alive (I)", "131 to 132",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. A + B → C, where A and B cannot be broken down. Which is correct?", key("(iv)") + " — A and B are elements, C is a compound with a fixed composition"),
                 ("Q2. Assertion: air is a mixture. Reason: a mixture forms with no chemical change.", key("(i)") + " — both are true and the Reason correctly explains the Assertion"),
                 ("Q3. Why does water differ from hydrogen and oxygen?", "combining elements makes a compound with " + key("new properties") + " — hydrogen burns and oxygen aids burning, yet water puts out fire"),
                 ("Q4. Which row is all correctly matched?", key("(iii) pure substances") + " — carbon dioxide, iron, oxygen and sugar are all pure"),
                 ("Q5. Iron + moist air → iron oxide; Mg burns in oxygen → magnesium oxide. Classify.", key("elements") + ": iron, magnesium, oxygen; " + key("compounds") + ": iron oxide, magnesium oxide; " + key("mixture") + ": moist air"))),
        tip("Q10:", "iron filings + dilute hydrochloric acid give hydrogen (Gas A), which burns with a 'pop'. Iron + acid → iron chloride + hydrogen.")))
    s.append(card(4, "Keep the curiosity alive (II)", "131 to 132",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q6. Classify the given substances.", key("Elements") + ": aluminium, gold, oxygen, nitrogen, sulfur, hydrogen. " + key("Compounds") + ": carbon dioxide, magnesium oxide, rust, iron sulfide, glucose, water, sodium chloride, baking soda. " + key("Mixtures") + ": sand, seawater, muddy water, air, fruit juice"),
                 ("Q7. What forms when iron filings and sulfur are heated?", key("iron sulfide") + " (a compound) — uniform, not magnetic, not separable. Iron + Sulfur → Iron sulfide"),
                 ("Q8. Can a substance be both an element and a compound?", key("No") + " — an element has one kind of atom; a compound has two or more elements joined; a substance is one or the other"),
                 ("Q11. Two compounds made only of non-metals, with uses?", key("Carbon dioxide") + " (fire extinguishers; fizzy drinks) and " + key("water") + " (drinking; cleaning)"),
                 ("Q12. How is gold both a mineral and a metal?", "it occurs naturally in the Earth as a pure element (a " + key("native mineral") + ") and is lustrous, malleable and a conductor (a " + key("metal") + ")"))),
        tip("Pure substances in Q6:", "all the elements and compounds listed are pure substances; only the mixtures (sand, seawater, muddy water, air, fruit juice) are not.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Solute, solvent and solution", "135 to 141",
        do("\U0001F9C2", "Answer about dissolving."),
        answers((("What is a solution?", "a " + key("uniform mixture") + ", such as salt or sugar dissolved evenly in water"),
                 ("What are the solute and the solvent?", "the " + key("solute") + " is the solid that dissolves; the " + key("solvent") + " is the liquid it dissolves in"),
                 ("What is a saturated solution?", "one holding the " + key("maximum solute") + " that will dissolve at that temperature — no more can dissolve"),
                 ("What is solubility?", "the " + key("maximum amount of solute") + " that dissolves in a fixed quantity (100 mL) of solvent at a given temperature"),
                 ("How does temperature affect solubility?", "for most solids it " + key("increases") + " with heat, while for gases it " + key("decreases") + " with heat"))),
        tip("ORS tastes even:", "every sip of ORS tastes the same because the salt and sugar are spread uniformly through the water — a true solution.")))
    s.append(card(2, "Mass, volume and density", "142 to 148",
        do("⚖️", "Answer about measuring matter."),
        answers((("What are mass and volume?", key("mass") + " is the amount of matter; " + key("volume") + " is the space an object takes up"),
                 ("How do you find the volume of an irregular solid?", "by " + key("displacement") + " — lower it into water and measure the rise in water level"),
                 ("What is density?", key("mass per unit volume") + " (density = mass ÷ volume)"),
                 ("How does temperature change density?", "heating usually " + key("increases volume") + " but not mass, so density " + key("decreases") + " — this is why hot air rises"),
                 ("Why does ice float on water?", "on freezing, water " + key("expands") + " and takes more space, so ice is " + key("less dense") + " than liquid water"))),
        tip("Float or sink:", "an object floats when it is less dense than water and sinks when it is denser — water's density is about 1 g/cm³.")))
    s.append(card(3, "Keep the curiosity alive (I)", "149 to 150",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. True or False.", "(i) oxygen more soluble in hot water — " + key("False") + " (gases are less soluble when hot); (ii) sand in water is a solution — " + key("False") + "; (iii) space occupied is mass — " + key("False") + " (that is volume); (iv) unsaturated holds more than saturated — " + key("False") + "; (v) atmosphere is a uniform mixture — " + key("True")),
                 ("Q3. Oil floats on water. This tells us...", key("(ii) water is denser than oil")),
                 ("Q4. Stone 225 g, volume 90 cm³. Density? Float or sink?", "225 ÷ 90 = " + key("2.5 g/cm³") + " — denser than water, so it " + key("sinks")),
                 ("Q5. Which statement about solutions is correct?", key("(iii)") + " — no more solute can dissolve in a saturated solution at that temperature"),
                 ("Q7. Mass 400 g, volume 40 cm³. Density?", "400 ÷ 40 = " + key("10 g/cm³")))),
        tip("Q2 blanks:", "a solid is immersed and the rise in water level is measured; solubility is the maximum solute in a solvent; density decreases with temperature; a full glucose solution is saturated.")))
    s.append(card(4, "Keep the curiosity alive (II)", "149 to 151",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q6. A 2 L bottle holds 500 mL of water. How much more can it hold?", "2 L = 2000 mL, so " + key("1500 mL") + " more"),
                 ("Q8. Why does an unpeeled orange float but a peeled one sinks?", "the peel traps " + key("air") + ", making the whole orange less dense than water; without the peel it becomes " + key("denser") + " and sinks"),
                 ("Q9. Object A: 200 g, 40 cm³; Object B: 240 g, 60 cm³. Which is denser?", "A = 5 g/cm³, B = 4 g/cm³, so " + key("A is denser")),
                 ("Q10. Clay cube (120 g, 60 cm³) flattened into a sheet. Its density?", "stays the " + key("same") + " (2 g/cm³) — mass and volume do not change, and density does not depend on shape"),
                 ("Q11. Iron block 600 g, density 7.9 g/cm³. Volume?", "600 ÷ 7.9 ≈ " + key("76 cm³")))),
        tip("Q12:", "when the test tube is warmed to ~70 °C the water expands and rises, so its volume grows but mass stays the same — the density decreases.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Spherical mirrors and reflection", "153 to 160",
        do("\U0001FA9E", "Answer about curved mirrors."),
        answers((("What are concave and convex mirrors?", "spherical mirrors that curve " + key("inward (concave)") + " or " + key("outward (convex)")),
                 ("What image does a concave mirror form?", "it can be " + key("enlarged, diminished or same size") + ", and " + key("erect or inverted") + ", depending on the object's distance"),
                 ("What image does a convex mirror always form?", "an image that is always " + key("erect and diminished")),
                 ("State the two laws of reflection.", "the " + key("angle of incidence equals the angle of reflection") + "; and the incident ray, the normal and the reflected ray all lie in " + key("one plane")),
                 ("Which mirror converges light, which diverges it?", "a " + key("concave") + " mirror converges light; a " + key("convex") + " mirror diverges it"))),
        tip("On the road:", "convex mirrors are used as side-view and traffic mirrors because they always give a small, erect image over a wide area.")))
    s.append(card(2, "Lenses", "161 to 165",
        do("\U0001F50D", "Answer about convex and concave lenses."),
        answers((("What is a convex lens like?", "it is " + key("thick in the middle") + " and " + key("converges") + " light — a converging lens"),
                 ("What is a concave lens like?", "it is " + key("thin in the middle") + " and " + key("diverges") + " light — a diverging lens"),
                 ("What image does a convex lens form?", "it may be " + key("enlarged, diminished or same size") + " and " + key("erect or inverted") + ", depending on the object's distance"),
                 ("What image does a concave lens always form?", "an image that is always " + key("erect and diminished")),
                 ("Where are lenses used?", "in " + key("eyeglasses, cameras, telescopes and microscopes") + "; even our eye has a convex lens"))),
        tip("Burning paper:", "a convex lens (and a concave mirror) can focus sunlight to a point and burn paper — never look at the Sun through them.")))
    s.append(card(3, "Keep the curiosity alive (I)", "166 to 168",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. A ray makes 40° with the normal. What angle does the reflected ray make with the mirror?", "reflection is also 40° from the normal, so " + key("(ii) 50°") + " from the mirror (90° − 40°)"),
                 ("Q2. Angle of reflection when the ray is along the normal, or at 20°?", "(i) along the normal → " + key("0°") + "; (ii) tilted mirror, ray along its normal → " + key("0°") + "; (iii) 20° from the normal → " + key("20°")),
                 ("Q5. Light incident along the normal — which is true?", key("(ii) the angle of incidence is 0°")),
                 ("Q7. A woman walks toward a large concave mirror. She sees...", key("(iii)") + " — her inverted image grows, then becomes erect and magnified as she gets close"),
                 ("Q10. Convex mirrors for traffic behind; they give a larger view.", key("(i)") + " — both statements are correct and the Reason explains the Assertion"))),
        tip("Q11:", "if the image is the same size and distance it is a plane mirror; a smaller (diminished) erect image means a convex mirror — so (a) plane, (b) convex, option (iv).")))
    s.append(card(4, "Keep the curiosity alive (II)", "167 to 169",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q8. A magnifying glass over text — what kind of lens, and what happens when moved away?", "a " + key("convex lens") + "; close up the text looks " + key("bigger") + " and erect, but far away the image flips and shrinks"),
                 ("Q9. Match the mirror/lens to its description.", "concave mirror – curves inward; convex mirror – always erect and diminished; convex lens – object behind it may look inverted at some distance; concave lens – object behind always looks diminished"),
                 ("Q3, Q4, Q6. Match the images to the mirrors/lenses.", "identify by the image: a " + key("same-size erect") + " image is the plane mirror/flat glass; a " + key("smaller erect") + " one is the convex mirror/concave lens; an " + key("enlarged or inverted") + " one is the concave mirror/convex lens"),
                 ("Q12. A pencil behind a glass half-filled with water looks...", "bent or broken at the water line, because water acts like a " + key("lens") + " and bends (refracts) the light"))),
        tip("Match by rule:", "for Q3, Q4 and Q6 you compare the drawn images in your book — the governing rule above tells each mirror or lens apart.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Phases of the Moon", "171 to 178",
        do("\U0001F319", "Answer about the Moon's changing shape."),
        answers((("Why does the Moon shine?", "it does not make its own light — it " + key("reflects sunlight")),
                 ("Why does the Moon's shape seem to change?", "as the Moon moves around the Earth we see " + key("different parts of its lit half") + " — these are its phases"),
                 ("How long is one full cycle of phases?", "about a " + key("month")),
                 ("What causes the phases — is it the Earth's shadow?", key("No") + " — the Earth's shadow causes a lunar eclipse; phases come from our changing view of the lit Moon"),
                 ("Can the Moon be seen in the daytime?", key("Yes") + " — the Moon is often visible during the day, not only at night"))),
        tip("Waxing and waning:", "the lit part grows (waxing) from new Moon to full Moon, then shrinks (waning) back to new Moon.")))
    s.append(card(2, "Calendars and satellites", "179 to 186",
        do("\U0001F4C5", "Answer about measuring time and satellites."),
        answers((("What led people to make calendars?", "the repeating " + key("cycles in nature") + " — day, the Moon's phases, and the seasons"),
                 ("How do lunar, solar and luni-solar calendars differ?", key("lunar") + " follow the Moon; " + key("solar") + " follow the seasons (Earth's orbit); " + key("luni-solar") + " follow both"),
                 ("Why do many Indian festivals fall on different dates each year?", "they follow the " + key("Moon's phases") + ", which do not line up with the solar (Gregorian) calendar"),
                 ("What is an artificial satellite?", "a " + key("human-made object") + " launched to orbit the Earth for communication, navigation, weather and research"),
                 ("What is the Moon?", "the Earth's " + key("natural satellite")))),
        tip("ISRO:", "India's space agency ISRO has launched Cartosat, AstroSat, Chandrayaan, Aditya-L1 and Mangalyaan, and even lets students build small satellites.")))
    s.append(card(3, "Keep the curiosity alive (I)", "187 to 188",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. True or False.", "(i) we see only the part reflecting sunlight to us — " + key("True") + "; (ii) Earth's shadow causes phases — " + key("False") + "; (iii) calendars follow predictable cycles — " + key("True") + "; (iv) the Moon is seen only at night — " + key("False")),
                 ("Q2. Amol was born on a full-Moon 6 May. Full Moon every birthday?", key("No") + " — the full Moon follows the lunar cycle, which does not match a fixed solar date, so it falls on different dates each year"),
                 ("Q6. Ravi (crescent rising in the East at sunset) or Kaushalya (gibbous in the East in the afternoon)?", key("Kaushalya") + " is right — a waxing gibbous Moon can be in the eastern sky in the afternoon; a crescent stays near the setting Sun, not rising opposite it"),
                 ("Q9. Vaishali saw the Moon all night, sunset to sunrise. Which phase?", "the " + key("full Moon") + ", which rises at sunset and sets at sunrise"),
                 ("Q12. Which periodic event gives the day, month, year?", "(i) day – Earth's " + key("rotation") + "; (ii) month – the Moon's " + key("phases / revolution") + "; (iii) year – Earth's " + key("revolution") + " around the Sun"))),
        tip("Q5:", "a Moon high overhead at sunset is the first-quarter (half) Moon, and it is in the waxing phase.")))
    s.append(card(4, "Keep the curiosity alive (II)", "187 to 188",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q3. Name two things wrong in Fig. 11.10.", "the " + key("stars are shown on the Moon's disc") + " (the Moon blocks stars behind it), and the " + key("dark/unlit part is shown as visible") + " (we cannot see the Moon's unlit side)"),
                 ("Q4(i). Match the Moon pictures to the phases.", "by the lit part: " + key("fully dark = day of new Moon (B)") + "; thin crescent = three days after new Moon (D); gibbous = three days after full Moon (A); half = a week after full Moon (C); fully lit = full Moon (E)"),
                 ("Q4(ii). Which phase is never seen from Earth?", "the " + key("new Moon") + " — its lit side faces away, so the dark Moon is not seen; we also never see the Moon's far side"),
                 ("Q7. The Moon moves farther and slower. Intercalary month more or less often?", key("Less often") + " — a longer lunar month leaves a smaller gap with the solar year, so the extra month is needed less often"),
                 ("Q8. Show two of 37 full Moons fall in the same solar month.", "3 years have only " + key("36 months") + ", but there are 37 full Moons, so by counting at least two must share a month"))),
        tip("Q10:", "without leap years the calendar drifts about a day every four years, so Independence Day would shift into winter in roughly 700 years.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Habitats and ecosystems", "191 to 198",
        do("\U0001F333", "Answer about how living things fit together."),
        answers((("What is a habitat?", "a place that gives an organism the " + key("right conditions") + " to live and grow"),
                 ("What are biotic and abiotic components?", key("biotic") + " = living (plants, animals, microbes); " + key("abiotic") + " = non-living (air, water, soil, temperature)"),
                 ("What is an ecosystem?", "the " + key("interaction") + " of the biotic and abiotic parts of an area; it may be " + key("terrestrial or aquatic")),
                 ("How are organisms grouped by their role?", key("producers") + " (plants make food), " + key("consumers") + " (eat others), and " + key("decomposers") + " (break down dead matter)"))),
        tip("Food chain and web:", "a food chain shows who eats whom; many chains link up into a food web, and each level is called a trophic level.")))
    s.append(card(2, "Balance, services and threats", "199 to 206",
        do("\U0001F30F", "Answer about keeping nature in balance."),
        answers((("Name the three kinds of relationships between organisms.", key("mutualism") + " (both benefit), " + key("commensalism") + " (one benefits, other unaffected), and " + key("parasitism") + " (one benefits, one harmed)"),
                 ("What do ecosystems give us?", "clean " + key("air, water, food, medicine") + " and " + key("climate regulation") + " — vital for human survival"),
                 ("What threatens ecosystems?", key("pollution, deforestation, habitat loss, climate change") + ", invasive species and overuse of resources"),
                 ("Why is monoculture and chemical overuse unsustainable?", "it " + key("degrades the soil") + ", harms friendly microbes and pollinators, and lets pests become resistant"))),
        tip("Protecting nature:", "national parks and sanctuaries, and sustainable or natural farming, help conserve biodiversity and keep ecosystems healthy.")))
    s.append(card(3, "Keep the curiosity alive", "207 to 208",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Select the wrong statement (population–community–ecosystem).", key("(iii)") + " — an ecosystem is NOT part of a community; it is the reverse, a community is part of an ecosystem"),
                 ("Q2. If all decomposers vanished from a forest?", "dead matter would " + key("pile up") + ", nutrients would not return to the soil, and plants would suffer — decomposers " + key("recycle nutrients")),
                 ("Q3. How did mangroves protect Selvam's village in the 2004 Tsunami?", "the dense mangrove trees and roots act as a " + key("natural barrier") + " that slows the waves and shields the coast"),
                 ("Q4. In Grass → Grasshopper → Frog → Snake, if frogs disappear?", "grasshoppers " + key("increase") + " (no predator) and snakes " + key("decrease") + " (lose their food)"),
                 ("Q6. Why can't an ecosystem have only producers?", "without " + key("consumers and decomposers") + ", dead matter would not be recycled and nutrients would run out, so even producers could not survive"))),
        tip("Q9:", "if the hare population drops, foxes and eagles that eat them decline or switch prey, and the plants hares ate may increase — the whole food web shifts.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Why Earth supports life", "213 to 217",
        do("\U0001F30D", "Answer about our unique planet."),
        answers((("Why is Earth's distance from the Sun just right?", "it lies in the " + key("habitable (Goldilocks) zone") + ", where it is neither too hot nor too cold and " + key("water stays liquid")),
                 ("Why does the Earth's size matter?", "its gravity is " + key("just enough") + " to hold on to the atmosphere, without being so strong that it would crush us"),
                 ("What does the ozone layer do?", "it blocks harmful " + key("ultraviolet (UV) rays") + " from the Sun"),
                 ("How does the magnetic field protect us?", "it acts like a " + key("shield") + ", pushing away harmful high-energy particles (cosmic rays and solar wind)"),
                 ("Why is Venus the hottest planet?", "its thick carbon-dioxide air traps heat — the " + key("greenhouse effect") + " — even though Mercury is closer to the Sun"))),
        tip("Four spheres:", "the atmosphere (air), hydrosphere (water), geosphere (rock and soil) and biosphere (life) interact to sustain life on Earth.")))
    s.append(card(2, "How life continues — reproduction", "219 to 223",
        do("\U0001F331", "Answer about keeping life going."),
        answers((("Why is reproduction essential?", "it ensures the " + key("continuity of life") + " — each kind of organism carries on"),
                 ("What are genes?", "the " + key("genetic instructions") + " stored in every cell that guide how an organism develops"),
                 ("How do asexual and sexual reproduction differ?", key("asexual") + ": one parent makes " + key("exact copies") + "; " + key("sexual") + ": two parents combine instructions, so offspring " + key("vary")),
                 ("What is vegetative propagation?", "a kind of asexual reproduction where a new plant grows from a " + key("part of a plant") + " — a leaf, stem or root"),
                 ("What are gametes?", "special reproductive cells carrying " + key("half the parent's genes") + "; they join in fertilisation to form a complete new cell (zygote)"))),
        tip("Why we differ:", "in sexual reproduction each child gets a different mix of instructions from both parents, so every child is unique.")))
    s.append(card(3, "Keep the curiosity alive (I)", "226 to 227",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. One major reason Mars cannot support life like Earth?", key("(iii)") + " — it lacks a thick atmosphere and liquid water"),
                 ("Q2. An example of geodiversity?", key("(ii)") + " — different landforms like mountains, valleys and deserts"),
                 ("Q3. A smaller Earth (same density) — its atmosphere would...", key("(ii)") + " — escape into space, as its gravity would be too weak to hold it"),
                 ("Q4. Why are offspring different from parents in sexual reproduction?", key("(iv)") + " — they get mixed instructions (genes) from both parents"),
                 ("Q12. Five examples of vegetative propagation.", key("potato, ginger, sugarcane, money plant") + " (stem cutting) and " + key("onion")))),
        tip("Q5:", "the seeds in the wall crack were carried there by wind, water, birds or animals, and the monsoon's water, air and sunlight helped them sprout.")))
    s.append(card(4, "Keep the curiosity alive (II)", "226 to 227",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q7. 'Earth always had climate changes, so warming is nothing new.' Respond.", "past changes were " + key("natural and very slow") + ", so life could adapt; today's warming is " + key("human-caused and fast") + " (burning fossil fuels), so it is dangerous"),
                 ("Q8. If Earth's magnetic field vanished?", "harmful " + key("cosmic rays and solar wind") + " would reach us, stripping the atmosphere, thinning the ozone layer and letting in more UV — a threat to life"),
                 ("Q10. A village gets hotter with unpredictable rain. Cause and two fixes?", "it is " + key("climate change") + "; the village can " + key("plant trees") + " and " + key("harvest / conserve rainwater")),
                 ("Q11. Would no atmosphere affect life, temperature and water?", key("Yes") + " — no oxygen to breathe, no ozone shield, no greenhouse warmth (so extreme cold), and water could not stay liquid; life could not survive"),
                 ("Q9. Three Earth things needed on Mars; which is hardest?", own("name three (air/oxygen, liquid water, warmth, food, radiation shielding) and say which you think is hardest and why — a whole protective atmosphere is very hard to recreate")))),
        tip("Triple planetary crisis:", "climate change, biodiversity loss and pollution together threaten life; cleaner energy, less pollution and protecting nature are the way forward.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Exploring the Investigative World of Science.pdf",
         title="Exploring the Investigative World of Science",
         unit="Curiosity &middot; Thinking like a Scientist", build=ch1),
    dict(number=2, file="02 - The Invisible Living World - Beyond Our Naked Eye.pdf",
         title="The Invisible Living World: Beyond Our Naked Eye",
         unit="Curiosity &middot; Microbes and Cells", build=ch2),
    dict(number=3, file="03 - Health - The Ultimate Treasure.pdf",
         title="Health: The Ultimate Treasure",
         unit="Curiosity &middot; Health and Disease", build=ch3),
    dict(number=4, file="04 - Electricity - Magnetic and Heating Effects.pdf",
         title="Electricity: Magnetic and Heating Effects",
         unit="Curiosity &middot; Effects of Electric Current", build=ch4),
    dict(number=5, file="05 - Exploring Forces.pdf",
         title="Exploring Forces",
         unit="Curiosity &middot; Forces", build=ch5),
    dict(number=6, file="06 - Pressure, Winds, Storms, and Cyclones.pdf",
         title="Pressure, Winds, Storms, and Cyclones",
         unit="Curiosity &middot; Pressure and Cyclones", build=ch6),
    dict(number=7, file="07 - Particulate Nature of Matter.pdf",
         title="Particulate Nature of Matter",
         unit="Curiosity &middot; Particles of Matter", build=ch7),
    dict(number=8, file="08 - Nature of Matter - Elements, Compounds, and Mixtures.pdf",
         title="Nature of Matter: Elements, Compounds, and Mixtures",
         unit="Curiosity &middot; Elements, Compounds and Mixtures", build=ch8),
    dict(number=9, file="09 - The Amazing World of Solutes, Solvents, and Solutions.pdf",
         title="The Amazing World of Solutes, Solvents, and Solutions",
         unit="Curiosity &middot; Solutions and Density", build=ch9),
    dict(number=10, file="10 - Light - Mirrors and Lenses.pdf",
         title="Light: Mirrors and Lenses",
         unit="Curiosity &middot; Mirrors and Lenses", build=ch10),
    dict(number=11, file="11 - Keeping Time with the Skies.pdf",
         title="Keeping Time with the Skies",
         unit="Curiosity &middot; The Moon and Calendars", build=ch11),
    dict(number=12, file="12 - How Nature Works in Harmony.pdf",
         title="How Nature Works in Harmony",
         unit="Curiosity &middot; Ecosystems", build=ch12),
    dict(number=13, file="13 - Our Home - Earth, a Unique Life Sustaining Planet.pdf",
         title="Our Home: Earth, a Unique Life Sustaining Planet",
         unit="Curiosity &middot; Our Unique Earth", build=ch13),
]

SOLUTIONS = CHAPTERS
