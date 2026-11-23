"""Class 7 Science — "Curiosity" (English): illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (gecu1 series, Reprint 2026-27) that were
downloaded and read. The "Let us enhance our learning" exercises and the
chapter text ("In a Nutshell") are the source of truth; questions that depend
on the student's own observation, experiment or local place are marked own(...)
instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The world of science", "1 to 3",
        do("\U0001F52C", "Answer about what science is in Grade 7."),
        answers((("What is this book an invitation to do?", "to " + key("question, perform experiments and explore") + " the beautiful world we live in"),
                 ("Is science only about collecting facts?", key("No") + " — science is a " + key("process") + ", a way of thinking that welcomes curiosity and asks questions"),
                 ("What deeper questions will Grade 7 ask?", key("How do things work?") + " Why do events happen the way they do? What can we learn from " + key("patterns in nature") + "?"),
                 ("Why follow a butterfly and a paper plane on the page numbers?", "because " + key("learning takes flight when curiosity leads") + " the way"))),
        tip("All connected:", "the chapters cover physics, chemistry, biology and earth science, but the ideas are all interconnected — a discovery in one area inspires questions in another.")))
    s.append(card(2, "Think like a scientist", "4 to 6",
        do("\U0001F9ED", "Answer about exploring and asking questions."),
        answers((("Science is not just about discovery — what else is it about?", key("responsibility") + " — human activities are linked to the natural world and society"),
                 ("How can science help the world?", "by " + key("addressing environmental challenges") + " and helping create a more sustainable world"),
                 ("What is the first step to being a good science explorer?", "to be " + key("curious") + " — observe keenly and ask questions"),
                 ("Complete the saying.", "to be a wise person, you must be a " + key("'whys' person")))),
        tip("Even confirmed guesses:", "experiments that seem to confirm what we expect can still lead to new questions that need more experiments.")))
    s.append(card(3, "Question the Answer", "6",
        do("❓", "Activity 1.1 — write a question for each answer."),
        own("For each given answer ('Because the cat's teeth were crooked.', 'Just add some milk.', 'Don't panic, I have my towel.', '42'), make up your own curious, creative question that could lead to it. There are no wrong questions — let your imagination run wild.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Indicators and litmus", "8 to 10",
        do("\U0001F9EA", "Answer about acid-base indicators."),
        answers((("What is an acid-base indicator?", "a substance that shows " + key("different colours") + " in acidic and basic solutions"),
                 ("What is litmus obtained from?", "a natural substance obtained from " + key("lichens")),
                 ("What does an acid do to litmus?", "it turns " + key("blue litmus red")),
                 ("What does a base do to litmus?", "it turns " + key("red litmus blue")),
                 ("What are neutral substances?", "those that are " + key("neither acidic nor basic") + " — they do not change either litmus (tap water, sugar solution, salt solution)"))),
        tip("Taste and feel:", "acids taste sour (lemon, tamarind); bases taste bitter and feel soapy or slippery. Never taste an unknown substance.")))
    s.append(card(2, "Natural indicators", "11 to 16",
        do("\U0001F339", "Answer about red rose and turmeric indicators."),
        answers((("What colour does red rose extract give?", key("red") + " in an acidic solution and " + key("green") + " in a basic solution"),
                 ("What does turmeric paper show?", "its yellow colour turns " + key("red in a basic solution") + " and stays unchanged in acidic and neutral solutions"),
                 ("Can turmeric tell an acid from a neutral substance?", key("No") + " — turmeric can only detect bases; it cannot tell acidic from neutral"),
                 ("What are olfactory indicators?", "substances like " + key("onion") + " whose " + key("odour changes") + " in acidic or basic media"))),
        tip("Common acids:", "citric acid is in lemon and orange, tartaric acid in tamarind, acetic acid in vinegar, ascorbic acid (Vitamin C) in amla.")))
    s.append(card(3, "Neutralisation in daily life", "17 to 19",
        do("⚖️", "Answer about acids meeting bases."),
        answers((("What is a neutralisation reaction?", "when an acid and a base react to form " + key("salt and water") + ", with the release of " + key("heat")),
                 ("Write the neutralisation word equation.", key("Acid + Base → Salt + Water + Heat")),
                 ("How is an ant bite (formic acid) treated?", "by rubbing " + key("moist baking soda") + ", a base, to neutralise the acid"),
                 ("How is acidic soil treated?", "by adding " + key("lime") + " (a base); basic soil is treated with " + key("organic matter") + " like manure"))),
        tip("Factory waste:", "acidic factory waste is neutralised with basic substances before it is released into a lake, so the fish are not harmed.")))
    s.append(card(4, "Let us enhance our learning", "20 to 21",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. A solution turns red litmus blue. Which addition reverses it?", key("(iii) Vinegar") + " — an acid neutralises the base"),
                 ("Q2. A turns red litmus blue, B turns turmeric red, C turns red rose extract green. A, B, C are?", key("(iv) Basic, basic, basic")),
                 ("Q4. Red litmus: no change; blue litmus: turns red; turmeric: no change. Nature?", key("Acidic") + " — only an acid turns blue litmus red, and turmeric is unchanged"),
                 ("Q5. Which indicator should a blindfolded Manya use?", "an " + key("olfactory indicator") + " (like onion) whose smell changes, since she cannot see colour"),
                 ("Q7. Grape juice + red rose extract turns red; add baking soda?", "it turns " + key("green") + ", because baking soda is basic and neutralises the acid"),
                 ("Q10. Can turmeric paper alone tell vinegar, baking soda and sugar solutions apart?", key("No") + " — only the baking soda (basic) turns it red; vinegar and sugar both leave it unchanged"))),
        tip("Q12 flowchart:", "use litmus to test the soil; acidic soil is treated with lime, basic soil with organic matter (manure/compost).")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Electric cell and battery", "24 to 26",
        do("\U0001F50B", "Answer about the source of electricity."),
        answers((("What is an electric cell?", "a " + key("portable source of electrical energy")),
                 ("How many terminals does a cell have?", "two — a " + key("positive (+)") + " metal cap and a " + key("negative (−)") + " metal disc"),
                 ("What is a battery?", "a combination of " + key("two or more cells") + ", with the positive terminal of one joined to the negative of the next"),
                 ("Why use more than one cell?", "it provides energy to the circuit for a " + key("longer time") + " and/or " + key("more energy")))),
        tip("Safety first:", "never experiment with the power supply from wall sockets — use only cells or batteries from torches, clocks or remotes.")))
    s.append(card(2, "Incandescent lamp and LED", "26 to 31",
        do("\U0001F4A1", "Answer about the two kinds of lamp."),
        answers((("What glows in an incandescent lamp?", "the thin wire called the " + key("filament") + ", which gets hot and glows"),
                 ("Does an incandescent lamp care which way the cell is connected?", key("No") + " — it glows as long as the circuit is complete"),
                 ("How is an LED different?", "it has " + key("no filament") + " and lets current pass in " + key("one direction only")),
                 ("How do you connect an LED correctly?", "its " + key("positive (longer wire)") + " to the battery's positive, and its " + key("negative (shorter wire)") + " to the battery's negative"))),
        tip("Fused lamp:", "an incandescent lamp that will not glow has usually 'fused' — its filament is broken, so current cannot flow.")))
    s.append(card(3, "Circuit, switch, conductors", "32 to 36",
        do("\U0001F501", "Answer about completing a circuit."),
        answers((("When does a lamp glow in a circuit?", "when the " + key("circuit is complete") + " and current flows through it"),
                 ("What is the direction of current in a circuit?", "from the " + key("positive to the negative") + " terminal of the cell"),
                 ("What does a switch do?", "it " + key("completes or breaks") + " a circuit (ON = closed, OFF = open)"),
                 ("What are conductors and insulators?", key("conductors") + " (metals) let current flow easily; " + key("insulators") + " (plastic, rubber, glass, wood) do not"))),
        tip("Why wires are covered:", "copper carries the current; the plastic or rubber cover is an insulator that protects us from electric shock.")))
    s.append(card(4, "Let us enhance our learning", "37 to 39",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Choose the incorrect statement about a switch.", key("(i)") + " 'A switch is the source of electric current' is wrong — the " + key("cell") + " is the source"),
                 ("Q3. In Fig. 3.17 (two lamps in series), if one filament breaks, will the other glow?", key("No") + " — the circuit breaks, so no current flows and the other lamp cannot glow"),
                 ("Q4. A student left the insulation on the connecting wires. Will the lamp glow?", key("No") + " — the insulation stops current from flowing at the joints"),
                 ("Q7. List reasons a closed circuit's lamp may not glow.", key("fused lamp, dead cell, loose or broken wire, wrongly connected LED") + "; test by replacing each part one by one"),
                 ("Q9. How do you find a battery's terminals if the marks are rubbed off?", "connect an " + key("LED") + " — it glows only when its longer wire meets the positive terminal"))),
        tip("Q10 working cells:", "make a simple cell-lamp tester and put each of the six cells in it one by one; the cell is working if the lamp glows.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Properties of metals", "In a Nutshell",
        do("\U0001FA99", "Answer about how metals behave."),
        answers((("Are metals lustrous or non-lustrous?", "generally " + key("lustrous") + " (shiny), while most non-metals are non-lustrous"),
                 ("What do malleable and ductile mean?", key("malleable") + " = can be beaten into thin sheets; " + key("ductile") + " = can be drawn into wires"),
                 ("Do metals conduct heat and electricity?", key("Yes") + " — metals are good conductors; non-metals are generally poor conductors"),
                 ("Name three metals and three non-metals.", key("iron, copper, aluminium") + " (metals); " + key("oxygen, carbon, sulfur") + " (non-metals)"))),
        tip("Non-metals matter too:", "we breathe oxygen, carbon builds all life, nitrogen makes fertilisers, chlorine purifies water and iodine is an antiseptic.")))
    s.append(card(2, "Reactions of metals", "In a Nutshell",
        do("\U0001F525", "Answer about how metals react."),
        answers((("What do metals form with oxygen?", key("metal oxides") + ", which are " + key("basic") + " in nature (turn red litmus blue)"),
                 ("What do non-metals form with oxygen?", key("oxides that are acidic") + " in nature (turn blue litmus red)"),
                 ("Do non-metals usually react with water?", key("No") + " — non-metals generally do not react with water"),
                 ("What is corrosion?", "the " + key("damage to metal") + " when it is exposed to moist air; rusting of iron is an example"))),
        tip("Rusting needs:", "both air (oxygen) and water (moisture) must be present for iron to rust.")))
    s.append(card(3, "Let us enhance our learning", "55 to 56",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which cheap metal, easily folded into thin sheets, is used for food packaging?", key("(i) Aluminium")),
                 ("Q2. Which metal catches fire on contact with water?", key("(iv) Sodium")),
                 ("Q3(i). Aluminium and copper are non-metals. (T/F)", key("False") + " — they are metals"),
                 ("Q3(ii). Metal oxides turn blue litmus red. (T/F)", key("False") + " — metal oxides are basic, so they turn red litmus blue"),
                 ("Q3(iii). Oxygen is a non-metal essential for respiration. (T/F)", key("True")),
                 ("Q3(iv). Copper vessels boil water because they conduct electricity. (T/F)", key("False") + " — it is because they are good conductors of heat"))),
        tip("Q4 jewellery:", "only a few metals (gold, silver, platinum) are lustrous and do not corrode or tarnish easily, so they are suitable for jewellery.")))
    s.append(card(4, "Match the use to the element", "55",
        do("\U0001F9E9", "Match each use (Q5) to the metal or non-metal."),
        match([("\U0001F50C", "Electrical wiring"), ("\U0001F48D", "Most malleable, ductile"), ("\U0001FAC1", "Life needs it"), ("\U0001F33E", "Healthy plants (fertiliser)")],
              [("", "Copper"), ("", "Gold"), ("", "Oxygen"), ("", "Nitrogen")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Q6 and Q9:", "magnesium + oxygen → magnesium oxide (basic); sulfur + oxygen → sulfur dioxide (acidic). Of nails in oil, water and vinegar, only the one in oil does not rust — oil keeps out air and moisture.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Physical and chemical change", "58 to 61",
        do("❄️", "Answer about the two kinds of change."),
        answers((("What is a physical change?", "a change in which only " + key("physical properties") + " (shape, size, state) change and " + key("no new substance") + " is formed"),
                 ("What is a chemical change?", "a change in which " + key("one or more new substances") + " are formed, through a chemical reaction"),
                 ("Blowing air into lime water turns it milky — which change?", "a " + key("chemical change") + " — carbon dioxide forms new calcium carbonate"),
                 ("Give examples of chemical changes.", key("combustion, cooking, rusting") + " and curdling of milk"))),
        tip("Test for carbon dioxide:", "a gas that turns lime water milky is carbon dioxide — the test used for vinegar + baking soda too.")))
    s.append(card(2, "Combustion and the fire triangle", "62 to 65",
        do("\U0001F525", "Answer about burning."),
        answers((("What is combustion?", "a chemical reaction in which a substance reacts with " + key("oxygen") + " and gives out " + key("heat and/or light")),
                 ("What is ignition temperature?", "the " + key("lowest temperature") + " at which a substance catches fire"),
                 ("What three things does combustion need?", "a " + key("fuel") + " (combustible substance), " + key("oxygen") + ", and " + key("heat") + " to reach the ignition temperature"),
                 ("Is burning a candle physical, chemical or both?", key("both") + " — melting and evaporation of wax are physical; burning of the wax vapour is chemical"))),
        tip("Putting out a fire:", "covering a candle with a glass, or wrapping a blanket around burning clothes, cuts off the oxygen supply and stops the fire.")))
    s.append(card(3, "Reversible changes and weathering", "66 to 68",
        do("♻️", "Answer about reversing changes and slow natural changes."),
        answers((("Can all changes be reversed?", key("No") + " — some can (melting ice, dissolving sugar), but many cannot (cooking, grinding, ripening)"),
                 ("Are all changes desirable?", key("No") + " — curd forming is desirable, rusting and food decay are usually undesirable"),
                 ("What is weathering?", "the " + key("physical and chemical changes") + " that break rocks into smaller pieces and finally form " + key("soil")),
                 ("What is erosion?", "the " + key("moving of broken rock and soil") + " from one place to another by wind and flowing water — a physical change"))),
        tip("Same waste, different value:", "a change undesirable in one case can be useful in another — decomposing food waste makes useful compost.")))
    s.append(card(4, "Let us enhance our learning", "69 to 71",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which are characteristics of a physical change?", key("(c) (i) and (iii)") + " — state may or may not change, and no new substance is formed"),
                 ("Q3(ii). Collecting water vapour by condensing is a chemical change. (T/F)", key("False") + " — it is a physical change"),
                 ("Q3(iv). Mixing baking soda with lemon juice is a chemical change. (T/F)", key("True")),
                 ("Q4(iv). Magnesium burnt in air forms magnesium oxide, which is ...", key("basic") + " in nature; burning of magnesium is a " + key("chemical") + " change"),
                 ("Q5. Water to ice and water to steam — physical or chemical?", key("physical") + " — only the state changes, no new substance forms, and they are reversible"),
                 ("Q6. Is curdling of milk physical or chemical?", key("chemical") + " — a new substance (curd) forms and it cannot be reversed"))),
        tip("Q10 lime water:", "lime water turns milky only where carbon dioxide is made — (a) vinegar + baking soda and (d) lemon juice + baking soda; not with vinegar + salt or lemon + vinegar.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Adolescence and puberty", "74 to 77",
        do("\U0001F331", "Answer about the teenage years."),
        answers((("What is adolescence?", "the stage of change from childhood to adulthood, generally from about " + key("10 to 19 years")),
                 ("Name some visible changes of adolescence.", "increase in " + key("height and weight") + ", change in " + key("voice") + " (Adam's apple in boys), " + key("acne") + ", and growth of body hair"),
                 ("What are secondary sexual characteristics?", "features (facial hair, deeper voice, breast development) that " + key("distinguish males from females") + " but are not directly used in reproduction"),
                 ("What is puberty?", "the stage in which the body develops into an adult " + key("capable of reproduction")))),
        tip("All at your own pace:", "the timing and extent of these changes vary from person to person — these variations are completely normal.")))
    s.append(card(2, "Reproductive changes and hormones", "77 to 85",
        do("\U0001FA78", "Answer about internal changes."),
        answers((("What internal change marks adolescence in girls?", "the start of the " + key("menstrual cycle") + ", which recurs about every 28–30 days"),
                 ("What is menstruation?", "the phase when " + key("blood is discharged") + " from the body, lasting about three to seven days"),
                 ("When does menstruation usually stop?", "by about the age of " + key("45–55 years")),
                 ("What controls the changes of adolescence?", key("hormones") + " — chemicals made in the body that regulate growth and development"))),
        own("Myths and taboos about menstruation (like isolating menstruating girls) have no scientific basis. Discuss with your teacher how a scientific outlook promotes good reproductive health.")))
    s.append(card(3, "Staying healthy as a teenager", "79 to 84",
        do("\U0001F96C", "Answer about healthy habits."),
        answers((("Why is a nutritious diet important in adolescence?", "because it is a period of " + key("rapid growth") + " — proteins and carbohydrates for growth, plus fats, vitamins and minerals"),
                 ("Why is personal hygiene important?", "to protect from infection, especially the armpits and pubic region, and " + key("menstrual hygiene") + " for girls"),
                 ("What should you do about addictive substances?", "say " + key("NO") + " to tobacco, alcohol and drugs the first time and every time — they harm health and are addictive"),
                 ("What else keeps adolescents healthy?", key("regular exercise") + ", a balanced social life, and using social media responsibly"))),
        tip("Seek support:", "the first step to overcoming any pressure or addiction is talking to trusted people — parents, teachers and friends.")))
    s.append(card(4, "Let us enhance our learning", "85 to 87",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Why do pimples appear, and how can Ramesh get relief?", "from " + key("increased oily secretions") + " that clog skin pores; keep the face clean, eat well and do not squeeze them"),
                 ("Q3. Unscramble: nstmnoiaretu, iceov xob, urtypeb, lahoclo and srugd.", key("menstruation, voice box, puberty, alcohol and drugs")),
                 ("Q4. Shalu says adolescence brings only physical changes. Is she right?", key("No") + " — it also brings " + key("emotional, behavioural and reproductive") + " changes"),
                 ("Q8. Why were Mary and Manoj advised differently for a neck swelling?", "Mary's is " + key("goitre") + " (iodine deficiency, needs treatment); Manoj's is the normal " + key("Adam's apple") + " of puberty"))),
        tip("Q9 categories:", "only in boys — moustache and facial hair; only in girls — breast development; common to both — change in voice, pimples, and hair in the armpits and pubic region.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Conduction of heat", "90 to 92",
        do("\U0001F373", "Answer about heat through solids."),
        answers((("What is conduction?", "heat transfer from the " + key("hotter part to the colder part") + " of an object, where particles pass heat on but " + key("do not move") + " from their places"),
                 ("Which fall first in the pin-and-wax activity?", "the pins " + key("nearest the flame") + " — heat travels along the strip and melts the wax in order"),
                 ("Which materials are good and poor conductors of heat?", key("metals") + " are good conductors; " + key("wood, glass, clay and air") + " are poor conductors (insulators)"),
                 ("Why do woollen clothes keep us warm?", "wool " + key("traps air") + ", and air is a poor conductor, so it reduces heat loss from our body"))),
        tip("Hollow bricks and blankets:", "air trapped in hollow bricks, or between two thin blankets, is a poor conductor — it keeps houses and us warm.")))
    s.append(card(2, "Convection and breezes", "92 to 96",
        do("\U0001F4A8", "Answer about heat in liquids and gases."),
        answers((("What is convection?", "heat transfer by the " + key("actual movement of particles") + " of a liquid or gas"),
                 ("Why does warm air or smoke rise?", "on heating it " + key("expands, becomes lighter") + " and rises, while cooler, heavier air comes down to take its place"),
                 ("Does land or water heat up faster?", key("land (soil)") + " heats up and cools down faster than water"),
                 ("What is a sea breeze?", "cool air moving " + key("from the sea to the land") + " by day; at night a " + key("land breeze") + " blows from land to sea"))),
        tip("In solids vs fluids:", "heat moves through solids mainly by conduction, and through liquids and gases mainly by convection.")))
    s.append(card(3, "Radiation and the water cycle", "96 to 100",
        do("☀️", "Answer about radiation and water underground."),
        answers((("What is radiation?", "heat transfer that needs " + key("no medium") + " — the way heat from the Sun or a fire reaches us"),
                 ("Why wear light clothes in summer?", "light colours " + key("reflect") + " heat; dark colours " + key("absorb") + " heat, so they feel warmer in winter"),
                 ("What is the water cycle?", "the continuous movement of water — " + key("evaporation, condensation and precipitation") + " — that redistributes and replenishes water"),
                 ("What are infiltration and aquifers?", key("infiltration") + " is surface water seeping through soil and rock; " + key("aquifers") + " are underground layers that store this groundwater"))),
        tip("Fastest seepage:", "water seeps fastest through gravel, slower through sand and slowest through clay, because gravel has the widest spaces.")))
    s.append(card(4, "Let us enhance our learning", "102 to 104",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1(ii). Pins I–IV on a strip, candle below pin I. Which fall first?", key("(b)") + " — pins I and II (nearest the flame) fall earlier than III and IV"),
                 ("Q1(iii). Best place for a smoke detector?", key("(c) on the ceiling") + " — hot smoke rises by convection"),
                 ("Q2. Does a leaky tumbler inside a second tumbler keep lassi cold longer?", key("Yes") + " — the trapped air between them is a poor conductor and slows heat flow"),
                 ("Q3(i). Heat transfer in solids takes place through convection. (T/F)", key("False") + " — through conduction"),
                 ("Q3(iii). Clay allows more seepage than sand. (T/F)", key("False") + " — sand allows more seepage than clay"),
                 ("Q7. Why hollow bricks in hot regions?", "the " + key("trapped air") + " is a poor conductor, keeping houses cool in summer and warm in winter"))),
        tip("Q8 water bodies:", "large water bodies heat and cool slowly, so places near them have moderate, less extreme temperatures.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Measuring time and the pendulum", "106 to 112",
        do("⏱️", "Answer about timekeeping."),
        answers((("Name some early time-measuring devices.", key("sundials, water clocks, hourglasses") + " and " + key("candle clocks")),
                 ("What is one oscillation of a pendulum?", "the bob going from one extreme position, to the other, and " + key("back again")),
                 ("What is the time period of a pendulum?", "the time taken to complete " + key("one oscillation")),
                 ("What does the time period depend on?", "only its " + key("length") + " — not on the mass of the bob; it is constant at a place"))),
        tip("SI unit of time:", "the second (s); 60 s = 1 min and 60 min = 1 h. Write the symbols s, min and h in lowercase, with a space after the number.")))
    s.append(card(2, "Speed", "113 to 115",
        do("\U0001F3C3", "Answer about how fast things move."),
        answers((("Who is moving faster?", "the one that covers " + key("more distance in the same time")),
                 ("What is speed?", "the " + key("total distance covered") + " divided by the " + key("total time taken")),
                 ("What is the SI unit of speed?", key("metre per second (m/s)") + "; it can also be in km/h"),
                 ("Write the two rearranged formulas.", key("distance = speed × time") + " and " + key("time = distance ÷ speed")))),
        tip("Average speed:", "since objects rarely move at a steady speed, the speed we calculate is really the average speed.")))
    s.append(card(3, "Uniform and non-uniform motion", "116 to 117",
        do("\U0001F686", "Answer about linear motion."),
        answers((("What is uniform linear motion?", "motion along a straight line at a " + key("constant speed") + " — equal distances in equal times"),
                 ("What is non-uniform linear motion?", "straight-line motion whose " + key("speed keeps changing") + " — unequal distances in equal times"),
                 ("Which train is in uniform motion, X or Y?", key("Train X") + ", which covers equal distances (20 km) in each 10-minute interval"),
                 ("What instruments show speed and distance in a vehicle?", "the " + key("speedometer") + " (speed) and the " + key("odometer") + " (distance)"))),
        tip("Real life:", "uniform motion is an idealisation; a car on an empty highway is nearly uniform, but in city traffic it is non-uniform.")))
    s.append(card(4, "Let us enhance our learning", "118 to 119",
        do("\U0001F4DD", "Worked numerical answers."),
        answers((("Q1. Speed of a car travelling 150 m in 10 s, in km/h?", "150 ÷ 10 = 15 m/s = " + key("54 km/h")),
                 ("Q3. A train at 25 m/s covers 360 km. Time taken?", "360000 m ÷ 25 m/s = 14400 s = " + key("4 h")),
                 ("Q4. A train goes 180 km in 3 h. Speed and distance in 4 h?", key("60 km/h") + " (≈ 16.7 m/s); in 4 h it covers " + key("240 km")),
                 ("Q5. A horse runs at 18 m/s; a train at 72 km/h. Which is faster?", "72 km/h = 20 m/s, so the " + key("train is faster by 2 m/s")),
                 ("Q11. 2 km journey: 500 m at 10 m/s, 500 m at 5 m/s, rest in 200 s total.", "times 50 s + 100 s used; last 1000 m in 50 s = " + key("20 m/s") + "; average speed = 2000 ÷ 200 = " + key("10 m/s")))),
        tip("Q8 average:", "a car covering 60, 70 and 50 km in three hours is in non-uniform motion; its average speed is 180 ÷ 3 = 60 km/h.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Digestion in humans", "122 to 127",
        do("\U0001F9B7", "Answer about the journey of food."),
        answers((("Where does digestion begin?", "in the " + key("mouth") + ", where teeth chew the food and " + key("saliva") + " begins breaking down starch into sugar"),
                 ("How does food move down the food pipe?", "the walls " + key("contract and relax") + " in a wave-like motion to push food to the stomach"),
                 ("What does the stomach do?", "it churns food and mixes it with " + key("digestive juice, acid and mucus") + "; the acid also kills bacteria"),
                 ("Which organ absorbs the digested food?", "the " + key("small intestine") + ", through finger-like projections that pass nutrients into the blood"))),
        tip("Large intestine:", "it absorbs water and some salts from the undigested food; the semi-solid waste (stool) leaves through the anus — egestion.")))
    s.append(card(2, "Digestion in other animals", "127 to 128",
        do("\U0001F404", "Answer about how animals differ."),
        answers((("What is rumination?", "grass-eaters like cows " + key("swallow grass, then bring it back") + " to the mouth to chew it thoroughly — they are " + key("ruminants")),
                 ("How do birds grind their food?", "birds have no teeth; they use a muscular " + key("gizzard") + ", often with swallowed grit (small stones)"),
                 ("Q1. Complete the journey of food.", "Food → Mouth → " + key("Oesophagus") + " → Stomach → " + key("Small intestine") + " → " + key("Large intestine") + " → Anus"),
                 ("Q2. Iodine on chapati (A), chewed chapati (B), boiled potato (C)?", "A and C turn " + key("blue-black") + " (starch); B shows " + key("little or no change") + ", as saliva broke down the starch"))),
        tip("Why food tastes sweet:", "chewing rice or chapati a long time makes it taste sweet, because saliva turns the starch into sugar.")))
    s.append(card(3, "Breathing and respiration", "128 to 133",
        do("\U0001FAC1", "Answer about how we breathe."),
        answers((("What is breathing?", "the " + key("inhaling and exhaling") + " of air to take in oxygen and give out carbon dioxide"),
                 ("Where does gas exchange happen?", "in the " + key("alveoli") + " of the lungs — oxygen enters the blood, carbon dioxide leaves it"),
                 ("What is respiration?", "the process that uses oxygen to break down glucose and " + key("release energy") + ": Glucose + Oxygen → Carbon dioxide + Water + Energy"),
                 ("How are breathing and respiration different?", "breathing is a " + key("physical process") + "; respiration is a " + key("chemical process") + " inside the body"))),
        tip("Lime water test:", "exhaled air turns lime water milky but inhaled air does not, showing exhaled air has more carbon dioxide.")))
    s.append(card(4, "Let us enhance our learning", "134 to 136",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q3. Role of the diaphragm in breathing?", key("(iii)") + " to help in inhalation and exhalation"),
                 ("Q6. Anu: 'we inhale air'; Shanu: 'oxygen'; Tanu: 'air rich in oxygen'. Who is right?", key("Tanu") + " — we inhale air, which is rich in oxygen (about 21%), not pure oxygen"),
                 ("Q7. Why do we sneeze in dusty air?", "it is a " + key("reflex") + " that throws out the dust trapped by the hair and mucus in the nose"),
                 ("Q8. Why did Anusha breathe faster than Paridhi after running?", "she " + key("ran harder / is less fit") + ", so her body needed more oxygen to release energy"),
                 ("Q9 and Q10. What were Yadu and Rakshita testing?", "Yadu: that " + key("saliva breaks down starch") + "; Rakshita: that " + key("exhaled air has more carbon dioxide")))),
        tip("Q4 match:", "nostrils – air enters; nasal passages – hair and mucus trap dust; windpipe – air reaches the lungs; alveoli – gases are exchanged; ribcage – protects the lungs.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "How plants make food", "138 to 146",
        do("\U0001F33F", "Answer about photosynthesis."),
        answers((("What do plants need to grow well?", "both " + key("sunlight and water") + " (and nutrients from the soil)"),
                 ("Why are leaves called the food factories?", "they contain " + key("chlorophyll") + ", a green pigment that captures sunlight to make food"),
                 ("What four things are needed for photosynthesis?", key("sunlight, water, chlorophyll") + " and " + key("carbon dioxide")),
                 ("Write the word equation of photosynthesis.", key("Carbon dioxide + Water → Glucose + Oxygen") + " (in sunlight, using chlorophyll)"))),
        tip("Starch test:", "iodine turns a leaf blue-black only on the green parts of a plant kept in sunlight — showing starch was made there.")))
    s.append(card(2, "Transport and respiration in plants", "147 to 149",
        do("\U0001F4A7", "Answer about gases, water and food in plants."),
        answers((("What are stomata?", "tiny " + key("pores on the leaf surface") + " that let plants exchange carbon dioxide and oxygen"),
                 ("What does the xylem do?", "it carries " + key("water and minerals") + " from the roots to all parts of the plant"),
                 ("What does the phloem do?", "it carries " + key("food") + " made in the leaves to all parts of the plant"),
                 ("Do plants respire?", key("Yes") + " — all parts respire, breaking down glucose with oxygen to release energy"))),
        tip("Oxygen released:", "a water plant in sunlight gives off bubbles of oxygen — shown when a lit matchstick flares in the collected gas.")))
    s.append(card(3, "Let us enhance our learning (I)", "150 to 151",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Photosynthesis vs respiration — raw materials?", "photosynthesis: " + key("carbon dioxide + water") + "; respiration: " + key("glucose + oxygen")),
                 ("Q1. Products?", "photosynthesis: " + key("glucose + oxygen") + "; respiration: " + key("carbon dioxide + water + energy")),
                 ("Q2. What if all photosynthesising organisms vanished?", "no food and no oxygen would be made, so " + key("living things could not survive")),
                 ("Q3. Where does a potato's starch come from?", "made in the " + key("leaves") + " by photosynthesis and carried through the " + key("phloem") + " to be stored in the potato"),
                 ("Q5. X + Y → Carbon dioxide + Z + Energy. What are X, Y, Z?", "X = " + key("glucose") + ", Y = " + key("oxygen") + ", Z = " + key("water")))),
        tip("Q4 broad leaves:", "the broad, flat shape gives a large surface to catch more sunlight and carbon dioxide, making photosynthesis more efficient.")))
    s.append(card(4, "Let us enhance our learning (II)", "151 to 152",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q6. Plant in sunlight vs dark — what is being tested?", "whether " + key("sunlight is needed") + " for photosynthesis; the sunlit plant stays green and its leaf gives a " + key("positive iodine test")),
                 ("Q7. In which set-up is starch formed?", "only in " + key("(a) sunlight with carbon dioxide") + "; the others form no starch"),
                 ("Q7. In which set-up is oxygen generated?", "only in " + key("(a) sunlight with carbon dioxide")),
                 ("Q8. Snail, plant, both, water only — what is Ananya finding out?", "how plants and animals " + key("depend on each other") + " for the exchange of carbon dioxide and oxygen"))),
        tip("Q10 balance:", "photosynthesis takes in carbon dioxide and gives out oxygen, while respiration does the opposite — together they keep the gases in nature balanced.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Light and how it travels", "154 to 156",
        do("\U0001F4A1", "Answer about sources and the path of light."),
        answers((("What are luminous and non-luminous objects?", key("luminous") + " objects emit their own light (Sun, stars); " + key("non-luminous") + " objects do not (the Moon)"),
                 ("Why is the Moon non-luminous?", "it does not make its own light — it only " + key("reflects") + " the Sun's light"),
                 ("How does light travel?", "in a " + key("straight line") + " — you can see a candle through a straight pipe but not a bent one"),
                 ("How does light pass through materials?", "fully through " + key("transparent") + ", partly through " + key("translucent") + ", and not at all through " + key("opaque") + " materials"))),
        tip("Light from the Sun:", "sunlight takes about 8 minutes 20 seconds to reach the Earth.")))
    s.append(card(2, "Shadows", "157 to 159",
        do("\U0001F311", "Answer about how shadows form."),
        answers((("What is a shadow?", "the " + key("dark patch") + " formed when an " + key("opaque object") + " blocks light"),
                 ("What three things are needed for a shadow?", "a " + key("light source") + ", an " + key("opaque object") + ", and a " + key("screen")),
                 ("Does the colour of the object change the shadow's colour?", key("No") + " — changing the object's colour does not change the shadow's colour"),
                 ("What decides a shadow's size and sharpness?", "the " + key("position of the object") + " relative to the light source and the screen"))),
        tip("Lighter shadows:", "opaque objects make dark shadows, translucent objects make lighter ones, and some transparent objects make faint shadows.")))
    s.append(card(3, "Reflection, mirror images and pinhole", "159 to 164",
        do("\U0001FA9E", "Answer about mirrors and the pinhole camera."),
        answers((("What is reflection of light?", "the " + key("change in direction") + " of light when it falls on a shiny surface or mirror"),
                 ("Describe the image in a plane mirror.", "it is the " + key("same size") + ", " + key("erect") + ", " + key("cannot be caught on a screen") + ", and is " + key("laterally inverted")),
                 ("What is lateral inversion?", "the " + key("left-right reversal") + " in a mirror image — why AMBULANCE is written reversed on vehicles"),
                 ("What image does a pinhole camera form?", "an " + key("inverted (upside-down)") + " image of the object on its screen"))),
        tip("Useful devices:", "a periscope uses two mirrors to see over obstacles; a kaleidoscope uses three mirrors to make beautiful repeating patterns.")))
    s.append(card(4, "Let us enhance our learning", "165 to 167",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which are luminous: Mars, Moon, Pole Star, Sun, Venus, Mirror?", key("the Sun and the Pole Star") + " — the rest only reflect light"),
                 ("Q5. Ball nearer the torch vs nearer the wall — shadow size?", "nearer the " + key("torch") + " gives a " + key("larger") + " shadow; nearer the " + key("wall") + " gives a " + key("smaller") + " shadow"),
                 ("Q9. When is your shadow shortest during the day?", "around " + key("noon (12 PM)") + ", when the Sun is highest overhead"),
                 ("Q10. 'Plane mirror laterally inverts' (A); 'T and O look the same in a mirror' (B).", key("(i) Both statements are true")),
                 ("Q12. Why is a flying bird's shadow seen only when it is near the ground?", "far up, the shadow is too " + key("faint and spread out") + " to see; near the ground it becomes " + key("sharp and clear")))),
        tip("Q7 pinhole:", "the image of the tree in a pinhole camera is upside down (inverted). Q2 match: pinhole camera – inverted image; opaque – blocks light; transparent – light passes through; shadow – dark region behind the object.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Rotation of the Earth", "170 to 175",
        do("\U0001F30D", "Answer about day and night."),
        answers((("What is rotation?", "the spinning of the Earth on its own " + key("axis") + ", which it completes in about " + key("24 hours")),
                 ("In which direction does the Earth rotate?", "from " + key("West to East") + " (anti-clockwise seen from above the North Pole)"),
                 ("What does the Earth's rotation cause?", key("day and night") + ", and the apparent movement of the Sun, Moon and stars from east to west"),
                 ("Why does the Pole Star seem stationary?", "the Earth's axis points very close to it, so all other stars appear to " + key("move around the Pole Star")))),
        tip("Sun's apparent path:", "the Sun only appears to move across the sky — it is really the Earth turning under it, like a tree seen from a merry-go-round.")))
    s.append(card(2, "Revolution and seasons", "175 to 179",
        do("☀️", "Answer about the year and the seasons."),
        answers((("What is revolution?", "the motion of the Earth " + key("around the Sun") + ", completed in about " + key("365 days and 6 hours")),
                 ("What causes the seasons?", "the " + key("tilt of the Earth's axis") + " together with the " + key("spherical shape") + " of the Earth"),
                 ("Why is it summer in the Northern Hemisphere in June?", "it is " + key("tilted towards the Sun") + ", getting more intense sunlight for a longer time"),
                 ("What are the solstices and equinoxes?", "longest day ≈ " + key("21 June") + " (summer solstice), shortest ≈ " + key("22 December") + " (winter solstice); equal day and night around " + key("21 March and 23 September")))),
        tip("A common mistake:", "seasons are NOT caused by the Earth being nearer or farther from the Sun — in fact the Earth is closest to the Sun in January.")))
    s.append(card(3, "Eclipses", "179 to 183",
        do("\U0001F311", "Answer about solar and lunar eclipses."),
        answers((("What is a solar eclipse?", "when the " + key("Moon comes between the Sun and the Earth") + " and blocks the Sun's light from reaching us"),
                 ("What is a lunar eclipse?", "when the " + key("Earth comes between the Sun and the Moon") + ", and the Earth's shadow falls on the Moon"),
                 ("How can a small Moon cover the whole Sun?", "the Moon is much " + key("closer") + " to us, so its apparent size matches the Sun's"),
                 ("Which eclipse is safe to watch with the naked eye?", "a " + key("lunar") + " eclipse; " + key("never") + " look at a solar eclipse directly — it can cause blindness"))),
        tip("Safe viewing:", "watch a solar eclipse only at an organised event with proper filters, or project the Sun's image with a mirror onto a wall.")))
    s.append(card(4, "Let us enhance our learning", "184 to 186",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. In Fig. 12.17 (day-night line through both poles), hours of sunlight at the poles?", "about " + key("12 hours each") + " — both poles lie on the day-night boundary (an equinox position)"),
                 ("Q2. Fill in the blanks.", "stars rise in the " + key("East") + " and set in the " + key("West") + "; day and night are caused by the Earth's " + key("rotation") + "; a full cover is a " + key("total") + " solar eclipse"),
                 ("Q3(i). Lunar eclipse occurs when the Sun comes between Earth and Moon. (T/F)", key("False") + " — the Earth comes between the Sun and the Moon"),
                 ("Q3(vi). The Earth's revolution causes day and night. (T/F)", key("False") + " — its rotation causes day and night"),
                 ("Q7. Who viewed the solar eclipse carelessly?", key("Adithya") + ", who looked at the Sun directly with his eyes"),
                 ("Q10. Cricket in Australia in December — winter or summer clothes?", key("summer") + " clothes — the Southern Hemisphere has summer in December"))),
        tip("Q11 why lunar is seen widely:", "a lunar eclipse is visible from the whole night side of the Earth, but a total solar eclipse's small shadow covers only a tiny area. Q12: with no tilt, there would be no seasons.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Ever-Evolving World of Science.pdf",
         title="The Ever-Evolving World of Science",
         unit="Curiosity &middot; Thinking like a Scientist", build=ch1),
    dict(number=2, file="02 - Exploring Substances - Acidic, Basic, and Neutral.pdf",
         title="Exploring Substances: Acidic, Basic, and Neutral",
         unit="Curiosity &middot; Acids and Bases", build=ch2),
    dict(number=3, file="03 - Electricity - Circuits and their Components.pdf",
         title="Electricity: Circuits and their Components",
         unit="Curiosity &middot; Electric Circuits", build=ch3),
    dict(number=4, file="04 - The World of Metals and Non-metals.pdf",
         title="The World of Metals and Non-metals",
         unit="Curiosity &middot; Metals and Non-metals", build=ch4),
    dict(number=5, file="05 - Changes Around Us - Physical and Chemical.pdf",
         title="Changes Around Us: Physical and Chemical",
         unit="Curiosity &middot; Physical and Chemical Changes", build=ch5),
    dict(number=6, file="06 - Adolescence - A Stage of Growth and Change.pdf",
         title="Adolescence: A Stage of Growth and Change",
         unit="Curiosity &middot; Adolescence", build=ch6),
    dict(number=7, file="07 - Heat Transfer in Nature.pdf",
         title="Heat Transfer in Nature",
         unit="Curiosity &middot; Heat Transfer", build=ch7),
    dict(number=8, file="08 - Measurement of Time and Motion.pdf",
         title="Measurement of Time and Motion",
         unit="Curiosity &middot; Time and Motion", build=ch8),
    dict(number=9, file="09 - Life Processes in Animals.pdf",
         title="Life Processes in Animals",
         unit="Curiosity &middot; Life Processes (Animals)", build=ch9),
    dict(number=10, file="10 - Life Processes in Plants.pdf",
         title="Life Processes in Plants",
         unit="Curiosity &middot; Life Processes (Plants)", build=ch10),
    dict(number=11, file="11 - Light - Shadows and Reflections.pdf",
         title="Light: Shadows and Reflections",
         unit="Curiosity &middot; Light", build=ch11),
    dict(number=12, file="12 - Earth, Moon, and the Sun.pdf",
         title="Earth, Moon, and the Sun",
         unit="Curiosity &middot; Earth, Moon and Sun", build=ch12),
]
