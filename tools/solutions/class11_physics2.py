"""Class 11 Physics Part II (NCERT, code keph2): illustrated solution cards.

Same house style as the other StudySphere modules. Every answer is grounded in
the official NCERT chapter PDFs (keph201-keph207, Reprint 2026-27) that were
downloaded and read. The chapter text, the "Points to Ponder" and the end-of-
chapter Exercises are the source of truth. Numerical answers were recomputed and
checked; derivation, graph-reading and figure-only items are marked own(...)
instead of inventing a value. The book keeps the senior-secondary chapter
numbering (8-14), shown here as chapters 1-7 of Physics Part II.
"""
from solution_kit import *  # noqa: F401,F403


# --------------------------------------------------- Chapter 1: Solids --------
def ch1():
    s = []
    s.append(card(1, "Stress, strain and Hooke's law", "167 to 172",
        do("\U0001F9F1", "Answer about how solids deform."),
        answers((("What is stress?", "the internal " + key("restoring force per unit area") + " set up in a body under a deforming force (stress = F/A); its SI unit is the " + key("pascal (Pa = N/m²)")),
                 ("What is strain?", "the " + key("fractional change") + " in a dimension, such as ΔL/L; it is a " + key("pure number") + " with no units"),
                 ("Name the three kinds of stress and strain.", key("tensile (longitudinal)") + ", " + key("shearing") + ", and " + key("hydraulic (volume)") + " stress, each with its matching strain"),
                 ("State Hooke's law.", "within the " + key("elastic limit") + ", stress is " + key("directly proportional to strain") + ", so stress/strain is a constant called the modulus of elasticity"),
                 ("What is the elastic limit?", "the maximum stress up to which a body " + key("regains its original shape") + " once the load is removed; beyond it the deformation becomes permanent"))),
        tip("Elastic vs plastic:", "a body that returns to its shape (a steel spring) is elastic; putty or mud, which stay deformed, are plastic.")))
    s.append(card(2, "The elastic moduli", "172 to 177",
        do("\U0001F4D0", "Answer about the three moduli of elasticity."),
        answers((("What is Young's modulus Y?", key("longitudinal stress ÷ longitudinal strain") + " = (F/A) ÷ (ΔL/L); it measures resistance to a change in length and matters only for solids"),
                 ("What is the shear modulus G?", key("shearing stress ÷ shearing strain") + " (also called the modulus of rigidity); it describes a change in shape"),
                 ("What is the bulk modulus B?", "B = −p ÷ (ΔV/V) — the response to a " + key("uniform pressure") + " that changes volume; it applies to " + key("solids, liquids and gases")),
                 ("Which is more elastic, steel or rubber?", key("steel") + " — its Young's modulus is far larger, so it needs a much bigger force for the same strain"),
                 ("What elastic energy is stored?", "per unit volume the body stores " + key("½ × stress × strain") + " as elastic potential energy"))),
        tip("Compressibility:", "the reciprocal of the bulk modulus (1/B) is the compressibility — gases have a very small B, so they compress easily.")))
    s.append(card(3, "Exercises 8.1 to 8.8", "177 to 178",
        do("\U0001F4DD", "Worked answers from the chapter Exercises."),
        answers((("8.1. Steel (L 4.7 m, A 3.0×10⁻⁵ m²) and copper (L 3.5 m, A 4.0×10⁻⁵ m²) stretch equally under the same load. Ratio Y_steel : Y_copper?", "since equal ΔL and equal F give Y ∝ L/A, the ratio = (4.7×4.0)/(3.5×3.0) ≈ " + key("1.8")),
                 ("8.3. From the stress-strain graphs (Fig. 8.10), which has greater Young's modulus and which is stronger?", key("A") + " has the greater Young's modulus (its line is steeper), and " + key("A is the stronger") + " material as it withstands more stress before fracturing"),
                 ("8.4. True or false, with reason.", "(a) Y of rubber greater than steel — " + key("False") + ", steel's Y is far larger; (b) stretching of a coil is set by its shear modulus — " + key("True") + ", a coil deforms mainly by twisting (shear)"),
                 ("8.5. Loads of Fig. 8.11: steel (1.5 m) carries 4+6 kg, brass (1.0 m) carries 6 kg, both 0.25 cm diameter. Elongations?", "steel ΔL ≈ " + key("1.5×10⁻⁴ m") + " and brass ΔL ≈ " + key("1.3×10⁻⁴ m")),
                 ("8.8. Copper, cross-section 15.2 mm × 19.1 mm, pulled with 44 500 N. Strain?", "stress = 44500/(2.903×10⁻⁴) ≈ 1.53×10⁸ Pa; strain = stress/Y = 1.53×10⁸/1.1×10¹¹ ≈ " + key("1.4×10⁻³")))),
        tip("8.6 (aluminium cube, shear):", "shear stress = 980/0.01 = 9.8×10⁴ Pa, shear strain = that ÷ 25 GPa = 3.92×10⁻⁶, so the face deflects ≈ 3.9×10⁻⁷ m.")))
    s.append(card(4, "Exercises 8.12 to 8.16", "178 to 179",
        do("\U0001F4DD", "More worked answers (bulk modulus)."),
        answers((("8.12. Water: volume 100.0 L, pressure rise 100 atm, final 100.5 L. Bulk modulus?", "Δp = 100×1.013×10⁵ = 1.013×10⁷ Pa; ΔV/V = 0.5/100 = 0.005; B = Δp ÷ (ΔV/V) ≈ " + key("2.0×10⁹ Pa")),
                 ("Why is B(water) so much larger than B(air)?", "at constant temperature air is " + key("far more compressible") + " — its molecules are widely spaced, so the same pressure change shrinks a gas thousands of times more than a liquid"),
                 ("8.13. Density of water where the pressure is 80.0 atm (surface density 1.03×10³ kg/m³)?", "ΔV/V = Δp/B = 8.1×10⁶/2.2×10⁹ ≈ 3.7×10⁻³, so density ≈ " + key("1.034×10³ kg/m³")),
                 ("8.16. By how much must the pressure on a litre of water change to compress it by one-thousandth of its volume?", "Δp = B × (ΔV/V) = 2.2×10⁹ × 0.001 ≈ " + key("2.2×10⁶ Pa")))),
        tip("8.2 (Fig. 8.9 graph):", own("read Young's modulus as the slope of the straight part and the yield strength as the stress where the curve bends over — take both values off the axes of the figure in your book."))))
    return s


# --------------------------------------------------- Chapter 2: Fluids --------
def ch2():
    s = []
    s.append(card(1, "Pressure in fluids", "180 to 188",
        do("\U0001F30A", "Answer about pressure, Pascal and Archimedes."),
        answers((("What is pressure in a fluid?", key("normal force per unit area") + " (P = F/A); it is a " + key("scalar") + " and its SI unit is the pascal (Pa)"),
                 ("How does pressure vary with depth?", "it increases with depth as " + key("P = P₀ + ρgh") + ", so pressure is the same at every point on one horizontal level"),
                 ("State Pascal's law.", "a pressure applied to an " + key("enclosed fluid") + " is transmitted " + key("undiminished to every part") + " — the principle of the hydraulic lift and brakes"),
                 ("State Archimedes' principle.", "a body in a fluid feels an upward " + key("buoyant force equal to the weight of fluid displaced")),
                 ("What is atmospheric pressure, and how is it measured?", "the weight of the air column per unit area, about " + key("1.013×10⁵ Pa") + ", measured with a " + key("mercury barometer")))),
        tip("Gauge vs absolute:", "a pressure gauge reads the excess over the atmosphere (gauge pressure); absolute pressure = atmospheric + gauge.")))
    s.append(card(2, "Flow, viscosity and surface tension", "188 to 199",
        do("\U0001F9EA", "Answer about moving fluids and surfaces."),
        answers((("What is the equation of continuity?", "for a steady, incompressible flow " + key("Av = constant") + ", so a fluid speeds up where the tube narrows (conservation of mass)"),
                 ("State Bernoulli's principle.", "along a streamline " + key("P + ½ρv² + ρgh = constant") + ", so where the speed is higher the pressure is lower"),
                 ("What is viscosity?", "the internal " + key("friction") + " between fluid layers; for liquids it " + key("falls with temperature") + ", for gases it rises"),
                 ("What is surface tension?", "the " + key("force per unit length") + " along a liquid surface (energy per unit area) that makes a free drop take a " + key("spherical") + " shape"),
                 ("What is the angle of contact?", "the angle the liquid surface makes with the solid; it is " + key("acute for water-glass") + " (wetting) and " + key("obtuse for mercury-glass") + " (non-wetting)"))),
        tip("Excess pressure:", "inside a liquid drop the excess pressure is 2T/r; inside a soap bubble (two surfaces) it is 4T/r.")))
    s.append(card(3, "Exercises 9.1 to 9.8", "199 to 201",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("9.1. Explain the three statements.", "(a) blood pressure is higher at the feet because of the " + key("taller column of blood (ρgh)") + "; (b) air pressure halves near 6 km because the atmosphere's " + key("density falls with height") + "; (c) hydrostatic pressure is a scalar because at a point it acts " + key("equally in all directions")),
                 ("9.5. A 50 kg girl balances on one circular heel of diameter 1.0 cm. Pressure on the floor?", "F = 50×9.8 = 490 N over area π(0.005)² = 7.85×10⁻⁵ m², so P ≈ " + key("6.2×10⁶ Pa")),
                 ("9.6. Height of a wine column (density 984 kg/m³) for normal atmospheric pressure?", "h = P/(ρg) = 1.013×10⁵/(984×9.8) ≈ " + key("10.5 m")),
                 ("9.8. Hydraulic lift for cars up to 3000 kg; load piston area 425 cm². Maximum pressure on the smaller piston?", "P = F/A = 3000×9.8/0.0425 ≈ " + key("6.9×10⁵ Pa")))),
        tip("9.4 (blow over the paper):", "fast-moving air above the paper has lower pressure (Bernoulli), so the higher pressure below lifts it horizontal.")))
    s.append(card(4, "Exercises 9.11 to 9.19", "200 to 201",
        do("\U0001F4DD", "More worked answers."),
        answers((("9.11. Can Bernoulli's equation describe water in a river rapid?", key("No") + " — the flow there is " + key("turbulent") + ", not steady and streamline, so Bernoulli's assumptions fail"),
                 ("9.14. Model wing: air speeds 70 m/s (top) and 63 m/s (below), area 2.5 m², air density 1.3 kg/m³. Lift?", "ΔP = ½ρ(v₁²−v₂²) = ½×1.3×(70²−63²) ≈ 605 Pa; lift = ΔP×A ≈ " + key("1.5×10³ N")),
                 ("9.19. Pressure inside a mercury drop of radius 3.00 mm (T = 0.465 N/m, atmosphere 1.01×10⁵ Pa)?", "excess pressure 2T/r = 2×0.465/0.003 = " + key("310 Pa") + ", so the inside pressure ≈ " + key("1.013×10⁵ Pa")),
                 ("9.2(e). Why is a free liquid drop always spherical?", "surface tension makes the liquid take the shape of " + key("least surface area") + " for its volume, and that shape is a sphere"))),
        tip("9.15 (Fig. 9.20):", own("one figure shows the tube widening where the streamlines crowd together — that is the incorrect one, since by continuity a wider tube must have more widely-spaced streamlines (slower flow). Pick it from the figure in your book."))))
    return s


# ------------------------------------------- Chapter 3: Thermal Properties ----
def ch3():
    s = []
    s.append(card(1, "Temperature and thermal expansion", "202 to 210",
        do("\U0001F321️", "Answer about temperature and expansion."),
        answers((("What is the difference between heat and temperature?", key("heat") + " is energy that flows because of a temperature difference; " + key("temperature") + " measures the degree of hotness and sets the direction of that flow"),
                 ("How are the Celsius, Fahrenheit and Kelvin scales related?", "t_F = (9/5)t_C + 32, and " + key("T = t_C + 273.15") + "; the Kelvin is the SI unit, fixed by the " + key("triple point of water (273.16 K)")),
                 ("What are the three coefficients of expansion?", key("linear (α)") + ", " + key("area (≈ 2α)") + " and " + key("volume (γ ≈ 3α)") + " expansion, each the fractional change per degree"),
                 ("Why does a lake freeze from the top?", "water has its " + key("maximum density near 4 °C (anomalous expansion)") + ", so the coldest water stays on top and ice forms there first"))),
        tip("Thermal stress:", "if an expanding rod is clamped so it cannot lengthen, a thermal stress YαΔT builds up inside it.")))
    s.append(card(2, "Heat transfer and specific heat", "210 to 221",
        do("\U0001F525", "Answer about calorimetry and heat flow."),
        answers((("What is specific heat capacity?", "the heat needed to raise " + key("unit mass by one degree") + " (Q = mcΔT); water's large value makes it a good coolant"),
                 ("What is latent heat?", "the heat absorbed or released during a " + key("change of state") + " at constant temperature — latent heat of fusion (melting) and of vaporisation (boiling)"),
                 ("Name the three modes of heat transfer.", key("conduction") + " (through solids), " + key("convection") + " (moving fluids), and " + key("radiation") + " (no medium needed)"),
                 ("State Newton's law of cooling.", "the rate of cooling is " + key("proportional to the temperature difference") + " between the body and its surroundings (for a small difference)"),
                 ("What does a black body do?", "it is a perfect " + key("absorber and emitter") + "; by Stefan's law it radiates energy ∝ " + key("T⁴")))),
        tip("Blackbody and greenhouse:", "the Earth would be freezing without its atmosphere, which traps outgoing infrared radiation — the natural greenhouse effect.")))
    s.append(card(3, "Exercises 10.1 to 10.13", "223 to 224",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("10.1. Triple points of neon (24.57 K) and CO₂ (216.55 K) on the Celsius and Fahrenheit scales?", "neon: " + key("−248.58 °C, −415.44 °F") + "; CO₂: " + key("−56.60 °C, −69.88 °F")),
                 ("10.6. A steel tape (correct at 27 °C) reads 63.0 cm on a 45 °C day (α = 1.2×10⁻⁵/K). Actual length?", "true length = 63.0×[1+1.2×10⁻⁵×(45−27)] ≈ " + key("63.0136 cm") + "; at 27 °C the tape is correct, so the rod reads " + key("63.0 cm")),
                 ("10.11. Glycerine has γ = 49×10⁻⁵/K. Fractional change in density for a 30 °C rise?", "Δρ/ρ ≈ −γΔT = −49×10⁻⁵×30 ≈ " + key("−0.015") + " (density falls by about 1.5 parts in 100)"),
                 ("10.13. A 2.5 kg copper block at 500 °C is placed on ice (c_Cu = 0.39 J/g·K, L_fusion = 335 J/g). Maximum ice melted?", "Q = 2500×0.39×500 = 4.875×10⁵ J; ice melted = Q/335 ≈ " + key("1.5 kg")))),
        tip("10.20 (cooling):", "cooling 80→50 °C takes 5 min, so k(65−20) gives k = 0.133/min; then 60→30 °C needs 30/(k×25) = 9 min.")))
    s.append(card(4, "Exercises 10.4 and 10.19", "223 to 225",
        do("\U0001F4DD", "More worked answers (concepts)."),
        answers((("10.4(a). Why is the triple point of water the standard fixed point?", "it occurs at a " + key("single, exactly reproducible pressure and temperature") + "; the ice and steam points depend on pressure, so they are less reliable"),
                 ("10.4(b). On the Kelvin scale, what is the other fixed point?", "only " + key("one fixed point") + " is needed — absolute zero is the natural second reference, with the triple point set at 273.16 K"),
                 ("10.19(b). Why does a brass tumbler feel colder than a wooden tray on a cold day?", "brass is a good " + key("conductor") + " and draws heat from the hand quickly; wood is a poor conductor, so it feels warmer"),
                 ("10.19(d). Why would the Earth be inhospitably cold without its atmosphere?", "the atmosphere " + key("traps infrared radiation") + " (greenhouse effect); with none, heat would radiate straight to space"))),
        tip("10.19(a):", "a good reflector is a poor emitter — a shiny surface both reflects and radiates little, which is why teapots are often polished.")))
    return s


# ------------------------------------------- Chapter 4: Thermodynamics --------
def ch4():
    s = []
    s.append(card(1, "The first law of thermodynamics", "226 to 233",
        do("⚙️", "Answer about heat, work and internal energy."),
        answers((("What is the first law of thermodynamics?", key("ΔQ = ΔU + ΔW") + " — heat supplied goes into raising the " + key("internal energy") + " and doing external work; it is energy conservation"),
                 ("What is an equation of state?", "a relation like " + key("PV = nRT") + " connecting the state variables of a system in equilibrium"),
                 ("What is a quasi-static process?", "one carried out " + key("so slowly") + " that the system is in equilibrium with its surroundings at every step"),
                 ("Compare isothermal and adiabatic processes.", key("isothermal") + ": temperature constant (PV = constant); " + key("adiabatic") + ": no heat exchange (PV^γ = constant)"),
                 ("What are Cp and Cv, and Mayer's relation?", "molar specific heats at constant pressure and volume, with " + key("Cp − Cv = R")))),
        tip("Why Cp > Cv:", "at constant pressure some heat also does work pushing the piston out, so more heat is needed for the same temperature rise.")))
    s.append(card(2, "The second law and heat engines", "233 to 241",
        do("\U0001F504", "Answer about engines, fridges and entropy."),
        answers((("What does a heat engine do?", "it takes heat Q₁ from a hot source, does work W, and rejects Q₂ to a sink; its " + key("efficiency η = 1 − Q₂/Q₁")),
                 ("What is a refrigerator?", "a heat engine run " + key("in reverse") + " — work is done to pump heat from a cold body to a hot one"),
                 ("State the second law of thermodynamics.", "no process can have its " + key("sole result the complete conversion of heat into work") + " (Kelvin) or the flow of heat from a cold to a hot body on its own (Clausius)"),
                 ("What is a reversible process?", "one that can be " + key("exactly retraced") + " with no energy dissipated; real processes with friction are irreversible"),
                 ("What is a Carnot engine?", "the ideal reversible engine; its efficiency " + key("η = 1 − T₂/T₁") + " is the maximum any engine between those temperatures can reach"))),
        tip("No perfect engine:", "even a Carnot engine cannot be 100 per cent efficient, because the sink temperature T₂ can never be absolute zero.")))
    s.append(card(3, "Exercises 11.1 to 11.5", "242 to 242",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("11.1. A geyser heats 3.0 L/min of water from 27 °C to 77 °C; heat of combustion 4.0×10⁴ J/g. Fuel used per minute?", "Q = 3000×4.2×50 = 6.3×10⁵ J/min; fuel = Q ÷ (4.0×10⁴) ≈ " + key("15.75 g/min")),
                 ("11.2. Heat to warm 2.0×10⁻² kg of nitrogen (N₂, M = 28) by 45 °C at constant pressure?", "n = 0.714 mol, Cp = (7/2)R = 29.05; Q = nCpΔT ≈ " + key("933 J")),
                 ("11.4. 3 moles of hydrogen at STP are compressed adiabatically to half the volume. Pressure increases by what factor?", "P₂/P₁ = (V₁/V₂)^γ = 2^1.4 ≈ " + key("2.64")),
                 ("11.5. Work 22.3 J is done on a gas adiabatically (A→B). Via another path B absorbs 9.35 cal. Net work done by the gas then?", "ΔU = +22.3 J (adiabatic); Q = 9.35×4.19 = 39.2 J; W = Q − ΔU ≈ " + key("16.9 J")))),
        tip("11.7 (power balance):", "if heat comes in at 100 W and work goes out at 75 W, the internal energy rises at 100 − 75 = 25 W.")))
    s.append(card(4, "Exercises 11.3 and 11.6", "242 to 242",
        do("\U0001F4DD", "More worked answers (concepts)."),
        answers((("11.3(a). Why need two bodies in thermal contact not settle at the mean temperature?", "the final temperature depends on each body's " + key("mass and specific heat") + ", not just the two temperatures, so the mean is reached only if these match"),
                 ("11.3(b). Why should a coolant have a high specific heat?", "a high specific heat lets it " + key("absorb a lot of heat") + " for only a small rise in its own temperature"),
                 ("11.3(c). Why does the air pressure in a car tyre rise during driving?", "friction heats the tyre and air; the " + key("temperature rises") + ", and by the gas law the pressure rises with it"),
                 ("11.6. Gas in A expands freely into evacuated B (equal volumes, insulated). Final state?", "(a) pressure " + key("halves") + "; (b) ΔU = " + key("0") + "; (c) ΔT = " + key("0") + "; (d) the intermediate states are " + key("not on the P-V-T surface") + " (not equilibrium states)"))),
        tip("Free expansion:", "a sudden expansion into vacuum does no work and exchanges no heat, so for an ideal gas the temperature is unchanged.")))
    return s


# ------------------------------------------- Chapter 5: Kinetic Theory --------
def ch5():
    s = []
    s.append(card(1, "The kinetic theory of gases", "244 to 252",
        do("\U0001F4A8", "Answer about molecules in motion."),
        answers((("What are the main assumptions of kinetic theory?", "a gas is many " + key("tiny molecules in random motion") + ", of negligible size, making " + key("perfectly elastic collisions") + ", with no force between them except during collisions"),
                 ("What is the kinetic interpretation of pressure?", "P = " + key("⅓ρ⟨v²⟩") + " — pressure comes from molecules " + key("colliding with the walls")),
                 ("How is temperature linked to molecular motion?", "the average kinetic energy per molecule = " + key("(3/2)kT") + ", so absolute temperature is a measure of mean molecular kinetic energy"),
                 ("What is the rms speed of a molecule?", "v_rms = " + key("√(3kT/m)") + " = √(3RT/M); lighter molecules move faster at the same temperature"),
                 ("What is the mean free path?", "the " + key("average distance") + " a molecule travels between successive collisions"))),
        tip("Equipartition of energy:", "each degree of freedom carries an average energy of ½kT, which is why diatomic gases have larger specific heats than monatomic ones.")))
    s.append(card(2, "Gas laws and specific heats", "248 to 256",
        do("\U0001F9EA", "Answer about the laws that follow from the theory."),
        answers((("How does kinetic theory give the ideal gas law?", "combining P = ⅓ρ⟨v²⟩ with the energy-temperature link yields " + key("PV = nRT")),
                 ("What is Avogadro's number, and the molar volume at STP?", key("6.022×10²³") + " molecules per mole; one mole of any ideal gas fills " + key("22.4 L at STP")),
                 ("What are the degrees of freedom of a gas molecule?", key("monatomic: 3") + " (translation); " + key("diatomic: 5") + " (3 translation + 2 rotation) at ordinary temperatures"),
                 ("What is γ for monatomic and diatomic gases?", key("5/3 ≈ 1.67") + " for monatomic and " + key("7/5 = 1.4") + " for diatomic gases"),
                 ("Why do real gas specific heats exceed the monatomic value?", "diatomic and polyatomic molecules store energy in " + key("rotation (and vibration)") + " as well as translation"))),
        tip("Chlorine's clue:", "chlorine's molar specific heat is larger than other diatomic gases because, being heavy, its molecules also vibrate at room temperature.")))
    s.append(card(3, "Exercises 12.1 to 12.7", "257 to 258",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("12.1. Fraction of molecular volume to actual volume for oxygen at STP (molecule diameter 3 Å)?", "molecular volume of one mole = N_A×(4/3)πr³ ≈ 8.5 cm³ against 22 400 cm³, a fraction ≈ " + key("4×10⁻⁴")),
                 ("12.2. Show the molar volume at STP is 22.4 L.", own("put n = 1, P = 1.013×10⁵ Pa, T = 273.15 K and R = 8.31 into V = nRT/P and evaluate — it comes to 0.0224 m³ = 22.4 L.")),
                 ("12.7. Average thermal energy (3/2)kT of a helium atom at 27 °C, 6000 K and 10 million K?", "(i) ≈ " + key("6.2×10⁻²¹ J") + "; (ii) ≈ " + key("1.24×10⁻¹⁹ J") + "; (iii) ≈ " + key("2.07×10⁻¹⁶ J")),
                 ("12.9. At what temperature does argon (M 39.9) have the same rms speed as helium (M 4.0) at −20 °C?", "T_Ar = (M_Ar/M_He)×T_He = (39.9/4.0)×253.15 ≈ " + key("2.52×10³ K")))),
        tip("Same energy, different speed:", "at a given temperature all gases share the same average kinetic energy, so a heavier molecule simply moves more slowly.")))
    s.append(card(4, "Exercises 12.3 and 12.6", "257 to 258",
        do("\U0001F4DD", "More worked answers."),
        answers((("12.3. The PV/T versus P plot (Fig. 12.8) for 1.00×10⁻³ kg oxygen.", "(a) the dotted line is " + key("ideal-gas behaviour") + " (PV/T constant); (b) " + key("T₁ > T₂") + "; (c) where the curves meet, PV/T = nR = (1/32)×8.31 ≈ " + key("0.26 J/K")),
                 ("12.3(d). What mass of hydrogen gives the same PV/T at low pressure?", "the same number of moles is needed, so mass = 0.03125×2.02 ≈ " + key("6.3×10⁻⁵ kg")),
                 ("12.6. Estimate the number of air molecules in a 25.0 m³ room at 27 °C and 1 atm.", "N = PV/(kT) = (1.013×10⁵×25)/(1.38×10⁻²³×300) ≈ " + key("6.1×10²⁶ molecules")),
                 ("12.5. An air bubble (1.0 cm³) rises from 40 m deep (12 °C) to the surface (35 °C). New volume?", "apply P₁V₁/T₁ = P₂V₂/T₂ with P₁ ≈ 4.9 atm; V₂ ≈ " + key("5.3 cm³")))),
        tip("12.6 method:", "use PV = NkT with Boltzmann's constant k = 1.38×10⁻²³ J/K to count molecules directly.")))
    return s


# ------------------------------------------- Chapter 6: Oscillations ----------
def ch6():
    s = []
    s.append(card(1, "Simple harmonic motion", "259 to 268",
        do("〰️", "Answer about periodic and simple harmonic motion."),
        answers((("What is periodic motion, and what is its period?", "motion that " + key("repeats at equal intervals") + "; the period T is the least time for one full repetition and frequency ν = 1/T"),
                 ("What is simple harmonic motion (SHM)?", "oscillation in which the restoring force is " + key("proportional to the displacement") + " and points back to the mean position: " + key("F = −kx")),
                 ("Write the displacement, and define amplitude and phase.", "x = " + key("A cos(ωt + φ)") + "; A is the maximum displacement (amplitude) and (ωt + φ) is the phase"),
                 ("What are the maximum speed and acceleration?", "v_max = " + key("ωA") + " at the mean position; a_max = " + key("ω²A") + " at the extreme positions"),
                 ("How does energy change during SHM?", "kinetic and potential energy interchange, but the " + key("total energy ½kA² stays constant")))),
        tip("SHM and circles:", "SHM is the projection of uniform circular motion onto a diameter — that is where x = A cosωt comes from.")))
    s.append(card(2, "Pendulum, springs and damping", "268 to 274",
        do("\U0001F552", "Answer about real oscillators."),
        answers((("What is the period of a loaded spring?", key("T = 2π√(m/k)") + " — it grows with mass and shrinks with a stiffer spring"),
                 ("What is the period of a simple pendulum?", key("T = 2π√(L/g)") + ", valid for small swings; it depends on length and g, not on the mass or amplitude"),
                 ("Why is a pendulum's motion only approximately SHM?", "the restoring force is −mg·sinθ, which equals −mgθ only for " + key("small angles")),
                 ("What is damped oscillation?", "oscillation whose amplitude " + key("decreases with time") + " because a resistive force (like air drag) removes energy"),
                 ("What is resonance?", "the large response when the driving frequency " + key("matches the natural frequency") + " of the oscillator"))),
        tip("Period, not amplitude:", "for SHM the period is independent of amplitude and energy — unlike planetary orbits, where the period depends on the orbit size.")))
    s.append(card(3, "Exercises 13.1 to 13.9", "274 to 276",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("13.1. Which examples are periodic? Swimmer's return trip; released bar magnet; rotating H₂ molecule; arrow from a bow.", key("Periodic") + ": the swinging bar magnet and the rotating hydrogen molecule. " + key("Not periodic") + ": a single return trip and the arrow's flight"),
                 ("13.2. Which are (nearly) SHM? Earth's rotation; mercury in a U-tube; ball in a smooth bowl; polyatomic vibration.", key("SHM") + ": mercury column in a U-tube and the ball in a bowl. " + key("Periodic, not SHM") + ": Earth's rotation and a polyatomic molecule's general vibration"),
                 ("13.6. Which a-x relations are SHM? a = 0.7x; a = −200x²; a = −10x; a = 100x³.", "only " + key("a = −10x") + ", because SHM needs acceleration ∝ −x (linear and opposite)"),
                 ("13.8. A spring balance reads 0–50 kg over 20 cm; a hung body oscillates with period 0.6 s. Its weight?", "k = 50×9.8/0.20 = 2450 N/m; m = k(T/2π)² ≈ 22.3 kg, so weight ≈ " + key("219 N")),
                 ("13.9. Spring k = 1200 N/m, mass 3 kg, pulled 2.0 cm. Frequency, max acceleration, max speed?", "ω = √(k/m) = 20 rad/s, so f ≈ " + key("3.2 Hz") + ", a_max = ω²A = " + key("8 m/s²") + ", v_max = ωA = " + key("0.4 m/s")))),
        tip("13.5 (signs at each point):", "in SHM the acceleration and force always point toward the mean position, while the velocity points along the direction of travel — read each sign from that rule.")))
    s.append(card(4, "Exercises 13.4 and 13.7", "275 to 276",
        do("\U0001F4DD", "More worked answers."),
        answers((("13.4. Which functions are SHM, periodic-not-SHM, or non-periodic?", "(a) sinωt − cosωt is " + key("SHM") + " (period 2π/ω); (b) sin³ωt and (d) cosωt+cos3ωt+cos5ωt are " + key("periodic, not SHM") + "; (c) 3cos(π/4−2ωt) is " + key("SHM") + " (period π/ω); (e) e^(−ω²t²) and (f) 1+ωt+ω²t² are " + key("non-periodic")),
                 ("13.7. x = A cos(ωt + φ) with ω = π/s, x(0) = 1 cm, v(0) = ω cm/s. Amplitude and phase?", "A = " + key("√2 cm") + " and φ = " + key("−3π/4") + " (or equivalently –5π/4)"),
                 ("13.7 (sine form). If x = B sin(ωt + α) instead?", "B = " + key("√2 cm") + " and α = " + key("−π/4")))),
        tip("Reading 13.3 (x-t plots):", own("a plot is periodic only if its exact shape repeats; read each period as the time for one full repeat straight off the graph in your book."))))
    return s


# ------------------------------------------- Chapter 7: Waves -----------------
def ch7():
    s = []
    s.append(card(1, "Waves and their description", "278 to 287",
        do("\U0001F30A", "Answer about what a wave is."),
        answers((("What does a wave carry?", "a wave transfers " + key("energy and momentum") + ", not matter, from one place to another through a medium"),
                 ("How do transverse and longitudinal waves differ?", key("transverse") + ": the medium moves perpendicular to the wave (needs rigidity); " + key("longitudinal") + ": the medium moves along the wave (compressions and rarefactions), possible in all media"),
                 ("Write the equation of a travelling wave.", "y(x,t) = " + key("A sin(kx − ωt + φ)") + ", with wave number k = 2π/λ and angular frequency ω = 2πν"),
                 ("What is the wave speed?", "v = " + key("νλ = ω/k") + "; it is set by the medium, not by the source"),
                 ("What sets the speed in a string and in a gas?", "on a string v = " + key("√(T/μ)") + "; in a gas (Laplace) v = " + key("√(γP/ρ)")))),
        tip("Sound in air:", "because γP/ρ depends on temperature but not pressure, the speed of sound is independent of pressure and rises with temperature and humidity.")))
    s.append(card(2, "Superposition, standing waves and beats", "287 to 296",
        do("\U0001F3B5", "Answer about waves meeting."),
        answers((("State the principle of superposition.", "when waves overlap the resultant displacement is the " + key("sum of the individual displacements")),
                 ("What is a standing wave?", "the pattern from two identical waves travelling in opposite directions; it has fixed " + key("nodes (no motion)") + " and " + key("antinodes (maximum motion)")),
                 ("What are the harmonics of a string fixed at both ends?", "frequencies " + key("νₙ = n×(v/2L)") + " — all integer multiples of the fundamental"),
                 ("How does an open pipe differ from a closed pipe?", "an " + key("open pipe") + " gives all harmonics (v/2L); a " + key("closed pipe") + " gives only the odd harmonics (v/4L)"),
                 ("What are beats?", "the slow throbbing when two slightly different frequencies combine; the " + key("beat frequency = |ν₁ − ν₂|")))),
        tip("Doppler effect:", "when a source and listener move relative to each other the observed frequency shifts — higher as they approach, lower as they recede.")))
    s.append(card(3, "Exercises 14.1 to 14.7", "297 to 298",
        do("\U0001F4DD", "Worked answers from the Exercises."),
        answers((("14.1. A 2.50 kg string, 20.0 m long, under 200 N tension. Time for a transverse jerk to cross it?", "μ = 2.5/20 = 0.125 kg/m; v = √(T/μ) = √1600 = 40 m/s; time = 20/40 = " + key("0.5 s")),
                 ("14.2. A stone dropped from a 300 m tower splashes; speed of sound 340 m/s. When is the splash heard at the top?", "fall time √(2×300/9.8) ≈ 7.82 s plus sound time 300/340 ≈ 0.88 s, so about " + key("8.7 s")),
                 ("14.3. Tension in a 12.0 m, 2.10 kg steel wire so a transverse wave travels at 343 m/s?", "μ = 0.175 kg/m; T = v²μ = 343²×0.175 ≈ " + key("2.06×10⁴ N")),
                 ("14.6. A bat's 1000 kHz sound meets water (v_air 340, v_water 1486 m/s). Wavelengths of the (a) reflected and (b) transmitted sound?", "(a) reflected stays in air: λ = 340/10⁶ = " + key("3.4×10⁻⁴ m") + "; (b) transmitted in water: λ = 1486/10⁶ ≈ " + key("1.5×10⁻³ m")),
                 ("14.7. Ultrasonic scanner at 4.2 MHz in tissue where sound travels 1.7 km/s. Wavelength?", "λ = v/ν = 1700/4.2×10⁶ ≈ " + key("4.1×10⁻⁴ m")))),
        tip("14.4 (speed of sound):", "v = √(γP/ρ); P/ρ stays fixed at a given temperature, so sound speed does not depend on pressure but grows with temperature and humidity.")))
    s.append(card(4, "Exercises 14.5 and 14.8", "298 to 298",
        do("\U0001F4DD", "More worked answers."),
        answers((("14.5. Which of these can represent a travelling wave: (a) (x−vt)², (b) log[(x+vt)/x₀], (c) 1/(x+vt)?", "none can represent a bounded travelling wave everywhere — each " + key("blows up or is not finite for all x and t") + "; a genuine wave must stay finite (though all are functions of x±vt)"),
                 ("14.8. y(x,t) = 3.0 sin(36t + 0.018x + π/4), x and y in cm. Is it travelling, and its speed and direction?", "a " + key("travelling wave moving in the −x direction") + " (x and t have the same sign); v = ω/k = 36/0.018 = " + key("20 m/s")),
                 ("14.8(b),(c). Amplitude, frequency and initial phase at the origin?", "amplitude = " + key("3.0 cm") + "; frequency = ω/2π = 36/2π ≈ " + key("5.7 Hz") + "; initial phase = " + key("π/4 rad")),
                 ("14.8(d). Least distance between two successive crests?", "that is one wavelength: λ = 2π/k = 2π/0.018 ≈ " + key("3.49 m")))),
        tip("Reading 14.8:", "a wave written with (ωt + kx) moves toward −x; with (ωt − kx) it moves toward +x — the relative sign of the two terms fixes the direction.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Mechanical Properties of Solids.pdf",
         title="Mechanical Properties of Solids",
         unit="Physics Part II &middot; Mechanical Properties of Solids", build=ch1),
    dict(number=2, file="02 - Mechanical Properties of Fluids.pdf",
         title="Mechanical Properties of Fluids",
         unit="Physics Part II &middot; Mechanical Properties of Fluids", build=ch2),
    dict(number=3, file="03 - Thermal Properties of Matter.pdf",
         title="Thermal Properties of Matter",
         unit="Physics Part II &middot; Thermal Properties of Matter", build=ch3),
    dict(number=4, file="04 - Thermodynamics.pdf",
         title="Thermodynamics",
         unit="Physics Part II &middot; Thermodynamics", build=ch4),
    dict(number=5, file="05 - Kinetic Theory.pdf",
         title="Kinetic Theory",
         unit="Physics Part II &middot; Kinetic Theory", build=ch5),
    dict(number=6, file="06 - Oscillations.pdf",
         title="Oscillations",
         unit="Physics Part II &middot; Oscillations", build=ch6),
    dict(number=7, file="07 - Waves.pdf",
         title="Waves",
         unit="Physics Part II &middot; Waves", build=ch7),
]

SOLUTIONS = CHAPTERS
