# -*- coding: utf-8 -*-
"""Class 11 Physics Part II (NCERT, keph2): notes for the Quick Summary and
Question Bank sheets.

Grounded in the official NCERT chapter PDFs (keph201-keph207, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Values match the recomputed solution cards.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Mechanical Properties of Solids
        teach="This chapter studies how solids deform under a force. Stress is the restoring force per unit "
              "area and strain is the fractional change in a dimension. Within the elastic limit Hooke's law "
              "holds (stress is proportional to strain), and the three elastic moduli — Young's, shear and "
              "bulk — measure a material's resistance to changes in length, shape and volume.",
        points=[("\U0001F9F1", "Stress is restoring force per unit area; strain is the fractional change."),
                ("\U0001F4D0", "Hooke's law: within the elastic limit, stress is proportional to strain."),
                ("\U0001F517", "Young's, shear and bulk moduli measure resistance to length, shape and volume change."),
                ("⚡", "Elastic potential energy per unit volume is one-half of stress times strain.")],
        words=[("\U0001F9F1", "stress"), ("\U0001F4CF", "strain"), ("\U0001F517", "elasticity"), ("\U0001F4D0", "Young's modulus"),
               ("✂️", "shear"), ("\U0001F388", "bulk modulus"), ("\U0001F529", "Hooke's law"), ("\U0001F504", "elastic limit")],
        remember="Within the elastic limit, stress is directly proportional to strain (Hooke's law).",
        pick=[("Stress is force per unit area / per unit volume.", "per unit area"),
              ("Strain has units of pascal / no units.", "no units"),
              ("Steel is more / less elastic than rubber.", "more"),
              ("Bulk modulus applies to solids only / solids, liquids and gases.", "solids, liquids and gases")],
        blanks=[("\U0001F9F1", "The restoring force per unit area in a strained body is called %s.", "stress"),
                ("\U0001F4CF", "The fractional change in a dimension is called %s.", "strain"),
                ("\U0001F4D0", "The ratio of longitudinal stress to longitudinal strain is %s modulus.", "Young's"),
                ("\U0001F388", "The resistance of a body to a change in volume is the %s modulus.", "bulk")],
        ask=[("What is Hooke's law?", "Within the elastic limit, <b>stress is proportional to strain</b>."),
             ("Which has the greater Young's modulus, steel or rubber?", "<b>Steel</b> — it needs a far larger force for the same strain."),
             ("What does the bulk modulus measure?", "Resistance to a <b>change in volume</b> under uniform pressure.")]),
    2: dict(  # Mechanical Properties of Fluids
        teach="This chapter is about fluids at rest and in motion. Pressure rises with depth as P = P0 + rho g h, "
              "Pascal's law runs the hydraulic lift, and Archimedes' principle explains floating. For flowing "
              "fluids, the equation of continuity and Bernoulli's principle link speed and pressure, while "
              "viscosity and surface tension describe real liquids and their surfaces.",
        points=[("\U0001F30A", "Pressure in a fluid is force per unit area and increases with depth."),
                ("⚖️", "Pascal's law: pressure on an enclosed fluid is passed on undiminished."),
                ("\U0001F6A2", "Archimedes: upthrust equals the weight of fluid displaced."),
                ("\U0001F4A8", "Bernoulli: faster flow means lower pressure along a streamline.")],
        words=[("\U0001F30A", "pressure"), ("\U0001F4CF", "pascal"), ("\U0001F6A2", "buoyancy"), ("\U0001F504", "continuity"),
               ("\U0001F4A8", "Bernoulli"), ("\U0001F36F", "viscosity"), ("\U0001F4A7", "surface tension"), ("\U0001F321️", "pressure gauge")],
        remember="Where a fluid flows faster, its pressure is lower (Bernoulli's principle).",
        pick=[("Pressure in a fluid is a scalar / vector.", "scalar"),
              ("Pressure increases / decreases with depth.", "increases"),
              ("Viscosity of a liquid falls / rises with temperature.", "falls"),
              ("The angle of contact of water with glass is acute / obtuse.", "acute")],
        blanks=[("\U0001F30A", "Force acting normally per unit area in a fluid is called %s.", "pressure"),
                ("⚖️", "Pressure applied to an enclosed fluid is transmitted by %s law.", "Pascal's"),
                ("\U0001F6A2", "The upward force on a body in a fluid is called %s.", "buoyancy"),
                ("\U0001F4A7", "The force per unit length along a liquid surface is surface %s.", "tension")],
        ask=[("How does pressure change with depth?", "It <b>increases</b> as P = P0 + rho g h."),
             ("State Bernoulli's principle.", "Along a streamline, <b>P + half rho v-squared + rho g h is constant</b>."),
             ("Why is a free liquid drop spherical?", "Surface tension gives it the <b>least surface area</b>.")]),
    3: dict(  # Thermal Properties of Matter
        teach="This chapter covers heat and temperature. The Kelvin scale is fixed by the triple point of water, "
              "solids and liquids expand on heating (linear, area and volume coefficients), and Q = m c delta-T "
              "with latent heat for changes of state. Heat moves by conduction, convection and radiation, and a "
              "black body radiates in proportion to the fourth power of its temperature.",
        points=[("\U0001F321️", "Temperature sets the direction of heat flow; T = tC + 273.15."),
                ("\U0001F4CF", "Solids and liquids expand on heating (gamma is about three times alpha)."),
                ("\U0001F525", "Heat Q = m c delta-T; a change of state needs latent heat."),
                ("☀️", "Heat travels by conduction, convection and radiation.")],
        words=[("\U0001F321️", "temperature"), ("\U0001F504", "triple point"), ("\U0001F4CF", "expansion"), ("\U0001F9CA", "specific heat"),
               ("\U0001F4A7", "latent heat"), ("\U0001F9F1", "conduction"), ("\U0001F4A8", "convection"), ("☀️", "radiation")],
        remember="A black body radiates energy in proportion to the fourth power of its temperature.",
        pick=[("The Kelvin scale is fixed by the triple point / melting point of water.", "triple point"),
              ("On heating, a solid usually expands / contracts.", "expands"),
              ("Water has its maximum density near 4 / 100 degrees Celsius.", "4"),
              ("A good conductor feels colder / warmer to the touch on a cold day.", "colder")],
        blanks=[("\U0001F321️", "On the absolute scale, temperature is measured in %s.", "kelvin"),
                ("\U0001F9CA", "The heat to raise unit mass by one degree is the %s heat.", "specific"),
                ("\U0001F4A7", "The heat absorbed during a change of state is called %s heat.", "latent"),
                ("\U0001F9F1", "Heat transfer through a solid, without the solid moving, is %s.", "conduction")],
        ask=[("What is the SI unit of temperature?", "The <b>kelvin</b>."),
             ("What is latent heat?", "Heat taken in or given out during a <b>change of state</b> at constant temperature."),
             ("Why does a brass tumbler feel colder than a wooden tray?", "Brass is a good <b>conductor</b> and draws heat away faster.")]),
    4: dict(  # Thermodynamics
        teach="This chapter sets out the laws of thermodynamics. The first law is energy conservation: heat "
              "supplied raises internal energy and does work (delta-Q = delta-U + delta-W). The second law limits "
              "how heat can be turned into work, giving heat engines an efficiency below one, with the reversible "
              "Carnot engine as the ideal. Processes may be isothermal, adiabatic, isobaric or isochoric.",
        points=[("⚙️", "First law: delta-Q = delta-U + delta-W (energy is conserved)."),
                ("\U0001F504", "Isothermal keeps temperature fixed; adiabatic exchanges no heat."),
                ("\U0001F525", "A heat engine's efficiency is one minus the heat rejected over heat taken in."),
                ("❄️", "The second law forbids turning heat fully into work.")],
        words=[("⚙️", "first law"), ("\U0001F321️", "internal energy"), ("\U0001F4A8", "work"), ("\U0001F504", "adiabatic"),
               ("\U0001F31E", "isothermal"), ("\U0001F682", "heat engine"), ("❄️", "refrigerator"), ("♻️", "Carnot")],
        remember="No engine can be more efficient than a reversible Carnot engine between the same temperatures.",
        pick=[("The first law of thermodynamics is a statement of energy conservation / entropy.", "energy conservation"),
              ("In an adiabatic process the heat exchanged is zero / maximum.", "zero"),
              ("For a gas, Cp is greater / smaller than Cv.", "greater"),
              ("A Carnot engine is the ideal reversible / irreversible engine.", "reversible")],
        blanks=[("⚙️", "Heat supplied equals the change in internal energy plus the %s done.", "work"),
                ("\U0001F504", "A process with no heat exchange with the surroundings is %s.", "adiabatic"),
                ("\U0001F31E", "A process at constant temperature is called %s.", "isothermal"),
                ("\U0001F682", "A device that turns heat into work is a heat %s.", "engine")],
        ask=[("State the first law of thermodynamics.", "<b>Heat supplied = change in internal energy + work done</b>."),
             ("What is an adiabatic process?", "One in which <b>no heat is exchanged</b> with the surroundings."),
             ("Why is Cp greater than Cv?", "At constant pressure, extra heat also does <b>work pushing the piston</b>.")]),
    5: dict(  # Kinetic Theory
        teach="This chapter explains gases as huge numbers of tiny molecules in random motion, making elastic "
              "collisions. Pressure is one-third of density times mean square speed, and the average kinetic "
              "energy per molecule is three-halves k T, so temperature measures molecular motion. The theory "
              "gives the ideal gas law, the rms speed, the mean free path and the equipartition of energy.",
        points=[("\U0001F4A8", "A gas is many tiny molecules in random, elastic motion."),
                ("\U0001F321️", "Average kinetic energy per molecule is three-halves k T."),
                ("\U0001F680", "The rms speed is the square root of 3kT over m; lighter molecules move faster."),
                ("⚖️", "Each degree of freedom carries an average energy of half k T.")],
        words=[("\U0001F4A8", "molecule"), ("\U0001F321️", "temperature"), ("\U0001F680", "rms speed"), ("\U0001F4CF", "mean free path"),
               ("\U0001F9EE", "Avogadro"), ("⚖️", "equipartition"), ("\U0001F504", "elastic collision"), ("\U0001F321️", "ideal gas")],
        remember="At a given temperature all gases have the same average molecular kinetic energy.",
        pick=[("Pressure of a gas comes from molecules colliding with the walls / each other.", "the walls"),
              ("Average kinetic energy of a molecule depends on temperature / pressure.", "temperature"),
              ("A lighter molecule has a higher / lower rms speed at the same temperature.", "higher"),
              ("One mole of an ideal gas at STP fills 22.4 / 2.24 litres.", "22.4")],
        blanks=[("\U0001F4A8", "In kinetic theory, molecules make perfectly %s collisions.", "elastic"),
                ("\U0001F680", "The square root of the mean square speed is the %s speed.", "rms"),
                ("\U0001F4CF", "The average distance a molecule moves between collisions is the mean free %s.", "path"),
                ("\U0001F9EE", "The number of molecules in one mole is %s number.", "Avogadro's")],
        ask=[("How is temperature linked to molecular motion?", "Average kinetic energy per molecule is <b>three-halves k T</b>."),
             ("What is the rms speed of a molecule?", "The <b>square root of 3kT over m</b>."),
             ("Why do heavier molecules move slower at a given temperature?", "All share the <b>same average kinetic energy</b>, so more mass means less speed.")]),
    6: dict(  # Oscillations
        teach="This chapter studies oscillations. In simple harmonic motion the restoring force is proportional "
              "to the displacement and points back to the mean position (F = -k x), so x = A cos(omega t + phi). "
              "The maximum speed is omega A and the maximum acceleration is omega-squared A, energy stays "
              "constant, and a loaded spring and a simple pendulum are the standard examples.",
        points=[("〰️", "In SHM the restoring force is proportional to displacement: F = -k x."),
                ("\U0001F504", "Displacement is x = A cos(omega t + phi); amplitude A, phase omega t + phi."),
                ("⚡", "Maximum speed is omega A; maximum acceleration is omega-squared A."),
                ("\U0001F552", "A spring has T = 2 pi root(m/k); a pendulum T = 2 pi root(L/g).")],
        words=[("〰️", "oscillation"), ("\U0001F504", "SHM"), ("\U0001F4CF", "amplitude"), ("⏱️", "period"),
               ("\U0001F501", "frequency"), ("\U0001F552", "pendulum"), ("\U0001F529", "spring"), ("\U0001F4C9", "damping")],
        remember="In SHM the period does not depend on the amplitude or the energy of the oscillation.",
        pick=[("In SHM the restoring force is proportional to displacement / velocity.", "displacement"),
              ("The period of a simple pendulum depends on its length / mass.", "length"),
              ("Maximum speed in SHM occurs at the mean / extreme position.", "mean"),
              ("In damped motion the amplitude grows / decreases with time.", "decreases")],
        blanks=[("〰️", "Motion that repeats at equal intervals of time is called %s motion.", "periodic"),
                ("\U0001F4CF", "The maximum displacement from the mean position is the %s.", "amplitude"),
                ("\U0001F552", "The period of a simple pendulum is 2 pi times the root of L over %s.", "g"),
                ("\U0001F4C9", "Oscillation whose amplitude falls with time is called %s.", "damped")],
        ask=[("What is simple harmonic motion?", "Motion where the restoring force is <b>proportional to displacement</b> (F = -k x)."),
             ("On what does a simple pendulum's period depend?", "Its <b>length</b> and g, not its mass or amplitude."),
             ("Where is the speed maximum in SHM?", "At the <b>mean position</b>.")]),
    7: dict(  # Waves
        teach="This chapter is about waves, which carry energy, not matter. Transverse waves need rigidity while "
              "longitudinal waves travel in all media, and a travelling wave obeys v = nu times lambda. The speed "
              "on a string is root(T/mu) and in a gas is root(gamma P/rho). Superposition gives standing waves, "
              "harmonics in strings and pipes, beats, and the Doppler shift.",
        points=[("\U0001F30A", "A wave transfers energy and momentum, not matter."),
                ("↔️", "Transverse waves need rigidity; longitudinal waves travel in all media."),
                ("\U0001F4CF", "For any wave, speed v = nu times lambda, set by the medium."),
                ("\U0001F3B5", "Superposition gives standing waves, harmonics and beats.")],
        words=[("\U0001F30A", "wave"), ("↔️", "transverse"), ("\U0001F4A8", "longitudinal"), ("\U0001F4CF", "wavelength"),
               ("\U0001F501", "frequency"), ("\U0001F3B8", "standing wave"), ("\U0001F941", "beats"), ("\U0001F693", "Doppler")],
        remember="The speed of a mechanical wave depends on the medium, not on the speed of the source.",
        pick=[("A wave transfers energy / matter from place to place.", "energy"),
              ("Sound in air is a transverse / longitudinal wave.", "longitudinal"),
              ("The speed of sound in air rises / falls with temperature.", "rises"),
              ("The points of no motion in a standing wave are nodes / antinodes.", "nodes")],
        blanks=[("\U0001F30A", "A wave carries energy without carrying %s.", "matter"),
                ("\U0001F4CF", "The distance between two successive crests is the %s.", "wavelength"),
                ("\U0001F3B8", "The points of zero displacement in a standing wave are called %s.", "nodes"),
                ("\U0001F941", "The throbbing from two close frequencies gives %s.", "beats")],
        ask=[("What does a wave carry?", "<b>Energy and momentum</b>, not matter."),
             ("How are speed, frequency and wavelength related?", "<b>v = frequency times wavelength</b>."),
             ("What is a node?", "A point of <b>no motion</b> in a standing wave.")]),
}

SUMMARY, QBANK = sheets("class11_physics2", DATA, "en")
