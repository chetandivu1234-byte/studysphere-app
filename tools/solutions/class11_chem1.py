"""Class 11 Chemistry — "Chemistry Part I" (English): worked solution cards.

Same house style as the other StudySphere modules. Every answer is grounded in
the official NCERT pages (kech101-kech106, Reprint 2026-27) that were downloaded
and read. The chapter text and the end-of-chapter Exercises are the source of
truth. Numericals are worked and checked; items that call for a diagram,
derivation, model drawing or a student's own reasoning are marked own(...)
rather than inventing a figure.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Nature of matter and the laws of combination", "3 to 14",
        do("\U0001F9EA", "The key ideas of the chapter."),
        answers((("What is matter, and how is it classified physically and chemically?", "anything with " + key("mass") + " that occupies space; physically it is " + key("solid, liquid or gas") + ", and chemically a " + key("pure substance (element or compound)") + " or a " + key("mixture")),
                 ("How do an element, a compound and a mixture differ?", "an " + key("element") + " has one kind of atom; a " + key("compound") + " has elements combined in a fixed ratio with new properties; a " + key("mixture") + " keeps its components' properties in any ratio"),
                 ("State the law of conservation of mass and the law of definite proportions.", key("mass is neither created nor destroyed") + " in a chemical reaction; and a given compound always has the " + key("same elements in the same fixed proportion") + " by mass"),
                 ("State the law of multiple proportions and Gay-Lussac's law.", "when two elements form more than one compound, the masses of one combining with a fixed mass of the other are in a " + key("simple whole-number ratio") + "; gases react in " + key("simple volume ratios") + " at the same T and p"),
                 ("What are the postulates of Dalton's atomic theory?", "matter is made of indivisible " + key("atoms") + "; atoms of an element are identical in mass; atoms " + key("combine in whole-number ratios") + "; and atoms are neither created nor destroyed in a reaction"))),
        tip("Precision vs accuracy:", "accuracy is how close a reading is to the true value; precision is how close repeated readings are to one another. Significant figures carry the certainty of a measurement.")))
    s.append(card(2, "Mole concept, molar mass and concentration", "14 to 24",
        do("⚖️", "The quantitative tools of chemistry."),
        answers((("What is one mole and the Avogadro constant?", "a mole is the amount containing " + key("6.022 × 10²³") + " entities (the Avogadro constant, Nₐ); the mass of one mole in grams is the " + key("molar mass")),
                 ("How are empirical and molecular formulae related?", "the " + key("empirical formula") + " gives the simplest whole-number ratio of atoms; the " + key("molecular formula") + " is a whole-number multiple n of it, where n = molar mass ÷ empirical formula mass"),
                 ("What is a limiting reagent?", "the reactant that is " + key("completely consumed first") + " and so decides the maximum amount of product formed"),
                 ("Define molarity, molality, mole fraction and mass per cent.", key("molarity") + " = moles of solute per litre of solution; " + key("molality") + " = moles of solute per kg of solvent; " + key("mole fraction") + " = moles of a component ÷ total moles; " + key("mass per cent") + " = mass of a component ÷ total mass × 100"),
                 ("Why is molality preferred over molarity for careful work?", key("molality") + " uses mass, which does not change with temperature, whereas " + key("molarity") + " uses volume, which expands or contracts when heated"))),
        tip("Stoichiometry:", "a balanced equation gives the mole ratio of reactants and products, so a measured amount of one substance fixes the amounts of all the others.")))
    s.append(card(3, "Exercises 1.1 to 1.13 (worked)", "25 to 26",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("1.1 Molar mass of (i) H₂O (ii) CO₂ (iii) CH₄.", "(i) " + key("18.02 g mol⁻¹") + "; (ii) " + key("44.01 g mol⁻¹") + "; (iii) " + key("16.04 g mol⁻¹")),
                 ("1.2 Mass per cent of each element in Na₂SO₄ (M = 142.04).", key("Na 32.37%%") + ", " + key("S 22.57%%") + ", " + key("O 45.06%%")),
                 ("1.3 Empirical formula of an iron oxide with 69.9%% Fe and 30.1%% O.", "Fe 69.9/55.85 = 1.25, O 30.1/16 = 1.88; ratio 1 : 1.5 = 2 : 3, so " + key("Fe₂O₃")),
                 ("1.4 CO₂ from (i) 1 mol C in air (ii) 1 mol C in 16 g O₂ (iii) 2 mol C in 16 g O₂.", "C + O₂ → CO₂. (i) " + key("44 g") + "; (ii) O₂ (0.5 mol) limits → " + key("22 g") + "; (iii) O₂ again limits → " + key("22 g")),
                 ("1.5 Mass of CH₃COONa for 500 mL of 0.375 M (M = 82.0245).", "moles = 0.375 × 0.5 = 0.1875; mass = 0.1875 × 82.0245 = " + key("15.38 g")),
                 ("1.6 Molarity of HNO₃: density 1.41 g mL⁻¹, 69%% by mass.", "1 L = 1410 g, HNO₃ = 972.9 g, moles = 972.9/63 = " + key("15.44 mol L⁻¹")),
                 ("1.7 Copper obtainable from 100 g CuSO₄ (M = 159.5).", "100 × 63.5/159.5 = " + key("39.81 g Cu")),
                 ("1.9 Average atomic mass of Cl from ³⁵Cl (34.9689, 75.77%%) and ³⁷Cl (36.9659, 24.23%%).", "34.9689×0.7577 + 36.9659×0.2423 = " + key("35.45 u")),
                 ("1.10 In 3 mol ethane C₂H₆: (i) mol C (ii) mol H (iii) molecules.", "(i) " + key("6 mol C") + "; (ii) " + key("18 mol H") + "; (iii) " + key("1.81 × 10²⁴ molecules")),
                 ("1.11 Molarity of sugar C₁₂H₂₂O₁₁: 20 g in 2 L (M = 342).", "20/342 = 0.0585 mol in 2 L = " + key("0.0293 mol L⁻¹")),
                 ("1.12 Volume of methanol (d = 0.793 kg L⁻¹) for 2.5 L of 0.25 M.", "moles = 0.625, mass = 20 g = 0.020 kg, V = 0.020/0.793 = " + key("0.0252 L (25.2 mL)")),
                 ("1.13 Air mass 1034 g cm⁻²; pressure in pascal.", "F = 1.034 × 9.8 = 10.13 N over 10⁻⁴ m² → P = " + key("1.01 × 10⁵ Pa")))),
        tip("1.8 is the same oxide as 1.3:", "69.9%% Fe and 30.1%% O again give the formula Fe₂O₃ as the molecular formula of the oxide.")))
    s.append(card(4, "Exercises 1.17 to 1.36 (worked)", "26 to 28",
        do("\U0001F4DD", "More worked answers."),
        answers((("1.17 Chloroform 15 ppm by mass: (i) per cent (ii) molality (M = 119.5).", "(i) " + key("1.5 × 10⁻³ %%") + "; (ii) 15 g/119.5 in 10⁶ g water = " + key("1.25 × 10⁻⁴ m")),
                 ("1.21(a) N₂/O₂ data — which law is obeyed?", "for a fixed mass of N₂ the O₂ masses are in a simple whole-number ratio (2 : 4 : 2 : 5), so the " + key("Law of Multiple Proportions")),
                 ("1.22 Distance light travels in 2.00 ns at 3.0 × 10⁸ m s⁻¹.", "3.0×10⁸ × 2.00×10⁻⁹ = " + key("0.600 m")),
                 ("1.23 Limiting reagent in A + B₂ → AB₂.", "(i) " + key("B₂") + "; (ii) " + key("A") + "; (iii) " + key("none (stoichiometric)") + "; (iv) " + key("B₂") + "; (v) " + key("A")),
                 ("1.24 N₂ + 3H₂ → 2NH₃ from 2.00×10³ g N₂ and 1.00×10³ g H₂.", "N₂ (71.4 mol) limits; NH₃ = " + key("2.43 × 10³ g") + "; H₂ remains, " + key("571.4 g") + " unreacted"),
                 ("1.26 10 vol H₂ + 5 vol O₂ → water vapour?", "2H₂ + O₂ → 2H₂O, so " + key("10 volumes") + " of water vapour (Gay-Lussac)"),
                 ("1.28 Which 1 g sample has the most atoms: Au, Na, Li, Cl₂?", key("1 g Li") + " — lightest molar mass, so the most atoms"),
                 ("1.29 Molarity of ethanol, mole fraction 0.040 (dₒₗₗ water = 1).", "0.040 mol ethanol with 0.96 mol water (17.28 g ≈ 17.28 mL) → " + key("≈ 2.31 mol L⁻¹")),
                 ("1.30 Mass of one ¹²C atom.", "12/(6.022×10²³) = " + key("1.99 × 10⁻²³ g")),
                 ("1.33 Atoms in (i) 52 mol Ar (ii) 52 u He (iii) 52 g He.", "(i) " + key("3.13 × 10²⁵") + "; (ii) " + key("13 atoms") + "; (iii) " + key("7.83 × 10²⁴")),
                 ("1.34 C–H fuel: 3.38 g CO₂, 0.690 g H₂O; 10.0 L at STP weighs 11.6 g.", "C : H = 1 : 1 → empirical " + key("CH") + "; M = 11.6/(10/22.4) ≈ 26 → " + key("C₂H₂")),
                 ("1.35 CaCO₃ to react with 25 mL of 0.75 M HCl.", "CaCO₃ + 2HCl; moles HCl = 0.01875, CaCO₃ = 0.009375 × 100 = " + key("0.94 g")),
                 ("1.36 HCl reacting with 5.0 g MnO₂ (4HCl + MnO₂).", "MnO₂ = 5/86.9 = 0.0575 mol; HCl = 4× = 0.230 mol × 36.5 = " + key("8.4 g")))),
        tip("1.18-1.20 (significant figures):", "0.0048 = 4.8×10⁻³; sig figs: 0.0025 → 2, 208 → 3, 5005 → 4, 500.0 → 4; rounding 34.216 → 34.2, 0.04597 → 0.0460, 2808 → 2.81×10³.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Sub-atomic particles and early atomic models", "33 to 48",
        do("⚛️", "The key ideas of the chapter."),
        answers((("Name the three fundamental sub-atomic particles with their charge and mass.", "the " + key("electron") + " (−1, 9.11×10⁻³¹ kg), the " + key("proton") + " (+1, 1.67×10⁻²⁷ kg) and the " + key("neutron") + " (0, ≈ proton mass)"),
                 ("What do the atomic number Z and mass number A tell us?", "Z is the number of " + key("protons") + " (and of electrons in a neutral atom); A is the total number of " + key("protons + neutrons")),
                 ("What did Rutherford's α-scattering experiment show?", "the atom is mostly " + key("empty space") + " with a tiny, dense, positively charged " + key("nucleus") + " at its centre, around which electrons move"),
                 ("What was the key success and failure of Bohr's model?", "it explained the " + key("line spectrum of hydrogen") + " and quantised energy levels (Eₙ = −2.18×10⁻¹⁸/n² J), but it failed for " + key("multi-electron atoms") + " and ignored wave-particle duality"),
                 ("State Planck's quantum idea and the photoelectric effect.", "energy is absorbed or emitted in " + key("quanta, E = hν") + "; light ejects electrons from a metal only above a " + key("threshold frequency") + ", proving light's particle (photon) nature"))),
        tip("Spectral series of hydrogen:", "Lyman (UV) ends at n=1, Balmer (visible) at n=2, Paschen (IR) at n=3; the wavenumber follows the Rydberg relation.")))
    s.append(card(2, "Quantum model, orbitals and configuration", "48 to 67",
        do("\U0001F300", "The quantum-mechanical atom."),
        answers((("What are the four quantum numbers?", key("n") + " (shell, size/energy), " + key("l") + " (subshell/shape, 0..n−1), " + key("mₗ") + " (orbital orientation, −l..+l) and " + key("mₛ") + " (spin, ±½)"),
                 ("What do the de Broglie relation and Heisenberg principle say?", "every particle has a wavelength " + key("λ = h/mv") + "; and the position and momentum of an electron cannot both be known exactly (" + key("Δx·Δp ≥ h/4π") + ")"),
                 ("How many orbitals and electrons can a shell n hold?", key("n² orbitals") + " and a maximum of " + key("2n² electrons")),
                 ("State the Aufbau principle, Pauli exclusion and Hund's rule.", "fill orbitals in order of " + key("increasing (n+l)") + "; no two electrons share all four quantum numbers (so an orbital holds " + key("2 with opposite spin") + "); and degenerate orbitals fill " + key("singly first")),
                 ("Why are half-filled and fully-filled subshells extra stable?", "they give " + key("symmetrical distribution") + " and maximum " + key("exchange energy") + " — the reason Cr is [Ar]3d⁵ 4s¹ and Cu is [Ar]3d¹⁰ 4s¹"))),
        tip("Shapes of orbitals:", "an s orbital is spherical; the three p orbitals are dumb-bell shaped along x, y, z; a node is a region of zero probability (an s orbital of shell n has n−1 nodes).")))
    s.append(card(3, "Exercises 2.1 to 2.21 (worked numericals)", "69 to 70",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("2.1 (i) Electrons that weigh 1 g (ii) mass and charge of 1 mol electrons.", "(i) 1/(9.11×10⁻²⁸ g) = " + key("1.098 × 10²⁷") + "; (ii) mass " + key("5.48 × 10⁻⁴ g") + ", charge " + key("9.65 × 10⁴ C")),
                 ("2.2(i) Total electrons in one mole of methane CH₄.", "10 electrons per molecule × Nₐ = " + key("6.022 × 10²⁴")),
                 ("2.4 Complete symbol for (i) Z=17, A=35 (ii) Z=92, A=233 (iii) Z=4, A=9.", "(i) " + key("³⁵₁₇Cl") + "; (ii) " + key("²³³₉₂U") + "; (iii) " + key("⁹₄Be")),
                 ("2.5 Sodium light λ = 580 nm: frequency and wavenumber.", "ν = c/λ = " + key("5.17 × 10¹⁴ Hz") + "; wavenumber = 1/λ = " + key("1.72 × 10⁶ m⁻¹")),
                 ("2.6 Photon energy for (i) ν = 3×10¹⁵ Hz (ii) λ = 0.50 Å.", "(i) hν = " + key("1.99 × 10⁻¹⁸ J") + "; (ii) hc/λ = " + key("3.98 × 10⁻¹⁵ J")),
                 ("2.8 Photons of λ = 4000 pm giving 1 J.", "E per photon = hc/λ = 4.97×10⁻¹⁷ J → 1/E = " + key("2.012 × 10¹⁶ photons")),
                 ("2.10 Ionisation energy of Na if λ = 242 nm just ionises it.", "E = Nₐhc/λ = " + key("494 kJ mol⁻¹")),
                 ("2.11 25 W bulb, λ = 0.57 µm: quanta per second.", "E per photon = 3.49×10⁻¹⁹ J; rate = 25/E = " + key("7.16 × 10¹⁹ s⁻¹")),
                 ("2.13 λ emitted for H electron n = 4 → n = 2.", "Balmer line; ν̄ = 1.097×10⁷(1/4 − 1/16) → λ = " + key("486 nm")),
                 ("2.15 Maximum emission lines when H electron in n = 6 drops to ground.", "n(n−1)/2 = 6×5/2 = " + key("15 lines")),
                 ("2.16 (i) Energy of fifth orbit of H (ii) radius of fifth orbit.", "(i) −2.18×10⁻¹⁸/25 = " + key("−8.72 × 10⁻²⁰ J") + "; (ii) 52.9×25 pm = " + key("1.32 nm")),
                 ("2.20 de Broglie λ of an electron at 2.05×10⁷ m s⁻¹.", "λ = h/mv = " + key("3.55 × 10⁻¹¹ m")))),
        tip("2.18 / 2.19:", "the energy to remove an electron from level n of H is +2.18×10⁻¹⁸/n² J; the ground-state ionisation energy (n=1) is the largest, 2.18×10⁻¹⁸ J per atom.")))
    s.append(card(4, "Exercises 2.22 to 2.67 (worked conceptual)", "70 to 73",
        do("\U0001F4DD", "More worked answers."),
        answers((("2.22 Which are isoelectronic: Na⁺, K⁺, Mg²⁺, Ca²⁺, S²⁻, Ar?", "with 18 electrons: " + key("K⁺, Ca²⁺, S²⁻ and Ar") + "; separately Na⁺ and Mg²⁺ both have 10"),
                 ("2.23(i) Electronic configurations of H⁻, Na⁺, O²⁻, F⁻.", "all become " + key("noble-gas like") + ": H⁻ = 1s² (He); Na⁺, O²⁻, F⁻ all = 1s² 2s² 2p⁶ (Ne)"),
                 ("2.24 Lowest n that allows g orbitals (l = 4).", "l can be up to n−1, so need n − 1 ≥ 4 → " + key("n = 5")),
                 ("2.25 An electron in a 3d orbital: possible n, l, mₗ.", key("n = 3, l = 2") + ", mₗ = " + key("−2, −1, 0, +1, +2")),
                 ("2.26 Atom with 29 electrons and 35 neutrons: protons and configuration.", "protons = " + key("29 (Cu)") + "; config " + key("[Ar] 3d¹⁰ 4s¹")),
                 ("2.28(iii) Which orbitals are possible: 1p, 2s, 2p, 3f?", "possible: " + key("2s and 2p") + "; impossible: 1p and 3f (no p in n=1, no f in n=3)"),
                 ("2.30 Which quantum-number sets are not allowed?", "not allowed: " + key("(a) n=0") + " and " + key("(c) n=1, l=1") + " and " + key("(e) n=3, l=3") + " — each breaks l < n"),
                 ("2.33 H transition matching the n=4→n=2 Balmer line of He⁺.", "He⁺ (Z=2) scales by Z²; the match in H is the transition " + key("n = 2 → n = 1")),
                 ("2.34 Energy for He⁺(g) → He²⁺(g) + e⁻.", "IE scales as Z²: 4 × 2.18×10⁻¹⁸ = " + key("8.72 × 10⁻¹⁸ J atom⁻¹")),
                 ("2.45 Increasing order of frequency of the radiations.", key("FM radio < microwave < amber light < X-rays < cosmic rays")),
                 ("2.66 Unpaired electrons in P, Si, Cr, Fe, Kr.", "P " + key("3") + ", Si " + key("2") + ", Cr " + key("6") + ", Fe " + key("4") + ", Kr " + key("0")),
                 ("2.67 (a) Subshells for n = 4 (b) electrons with mₛ = −½.", "(a) " + key("4 subshells") + " (4s, 4p, 4d, 4f); (b) half of 32 = " + key("16 electrons")))),
        own("2.32 (circumference of a Bohr orbit = n × de Broglie wavelength) is a short derivation: start from Bohr's condition mvr = nh/2π, so 2πr = nh/mv = nλ. Write out the two lines in your book to show the orbit holds a whole number of electron waves.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Organisation of the modern periodic table", "81 to 90",
        do("\U0001F4CA", "The key ideas of the chapter."),
        answers((("State the modern periodic law and its basis.", "the properties of elements are a " + key("periodic function of their atomic number") + " (Z), not atomic mass — it corrects the anomalies of Mendeleev's table"),
                 ("How many periods and groups are there, and what do they mean?", "7 " + key("periods") + " (rows = principal quantum number n) and 18 " + key("groups") + " (columns = similar outer electronic configuration)"),
                 ("How is the table divided into blocks?", "the " + key("s, p, d and f blocks") + ", named after the subshell that receives the last electron"),
                 ("Why do elements in the same group behave alike?", "they have the " + key("same number of valence electrons") + " in the same kind of outer subshell"),
                 ("Why should the 6th period have 32 elements?", "the subshells filling are 6s, 4f, 5d, 6p = 2 + 14 + 10 + 6 = " + key("32 electrons / elements")))),
        tip("Naming by Z:", "very heavy elements first get an IUPAC name from the digits of Z (e.g. Z=114 was ununquadium) before a permanent name; the element at Z=114 sits in period 7, group 14.")))
    s.append(card(2, "Periodic trends in properties", "90 to 99",
        do("\U0001F4C9", "How properties change across and down."),
        answers((("How does atomic radius vary across a period and down a group?", key("decreases") + " across a period (nuclear charge rises) and " + key("increases") + " down a group (a new shell is added)"),
                 ("Why is a cation smaller and an anion larger than its parent atom?", "a " + key("cation") + " loses electrons (fewer shells / higher effective charge); an " + key("anion") + " gains electrons, increasing repulsion and size"),
                 ("How do ionisation enthalpy and electron gain enthalpy trend?", "ionisation enthalpy " + key("increases") + " across a period and " + key("decreases") + " down a group; electron gain enthalpy becomes " + key("more negative") + " across a period"),
                 ("What is electronegativity, and how does it differ from electron gain enthalpy?", key("electronegativity") + " is the tendency of a bonded atom to attract shared electrons (a relative scale); electron gain enthalpy is a " + key("measurable energy") + " for an isolated gaseous atom"),
                 ("How do metallic and non-metallic character trend?", key("metallic character") + " decreases across a period and increases down a group; " + key("non-metallic character") + " does the reverse"))),
        tip("Exceptions to read:", "Be > B and N > O in ionisation enthalpy because filled 2s and half-filled 2p³ are extra stable; Cl has a more negative electron gain enthalpy than F due to F's small, crowded 2p shell.")))
    s.append(card(3, "Exercises 3.5 to 3.16 (worked)", "96 to 97",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("3.5 Period and group of the element with Z = 114.", key("Period 7, Group 14")),
                 ("3.6 Atomic number of the element in period 3, group 17.", "chlorine, " + key("Z = 17")),
                 ("3.11 Isoelectronic species for (i) F⁻ (ii) Ar (iii) Mg²⁺ (iv) Rb⁺.", "(i) " + key("Ne / Na⁺ / O²⁻") + "; (ii) " + key("K⁺ / Ca²⁺ / Cl⁻") + "; (iii) " + key("Ne / Na⁺") + "; (iv) " + key("Sr²⁺ / Kr / Br⁻")),
                 ("3.12 N³⁻, O²⁻, F⁻, Na⁺, Mg²⁺, Al³⁺: common feature and order of ionic radius.", "all are " + key("isoelectronic (10 electrons)") + "; increasing radius " + key("Al³⁺ < Mg²⁺ < Na⁺ < F⁻ < O²⁻ < N³⁻")),
                 ("3.15 Ionisation enthalpy of atomic H (E = −2.18×10⁻¹⁸ J).", "2.18×10⁻¹⁸ × 6.022×10²³ = " + key("1.312 × 10⁶ J mol⁻¹ (1312 kJ mol⁻¹)")),
                 ("3.16 Why (i) Be has higher ΔᵢH than B (ii) O lower than N and F.", "(i) Be's " + key("filled 2s²") + " is stable, so harder to ionise than B's lone 2p; (ii) N's " + key("half-filled 2p³") + " is stable, so O (2p⁴) loses an electron more easily"))),
        tip("3.17 (Na vs Mg):", "first IE of Na < Mg (Mg's 3s² is stable), but the second IE of Na is far higher — it would break Na's stable neon core, while Mg only loses a second 3s electron.")))
    s.append(card(4, "Exercises 3.19 to 3.40 (worked)", "97 to 99",
        do("\U0001F4DD", "More worked answers."),
        answers((("3.20 Which has a more negative electron gain enthalpy: (i) O or F (ii) F or Cl?", "(i) " + key("F") + "; (ii) " + key("Cl") + " (F's small, crowded shell lowers its value)"),
                 ("3.30 Position of elements with (i) ns²np⁴, n=3 (ii) (n−1)d²ns², n=4 (iii) (n−2)f⁷(n−1)d¹ns², n=6.", "(i) " + key("period 3, group 16 (S)") + "; (ii) " + key("period 4, group 4 (Ti)") + "; (iii) " + key("period 6, f-block (Gd, lanthanoid)")),
                 ("3.31 From ΔᵢH₁, ΔᵢH₂ and ΔₑgH: identify (a)-(f).", "(a) least reactive " + key("V") + "; (b) most reactive metal " + key("II") + "; (c) most reactive non-metal " + key("III") + "; (d) least reactive non-metal " + key("V") + "; (e) MX₂ metal " + key("VI") + "; (f) covalent MX metal " + key("I")),
                 ("3.32 Formulae of stable binary compounds.", "(a) " + key("Li₂O") + "; (b) " + key("Mg₃N₂") + "; (c) " + key("AlI₃") + "; (d) " + key("SiO₂") + "; (e) " + key("PF₃ / PF₅") + "; (f) " + key("LuF₃")),
                 ("3.33 In the modern table, the period indicates the value of...", key("(c) principal quantum number")),
                 ("3.34 Which statement about the table is incorrect?", key("(b)") + " — the d-block has " + key("10 columns") + ", not 8"),
                 ("3.35 Which factor does NOT affect the valence shell?", key("(c) nuclear mass")),
                 ("3.38 Correct order of metallic character for B, Al, Mg, K.", key("(d) K > Mg > Al > B")),
                 ("3.39 Correct order of non-metallic character for B, C, N, F, Si.", key("(d) F > N > C > Si > B")),
                 ("3.40 Correct order of oxidising property for F, Cl, O, N.", key("(b) F > O > Cl > N")))),
        tip("3.28 (reactivity):", "group 1 reactivity rises down (Li<Na<K<Rb<Cs) as ionisation enthalpy falls; group 17 falls down (F>Cl>Br>I) as the atoms gain electrons less readily.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Ionic and covalent bonding; the octet rule", "103 to 116",
        do("\U0001F517", "The key ideas of the chapter."),
        answers((("What is the octet rule, and what are its limits?", "atoms combine to attain " + key("eight electrons") + " in the valence shell; it fails for " + key("incomplete octets (BF₃)") + ", " + key("expanded octets (SF₆, PCl₅)") + " and odd-electron molecules (NO)"),
                 ("How do ionic and covalent bonds form?", "an " + key("ionic bond") + " forms by complete " + key("transfer of electrons") + " (a cation + an anion); a " + key("covalent bond") + " forms by " + key("sharing of electron pairs")),
                 ("What factors favour the formation of an ionic bond?", "low " + key("ionisation enthalpy") + " of the metal, high (negative) " + key("electron gain enthalpy") + " of the non-metal, and a high " + key("lattice enthalpy")),
                 ("What are bond length, bond order and bond enthalpy?", key("bond length") + " is the equilibrium distance between bonded nuclei; " + key("bond order") + " is the number of bonds between two atoms; " + key("bond enthalpy") + " is the energy to break one mole of a bond"),
                 ("What is resonance?", "when one Lewis structure cannot describe a molecule, it is a " + key("resonance hybrid") + " of several canonical forms (as in CO₃²⁻ or O₃); the real structure is more stable than any one form"))),
        tip("Dipole moment:", "μ = charge × distance; CO₂ is linear so its two bond dipoles cancel (μ = 0), while H₂O is bent so they add up (μ ≠ 0). BeF₂ is also zero by symmetry.")))
    s.append(card(2, "VSEPR, hybridisation and molecular orbital theory", "116 to 138",
        do("\U0001F300", "Shapes and modern bonding theories."),
        answers((("What does VSEPR theory predict?", "that electron pairs around a central atom arrange to be " + key("as far apart as possible") + "; " + key("lone pairs") + " repel more than bond pairs, so they reduce bond angles"),
                 ("What is hybridisation, and name common types?", "the " + key("mixing of atomic orbitals") + " of similar energy to form equivalent hybrids: " + key("sp (linear, 180°)") + ", " + key("sp² (trigonal, 120°)") + ", " + key("sp³ (tetrahedral, 109.5°)")),
                 ("Why is the bond angle in H₂O less than in NH₃?", "both are sp³; H₂O has " + key("two lone pairs") + " vs NH₃'s one, so stronger lone-pair repulsion squeezes the angle to " + key("104.5° (< 107°)")),
                 ("What is a sigma (σ) versus a pi (π) bond?", "a " + key("σ bond") + " forms by head-on (axial) overlap and is stronger; a " + key("π bond") + " forms by sideways overlap of p orbitals and is weaker"),
                 ("What is bond order in molecular orbital theory?", key("½ (N_b − N_a)") + ", the half-difference of bonding and antibonding electrons; a positive value means the molecule exists"))),
        tip("Hydrogen bonding:", "a weak attraction between an H atom bonded to N, O or F and a lone pair on another such atom; it explains the high boiling point of water and the structure of ice, and is stronger than van der Waals forces.")))
    s.append(card(3, "Exercises on Lewis structures, shapes and bond order (worked)", "133 to 138",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("Shapes by VSEPR: BeCl₂, BCl₃, SiCl₄, AsF₅, H₂O, PH₃.", key("BeCl₂ linear") + ", " + key("BCl₃ trigonal planar") + ", " + key("SiCl₄ tetrahedral") + ", " + key("AsF₅ trigonal bipyramidal") + ", " + key("H₂O bent") + ", " + key("PH₃ pyramidal")),
                 ("Hybridisation of the central atom: BCl₃, CH₄, CO₂, PCl₅.", "BCl₃ " + key("sp²") + ", CH₄ " + key("sp³") + ", CO₂ " + key("sp") + ", PCl₅ " + key("sp³d")),
                 ("Why is CO₂ linear while H₂O is bent (dipole basis)?", "CO₂ has " + key("no lone pair") + " on C and symmetric dipoles that cancel (μ=0); H₂O has " + key("two lone pairs") + " on O, is bent and has μ ≠ 0"),
                 ("Why does BeH₂ have zero dipole moment though Be–H bonds are polar?", "it is " + key("linear") + ", so the two equal bond dipoles point opposite and " + key("cancel")),
                 ("Which has the higher dipole moment: NH₃ or NF₃?", key("NH₃") + " — in NH₃ the lone-pair and bond dipoles add; in NF₃ they oppose, lowering μ"),
                 ("Increasing ionic character: LiF, K₂O, N₂, SO₂, ClF.", key("N₂ < SO₂ < ClF < K₂O < LiF") + " (rises with electronegativity difference)"),
                 ("σ and π bonds in (a) C₂H₂ (b) C₂H₄.", "(a) C₂H₂: " + key("3 σ + 2 π") + "; (b) C₂H₄: " + key("5 σ + 1 π")),
                 ("Bond order of N₂, O₂, O₂⁺, O₂⁻.", key("N₂ = 3") + ", " + key("O₂ = 2") + ", " + key("O₂⁺ = 2.5") + ", " + key("O₂⁻ = 1.5")),
                 ("Why does Be₂ not exist (MO theory)?", "its bond order is " + key("zero") + " — bonding and antibonding electrons are equal, so no net bond"),
                 ("Relative stability and magnetism of O₂⁺, O₂, O₂⁻ (superoxide), O₂²⁻ (peroxide).", "stability falls " + key("O₂⁺ > O₂ > O₂⁻ > O₂²⁻") + "; O₂ and O₂⁻ are " + key("paramagnetic") + ", O₂²⁻ is diamagnetic"))),
        own("The Lewis-structure and orbital-overlap drawings (H₂O, CO₃²⁻, acetic acid CH₃COOH, double/triple bonds in C₂H₄ and C₂H₂, PCl₅ axial vs equatorial) are diagram items — draw them in your book following the text: show bonding pairs as lines, lone pairs as dots, and overlapping orbitals for σ and π bonds.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "System, first law and enthalpy", "143 to 156",
        do("\U0001F321️", "The key ideas of the chapter."),
        answers((("What is a system, surroundings and a state function?", "the " + key("system") + " is the part under study, the rest is the " + key("surroundings") + "; a " + key("state function") + " (U, H, S, G) depends only on the state, not the path"),
                 ("State the first law of thermodynamics.", "energy is conserved: " + key("ΔU = q + w") + " — the change in internal energy equals heat added plus work done on the system"),
                 ("What is enthalpy, and how does ΔH relate to ΔU?", "H = U + pV; at constant pressure " + key("ΔH = q_p") + ", and " + key("ΔH = ΔU + Δn_g RT") + " for reactions involving gases"),
                 ("What are C_p and C_v?", "molar heat capacities at constant " + key("pressure") + " and constant " + key("volume") + "; for an ideal gas " + key("C_p − C_v = R")),
                 ("What is standard enthalpy of formation?", "the enthalpy change when " + key("1 mol of a compound") + " forms from its elements in their " + key("standard states") + "; for an element in its standard state it is " + key("zero")))),
        tip("Sign convention:", "heat absorbed by the system is +q; work done on the system is +w. For expansion against pressure, w = −pΔV (work done BY the gas is negative in ΔU = q + w).")))
    s.append(card(2, "Hess's law, entropy and Gibbs energy", "156 to 165",
        do("♻️", "Thermochemistry and spontaneity."),
        answers((("State Hess's law of constant heat summation.", "the total enthalpy change of a reaction is the " + key("same whatever the route") + ", so thermochemical equations can be added or reversed like algebra"),
                 ("What is entropy, and what does the second law say?", key("entropy (S)") + " measures disorder; the second law says the entropy of the " + key("universe increases") + " for any spontaneous process (ΔS_total > 0)"),
                 ("What is Gibbs energy and the criterion for spontaneity?", "G = H − TS; a process is spontaneous when " + key("ΔG < 0") + ", at equilibrium when ΔG = 0, non-spontaneous when ΔG > 0"),
                 ("How do the signs of ΔH and ΔS decide the temperature dependence?", "ΔG = ΔH − TΔS: exothermic + ΔS>0 is " + key("always spontaneous") + "; endothermic + ΔS>0 becomes spontaneous only at " + key("high T")),
                 ("How is ΔG related to the equilibrium constant?", key("ΔG° = −RT ln K") + " (= −2.303 RT log K); a negative ΔG° means K > 1"))),
        tip("Bomb calorimeter:", "it measures heat at constant volume, giving ΔU directly; ΔH is then found from ΔH = ΔU + Δn_gRT.")))
    s.append(card(3, "Exercises 5.1 to 5.11 (worked)", "165 to 166",
        do("\U0001F4DD", "Worked answers to the exercises."),
        answers((("5.1 A thermodynamic state function is a quantity...", key("(ii)") + " whose value is independent of the path"),
                 ("5.2 Correct condition for an adiabatic process.", key("(iii) q = 0")),
                 ("5.3 Enthalpies of all elements in their standard states are...", key("(ii) zero")),
                 ("5.4 ΔU of combustion of methane is −X; ΔH is...", key("(iii) < ΔU") + " (Δn_g = −2, so ΔH = ΔU − 2RT)"),
                 ("5.5 Enthalpy of formation of CH₄ from combustion data.", "−393.5 + 2(−285.8) − (−890.3) = " + key("−74.8 kJ mol⁻¹ → (i)")),
                 ("5.6 A + B → C + D + q with positive ΔS is...", key("(iv) possible at any temperature")),
                 ("5.7 q = 701 J absorbed, 394 J work done by system; ΔU?", "ΔU = q + w = 701 − 394 = " + key("+307 J")),
                 ("5.8 Bomb-calorimeter ΔU = −742.7 kJ for NH₂CN + 3/2 O₂; find ΔH.", "Δn_g = −0.5, ΔH = −742.7 + (−0.5)(8.314×10⁻³)(298) = " + key("−743.9 kJ mol⁻¹")),
                 ("5.9 Heat to raise 60.0 g Al from 35 to 55 °C (C = 24 J mol⁻¹K⁻¹).", "n = 60/27 = 2.22 mol; q = 2.22×24×20 = " + key("1.07 kJ")),
                 ("5.10 ΔH on freezing 1 mol water at 10 °C to ice at −10 °C.", "−753 (cool) − 6030 (freeze) − 368 (cool ice) = " + key("−7.15 kJ")),
                 ("5.11 Heat on forming 35.2 g CO₂ (Δ_cH = −393.5 kJ mol⁻¹).", "n = 35.2/44 = 0.8; q = 0.8×(−393.5) = " + key("−314.8 kJ")))),
        tip("Reading the signs:", "a negative ΔH means heat is released (exothermic); a bomb-calorimeter value is ΔU because the volume is fixed.")))
    s.append(card(4, "Exercises 5.12 to 5.22 (worked)", "166 to 167",
        do("\U0001F4DD", "More worked answers."),
        answers((("5.12 Δ_rH for N₂O₄ + 3CO → N₂O + 3CO₂.", "[81 + 3(−393)] − [9.7 + 3(−110)] = " + key("−777.7 kJ mol⁻¹")),
                 ("5.13 Standard enthalpy of formation of NH₃ (Δ_rH = −92.4 for 2 mol).", "−92.4/2 = " + key("−46.2 kJ mol⁻¹")),
                 ("5.14 Standard enthalpy of formation of CH₃OH(l).", "−393 + 2(−286) − (−726) = " + key("−239 kJ mol⁻¹")),
                 ("5.15 ΔH for CCl₄(g) → C(g) + 4Cl(g) and the C–Cl bond enthalpy.", "ΔH = [715 + 2×242] − (−135.5 + 30.5) = " + key("1304 kJ mol⁻¹") + "; C–Cl = 1304/4 = " + key("326 kJ mol⁻¹")),
                 ("5.16 For an isolated system with ΔU = 0, what is ΔS?", "for a spontaneous change " + key("ΔS > 0")),
                 ("5.17 2A + B → C, ΔH = 400 kJ, ΔS = 0.2 kJ K⁻¹: spontaneous above...", "T > ΔH/ΔS = 400/0.2 = " + key("2000 K")),
                 ("5.18 Signs of ΔH and ΔS for 2Cl(g) → Cl₂(g).", "bond forms and gas moles fall, so " + key("ΔH < 0 and ΔS < 0")),
                 ("5.19 ΔG for 2A(g) + B(g) → 2D(g), ΔU = −10.5 kJ, ΔS = −44.1 J K⁻¹.", "ΔH = −10.5 + (−1)(8.314×10⁻³)(298) = −12.98 kJ; ΔG = −12.98 − 298(−0.0441) = " + key("+0.16 kJ → not spontaneous")),
                 ("5.20 ΔG when K = 10 at 300 K.", "−2.303×8.314×300×log10 = " + key("−5.74 kJ mol⁻¹")),
                 ("5.21 Thermodynamic stability of NO(g).", "Δ_fH = +90 kJ (positive) so NO is " + key("unstable") + " relative to N₂ and O₂, and oxidises further to NO₂"),
                 ("5.22 ΔS_surr when 1 mol H₂O(l) forms (Δ_fH = −286 kJ).", "−ΔH_sys/T = 286000/298 = " + key("+959.7 J K⁻¹")))),
        tip("5.19 in words:", "even though the reaction gives out energy (ΔH negative), the large fall in entropy makes ΔG slightly positive at 298 K, so it is not spontaneous at that temperature.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Equilibrium, Kc / Kp and Le Chatelier's principle", "173 to 189",
        do("⚖️", "The key ideas of physical and chemical equilibrium."),
        answers((("What is dynamic equilibrium?", "a state where the " + key("forward and reverse rates are equal") + ", so the measurable concentrations stay constant though both reactions continue"),
                 ("What are Kc and Kp, and how are they related?", "equilibrium constants in terms of " + key("concentrations") + " and " + key("partial pressures") + "; " + key("Kp = Kc(RT)^Δn_g") + ", where Δn_g is the change in moles of gas"),
                 ("Why are pure solids and liquids left out of K?", "their " + key("concentration (activity) is constant") + ", so it is absorbed into the constant"),
                 ("What does the reaction quotient Q tell us?", "comparing Q with K: " + key("Q < K") + " goes forward, " + key("Q > K") + " goes reverse, " + key("Q = K") + " is equilibrium"),
                 ("State Le Chatelier's principle.", "a system at equilibrium shifts to " + key("oppose any change") + " in concentration, pressure or temperature imposed on it"))),
        tip("Pressure and temperature:", "raising pressure shifts a gas equilibrium toward fewer moles of gas; raising temperature favours the endothermic direction. A catalyst changes neither K nor the position — only the speed.")))
    s.append(card(2, "Ionic equilibrium — acids, bases, pH and solubility", "189 to 205",
        do("\U0001F9EA", "The key ideas of ionic equilibrium."),
        answers((("What are Brønsted-Lowry and Lewis acids and bases?", "a Brønsted " + key("acid donates H⁺") + " and a base accepts it (a conjugate pair differs by one H⁺); a Lewis " + key("acid accepts an electron pair") + " and a base donates one"),
                 ("What are Kw and pH?", "Kw = [H⁺][OH⁻] = " + key("10⁻¹⁴") + " at 298 K; " + key("pH = −log[H⁺]") + " (7 is neutral, < 7 acidic, > 7 basic)"),
                 ("What are Ka, Kb and the degree of ionisation?", "the " + key("ionisation constants") + " of a weak acid and base; for a weak acid " + key("[H⁺] ≈ √(Ka·C)") + " and degree α = √(Ka/C) (Ostwald's law)"),
                 ("What is the common-ion effect and a buffer?", "adding a common ion " + key("suppresses ionisation") + "; a " + key("buffer") + " (a weak acid + its salt) resists pH change and has pH = pKa + log([salt]/[acid])"),
                 ("What is the solubility product Ksp?", "the equilibrium constant for a " + key("sparingly soluble salt") + " dissolving; precipitation occurs when the " + key("ionic product exceeds Ksp")))),
        tip("Salt hydrolysis:", "a salt of a strong base + weak acid (CH₃COONa) is basic; strong acid + weak base (NH₄Cl) is acidic; strong acid + strong base (NaCl) is neutral.")))
    s.append(card(3, "Exercises 6.2 to 6.24 (worked)", "208 to 211",
        do("\U0001F4DD", "Worked answers to the chemical-equilibrium exercises."),
        answers((("6.2 Kc for 2SO₂ + O₂ ⇌ 2SO₃ with [SO₂]=0.60, [O₂]=0.82, [SO₃]=1.90.", "Kc = 1.90²/(0.60²×0.82) = " + key("12.2 mol⁻¹ L")),
                 ("6.3 Kp for I₂ ⇌ 2I at p = 10⁵ Pa, 40%% I atoms by volume.", "p(I) = 0.4×10⁵, p(I₂) = 0.6×10⁵; Kp = p(I)²/p(I₂) = " + key("2.67 × 10⁴ Pa")),
                 ("6.5 Kc from Kp: (i) 2NOCl⇌2NO+Cl₂, Kp=1.8×10⁻² at 500 K (ii) CaCO₃⇌CaO+CO₂, Kp=167 at 1073 K.", "(i) Δn=1, Kc = Kp/RT = " + key("4.33 × 10⁻⁴") + "; (ii) Kc = 167/(0.0821×1073) = " + key("1.90")),
                 ("6.6 Kc for the reverse reaction if forward Kc = 6.3×10¹⁴.", "1/Kc = " + key("1.59 × 10⁻¹⁵")),
                 ("6.9 2NO + Br₂ ⇌ 2NOBr: from 0.087 mol NO, 0.0437 mol Br₂, 0.0518 mol NOBr formed.", "NO left = 0.087 − 0.0518 = " + key("0.0352 mol") + "; Br₂ left = 0.0437 − 0.0259 = " + key("0.0178 mol")),
                 ("6.11 HI at 0.2 atm; at equilibrium p(HI)=0.04 atm. Kp for 2HI⇌H₂+I₂.", "each of H₂, I₂ = 0.08 atm; Kp = (0.08×0.08)/0.04² = " + key("4.0")),
                 ("6.12 Mixture of N₂, H₂, NH₃ in 20 L, Kc = 1.7×10²: at equilibrium?", "Qc = [NH₃]²/([N₂][H₂]³) ≈ 2.38×10³ > Kc, so " + key("not at equilibrium; shifts reverse")),
                 ("6.16 Equilibrium concentrations for 2ICl ⇌ I₂ + Cl₂, Kc=0.14, initial 0.78 M.", "x/(0.78−2x) = √0.14 = 0.374 → x = 0.167; " + key("[I₂]=[Cl₂]=0.167 M, [ICl]=0.446 M")),
                 ("6.24 ΔG and K for NO + ½O₂ → NO₂, Δ_fG(NO₂)=52, Δ_fG(NO)=87.", "ΔG = 52 − 87 = " + key("−35.0 kJ mol⁻¹") + "; ln K = −ΔG/RT → K = " + key("1.36 × 10⁶")))),
        tip("6.7 / 6.25 / 6.26:", "pure solids and liquids are left out of K because their activity is 1. Lowering pressure (more volume) shifts toward the side with more gas moles — e.g. PCl₅ ⇌ PCl₃ + Cl₂ moves forward.")))
    s.append(card(4, "Exercises 6.35 to 6.66 (worked)", "212 to 213",
        do("\U0001F4DD", "Worked answers to the ionic-equilibrium exercises."),
        answers((("6.35 Conjugate acid/base of HNO₂, CN⁻, HClO₄, F⁻, OH⁻, CO₃²⁻, S²⁻.", "conjugate bases/acids: " + key("NO₂⁻, HCN, ClO₄⁻, HF, H₂O/O²⁻, HCO₃⁻, HS⁻")),
                 ("6.36 Which are Lewis acids: H₂O, BF₃, H⁺, NH₄⁺?", key("BF₃ and H⁺") + " accept electron pairs"),
                 ("6.41 pH of a soft drink with [H⁺] = 3.8×10⁻³ M.", "pH = −log(3.8×10⁻³) = " + key("2.42")),
                 ("6.42 [H⁺] of vinegar at pH 3.76.", "[H⁺] = 10⁻³·⁷⁶ = " + key("1.74 × 10⁻⁴ M")),
                 ("6.43 Kb of conjugate bases of HF, HCOOH, HCN (Ka given).", "Kb = Kw/Ka: " + key("1.47×10⁻¹¹, 5.6×10⁻¹¹, 2.08×10⁻⁶")),
                 ("6.46 Degree of dissociation, [acetate] and pH of 0.05 M acetic acid (Ka=1.74×10⁻⁵).", "α = √(Ka/C) = " + key("1.86×10⁻²") + "; [CH₃COO⁻] = " + key("9.3×10⁻⁴ M") + "; pH = " + key("3.03")),
                 ("6.48 pH assuming complete dissociation: (a) 0.003 M HCl (b) 0.005 M NaOH (c) 0.002 M HBr (d) 0.002 M KOH.", "(a) " + key("2.52") + "; (b) " + key("11.70") + "; (c) " + key("2.70") + "; (d) " + key("11.30")),
                 ("6.55 [H⁺] of fluids: muscle 6.83, stomach 1.2, blood 7.38, saliva 6.4.", key("1.48×10⁻⁷, 6.31×10⁻², 4.17×10⁻⁸, 3.98×10⁻⁷ M")),
                 ("6.63 Are these salt solutions neutral, acidic or basic: NaCl, KBr, NaCN, NH₄NO₃, NaNO₂, KF?", key("neutral") + ": NaCl, KBr; " + key("basic") + ": NaCN, NaNO₂, KF; " + key("acidic") + ": NH₄NO₃"),
                 ("6.65 pH of neutral water at 310 K (Kw = 2.7×10⁻¹⁴).", "[H⁺] = √Kw = 1.64×10⁻⁷ → pH = " + key("6.78")),
                 ("6.57 0.561 g KOH in 200 mL: ion concentrations and pH (M = 56.1).", "0.05 M → [K⁺]=[OH⁻]= " + key("0.05 M") + ", [H⁺] = 2×10⁻¹³ M, pH = " + key("12.70")),
                 ("6.58 Sr(OH)₂, solubility 19.23 g/L (M = 121.63): [Sr²⁺], [OH⁻], pH.", "0.158 M → [Sr²⁺]= " + key("0.158 M") + ", [OH⁻]= 0.316 M, pH = " + key("13.50")))),
        tip("6.67-6.73 (solubility product):", "for a salt MₓXᵧ, dissolve to find ion concentrations, then Ksp = [M]ₓ[X]ᵧ; precipitation starts when the ionic product first exceeds Ksp. Work these from the Ksp table in the chapter.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Some Basic Concepts of Chemistry.pdf",
         title="Some Basic Concepts of Chemistry",
         unit="Chemistry Part I &middot; Some Basic Concepts of Chemistry", build=ch1),
    dict(number=2, file="02 - Structure of Atom.pdf",
         title="Structure of Atom",
         unit="Chemistry Part I &middot; Structure of Atom", build=ch2),
    dict(number=3, file="03 - Classification of Elements and Periodicity in Properties.pdf",
         title="Classification of Elements and Periodicity in Properties",
         unit="Chemistry Part I &middot; Periodic Classification", build=ch3),
    dict(number=4, file="04 - Chemical Bonding and Molecular Structure.pdf",
         title="Chemical Bonding and Molecular Structure",
         unit="Chemistry Part I &middot; Chemical Bonding", build=ch4),
    dict(number=5, file="05 - Thermodynamics.pdf",
         title="Thermodynamics",
         unit="Chemistry Part I &middot; Thermodynamics", build=ch5),
    dict(number=6, file="06 - Equilibrium.pdf",
         title="Equilibrium",
         unit="Chemistry Part I &middot; Equilibrium", build=ch6),
]

SOLUTIONS = CHAPTERS
