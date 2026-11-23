# -*- coding: utf-8 -*-
"""Class 11 Chemistry — "Chemistry Part II" (English): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (kech201-kech203, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Any literal percent sign is written as %%.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Redox Reactions
        teach="This chapter is about redox reactions, where oxidation and reduction always happen together. It "
              "builds three ways of seeing them — classical (oxygen/hydrogen), electronic (loss/gain of electrons) "
              "and oxidation number — then sorts redox reactions into four types, balances them, and introduces "
              "electrode potentials.",
        points=[("\U0001F501", "Oxidation and reduction always occur together in a redox reaction."),
                ("\U0001F50B", "Oxidation is loss of electrons; reduction is gain of electrons."),
                ("\U0001F522", "Oxidation number is assigned by a fixed set of rules."),
                ("\U0001F9EA", "The four types are combination, decomposition, displacement and disproportionation.")],
        words=[("\U0001F501", "redox"), ("\U0001F53A", "oxidation"), ("\U0001F53B", "reduction"), ("\U0001F9F2", "oxidant"),
               ("\U0001F381", "reductant"), ("\U0001F522", "oxidation number"), ("♻️", "disproportionation"), ("\U0001F50B", "electrode potential")],
        remember="In every redox reaction, the oxidant is reduced and the reductant is oxidised.",
        pick=[("Oxidation is the loss / gain of electrons.", "loss"),
              ("The oxidation number of oxygen is usually −2 / −1.", "−2"),
              ("An oxidising agent is itself reduced / oxidised.", "reduced"),
              ("Fluorine shows only a negative / positive oxidation state.", "negative")],
        blanks=[("\U0001F53A", "A reaction where oxidation and reduction occur together is a %s reaction.", "redox"),
                ("\U0001F50B", "Loss of electrons by a species is called %s.", "oxidation"),
                ("♻️", "When one element is oxidised and reduced at once, it is %s.", "disproportionation"),
                ("\U0001F9F2", "A species that accepts electrons is an %s.", "oxidant")],
        ask=[("What is oxidation in terms of electrons?", "The <b>loss of electrons</b> by a species."),
             ("What does an oxidising agent do?", "It <b>accepts electrons</b> and is itself reduced."),
             ("Name the four types of redox reaction.", "<b>Combination, decomposition, displacement and disproportionation</b>.")]),
    2: dict(  # Organic Chemistry – Some Basic Principles and Techniques
        teach="This chapter lays the foundations of organic chemistry. It explains the tetravalence and "
              "hybridisation of carbon, how to draw and name molecules by IUPAC rules, isomerism, the electron "
              "shifts (inductive, resonance, hyperconjugation) that control reactivity, reaction mechanisms, and "
              "the techniques used to purify and analyse organic compounds.",
        points=[("\U0001F9EC", "Carbon is tetravalent and catenates to form chains, rings and branches."),
                ("\U0001F524", "IUPAC names come from the longest chain, lowest locants and functional group."),
                ("↔️", "Inductive, resonance and hyperconjugation effects shift electrons and set reactivity."),
                ("\U0001F9EA", "Crystallisation, distillation and chromatography purify organic compounds.")],
        words=[("\U0001F9EC", "catenation"), ("\U0001F300", "hybridisation"), ("\U0001F517", "functional group"), ("\U0001FA9E", "isomer"),
               ("⚡", "electrophile"), ("\U0001F501", "nucleophile"), ("↔️", "resonance"), ("\U0001F9EA", "chromatography")],
        remember="A carbocation's stability rises 3° > 2° > 1° because alkyl groups donate electrons.",
        pick=[("An sp hybridised carbon is linear / tetrahedral.", "linear"),
              ("A nucleophile is electron-rich / electron-poor.", "electron-rich"),
              ("Alkyl groups are electron donors / acceptors by hyperconjugation.", "donors"),
              ("Homolysis gives free radicals / ions.", "free radicals")],
        blanks=[("\U0001F9EC", "Carbon's ability to bond with itself in chains is called %s.", "catenation"),
                ("⚡", "An electron-deficient species that accepts an electron pair is an %s.", "electrophile"),
                ("↔️", "Delocalisation of electrons over several structures is called %s.", "resonance"),
                ("\U0001F9EA", "Nitrogen is estimated by the Dumas or the %s method.", "Kjeldahl")],
        ask=[("What is the shape of an sp³ carbon?", "<b>Tetrahedral</b>."),
             ("What is a nucleophile?", "An <b>electron-rich</b> species that donates an electron pair."),
             ("Which carbocation is most stable?", "The <b>tertiary (3°)</b> carbocation.")]),
    3: dict(  # Hydrocarbons
        teach="This chapter covers hydrocarbons — compounds of only carbon and hydrogen. It compares alkanes "
              "(substitution, conformations), alkenes and alkynes (electrophilic addition, Markovnikov's rule, "
              "ozonolysis) and aromatic hydrocarbons (benzene, aromaticity and electrophilic substitution), and "
              "notes their role as fuels.",
        points=[("\U0001F6E2️", "Alkanes are saturated and undergo free-radical substitution."),
                ("\U0001F517", "Alkenes and alkynes add electrophiles; HX follows Markovnikov's rule."),
                ("\U0001F48D", "Benzene is aromatic by Hückel's (4n+2)π rule and undergoes substitution."),
                ("♨️", "Staggered ethane is more stable than eclipsed; C=C gives cis-trans isomers.")],
        words=[("\U0001F6E2️", "alkane"), ("\U0001F517", "alkene"), ("\U0001F3F9", "alkyne"), ("\U0001F48D", "benzene"),
               ("\U0001F501", "Markovnikov"), ("✂️", "ozonolysis"), ("\U0001F504", "conformation"), ("\U0001F31F", "aromatic")],
        remember="Benzene is extra stable because its six π electrons are delocalised over the ring.",
        pick=[("Alkanes mainly undergo substitution / addition reactions.", "substitution"),
              ("HX adds to an alkene by Markovnikov's / Hund's rule.", "Markovnikov's"),
              ("Benzene undergoes electrophilic substitution / addition most readily.", "substitution"),
              ("The staggered / eclipsed form of ethane is more stable.", "staggered")],
        blanks=[("\U0001F6E2️", "Saturated hydrocarbons with the formula CₙH₂ₙ₊₂ are %s.", "alkanes"),
                ("✂️", "Cleaving a C=C bond to two carbonyls is called %s.", "ozonolysis"),
                ("\U0001F48D", "A ring that obeys the (4n+2)π rule is said to be %s.", "aromatic"),
                ("\U0001F501", "In an unsymmetrical alkene, HX adds by %s's rule.", "Markovnikov")],
        ask=[("What is the main reaction of alkanes?", "<b>Free-radical substitution</b>."),
             ("State Markovnikov's rule.", "H adds to the carbon with <b>more hydrogens</b>."),
             ("Why is benzene so stable?", "Its π electrons are <b>delocalised</b> (resonance).")]),
}

SUMMARY, QBANK = sheets("class11_chem2", DATA, "en")
