# -*- coding: utf-8 -*-
"""Class 10 Science (English, NCERT jesc1): notes for the Quick Summary and
Question Bank sheets.

Grounded in the official NCERT chapter PDFs (jesc101-jesc113, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Each blank sentence carries exactly one %s.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Chemical Reactions and Equations
        teach="This chapter explains chemical reactions — how new substances form — and how to write and balance "
              "chemical equations. It covers combination, decomposition, displacement and double displacement "
              "reactions, exothermic and endothermic changes, oxidation and reduction, and everyday effects like "
              "corrosion and rancidity.",
        points=[("⚖️", "An equation is balanced so atoms of each element are equal on both sides."),
                ("\U0001F517", "Reactions can be combination, decomposition, displacement or double displacement."),
                ("\U0001F525", "Exothermic reactions give out heat; endothermic ones absorb it."),
                ("\U0001F7E4", "Oxidation is gain of oxygen (or loss of hydrogen); reduction is the opposite.")],
        words=[("\U0001F9EA", "reaction"), ("⚖️", "balanced"), ("\U0001F517", "combination"), ("\U0001F4A5", "decomposition"),
               ("\U0001F504", "displacement"), ("\U0001F525", "exothermic"), ("\U0001F7E4", "oxidation"), ("\U0001FA78", "corrosion")],
        remember="Equations must always be balanced, because mass is conserved in a reaction.",
        pick=[("A reaction in which a single substance splits up is a combination / decomposition reaction.", "decomposition"),
              ("Gain of oxygen is called oxidation / reduction.", "oxidation"),
              ("Respiration is an exothermic / endothermic reaction.", "exothermic"),
              ("Rusting of iron is an example of corrosion / rancidity.", "corrosion")],
        blanks=[("⚖️", "A chemical equation must be %s so that atoms are equal on both sides.", "balanced"),
                ("\U0001F517", "When two or more substances join to form one new substance, it is a %s reaction.", "combination"),
                ("\U0001F525", "A reaction that gives out heat is called an %s reaction.", "exothermic"),
                ("\U0001F7E2", "The oxidation of fats and oils that spoils food is called %s.", "rancidity")],
        ask=[("Why must a chemical equation be balanced?", "Because <b>mass is conserved</b> — atoms of each element must be equal on both sides."),
             ("What is a displacement reaction?", "A <b>more reactive element</b> pushes out a less reactive one from its compound."),
             ("What are oxidation and reduction?", "<b>Oxidation</b> is gain of oxygen; <b>reduction</b> is loss of oxygen.")]),
    2: dict(  # Acids, Bases and Salts
        teach="This chapter studies acids and bases — their reactions, how indicators show them, and the pH scale "
              "that measures strength. It explains neutralisation, how acids and bases give ions in water, water of "
              "crystallisation, and the making and uses of common salts like washing soda, baking soda and "
              "Plaster of Paris.",
        points=[("\U0001F534", "Acids turn blue litmus red; bases turn red litmus blue."),
                ("\U0001F522", "The pH scale runs 0–14: 7 is neutral, below 7 acidic, above 7 basic."),
                ("\U0001F4A7", "Acids and bases neutralise each other to give a salt and water."),
                ("\U0001F9C2", "Salts such as washing soda and baking soda have many everyday uses.")],
        words=[("\U0001F534", "acid"), ("\U0001F535", "base"), ("\U0001F9EA", "indicator"), ("\U0001F522", "pH scale"),
               ("\U0001F4A7", "neutralise"), ("\U0001F9C2", "salt"), ("\U0001F35E", "baking soda"), ("\U0001FA7B", "antacid")],
        remember="A neutral solution has pH 7; acids are below 7 and bases above 7.",
        pick=[("An acid turns blue litmus red / blue.", "red"),
              ("A solution of pH 2 is acidic / basic.", "acidic"),
              ("An acid reacting with a metal gives off hydrogen / oxygen gas.", "hydrogen"),
              ("An antacid works by neutralising excess acid / base in the stomach.", "acid")],
        blanks=[("\U0001F522", "A neutral solution has a pH of exactly %s.", "7"),
                ("\U0001F4A7", "An acid and a base react to form a salt and %s.", "water"),
                ("\U0001F4A8", "An acid reacting with a metal gives off %s gas.", "hydrogen"),
                ("\U0001F9F4", "A base that does not dissolve in water is called an insoluble %s.", "base")],
        ask=[("What does the pH scale measure?", "The <b>hydrogen-ion concentration</b> — how acidic or basic a solution is."),
             ("What is a neutralisation reaction?", "An acid and base reacting to give a <b>salt and water</b>."),
             ("Why does dry HCl gas not act as an acid?", "It needs <b>water</b> to give the H⁺ ions that cause acidity.")]),
    3: dict(  # Metals and Non-metals
        teach="This chapter compares metals and non-metals by their physical and chemical properties. It covers how "
              "metals form basic oxides and positive ions, the reactivity series, displacement reactions, how metals "
              "are extracted (metallurgy) and refined, corrosion and its prevention, and alloys.",
        points=[("✨", "Metals are lustrous, malleable, ductile and good conductors."),
                ("\U0001F4CA", "The reactivity series lists metals in order of decreasing reactivity."),
                ("⛏️", "Metallurgy is extracting metals from ores and refining them."),
                ("\U0001FA78", "Corrosion is prevented by painting, oiling, galvanising or alloying.")],
        words=[("\U0001FA99", "metal"), ("\U0001F48E", "lustre"), ("\U0001F529", "malleable"), ("\U0001F517", "ductile"),
               ("\U0001F4CA", "reactivity"), ("⛏️", "ore"), ("\U0001F6E1️", "galvanise"), ("⚙️", "alloy")],
        remember="Metals lose electrons to form positive ions; non-metals gain electrons to form negative ions.",
        pick=[("Metals are good / bad conductors of electricity.", "good"),
              ("Metals form basic / acidic oxides with oxygen.", "basic"),
              ("Coating iron with zinc to stop rusting is called galvanising / alloying.", "galvanising"),
              ("A more reactive metal can / cannot displace a less reactive one from its salt.", "can")],
        blanks=[("\U0001F4CA", "A list of metals in order of decreasing reactivity is the %s series.", "reactivity"),
                ("\U0001F6E1️", "Coating iron or steel with a layer of zinc is called %s.", "galvanisation"),
                ("⚙️", "A homogeneous mixture of a metal with other elements is an %s.", "alloy"),
                ("\U0001F7E2", "Zinc oxide and aluminium oxide, reacting with acids and bases, are called %s oxides.", "amphoteric")],
        ask=[("What are the main physical properties of metals?", "They are <b>lustrous, malleable, ductile</b> and good conductors."),
             ("What is an alloy?", "A <b>homogeneous mixture</b> of a metal with other metals or non-metals."),
             ("How can rusting of iron be prevented?", "By <b>painting, oiling, galvanising</b> or making alloys.")]),
    4: dict(  # Carbon and its Compounds
        teach="This chapter explains why carbon forms a vast number of compounds — through catenation and "
              "tetravalency — and how it bonds covalently. It covers saturated and unsaturated hydrocarbons, "
              "functional groups and homologous series, the compounds ethanol and ethanoic acid, and the cleaning "
              "action of soaps and detergents.",
        points=[("⚫", "Carbon forms many compounds by catenation and its tetravalency."),
                ("\U0001F517", "Covalent bonds form by sharing electrons."),
                ("\U0001F9EC", "A homologous series shares a functional group, differing by CH₂."),
                ("\U0001F9FC", "Soap cleans by forming micelles that trap oily dirt.")],
        words=[("⚫", "carbon"), ("\U0001F517", "covalent"), ("\U0001F9F1", "catenation"), ("\U0001F4CF", "saturated"),
               ("\U0001F300", "unsaturated"), ("\U0001F377", "ethanol"), ("\U0001F9C2", "ethanoic acid"), ("\U0001F9FC", "soap")],
        remember="Carbon shares electrons to form four covalent bonds, giving millions of compounds.",
        pick=[("Carbon forms ionic / covalent bonds.", "covalent"),
              ("A hydrocarbon with only single bonds is saturated / unsaturated.", "saturated"),
              ("Ethanoic acid turns blue litmus red / blue.", "red"),
              ("Soap forms scum in hard / soft water.", "hard")],
        blanks=[("\U0001F517", "A bond formed by sharing electrons is a %s bond.", "covalent"),
                ("\U0001F9F1", "The linking of carbon atoms into chains is called %s.", "catenation"),
                ("\U0001F9EC", "A family of compounds with the same functional group is a %s series.", "homologous"),
                ("\U0001F9FC", "The cluster of soap molecules that traps dirt is called a %s.", "micelle")],
        ask=[("Why does carbon form so many compounds?", "Because of <b>catenation</b> (chains) and its <b>tetravalency</b> (four bonds)."),
             ("What is a homologous series?", "Compounds with the <b>same functional group</b>, differing by a CH₂ unit."),
             ("How does soap remove oily dirt?", "Its tails trap the dirt in a <b>micelle</b> that rinses away.")]),
    5: dict(  # Life Processes
        teach="This chapter covers the life processes that keep organisms alive: nutrition (autotrophic and "
              "heterotrophic), respiration (aerobic and anaerobic), transport of materials by the circulatory "
              "system in animals and xylem and phloem in plants, and excretion by the kidneys in humans and various "
              "ways in plants.",
        points=[("\U0001F96C", "Autotrophs make their own food; heterotrophs take food made by others."),
                ("\U0001FAC1", "Respiration breaks down glucose to release energy as ATP."),
                ("❤️", "Blood is carried by the heart, blood and vessels; plants use xylem and phloem."),
                ("\U0001F4A7", "Kidneys remove nitrogen waste as urine through nephrons.")],
        words=[("\U0001F33F", "nutrition"), ("☀️", "photosynthesis"), ("\U0001FAC1", "respiration"), ("\U0001F52C", "mitochondria"),
               ("❤️", "circulation"), ("\U0001F33E", "xylem"), ("\U0001F33D", "phloem"), ("\U0001FAC0", "nephron")],
        remember="Aerobic respiration (with oxygen) releases much more energy than anaerobic respiration.",
        pick=[("Green plants make food by photosynthesis / respiration.", "photosynthesis"),
              ("Aerobic respiration releases more / less energy than anaerobic.", "more"),
              ("In plants, water is carried upward by xylem / phloem.", "xylem"),
              ("The filtering units of the kidney are nephrons / neurons.", "nephrons")],
        blanks=[("☀️", "Green plants make their food by the process of %s.", "photosynthesis"),
                ("\U0001F52C", "The breakdown of pyruvate to release energy happens in the %s.", "mitochondria"),
                ("\U0001F33E", "Water and minerals are carried up the plant by the %s.", "xylem"),
                ("\U0001FAC0", "The filtering unit of the kidney is called the %s.", "nephron")],
        ask=[("What is needed for photosynthesis?", "<b>Sunlight, chlorophyll, carbon dioxide and water</b>."),
             ("What is double circulation?", "Blood passing through the <b>heart twice</b> in one cycle."),
             ("How do humans remove nitrogen waste?", "The <b>kidneys</b> filter it out as urine through nephrons.")]),
    6: dict(  # Control and Coordination
        teach="This chapter explains control and coordination in animals and plants. In animals the nervous system "
              "uses electrical impulses through neurons, with reflex actions and the brain, while hormones from "
              "endocrine glands give chemical coordination. Plants respond through movements and plant hormones.",
        points=[("\U0001F9E0", "The nervous system uses neurons and electrical impulses."),
                ("⚡", "A reflex action is a quick, automatic response through the spinal cord."),
                ("\U0001F489", "Hormones are chemical messengers from endocrine glands."),
                ("\U0001F331", "Plants respond through movements and plant hormones like auxin.")],
        words=[("\U0001F9E0", "neuron"), ("⚡", "impulse"), ("\U0001F517", "synapse"), ("\U0001F3C3", "reflex"),
               ("\U0001F489", "hormone"), ("\U0001F98B", "thyroxine"), ("\U0001F36C", "insulin"), ("\U0001F331", "auxin")],
        remember="Nervous messages are fast and electrical; hormonal messages are slower but longer-lasting.",
        pick=[("The gap between two neurons is a synapse / axon.", "synapse"),
              ("A reflex action is controlled by the spinal cord / fore-brain.", "spinal cord"),
              ("Insulin controls the level of blood sugar / salt.", "sugar"),
              ("A shoot bending toward light shows phototropism / geotropism.", "phototropism")],
        blanks=[("\U0001F517", "The tiny gap between two neurons is called a %s.", "synapse"),
                ("\U0001F98B", "Iodine is needed by the thyroid gland to make %s.", "thyroxine"),
                ("\U0001F36C", "The hormone that controls blood sugar is %s.", "insulin"),
                ("\U0001F331", "A plant shoot growing toward light shows a response called %s.", "phototropism")],
        ask=[("What is a reflex action?", "A <b>quick automatic response</b> controlled by the spinal cord."),
             ("Why is iodised salt advised?", "Iodine is needed to make <b>thyroxine</b>; a lack of it causes goitre."),
             ("What are hormones?", "<b>Chemical messengers</b> from endocrine glands carried by the blood.")]),
    7: dict(  # How do Organisms Reproduce?
        teach="This chapter explains how organisms reproduce to continue their species. It covers asexual "
              "reproduction (fission, budding, spores, regeneration, vegetative propagation), sexual reproduction "
              "and the variation it brings, reproduction in flowering plants, the human reproductive systems, and "
              "methods of contraception.",
        points=[("\U0001F9EC", "Reproduction continues the species and passes on DNA."),
                ("\U0001F504", "Asexual reproduction uses one parent; sexual reproduction uses two."),
                ("\U0001F33C", "Pollination transfers pollen; fertilisation follows it."),
                ("\U0001F476", "Fertilisation in humans happens in the fallopian tube.")],
        words=[("\U0001F9EC", "reproduction"), ("✂️", "fission"), ("\U0001F33F", "budding"), ("\U0001F504", "variation"),
               ("\U0001F33C", "pollination"), ("\U0001F95A", "gamete"), ("\U0001F6E1️", "contraception"), ("\U0001FAB4", "propagation")],
        remember="Sexual reproduction mixes DNA from two parents, giving more variation.",
        pick=[("Budding is a kind of asexual / sexual reproduction.", "asexual"),
              ("Transfer of pollen from anther to stigma is pollination / fertilisation.", "pollination"),
              ("In humans, fertilisation occurs in the fallopian tube / uterus.", "fallopian tube"),
              ("A new plant grown from a stem cutting shows vegetative propagation / pollination.", "vegetative propagation")],
        blanks=[("\U0001F33F", "Reproduction by a single parent is called %s reproduction.", "asexual"),
                ("\U0001F33C", "The transfer of pollen from the anther to the stigma is called %s.", "pollination"),
                ("\U0001F476", "In humans, fertilisation takes place in the %s tube.", "fallopian"),
                ("\U0001F6E1️", "Methods used to avoid pregnancy are called %s.", "contraception")],
        ask=[("Why do organisms reproduce?", "To ensure the <b>continuity of the species</b> and pass on DNA."),
             ("How do pollination and fertilisation differ?", "Pollination only <b>moves pollen</b>; fertilisation is the <b>fusion</b> of gametes."),
             ("Why is sexual reproduction useful?", "It gives more <b>variation</b> by mixing DNA from two parents.")]),
    8: dict(  # Heredity
        teach="This chapter explains heredity — how traits pass from parents to offspring through genes. It covers "
              "Mendel's experiments with pea plants showing dominant and recessive traits and independent "
              "inheritance, how genes sit on chromosomes, and how the sex of a human child is determined by the "
              "X and Y chromosomes.",
        points=[("\U0001F9EC", "Traits pass from parents to offspring through genes."),
                ("\U0001F33F", "Mendel's pea crosses showed dominant and recessive traits."),
                ("\U0001F9F5", "Genes sit on chromosomes; a child gets one of each pair from each parent."),
                ("♊", "In humans, the father's X or Y chromosome decides the child's sex.")],
        words=[("\U0001F9EC", "heredity"), ("\U0001F33F", "Mendel"), ("\U0001F4AA", "dominant"), ("\U0001F648", "recessive"),
               ("\U0001F9F5", "chromosome"), ("\U0001F9EA", "gene"), ("♀️", "XX"), ("♂️", "XY")],
        remember="In humans the father decides the child's sex: an X gives a girl, a Y gives a boy.",
        pick=[("The trait that shows up in a cross is dominant / recessive.", "dominant"),
              ("Gregor Mendel experimented with pea / mango plants.", "pea"),
              ("A human female has the sex chromosomes XX / XY.", "XX"),
              ("The sex of a human child is decided by the father / mother.", "father")],
        blanks=[("\U0001F4AA", "The trait that is expressed when gene copies differ is the %s trait.", "dominant"),
                ("\U0001F33F", "The scientist who studied inheritance in pea plants was %s.", "Mendel"),
                ("♂️", "A human male has the sex chromosomes X and %s.", "Y"),
                ("\U0001F9F5", "Genes are carried on thread-like structures called %s.", "chromosomes")],
        ask=[("What did Mendel's experiments show?", "That traits can be <b>dominant or recessive</b> and are inherited independently."),
             ("How is the sex of a human child determined?", "By whether the <b>father</b> passes an X (girl) or a Y (boy)."),
             ("Where are genes located?", "On <b>chromosomes</b>, one of each pair from each parent.")]),
    9: dict(  # Light - Reflection and Refraction
        teach="This chapter studies how light reflects from mirrors and refracts through lenses. It covers the laws "
              "of reflection, concave and convex mirrors and the images they form, the mirror formula, refraction "
              "and refractive index, convex and concave lenses, the lens formula, and the power of a lens.",
        points=[("\U0001FA9E", "Mirrors obey the laws of reflection; the angle in equals the angle out."),
                ("\U0001F694", "A convex mirror always gives a virtual, erect, diminished image."),
                ("\U0001F50D", "Refraction bends light as it changes speed between media."),
                ("\U0001F453", "Power of a lens is the reciprocal of its focal length, in dioptres.")],
        words=[("\U0001FA9E", "reflection"), ("\U0001F50D", "refraction"), ("◼️", "concave"), ("\U0001F311", "convex"),
               ("\U0001F4CF", "focal length"), ("\U0001F522", "refractive index"), ("\U0001F453", "lens"), ("⚡", "dioptre")],
        remember="A convex lens has positive power; a concave lens has negative power.",
        pick=[("A convex mirror always gives an erect / inverted image.", "erect"),
              ("Light going into a denser medium bends toward / away from the normal.", "toward"),
              ("A convex lens converges / diverges light.", "converges"),
              ("The power of a concave lens is positive / negative.", "negative")],
        blanks=[("\U0001FA9E", "By the law of reflection, the angle of incidence equals the angle of %s.", "reflection"),
                ("\U0001F50D", "The bending of light as it passes between two media is called %s.", "refraction"),
                ("\U0001F4CF", "The focal length of a spherical mirror is half its radius of %s.", "curvature"),
                ("⚡", "The SI unit of the power of a lens is the %s.", "dioptre")],
        ask=[("What image does a convex mirror form?", "Always <b>virtual, erect and diminished</b>."),
             ("What is refractive index?", "The ratio of the <b>speed of light in vacuum</b> to its speed in the medium."),
             ("What is the power of a lens?", "The <b>reciprocal of its focal length</b> (in metres), measured in dioptres.")]),
    10: dict(  # The Human Eye and the Colourful World
        teach="This chapter explains the human eye — how it focuses by accommodation and its defects myopia, "
              "hypermetropia and presbyopia and how lenses correct them. It also covers the glass prism and "
              "dispersion of white light, atmospheric refraction, and the scattering of light that makes the sky "
              "blue and the setting Sun red.",
        points=[("\U0001F441️", "The eye focuses by accommodation, changing the lens's focal length."),
                ("\U0001F453", "Myopia is corrected by a concave lens, hypermetropia by a convex lens."),
                ("\U0001F308", "A prism disperses white light into seven colours."),
                ("\U0001F535", "Scattering of light makes the clear sky look blue.")],
        words=[("\U0001F441️", "eye"), ("\U0001F504", "accommodation"), ("\U0001F440", "retina"), ("\U0001F453", "myopia"),
               ("\U0001F453", "hypermetropia"), ("\U0001F308", "dispersion"), ("\U0001F531", "prism"), ("\U0001F535", "scattering")],
        remember="The near point of a normal young eye is about 25 cm.",
        pick=[("The eye forms the image of an object on its retina / cornea.", "retina"),
              ("Short-sightedness (myopia) is corrected by a concave / convex lens.", "concave"),
              ("The splitting of white light into colours is called dispersion / reflection.", "dispersion"),
              ("The sky looks blue because air scatters blue / red light more.", "blue")],
        blanks=[("\U0001F504", "The eye focuses on near and far objects by a power called %s.", "accommodation"),
                ("\U0001F453", "Short-sightedness, or myopia, is corrected with a %s lens.", "concave"),
                ("\U0001F308", "The splitting of white light into its colours is called %s.", "dispersion"),
                ("⭐", "Stars twinkle because of atmospheric %s of their light.", "refraction")],
        ask=[("What is accommodation of the eye?", "Its power to <b>change the focal length</b> of the lens to focus near and far."),
             ("How is myopia corrected?", "With a <b>concave lens</b> that moves the image back onto the retina."),
             ("Why is the clear sky blue?", "Air scatters <b>blue light</b> much more than red.")]),
    11: dict(  # Electricity
        teach="This chapter studies electric current and circuits. It covers potential difference, Ohm's law and "
              "resistance, how resistance depends on length, area and material, resistors in series and parallel, "
              "the heating effect of current (Joule heating) and electric power and energy measured in "
              "kilowatt-hours.",
        points=[("⚡", "Current is the flow of charge; its unit is the ampere."),
                ("\U0001F4CF", "Ohm's law: V = IR at constant temperature."),
                ("\U0001F517", "Series resistances add; parallel resistances give a smaller total."),
                ("\U0001F525", "A current heats a resistor (Joule heating); power is VI.")],
        words=[("⚡", "current"), ("\U0001F50B", "voltage"), ("\U0001F6D1", "resistance"), ("\U0001F4CF", "Ohm's law"),
               ("\U0001F517", "series"), ("\U0001F500", "parallel"), ("\U0001F525", "power"), ("\U0001F4A1", "kilowatt-hour")],
        remember="By Ohm's law, V = I × R when the temperature stays the same.",
        pick=[("The SI unit of electric current is the ampere / volt.", "ampere"),
              ("A voltmeter is connected in series / parallel across two points.", "parallel"),
              ("Resistances in series add up / give a smaller total.", "add up"),
              ("The commercial unit of electrical energy is the kilowatt-hour / joule.", "kilowatt-hour")],
        blanks=[("⚡", "The SI unit of electric current is the %s.", "ampere"),
                ("\U0001F4CF", "Ohm's law states that V equals I times %s.", "R"),
                ("\U0001F500", "To measure potential difference, a voltmeter is connected in %s.", "parallel"),
                ("\U0001F4A1", "The commercial unit of electrical energy is the %s.", "kilowatt-hour")],
        ask=[("State Ohm's law.", "At constant temperature, current is <b>proportional to the potential difference</b> (V = IR)."),
             ("What does resistance depend on?", "The conductor's <b>length, area and material</b>."),
             ("Why is household wiring connected in parallel?", "So each appliance gets the <b>full voltage</b> and its own switch.")]),
    12: dict(  # Magnetic Effects of Electric Current
        teach="This chapter shows that an electric current produces a magnetic field. It covers magnetic field "
              "lines, the field around a straight wire and a solenoid, electromagnets, the force on a "
              "current-carrying conductor (Fleming's left-hand rule) and the electric motor, electromagnetic "
              "induction and the generator, and domestic circuits with their safety devices.",
        points=[("\U0001F9F2", "A current produces a magnetic field around a conductor."),
                ("\U0001F9ED", "The field around a straight wire is concentric circles (right-hand rule)."),
                ("⚙️", "A conductor carrying current in a field feels a force (motor)."),
                ("\U0001F50C", "Homes get 220 V AC; a fuse protects against short circuits and overloading.")],
        words=[("\U0001F9F2", "magnet"), ("\U0001F9ED", "field line"), ("\U0001F529", "solenoid"), ("⚡", "electromagnet"),
               ("⚙️", "motor"), ("\U0001F504", "induction"), ("\U0001F50C", "live wire"), ("\U0001F6E1️", "fuse")],
        remember="The direction of force on a current-carrying conductor is given by Fleming's left-hand rule.",
        pick=[("The magnetic field around a straight wire is in concentric circles / straight lines.", "concentric circles"),
              ("At a short circuit the current increases heavily / reduces.", "increases heavily"),
              ("In India the live wire has red / green insulation.", "red"),
              ("The safety device that melts to break a circuit is a fuse / switch.", "fuse")],
        blanks=[("\U0001F9ED", "The field around a straight current-carrying wire is a set of concentric %s.", "circles"),
                ("⚡", "A current-carrying coil wound on a soft-iron core is an %s.", "electromagnet"),
                ("\U0001F50C", "In a domestic supply, the wire with green insulation is the %s wire.", "earth"),
                ("\U0001F6E1️", "The safety device that melts to break an overloaded circuit is a %s.", "fuse")],
        ask=[("What did Oersted discover?", "That an <b>electric current</b> produces a magnetic field."),
             ("What is the use of the earth wire?", "It carries <b>leaked current safely to the ground</b>, preventing shocks."),
             ("When does a short circuit occur?", "When the <b>live and neutral wires touch</b> directly.")]),
    13: dict(  # Our Environment
        teach="This chapter looks at how the parts of an ecosystem depend on one another. It covers producers, "
              "consumers and decomposers, food chains and food webs, the flow of energy and the ten per cent law, "
              "biodegradable and non-biodegradable waste, biological magnification, and the ozone layer and the "
              "harm done by CFCs.",
        points=[("\U0001F33F", "Producers, consumers and decomposers make up an ecosystem."),
                ("\U0001F517", "A food chain shows energy flowing from one trophic level to the next."),
                ("♲", "Waste can be biodegradable or non-biodegradable."),
                ("\U0001F535", "The ozone layer shields life from the Sun's harmful UV rays.")],
        words=[("\U0001F30F", "ecosystem"), ("\U0001F33F", "producer"), ("\U0001F407", "consumer"), ("\U0001F344", "decomposer"),
               ("\U0001F517", "food chain"), ("♲", "biodegradable"), ("☢️", "magnification"), ("\U0001F535", "ozone")],
        remember="Only about ten per cent of energy passes to the next trophic level, so food chains are short.",
        pick=[("Green plants in an ecosystem are producers / consumers.", "producers"),
              ("Bacteria and fungi that break down dead matter are decomposers / producers.", "decomposers"),
              ("A banana peel is biodegradable / non-biodegradable.", "biodegradable"),
              ("The ozone layer protects us from ultraviolet / visible rays.", "ultraviolet")],
        blanks=[("\U0001F344", "Organisms that break down dead matter are called %s.", "decomposers"),
                ("\U0001F517", "A series showing who eats whom is called a food %s.", "chain"),
                ("♲", "Waste that is broken down by microbes is called %s waste.", "biodegradable"),
                ("\U0001F535", "The layer high in the air that blocks harmful UV rays is the %s layer.", "ozone")],
        ask=[("What is a food chain?", "A series showing <b>who eats whom</b>, through which energy flows."),
             ("What do decomposers do?", "They <b>break down dead matter</b> and return nutrients to the soil."),
             ("Why is damage to the ozone layer a concern?", "It lets in more <b>harmful UV rays</b> from the Sun.")]),
}

SUMMARY, QBANK = sheets("class10_science", DATA, "en")
