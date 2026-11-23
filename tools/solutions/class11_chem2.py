"""Class 11 Chemistry — "Chemistry Part II" (English): worked solution cards.

Same house style as the other StudySphere modules. Every answer is grounded in
the official NCERT pages (kech201-kech203, Reprint 2026-27) that were downloaded
and read. The chapter text and the end-of-chapter Exercises are the source of
truth. Oxidation numbers, IUPAC names (read from the bond-line figures),
ozonolysis products and numericals are worked and checked; items that call for a
drawn diagram, a reaction-mechanism with curved arrows or a student's own
reasoning are marked own(...) rather than inventing a figure.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Redox Reactions (Unit 7)
def ch1():
    s = []
    s.append(card(1, "What a redox reaction is — three ways to see it", "235 to 243",
        do("\U0001F9EA", "The key ideas of the chapter."),
        answers((("Give the classical meaning of oxidation and reduction.", key("oxidation") + " = addition of oxygen / an electronegative element, or removal of hydrogen / an electropositive element; " + key("reduction") + " is exactly the reverse"),
                 ("Define oxidation and reduction in terms of electrons.", key("oxidation") + " is loss of electron(s) and " + key("reduction") + " is gain of electron(s); they always occur together, so the reaction is a 'redox' change"),
                 ("What is an oxidising agent and a reducing agent?", "an " + key("oxidant") + " accepts electrons (and is itself reduced); a " + key("reductant") + " donates electrons (and is itself oxidised)"),
                 ("What does the zinc-in-copper-nitrate experiment show?", "Zn + Cu²⁺ → Zn²⁺ + Cu: zinc " + key("loses electrons") + " (oxidised) and Cu²⁺ " + key("gains them") + " (reduced); the blue colour fades and a reddish Cu coat forms"),
                 ("What do competitive electron-transfer results give us?", "the order of electron-releasing tendency " + key("Zn > Cu > Ag") + ", the basis of the " + key("activity / electrochemical series")))),
        tip("Oxidation number view:", "a third, book-keeping view calls oxidation an increase in oxidation number and reduction a decrease — handy for covalent compounds where no full electron is transferred.")))
    s.append(card(2, "Oxidation number rules and the four types of redox", "239 to 244",
        do("\U0001F522", "Assigning oxidation numbers and sorting reactions."),
        answers((("State the main oxidation-number rules.", "free element = " + key("0") + "; a monoatomic ion = its " + key("charge") + "; O is usually " + key("−2") + " (−1 in peroxides); H is " + key("+1") + " (−1 in metal hydrides); F is always " + key("−1") + "; the sum = 0 for a molecule, = the charge for an ion"),
                 ("What is Stock notation?", "the oxidation state of a metal written as a " + key("Roman numeral") + " in brackets after its symbol, e.g. Fe(II)O, Fe₂(III)O₃, Mn(IV)O₂"),
                 ("Name the four types of redox reaction.", key("combination") + ", " + key("decomposition") + ", " + key("displacement") + " (metal and non-metal) and " + key("disproportionation")),
                 ("What is a disproportionation reaction?", "one element in an " + key("intermediate oxidation state") + " is simultaneously oxidised and reduced, e.g. 2H₂O₂ → 2H₂O + O₂ (O goes from −1 to −2 and 0)"),
                 ("Why can fluorine not disproportionate?", "being the " + key("most electronegative") + " element it shows no positive oxidation state, so it cannot be oxidised"))),
        tip("Fractional oxidation numbers:", "values like Fe in Fe₃O₄ (+8/3) or S in Na₂S₄O₆ (+2.5) are only averages; the real structure has the atoms in whole-number states.")))
    s.append(card(3, "Balancing redox equations and electrode potentials", "246 to 251",
        do("⚖️", "Two balancing methods and what E° tells us."),
        answers((("Outline the oxidation-number method.", "write formulae, assign oxidation numbers, make the total " + key("increase equal the decrease") + ", then balance charge with H⁺/OH⁻ and balance H and O with water"),
                 ("Outline the half-reaction (ion-electron) method.", "split into " + key("oxidation and reduction half reactions") + ", balance atoms then O (add H₂O) and H (add H⁺), balance charge with " + key("electrons") + ", equalise electrons and add"),
                 ("How is KMnO₄ its own indicator in a titration?", "the first lasting " + key("pink tinge") + " of excess MnO₄⁻ marks the end point — it is a self-indicator"),
                 ("What is a redox couple and standard electrode potential (E°)?", "a couple is the " + key("oxidised and reduced forms") + " together (e.g. Zn²⁺/Zn); E° is the electrode potential at unit concentration, 1 atm and " + key("298 K") + ", with H⁺/H₂ fixed at 0.00 V"),
                 ("What does the sign of E° mean?", "a " + key("negative E°") + " means a stronger reducing agent than H⁺/H₂; a " + key("positive E°") + " means a weaker one (so a better oxidant)"))),
        tip("Daniell cell:", "separating the Zn²⁺/Zn and Cu²⁺/Cu couples into two beakers joined by a salt bridge turns the same redox reaction into a source of electric current.")))
    s.append(card(4, "Exercises 7.1 to 7.7 (oxidation numbers and formulae)", "252 to 253",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("7.1 Oxidation number of the underlined atom.", "(a) NaH₂PO₄ P = " + key("+5") + "; (b) NaHSO₄ S = " + key("+6") + "; (c) H₄P₂O₇ P = " + key("+5") + "; (d) K₂MnO₄ Mn = " + key("+6") + "; (e) CaO₂ O = " + key("−1") + "; (f) NaBH₄ B = " + key("+3") + "; (g) H₂S₂O₇ S = " + key("+6") + "; (h) KAl(SO₄)₂·12H₂O S = " + key("+6")),
                 ("7.2 Oxidation number and why it is an average.", "(a) KI₃ I = " + key("−1/3") + " (it holds the I₃⁻ ion); (b) H₂S₄O₆ S = " + key("+2.5") + "; (c) Fe₃O₄ Fe = " + key("+8/3") + "; (d) CH₃CH₂OH C = " + key("−2") + "; (e) CH₃COOH C = " + key("0") + " — (c)-(e) are averages of atoms in different states"),
                 ("7.3 Justify these are redox reactions.", "in each, oxidation numbers change — e.g. (a) Cu goes +2→0 (reduced) and H 0→+1 (oxidised); (b) Fe +3→0, C +2→+4; so each is a " + key("redox change")),
                 ("7.4 H₂O(s) + F₂ → HF + HOF.", "fluorine (0) is both " + key("reduced to −1") + " in HF and " + key("oxidised to +1") + " in HOF — oxidation and reduction occur together, a redox reaction"),
                 ("7.5 Oxidation numbers in H₂SO₅, Cr₂O₇²⁻, NO₃⁻.", "naive sums give S = " + key("+8") + ", Cr = +6, N = +5; but H₂SO₅ (Caro's acid) has a " + key("peroxide O–O") + " link, so S is really +6 — the +8 fallacy ignores the structure"),
                 ("7.6 Write the formulae.", "(a) " + key("HgCl₂") + "; (b) " + key("NiSO₄") + "; (c) " + key("SnO₂") + "; (d) " + key("Tl₂SO₄") + "; (e) " + key("Fe₂(SO₄)₃") + "; (f) " + key("Cr₂O₃")),
                 ("7.7 Carbon −4 to +4; nitrogen −3 to +5.", "e.g. C: " + key("CH₄ (−4), CH₃Cl, CH₂Cl₂, CHCl₃, CCl₄ (+4)") + "; N: " + key("NH₃ (−3), N₂H₄, N₂, N₂O, NO, N₂O₃, NO₂/N₂O₅ (+5)")))),
        tip("7.8 SO₂ and H₂O₂ both ways:", "sulphur in SO₂ (+4) and oxygen in H₂O₂ (−1) sit in a middle state, so each can be pushed up or down — they act as oxidant or reductant; O₃ and HNO₃ hold their elements already high, so they can only oxidise.")))
    s.append(card(5, "Exercises 7.13 to 7.30 (identify, numerical, feasibility)", "253 to 255",
        do("\U0001F4DD", "More worked answers."),
        answers((("7.13 Oxidised / reduced species.", "e.g. (d) N₂H₄ + 2H₂O₂ → N₂ + 4H₂O: N is " + key("oxidised") + " (−2→0), O of H₂O₂ is " + key("reduced") + " (−1→−2); so N₂H₄ is the reductant and H₂O₂ the oxidant; (e) Pb is oxidised, PbO₂ reduced"),
                 ("7.22 Cs, Ne, I, F.", "(a) only negative → " + key("F") + "; (b) only positive → " + key("Cs") + "; (c) both → " + key("I") + "; (d) neither → " + key("Ne")),
                 ("7.23 Remove excess Cl₂ from water with SO₂.", key("SO₂ + Cl₂ + 2H₂O → H₂SO₄ + 2HCl") + " — Cl₂ (0→−1) is reduced and S (+4→+6) is oxidised"),
                 ("7.25 Ostwald process: max NO from 10.00 g NH₃ and 20.00 g O₂.", "4NH₃ + 5O₂ → 4NO + 6H₂O; NH₃ = 0.588 mol needs 0.735 mol O₂ but only 0.625 mol is present, so " + key("O₂ is limiting") + "; NO = 0.625 × 4/5 = 0.5 mol = " + key("15.0 g")),
                 ("7.26 Feasible reactions from E° values.", "feasible when the oxidant has the higher E°: (a) Fe³⁺ + I⁻ " + key("yes") + "; (b) Ag⁺ + Cu " + key("yes") + "; (c) Fe³⁺ + Cu " + key("yes") + "; (d) Ag + Fe³⁺ " + key("no") + "; (e) Br₂ + Fe²⁺ " + key("yes")),
                 ("7.28 Order of displacement (reducing power).", key("Mg > Al > Zn > Fe > Cu") + " — a metal higher in the series displaces one below it from its salt"),
                 ("7.29 Increasing reducing power from E°.", "higher E° = weaker reductant, so " + key("Ag < Hg < Cr < Mg < K") + " in increasing reducing power"),
                 ("7.21 Mn³⁺ disproportionation.", key("2Mn³⁺ + 2H₂O → Mn²⁺ + MnO₂ + 4H⁺") + " — Mn³⁺ (+3) goes to +2 and +4 at once"))),
        tip("7.30 Depict the Zn + 2Ag⁺ → Zn²⁺ + 2Ag cell:", own("draw the galvanic cell in your book — Zn is the negative electrode (anode, oxidation Zn → Zn²⁺ + 2e⁻), Ag is the cathode (Ag⁺ + e⁻ → Ag); current is carried by ions through the salt bridge and electrons through the wire."))))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Organic Chemistry – Some Basic Principles and Techniques (Unit 8)
def ch2():
    s = []
    s.append(card(1, "Tetravalent carbon, shapes and structure", "287 to 291",
        do("\U0001F52C", "The key ideas of the chapter."),
        answers((("Why does carbon form so many compounds?", "its " + key("tetravalence") + " and " + key("catenation") + " (carbon–carbon bonding) let it build long chains, branches and rings with H, O, N, S and halogens"),
                 ("How does hybridisation set a carbon's bonds and shape?", key("sp³") + " → tetrahedral (methane), " + key("sp²") + " → trigonal planar (ethene), " + key("sp") + " → linear (ethyne); more s-character gives shorter, stronger bonds and higher electronegativity"),
                 ("What is special about a π bond?", "it forms by " + key("sideways overlap") + " of p orbitals, lies above and below the bond axis, blocks rotation, and is the " + key("reactive centre") + " of the molecule"),
                 ("Name three ways to draw an organic molecule.", "the " + key("complete (dash)") + " formula, the " + key("condensed") + " formula, and the " + key("bond-line") + " formula (zig-zag lines, carbons and their H left unwritten)"),
                 ("What are functional groups and homologous series?", "a " + key("functional group") + " (–OH, –CHO, –COOH…) is the reactive part that decides properties; a " + key("homologous series") + " is a family differing by –CH₂– with the same general formula"))),
        tip("Bond-line reading:", "every line end and corner is a carbon carrying enough hydrogens to make four bonds; only hetero-atoms (O, N, Cl…) are written in.")))
    s.append(card(2, "Nomenclature, isomerism and electronic effects", "292 to 303",
        do("\U0001F524", "Naming compounds and how electrons shift."),
        answers((("How do you build an IUPAC name?", "pick the " + key("longest chain") + " with the principal group, number for the " + key("lowest locants") + ", then add prefixes (substituents, alphabetical) + root + suffix (the functional group)"),
                 ("What is structural isomerism?", "same molecular formula, different connectivity — " + key("chain, position, functional-group and metamerism") + " are its kinds"),
                 ("What is the inductive effect?", "a permanent " + key("shift of σ-bond electrons") + " along a chain; electron-withdrawing groups show −I and alkyl groups show +I"),
                 ("What are resonance and hyperconjugation?", key("resonance") + " spreads π/lone-pair electrons over several structures for extra stability; " + key("hyperconjugation") + " is the overlap of a C–H σ bond with an adjacent empty/π orbital (σ–π)"),
                 ("What is the electromeric effect?", "a " + key("temporary, complete") + " shift of a π-bond pair to one atom, happening only in the presence of an " + key("attacking reagent")))),
        tip("Why carbocation stability rises 3° > 2° > 1°:", "more alkyl groups donate electrons by +I and hyperconjugation, spreading the positive charge — the reason (CH₃)₃C⁺ is the most stable.")))
    s.append(card(3, "Mechanisms, intermediates and purification", "298 to 310",
        do("\U0001F9EA", "How reactions happen and how we purify products."),
        answers((("What are electrophiles and nucleophiles?", "an " + key("electrophile") + " is electron-poor and accepts an electron pair (H⁺, NO₂⁺, carbocations); a " + key("nucleophile") + " is electron-rich and donates one (OH⁻, CN⁻, NH₃)"),
                 ("How can a covalent bond break?", key("homolysis") + " gives two free radicals (one electron each); " + key("heterolysis") + " gives ions — a carbocation and an anion, or a carbanion"),
                 ("Name the common reaction types.", key("substitution, addition, elimination") + " and " + key("rearrangement")),
                 ("Which methods purify organic solids and liquids?", key("crystallisation") + " (differential solubility), " + key("sublimation") + ", " + key("distillation") + " (differing boiling points) and " + key("chromatography") + " (differing adsorption/partition)"),
                 ("What is Lassaigne's (sodium fusion) test for?", "fusing the compound with sodium turns N, S and halogens into " + key("ionic NaCN, Na₂S, NaX") + " that water-soluble tests can then detect"))),
        tip("Kjeldahl and Dumas:", "both estimate nitrogen — Dumas measures the N₂ volume set free, while Kjeldahl traps the NH₃ (from N) in standard acid and back-titrates it.")))
    s.append(card(4, "Exercises 8.1 to 8.17 (naming, groups, effects)", "292 to 293",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("8.1 Hybridisation of each carbon.", "CH₂=C=O " + key("sp², sp") + "; CH₃CH=CH₂ " + key("sp³, sp², sp²") + "; (CH₃)₂CO " + key("sp³, sp², sp³") + "; CH₂=CHCN " + key("sp², sp², sp") + "; C₆H₆ all " + key("sp²")),
                 ("8.4 IUPAC names from the bond-line figures.", "(a) " + key("propylbenzene") + "; (b) " + key("3-methylpentanenitrile") + "; (c) " + key("2,4-dimethylhexane") + "; (d) " + key("3-bromo-3-chloroheptane") + "; (e) " + key("3-chloropropanal") + "; (f) " + key("2,2-dichloroethanol")),
                 ("8.5 Which IUPAC name is correct?", "(a) " + key("2,2-dimethylpentane") + "; (b) " + key("2,4,7-trimethyloctane") + " (lower locants); (c) " + key("2-chloro-4-methylpentane") + "; (d) " + key("but-3-yn-1-ol") + " (the –OH gets the lowest number and the suffix)"),
                 ("8.8 Identify the functional groups.", "(a) " + key("aldehyde, phenol (–OH) and ether (–OMe)") + "; (b) " + key("primary amino, ester and a tertiary amine") + " (procaine); (c) a " + key("nitro group and a C=C double bond")),
                 ("8.9 O₂NCH₂CH₂O⁻ or CH₃CH₂O⁻ — more stable?", key("O₂NCH₂CH₂O⁻") + " — the electron-withdrawing nitro group (−I) spreads the negative charge and stabilises the anion"),
                 ("8.10 Why are alkyl groups electron donors to a π system?", "through " + key("hyperconjugation") + " (and their +I effect) they push electron density into the π system"),
                 ("8.13 Nucleophile or electrophile (bold reagent)?", "(a) HO⁻ " + key("nucleophile") + "; (b) ⁻CN " + key("nucleophile") + "; (c) CH₃C⁺O " + key("electrophile")),
                 ("8.14 Classify the reactions.", "(a) " + key("nucleophilic substitution") + "; (b) " + key("electrophilic addition") + "; (c) " + key("elimination") + "; (d) " + key("nucleophilic substitution with rearrangement")),
                 ("8.17 Which electron effect explains the acidity order?", "the " + key("inductive effect") + " — (a) more Cl (−I) makes Cl₃CCOOH the strongest; (b) more alkyl groups (+I) make (CH₃)₃CCOOH the weakest"))),
        tip("8.11 and 8.15:", own("8.11 — draw the resonance structures with curved arrows in your book (e.g. phenol spreads the O lone pair into the ring). 8.15 — compare each pair: (a) are position/chain structural isomers, (b) are geometrical (cis-trans) isomers, (c) are resonance contributors."))))
    s.append(card(5, "Exercises 8.18 to 8.40 (techniques, numericals, MCQs)", "293 to 294",
        do("\U0001F4DD", "More worked answers."),
        answers((("8.25 Why add HNO₃ before AgNO₃ when testing halogens?", "the sodium extract also holds " + key("NaCN and Na₂S") + "; boiling with HNO₃ destroys them so they do not give false silver precipitates"),
                 ("8.29 Will CCl₄ give a white AgCl precipitate with AgNO₃?", key("No") + " — CCl₄ is covalent and does not ionise, so there are no free Cl⁻ ions to react"),
                 ("8.32 69%% C, 4.8%% H, rest O; 0.20 g burnt — mass of CO₂ and H₂O.", "C = 0.138 g → CO₂ = 0.138 × 44/12 = " + key("0.506 g") + "; H = 0.0096 g → H₂O = 0.0096 × 9 = " + key("0.0864 g")),
                 ("8.33 Kjeldahl: NH₃ into 50 mL 0.5 M H₂SO₄, residue needs 60 mL 0.5 M NaOH; %%N in 0.50 g.", "acid = 50 meq, NaOH = 30 meq, so N used 20 meq = 0.28 g; %%N = 0.28/0.50 × 100 = " + key("56%%")),
                 ("8.34 0.3780 g chloro compound → 0.5740 g AgCl; %%Cl.", "%%Cl = (35.5/143.5) × (0.5740/0.3780) × 100 = " + key("37.6%%")),
                 ("8.35 0.468 g sulphur compound → 0.668 g BaSO₄; %%S.", "%%S = (32/233) × (0.668/0.468) × 100 = " + key("19.6%%")),
                 ("8.36 Hybrid orbitals forming the C₂–C₃ bond in CH₂=CH–CH₂–CH₂–C≡CH.", "C₂ is sp² and C₃ is sp³, so " + key("(c) sp²–sp³")),
                 ("8.37 Prussian blue in Lassaigne's test forms…", key("(b) Fe₄[Fe(CN)₆]₃")),
                 ("8.38 Most stable carbocation.", key("(b) (CH₃)₃C⁺") + " — tertiary, most stabilised by +I and hyperconjugation"),
                 ("8.39 Best modern technique for isolation and purification.", key("(d) chromatography")),
                 ("8.40 CH₃CH₂I + KOH(aq) → CH₃CH₂OH + KI is…", key("(b) nucleophilic substitution")))),
        tip("8.16 bond cleavages:", own("draw the curved arrows yourself — (a) homolysis giving two free radicals (CH₃O·); (b) heterolysis, a carbanion; (c) heterolysis giving a (CH₃)₃C⁺ carbocation and Br⁻; (d) the ring attacks the electrophile E⁺ to give a carbocation (arenium) intermediate."))))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Hydrocarbons (Unit 9)
def ch3():
    s = []
    s.append(card(1, "Alkanes — preparation, reactions, conformations", "295 to 305",
        do("\U0001F6E2️", "The saturated hydrocarbons."),
        answers((("What are alkanes and how are they made?", "saturated open-chain hydrocarbons, CₙH₂ₙ₊₂; made by " + key("hydrogenation of alkenes/alkynes") + ", " + key("Wurtz reaction") + " (R–X + Na) and reduction of alkyl halides"),
                 ("What is the chief reaction of alkanes?", key("free-radical substitution") + " — e.g. chlorination of methane in sunlight proceeds by initiation, propagation and termination steps"),
                 ("How does chain branching affect boiling point?", "more branching makes the molecule more " + key("compact") + ", lowering the surface area and van der Waals forces, so the " + key("boiling point falls")),
                 ("What are the conformations of ethane?", "endless arrangements from rotation about the C–C σ bond; the " + key("staggered") + " form (H atoms farthest apart) is more stable than the " + key("eclipsed") + " form"),
                 ("What is aromatisation?", "n-hexane over Cr₂O₃/V₂O₅ at high T and p cyclises and dehydrogenates to " + key("benzene") + " (reforming)"))),
        tip("Why Wurtz fails for odd carbons:", "it couples two alkyl groups, so it gives only even-carbon chains cleanly; mixing two different halides gives a messy mixture of three alkanes.")))
    s.append(card(2, "Alkenes and alkynes — addition and Markovnikov", "307 to 320",
        do("\U0001F517", "The unsaturated hydrocarbons."),
        answers((("What is the typical reaction of alkenes and alkynes?", key("electrophilic addition") + " across the multiple bond — of H₂, X₂, HX, H₂O (acid) and the like"),
                 ("State Markovnikov's rule.", "on adding HX to an unsymmetrical alkene, the " + key("hydrogen adds to the carbon with more hydrogens") + " and the halogen to the more substituted carbon (via the more stable carbocation)"),
                 ("What is the peroxide (anti-Markovnikov) effect?", "with HBr and a " + key("peroxide") + ", addition is reversed (free-radical) — Br adds to the carbon with more H; it works only for HBr"),
                 ("What is ozonolysis used for?", "it cleaves C=C to " + key("two carbonyl") + " fragments, locating the double bond; a =CH– gives an aldehyde and a =C< gives a ketone"),
                 ("Why are terminal alkynes weakly acidic?", "the " + key("sp carbon") + " (50%% s-character) holds its electrons tightly, so ≡C–H can lose H⁺ to form metal acetylides"))),
        tip("Geometrical isomerism:", "restricted rotation about C=C gives cis and trans alkenes; cis usually has the higher boiling point (polar, larger surface contact) and trans the higher melting point.")))
    s.append(card(3, "Aromatic hydrocarbons and aromaticity", "320 to 326",
        do("\U0001F48D", "Benzene and aromatic character."),
        answers((("Why is benzene so stable despite three double bonds?", "its six π electrons are " + key("delocalised") + " over the ring (resonance), giving extra " + key("resonance stabilisation") + " energy"),
                 ("State the conditions for aromaticity.", "the ring must be " + key("planar, cyclic, fully conjugated") + " and obey " + key("Hückel's (4n+2)π") + " electron rule"),
                 ("What is the characteristic reaction of benzene?", key("electrophilic substitution") + " — nitration, halogenation, sulphonation, Friedel–Crafts alkylation and acylation"),
                 ("Why electrophilic, not nucleophilic, substitution?", "the π cloud is " + key("electron-rich") + ", so it attracts electrophiles and repels nucleophiles"),
                 ("How do substituents direct further substitution?", key("activating groups") + " (–CH₃, –OH, –NH₂) are o/p-directing; " + key("deactivating groups") + " (–NO₂, –COOH, –X) are mostly m-directing (halogens are o/p but deactivating)"))),
        tip("Carcinogens:", "some fused polynuclear aromatic hydrocarbons (e.g. benzpyrene from burning tobacco/coal) are carcinogenic.")))
    s.append(card(4, "Exercises 9.1 to 9.9 (naming, ozonolysis, combustion)", "326 to 327",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("9.1 Why does ethane form during chlorination of methane?", "two " + key("methyl radicals") + " (·CH₃), made in the propagation steps, combine in a termination step: ·CH₃ + ·CH₃ → " + key("C₂H₆")),
                 ("9.2 IUPAC names.", "(a) " + key("2-methylbut-2-ene") + "; (b) " + key("pent-1-en-3-yne") + "; (c) " + key("buta-1,3-diene") + "; (d) " + key("4-phenylbut-1-ene") + "; (e) " + key("2-methylphenol (o-cresol)") + "; (f) " + key("5-(2-methylpropyl)decane") + "; (g) " + key("4-ethyldeca-1,5,8-triene")),
                 ("9.3 Isomers with the stated multiple bond.", "(a) C₄H₈: " + key("but-1-ene, but-2-ene, 2-methylprop-1-ene") + "; (b) C₅H₈: " + key("pent-1-yne, pent-2-yne, 3-methylbut-1-yne")),
                 ("9.4 Ozonolysis products.", "(i) pent-2-ene → " + key("ethanal + propanal") + "; (ii) 3,4-dimethylhept-3-ene → " + key("butan-2-one + pentan-2-one") + "; (iii) 2-ethylbut-1-ene → " + key("methanal + pentan-3-one") + "; (iv) 1-phenylbut-1-ene → " + key("benzaldehyde + propanal")),
                 ("9.5 Alkene A gives ethanal + pentan-3-one.", "A = CH₃CH=C(C₂H₅)₂, i.e. " + key("3-ethylpent-2-ene")),
                 ("9.6 A has 3 C–C σ, 8 C–H σ, 1 C–C π; ozonolysis → 2 mol of a 44 u aldehyde.", "the aldehyde is ethanal, so A = CH₃CH=CHCH₃ = " + key("but-2-ene")),
                 ("9.7 Propanal and pentan-3-one are the products — the alkene?", key("CH₃CH₂CH=C(C₂H₅)₂") + " (3-ethylhex-3-ene)"),
                 ("9.8 Combustion equations.", "(i) 2C₄H₁₀ + 13O₂ → " + key("8CO₂ + 10H₂O") + "; (ii) C₅H₁₀ + 15/2 O₂ → 5CO₂ + 5H₂O; (iii) C₆H₁₀ + 17/2 O₂ → 6CO₂ + 5H₂O; (iv) C₇H₈ + 9O₂ → 7CO₂ + 4H₂O"))),
        tip("9.9 cis / trans hex-2-ene:", own("draw both forms in your book — in cis-hex-2-ene the two alkyl groups are on the same side, in trans they are on opposite sides; cis has the higher boiling point because it is slightly polar."))))
    s.append(card(5, "Exercises 9.10 to 9.25 (aromaticity, conversions)", "327",
        do("\U0001F4DD", "More worked answers."),
        answers((("9.11 Conditions for a system to be aromatic.", "planar, cyclic, fully " + key("conjugated") + ", with " + key("(4n+2)π") + " delocalised electrons (Hückel's rule)"),
                 ("9.14 Alkane H₃C–CH₂–C(CH₃)₂–CH₂–CH(CH₃)₂ — classify the carbons.", key("primary (5)") + " CH₃ groups with 3 H each; " + key("secondary (2)") + " CH₂ with 2 H; one " + key("tertiary CH") + " with 1 H; one " + key("quaternary C") + " with 0 H"),
                 ("9.15 Effect of branching on boiling point.", "it " + key("lowers") + " the boiling point (more compact shape, weaker van der Waals forces)"),
                 ("9.16 HBr + propene with/without peroxide.", "without peroxide → " + key("2-bromopropane") + " (Markovnikov, ionic); with benzoyl peroxide → " + key("1-bromopropane") + " (anti-Markovnikov, free-radical peroxide effect)"),
                 ("9.18 Order of acidic behaviour.", key("ethyne > benzene > n-hexane") + " — more s-character in the C–H bond (sp > sp² > sp³) makes H more acidic"),
                 ("9.20 Convert to benzene.", "(i) ethyne → " + key("cyclic trimerisation (red-hot Cu tube)") + "; (ii) ethene → polymerise/aromatise; (iii) n-hexane → " + key("aromatisation over Cr₂O₃") + " with loss of H₂"),
                 ("9.21 Alkenes that hydrogenate to 2-methylbutane.", key("2-methylbut-1-ene, 3-methylbut-1-ene and 2-methylbut-2-ene")),
                 ("9.23 Which nitrates most easily — benzene, m-dinitrobenzene, toluene?", key("toluene") + " — the –CH₃ group is activating (electron-donating), while the two –NO₂ groups strongly deactivate the ring"),
                 ("9.25 Why avoid Wurtz for odd-carbon alkanes?", "it joins two alkyl groups, so only " + key("even-carbon") + " chains come out pure; e.g. making propane this way gives ethane, butane and propane mixed"))),
        tip("9.10 and 9.19:", "benzene is extraordinarily stable because its π electrons are delocalised (resonance); its electron-rich ring attracts electrophiles, so it favours electrophilic substitution and resists nucleophilic attack.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Redox Reactions.pdf",
         title="Redox Reactions",
         unit="Chemistry Part II &middot; Redox Reactions", build=ch1),
    dict(number=2, file="02 - Organic Chemistry – Some Basic Principles and Techniques.pdf",
         title="Organic Chemistry – Some Basic Principles and Techniques",
         unit="Chemistry Part II &middot; Organic Chemistry: Basic Principles", build=ch2),
    dict(number=3, file="03 - Hydrocarbons.pdf",
         title="Hydrocarbons",
         unit="Chemistry Part II &middot; Hydrocarbons", build=ch3),
]

SOLUTIONS = CHAPTERS
