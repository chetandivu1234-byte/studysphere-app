# -*- coding: utf-8 -*-
"""Class 9 Science — "Exploration" (English medium): illustrated solution cards.

Every answer is based on the real pages of the official NCERT 'Exploration'
(code iesc1, Class 9) — this new NEP textbook's own pages, exercises and
diagrams, read and written in our own words (no literary/verbatim lines).
Figures, experiments, diagrams and open-ended questions are marked as
'Your own answer' (own) instead of inventing a fixed answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The Exploring World of Science", "1 to 5",
        answers((("What does the secondary science textbook 'Exploration' emphasise?", "Not just knowing science, but understanding " + key("how we know it") + " — deep study and exploration"),
                 ("What do the magnifying glass and compass around the page numbers stand for?", "The " + key("magnifying glass") + " stands for careful observation; the " + key("compass") + " reminds us that exploration also needs direction — right models, right questions and the limits of our ideas"),
                 ("What is a 'model' in science?", "A " + key("simplified way") + " of looking at a complex system that focuses only on what matters for a question, deliberately ignoring some details"),
                 ("What do 'law', 'theory' and 'prediction' mean in science?", "A " + key("law") + " describes a regular pattern in nature; a " + key("theory") + " explains why that pattern occurs; a " + key("prediction") + " is a reasoned, evidence-based expectation of what will happen in a new situation"))),
        tip("Example (a cricket shot):", "To model a six, the ball's mass, speed and direction matter, while the bat's brand and the grass on the field can be ignored — that is how a model is built.")))
    s.append(card(2, "Measurement, SI Units and Estimation", "3 to 6",
        answers((("Why are standard (SI) units necessary in science?", "So that measurements are " + key("the same everywhere") + " and results can be compared; an aircraft once ran short of fuel because the wrong unit (pounds vs kilograms) was used"),
                 ("Why is the speed of light denoted by 'c'?", "It comes from the Latin word " + key("celeritas") + ", meaning speed; its value is defined to be exactly " + key("299792458 m/s")),
                 ("Why is estimation an important scientific skill?", "It checks whether an answer is " + key("reasonable") + "; for example, we breathe in about " + key("10,000 litres") + " of air a day — a rough estimate, not an exact value"),
                 ("What do good scientific questions look like?", "They look for " + key("measurable evidence") + " and past patterns; beyond 'the clouds look dark', one asks about humidity, wind speed-direction and temperature"))),
        tip("Meet a Scientist:", "Studying starlight, physicist Meghnad Saha focused only on temperature, pressure and how atoms form ions — a beautiful example of a simplified model.")))
    s.append(card(3, "Think and Tell (open-ended questions)", "4 to 7",
        own("This chapter's 'Pause and Ponder' questions are based on your own experience, so answer them in your own words — (1) Think of a prediction you or your family made (such as a cricket match result): was it based on evidence or mostly guesswork? (2) Give one situation where an approximate answer is enough and one where you need an exact value. (3) Choose an everyday object (pressure cooker / mobile phone) or a problem (traffic jam) and show how physics, chemistry, biology, earth science and mathematics connect with it."),
        tip("Key message:", "The branches of science (physics, chemistry, biology, earth science) are connected; real problems, like masks or COVID-19, are solved only by using knowledge from several branches.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The Cell and Its Parts", "9 to 16",
        answers((("What is a cell?", "The basic " + key("structural and functional unit") + " of all living things — every organism is made of one or many cells"),
                 ("How do prokaryotic and eukaryotic cells differ?", key("Prokaryotic") + " cells have no well-defined nucleus or membrane-bound organelles (e.g. bacteria); " + key("eukaryotic") + " cells have a well-defined nucleus and many organelles"),
                 ("Difference between cell membrane and cell wall (permeability)?", "The " + key("cell membrane") + " is selectively permeable (lets chosen substances in/out); the " + key("cell wall") + " is fully permeable and gives rigidity to plant/fungal/bacterial cells"),
                 ("What are the main cell organelles?", key("Nucleus") + " (control), " + key("mitochondria") + " (respiration/energy), " + key("endoplasmic reticulum, Golgi apparatus, ribosomes, lysosomes") + "; plant cells also have plastids and a large vacuole"))),
        tip("Types of plastids:", "Chloroplasts (green, photosynthesis), chromoplasts (red/yellow/orange pigments) and leucoplasts (colourless, storage) are all special organelles of plant cells.")))
    s.append(card(2, "Osmosis, Cell Theory and Division", "16 to 24",
        answers((("What is osmosis?", "The movement of " + key("water across the cell membrane") + " — a cell swells in pure water and shrinks in a concentrated salt solution"),
                 ("What are the main points of the cell theory?", "All living things are made of cells; the cell is the basic unit of life; every new cell arises from a " + key("pre-existing cell") + " (Schleiden, Schwann, Virchow)"),
                 ("Difference between mitosis and meiosis?", key("Mitosis") + " produces two daughter cells identical to the parent; " + key("meiosis") + " produces four cells with half the chromosome number"),
                 ("How are contact inhibition and cancer cells related?", "Normal cells stop dividing on touching neighbours (" + key("contact inhibition") + "); cancer cells lose this control, divide uncontrollably and form a " + key("tumor")))),
        tip("Totipotency:", "Some plant cells can dedifferentiate and grow into a whole plant — this ability is called totipotency, the basis of plant tissue culture.")))
    s.append(card(3, "Exercises — Part 1 (Q. 1-7)", "24 to 25",
        answers((("Q.1 Distinguish between the following.", "(i) Cell membrane is " + key("selectively permeable") + ", cell wall is " + key("fully permeable") + "; (ii) RER has ribosomes (rough), SER has none; (iii) chloroplast has " + key("green (chlorophyll)") + ", chromoplast has red/yellow/orange pigments"),
                 ("Q.2 Cell X swells, Cell Y shrinks — correct statement?", key("(iii)") + " — water moved into Cell X and out of Cell Y through the cell membrane (osmosis)"),
                 ("Q.3 Identify and match the parts of Fig. 2.20.", "(a) mitochondria→respiration; (b) nucleus→controls all activities; (c) Golgi apparatus→packs & stores materials; (d) chloroplast→makes food; (e) " + key("cell wall→rigidity") + "; (f) cell membrane→separates contents from surroundings; (g) vacuole→storage & rigidity"),
                 ("Q.4 Which pair (present in plant / absent in animal) is correct?", key("(i)") + " — Leucoplast present in plants; cell wall absent in animals"),
                 ("Q.5 Renu vs Rohit (plastids in roots).", key("Renu is correct") + " — roots also contain plastids (colourless leucoplasts/amyloplasts) that store food; plastids are not only chloroplasts"),
                 ("Q.6 Compare mitochondria and chloroplasts.", "Both are " + key("double-membraned") + " and have their own DNA; mitochondria release energy by respiration (in all cells), chloroplasts make food by photosynthesis (only plants, with chlorophyll)"),
                 ("Q.7 Which pair contains DNA?", key("(ii)") + " — Mitochondria and Nucleus (both contain DNA)"))),
        tip("Q.4 remember:", "For a correct match both columns — 'present in plant cells' and 'absent in animal cells' — must be true together; only (i) meets this.")))
    s.append(card(4, "Exercises — Part 2 (Q. 8-16)", "25 to 27",
        answers((("Q.8 Carrot experiment (plain water vs concentrated salt).", "(i) It tests the hypothesis of " + key("osmosis") + "; (ii) use carrots of equal size, equal time, measurement and repetition; (iii) in concentrated salt solution water moves out of the carrot cells (exosmosis), so it becomes rubbery and limp"),
                 ("Q.9 Bacterial vs animal cell (presence/absence).", "Chromosome— bacteria: absent, animal: present; Nucleus— bacteria: absent, animal: present; Mitochondria— bacteria: absent, animal: present; Golgi— bacteria: absent, animal: present; Chromoplast— " + key("absent in both")),
                 ("Q.10 Potato osmosis experiment (four cups).", "(i) Water gathers in Cups B (sugar) and C (salt) by " + key("osmosis") + "; (ii) Cup A (empty) is the control; (iii) Cup A has no concentration difference and the boiled potato (Cup D) has dead cells, so no water gathers there"),
                 ("Q.11 Which pair is incorrectly matched?", key("(ii)") + " — SER makes lipids, not cellulose"),
                 ("Q.12 If all mitochondria are removed?", "The cell cannot make " + key("energy (ATP)") + ", aerobic respiration stops and the cell dies"),
                 ("Q.13 What inhibits tumors in humans? Do plants get tumors?", key("Contact inhibition") + " and programmed cell death check uncontrolled division; plants also form tumor-like growths (galls) but the rigid cell wall stops them from spreading"),
                 ("Q.15 If gametes were formed by mitosis?", "The chromosome number would " + key("double") + " every generation; meiosis halves it to keep the species' chromosome number constant"),
                 ("Q.16 Deepa's pickle/sharbat (preservation).", "(i) Uses " + key("osmosis") + "; (ii) high salt/sugar concentration draws water out of microbial cells, so bacteria and fungi cannot grow; (iii)-(iv) write a healthy recipe and the scientific values in your own words"))),
        tip("Q.14 (membrane synthesis, diagram):", "The cell membrane is made of proteins and lipids — ribosomes/RER make proteins, SER makes lipids; the Golgi packs and sends them in vesicles to the membrane. Draw the diagram from your book.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Plant Tissues", "30 to 38",
        answers((("What is a tissue?", "A group of similar cells that " + key("work together to perform a specific function")),
                 ("Difference between meristematic and permanent tissue?", key("Meristematic") + " tissue cells divide again and again (thin walls, dense cytoplasm); " + key("permanent") + " tissue cells stop dividing and do specialised work"),
                 ("What are the simple permanent tissues?", key("Parenchyma") + " (storage/photosynthesis), " + key("collenchyma") + " (flexibility/support), and " + key("sclerenchyma") + " (hardness, thick walls, dead cells)"),
                 ("What do xylem and phloem do?", "They are complex permanent tissues — " + key("xylem") + " carries water from roots to leaves, " + key("phloem") + " carries food from leaves to other parts"))),
        tip("Annual rings:", "Growth in the girth of a stem is due to the lateral meristem (vascular cambium) between xylem and phloem; one ring is formed each year.")))
    s.append(card(2, "Animal Tissues, Skeleton and Joints", "38 to 43",
        answers((("What are the four main types of animal tissue?", key("Epithelial") + " (covering/lining), " + key("connective") + " (joining/support), " + key("muscular") + " (movement), and " + key("nervous") + " (transmitting impulses)"),
                 ("Difference between a tendon and a ligament?", "A " + key("tendon") + " joins muscle to bone and transmits force; a " + key("ligament") + " joins one bone to another"),
                 ("Name some types of joints.", key("Ball-and-socket joint") + " (shoulder/hip, movement in all directions), " + key("hinge joint") + " (knee/elbow, movement in one plane), and " + key("pivot joint") + " (neck, rotation)"),
                 ("Why is the epithelium of internal organs usually thin?", "So that substances can be " + key("exchanged quickly") + " across it (e.g. gas exchange in the lungs)"))),
        tip("Cardiac muscle:", "Heart muscle contracts tirelessly because its cells have many mitochondria and a rich blood supply.")))
    s.append(card(3, "Exercises — Part 1 (Q. 1-9)", "44 to 46",
        answers((("Q.1 Which feature belongs to meristematic cells?", key("(iii)") + " — thin walls, dense cytoplasm and a large prominent nucleus"),
                 ("Q.2 Failure of food transport (leaf→root) is due to which tissue?", key("(ii) Phloem")),
                 ("Q.3 Why is the epithelium of internal organs thin?", key("(iii)") + " — for the quick exchange of substances"),
                 ("Q.5 Which joint lets the knee and ankle bend?", key("(ii) Hinge joint")),
                 ("Q.6 Assertion-Reason (I-IV).", "I → " + key("(iii)") + " (epithelium is thin, not many thick layers — reason false); II → " + key("(i)") + " (both true, reason explains); III → " + key("(iv)") + " (a tendon does not join bone to bone — assertion false); IV → " + key("(iii)") + " (hinge joint moves in one plane — reason false)"),
                 ("Q.7 Teak graph (age vs diameter/rings).", "(i) diameter increases with age; (ii) diameter and number of annual rings are " + key("proportional") + " (one ring per year); (iii) the " + key("vascular cambium (lateral meristem)") + ", located between xylem and phloem, causes growth in girth"),
                 ("Q.8 An elephant stripping bark.", "(i) the bark has " + key("phloem") + ", so food transport and protection are disrupted; (ii) further damage affects the vascular tissue/cambium; (iii) if the tissue under the bark is destroyed, water-food transport stops and the tree may die"),
                 ("Q.9 A mango stem bends in wind but does not break — which tissue?", key("Collenchyma") + " (gives flexibility); if replaced by sclerenchyma the stem would become hard-brittle and snap in strong wind"))),
        tip("Q.4 (jumping):", "Feel the difference in the position of ankle, knee and hip when you jump with a straight leg versus normally — this is your own observation.")))
    s.append(card(4, "Exercises — Part 2 (Q. 10-15)", "46 to 47",
        answers((("Q.10 Sohan's sugarcane cuttings (Type A vs B).", "(i) Type 'B' had a " + key("node/bud (meristem)") + " from which shoots grew; Type 'A' lacked it so did not sprout; (ii) the difference — B had a node; (iii) observe sprouting/shoots; (iv) keep length, moisture, soil and light the same"),
                 ("Q.11 Rohan vs Rajiv (definition of tissue).", "Rohan's definition fits " + key("simple tissues") + "; but complex tissues (xylem, phloem) are made of " + key("different kinds of cells") + " working together, so Rajiv is correct"),
                 ("Q.12 Tough coir fibres of coconut — which tissue?", key("Sclerenchyma") + " — thick, lignified walls and dead cells give rigidity; living parenchyma with thin soft walls cannot do this"),
                 ("Q.13 Vibha's claim (meristem only at tips).", "The claim is " + key("false") + " — meristems are also lateral (cambium) and intercalary; Neha could ask 'If meristem is only at the tip, how does the stem grow in thickness?'"),
                 ("Q.14 Plant and animal cell of equal size.", "(i) The " + key("plant cell") + " will have the larger vacuole — one big central vacuole stores material and gives turgidity (rigidity); (ii) this is your prediction"),
                 ("Q.15 'Each plant tissue does only one function' — test it.", own("Test the claim by asking questions like 'Does parenchyma do only one job?' — parenchyma does storage, photosynthesis and support; take parenchyma, xylem and phloem as examples and check their functions")))),
        tip("Project:", "Feel the tendons near various joints in your body, and explore how gardening practices like pruning and watering relate to plant tissues — investigate it yourself.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Position, Distance, Displacement and Speed", "48 to 60",
        answers((("Difference between position, distance and displacement?", key("Position") + " is an object's place with respect to a reference point; " + key("distance") + " is the total path travelled; " + key("displacement") + " is the total change in position (straight line from start to end)"),
                 ("What are average speed and average velocity?", key("Average speed") + " = total distance ÷ time; " + key("average velocity") + " = displacement ÷ time (velocity has direction too)"),
                 ("Why is uniform circular motion accelerated motion?", "Because even if the speed stays constant, the " + key("direction of velocity") + " changes every moment, and a change in velocity is acceleration"),
                 ("What are the three equations of motion?", key("v = u + at") + "; " + key("s = ut + ½at²") + "; " + key("v² = u² + 2as") + " (for straight-line motion with constant acceleration)"))),
        tip("Constant speed yet accelerating:", "Moving at constant speed on a circular path, an object still accelerates, because a change in the direction of velocity alone is acceleration.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-8)", "66 to 69",
        answers((("Q.1 Father: home→shop(250m)→home→shop→home. Total distance and displacement?", "Total distance = 250 × 4 = " + key("1000 m") + "; displacement = " + key("0") + " (he returned home)"),
                 ("Q.2 Ground→fourth floor→second floor (3 m per floor).", "(i) vertical distance = 12 + 6 = " + key("18 m") + "; (ii) vertical displacement = second floor = " + key("6 m")),
                 ("Q.3 Scooter's speedometer reading is constant, still accelerating?", key("Yes") + " — if the scooter moves on a circular/curved path the direction of velocity changes, so it is accelerating"),
                 ("Q.4 From rest to 24 m/s in 6 s. Acceleration and distance?", "a = 24/6 = " + key("4 m/s²") + "; s = ½×4×6² = " + key("72 m")),
                 ("Q.5 u = 28 m/s, stops after 98 m. Acceleration and time?", "v²=u²+2as → a = −784/196 = " + key("−4 m/s²") + "; time = 28/4 = " + key("7 s")),
                 ("Q.6 Position-time graphs of A and B (Fig. 4.27).", key("No") + " — both are straight lines but have different slopes (velocities), so their velocities are never equal (they only meet at the same position at t=5)"),
                 ("Q.7 Fig. 4.28 (A straight line, B curved, same start-end).", key("(i) and (ii) correct") + " — both have the same start and end positions so equal average velocity; both are unidirectional so cover equal distance, hence equal average speed too"),
                 ("Q.8 Truck 54 km/h to 36 km/h in 36 s. Distance?", "15 m/s to 10 m/s; s = ½(15+10)×36 = " + key("450 m")))),
        tip("Unit conversion:", "54 km/h = 54 × 5/18 = 15 m/s; 36 km/h = 10 m/s — always convert velocity to m/s before using the equations.")))
    s.append(card(3, "Exercises — Part 2 (Q. 9-12)", "69 to 70",
        answers((("Q.9 Rest→20 m/s (5 s), then 20 m/s (10 s), then stops in 6 s. Total distance?", "50 + 200 + 60 = " + key("310 m") + " (steps: ½×20×5=50; 20×10=200; ½×20×6=60)"),
                 ("Q.10 Bus 36 km/h (=10 m/s), obstacle 30 m ahead, reaction 0.5 s, deceleration 2.5 m/s². Will it stop?", "reaction distance = 10×0.5 = 5 m; braking distance = 10²/(2×2.5) = 20 m; total = 25 m < 30 m → " + key("yes, the bus stops") + " (5 m before)"),
                 ("Q.11 'Earth revolves around the Sun' — can an object be taken as at rest?", "Rest and motion are " + key("relative") + " — an object is at rest relative to Earth's surface but moving relative to the Sun; it depends on the chosen frame of reference"),
                 ("Q.12 Cyclist's velocity-time graph (Fig. 4.30).", "(i) constant velocity part = 20 s to 100 s (3 m/s); (ii) velocity decreasing part = 100 s to 120 s; displacement = 30+240+50 = " + key("320 m") + "; average acceleration = (2−0)/120 ≈ " + key("0.017 m/s²")))),
        tip("Displacement from a graph:", "The area under a velocity-time graph gives displacement; add the areas of triangles, rectangles and trapeziums to find the total.")))
    s.append(card(4, "Exercises — Part 3 (Q. 13-16)", "70",
        answers((("Q.13 Marathon velocity-time graph (Fig. 4.31).", "distance = area under the graph ≈ average velocity × time ≈ 7 × 6 = " + key("about 42 km") + " (the length of a marathon)"),
                 ("Q.14 Car at 6 m/s for 2 minutes, then 1 m/s² for 6 s. Displacement?", "6×120 + (6×6 + ½×1×6²) = 720 + 54 = " + key("774 m")),
                 ("Q.15 Car A: 5 m/s in 5 s; Car B: 3 m/s in 10 s. Displacement?", "a(A)=1 m/s², a(B)=0.3 m/s²; A (in 5 s) = ½×1×5² = " + key("12.5 m") + "; B (in 10 s) = ½×0.3×10² = " + key("15 m")),
                 ("Q.16 Minute hand (7 cm), 6:00 to 7:30 pm.", "time = 90 minutes = 1.5 revolutions. (i) distance = 1.5×2π×7 = " + key("66 cm") + "; (ii) displacement = diameter = " + key("14 cm") + " (12 to 6); (iii) speed = 66/5400 ≈ " + key("0.0122 cm/s") + "; (iv) velocity = 14/5400 ≈ " + key("0.0026 cm/s")))),
        tip("Revolutions and displacement:", "In 1.5 revolutions the tip reaches exactly opposite (6) its start (12), so displacement is the diameter (2×7 = 14 cm), while the distance travelled is 1.5 circumferences.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Mixtures, Solutions, Suspensions and Colloids", "72 to 82",
        answers((("Difference between homogeneous and heterogeneous mixtures?", "A " + key("homogeneous") + " mixture has the same composition throughout (e.g. salt solution); a " + key("heterogeneous") + " mixture has visibly separate components (e.g. sand and water)"),
                 ("Distinguish solution, suspension and colloid.", key("Solution") + " — very tiny particles (<1 nm), transparent, not separated by filtration; " + key("suspension") + " — large particles, settle down, separated by filtration; " + key("colloid") + " — medium particles, do not settle, scatter light"),
                 ("What is the Tyndall effect?", "The " + key("scattering of light") + " by colloids and suspensions, which makes the path of a light beam visible; true solutions show no Tyndall effect"),
                 ("How does temperature affect solubility?", "The solubility of most solid salts " + key("increases") + " with temperature (potassium nitrate the most), while that of sodium chloride stays almost unchanged"))),
        tip("Concentration (percentage):", "Mass percentage = (mass of solute ÷ total mass of solution) × 100 — it tells how concentrated the solution is.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-7)", "90 to 91",
        answers((("Q.1 Which option classifies homogeneous/heterogeneous correctly?", key("(iv)") + " — muddy water (heterogeneous), milk (heterogeneous), blood (heterogeneous), brass (homogeneous)"),
                 ("Q.2 Which mixtures show the Tyndall effect?", key("(iii) a and c") + " — air+dust and starch+water (colloids); copper sulphate and acetone solutions are true solutions"),
                 ("Q.3 Table 5.2 (solution/suspension/colloid).", key("Solution") + " — small particles (<1 nm), stable, transparent, salt solution; " + key("suspension") + " — large particles, settle, sand in water; " + key("colloid") + " — medium particles, scatter light, milk/smoke"),
                 ("Q.4 Concentration (i) cake, (ii) brass.", "(i) total 500 g → flour " + key("84%") + ", sugar 15%, sodium bicarbonate 1%; (ii) copper = 0.70×120 = " + key("84 g") + ", zinc = " + key("36 g")),
                 ("Q.5 Oil (910 g/L) added to water?", key("Yes") + ", a separate layer forms; oil stays " + key("on top") + " (less dense); separate using a " + key("separating funnel") + " (draw the figure)"),
                 ("Q.6 Assertion (solutions show no Tyndall) and reason.", key("(iii)") + " — assertion true, but reason false (solution particles are far smaller than 100 nm, not large)"),
                 ("Q.7 Table 5.3 separation methods.", "Mud — sedimentation/filtration; plasma from blood — " + key("centrifugation") + "; naphthalene+sand — " + key("sublimation") + "; chalk+salt — filtration+evaporation; salt+water — evaporation/distillation; water+oil — separating funnel; flower pigments — chromatography"))),
        tip("Which method and why:", "The method depends on the particles' properties — a sublimable solid (naphthalene) by sublimation, soluble-insoluble by filtration, and dense-light liquids by a separating funnel.")))
    s.append(card(3, "Exercises — Part 2 (Q. 8-12)", "91 to 92",
        answers((("Q.8 Separate 'A' (b.p. 60°C) and 'B' (b.p. 90°C).", key("Distillation") + " — miscible liquids with different boiling points are heated; the lower boiling point 'A' vaporises first and is collected separately (draw a labelled figure)"),
                 ("Q.9 Compare evaporation, crystallisation and distillation.", key("Evaporation") + " — to get a dissolved solid from a solution (heat-stable solid); " + key("crystallisation") + " — to get pure crystals (when the solid decomposes on heating); " + key("distillation") + " — to recover the solvent/liquid or separate liquids of different boiling points"),
                 ("Q.10 Blood is a colloid.", "(i) if blood behaved like a pure suspension its particles would " + key("settle down") + ", stopping flow; (ii) dispersed phase = blood cells, dispersion medium = plasma"),
                 ("Q.11 Correct order to separate sand+salt+naphthalene (Fig. 5.25).", key("1 → 3 → 2") + " — first sublimation (1) for naphthalene, then filtration (3) for sand, then evaporation (2) for salt"),
                 ("Q.12 Why is distillation effective for water and acetone?", "They are miscible liquids with sufficiently different boiling points (water 100°C, acetone 56°C), so on heating " + key("acetone vaporises first") + ", condenses and is collected"))),
        tip("Crystallisation vs evaporation:", "Evaporation suits solids that do not break on heating; crystallisation gives purer crystals and suits substances that may decompose on heating.")))
    s.append(card(4, "Exercises — Part 3 (Q. 13-15)", "92 to 93",
        answers((("Q.13 Solubility table (Table 5.4).", "(i) at 40°C potassium nitrate solubility is 62 g/100 g, so in 50 g water " + key("31 g") + "; (ii) cooling from 80°C (54 g) to 25°C, the excess KCl " + key("comes out as crystals") + "; (iii) solubility of most salts increases with temperature — KNO₃ the most, NaCl almost constant"),
                 ("Q.14 Sugar solutions (mass percentage).", "'A' = 20/100 = " + key("20%") + "; 'B' = 20/120 ≈ " + key("16.7%") + "; 'C' = 30/110 ≈ " + key("27.3%") + "; most concentrated = " + key("student 'C'")),
                 ("Q.15 Fig. 5.26 (distillation) and Table 5.5.", "(i) technique 'C' = " + key("distillation") + "; (ii) a/b/c = distillation flask, condenser, receiver beaker; (iii) separable by distillation: water-acetone (a), water-salt (b), acetone-alcohol (c, fractional), alcohol-chloroform (e); sand-salt (d) and alcohol-benzene (f, close boiling points) " + key("not")))),
        tip("Saturated solution:", "A solution holding the maximum solute it can dissolve at a temperature is saturated; cooling a hot saturated solution makes the excess solute separate out as crystals.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Force, Inertia, Momentum and Newton's Laws", "98 to 110",
        answers((("What can a force do?", "A force can change an object's " + key("speed, direction or shape") + "; it is a push or a pull"),
                 ("What does Newton's first law of motion state?", "An object stays at rest or in uniform motion until a " + key("net (external) force") + " acts on it — this is inertia"),
                 ("What does Newton's second law state?", "The acceleration of an object is " + key("directly proportional") + " to the net force and " + key("inversely proportional") + " to its mass (F = ma), in the direction of the force"),
                 ("What does Newton's third law state?", "For every " + key("action there is an equal and opposite reaction") + " — the force one object exerts on another is matched by an equal, opposite force on the first"))),
        tip("Friction:", "Friction acts opposite to an object's motion; it is reduced by lubricants, polishing, streamlined shapes and magnetic levitation.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-7)", "112 to 113",
        answers((("Q.1 A table is pulled at constant velocity. Friction from the floor?", "At constant velocity the net force is zero, so friction = " + key("F") + " (equal and opposite to the applied force)"),
                 ("Q.2 Ball on a smooth surface (choose the right word).", "(i) no net force → velocity " + key("stays the same") + "; (ii) force in direction of motion → velocity " + key("increases") + "; (iii) force opposite to motion → velocity " + key("decreases")),
                 ("Q.3 Block P (5N and 4N opposite), Q (constant velocity).", key("(i)") + " — a net force (1 N) acts on P, none on Q (constant velocity = zero net force)"),
                 ("Q.4 Snake boat: 95 rowers forward, 5 opposite, each 200 N. Net force?", "(95−5)×200 = " + key("18000 N") + " (in the forward direction)"),
                 ("Q.5 An object accelerates under a net force —", key("(iv)") + " — acceleration is in the direction of the force and proportional to it"),
                 ("Q.6 Position-time graphs A,B,C,D — which has a net force?", key("(iii) object C") + " — C's curve (increasing slope) shows acceleration; A, B, D are at constant velocity/rest"),
                 ("Q.7 A rower jumps forward — does the boat move?", key("Yes") + " — the boat moves " + key("backward") + " (Newton's third law — reaction)"))),
        tip("Constant velocity = balanced forces:", "When an object moves at constant velocity the net force on it is zero; so the applied force and friction are equal and opposite.")))
    s.append(card(3, "Exercises — Part 2 (Q. 8-13)", "113 to 114",
        answers((("Q.8 Why a sand/foam mattress in the high jump?", "The mattress " + key("increases the time") + " of impact, lowering the rate of change of momentum and so the force on the athlete (safe landing)"),
                 ("Q.9 Collision of a loaded and an empty cart.", key("(iv)") + " — both exert equal magnitude forces on each other (Newton's third law)"),
                 ("Q.10 Acceleration-mass graph (Fig. 6.40). Force-mass graph?", "a=F/m and F = ma = 10 N at every value → the force-mass graph is a " + key("horizontal straight line") + " (F = 10 N constant)"),
                 ("Q.11 Velocity-time graph (Fig. 6.41), 10 kg. Force?", "acceleration = (30−10)/8 = 2.5 m/s²; F = 10×2.5 = " + key("25 N")),
                 ("Q.12 Bullet 50 g, 100 m/s, stops after 50 cm. Resistive force?", "a = −100²/(2×0.5) = −10000 m/s²; F = 0.05×10000 = " + key("500 N")),
                 ("Q.13 Football 108 km/h (=30 m/s), force 800 N, 0.4 kg. Contact time?", "t = m·v/F = 0.4×30/800 = " + key("0.015 s")))),
        tip("Momentum and force:", "F = m(v−u)/t — increasing the time of collision reduces the force; this is why mattresses, airbags and bending the knees while landing reduce injury.")))
    s.append(card(4, "Exercises — Part 3 (Q. 14-16)", "114",
        answers((("Q.14 2 kg object at 10 m/s, friction 7 N + extra 3 N opposite. Distance?", "total opposing force = 10 N; a = −10/2 = −5 m/s²; s = 10²/(2×5) = " + key("10 m")),
                 ("Q.15 Tractor: harrow (a₁), trolley (a₂), both together. Resultant acceleration?", "a = a₁a₂/(a₁+a₂) — since m₁=F/a₁, m₂=F/a₂ and a = F/(m₁+m₂) = " + key("a₁a₂/(a₁+a₂)")),
                 ("Q.16 Bar magnet and compass needle — forces equal and opposite, yet the needle moves, not the magnet. Why?", "The compass needle's mass is much " + key("smaller") + ", so the same force gives it a larger acceleration; the heavy bar magnet's acceleration is negligible"))),
        tip("Same force, different acceleration:", "By Newton's third law the forces are equal, but acceleration depends on mass (a = F/m) — a lighter object accelerates more.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Work, Energy, Power and Simple Machines", "116 to 132",
        answers((("When is work done in science?", "When a force " + key("displaces an object in its own direction") + "; work = force × displacement (in the direction of the force)"),
                 ("What are kinetic and potential energy?", key("Kinetic energy") + " is due to motion (½mv²); " + key("potential energy") + " is stored due to position or deformation (mgh)"),
                 ("What are the work-energy theorem and power?", "The " + key("work-energy theorem") + " — work done on an object equals the change in its energy; " + key("power") + " = rate of doing work (work ÷ time)"),
                 ("What does a simple machine do?", "It changes the " + key("magnitude or direction") + " of the needed force to make work easier, without changing the total work; mechanical advantage = load ÷ effort"))),
        tip("Lever:", "In a lever, effort × effort arm = load × load arm; increasing the effort arm lets a smaller force lift the same load (mechanical advantage rises).")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-6)", "136 to 137",
        answers((("Q.1 True/False.", "(i) work done if a force causes no motion — " + key("False") + "; (ii) lifting a bucket vertically up does positive work — " + key("True") + "; (iii) the SI unit of work and energy is the joule — " + key("True") + "; (iv) a stretched rubber band has kinetic energy — " + key("False") + " (potential); (v) energy can be transformed — " + key("True")),
                 ("Q.2 Fill in the blanks.", "(i) work = " + key("force × displacement") + "; (ii) " + key("1") + " newton force, 1 m displacement = 1 joule; (iii) kinetic energy = " + key("½mv²") + "; (iv) potential energy = " + key("mgh") + "; (v) the " + key("rate") + " of doing work = power"),
                 ("Q.3 At the highest point of a ball thrown up, correct statement?", key("(iii) and (iv)") + " — kinetic energy zero, potential energy maximum (force and acceleration are not zero, gravity acts)"),
                 ("Q.4 Identify the energy transformations.", "(i) truck (chemical→kinetic+potential); (ii) watch spring (elastic potential→kinetic); (iii) photosynthesis (solar→chemical); (iv) dam water (potential→kinetic); (v) matchstick (chemical→heat+light); (vi) firecracker (chemical→heat+light+sound); (vii) microphone (sound→electrical); (viii) bulb (electrical→light+heat); (ix) solar panel (light→electrical)"),
                 ("Q.5 Lift vs stairs (h=72.5 m, g=10, m=50 kg).", "(i) gain in PE via lift = mgh = " + key("36250 J") + "; (ii) via stairs also = " + key("36250 J") + "; (iii) potential energy " + key("does not depend on the path") + ", only on height"),
                 ("Q.6 Crane: m to 10th floor (time t), then 20th floor (time 2t).", "energy is " + key("doubled") + " (height doubled); power = mg(10h)/t is the " + key("same") + " in both (no more power needed)"))),
        tip("Potential energy and path:", "The gain in potential energy to reach a height depends only on the height (h), whether by lift or stairs — not on the path.")))
    s.append(card(3, "Exercises — Part 2 (Q. 7-11)", "137 to 138",
        answers((("Q.7 Raising a flag with a pulley — what does the energy depend on? Slow/fast?", "energy depends on " + key("weight × height (mgh)") + "; raising it slowly or fast needs the " + key("same work") + " (work does not depend on speed); doubling the speed " + key("doubles the power")),
                 ("Q.8 Person+scooter (160 kg) vs +son (200 kg), same speed. Fuel ratio?", "energy ∝ mass (½mv²) → ratio = 160 : 200 = " + key("4 : 5")),
                 ("Q.9 See-saw: adult's weight is twice the child's, yet balanced. Diagram?", own("Draw the child seated twice as far from the fulcrum as the adult — because weight × arm must be equal, the adult (2W) sits near the fulcrum (d/2) and the child (W) far away (d)")),
                 ("Q.10 Ball thrown up at 20 m/s, reaches 19.4 m.", "(i) going up, gravity's work is " + key("negative") + "; coming down, " + key("positive") + "; (ii) without resistance the max height = 20 m; work of air resistance = −mg(20−19.4) = " + key("−6m J") + " (−6 J per kg)"),
                 ("Q.11 10 kg block, Fig. 7.37, kinetic energy 180 J at 0 m.", "speed at 0 m = √(2×180/10) = " + key("6 m/s") + "; work from 0→4 m (trapezium area) = 150 J, so KE at 4 m = 330 J → speed = √66 ≈ " + key("8.1 m/s") + "; the force is always along motion, so acceleration is " + key("not") + " negative"))),
        tip("Work of air resistance:", "Without resistance the max height = u²/2g = 400/20 = 20 m; reaching only 19.4 m means air resistance took away the energy for the extra 0.6 m (−mg×0.6 J).")))
    s.append(card(4, "Exercises — Part 3 (Q. 12-15)", "138",
        answers((("Q.12 Moon's gravity is 1/6 of Earth's. A ball thrown 8 m high on Earth, on the Moon?", "h = u²/2g; same u, g₆ = g/6 → height = 6×8 = " + key("48 m")),
                 ("Q.13 Car 1000 kg, brakes. Speed-time graph (Fig. 7.38).", "(i) between A-B " + key("constant speed") + " (reaction time); (ii) KE at A = ½×1000×35² = " + key("612500 J") + "; (iii) work of brakes from B to C = −612500 J; (iv) kinetic energy turns into " + key("heat")),
                 ("Q.14 Potential energy-displacement graph (Fig. 7.39), 0.5 kg, v=0 at O, PE=30 J.", "total mechanical energy = 30 J. P (PE=20) → KE=10 → v = √40 ≈ " + key("6.3 m/s") + "; Q (PE=30) → KE=0 → v = " + key("0") + "; R (PE=40 > 30) → the ball " + key("cannot reach there")),
                 ("Q.15 Coconut 1.5 kg, falls from 10 m onto wet sand.", "(i) velocity just before impact = √(2×10×10) = " + key("14.1 m/s") + "; (ii) resistive force 3000 N; 3000×d = mgh = 150 J → depth of pit d = " + key("0.05 m (5 cm)")))),
        tip("Energy conservation (Q.14):", "On a frictionless path total mechanical energy stays constant (here 30 J); where PE exceeds 30 J (point R), KE would be negative, so the ball cannot reach there.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Atomic Structure and Models", "140 to 150",
        answers((("What are the three basic subatomic particles of an atom?", key("Protons") + " (positive, in the nucleus), " + key("neutrons") + " (neutral, in the nucleus), and " + key("electrons") + " (negative, around the nucleus)"),
                 ("In what order did atomic models develop?", key("Dalton") + " (indivisible particle) → " + key("Thomson") + " (plum pudding) → " + key("Rutherford") + " (dense central nucleus) → " + key("Bohr") + " (fixed-energy orbits)"),
                 ("What are atomic number and mass number?", key("Atomic number") + " = number of protons; " + key("mass number") + " = number of protons + neutrons"),
                 ("Difference between isotopes and isobars?", key("Isotopes") + " — same atomic number but different mass number (e.g. two forms of Cl); " + key("isobars") + " — different atomic number but same mass number (e.g. Ca, K, Ar — all mass 40)"))),
        tip("Rutherford vs Bohr:", "In Rutherford's model an orbiting electron would radiate energy and fall into the nucleus (unstable); Bohr said electrons revolve in fixed-energy orbits without losing energy — explaining stability.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-8)", "158 to 159",
        answers((("Q.1 Rutherford's gold-foil experiment (correct option).", key("(ii) and (iii)") + " — it disproved the plum-pudding model and gave the concept of the nucleus, and large deflections showed most mass and positive charge are in a tiny centre (not the discovery of the neutron)"),
                 ("Q.2 Bohr model — which statement is correct?", key("(iii) correct") + " — electrons revolve in fixed-energy orbits without losing energy; the rest (i, ii, iv) are false"),
                 ("Q.3 X(p.18, n.19), Y(p.17, n.18), Z(p.17, n.20).", "(i) Y and Z — same atomic number (17), different mass → " + key("isotopes") + "; (ii) Z and X — same mass number (37), different atomic number → " + key("isobars")),
                 ("Q.4 What did Rutherford conclude about the positively charged part?", "Most of the atom's mass and positive charge is packed in an " + key("extremely small, dense centre (nucleus)") + "; the rest of the atom is mostly empty"),
                 ("Q.5 Chronology of atomic models.", key("(iv) Dalton → (ii) Thomson → (iii) Rutherford → (i) Bohr")),
                 ("Q.6 Why don't electrons leave the atom?", "The " + key("electrostatic force of attraction") + " between the positive nucleus and the negative electrons holds them towards the nucleus"),
                 ("Q.7 Assertion (discovery of subatomic particles) and reason.", key("(ii)") + " — both are true, but the reason (electrons = number of protons) does not correctly explain the assertion"),
                 ("Q.8 Magnesium (mass no. 24, atomic no. 12).", "(i) protons = " + key("12") + "; (ii) neutrons = " + key("12") + "; (iii) electrons = " + key("12") + "; configuration = 2, 8, 2 (draw the diagram)"))),
        tip("Spotting isotopes and isobars:", "Same atomic number but different mass → isotopes; same mass but different atomic number → isobars.")))
    s.append(card(3, "Exercises — Part 2 (Q. 9-13)", "159 to 160",
        answers((("Q.9 Elements in Fig. 8.17 (Bohr diagrams).", "(a) " + key("Lithium (Li)") + " 2,1 — e.3, valence e.1, valency 1, protons 3, at.no.3; (b) " + key("Nitrogen (N)") + " 2,5 — e.7, valence e.5, valency 3, protons 7, at.no.7; (c) " + key("Sodium (Na)") + " 2,8,1 — e.11, valence e.1, valency 1, protons 11, at.no.11; (d) " + key("Neon (Ne)") + " 2,8 — e.10, valence e.8, valency 0, protons 10, at.no.10"),
                 ("Q.10 Rutherford failed, Bohr succeeded — why?", "In Rutherford's model the orbiting electron continuously radiates energy and " + key("falls into the nucleus") + " (unstable); Bohr proposed fixed-energy orbits where the electron " + key("loses no energy") + ", explaining stability"),
                 ("Q.11 ⁷⁰X has 31 electrons. Neutrons?", "protons = 31; neutrons = 70 − 31 = " + key("39")),
                 ("Q.12 79 protons, mass 197.", "(i) neutrons = 197 − 79 = " + key("118") + "; (ii) electrons = " + key("79")),
                 ("Q.13 Complete Table 8.5.", key("Boron") + " (at.no.5, n.6, p.5, e.5, mass 11); " + key("Nitrogen") + " (at.no.7, mass 14, n.7, p.7, e.7); " + key("Magnesium") + " (at.no.12, mass 24, n.12, p.12, e.12); " + key("Phosphorus") + " (at.no.15, n.16, mass 31, p.15, e.15); " + key("Hydrogen") + " (at.no.1, n.0, mass 1, p.1, e.1)"))),
        tip("Finding neutrons:", "Neutrons = mass number − atomic number (protons); in a neutral atom electrons = protons.")))
    s.append(card(4, "Exercises — Part 3 (Q. 14-18)", "160 & 156-158",
        answers((("Q.14 Element X: mass 35, neutrons 18.", "(i) protons and electrons = 35−18 = " + key("17") + "; (ii) atomic number = " + key("17") + "; (iii) element = " + key("chlorine") + "; (iv) configuration = 2,8,7; (v) valence electrons = 7; (vi) adding two neutrons, mass = " + key("37") + "; (vii) relation to the new atom = " + key("isotope")),
                 ("Q.15 Nucleus has 12 protons + 12 neutrons; replace electrons with particles 500 times heavier.", "(i) atomic number — " + key("unchanged (12)") + "; (ii) atomic mass — " + key("increases") + "; (iii) mass number — " + key("unchanged (24)") + "; (iv) overall charge — " + key("unchanged (neutral)")),
                 ("Q.17 Two atoms, each 11 protons, one with 12 and the other with 13 neutrons.", "same atomic number (11); mass numbers 23 and 24 (different); both are " + key("isotopes of the same element (sodium)")),
                 ("Q.18 Bromine: ⁷⁹Br (49.7%), ⁸¹Br (50.3%). Weighted average mass?", "(79×49.7 + 81×50.3)/100 = " + key("about 80 u")))),
        tip("Example of isobars:", "Calcium (at.no.20), potassium (19) and argon (18) — all have mass number 40 but different atomic numbers, so they are isobars.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Molecules, Ions, Formulae and Chemical Bonds", "164 to 178",
        answers((("Difference between an element, a molecule and a compound?", "An " + key("element") + " is made of one kind of atom; a " + key("molecule") + " forms when two or more atoms join; a " + key("compound") + " forms by the chemical combination of atoms of different elements"),
                 ("How are cations and anions formed?", "An atom forms a cation (+) by " + key("losing") + " electrons and an anion (−) by " + key("gaining") + " electrons"),
                 ("Difference between ionic and covalent bonds?", "An " + key("ionic bond") + " forms by electron transfer (between a metal and a non-metal); a " + key("covalent bond") + " forms by electron sharing (between non-metals)"),
                 ("Why do ionic compounds conduct electricity when dissolved/molten?", "In the solid state the ions are " + key("fixed in a lattice") + ", but when molten/aqueous the " + key("ions move freely") + " and conduct electricity"))),
        tip("Formula unit mass:", "The sum of the atomic masses of all atoms in a compound's formula is its formula unit mass (e.g. H₂O = 2×1 + 16 = 18 u).")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-6)", "181",
        answers((("Q.1 Element A (1 e in third shell) and B (6 e in second shell).", "A = 2,8,1 (sodium), B = 2,6 (oxygen). (i) A will " + key("lose 1 electron") + "; (ii) " + key("cation (Na⁺)") + "; (iii) B will " + key("gain 2 electrons") + "; (iv) " + key("anion (O²⁻)") + "; (v) " + key("ionic bond") + "; (vi) formula = " + key("Na₂O")),
                 ("Q.2 Element F (6 e in outermost shell, diatomic molecule).", "(i) F = oxygen (2,6), 2 electrons short so forms O₂; (ii) " + key("covalent (double bond)") + "; (iii)-(iv) draw the structure of O₂ (O=O double bond) and the F-G molecule from your book"),
                 ("Q.3 Total +6 and −6 charge — which combination is correct?", key("(iii)") + " — 2 Fe³⁺ (+6) and 3 O²⁻ (−6) are balanced"),
                 ("Q.4 Choose the correct statement / correct the wrong ones.", key("(iv) correct") + " — water is formed by the covalent combination of 2 hydrogen and 1 oxygen; (i) elements from atoms, compounds from different atoms; (ii) a compound's molecule has " + key("different") + " atoms; (iii) a nitrogen molecule has " + key("two") + " atoms (N₂)"),
                 ("Q.5 Chemical formulae.", "(i) aluminium nitrate = " + key("Al(NO₃)₃") + "; (ii) calcium oxide = " + key("CaO") + "; (iii) ferric oxide = " + key("Fe₂O₃")),
                 ("Q.6 Formulae of compounds from ions.", "(i) Ca²⁺+Br⁻ = " + key("CaBr₂") + "; (ii) Al³⁺+CO₃²⁻ = " + key("Al₂(CO₃)₃") + "; (iii) K⁺+SO₄²⁻ = " + key("K₂SO₄") + "; (iv) NH₄⁺+Cl⁻ = " + key("NH₄Cl")))),
        tip("Writing formulae:", "Cross over the charges of the ions to write the formula — e.g. Al³⁺ and O²⁻ give Al₂O₃; then reduce to the simplest ratio.")))
    s.append(card(3, "Exercises — Part 2 (Q. 7-10)", "182",
        answers((("Q.7 Fig. 9.18 — which diagram correctly represents Cl⁻?", key("(i)") + " — Cl⁻ has 2,8,8 (18 electrons in all); chlorine (at.no.17) gains one electron to form an ion with 18 electrons"),
                 ("Q.8 Formula unit mass.", "(i) NH₄NO₃ = 2(14)+4(1)+3(16) = " + key("80 u") + "; (ii) H₃PO₄ = 3+31+64 = " + key("98 u") + "; (iii) NaHCO₃ = 23+1+12+48 = " + key("84 u")),
                 ("Q.9 Formulae of compounds.", "(i) Mg+N = " + key("Mg₃N₂") + "; (ii) Li+N = " + key("Li₃N") + "; (iii) Na+S = " + key("Na₂S") + "; (iv) Al+O = " + key("Al₂O₃")),
                 ("Q.10 Table 9.3 (cation × anion).", "NH₄⁺ → NH₄NO₃, (NH₄)₂SO₄, (NH₄)₃PO₄; Li⁺ → LiNO₃, Li₂SO₄, Li₃PO₄; Al³⁺ → Al(NO₃)₃, Al₂(SO₄)₃, AlPO₄; Cu²⁺ → Cu(NO₃)₂, CuSO₄, Cu₃(PO₄)₂"))),
        tip("Polyatomic ions:", "NO₃⁻, SO₄²⁻, PO₄³⁻, NH₄⁺ stay as groups; when more than one is needed, put them in brackets with the number outside, e.g. Al₂(SO₄)₃.")))
    s.append(card(4, "Exercises — Part 3 (Q. 11-15, 19)", "182-183",
        answers((("Q.11 5.3 g Na₂CO₃ + 6.0 g acetic acid → 2.2 g CO₂ + 0.9 g water + 8.2 g sodium acetate.", "reactants = 11.3 g, products = 2.2+0.9+8.2 = 11.3 g → " + key("the law of conservation of mass holds")),
                 ("Q.12 Species: 11 protons, 12 neutrons, 10 electrons.", "(i) atomic number = 11, mass number = " + key("23") + "; (ii) protons(11) > electrons(10) → " + key("cation") + "; (iii) configuration = 2,8; (iv) species = " + key("Na⁺")),
                 ("Q.13 Element A (2,8,5) and B (2,8,7).", "(i) more reactive = " + key("B") + " (chlorine, needs 1 electron to complete the octet); (ii) both non-metals → " + key("covalent (sharing)") + "; (iii) formula = " + key("AB₃") + " (like PCl₃)"),
                 ("Q.14 Assertion (molten copper sulphate conducts) and reason.", key("(iii)") + " — assertion true, but reason false (in the molten state ions move freely, not fixed)"),
                 ("Q.15 ²⁷Al, ⁸⁰Br⁻, ²⁰¹Hg²⁺ (protons 13, 35, 80).", "²⁷Al — e.13, n.14; ⁸⁰Br⁻ — e." + key("36") + ", n.45; ²⁰¹Hg²⁺ — e." + key("78") + ", n.121"),
                 ("Q.19 Which bond conducts no electricity as a solid but conducts in water?", key("Ionic bond") + " — ions are fixed in the solid, but on dissolving in water the ions move freely and conduct electricity"))),
        tip("Electrons in an ion:", "An anion (Br⁻) has one more electron than protons; a cation (Hg²⁺) has two fewer electrons than protons; neutrons = mass − protons.")))
    return s


# ---------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Sound — Nature and Characteristics", "186 to 204",
        answers((("What kind of wave is sound?", "Sound is a " + key("longitudinal mechanical wave") + " that needs a medium (solid/liquid/gas) to travel"),
                 ("What are compression and rarefaction?", "As sound travels the medium's density changes — the higher-density region is a " + key("compression") + " and the lower-density region a " + key("rarefaction") + "; particles only vibrate about their mean position"),
                 ("What are wavelength, frequency, time period and amplitude?", key("Wavelength") + " is the distance between two successive compressions; " + key("frequency") + " is the number of oscillations per second; " + key("time period") + " is the time for one oscillation; " + key("amplitude") + " is the maximum change in density"),
                 ("What are echo, reverberation, infrasound and ultrasound?", key("Echo") + " is a distinctly heard reflected sound; " + key("reverberation") + " is sound persisting by repeated reflection; " + key("infrasound") + " is below 20 Hz and " + key("ultrasound") + " above 20 kHz"))),
        tip("Speed formula:", "Speed of sound v = frequency (f) × wavelength (λ); time period T = 1/f. Raising the frequency increases the compressions per second, but the speed stays unchanged.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-7)", "204 to 205",
        answers((("Q.1 Which observation shows sound is a mechanical wave?", key("(ii)") + " — sound needs a medium to travel"),
                 ("Q.2 On increasing the frequency, what increases?", key("(iii)") + " — the number of compressions per second (wavelength and time period decrease, speed unchanged)"),
                 ("Q.3 If 20 compressions pass in 4 seconds, frequency?", "20 ÷ 4 = " + key("(ii) 5 Hz")),
                 ("Q.4 Reflected sound 0.05 s later — echo or reverberation?", key("Reverberation") + " — a clear echo needs at least a 0.1 s gap; 0.05 s < 0.1 s so it is heard as reverberation, not a separate echo"),
                 ("Q.5 Fig. 10.30 (waves a and b).", "(i) " + key("wave (a)") + " has the longer wavelength (fewer, more spread-out waves); (ii) " + key("wave (a)") + " has the smaller amplitude (b's crests are higher)"),
                 ("Q.6 Fig. 10.31 (A highest, C lowest frequency).", "The curve with the most oscillations (close compressions, smallest wavelength) = " + key("A") + "; with the fewest (largest wavelength) = " + key("C") + "; the middle one = " + key("B")),
                 ("Q.7 Graph of a wave of density amplitude 3 units and wavelength 4 cm.", own("Draw the graph: density (y-axis) against distance (x-axis); set the amplitude to 3 units (crest to mean) and the distance between two successive crests to 4 cm")))),
        tip("Condition for an echo:", "A clear echo is heard only when the original and reflected sounds are at least 0.1 second apart; a smaller gap gives reverberation (sound persisting).")))
    s.append(card(3, "Exercises — Part 2 (Q. 8-11)", "205 to 206",
        answers((("Q.8 In a film a spacecraft explodes with light and sound together — the errors?", "(1) space is a vacuum, so " + key("sound cannot travel") + " there (no medium); (2) light travels far faster than sound, so the two " + key("cannot arrive together") + " (light first)"),
                 ("Q.9 Wavelength 3.44 m, speed 344 m/s. Time period?", "f = v/λ = 344/3.44 = 100 Hz; T = 1/f = " + key("0.01 s")),
                 ("Q.10 Sonar echo in 5 s, speed 1525 m/s. Depth?", "total distance = 1525 × 5 = 7625 m; depth = half = " + key("3812.5 m")),
                 ("Q.11 Parking sensor: beep at 1.2 m, ultrasound speed 345 m/s. To-and-fro time?", "total distance = 2 × 1.2 = 2.4 m; time = 2.4/345 ≈ " + key("0.007 s") + " (6.96 × 10⁻³ s)"))),
        tip("Sonar and echo distance:", "Finding distance from an echo, the wave must travel to the object and back, so the distance covered is doubled; depth/distance = (speed × time) ÷ 2.")))
    s.append(card(4, "Exercises — Part 3 (Q. 12-15)", "206",
        answers((("Q.12 Speed 331 m/s (0°C) and 344 m/s (22°C); extra time for 1720 m?", "time at 22°C = 1720/344 = 5 s; at 0°C = 1720/331 ≈ 5.196 s; extra time ≈ " + key("0.2 s")),
                 ("Q.13 Fig. 10.32 (speed 340 m/s, 8 cm).", "8 cm has 2 wavelengths → λ = " + key("4 cm (0.04 m)") + "; f = 340/0.04 = " + key("8500 Hz")),
                 ("Q.14 Fig. 10.33 (speed 345 m/s, waves A and B).", "wave A: λ = 2.5 cm → f = 345/0.025 = " + key("13800 Hz") + "; wave B: λ = 5.0 cm → f = 345/0.05 = " + key("6900 Hz")),
                 ("Q.15 Two sources A (air) and B (water); t(A) = 4.5 × t(B). Ratio of speeds in air and water?", "for the same distance, time ∝ 1/speed; t_A/t_B = v_water/v_air = 4.5 → air : water = " + key("1 : 4.5") + " (i.e. 2 : 9)"))),
        tip("Speed, frequency and wavelength:", "Using v = fλ any one quantity can be found from the other two; the speed of sound in air rises with temperature, so sound takes longer in cold air.")))
    return s


# ---------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Reproduction — Asexual, Sexual and Pollination", "208 to 222",
        answers((("Difference between asexual and sexual reproduction?", "In " + key("asexual reproduction") + " a single parent produces genetically identical offspring (clones) by mitosis; in " + key("sexual reproduction") + " two parents' traits combine, giving variation"),
                 ("What is pollination and its types?", "The transfer of pollen from the anther to the stigma; " + key("self-pollination") + " (within the same flower/plant) and " + key("cross-pollination") + " (between different plants)"),
                 ("What are fertilisation and zygote?", "The fusion of male and female gametes is " + key("fertilisation") + "; the cell it forms is the " + key("zygote") + ", which develops into an embryo"),
                 ("What is vegetative propagation?", "An asexual method in which a new plant grows from a " + key("part (root, stem, leaf)") + " of the plant — giving clones identical to the parent"))),
        tip("Asexual reproduction and variation:", "Offspring from asexual reproduction are genetically identical, so if one plant is susceptible to a disease, all are — they have little variation for disease resistance.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-8)", "225 to 226",
        answers((("Q.1 Removing anthers and dusting pollen from another plant ensures which process?", key("(ii) cross-pollination")),
                 ("Q.2 Correct order of the steps of sexual reproduction.", key("(iii) pollination → (i) germination of pollen → (ii) fertilisation → (iv) formation of zygote")),
                 ("Q.3 Assertion (zygote attaches to the uterine wall at once) and reason.", "The assertion is " + key("false") + " — the zygote first divides to form an embryo and is implanted a few days later; the reason is also false (the uterine wall is not always ready, it prepares according to the cycle)"),
                 ("Q.4 Why are asexual offspring identical to the parent?", "Because there is only " + key("one parent") + " and the offspring, formed by mitosis, is a " + key("copy (clone) of the parent") + ", with no mixing of genes"),
                 ("Q.5 Why does menstruation stop during pregnancy?", "After fertilisation the uterine wall is " + key("maintained (not shed)") + " to nourish the embryo; hormones keep it, so menstruation stops"),
                 ("Q.6 Why are night-blooming flowers white/pale?", "To be visible to " + key("nocturnal pollinators") + " (moths etc.) in the dark — pale colours reflect the available light and show up more (often fragrant too)"),
                 ("Q.7 Why are vegetatively propagated plants more prone to diseases?", "Because they are genetically " + key("identical (clones)") + "; lacking variation, if one is susceptible to a disease, all are"),
                 ("Q.8 Effect of only self-pollination over many generations on genetic variation?", "Genetic variation " + key("decreases") + ", because genes of different plants do not mix — offspring become more uniform and less adaptable"))),
        tip("Advantage of cross-pollination:", "Cross-pollination mixes genes of different plants, bringing variation to the offspring; this variation helps them adapt to diseases and a changing environment.")))
    s.append(card(3, "Exercises — Part 2 (Q. 9-13)", "226",
        answers((("Q.9 A farmer wants to quickly grow many genetically identical plants.", key("Vegetative propagation / tissue culture (micropropagation)") + " is suitable — these asexual methods rapidly give large numbers of identical clones"),
                 ("Q.10 Suresh's pollen-germination experiment (different sugar concentrations).", "(i) hypothesis — whether sugar concentration affects pollen germination and which is best; (ii) keep the same — " + key("type of pollen, temperature, time, amount of pollen") + "; change only the sugar concentration"),
                 ("Q.11 Identify the types of pollination (figures).", "Tomato (stamens cover the stigma) → " + key("self-pollination") + "; wheat (flowers open after pollination) → " + key("self-pollination") + "; papaya (male and female flowers on separate trees) → " + key("cross-pollination")),
                 ("Q.12 Apple orchard: natural pollination (A) vs bee colony (B).", "(i) hypothesis — adding bees increases yield/reduces fruit drop; (ii) variables — location, bee colony, fruit-set %, fruit-drop %; (iii)-(iv) location 'B' has more fruit-set (~40% vs 26%) and less fruit-drop (~8% vs 35%) → " + key("more pollinators raise yield") + " (plus honey)"),
                 ("Q.13 'In humans ovulation always occurs on day 14' — test it.", "The claim is " + key("not always true") + " — (1) the length of the menstrual cycle varies from person to person; (2) even in the same woman the cycle can change with stress, health and hormones, so the day of ovulation varies"))),
        tip("Importance of pollinators:", "Pollinators like bees raise crop yields; their declining numbers are a concern — mixed beekeeping gives both yield and honey.")))
    return s


# ---------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Biodiversity and the Five-Kingdom Classification", "230 to 248",
        answers((("Why is classification needed and what is its basic criterion?", "To study the vast biodiversity in an organised way; the basic criterion is " + key("cellular organisation") + " (prokaryotic/eukaryotic, uni/multicellular) and the mode of nutrition"),
                 ("What are Whittaker's five kingdoms?", key("Monera") + " (bacteria), " + key("Protista") + " (unicellular eukaryotes), " + key("Fungi") + " (fungi), " + key("Plantae") + " (plants), and " + key("Animalia") + " (animals)"),
                 ("What is the hierarchy of classification?", key("Kingdom → Phylum → Class → Order → Family → Genus → Species") + "; going down, the number of members decreases and shared features increase"),
                 ("Why are viruses not placed in the five kingdoms?", "Because they are " + key("acellular") + " (no cellular organisation), cannot reproduce on their own (only inside a host), and are inert outside a host"))),
        tip("Cellular organisation = the basic criterion:", "Xylem/phloem occur only in some plants, but cellular organisation (prokaryotic/eukaryotic) is in all organisms — so it is a more fundamental criterion.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-11)", "249",
        answers((("Q.1 Correct option confirming it is an insect.", key("(ii)") + " — a body with jointed legs (a feature of insects/arthropods)"),
                 ("Q.2 Cellular basis for placing a sponge in the animal kingdom?", key("(iii)") + " — presence of a cell membrane (and absence of a cell wall)"),
                 ("Q.4 Why is cellular organisation a more fundamental criterion than xylem/phloem?", "Cellular organisation is found in " + key("all organisms") + " and shows a basic developmental difference, whereas xylem/phloem are limited to some plants"),
                 ("Q.5 Unlabelled slide: a well-defined nucleus and many cilia. Which group?", key("Protista") + " — eukaryotic, unicellular, moving by cilia (like Paramecium)"),
                 ("Q.6 How does biodiversity contribute to ecosystem balance?", "Diverse organisms play different roles (producers, consumers, decomposers), the food web is " + key("more stable and resilient") + ", nutrient cycling continues — more diversity = more stability"),
                 ("Q.7 Problems of placing all unicellular organisms in one kingdom?", "They are fundamentally different — some prokaryotic (bacteria), some eukaryotic (protozoa); some autotrophic, some heterotrophic — grouping them together ignores these big differences"),
                 ("Q.8 Why are viruses not placed in the five kingdoms?", "They are " + key("acellular") + ", do not carry out their own metabolism, and multiply only inside a host cell — the basis of the five kingdoms (cellular structure) does not apply to them"),
                 ("Q.11 Pteridophytes and bryophytes lack flowers-seeds, yet why separate groups?", key("Bryophytes") + " are non-vascular (no xylem-phloem), simple body; " + key("pteridophytes") + " have vascular tissue (xylem-phloem) and a differentiated body (root-stem-leaf) — presence/absence of vascular tissue separates them"))),
        tip("Viruses (Q. 9-10):", "Viruses have genetic material (life-like) but no cellular organisation (non-life-like) — showing that the five-kingdom system has limits and classification keeps evolving.")))
    s.append(card(3, "Exercises — Part 2 (Q. 12-14)", "250",
        answers((("Q.12 Class or genus — which has fewer members but more shared features?", key("Genus") + " — going down the hierarchy members decrease and shared features increase, so a genus has fewer members but more common traits than a class"),
                 ("Q.13 A new organism: movement + autotrophic nutrition. Which features place it in Protista?", key("Eukaryotic, unicellular") + "; it can be autotrophic (photosynthetic) and also move (like Euglena) — not fitting plants/animals/fungi, so Protista"),
                 ("Q.14 Identification key to place a unicellular eukaryote in Fungi?", key("Presence of a cell wall") + " (of chitin), " + key("heterotrophic (absorptive/saprophytic) nutrition") + ", absence of chlorophyll — together these place it in Fungi"))),
        tip("The rule of the hierarchy:", "From kingdom towards species the number of organisms decreases and their similarities increase — species is the smallest, most alike unit.")))
    s.append(card(4, "Exercises — Part 3 (Q. 15)", "250-251",
        answers((("Q.15(i) Which is clearly a fungus? Observation?", key("Q") + " — cell wall present, chlorophyll absent, grows on dead organic matter (saprophytic)"),
                 ("Q.15(ii) Which belongs to Monera? Feature?", key("P") + " — no true nucleus (prokaryotic); survives high salinity-temperature (archaebacteria)"),
                 ("Q.15(iii) R and Q are both eukaryotic, yet different kingdoms — why?", "R is a " + key("unicellular protist") + " (movement and photosynthesis), Q is a " + key("multicellular fungus") + " (saprophytic) — cellularity and mode of nutrition separate them"),
                 ("Q.15(iv) Why can't organism S be classified by nutrition alone?", "Many organisms share the same mode of nutrition (heterotrophic); classification also needs " + key("structural-cellular features") + " (multicellularity, tissues, backbone), nutrition alone is not enough"),
                 ("Q.15(v) Why can organism T not be placed in any kingdom? What does it show?", "T is acellular — it has no " + key("cellular organisation") + "; this shows the five-kingdom system cannot accommodate acellular organisms like viruses (a limitation)"),
                 ("Q.15(vi) Problem of classifying by habitat alone?", "Unrelated organisms (of " + key("different kingdoms") + ") sharing the same habitat would be wrongly grouped together; habitat is not a scientific/reliable basis"),
                 ("Q.15(vii) New organism: multicellular, eukaryotic, no chlorophyll, absorbs nutrients from outside — Fungi or Animalia?", key("Fungi") + " — it " + key("absorbs") + " nutrients from outside (saprophytic/parasitic absorption), whereas animals ingest food and digest it internally"))),
        tip("Criteria for classification:", "Correct classification rests on several criteria — cellular organisation, cellularity, mode of nutrition and body structure; not on any single basis (nutrition or habitat) alone.")))
    return s


# ---------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Earth as a System, Spheres and Biogeochemical Cycles", "254 to 266",
        answers((("What are Earth's four major spheres?", key("Atmosphere") + " (air), " + key("hydrosphere") + " (water), " + key("lithosphere/geosphere") + " (rock-soil), and " + key("biosphere") + " (life); they interact to sustain life"),
                 ("What do biogeochemical cycles do?", "They " + key("recycle essential nutrients") + " between the living and non-living components (water, carbon, nitrogen, oxygen cycles)"),
                 ("How does the greenhouse effect warm the Earth?", "Earth's surface absorbs solar radiation and " + key("re-radiates it as heat") + ", which " + key("greenhouse gases trap") + " — the main cause of global warming"),
                 ("What is albedo and how does it affect climate?", "The fraction of solar radiation reflected by a surface; " + key("high albedo") + " (ice) reflects more and keeps it cool, " + key("low albedo") + " (dark ocean/forest) absorbs more and warms"))),
        tip("Role of the atmosphere:", "The atmosphere (greenhouse gases) traps some heat to keep Earth warm enough for life, and ozone blocks harmful UV rays — this balance makes life possible.")))
    s.append(card(2, "Exercises — Part 1 (Q. 1-6)", "267",
        answers((("Q.1 Role of biogeochemical cycles.", key("(ii)") + " — recycling essential nutrients between living and non-living components"),
                 ("Q.2 Main reason Earth warms up.", key("(iii)") + " — Earth's surface absorbs solar radiation and re-radiates it, which is trapped by greenhouse gases"),
                 ("Q.3 How does climate change affect the water cycle?", "Higher temperature → more evaporation → heavy rain/floods in places, drought in others; melting glaciers; " + key("irregular monsoons") + " and extreme weather"),
                 ("Q.4 How does albedo affect surface temperature and climate?", "High-albedo surfaces (ice/pale) " + key("reflect") + " more radiation and stay cool; low-albedo (dark) absorb more and warm; melting ice lowers albedo and increases warming"),
                 ("Q.5 Mountain and valley breezes; grass-covered vs bare rock.", "By day the slope heats and air rises (" + key("valley breeze") + "), by night cool air descends (" + key("mountain breeze") + "); " + key("bare rock heats more") + " (lower specific heat), so the breezes' temperatures differ"),
                 ("Q.6 Which atmospheric layer is responsible for wind, storms, rain?", key("Troposphere") + " (the lowest layer) — all weather phenomena occur here; the main cause is the " + key("uneven heating") + " of the surface (temperature-pressure differences)"))),
        tip("Troposphere:", "The layer nearest Earth, the troposphere, holds the clouds, winds, rain and storms, because uneven heating of the surface by the Sun creates convection and pressure differences in the air.")))
    s.append(card(3, "Exercises — Part 2 (Q. 7-12)", "267",
        answers((("Q.7 Processes of the nitrogen cycle; what if it did not cycle?", "Nitrogen " + key("fixation, nitrification, assimilation, ammonification, denitrification") + "; without cycling, plants would get no usable nitrogen → no proteins/DNA → life impossible"),
                 ("Q.8 Effect of deforestation on the oxygen and carbon cycles?", "Less photosynthesis means " + key("less O₂, more CO₂") + " (greenhouse effect rises); other effects — soil erosion, biodiversity loss, disruption of the water cycle and rainfall"),
                 ("Q.9 How does carbon return to the atmosphere (diagram)?", own("Draw the diagram: plants absorb CO₂ (photosynthesis) → animals eat plants → respiration releases CO₂; decomposition of dead organisms and burning of fuel/wood also return CO₂ to the atmosphere")),
                 ("Q.10 Why is excess CO₂ undesirable, though plants need it?", "Extra CO₂ is a greenhouse gas → it traps heat causing " + key("global warming/climate change") + "; more CO₂ accumulates than plants use, disturbing the climate"),
                 ("Q.11 How does heat escape from Earth's surface? Its significance?", "The surface returns heat as " + key("infrared (long-wave) radiation") + "; some escapes to space, some is trapped by greenhouse gases — this energy balance keeps Earth's temperature fit for life"),
                 ("Q.12 If Earth were a flat disc, the patterns of solar radiation and heating?", "On a round Earth the Sun's rays strike different latitudes at different angles (equator direct, poles slanting) → uneven heating, climate zones; on a flat disc heating would be " + key("nearly uniform") + ", with no climate zones or wind patterns"))),
        tip("The nitrogen cycle:", "Bacteria or the Haber-Bosch process convert atmospheric nitrogen into usable forms (nitrates/ammonia); these reach plants to make proteins — without it life cannot go on.")))
    s.append(card(4, "Exercises — Part 3 (Q. 13-15)", "267",
        answers((("Q.13 If atmospheric temperature rises, effects on the cryosphere, hydrosphere, biosphere?", key("Cryosphere") + " — melting glaciers/ice; " + key("hydrosphere") + " — rising sea level, warmer/acidic oceans; " + key("biosphere") + " — habitat loss, shifting/extinction of species, disrupted ecosystems"),
                 ("Q.14 How does Earth's atmosphere maintain a suitable temperature?", "Greenhouse gases trap some outgoing heat to keep Earth warm enough (average ~15°C); ozone blocks harmful rays; this balance also moderates day-night temperatures, making it fit for life"),
                 ("Q.15 Interconnections of Earth's spheres (with an example).", "The spheres are linked — water evaporates from the hydrosphere into the atmosphere, falls as rain on the lithosphere and nourishes the biosphere (plants); plants give O₂ to the atmosphere — disturbing one (e.g. deforestation) upsets the whole " + key("delicate balance")))),
        tip("Balance of the spheres:", "The atmosphere, hydrosphere, lithosphere and biosphere work in a delicate balance through cycles; disturbing one (pollution, deforestation) affects the whole system.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Exploration - Entering the World of Secondary Science.pdf",
         title="Exploration: Entering the World of Secondary Science",
         unit="Exploration &middot; The World of Science", build=ch1),
    dict(number=2, file="02 - Cell - The Building Block of Life.pdf",
         title="Cell: The Building Block of Life",
         unit="Exploration &middot; Cell", build=ch2),
    dict(number=3, file="03 - Tissues in Action.pdf",
         title="Tissues in Action",
         unit="Exploration &middot; Tissues", build=ch3),
    dict(number=4, file="04 - Describing Motion Around Us.pdf",
         title="Describing Motion Around Us",
         unit="Exploration &middot; Motion", build=ch4),
    dict(number=5, file="05 - Exploring Mixtures and their Separation.pdf",
         title="Exploring Mixtures and their Separation",
         unit="Exploration &middot; Mixtures and Separation", build=ch5),
    dict(number=6, file="06 - How Forces Affect Motion.pdf",
         title="How Forces Affect Motion",
         unit="Exploration &middot; Force and Laws of Motion", build=ch6),
    dict(number=7, file="07 - Work, Energy, and Simple Machines.pdf",
         title="Work, Energy, and Simple Machines",
         unit="Exploration &middot; Work and Energy", build=ch7),
    dict(number=8, file="08 - Journey Inside the Atom.pdf",
         title="Journey Inside the Atom",
         unit="Exploration &middot; Atomic Structure", build=ch8),
    dict(number=9, file="09 - Atomic Foundations of Matter.pdf",
         title="Atomic Foundations of Matter",
         unit="Exploration &middot; Molecules, Ions and Bonds", build=ch9),
    dict(number=10, file="10 - Sound Waves - Characteristics and Applications.pdf",
         title="Sound Waves: Characteristics and Applications",
         unit="Exploration &middot; Sound Waves", build=ch10),
    dict(number=11, file="11 - Reproduction - How Life Continues.pdf",
         title="Reproduction: How Life Continues",
         unit="Exploration &middot; Reproduction", build=ch11),
    dict(number=12, file="12 - Patterns in Life - Diversity and Classification.pdf",
         title="Patterns in Life: Diversity and Classification",
         unit="Exploration &middot; Diversity and Classification", build=ch12),
    dict(number=13, file="13 - Earth as a System - Energy, Matter, and Life.pdf",
         title="Earth as a System: Energy, Matter, and Life",
         unit="Exploration &middot; Earth System", build=ch13),
]

SOLUTIONS = CHAPTERS
