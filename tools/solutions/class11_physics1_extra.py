# -*- coding: utf-8 -*-
"""Class 11 Physics Part I (NCERT, keph1 series, Reprint 2026-27): notes for the
Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (keph101-keph107). Each chapter gives
a short "what this chapter teaches" line, the key points and words, and a set of
pick / blanks / ask items for the Question Bank. Senior-secondary content, kept
in plain words.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Units and Measurement
        teach="This chapter is about how we measure. It covers the SI system and its seven base units, "
              "significant figures (how precision is reported), the dimensions of physical quantities, and "
              "dimensional analysis - a quick way to check equations and even to guess relations.",
        points=[("\U0001F4CF", "A measurement is a number with a unit; SI has seven base units."),
                ("\U0001F522", "Significant figures show the precision of a measurement."),
                ("\U0001F4D0", "Dimensions express a quantity through M, L, T and the other base quantities."),
                ("\U0001F9EE", "Dimensional analysis checks equations and can guess a relation.")],
        words=[("\U0001F4CF", "unit"), ("\U0001F522", "significant"), ("\U0001F4D0", "dimension"), ("⚖️", "kilogram"),
               ("⏱️", "second"), ("\U0001F9F5", "metre"), ("\U0001F9EE", "magnitude"), ("\U0001F52C", "precision")],
        remember="A mere change of units never changes the number of significant figures.",
        pick=[("The SI unit of mass is the kilogram / newton.", "kilogram"),
              ("The number 0.2370 has three / four significant figures.", "four"),
              ("The dimensions of force are [M L T-2] / [M L2 T-2].", "[M L T-2]"),
              ("Acceleration due to gravity is independent of the mass / shape of the falling body.", "mass")],
        blanks=[("\U0001F9F5", "The SI unit of length is the %s.", "metre"),
                ("\U0001F522", "Reliable digits plus the first uncertain digit are called %s figures.", "significant"),
                ("\U0001F4D0", "The powers of the base quantities in a quantity are its %s.", "dimensions"),
                ("\U0001F9EE", "Checking that both sides of an equation have the same dimensions is the principle of %s.", "homogeneity")],
        ask=[("How many base units are there in SI?", "<b>Seven</b> base units."),
             ("What does dimensional analysis let us check?", "The <b>dimensional consistency</b> of an equation."),
             ("Why report a measurement in scientific notation?", "It removes <b>ambiguity</b> about trailing zeros and shows the precision.")]),
    2: dict(  # Motion in a Straight Line
        teach="This chapter describes motion along a line (kinematics). It builds the ideas of instantaneous "
              "velocity and acceleration, the kinematic equations for uniform acceleration, free fall under "
              "gravity, and relative velocity - all without asking yet what causes the motion.",
        points=[("\U0001F682", "Velocity is the rate of change of position - the slope of the x-t graph."),
                ("\U0001F4C8", "Acceleration is the rate of change of velocity - the slope of the v-t graph."),
                ("\U0001F9EE", "For uniform acceleration: v = v0 + at, x = v0t + half at2, v2 = v02 + 2ax."),
                ("\U0001F34E", "In free fall the acceleration is g, directed downward.")],
        words=[("\U0001F682", "motion"), ("\U0001F4CD", "position"), ("➡️", "velocity"), ("\U0001F4C8", "acceleration"),
               ("\U0001F34E", "free fall"), ("⏱️", "instant"), ("\U0001F4CF", "displacement"), ("\U0001F501", "relative")],
        remember="The area under a velocity-time graph equals the displacement.",
        pick=[("Instantaneous velocity is the slope of the tangent to the x-t / v-t graph.", "x-t"),
              ("In free fall the acceleration is g / zero.", "g"),
              ("Average speed is greater than or equal to the magnitude of average velocity / displacement.", "velocity"),
              ("For motion at uniform velocity the acceleration is zero / maximum.", "zero")],
        blanks=[("\U0001F4C8", "Acceleration is the rate of change of %s.", "velocity"),
                ("\U0001F4CF", "The area under a velocity-time graph gives the %s.", "displacement"),
                ("\U0001F34E", "A body falling freely has acceleration equal to %s.", "g"),
                ("\U0001F9EE", "For uniform acceleration, v = v0 + a times %s.", "t")],
        ask=[("What is instantaneous velocity?", "The <b>limit</b> of the average velocity as the time interval goes to zero."),
             ("What does the slope of a v-t graph give?", "The <b>acceleration</b>."),
             ("What is the acceleration in free fall?", "<b>g</b> (about 9.8 m/s2), directed downward.")]),
    3: dict(  # Motion in a Plane
        teach="This chapter extends motion to two dimensions using vectors. It covers adding and resolving "
              "vectors, motion in a plane with constant acceleration, projectile motion (whose path is a "
              "parabola), and uniform circular motion with its centripetal acceleration.",
        points=[("\U0001F9ED", "A vector has magnitude and direction; a scalar has only magnitude."),
                ("➕", "Vectors add by the triangle or parallelogram law, or by components."),
                ("\U0001F3AF", "A projectile follows a parabola; its range is greatest at 45 degrees."),
                ("\U0001F300", "In uniform circular motion the centripetal acceleration is v2/R toward the centre.")],
        words=[("\U0001F9ED", "vector"), ("\U0001F522", "scalar"), ("➕", "resultant"), ("\U0001F4D0", "component"),
               ("\U0001F3AF", "projectile"), ("\U0001F300", "circular"), ("⬇️", "centripetal"), ("\U0001F4CF", "magnitude")],
        remember="A projectile's horizontal range is greatest at a launch angle of 45 degrees.",
        pick=[("A quantity with magnitude and direction is a vector / scalar.", "vector"),
              ("The path of a projectile is a parabola / circle.", "parabola"),
              ("Centripetal acceleration points toward the centre / tangent.", "centre"),
              ("Impulse is a vector / scalar quantity.", "vector")],
        blanks=[("\U0001F9ED", "A quantity having both magnitude and direction is a %s.", "vector"),
                ("\U0001F3AF", "The path of a projectile is a %s.", "parabola"),
                ("\U0001F300", "In uniform circular motion the acceleration points toward the %s.", "centre"),
                ("\U0001F4D0", "Splitting a vector into perpendicular parts is called %s.", "resolution")],
        ask=[("How do a scalar and a vector differ?", "A <b>vector</b> has direction; a <b>scalar</b> does not."),
             ("At what angle is a projectile's range greatest?", "At <b>45 degrees</b>."),
             ("What is centripetal acceleration?", "<b>v2/R</b>, directed toward the centre of the circle.")]),
    4: dict(  # Laws of Motion
        teach="This chapter gives Newton's three laws of motion. It introduces momentum and impulse, the "
              "conservation of momentum, the force of friction (static, kinetic and rolling), and the dynamics "
              "of circular motion, including why a banked road helps a car turn.",
        points=[("\U0001F9F2", "First law: a body keeps its state of rest or uniform motion unless a net force acts."),
                ("\U0001F4A5", "Second law: F = ma - force equals the rate of change of momentum."),
                ("↔️", "Third law: every action has an equal and opposite reaction."),
                ("\U0001F6DE", "Friction opposes relative motion; static friction self-adjusts up to its limit.")],
        words=[("\U0001F9F2", "inertia"), ("\U0001F4A5", "force"), ("⚡", "momentum"), ("\U0001F44A", "impulse"),
               ("↔️", "reaction"), ("\U0001F6DE", "friction"), ("\U0001F501", "newton"), ("⬇️", "weight")],
        remember="F = ma - the net force equals mass times acceleration.",
        pick=[("The SI unit of force is the newton / joule.", "newton"),
              ("Momentum is the product of mass and velocity / acceleration.", "velocity"),
              ("Friction opposes relative motion / weight.", "relative motion"),
              ("Kinetic friction is less / greater than the maximum static friction.", "less")],
        blanks=[("\U0001F4A5", "The net force on a body equals its mass times its %s.", "acceleration"),
                ("⚡", "The product of mass and velocity is called %s.", "momentum"),
                ("↔️", "To every action there is an equal and opposite %s.", "reaction"),
                ("\U0001F6DE", "The force that opposes relative motion between surfaces is %s.", "friction")],
        ask=[("State Newton's second law.", "The <b>net force</b> equals the rate of change of momentum (F = ma)."),
             ("What is impulse?", "<b>Force times time</b>, equal to the change in momentum."),
             ("Why are we able to walk?", "<b>Friction</b> between our feet and the ground pushes us forward.")]),
    5: dict(  # Work, Energy and Power
        teach="This chapter is about work, energy and power. It gives the work-energy theorem, kinetic and "
              "potential energy, conservative forces and the conservation of mechanical energy, the idea of "
              "power, and the physics of elastic and inelastic collisions.",
        points=[("\U0001F4AA", "Work is force times displacement along it; the net work equals the change in KE."),
                ("\U0001F50B", "Mechanical energy (KE + PE) is conserved when only conservative forces act."),
                ("⚡", "Power is the rate of doing work; P = F dot v, measured in watts."),
                ("\U0001F3B1", "In any collision momentum is conserved; kinetic energy only if it is elastic.")],
        words=[("\U0001F4AA", "work"), ("\U0001F3C3", "kinetic"), ("⛰️", "potential"), ("\U0001F50B", "energy"),
               ("⚡", "power"), ("\U0001F3B1", "collision"), ("\U0001F300", "elastic"), ("\U0001F527", "conservative")],
        remember="Momentum is conserved in every collision; kinetic energy only in an elastic one.",
        pick=[("The work-energy theorem relates work to the change in kinetic / potential energy.", "kinetic"),
              ("The SI unit of power is the watt / joule.", "watt"),
              ("Mechanical energy is conserved when only conservative / frictional forces act.", "conservative"),
              ("In an elastic collision the kinetic energy is conserved / lost.", "conserved")],
        blanks=[("\U0001F4AA", "The net work done on a body equals its change in %s energy.", "kinetic"),
                ("⚡", "The rate of doing work is called %s.", "power"),
                ("\U0001F50B", "When only conservative forces act, the total %s energy is conserved.", "mechanical"),
                ("\U0001F3B1", "In every collision the total linear %s is conserved.", "momentum")],
        ask=[("State the work-energy theorem.", "The <b>net work</b> done equals the change in <b>kinetic energy</b>."),
             ("What is power?", "The <b>rate</b> of doing work (P = F dot v), in watts."),
             ("What is conserved in an elastic collision?", "Both <b>momentum and kinetic energy</b>.")]),
    6: dict(  # System of Particles and Rotational Motion
        teach="This chapter treats extended bodies. It covers the centre of mass, torque and angular momentum, "
              "the conditions for equilibrium, the moment of inertia (the rotational analogue of mass), the "
              "kinematics and dynamics of rotation, and the conservation of angular momentum.",
        points=[("⚖️", "The centre of mass moves as if all the mass and external force act there."),
                ("\U0001F527", "Torque (r cross F) is the rotational analogue of force."),
                ("\U0001F300", "Moment of inertia is the rotational analogue of mass; K = half I omega2."),
                ("\U0001F4AB", "With no external torque, angular momentum L = I omega is conserved.")],
        words=[("⚖️", "centre of mass"), ("\U0001F527", "torque"), ("\U0001F4AB", "angular momentum"), ("\U0001F300", "moment of inertia"),
               ("\U0001F3AF", "radius of gyration"), ("\U0001F504", "rotation"), ("⚙️", "flywheel"), ("\U0001F4D0", "equilibrium")],
        remember="With no external torque, the angular momentum I omega stays constant.",
        pick=[("The rotational analogue of force is torque / momentum.", "torque"),
              ("The rotational analogue of mass is the moment of inertia / weight.", "moment of inertia"),
              ("A skater spins faster when she pulls her arms in / out.", "in"),
              ("For a solid sphere the moment of inertia is 2/5 MR2 / MR2.", "2/5 MR2")],
        blanks=[("\U0001F527", "The turning effect of a force is called %s.", "torque"),
                ("\U0001F300", "The rotational analogue of mass is the moment of %s.", "inertia"),
                ("\U0001F4AB", "When the external torque is zero, angular %s is conserved.", "momentum"),
                ("⚖️", "The point where all the mass seems concentrated is the centre of %s.", "mass")],
        ask=[("What is torque?", "The <b>turning effect</b> of a force (r cross F)."),
             ("Why does a skater spin faster with arms pulled in?", "She lowers her <b>moment of inertia</b>, so omega rises (I omega is constant)."),
             ("What is the moment of inertia of a ring about its central axis?", "<b>MR2</b>.")]),
    7: dict(  # Gravitation
        teach="This closing chapter is about gravity. It gives Kepler's laws of planetary motion, Newton's "
              "universal law of gravitation, how g varies with height and depth, gravitational potential "
              "energy, the escape speed, and the motion and energy of earth satellites.",
        points=[("\U0001F30D", "Every two masses attract with F = G m1 m2 / r2."),
                ("\U0001FA90", "Kepler's laws: elliptical orbits, equal areas in equal times, T2 proportional to R3."),
                ("\U0001F680", "The escape speed from Earth is root(2gR), about 11.2 km/s."),
                ("\U0001F6F0️", "A satellite's total energy is negative; it is in free fall around Earth.")],
        words=[("\U0001F30D", "gravitation"), ("\U0001FA90", "orbit"), ("\U0001F34E", "g"), ("\U0001F680", "escape speed"),
               ("\U0001F6F0️", "satellite"), ("⚖️", "weight"), ("\U0001F4C9", "potential"), ("\U0001F30C", "Kepler")],
        remember="The escape speed from Earth is about 11.2 km/s, independent of the body's mass.",
        pick=[("Acceleration due to gravity decreases / increases with altitude.", "decreases"),
              ("Escape speed depends on the mass of the body / height of the location.", "height of the location"),
              ("A satellite's total energy is negative / positive.", "negative"),
              ("Kepler's third law says T2 is proportional to R3 / R2.", "R3")],
        blanks=[("\U0001F30D", "The gravitational force between two masses is always an %s force.", "attractive"),
                ("\U0001F680", "The minimum speed needed to leave Earth forever is the %s speed.", "escape"),
                ("\U0001F34E", "The acceleration due to gravity %s with height above the surface.", "decreases"),
                ("\U0001F6F0️", "The total energy of an orbiting satellite is %s.", "negative")],
        ask=[("State Kepler's third law.", "The square of the period is proportional to the <b>cube of the orbit radius</b> (T2 proportional to R3)."),
             ("What is the escape speed from Earth?", "About <b>11.2 km/s</b>."),
             ("Why is a satellite's total energy negative?", "It is <b>bound</b> to Earth; a zero or positive energy would let it escape.")]),
}

SUMMARY, QBANK = sheets("class11_physics1", DATA, "en")
