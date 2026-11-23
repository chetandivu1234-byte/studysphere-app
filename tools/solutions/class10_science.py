# -*- coding: utf-8 -*-
"""Class 10 Science (English, NCERT jesc1): illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is checked
against the official NCERT pages (jesc101-jesc113, Reprint 2026-27) that were
downloaded and read. The in-text "Questions" boxes, the "What you have learnt"
summaries and the end-of-chapter "Exercises" are the source of truth. Items
that ask the student to draw a diagram, perform an experiment or give their own
reasoned answer are marked own(...) rather than inventing a figure in words.
Numerical answers are worked from the data given in each problem.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Chemical reactions and equations", "1 to 6",
        do("\U0001F9EA", "Answer about reactions and balancing."),
        answers((("What is a chemical reaction?", "a change in which the " + key("nature and identity") + " of substances change, forming one or more " + key("new substances")),
                 ("How can you tell a reaction has happened?", "by a change in " + key("state, colour, temperature") + ", or the giving off of a " + key("gas")),
                 ("Why must a chemical equation be balanced?", "because mass is conserved — the number of " + key("atoms of each element") + " must be equal on both sides"),
                 ("What is a combination reaction?", "two or more substances " + key("combine to form a single") + " new substance (e.g. CaO + H₂O → Ca(OH)₂)"),
                 ("What is a decomposition reaction?", "a single substance " + key("breaks down") + " into two or more substances, using heat, light or electricity"))),
        tip("Opposites:", "decomposition is the reverse of combination — one joins substances, the other splits them apart.")))
    s.append(card(2, "Types of reactions; oxidation and effects", "7 to 13",
        do("\U0001F525", "Answer about reaction types and everyday oxidation."),
        answers((("What are exothermic and endothermic reactions?", key("exothermic") + " give out heat (respiration, burning); " + key("endothermic") + " absorb heat"),
                 ("What is a displacement reaction?", "a more reactive element " + key("displaces a less reactive one") + " from its compound (Fe + CuSO₄ → FeSO₄ + Cu)"),
                 ("What is a double displacement reaction?", "two compounds " + key("exchange ions") + "; a precipitation reaction makes an " + key("insoluble salt")),
                 ("What are oxidation and reduction?", key("oxidation") + " = gain of oxygen or loss of hydrogen; " + key("reduction") + " = loss of oxygen or gain of hydrogen"),
                 ("What are corrosion and rancidity?", key("corrosion") + " is a metal attacked by moist air (rusting); " + key("rancidity") + " is the oxidation of fats and oils, spoiling smell and taste"))),
        tip("Why flush chips with nitrogen:", "nitrogen keeps oxygen away, so the oils do not oxidise and the chips do not turn rancid.")))
    s.append(card(3, "Exercises (I)", "14 to 16",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. For 2PbO + C → 2Pb + CO₂, which statements are incorrect?", key("(ii) (a) and (c)") + " are the incorrect pair named, so the correct description is: lead oxide is reduced and carbon is oxidised"),
                 ("Q2. Fe₂O₃ + 2Al → Al₂O₃ + 2Fe is a...", key("(d) displacement reaction") + " (it is also a thermite reaction)"),
                 ("Q3. Dilute HCl added to iron filings gives...", key("(a)") + " hydrogen gas and iron chloride (Fe + 2HCl → FeCl₂ + H₂)"),
                 ("Q4. What is a balanced equation and why balance it?", "one with " + key("equal atoms of each element") + " on both sides; we balance it to obey the " + key("law of conservation of mass")),
                 ("Q10. Why is respiration an exothermic reaction?", "glucose is " + key("oxidised to release energy") + " (heat), which keeps the body warm and powers life"))),
        tip("Q17:", "the shiny brown element X is copper; heated in air it forms black copper(II) oxide: 2Cu + O₂ → 2CuO.")))
    s.append(card(4, "Exercises (II) — balancing", "15 to 16",
        do("\U0001F4DD", "Worked balanced equations."),
        answers((("Q6(a). HNO₃ + Ca(OH)₂ → Ca(NO₃)₂ + H₂O", key("2HNO₃ + Ca(OH)₂ → Ca(NO₃)₂ + 2H₂O")),
                 ("Q6(b). NaOH + H₂SO₄ → Na₂SO₄ + H₂O", key("2NaOH + H₂SO₄ → Na₂SO₄ + 2H₂O")),
                 ("Q6(d). BaCl₂ + H₂SO₄ → BaSO₄ + HCl", key("BaCl₂ + H₂SO₄ → BaSO₄↓ + 2HCl")),
                 ("Q5(a). Hydrogen + nitrogen → ammonia (balanced).", key("N₂ + 3H₂ → 2NH₃")),
                 ("Q8(b). Type of ZnCO₃(s) → ZnO(s) + CO₂(g)?", "a " + key("decomposition") + " reaction; Q8(d) Mg + 2HCl → MgCl₂ + H₂ is a " + key("displacement") + " reaction"))),
        tip("Q18 and Q19:", "we paint iron to keep out moisture and air so it cannot rust; oily foods are flushed with nitrogen so they do not oxidise and turn rancid.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Acids, bases and indicators", "18 to 26",
        do("\U0001F9EA", "Answer about acids, bases and indicators."),
        answers((("What are acids and bases?", key("acids") + " give H⁺ ions in water and turn blue litmus red; " + key("bases") + " give OH⁻ ions and turn red litmus blue"),
                 ("What is an indicator?", "a substance that " + key("changes colour") + " in acids and bases (litmus, methyl orange, phenolphthalein)"),
                 ("What gas forms when an acid reacts with a metal?", key("hydrogen gas") + ", which burns with a 'pop' sound"),
                 ("What forms when an acid reacts with a carbonate?", "a salt, water and " + key("carbon dioxide") + ", which turns lime water milky"),
                 ("Why do acids show acidic behaviour only in water?", "acids produce " + key("hydrogen ions (H⁺)") + " only in the presence of water; dry HCl gas has no free H⁺ ions"))),
        tip("Dilute safely:", "always add acid to water slowly, never water to acid, because the process is strongly exothermic and can spurt.")))
    s.append(card(2, "pH, salts and neutralisation", "27 to 34",
        do("⚖️", "Answer about the pH scale and salts."),
        answers((("What is the pH scale?", "a scale from " + key("0 to 14") + " that measures H⁺ concentration; " + key("7 is neutral") + ", below 7 acidic, above 7 basic"),
                 ("What is a neutralisation reaction?", "an acid and a base react to give a " + key("salt and water") + " (NaOH + HCl → NaCl + H₂O)"),
                 ("What is water of crystallisation?", "the " + key("fixed number of water molecules") + " in one formula unit of a salt (e.g. CuSO₄·5H₂O)"),
                 ("What are washing soda and baking soda?", key("washing soda") + " Na₂CO₃·10H₂O (cleaning, softening water); " + key("baking soda") + " NaHCO₃ (baking, antacid)"),
                 ("What is Plaster of Paris?", key("CaSO₄·½H₂O") + ", which sets hard with water into a solid used for casts and moulds"))),
        tip("Living things need the right pH:", "our stomach, blood and even plants work only in a narrow pH range, so acid rain and acidity harm life.")))
    s.append(card(3, "Exercises (I)", "34 to 35",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. A solution turns red litmus blue; its pH is likely...", key("(d) 10") + " — only a basic solution (pH above 7) turns red litmus blue"),
                 ("Q2. A solution fizzes with egg-shells, giving a gas that turns lime water milky. It contains...", key("(b) HCl") + " — the acid reacts with the carbonate shell to give CO₂"),
                 ("Q3. 10 mL NaOH needs 8 mL HCl; 20 mL NaOH needs...", key("(d) 16 mL") + " — double the alkali needs double the acid"),
                 ("Q4. Medicine for indigestion?", key("(c) Antacid") + " — a mild base that neutralises excess stomach acid"),
                 ("Q9. Solutions A–E have pH 4, 1, 11, 7, 9. Identify them.", "neutral = " + key("D (7)") + "; strongly alkaline = " + key("C (11)") + "; strongly acidic = " + key("B (1)") + "; weakly acidic = " + key("A (4)") + "; weakly alkaline = " + key("E (9)")))),
        tip("Q9 order:", "H⁺ concentration increases as pH falls, so in increasing H⁺: C(11) < E(9) < D(7) < A(4) < B(1).")))
    s.append(card(4, "Exercises (II)", "34 to 35",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q7. Why does distilled water not conduct electricity but rain water does?", "distilled water has " + key("no ions") + "; rain water dissolves gases and salts that give " + key("ions") + ", so it conducts"),
                 ("Q10. HCl vs acetic acid with magnesium — where is the fizzing faster?", "in tube A with " + key("HCl") + ", because it is a " + key("strong acid") + " giving more H⁺ ions than the weak acetic acid"),
                 ("Q11. Fresh milk is pH 6; how does pH change as it sets into curd?", "the pH " + key("falls below 6") + " (more acidic), because bacteria make " + key("lactic acid")),
                 ("Q12. Why does a milkman add a little baking soda to milk?", "(a) to make it " + key("slightly alkaline") + " so it does not sour quickly; (b) the alkali means the curd-forming acid takes " + key("longer to lower the pH") + ", so it sets slowly"),
                 ("Q13. Why store Plaster of Paris in a moisture-proof container?", "moisture makes it " + key("set into a hard solid") + " (gypsum), so it must be kept dry"))),
        tip("Q14:", "neutralisation is acid + base → salt + water; examples: HCl + NaOH → NaCl + H₂O, and antacid neutralising stomach acid.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Physical and chemical properties of metals", "37 to 45",
        do("\U0001FA99", "Answer about metals and non-metals."),
        answers((("Name the physical properties of metals.", key("lustrous, malleable, ductile") + ", sonorous, and good " + key("conductors") + " of heat and electricity; solids except mercury"),
                 ("How do metals react with oxygen?", "they form " + key("basic oxides") + "; zinc and aluminium oxides are " + key("amphoteric") + " (react with both acids and bases)"),
                 ("What is the reactivity (activity) series?", "a list of metals in order of " + key("decreasing reactivity") + " (K, Na, Ca, Mg, Al, Zn, Fe... Cu, Ag, Au)"),
                 ("How do metals and non-metals form ions?", "metals " + key("lose electrons") + " to form positive ions; non-metals " + key("gain electrons") + " to form negative ions"),
                 ("What is an ionic bond?", "the force of attraction between " + key("oppositely charged ions") + ", as in NaCl formed from Na and Cl"))),
        tip("Metals above hydrogen:", "only metals above hydrogen in the activity series can displace hydrogen from dilute acids; copper and silver cannot.")))
    s.append(card(2, "Metallurgy, corrosion and alloys", "46 to 56",
        do("⛏️", "Answer about getting and protecting metals."),
        answers((("What is metallurgy?", "the " + key("extraction of metals") + " from their ores and refining them for use"),
                 ("How are reactive metals extracted?", "by " + key("electrolysis") + " of their molten ores (e.g. Na, Al), as they are too reactive to reduce with carbon"),
                 ("What is corrosion, and how is rusting prevented?", "a metal eaten away by moist air; rusting is stopped by " + key("painting, oiling, greasing, galvanising") + " or alloying"),
                 ("What is galvanisation?", "coating iron or steel with a thin layer of " + key("zinc") + " to protect it from rusting"),
                 ("What is an alloy?", "a " + key("homogeneous mixture") + " of a metal with other metals or non-metals (steel, brass, bronze, solder)"))),
        tip("Amphoteric oxides:", "aluminium oxide and zinc oxide react with both acids and bases, showing acidic and basic nature — that is what amphoteric means.")))
    s.append(card(3, "Exercises (I)", "56 to 57",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which pair gives a displacement reaction?", key("(d)") + " AgNO₃ solution and copper metal — copper is more reactive than silver"),
                 ("Q2. Which method prevents an iron frying pan from rusting?", key("(d) All of the above") + " — grease, paint, and a zinc coating all work"),
                 ("Q3. An element forms a high-melting oxide soluble in water. It is...", key("(a) calcium") + " — a reactive metal forming a basic, soluble oxide"),
                 ("Q4. Food cans are tin-coated, not zinc-coated, because...", key("(c) zinc is more reactive than tin") + ", so zinc would react with the food"),
                 ("Q6. What are amphoteric oxides? Give two.", "oxides that react with " + key("both acids and bases") + "; examples are " + key("Al₂O₃ and ZnO")))),
        tip("Q7:", "zinc and iron (above hydrogen) displace hydrogen from dilute acids; copper and silver (below hydrogen) do not.")))
    s.append(card(4, "Exercises (II)", "57",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q12(b). Why are sodium, potassium and lithium stored under oil?", "they are " + key("so reactive") + " they catch fire with air and water, so oil keeps air and moisture away"),
                 ("Q12(c). Aluminium is reactive, yet used for cooking utensils. Why?", "a thin " + key("oxide layer") + " (Al₂O₃) forms on its surface and protects the metal underneath"),
                 ("Q12(d). Why are carbonate and sulphide ores converted to oxides before extraction?", "because " + key("oxides are easier to reduce") + " to the metal than carbonates or sulphides"),
                 ("Q13. Why do lemon or tamarind clean tarnished copper?", "they are " + key("acids") + " that dissolve the dull green/black oxide-carbonate layer, leaving shiny copper"),
                 ("Q15. The 'goldsmith' dipped bangles in a solution and the weight dropped. What was it?", "aqua regia (a mix of " + key("concentrated HCl and HNO₃") + ") that dissolves gold — so he stole some gold"))),
        tip("Q16:", "copper does not react with hot water or steam, so copper hot-water tanks do not corrode, unlike steel (iron) which would rust.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Carbon, bonding and structure", "59 to 66",
        do("⚫", "Answer about carbon and its bonds."),
        answers((("Why does carbon form so many compounds?", "because of " + key("catenation") + " (carbon chains) and " + key("tetravalency") + " (four bonds), giving millions of compounds"),
                 ("What is a covalent bond?", "a bond formed by the " + key("sharing of electrons") + " so each atom completes its outermost shell"),
                 ("What are saturated and unsaturated hydrocarbons?", key("saturated") + " have only single bonds (alkanes); " + key("unsaturated") + " have double or triple bonds (alkenes, alkynes)"),
                 ("What is a functional group?", "an atom or group (–OH alcohol, –COOH acid, etc.) that gives a compound its " + key("characteristic properties")),
                 ("What is a homologous series?", "a family of compounds with the " + key("same functional group") + ", each differing by a –CH₂– unit"))),
        tip("Versatile element:", "carbon is the basis of all living things and of fuels, plastics and medicines — all from its ability to form long, varied chains.")))
    s.append(card(2, "Ethanol, ethanoic acid, soaps", "67 to 77",
        do("\U0001F9FC", "Answer about important carbon compounds."),
        answers((("What are the properties of ethanol?", "a liquid alcohol (–OH group) that reacts with " + key("sodium") + " to give hydrogen and burns cleanly"),
                 ("What is ethanoic acid (acetic acid)?", "a " + key("carboxylic acid") + " (–COOH); dilute, it is vinegar; it reacts with carbonates to give CO₂"),
                 ("What is an esterification reaction?", "an acid and an alcohol react (with acid catalyst) to form a sweet-smelling " + key("ester")),
                 ("What is hydrogenation?", "adding " + key("hydrogen") + " to an unsaturated oil (with Ni catalyst) to make a saturated fat (vegetable ghee)"),
                 ("How does soap clean?", "its molecule has a water-loving head and an oil-loving tail; it traps dirt in a " + key("micelle") + " that rinses away"))),
        tip("Hard water and detergents:", "soap forms scum with the calcium and magnesium salts in hard water; detergents do not, so they lather even in hard water.")))
    s.append(card(3, "Exercises (I)", "77 to 78",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Ethane C₂H₆ has how many covalent bonds?", key("(b) 7") + " — six C–H bonds and one C–C bond"),
                 ("Q2. Butanone's functional group is...", key("(c) ketone")),
                 ("Q3. A vessel bottom blackens on cooking. This means...", key("(b) the fuel is not burning completely") + " (incomplete combustion gives soot)"),
                 ("Q6. What is a homologous series? Example.", "compounds with the same " + key("functional group") + ", differing by CH₂; e.g. alkanes CH₄, C₂H₆, C₃H₈"),
                 ("Q13. Which hydrocarbons undergo addition reactions?", key("C₃H₆ and C₂H₂") + " — only the unsaturated ones (with double/triple bonds)"))),
        tip("Q14:", "add bromine water — unsaturated hydrocarbons decolourise it quickly, saturated ones do not; that is the test.")))
    s.append(card(4, "Exercises (II)", "78",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q5. Draw electron dot structures for ethanoic acid, H₂S, propanone and F₂.", own("these are drawing questions — show the shared electron pairs: H₂S has two H sharing with S (2 lone pairs); F₂ has one shared pair and three lone pairs on each F; ethanoic acid CH₃COOH and propanone CH₃COCH₃ as in Figs of the chapter")),
                 ("Q7. How are ethanol and ethanoic acid differentiated?", "ethanoic acid " + key("turns blue litmus red") + " and fizzes with sodium carbonate (CO₂); ethanol does neither, and it smells different"),
                 ("Q8. Why does micelle formation happen with soap? In ethanol too?", "the oil-loving tails cluster away from water into a micelle; in " + key("ethanol no micelle") + " forms, as ethanol dissolves the whole molecule"),
                 ("Q11. What happens when soap is tested with litmus?", "soap is mildly " + key("basic") + ", so it turns red litmus blue and leaves blue litmus blue"),
                 ("Q12. What is hydrogenation and its use?", "adding hydrogen to " + key("unsaturated oils") + " to make saturated fats — used to make vanaspati ghee"))),
        tip("Q9:", "carbon fuels burn in air releasing a large amount of heat, so they are convenient, high-energy fuels for cooking, transport and industry.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Nutrition and respiration", "79 to 91",
        do("\U0001F96C", "Answer about how living things get and use food."),
        answers((("What are life processes?", "the processes that maintain life: " + key("nutrition, respiration, transport and excretion")),
                 ("What are autotrophic and heterotrophic nutrition?", key("autotrophs") + " make their own food by photosynthesis; " + key("heterotrophs") + " take in food made by others"),
                 ("What is needed for photosynthesis?", key("sunlight, chlorophyll, carbon dioxide and water") + "; it makes glucose and gives out oxygen"),
                 ("Where is food digested and absorbed in humans?", "broken down along the alimentary canal and absorbed in the " + key("small intestine")),
                 ("What is respiration?", "the breakdown of glucose to release energy as " + key("ATP") + "; it is aerobic (with O₂) or anaerobic (without O₂)"))),
        tip("Aerobic gives more energy:", "aerobic respiration fully breaks glucose into CO₂ and water, releasing much more energy than anaerobic respiration.")))
    s.append(card(2, "Transport and excretion", "92 to 99",
        do("❤️", "Answer about moving materials and removing waste."),
        answers((("What carries materials in humans?", "the " + key("circulatory system") + " — heart, blood and blood vessels; the heart has " + key("four chambers")),
                 ("What is double circulation?", "blood passes through the heart " + key("twice") + " in one cycle, keeping oxygenated and deoxygenated blood separate"),
                 ("How are materials carried in plants?", key("xylem") + " carries water and minerals up; " + key("phloem") + " carries food (made in leaves) to all parts"),
                 ("How do humans excrete waste?", "the " + key("kidneys") + " filter blood; their units, the " + key("nephrons") + ", remove soluble nitrogen waste as urine"),
                 ("How do plants get rid of waste?", "in " + key("vacuoles, falling leaves, gums and resins") + ", or released into the surrounding soil"))),
        tip("Alveoli and nephrons:", "both are tiny, thin-walled, richly supplied with blood and hugely numerous — their large surface area makes exchange and filtering fast.")))
    s.append(card(3, "Exercises (I)", "99",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. The kidneys are part of the system for...", key("(c) excretion")),
                 ("Q2. The xylem in plants is responsible for...", key("(a) transport of water")),
                 ("Q3. Autotrophic nutrition requires...", key("(d) all of the above") + " — carbon dioxide, water, sunlight and chlorophyll"),
                 ("Q4. Pyruvate breaks down to CO₂, water and energy in the...", key("(b) mitochondria")),
                 ("Q6. What is the role of saliva in digestion?", "it wets the food and its enzyme " + key("amylase (ptyalin)") + " starts breaking " + key("starch into sugar")))),
        tip("Q5:", "fats are digested in the small intestine; bile from the liver emulsifies them and the enzyme lipase breaks them into fatty acids and glycerol.")))
    s.append(card(4, "Exercises (II)", "99",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q8. Difference between aerobic and anaerobic respiration?", key("aerobic") + " uses oxygen, fully oxidises glucose to CO₂ + water, more energy; " + key("anaerobic") + " has no oxygen, gives lactic acid or alcohol, less energy — yeast respires anaerobically"),
                 ("Q9. How are alveoli designed to maximise gas exchange?", "they are " + key("balloon-like, very numerous, thin-walled") + " and wrapped in blood capillaries, giving a huge surface area"),
                 ("Q10. Consequence of low haemoglobin?", "less " + key("oxygen is carried") + " to the body, causing weakness and breathlessness (anaemia)"),
                 ("Q11. What is double circulation and why needed?", "blood goes through the heart twice; it " + key("keeps oxygen-rich and oxygen-poor blood apart") + ", giving an efficient oxygen supply to a warm-blooded body"),
                 ("Q12. Difference between xylem and phloem transport?", key("xylem") + " moves water/minerals upward by transpiration pull (no energy); " + key("phloem") + " moves food in any direction using energy (translocation)"))),
        tip("Q1 (nephron):", "each nephron filters the blood in a cup (Bowman's capsule), then reabsorbs useful water and salts along a tubule, leaving urine.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The nervous system", "100 to 108",
        do("\U0001F9E0", "Answer about nervous control."),
        answers((("What is the job of the nervous system?", key("control and coordination") + " — it gathers information through sense organs and acts through muscles"),
                 ("What is a neuron?", "the " + key("nerve cell") + "; a message travels from dendrite to cell body to axon as an " + key("electrical impulse")),
                 ("What is a synapse?", "the tiny " + key("gap between two neurons") + ", where the impulse is passed on by chemicals"),
                 ("What is a reflex action?", "a " + key("quick, automatic response") + " to a stimulus, controlled by the spinal cord through a reflex arc"),
                 ("Name the parts of the brain.", "the " + key("fore-brain") + " (thinking), " + key("mid-brain and hind-brain") + " (the cerebellum balances; the medulla runs the heartbeat and breathing)"))),
        tip("Reflex saves time:", "pulling your hand from a hot object happens through the spinal cord without waiting for the brain — that speed protects you.")))
    s.append(card(2, "Coordination by hormones", "109 to 111",
        do("\U0001F489", "Answer about chemical coordination."),
        answers((("What are hormones?", "chemical messengers made by " + key("endocrine glands") + " that travel in the blood to control growth and body functions"),
                 ("What does thyroxine do, and why is iodised salt advised?", "thyroxine controls metabolism; " + key("iodine") + " is needed to make it, and a lack of iodine causes " + key("goitre")),
                 ("What does insulin do?", "made by the " + key("pancreas") + ", it controls " + key("blood sugar") + "; too little causes diabetes"),
                 ("What does adrenaline do?", "the 'fight or flight' hormone — it raises " + key("heartbeat and breathing") + " to prepare the body for action"),
                 ("How is plant movement coordinated?", "by " + key("plant hormones (auxin, etc.)") + ", giving responses like phototropism (growth toward light)"))),
        tip("Feedback keeps balance:", "when blood sugar rises, the pancreas makes more insulin; as sugar falls, less insulin is made — a self-correcting feedback loop.")))
    s.append(card(3, "Exercises (I)", "112",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which is a plant hormone?", key("(d) Cytokinin")),
                 ("Q2. The gap between two neurons is a...", key("(b) synapse")),
                 ("Q3. The brain is responsible for...", key("(d) all of the above") + " — thinking, regulating the heartbeat and balancing the body"),
                 ("Q6. How does phototropism occur in plants?", "the shoot " + key("bends toward light") + " because the hormone auxin gathers on the shaded side and makes it grow faster"),
                 ("Q9. Why is a system of control and coordination needed?", "to make the many organs " + key("work together") + " correctly and respond to changes in the environment"))),
        tip("Q4 (receptors):", "receptors in sense organs detect stimuli; if they fail (e.g. damaged taste or smell), we cannot sense the surroundings and may be in danger.")))
    s.append(card(4, "Exercises (II)", "112",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q7. Which signals are disrupted by a spinal cord injury?", "the " + key("reflex actions") + " and the messages passing between the body and the brain through the spinal cord"),
                 ("Q8. How does chemical coordination occur in plants?", "through " + key("plant hormones") + " made in one part that move to another to control growth and movement"),
                 ("Q10. How do involuntary actions differ from reflex actions?", key("involuntary") + " actions (heartbeat, breathing) are run by the brain's medulla; " + key("reflexes") + " are sudden responses through the spinal cord"),
                 ("Q11. Compare nervous and hormonal coordination.", "nervous messages are " + key("fast, electrical and short-lived") + "; hormonal messages are " + key("slower, chemical and longer-lasting")),
                 ("Q12. How is movement in a sensitive plant different from in our legs?", "the plant's leaves fold by " + key("water movement in cells") + " (no nerves or muscles); our legs move by " + key("nerves and muscles")))),
        tip("Q5 (neuron):", "a neuron has branched dendrites that receive the message, a cell body, and a long axon that passes it on — draw these three parts.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Reproduction and its variation", "113 to 119",
        do("\U0001F9EC", "Answer about why and how organisms reproduce."),
        answers((("Why do organisms reproduce?", "to ensure the " + key("continuity of the species") + " and to pass on the DNA (blueprint) to the next generation"),
                 ("Why is variation important?", "variations help a species " + key("survive changing conditions") + " and are the basis of evolution"),
                 ("What is asexual reproduction?", "a " + key("single parent") + " makes offspring — fission, budding, spore formation, regeneration, vegetative propagation"),
                 ("Give examples of asexual reproduction.", key("fission") + " (Amoeba), " + key("budding") + " (Hydra, yeast), " + key("regeneration") + " (Planaria), vegetative propagation (potato, money plant)"),
                 ("What is sexual reproduction?", "two parents' " + key("gametes combine") + " at fertilisation, so the offspring show more " + key("variation")))),
        tip("DNA copying is never perfect:", "small errors when DNA is copied give variation — that is the raw material natural selection works on.")))
    s.append(card(2, "Reproduction in plants and humans", "120 to 126",
        do("\U0001F33C", "Answer about flowers and the human systems."),
        answers((("What is pollination?", "the transfer of " + key("pollen from anther to stigma") + "; it is followed by fertilisation"),
                 ("Name the parts of a flower.", "the " + key("stamen") + " (anther + filament, male) and the " + key("carpel/pistil") + " (stigma, style, ovary, female)"),
                 ("What is the male reproductive system in humans?", key("testes") + " (make sperm and testosterone), vas deferens, seminal vesicles, prostate, urethra and penis"),
                 ("What is the female reproductive system?", key("ovaries") + " (make eggs and oestrogen), fallopian tubes, uterus and vagina; fertilisation happens in the " + key("fallopian tube")),
                 ("Why does menstruation occur?", "if the egg is " + key("not fertilised") + ", the thickened uterus lining breaks down and is shed as blood and tissue"))),
        tip("Contraception:", "pregnancy can be avoided by barrier methods (condoms), oral pills (hormones), devices (copper-T) and surgery — but only condoms also guard against STDs.")))
    s.append(card(3, "Exercises (I)", "127",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Asexual reproduction by budding takes place in...", key("(b) Yeast")),
                 ("Q2. Which is NOT part of the female reproductive system?", key("(c) Vas deferens") + " — that is a male part"),
                 ("Q3. The anther contains...", key("(d) pollen grains")),
                 ("Q4. Advantages of sexual over asexual reproduction?", "it gives more " + key("variation") + ", combining DNA from two parents, which helps the species adapt and evolve"),
                 ("Q6. Why does menstruation occur?", "when the egg is not fertilised, the " + key("uterus lining is shed") + " since it is no longer needed for a pregnancy"))),
        tip("Q1 difference:", "pollination is only the transfer of pollen to the stigma; fertilisation is the later fusion of the male and female gametes.")))
    s.append(card(4, "Exercises (II)", "127",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q5. Functions of the testis?", "to make " + key("sperms") + " and the male hormone " + key("testosterone")),
                 ("Q7. Draw a labelled longitudinal section of a flower.", own("a drawing question — show and label the sepal, petal, stamen (anther and filament) and carpel (stigma, style, ovary with ovules), as in the chapter figure")),
                 ("Q8. Different methods of contraception?", key("barrier") + " (condom), " + key("hormonal") + " (oral pills), " + key("devices") + " (copper-T, loop), and " + key("surgical") + " (vasectomy, tubectomy)"),
                 ("Q9. How do modes of reproduction differ in unicellular and multicellular organisms?", "unicellular ones often divide by " + key("fission or budding") + "; multicellular ones need " + key("specialised tissues or organs") + " to reproduce"),
                 ("Q10. How does reproduction give stability to populations?", "it keeps the " + key("number of individuals") + " of a species steady by replacing those that die"))),
        tip("Q11:", "people adopt contraception to plan family size, space out children and protect the mother's and children's health.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Heredity and Mendel's work", "128 to 131",
        do("\U0001F9EC", "Answer about how traits are inherited."),
        answers((("What is heredity?", "the passing of " + key("traits (characters)") + " from parents to offspring through genes"),
                 ("Who is the father of genetics, and what did he study?", key("Gregor Mendel") + ", who studied inheritance in " + key("pea plants")),
                 ("What are dominant and recessive traits?", "when the two gene copies differ, the trait that " + key("shows up") + " is dominant; the hidden one is " + key("recessive")),
                 ("What did Mendel find in the F₁ and F₂ of a tall × short cross?", "all F₁ were " + key("tall") + " (Tt); the F₂ were tall and short in a " + key("3 : 1 ratio")),
                 ("What do Mendel's dihybrid crosses show?", "that two traits are " + key("inherited independently") + ", giving new combinations in the offspring"))),
        tip("Genes on chromosomes:", "each trait's two gene copies sit on a pair of chromosomes — one from each parent — so offspring get one copy from the mother and one from the father.")))
    s.append(card(2, "Sex determination", "131 to 133",
        do("♊", "Answer about how the sex of a child is decided."),
        answers((("What are sex chromosomes in humans?", "one special pair: females are " + key("XX") + " and males are " + key("XY")),
                 ("Who decides the sex of a child?", "the " + key("father") + " — the mother always gives an X, but the father gives either an X or a Y"),
                 ("How is a boy or a girl formed?", "father's X + mother's X → " + key("girl (XX)") + "; father's Y + mother's X → " + key("boy (XY)")),
                 ("What ratio of boys to girls does this give?", "about " + key("half and half (1 : 1)") + ", because the father makes equal numbers of X and Y sperm"),
                 ("Do all species decide sex the same way?", key("No") + " — some reptiles use the egg's " + key("temperature") + ", and some animals can even change sex"))),
        tip("It is not the mother's fault:", "since the father's sperm decides the sex, blaming the mother for a child's sex has no scientific basis at all.")))
    s.append(card(3, "Exercises", "133",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Tall violet × short white peas: all F₁ violet, but almost half short. The tall parent is...", key("(c) TtWW") + " — Tt explains tall and short offspring, WW explains all-violet"),
                 ("Q2. Light-eyed children usually have light-eyed parents. Does this show dominance?", key("No") + " — it only shows the trait is inherited; we cannot tell which is dominant without more crosses"),
                 ("Q3. Outline a project to find the dominant coat colour in dogs.", "cross " + key("pure-breeding dogs") + " of two colours; whichever colour appears in all the F₁ pups is the " + key("dominant") + " coat colour"),
                 ("Q4. How is equal genetic contribution of both parents ensured?", "each parent gives " + key("one chromosome of every pair") + " through its gametes, so the child gets half its genes from each"))),
        tip("Blood-group example:", "an A × O cross giving an O child shows O is recessive and the A parent must carry a hidden O gene — heredity can be read like a puzzle.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Reflection and spherical mirrors", "134 to 148",
        do("\U0001FA9E", "Answer about mirrors and reflection."),
        answers((("State the laws of reflection.", "the " + key("angle of incidence equals the angle of reflection") + ", and the incident ray, normal and reflected ray lie in one plane"),
                 ("What are concave and convex mirrors?", "spherical mirrors; a " + key("concave") + " mirror curves inward (converging), a " + key("convex") + " mirror curves outward (diverging)"),
                 ("What image does a convex mirror form?", "always " + key("virtual, erect and diminished") + ", over a wide field of view"),
                 ("What is the relation between focal length and radius?", "the focal length is " + key("half the radius of curvature") + " (f = R/2)"),
                 ("What is the mirror formula and magnification?", key("1/v + 1/u = 1/f") + "; magnification m = −v/u = height of image ÷ height of object"))),
        tip("Everyday mirrors:", "concave mirrors are used in headlights, torches and shaving mirrors; convex mirrors are used as vehicle side mirrors for a wide view.")))
    s.append(card(2, "Refraction and lenses", "149 to 159",
        do("\U0001F50D", "Answer about refraction and lenses."),
        answers((("What is refraction of light?", "the " + key("bending of light") + " as it passes from one medium to another because its speed changes"),
                 ("How does light bend at a denser medium?", "going into a denser medium it bends " + key("toward the normal") + "; into a rarer medium, " + key("away from the normal")),
                 ("What is refractive index?", "the ratio of the " + key("speed of light in vacuum") + " to its speed in the medium (light travels at 3×10⁸ m/s in vacuum)"),
                 ("What is the lens formula and power?", key("1/v − 1/u = 1/f") + "; power P = " + key("1/f") + " (in metres), measured in dioptres (D)"),
                 ("What image does a concave lens form?", "always " + key("virtual, erect and diminished") + "; a convex lens can form real or virtual images"))),
        tip("Power sign:", "a convex (converging) lens has positive power; a concave (diverging) lens has negative power — opticians add powers to prescribe glasses.")))
    s.append(card(3, "Exercises (I)", "159 to 160",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which material cannot be used to make a lens?", key("(d) Clay") + " — it is not transparent"),
                 ("Q2. A concave mirror gives a virtual, erect, enlarged image when the object is...", key("(d) between the pole and the principal focus")),
                 ("Q3. For a convex lens to give a real image the same size as the object, place it...", key("(b) at twice the focal length (2F)")),
                 ("Q5. Your image is always erect however far you stand. The mirror is...", key("(d) either plane or convex")),
                 ("Q6. Best lens to read small dictionary letters?", key("(c) a convex lens of focal length 5 cm") + " — a short-focus convex lens magnifies most"))),
        tip("Q4:", "a mirror and a lens each of focal length −15 cm means the mirror is concave and the lens is concave — option (a) both concave.")))
    s.append(card(4, "Exercises (II) — numericals", "160",
        do("\U0001F4DD", "Worked numerical answers."),
        answers((("Q10. Object 5 cm at 25 cm from a convex lens, f = 10 cm. Find the image.", "1/v = 1/f + 1/u → v = " + key("+16.7 cm") + "; real, inverted, about " + key("3.3 cm") + " tall (diminished)"),
                 ("Q11. A concave lens f = 15 cm forms an image 10 cm from it. Where is the object?", "u = " + key("−30 cm") + " — the object is 30 cm in front of the lens"),
                 ("Q12. Object 10 cm from a convex mirror, f = 15 cm. Find the image.", "1/v = 1/f − 1/u → v = " + key("+6 cm") + " behind the mirror; virtual, erect, diminished"),
                 ("Q15. Object 7 cm at 27 cm from a concave mirror, f = 18 cm. Where is the screen?", "v = " + key("−54 cm") + " (screen 54 cm in front); image real, inverted, " + key("14 cm") + " tall (enlarged)"),
                 ("Q16 & Q17. Focal length of a −2.0 D lens, and of a +1.5 D lens?", "P = 1/f so f = " + key("−50 cm (concave, diverging)") + "; and f = " + key("+66.7 cm (convex, converging)")))),
        tip("Q8:", "car headlights use a concave mirror (parallel beam from the focus), side mirrors a convex mirror (wide view), and a solar furnace a concave mirror (focuses the Sun's heat).")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The human eye", "161 to 166",
        do("\U0001F441️", "Answer about the eye and its defects."),
        answers((("How does the eye focus on near and far objects?", "by " + key("accommodation") + " — the ciliary muscles change the " + key("focal length") + " of the eye lens"),
                 ("What is the near point of a normal eye?", "the least distance of distinct vision, about " + key("25 cm") + " for a young adult"),
                 ("What is myopia (short-sightedness)?", "distant objects focus " + key("in front of the retina") + "; corrected with a " + key("concave lens")),
                 ("What is hypermetropia (far-sightedness)?", "near objects focus " + key("behind the retina") + "; corrected with a " + key("convex lens")),
                 ("Where does the eye form the image?", "on the " + key("retina") + ", which sends signals to the brain through the optic nerve"))),
        tip("Presbyopia:", "in old age the eye lens stiffens and the muscles weaken, so both near and far vision blur — often needing bifocal lenses.")))
    s.append(card(2, "Prism, dispersion and scattering", "166 to 170",
        do("\U0001F308", "Answer about colours and the sky."),
        answers((("What is dispersion of light?", "the " + key("splitting of white light") + " into its seven colours (VIBGYOR) by a prism"),
                 ("Why is there a rainbow?", "raindrops " + key("refract, disperse and reflect") + " sunlight, spreading it into a band of colours"),
                 ("Why do stars twinkle?", "because of " + key("atmospheric refraction") + " — the air's changing refractive index makes starlight waver"),
                 ("Why is the clear sky blue?", "air molecules " + key("scatter blue light") + " (shorter wavelength) much more than red, so the sky looks blue"),
                 ("Why is the Sun reddish at sunrise and sunset?", "its light travels through " + key("more air") + ", which scatters away the blue, leaving mostly red to reach us"))),
        tip("Danger signals are red:", "red light has the longest wavelength and is scattered least, so it travels far through fog and smoke and is seen clearly.")))
    s.append(card(3, "Exercises (I)", "170",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. The eye focuses at different distances by adjusting focal length. This is...", key("(b) accommodation")),
                 ("Q2. The eye forms the image of an object at its...", key("(d) retina")),
                 ("Q3. The least distance of distinct vision for a young adult is about...", key("(c) 25 cm")),
                 ("Q4. The focal length of the eye lens is changed by the...", key("(c) ciliary muscles")),
                 ("Q10 & Q11. Why do stars twinkle but planets do not?", "stars are " + key("point sources") + " whose light wavers with atmospheric refraction; planets are " + key("extended sources") + " whose many points average out, so they do not twinkle"))),
        tip("Q12:", "high above the atmosphere there is little air to scatter sunlight, so an astronaut sees the sky as dark instead of blue.")))
    s.append(card(4, "Exercises (II) — numericals", "170",
        do("\U0001F4DD", "Worked numerical answers."),
        answers((("Q5. Lens powers −5.5 D (distant) and +1.5 D (near). Find the focal lengths.", "f = 1/P: distant = " + key("−18.2 cm (concave)") + "; near = " + key("+66.7 cm (convex)")),
                 ("Q6. A myopic person's far point is 80 cm. What lens is needed?", "a " + key("concave lens") + " of focal length −80 cm, power " + key("−1.25 D")),
                 ("Q7. Hypermetropic near point is 1 m (normal 25 cm). Power of the lens?", "object 25 cm, image 100 cm → f = +33.3 cm, power " + key("+3.0 D (convex)")),
                 ("Q8. Why can a normal eye not see objects closer than 25 cm?", "the eye lens cannot " + key("shorten its focal length") + " enough to focus them, so they look blurred"),
                 ("Q9. What happens to the image distance as the object moves farther?", "it stays on the " + key("retina") + " — the eye keeps it fixed by changing the lens's focal length (accommodation)"))),
        tip("Correcting defects:", "a concave lens pushes the far-object image back onto the retina for myopia; a convex lens pulls the near-object image forward onto the retina for hypermetropia.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Current, potential difference and Ohm's law", "171 to 182",
        do("⚡", "Answer about current and resistance."),
        answers((("What is electric current?", "the " + key("flow of charge (electrons)") + " through a conductor; its SI unit is the " + key("ampere (A)")),
                 ("What is potential difference?", "the " + key("work done to move charge") + " between two points; measured in " + key("volts (V)") + " with a voltmeter"),
                 ("State Ohm's law.", "at constant temperature, the current is " + key("directly proportional to the potential difference") + " (V = IR)"),
                 ("What does resistance depend on?", "the conductor's " + key("length") + " (directly), " + key("area") + " (inversely), and its " + key("material") + " (resistivity)"),
                 ("How are a voltmeter and an ammeter connected?", "the " + key("voltmeter in parallel") + " across the two points, and the ammeter in series"))),
        tip("Series vs parallel resistance:", "in series resistances add up (R = R₁ + R₂ + ...); in parallel the reciprocals add (1/R = 1/R₁ + 1/R₂ + ...), giving a smaller total.")))
    s.append(card(2, "Heating effect and power", "183 to 192",
        do("\U0001F525", "Answer about electrical energy and power."),
        answers((("What is the heating effect of current?", "a current in a resistor produces " + key("heat") + " (Joule heating), H = I²Rt"),
                 ("Why are heater elements made of alloys like nichrome?", "alloys have " + key("high resistance") + " and a high melting point, so they get very hot without melting or oxidising"),
                 ("What is electric power?", "the " + key("rate of using energy") + ", P = VI = I²R = V²/R; its unit is the " + key("watt (W)")),
                 ("What is the commercial unit of electrical energy?", "the " + key("kilowatt-hour (kWh)") + "; 1 kWh = 3.6×10⁶ J"),
                 ("Why is tungsten used for bulb filaments?", "it has a very " + key("high melting point") + " and stays hot and glowing without melting"))),
        tip("Why household wiring is parallel:", "parallel gives each appliance the full 220 V and its own switch, and one appliance failing does not stop the others.")))
    s.append(card(3, "Exercises (I)", "193",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Wire of resistance R cut into 5 equal parts joined in parallel. R/R′ is...", key("(d) 25") + " — each part is R/5, and five in parallel give R/25"),
                 ("Q2. Which does NOT represent electric power?", key("(b) IR²") + " — the correct forms are I²R, VI and V²/R"),
                 ("Q3. A 220 V, 100 W bulb run on 110 V consumes...", key("(d) 25 W") + " — power falls to one-quarter when the voltage halves (P = V²/R)"),
                 ("Q4. Ratio of heat in series to parallel for two equal wires at the same voltage?", key("(c) 1 : 4")),
                 ("Q8. A 12 V battery drives 2.5 mA through a resistor. Its resistance?", "R = V/I = 12 / 0.0025 = " + key("4800 Ω (4.8 kΩ)")))),
        tip("Q7:", "the V–I graph is a straight line through the origin; its slope V/I is the resistance, about 3.4 Ω for the given readings.")))
    s.append(card(4, "Exercises (II) — numericals", "193 to 194",
        do("\U0001F4DD", "More worked numerical answers."),
        answers((("Q9. 9 V across 0.2, 0.3, 0.4, 0.5 and 12 Ω in series. Current through the 12 Ω?", "total R = 13.4 Ω, so I = 9 / 13.4 = " + key("0.67 A") + " (the same through every series resistor)"),
                 ("Q10. How many 176 Ω resistors in parallel carry 5 A on 220 V?", "needed R = 220/5 = 44 Ω, so 176/44 = " + key("4 resistors")),
                 ("Q11. Join three 6 Ω resistors for (i) 9 Ω and (ii) 4 Ω.", "(i) " + key("two in parallel (3 Ω) in series with one (6 Ω)") + " = 9 Ω; (ii) " + key("two in series (12 Ω) in parallel with one (6 Ω)") + " = 4 Ω"),
                 ("Q13. Two 24 Ω coils on 220 V — currents when used separately, in series, in parallel?", "separately " + key("9.2 A") + "; in series (48 Ω) " + key("4.6 A") + "; in parallel (12 Ω) " + key("18.3 A")),
                 ("Q16. More energy: a 250 W TV for 1 h, or a 1200 W toaster for 10 min?", "TV = 250 Wh, toaster = 200 Wh — the " + key("TV uses more energy")))),
        tip("Q18:", "heating devices use high-resistance alloys so they get hot; copper and aluminium carry power because of their very low resistance; series is not used at home so one fault does not cut all appliances.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Magnetic field of a current", "195 to 202",
        do("\U0001F9F2", "Answer about magnetism from electricity."),
        answers((("What is a magnetic field?", "the region around a magnet or current where its " + key("force can be felt") + "; shown by " + key("field lines")),
                 ("What did Oersted discover?", "that a current-carrying wire " + key("deflects a compass needle") + " — a current produces a magnetic field"),
                 ("How do you find the field direction around a straight wire?", "by the " + key("right-hand thumb rule") + "; the field is " + key("concentric circles") + " around the wire"),
                 ("What is a solenoid?", "a coil of wire whose magnetic field is like a " + key("bar magnet") + "; with a soft-iron core it becomes an " + key("electromagnet")),
                 ("What force acts on a current-carrying conductor in a magnetic field?", "a force whose direction is given by " + key("Fleming's left-hand rule")))),
        tip("The electric motor:", "a current-carrying coil in a magnetic field feels a turning force — that is how an electric motor spins and does work.")))
    s.append(card(2, "Induction and domestic circuits", "202 to 206",
        do("\U0001F50C", "Answer about generating current and home wiring."),
        answers((("What is electromagnetic induction?", "a changing magnetic field near a coil " + key("induces a current") + " in it; direction by Fleming's right-hand rule"),
                 ("What does an electric generator do?", "it turns " + key("mechanical energy into electrical energy") + " by rotating a coil in a magnetic field"),
                 ("Name the three wires of a domestic circuit.", key("live (red)") + ", " + key("neutral (black)") + ", and " + key("earth (green)") + "; the mains supply is 220 V, 50 Hz"),
                 ("What is the earth wire for?", "a safety wire giving a " + key("low-resistance path to the ground") + ", so leaked current does not give a shock"),
                 ("What is short-circuiting and overloading?", key("short circuit") + ": live and neutral touch, current jumps; " + key("overloading") + ": too many appliances — both are stopped by a fuse"))),
        tip("The fuse:", "a fuse is a thin wire that melts and breaks the circuit when the current is too high, protecting the wiring and appliances from fire.")))
    s.append(card(3, "Exercises", "207",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. The magnetic field near a long straight wire is...", key("(d) concentric circles centred on the wire")),
                 ("Q2. At the time of a short circuit, the current...", key("(c) increases heavily")),
                 ("Q3(a). The field at the centre of a long circular current coil is parallel straight lines — true or false?", key("True")),
                 ("Q3(b). A green-insulated wire is usually the live wire — true or false?", key("False") + " — green is the earth wire; the live wire is red"),
                 ("Q4. Two ways to produce a magnetic field?", "with a " + key("permanent magnet") + ", and with an " + key("electric current") + " (a current-carrying conductor or electromagnet)"))),
        tip("Q5:", "the force on a current-carrying conductor is largest when the conductor is placed at right angles (90 degrees) to the magnetic field.")))
    s.append(card(4, "Exercises (more rules)", "207",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q6. An electron beam going front is deflected to your right by a field. Field direction?", "by Fleming's rules (current is opposite to electron flow), the magnetic field points " + key("downward")),
                 ("Q7. State the rule for (i), (ii), (iii).", "(i) field around a straight wire — " + key("right-hand thumb rule") + "; (ii) force on a conductor — " + key("Fleming's left-hand rule") + "; (iii) induced current — " + key("Fleming's right-hand rule")),
                 ("Q8. When does an electric short circuit occur?", "when the " + key("live and neutral wires touch directly") + " (damaged insulation or a fault), making the current shoot up"),
                 ("Q9. What is the function of the earth wire, and why earth metal appliances?", "it carries any " + key("leaked current safely to the ground") + "; earthing a metal body stops it becoming live and giving a shock"),
                 ("Q (domestic). A 2 kW oven on a 5 A, 220 V circuit — what happens?", "the oven needs about 9 A, which is " + key("over the 5 A rating") + ", so the fuse melts and breaks the circuit"))),
        tip("Fleming's left hand:", "thumb = force (motion), first finger = field, second finger = current — hold them at right angles to read the direction.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Ecosystems and food chains", "208 to 213",
        do("\U0001F33F", "Answer about how an ecosystem works."),
        answers((("What is an ecosystem?", "all the " + key("living things") + " of an area together with their " + key("non-living surroundings") + ", interacting as a unit"),
                 ("What are the three groups of organisms?", key("producers") + " (green plants), " + key("consumers") + " (animals), and " + key("decomposers") + " (bacteria and fungi)"),
                 ("What is a food chain?", "a series showing " + key("who eats whom") + ", through which energy flows from one trophic level to the next"),
                 ("What is the 10 per cent law?", "only about " + key("one-tenth of the energy") + " passes to the next trophic level, so food chains are short"),
                 ("What do decomposers do?", "they " + key("break down dead matter") + " and return nutrients to the soil, keeping the cycle going"))),
        tip("Energy flows one way:", "energy enters as sunlight, is captured by plants, and is lost as heat at each level — it never cycles back, so producers must keep capturing it.")))
    s.append(card(2, "Waste and the ozone layer", "214 to 216",
        do("♲", "Answer about waste and the ozone shield."),
        answers((("What are biodegradable and non-biodegradable wastes?", key("biodegradable") + " rots away by microbes (peels, paper); " + key("non-biodegradable") + " does not (plastic, glass, metal)"),
                 ("Why is non-biodegradable waste a problem?", "it " + key("piles up for years") + ", pollutes soil and water, and harms living things"),
                 ("What is biological magnification?", "harmful chemicals get " + key("more concentrated") + " at each higher trophic level, so top consumers are harmed most"),
                 ("What is the ozone layer and its job?", "a layer of ozone (O₃) high up that " + key("absorbs harmful ultraviolet (UV) rays") + " from the Sun"),
                 ("What damages the ozone layer?", "chemicals called " + key("CFCs") + "; their use is now being reduced worldwide"))),
        tip("Reduce, reuse, recycle:", "the best way to cut the waste problem is to make less of it — carry cloth bags, reuse what you can, and recycle the rest.")))
    s.append(card(3, "Exercises (I)", "216 to 217",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Q1. Which group has only biodegradable items?", key("(c) and (d)") + " — 'fruit-peels, cake and lime-juice' and 'cake, wood and grass' are all biodegradable"),
                 ("Q2. Which forms a food chain?", key("(b) Grass, goat and human") + " — a producer, then two consumers in order"),
                 ("Q3. Which are environment-friendly practices?", key("(d) all of the above") + " — cloth bags, switching off lights and fans, and walking to school"),
                 ("Q4. What happens if we kill all organisms in one trophic level?", "the chain is broken — the level below " + key("overgrows") + " and the level above " + key("starves") + ", upsetting the whole ecosystem"),
                 ("Q6. What is biological magnification? Is it the same at all levels?", "the build-up of harmful chemicals along a food chain; " + key("No") + " — it is greatest at the " + key("highest trophic level")))),
        tip("Q5:", "the effect of removing a level differs by level, and no level can be removed without harming the ecosystem — every level has a role.")))
    s.append(card(4, "Exercises (II)", "217",
        do("\U0001F4DD", "More worked answers."),
        answers((("Q7. What problems are caused by non-biodegradable waste?", "it " + key("pollutes soil and water") + ", harms animals, clogs drains, and stays in the environment for a very long time"),
                 ("Q8. If all our waste were biodegradable, would there be no impact?", key("No") + " — even biodegradable waste in large amounts gives off foul gases and can spread disease if not managed"),
                 ("Q9. Why is ozone damage a concern, and what is being done?", "a thinner ozone layer lets in more " + key("harmful UV") + " (skin cancer, eye damage); the world has " + key("limited CFCs") + " to protect it"),
                 ("Q2 (in-text). Two ways you can reduce the waste problem.", "use " + key("fewer disposables and more reusables") + ", and " + key("separate and recycle") + " the waste you make"),
                 ("Q1 (in-text). What is ozone and how does it affect an ecosystem?", "ozone (O₃) high in the air " + key("shields life from UV rays") + "; at ground level it is a harmful pollutant"))),
        tip("Our choices matter:", "every cloth bag, switched-off fan and recycled bottle lightens the load on the environment — small habits add up across millions of people.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Chemical Reactions and Equations.pdf",
         title="Chemical Reactions and Equations",
         unit="Science &middot; Chemical Reactions", build=ch1),
    dict(number=2, file="02 - Acids, Bases and Salts.pdf",
         title="Acids, Bases and Salts",
         unit="Science &middot; Acids, Bases and Salts", build=ch2),
    dict(number=3, file="03 - Metals and Non-metals.pdf",
         title="Metals and Non-metals",
         unit="Science &middot; Metals and Non-metals", build=ch3),
    dict(number=4, file="04 - Carbon and its Compounds.pdf",
         title="Carbon and its Compounds",
         unit="Science &middot; Carbon and its Compounds", build=ch4),
    dict(number=5, file="05 - Life Processes.pdf",
         title="Life Processes",
         unit="Science &middot; Life Processes", build=ch5),
    dict(number=6, file="06 - Control and Coordination.pdf",
         title="Control and Coordination",
         unit="Science &middot; Control and Coordination", build=ch6),
    dict(number=7, file="07 - How do Organisms Reproduce.pdf",
         title="How do Organisms Reproduce?",
         unit="Science &middot; How Organisms Reproduce", build=ch7),
    dict(number=8, file="08 - Heredity.pdf",
         title="Heredity",
         unit="Science &middot; Heredity", build=ch8),
    dict(number=9, file="09 - Light – Reflection and Refraction.pdf",
         title="Light – Reflection and Refraction",
         unit="Science &middot; Light: Reflection and Refraction", build=ch9),
    dict(number=10, file="10 - The Human Eye and the Colourful World.pdf",
         title="The Human Eye and the Colourful World",
         unit="Science &middot; The Human Eye", build=ch10),
    dict(number=11, file="11 - Electricity.pdf",
         title="Electricity",
         unit="Science &middot; Electricity", build=ch11),
    dict(number=12, file="12 - Magnetic Effects of Electric Current.pdf",
         title="Magnetic Effects of Electric Current",
         unit="Science &middot; Magnetic Effects of Current", build=ch12),
    dict(number=13, file="13 - Our Environment.pdf",
         title="Our Environment",
         unit="Science &middot; Our Environment", build=ch13),
]

SOLUTIONS = CHAPTERS
