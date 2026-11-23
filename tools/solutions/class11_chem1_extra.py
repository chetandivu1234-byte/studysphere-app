# -*- coding: utf-8 -*-
"""Class 11 Chemistry — "Chemistry Part I" (English): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (kech101-kech106, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers).
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Some Basic Concepts of Chemistry
        teach="This opening chapter sets up the quantitative language of chemistry. It revisits the nature of "
              "matter and the laws of chemical combination, then builds the mole concept, molar mass, empirical "
              "and molecular formulae, limiting reagent and the ways of expressing concentration.",
        points=[("⚖️", "One mole contains 6.022 × 10²³ particles (the Avogadro constant)."),
                ("\U0001F9EA", "A compound always has its elements in a fixed ratio by mass."),
                ("\U0001F522", "The limiting reagent is used up first and fixes how much product forms."),
                ("\U0001F4CF", "Significant figures carry the certainty of a measured value.")],
        words=[("⚖️", "mole"), ("\U0001F9EA", "molar mass"), ("\U0001F538", "element"), ("\U0001F9EC", "compound"),
               ("\U0001F4A7", "molarity"), ("\U0001F522", "stoichiometry"), ("\U0001F4CF", "significant figure"), ("\U0001F9EE", "limiting reagent")],
        remember="Mass is conserved and a compound's composition is fixed; the mole links mass to number of particles.",
        pick=[("The modern unit for amount of substance is the mole / litre.", "mole"),
              ("Molarity is moles of solute per litre of solution / kilogram of solvent.", "litre of solution"),
              ("The reactant used up first is the limiting / excess reagent.", "limiting"),
              ("A fixed composition by mass is the law of definite / multiple proportions.", "definite")],
        blanks=[("⚖️", "One mole of any substance contains %s particles.", "6.022 × 10²³"),
                ("\U0001F9EA", "The mass of one mole of a substance in grams is its %s mass.", "molar"),
                ("\U0001F4A7", "Moles of solute per litre of solution is called %s.", "molarity"),
                ("\U0001F9EE", "The reactant that is completely consumed first is the %s reagent.", "limiting")],
        ask=[("What is a mole?", "The amount of a substance containing <b>6.022 × 10²³</b> entities."),
             ("What is a limiting reagent?", "The reactant <b>consumed first</b>, which fixes the amount of product."),
             ("Why is molality temperature-independent?", "It uses <b>mass of solvent</b>, which does not change with temperature.")]),
    2: dict(  # Structure of Atom
        teach="This chapter traces the atom from the discovery of electrons, protons and neutrons through the "
              "Rutherford and Bohr models to the quantum-mechanical model. It introduces quantum numbers, the "
              "shapes of orbitals and the rules for writing electronic configurations.",
        points=[("⚛️", "An atom has a tiny dense nucleus of protons and neutrons, with electrons around it."),
                ("\U0001F308", "Bohr's model explained the line spectrum of hydrogen with quantised energy levels."),
                ("\U0001F300", "Four quantum numbers (n, l, mₗ, mₛ) describe each electron."),
                ("\U0001F4D0", "Orbitals fill by the Aufbau order, Pauli's rule and Hund's rule.")],
        words=[("\U0001F535", "electron"), ("\U0001F7E2", "proton"), ("⚪", "neutron"), ("⚛️", "nucleus"),
               ("\U0001F300", "orbital"), ("\U0001F522", "quantum number"), ("\U0001F308", "spectrum"), ("↯", "photon")],
        remember="Electrons occupy orbitals described by four quantum numbers, filling by Aufbau, Pauli and Hund.",
        pick=[("The atomic number equals the number of protons / neutrons.", "protons"),
              ("The quantum number n gives the shell / spin of an electron.", "shell"),
              ("An s orbital is spherical / dumb-bell shaped.", "spherical"),
              ("No two electrons in an atom can have the same four quantum numbers by Pauli / Hund.", "Pauli")],
        blanks=[("⚛️", "The central dense part of an atom is the %s.", "nucleus"),
                ("\U0001F7E2", "The number of protons in an atom is its %s number.", "atomic"),
                ("\U0001F300", "A region where an electron is most likely found is an %s.", "orbital"),
                ("\U0001F4D0", "Degenerate orbitals are singly filled first by %s rule.", "Hund's")],
        ask=[("What does the atomic number tell us?", "The number of <b>protons</b> (and electrons in a neutral atom)."),
             ("What are the four quantum numbers?", "<b>n, l, mₗ and mₛ</b> — shell, subshell, orientation and spin."),
             ("State the Pauli exclusion principle.", "No two electrons can have the <b>same four quantum numbers</b>.")]),
    3: dict(  # Classification of Elements and Periodicity in Properties
        teach="This chapter explains the modern periodic table, arranged by atomic number into periods, groups and "
              "s, p, d and f blocks. It then studies the periodic trends — atomic and ionic radius, ionisation "
              "enthalpy, electron gain enthalpy, electronegativity and metallic character.",
        points=[("\U0001F4CA", "Properties are a periodic function of atomic number (modern periodic law)."),
                ("\U0001F9F1", "The table has 7 periods, 18 groups and s, p, d, f blocks."),
                ("\U0001F4C9", "Atomic radius decreases across a period and increases down a group."),
                ("⚡", "Ionisation enthalpy increases across a period and decreases down a group.")],
        words=[("\U0001F4CA", "periodic table"), ("↕️", "period"), ("\U0001F4D1", "group"), ("\U0001F9F1", "block"),
               ("\U0001F4CF", "atomic radius"), ("⚡", "ionisation enthalpy"), ("\U0001F9F2", "electronegativity"), ("\U0001FA99", "metallic character")],
        remember="Elements are arranged by atomic number; properties repeat periodically across periods and groups.",
        pick=[("The modern periodic law is based on atomic number / atomic mass.", "atomic number"),
              ("A period number equals the principal quantum number / group number.", "principal quantum number"),
              ("Atomic radius decreases / increases across a period.", "decreases"),
              ("Ionisation enthalpy increases / decreases down a group.", "decreases")],
        blanks=[("\U0001F4CA", "Properties of elements are a periodic function of their %s number.", "atomic"),
                ("↕️", "A horizontal row of the periodic table is a %s.", "period"),
                ("\U0001F4CF", "Atomic radius %s across a period from left to right.", "decreases"),
                ("⚡", "The energy to remove an electron from a gaseous atom is the %s enthalpy.", "ionisation")],
        ask=[("State the modern periodic law.", "Properties are a <b>periodic function of atomic number</b>."),
             ("How does atomic radius change down a group?", "It <b>increases</b>, as a new shell is added."),
             ("Why is a cation smaller than its atom?", "It has <b>fewer electrons</b> and a higher effective nuclear pull.")]),
    4: dict(  # Chemical Bonding and Molecular Structure
        teach="This chapter explains why and how atoms bond. It covers ionic and covalent bonds, Lewis structures "
              "and the octet rule, then the shapes of molecules by VSEPR, hybridisation, valence bond and molecular "
              "orbital theory, polarity, resonance and hydrogen bonding.",
        points=[("\U0001F517", "Ionic bonds form by electron transfer; covalent bonds by sharing pairs."),
                ("\U0001F4A0", "VSEPR predicts shape; lone pairs repel more than bond pairs."),
                ("\U0001F300", "Hybridisation (sp, sp², sp³) explains geometry and bond angles."),
                ("⚛️", "Bond order in MO theory is half the difference of bonding and antibonding electrons.")],
        words=[("\U0001F517", "ionic bond"), ("✌️", "covalent bond"), ("\U0001F4A0", "VSEPR"), ("\U0001F300", "hybridisation"),
               ("\U0001F9F2", "dipole moment"), ("♾️", "resonance"), ("\U0001F4CF", "bond order"), ("\U0001F4A7", "hydrogen bond")],
        remember="Atoms bond to complete their octet; shape and polarity follow from electron-pair arrangement.",
        pick=[("An ionic bond forms by transfer / sharing of electrons.", "transfer"),
              ("A sigma bond is stronger / weaker than a pi bond.", "stronger"),
              ("CO₂ is linear / bent and has zero dipole moment.", "linear"),
              ("The shape of a molecule is predicted by VSEPR / Hess's theory.", "VSEPR")],
        blanks=[("\U0001F517", "A bond formed by complete transfer of electrons is an %s bond.", "ionic"),
                ("✌️", "A shared pair of electrons forms a %s bond.", "covalent"),
                ("\U0001F300", "Mixing of atomic orbitals of similar energy is called %s.", "hybridisation"),
                ("\U0001F4A7", "The weak attraction of H to N, O or F is a %s bond.", "hydrogen")],
        ask=[("How does an ionic bond form?", "By complete <b>transfer of electrons</b> from metal to non-metal."),
             ("Why is the bond angle in water less than in ammonia?", "Water has <b>two lone pairs</b>, giving stronger repulsion."),
             ("What is bond order in MO theory?", "<b>Half the difference</b> of bonding and antibonding electrons.")]),
    5: dict(  # Thermodynamics
        teach="This chapter studies energy changes in chemical reactions. It defines system and surroundings, "
              "state functions, internal energy and enthalpy, the first law, Hess's law and bond enthalpies, then "
              "entropy, Gibbs energy and the criterion for a spontaneous change.",
        points=[("\U0001F321️", "The first law: ΔU = q + w (energy is conserved)."),
                ("\U0001F525", "Enthalpy change ΔH equals the heat at constant pressure."),
                ("♻️", "Hess's law: the total enthalpy change is independent of the route."),
                ("⚖️", "A process is spontaneous when ΔG = ΔH − TΔS is negative.")],
        words=[("\U0001F3E0", "system"), ("\U0001F504", "state function"), ("\U0001F525", "enthalpy"), ("\U0001F321️", "internal energy"),
               ("\U0001F500", "entropy"), ("⚖️", "Gibbs energy"), ("♻️", "Hess's law"), ("✨", "spontaneous")],
        remember="Energy is conserved (first law); a change is spontaneous when Gibbs energy decreases.",
        pick=[("Enthalpy and entropy are state / path functions.", "state"),
              ("At constant pressure the heat change equals ΔH / ΔU.", "ΔH"),
              ("The standard enthalpy of formation of an element is zero / unity.", "zero"),
              ("A reaction is spontaneous when ΔG is negative / positive.", "negative")],
        blanks=[("\U0001F321️", "The first law of thermodynamics is ΔU = q + %s.", "w"),
                ("\U0001F525", "The heat change at constant pressure is the %s change.", "enthalpy"),
                ("\U0001F500", "The measure of disorder of a system is its %s.", "entropy"),
                ("⚖️", "A process is spontaneous when the change in %s energy is negative.", "Gibbs")],
        ask=[("State the first law of thermodynamics.", "<b>ΔU = q + w</b> — energy is conserved."),
             ("What is Hess's law?", "The total enthalpy change is the <b>same by any route</b>."),
             ("When is a reaction spontaneous?", "When <b>ΔG is negative</b> (ΔG = ΔH − TΔS).")]),
    6: dict(  # Equilibrium
        teach="This chapter covers physical and chemical equilibrium as a dynamic balance of forward and reverse "
              "rates, the equilibrium constants Kc and Kp, the reaction quotient and Le Chatelier's principle. It "
              "then studies ionic equilibrium — acids, bases, pH, Ka and Kb, buffers and solubility product.",
        points=[("⚖️", "At equilibrium the forward and reverse rates are equal."),
                ("\U0001F522", "Kp = Kc(RT) raised to Δn_g for gaseous reactions."),
                ("⚖️", "Le Chatelier: a system shifts to oppose any change imposed on it."),
                ("\U0001F9EA", "pH = −log[H⁺]; Kw = [H⁺][OH⁻] = 10⁻¹⁴ at 298 K.")],
        words=[("⚖️", "equilibrium"), ("\U0001F522", "equilibrium constant"), ("⇄", "reversible"), ("\U0001F9EA", "acid"),
               ("\U0001F9F4", "base"), ("\U0001F4CA", "pH"), ("\U0001F504", "buffer"), ("\U0001F4A7", "solubility product")],
        remember="Equilibrium is dynamic; disturbing it makes the system shift to oppose the change (Le Chatelier).",
        pick=[("At equilibrium the forward and reverse rates are equal / zero.", "equal"),
              ("A catalyst changes / does not change the value of K.", "does not change"),
              ("A Brønsted acid donates / accepts a proton.", "donates"),
              ("At 298 K neutral water has pH equal to 7 / 0.", "7")],
        blanks=[("⚖️", "At equilibrium the rates of the forward and reverse reactions are %s.", "equal"),
                ("\U0001F522", "The ratio of products to reactants at equilibrium is the equilibrium %s.", "constant"),
                ("\U0001F9EA", "A substance that donates a proton is a Brønsted %s.", "acid"),
                ("\U0001F4CA", "The value of pH is defined as the negative logarithm of %s.", "[H⁺]")],
        ask=[("What is dynamic equilibrium?", "A state where <b>forward and reverse rates are equal</b>."),
             ("State Le Chatelier's principle.", "A system shifts to <b>oppose any change</b> imposed on it."),
             ("What is pH?", "The <b>negative logarithm of [H⁺]</b>; 7 is neutral at 298 K.")]),
}

SUMMARY, QBANK = sheets("class11_chem1", DATA, "en")
