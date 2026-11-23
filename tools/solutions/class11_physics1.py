"""Class 11 Physics Part I (NCERT, keph1 series, Reprint 2026-27): worked
solution cards for the chapter-end Exercises.

Every answer is based on the actual NCERT pages (keph101-keph107) that were
downloaded and read. Numericals are worked and verified; derivations, proofs
and figure/graph-dependent items are marked own(...) and point the student back
to the book rather than inventing a specific picture answer. Exponents are shown
with <sup> tags so they render cleanly. g is taken as 9.8 m/s<sup>2</sup> unless
the NCERT exercise itself uses g = 10 m/s<sup>2</sup> (Chapter 4).
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Fill in the blanks and unit conversions", "10 to 11",
        do("\U0001F4CF", "Worked answers to Exercises 1.1 and 1.2."),
        answers(((
            "1.1(a) Volume of a cube of side 1 cm, in m<sup>3</sup>?",
            "1 cm = 10<sup>-2</sup> m, so V = (10<sup>-2</sup>)<sup>3</sup> = " + key("10<sup>-6</sup> m<sup>3</sup>")),
            ("1.1(b) Surface area of a solid cylinder, radius 2.0 cm, height 10.0 cm, in mm<sup>2</sup>?",
             "A = 2&pi;r(r+h) = 2&pi;(2)(12) &asymp; 150.8 cm<sup>2</sup> = " + key("1.5 &times; 10<sup>4</sup> mm<sup>2</sup>")),
            ("1.1(c) A vehicle moving at 18 km/h covers how far in 1 s?",
             "18 km/h = " + key("5 m/s") + ", so it covers " + key("5 m") + " in one second"),
            ("1.1(d) The relative density of lead is 11.3. Its density?",
             key("11.3 g cm<sup>-3</sup>") + " = " + key("11.3 &times; 10<sup>3</sup> kg m<sup>-3</sup>")),
            ("1.2 Convert the units.",
             "(a) 1 kg m<sup>2</sup> s<sup>-2</sup> = " + key("10<sup>7</sup> g cm<sup>2</sup> s<sup>-2</sup>") +
             "; (b) 1 m = " + key("1.06 &times; 10<sup>-16</sup> ly") +
             "; (c) 3.0 m s<sup>-2</sup> = " + key("3.9 &times; 10<sup>4</sup> km h<sup>-2</sup>") +
             "; (d) G = " + key("6.67 &times; 10<sup>-8</sup> cm<sup>3</sup> s<sup>-2</sup> g<sup>-1</sup>")))),
        tip("Remember:", "a mere change of units never changes the number of significant figures in a measurement.")))
    s.append(card(2, "Significant figures and measuring", "11 to 12",
        do("\U0001F4CF", "Worked answers to Exercises 1.6, 1.7, 1.9-1.12."),
        answers(((
            "1.6 Which is the most precise device for measuring length?",
            "(c) the " + key("optical instrument") + " (least count &asymp; one wavelength of light, ~10<sup>-7</sup> m) beats the vernier (5&times;10<sup>-5</sup> m) and the screw gauge (10<sup>-5</sup> m)"),
            ("1.7 Hair width 3.5 mm under a microscope of magnification 100. True thickness?",
             "thickness = 3.5 mm &divide; 100 = " + key("0.035 mm") + " (3.5 &times; 10<sup>-2</sup> mm)"),
            ("1.9 Area 1.75 cm<sup>2</sup> on a slide becomes 1.55 m<sup>2</sup> on screen. Linear magnification?",
             "area ratio = 1.55 m<sup>2</sup> &divide; 1.75 cm<sup>2</sup> &asymp; 8857, so linear magnification = &radic;8857 &asymp; " + key("94")),
            ("1.10 Number of significant figures.",
             "(a) 0.007 m<sup>2</sup> &rarr; " + key("1") + "; (b) 2.64&times;10<sup>24</sup> kg &rarr; " + key("3") + "; (c) 0.2370 g cm<sup>-3</sup> &rarr; " + key("4") + "; (d) 6.320 J &rarr; " + key("4") + "; (e) 6.032 N m<sup>-2</sup> &rarr; " + key("4") + "; (f) 0.0006032 m<sup>2</sup> &rarr; " + key("4")),
            ("1.11 Sheet 4.234 m &times; 1.005 m &times; 2.01 cm. Area and volume?",
             "area &asymp; " + key("8.72 m<sup>2</sup>") + " and volume &asymp; " + key("0.0855 m<sup>3</sup>") + " (3 significant figures, set by 2.01 cm)"),
            ("1.12 Box 2.30 kg, plus gold 20.15 g and 20.17 g.",
             "(a) total mass = " + key("2.34 kg") + " (least decimal places); (b) difference = " + key("0.02 g")))),
        tip("Two rules:", "in multiplication or division keep the fewest significant figures; in addition or subtraction keep the fewest decimal places.")))
    s.append(card(3, "Dimensions and estimation", "10 to 12",
        do("\U0001F9EE", "Worked answers to Exercises 1.3, 1.5, 1.13-1.15, 1.17."),
        answers(((
            "1.3 A calorie in units where mass = &alpha; kg, length = &beta; m, time = &gamma; s?",
            "energy has dimensions [M L<sup>2</sup> T<sup>-2</sup>], so 1 cal = 4.2 J becomes a magnitude " + key("4.2 &alpha;<sup>-1</sup> &beta;<sup>-2</sup> &gamma;<sup>2</sup>") + " in the new units"),
            ("1.5 New length unit makes the speed of light = 1. Sun-Earth distance?",
             "light takes 8 min 20 s = 500 s, so the distance = " + key("500 new units") + " (distance = speed &times; time = 1 &times; 500)"),
            ("1.13 Where does c go in m = m<sub>0</sub>(1 - v<sup>2</sup>)<sup>-1/2</sup>?",
             "the ratio v<sup>2</sup>/c<sup>2</sup> must be dimensionless, so m = m<sub>0</sub>(1 - " + key("v<sup>2</sup>/c<sup>2</sup>") + ")<sup>-1/2</sup>"),
            ("1.14 Atomic volume of one mole of hydrogen atoms (radius 0.5 &Aring;)?",
             "one atom = (4/3)&pi;r<sup>3</sup> &asymp; 5.2&times;10<sup>-31</sup> m<sup>3</sup>; &times; N<sub>A</sub> = " + key("3.2 &times; 10<sup>-7</sup> m<sup>3</sup>")),
            ("1.15 Ratio of molar volume (22.4 L) to this atomic volume?",
             "22.4&times;10<sup>-3</sup> &divide; 3.2&times;10<sup>-7</sup> &asymp; " + key("7 &times; 10<sup>4</sup>") + "; so large because a gas is mostly empty space between molecules"),
            ("1.17 Mass density of the Sun (M = 2.0&times;10<sup>30</sup> kg, R = 7.0&times;10<sup>8</sup> m)?",
             "&rho; = M &divide; (4/3)&pi;R<sup>3</sup> &asymp; " + key("1.4 &times; 10<sup>3</sup> kg m<sup>-3</sup>") + " - in the range of solids and liquids, not gases"))),
        tip("Order of magnitude:", "dimensional analysis can check an equation or guess a relation, but it can never give a pure number like the 2&pi; in a pendulum's period.")))
    s.append(card(4, "Explain and estimate", "11 to 12",
        do("\U0001F4A1", "Reasoning answers to Exercises 1.4, 1.8, 1.16."),
        answers(((
            "1.4 'Large' or 'small' is meaningless without a standard. Reframe the statements.",
            "compare with a standard: an atom is smaller than a pinpoint; a jet is faster than a car; Jupiter is more massive than Earth; a room holds far more molecules than we can count by hand; a proton is ~1836 times an electron's mass; sound is far slower than light"),
            ("1.8(a) Estimate the diameter of a thread with a scale.",
             "wind the thread in close turns around a pencil, measure the length of n turns, then diameter = " + key("length &divide; n")),
            ("1.8(b) Can more divisions on a screw gauge raise accuracy without limit?",
             key("No") + " - beyond a point the least count is finer than the real precision of the threads and our reading, so accuracy does not keep rising"),
            ("1.8(c) Why do 100 readings beat 5 readings?",
             "more readings reduce the random error; the probable error falls as ~1/&radic;N, so 100 readings give a more reliable mean"),
            ("1.16 Why do nearby trees rush past but distant hills seem still (from a train)?",
             "it is " + key("parallax") + ": angular speed = v/distance, so near objects sweep a large angle quickly while far objects subtend a tiny, almost unchanging angle"))),
        tip("Good habit:", "always state the comparison standard before calling a quantity large or small.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Point objects, graphs and speed", "24 to 25",
        do("\U0001F684", "Worked answers to Exercises 2.1, 2.2, 2.7, 2.11."),
        answers(((
            "2.1 In which cases is the body a point object?",
            "(a) the railway carriage and (b) the monkey on the cyclist - " + key("yes") + " (size is tiny next to the distance moved); (c) the sharply turning ball and (d) the tumbling beaker - " + key("no")),
            ("2.2 From the x-t graph (Fig. 2.9) of children A and B.",
             "(a) " + key("A") + " lives closer; (b) " + key("A") + " starts earlier; (c) " + key("B") + " walks faster; (d) they reach home at the " + key("same") + " time; (e) B overtakes A " + key("once") + " (read from the graph in your book)"),
            ("2.7 True or False (one-dimensional motion).",
             "(a) zero speed, non-zero acceleration - " + key("True") + " (top of a thrown ball); (b) zero speed, non-zero velocity - " + key("False") + "; (c) constant speed, zero acceleration - " + key("True") + " (in 1-D); (d) positive acceleration must speed up - " + key("False")),
            ("2.11 Why is instantaneous speed always equal to |instantaneous velocity|?",
             "over an infinitesimal interval the direction cannot change, so the path length equals the magnitude of the displacement - hence the two are equal at an instant"))),
        tip("Area rule:", "the area under a velocity-time graph gives the displacement over that interval.")))
    s.append(card(2, "Straight-line numericals", "24 to 26",
        do("\U0001F3C3", "Worked answers to Exercises 2.4, 2.5, 2.6, 2.10, 2.14."),
        answers(((
            "2.4 Drunkard: 5 steps forward, 3 back, each 1 m in 1 s. Time to fall in a pit 13 m away?",
            "net gain 2 m every 8 s; after 4 cycles he is at 8 m (32 s), then 5 steps forward reach 13 m - total " + key("37 s")),
            ("2.5 Car at 126 km/h stops in 200 m. Retardation and time?",
             "126 km/h = 35 m/s; a = -v<sup>2</sup>/2s = " + key("-3.06 m/s<sup>2</sup>") + "; t = v/|a| = " + key("11.4 s")),
            ("2.6 Ball thrown up at 29.4 m/s (g = 9.8).",
             "(a) acceleration is " + key("downward") + "; (b) at the top v = 0, a = " + key("9.8 m/s<sup>2</sup> down") + "; (c) with down as +, position is +, velocity - going up and + coming down, acceleration + throughout; (d) height = v<sup>2</sup>/2g = " + key("44.1 m") + ", returns in " + key("6 s")),
            ("2.10 Market 2.5 km at 5 km/h, back at 7.5 km/h. Average velocity and speed?",
             "(i) 0-30 min: both = " + key("5 km/h") + "; (ii) 0-50 min: avg velocity = " + key("0") + ", avg speed = " + key("6 km/h") + "; (iii) 0-40 min: avg velocity = " + key("1.875 km/h") + ", avg speed = " + key("5.625 km/h")),
            ("2.14 Van 30 km/h fires a bullet (muzzle 150 m/s) at a thief's car at 192 km/h, same direction. Hit speed?",
             "bullet over ground = 150 + 8.33 = 158.33 m/s; car = 53.33 m/s; speed relevant for damage = " + key("105 m/s")))),
        tip("Free fall:", "stopping distance grows as the square of the speed - doubling the speed quadruples the distance.")))
    s.append(card(3, "Reading the motion graphs", "24 to 26",
        do("\U0001F4C8", "Answers to the distinction and the figure-based Exercises."),
        answers(((
            "2.9 Distinguish displacement from path length, and average velocity from average speed.",
            "the magnitude of displacement is " + key("&le; the path length") + ", and |average velocity| " + key("&le; average speed") + "; they are equal only when the motion does not reverse direction"),)),
        own("Exercises 2.3, 2.8, 2.12, 2.13, 2.15-2.18 all depend on the actual plots in your book. Draw or read each graph there: 2.3/2.4 you plot the x-t graphs; 2.8 the speed drops by one tenth at each bounce; 2.12 rules out graphs where a particle is at two positions at once; 2.16-2.18 you read the signs of position, velocity and acceleration straight off the curve."),
        tip("Key idea:", "the slope of an x-t graph is velocity; the slope of a v-t graph is acceleration.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Scalars and vectors", "46 to 47",
        do("\U0001F9ED", "Worked answers to Exercises 3.1-3.5."),
        answers(((
            "3.1 Scalar or vector?",
            key("Scalars") + ": volume, mass, speed, density, number of moles, angular frequency. " + key("Vectors") + ": acceleration, velocity, displacement, angular velocity"),
            ("3.2 Pick the two scalars.",
             key("work") + " and " + key("current") + " (the rest - force, angular momentum, linear momentum, electric field, average velocity, magnetic moment, relative velocity - are vectors)"),
            ("3.3 Pick the only vector.",
             key("impulse") + " (temperature, pressure, time, power, path length, energy, gravitational potential, coefficient of friction and charge are all scalars)"),
            ("3.4 Which operations are meaningful?",
             "(a) add two scalars - only if the same physical quantity; (b) scalar + vector - " + key("not meaningful") + "; (c) vector &times; scalar - yes; (d) scalar &times; scalar - yes; (e) add two vectors - only if the same kind; (f) add a component to its own vector - yes"),
            ("3.5 True or False.",
             "(a) magnitude of a vector is a scalar - " + key("True") + "; (b) each component is a scalar - " + key("False") + " (a component is itself a vector); (c) path length = |displacement| - " + key("False") + "; (d) average speed &ge; |average velocity| - " + key("True") + "; (e) three non-coplanar vectors can never give a null vector - " + key("True")))),
        tip("Note:", "A<sub>x</sub> is a number, but the component A<sub>x</sub> i-hat is a vector.")))
    s.append(card(2, "Vector numericals", "47 to 48",
        do("\U0001F9ED", "Worked answers to Exercises 3.8-3.11, 3.19, 3.22."),
        answers(((
            "3.8 Three girls skate from P to the diametrically opposite Q (radius 200 m).",
            "|displacement| = diameter = " + key("400 m") + " for each; it equals the path length only for the girl who skates straight along the diameter"),
            ("3.9 Cyclist O&rarr;P&rarr;(quarter arc)&rarr;Q&rarr;O of a 1 km park in 10 min.",
             "(a) net displacement = " + key("0") + "; (b) average velocity = " + key("0") + "; (c) average speed = (1 + &pi;/2 + 1) km &divide; (1/6 h) &asymp; " + key("21.4 km/h")),
            ("3.10 Motorist turns left 60&deg; every 500 m (a regular hexagon).",
             "3rd turn: displacement " + key("1000 m") + " (path 1500 m); 6th turn: " + key("0") + " (path 3000 m); 8th turn: " + key("866 m") + " (path 4000 m)"),
            ("3.11 Cab 23 km in 28 min; the hotel is 10 km straight away.",
             "(a) average speed = " + key("49.3 km/h") + "; (b) |average velocity| = " + key("21.4 km/h") + " - the two are not equal"),
            ("3.19 Magnitudes/directions of i+j and i-j; components of A = 2i + 3j.",
             "i+j: " + key("&radic;2 at 45&deg;") + "; i-j: " + key("&radic;2 at -45&deg;") + "; components of A are " + key("5/&radic;2") + " along (i+j) and " + key("-1/&radic;2") + " along (i-j)"),
            ("3.22 Aircraft at 3400 m subtends 30&deg; in 10 s. Speed?",
             "distance = 2 &times; 3400 &times; tan 15&deg; &asymp; 1822 m in 10 s, so speed &asymp; " + key("182 m/s")))),
        tip("Resultant:", "R<sup>2</sup> = A<sup>2</sup> + B<sup>2</sup> + 2AB cos&theta; (law of cosines) gives the magnitude of a vector sum.")))
    s.append(card(3, "Projectiles and circular motion", "47 to 48",
        do("\U0001F3AF", "Worked answers to Exercises 3.12-3.15, 3.17, 3.18."),
        answers(((
            "3.12 Hall ceiling 25 m. Longest horizontal throw of a ball at 40 m/s without hitting it?",
            "the 25 m limit needs sin&theta; &asymp; 0.553 (&theta; &asymp; 33.6&deg;); then R = v<sup>2</sup>sin2&theta;/g &asymp; " + key("150.5 m")),
            ("3.13 A cricketer's maximum throw is 100 m. How high can he throw the same ball?",
             "max range = v<sup>2</sup>/g = 100 m, so max height straight up = v<sup>2</sup>/2g = " + key("50 m")),
            ("3.14 Stone on an 80 cm string, 14 revolutions in 25 s. Acceleration?",
             "&omega; = 2&pi;(14)/25 = 3.52 rad/s; a = &omega;<sup>2</sup>R &asymp; " + key("9.9 m/s<sup>2</sup>") + ", directed toward the centre"),
            ("3.15 Aircraft loop radius 1 km at 900 km/h. Compare a<sub>c</sub> with g.",
             "900 km/h = 250 m/s; a<sub>c</sub> = v<sup>2</sup>/R = " + key("62.5 m/s<sup>2</sup>") + " &asymp; " + key("6.4 g")),
            ("3.17 r = 3.0t i - 2.0t<sup>2</sup> j + 4.0 k (m). Find v, a and v at t = 2 s.",
             "v = 3.0 i - 4.0t j, a = " + key("-4.0 j m/s<sup>2</sup>") + "; at t = 2 s, v = 3 i - 8 j, |v| = " + key("8.54 m/s") + " at about 69&deg; below the x-axis"),
            ("3.18 From the origin, v = 10 j m/s, a = (8 i + 2 j) m/s<sup>2</sup>.",
             "(a) x = 16 m at t = " + key("2 s") + ", then y = " + key("24 m") + "; (b) speed = &radic;(16<sup>2</sup> + 14<sup>2</sup>) &asymp; " + key("21.3 m/s")))),
        tip("Projectile:", "the path is a parabola; range is greatest at a launch angle of 45&deg;.")))
    s.append(card(4, "Reasoning about vectors", "46 to 48",
        do("\U0001F9E9", "Answers to Exercises 3.6, 3.7, 3.16, 3.20, 3.21."),
        answers(((
            "3.7 Given a + b + c + d = 0.",
            "(a) each need not be null - " + key("False") + "; (b) |a+c| = |b+d| - " + key("True") + "; (c) |a| cannot exceed |b|+|c|+|d| - " + key("True") + "; (d) b+c lies in the plane of a and d - " + key("True")),
            ("3.16 True or False (circular motion).",
             "(a) net acceleration always along the radius to the centre - " + key("False") + " (only in uniform circular motion); (b) velocity always tangent to the path - " + key("True") + "; (c) acceleration averaged over one cycle is a null vector - " + key("True")),
            ("3.20 Which relations hold for any arbitrary motion?",
             "(a) " + key("False") + "; (b) " + key("True") + "; (c) " + key("False") + "; (d) " + key("False") + "; (e) " + key("True") + " (only the two definitions of averages are always valid; the rest need constant acceleration)"),
            ("3.21 A scalar quantity...",
             "(a) is conserved - " + key("False") + "; (b) never negative - " + key("False") + "; (c) dimensionless - " + key("False") + "; (d) same at every point - " + key("False") + "; (e) same for rotated axes - " + key("True")))),
        own("3.6 The vector inequalities |a+b| &le; |a|+|b|, |a+b| &ge; ||a|-|b||, |a-b| &le; |a|+|b|, |a-b| &ge; ||a|-|b|| are proved from the triangle of vectors in your book. Equality holds when the two vectors are parallel (for the sums) or antiparallel (for the differences)."),
        tip("Scalars:", "a scalar keeps the same value for observers whose axes are merely rotated - that invariance is its defining mark.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Net force situations", "68 to 69",
        do("\U0001F9F2", "Worked answers to Exercises 4.1-4.4 (take g = 10 m/s<sup>2</sup>)."),
        answers(((
            "4.1 Net force on each body?",
            "every one is in equilibrium, so the net force is " + key("zero") + ": (a) raindrop at constant speed, (b) floating cork, (c) stationary kite, (d) car at constant velocity, (e) free electron"),
            ("4.2 Pebble 0.05 kg thrown up (ignore air).",
             "net force = weight = " + key("0.5 N downward") + " during (a) upward motion, (b) downward motion and (c) at the top; " + key("no change") + " if thrown at 45&deg;"),
            ("4.3 Stone 0.1 kg (mg = 1 N) from a train window.",
             "(a) stationary train - " + key("1 N down") + "; (b) train at constant velocity - " + key("1 N down") + "; (c) train accelerating - " + key("1 N down") + " (once released, only gravity acts); (d) lying on the floor of a train accelerating at 1 m/s<sup>2</sup> - net = " + key("0.1 N horizontal")),
            ("4.4 Particle in a circle on a smooth table; net force toward the centre?",
             "(i) " + key("T") + " - the string tension alone supplies the centripetal force"))),
        tip("First law:", "if the net external force on a body is zero, its acceleration is zero.")))
    s.append(card(2, "Second law numericals", "69 to 70",
        do("\U0001F4A5", "Worked answers to Exercises 4.5-4.9, 4.16 (g = 10 m/s<sup>2</sup>)."),
        answers(((
            "4.5 Retarding force 50 N on a 20 kg body moving at 15 m/s. Time to stop?",
            "a = 50/20 = 2.5 m/s<sup>2</sup>; t = v/a = " + key("6 s")),
            ("4.6 A force changes a 3 kg body's speed 2.0 &rarr; 3.5 m/s in 25 s. The force?",
             "a = 1.5/25 = 0.06 m/s<sup>2</sup>; F = ma = " + key("0.18 N") + ", along the motion"),
            ("4.7 5 kg body acted on by perpendicular forces 8 N and 6 N. Acceleration?",
             "resultant force = &radic;(8<sup>2</sup> + 6<sup>2</sup>) = 10 N; a = 10/5 = " + key("2 m/s<sup>2</sup>") + ", at about 37&deg; from the 8 N force"),
            ("4.8 Three-wheeler at 36 km/h stops in 4 s; mass 400 kg + driver 65 kg.",
             "a = 10/4 = 2.5 m/s<sup>2</sup>; retarding force = 465 &times; 2.5 = " + key("1162.5 N")),
            ("4.9 Rocket of lift-off mass 20000 kg, initial acceleration 5 m/s<sup>2</sup>. Thrust?",
             "thrust = m(g + a) = 20000 &times; 15 = " + key("3 &times; 10<sup>5</sup> N")),
            ("4.16 8 kg and 12 kg over a frictionless pulley. Acceleration and tension?",
             "a = (12 - 8)g/(8 + 12) = " + key("2 m/s<sup>2</sup>") + "; T = 2(8)(12)g/20 = " + key("96 N")))),
        tip("Thrust:", "the engine must beat gravity first, so the extra force (ma) is on top of the weight mg.")))
    s.append(card(3, "Momentum, impulse and the lift", "69 to 70",
        do("\U0001F3B1", "Worked answers to Exercises 4.13, 4.15, 4.18-4.21 (g = 10 m/s<sup>2</sup>)."),
        answers(((
            "4.13 A 70 kg man on a scale in a lift reads what?",
            "(a) up at constant speed - " + key("700 N") + "; (b) down at 5 m/s<sup>2</sup> - " + key("350 N") + "; (c) up at 5 m/s<sup>2</sup> - " + key("1050 N") + "; (d) free fall - " + key("0")),
            ("4.15 10 kg and 20 kg joined by a string on a smooth table, F = 600 N.",
             "a = 600/30 = 20 m/s<sup>2</sup>; (i) F on the 10 kg block - T = " + key("400 N") + "; (ii) F on the 20 kg block - T = " + key("200 N")),
            ("4.18 Two 0.05 kg balls at 6 m/s in opposite directions rebound at the same speed. Impulse on each?",
             "impulse = m&Delta;v = 0.05 &times; (6 - (-6)) = " + key("0.6 kg m/s")),
            ("4.19 Shell 0.020 kg fired at 80 m/s from a 100 kg gun. Recoil speed?",
             "momentum conservation: V = 0.020 &times; 80 &divide; 100 = " + key("0.016 m/s")),
            ("4.20 Ball (0.15 kg) at 54 km/h deflected 45&deg; without change of speed. Impulse?",
             "54 km/h = 15 m/s; impulse = 2mv cos22.5&deg; &asymp; " + key("4.2 kg m/s")),
            ("4.21 0.25 kg stone, radius 1.5 m, 40 rev/min. Tension? Maximum speed for 200 N?",
             "&omega; = 4.19 rad/s, T = m&omega;<sup>2</sup>r &asymp; " + key("6.6 N") + "; v<sub>max</sub> = &radic;(200 &times; 1.5 &divide; 0.25) = " + key("34.6 m/s")))),
        tip("Impulse:", "a soft, long catch spreads the momentum change over more time, so the force on the hands is smaller.")))
    s.append(card(4, "Trajectories and explanations", "68 to 70",
        do("\U0001F40E", "Answers to Exercises 4.10-4.12, 4.17, 4.22, 4.23 (g = 10 m/s<sup>2</sup>)."),
        answers(((
            "4.10 0.40 kg body at 10 m/s north; 8 N south from t = 0 for 30 s. Positions?",
            "a = 20 m/s<sup>2</sup> south; x(-5 s) = " + key("-50 m") + "; x(25 s) = " + key("-6000 m") + "; x(100 s) = " + key("-5.0 &times; 10<sup>4</sup> m") + " (force stops at 30 s, then uniform)"),
            ("4.11 Truck from rest at 2 m/s<sup>2</sup>; a stone is dropped at t = 10 s. Values at t = 11 s?",
             "at release the stone has 20 m/s horizontal; at t = 11 s velocity = &radic;(20<sup>2</sup> + 10<sup>2</sup>) = " + key("22.4 m/s") + "; acceleration = " + key("10 m/s<sup>2</sup> down")),
            ("4.12 Bob on a 2 m string cut while swinging. Path?",
             "(a) at an extreme (v = 0) it " + key("falls straight down") + "; (b) at the mean position it has horizontal speed, so it follows a " + key("parabola")),
            ("4.17 A nucleus at rest disintegrates into two. Why opposite directions?",
             "total momentum stays zero, so 0 = m<sub>1</sub>v<sub>1</sub> + m<sub>2</sub>v<sub>2</sub> forces the two products to move in " + key("opposite directions")),
            ("4.22 The whirling string breaks. Which path?",
             "(b) the stone " + key("flies off tangentially") + " from the point where the string breaks"),
            ("4.23 Explain the everyday cases.",
             "(a) a horse needs ground to push back on (reaction) - impossible in empty space; (b) passengers lurch forward by " + key("inertia") + " when the bus stops; (c) pulling a mower lowers the normal force and friction, pushing raises them; (d) moving the hands back lengthens the catch time and lowers the force"))),
        tip("Centripetal force:", "it is not a new force - look for the real agent (tension, gravity, friction) that points to the centre.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Sign of work and the work-energy theorem", "88 to 90",
        do("\U0001F4AA", "Worked answers to Exercises 5.1, 5.2, 5.11, 5.20."),
        answers(((
            "5.1 Positive or negative work?",
            "(a) man lifting a bucket - " + key("+") + "; (b) gravity in that case - " + key("-") + "; (c) friction on a body sliding down - " + key("-") + "; (d) applied force at uniform velocity - " + key("+") + "; (e) air resistance stopping a pendulum - " + key("-")),
            ("5.2 2 kg body, applied force 7 N, &mu;<sub>k</sub> = 0.1, over 10 s.",
             "friction 1.96 N, a = 2.52 m/s<sup>2</sup>, s = 126 m, v = 25.2 m/s: (a) W<sub>applied</sub> = " + key("882 J") + "; (b) W<sub>friction</sub> = " + key("-247 J") + "; (c) W<sub>net</sub> = " + key("635 J") + "; (d) &Delta;KE = " + key("635 J") + " (equals W<sub>net</sub>)"),
            ("5.11 Force F = -i + 2j + 3k N; body moves 4 m along z. Work?",
             "W = F&middot;d = (3)(4) = " + key("12 J") + " (only the z-component does work)"),
            ("5.20 0.5 kg body, v = 5x<sup>3/2</sup>. Work from x = 0 to x = 2 m?",
             "at x = 2, v<sup>2</sup> = 25 &times; 8 = 200, so W = &Delta;KE = &frac12;(0.5)(200) = " + key("50 J")))),
        tip("Work-energy theorem:", "the net work done on a body equals the change in its kinetic energy.")))
    s.append(card(2, "Energy and power numericals", "90 to 91",
        do("⚡", "Worked answers to Exercises 5.12, 5.13, 5.15, 5.18, 5.21."),
        answers(((
            "5.12 Electron (10 keV) vs proton (100 keV). Which is faster, and the speed ratio?",
            "v = &radic;(2K/m), so v<sub>e</sub>/v<sub>p</sub> = &radic;[(10/100)(m<sub>p</sub>/m<sub>e</sub>)] = &radic;(0.1 &times; 1833) &asymp; " + key("13.5") + " - the " + key("electron") + " is faster"),
            ("5.13 Raindrop r = 2 mm falls 500 m, reaching 10 m/s. Work by gravity and by air?",
             "mass &asymp; 3.35&times;10<sup>-5</sup> kg: gravity does &asymp; " + key("0.082 J") + " in each half; the resistive force does &asymp; " + key("-0.162 J") + " over the whole fall"),
            ("5.15 Pump fills 30 m<sup>3</sup> to 40 m in 15 min at 30% efficiency. Power consumed?",
             "output = mgh/t = 1.176&times;10<sup>7</sup> J &divide; 900 s &asymp; 13.1 kW; input = 13.1/0.3 &asymp; " + key("43.6 kW")),
            ("5.18 Bob (L = 1.5 m) released horizontally, losing 5% of its energy. Speed at the bottom?",
             "v = &radic;(2 &times; 0.95 &times; g &times; L) = " + key("5.28 m/s")),
            ("5.21 Windmill of swept area A, wind speed v, density &rho;.",
             "(a) mass in time t = " + key("&rho;Avt") + "; (b) KE = " + key("&frac12;&rho;Av<sup>3</sup>t") + "; (c) with A = 30 m<sup>2</sup>, v = 10 m/s, 25% conversion: power = " + key("4.5 kW")))),
        tip("Power:", "P = F&middot;v; and a kilowatt-hour is a unit of energy (3.6 &times; 10<sup>6</sup> J), not of power.")))
    s.append(card(3, "Collisions and their rules", "89 to 91",
        do("\U0001F3B1", "Worked answers to Exercises 5.9, 5.10, 5.14, 5.16, 5.17, 5.19."),
        answers(((
            "5.9 From rest with constant acceleration, power is proportional to...",
            "(ii) " + key("t") + " - since P = Fv = F(at) grows linearly with time"),
            ("5.10 Under constant power, displacement is proportional to...",
             "(iii) " + key("t<sup>3/2</sup>") + " - constant power gives v &prop; t<sup>1/2</sup>, so x &prop; t<sup>3/2</sup>"),
            ("5.14 Molecule at 200 m/s hits a wall at 30&deg; and rebounds at the same speed.",
             "momentum is " + key("conserved") + " (for the wall + molecule system); the collision is " + key("elastic") + " because the speed, and so the kinetic energy, is unchanged"),
            ("5.16 Two balls in contact are struck head-on by a third identical ball at speed V (elastic).",
             "only the " + key("last ball") + " moves off with speed V while the other two stay at rest - the only result that conserves both momentum and kinetic energy"),
            ("5.17 Bob A from 30&deg; hits an equal bob B at rest, elastically. How high does A rise?",
             "for equal masses A " + key("stops") + " and hands all its velocity to B, so A rises to " + key("zero height")),
            ("5.19 Trolley (300 kg) + 25 kg sand at 27 km/h; the sand leaks out. Final speed?",
             key("27 km/h") + " - the leaking sand carries its own horizontal momentum away, exerting no horizontal force on the trolley"))),
        tip("In every collision:", "total linear momentum is conserved; kinetic energy is conserved only in an elastic collision.")))
    s.append(card(4, "Potential-energy graphs and conservation", "88 to 89",
        do("\U0001F4C9", "Answers to Exercises 5.3-5.6."),
        answers(((
            "5.4 For V(x) = kx<sup>2</sup>/2 with k = 0.5 N/m, show a 1 J particle turns at x = &plusmn;2 m.",
            "it turns where all energy is potential: 0.5x<sup>2</sup>/2 = 1 gives x<sup>2</sup> = 4, so x = " + key("&plusmn;2 m")),
            ("5.5 Answer the four posers.",
             "(a) the burning heat comes at the " + key("rocket's") + " expense; (b) gravity is conservative, so work over a full orbit is " + key("zero") + "; (c) nearing Earth the satellite loses potential energy faster than it loses total energy, so its " + key("speed rises") + "; (d) case (ii) does more work - the man lifts the 15 kg by 2 m (W = 294 J), while in case (i) W = 0"),
            ("5.6 Underline the correct alternative.",
             "(a) PE " + key("decreases") + "; (b) loss of " + key("kinetic") + " energy; (c) proportional to the " + key("external force") + "; (d) unchanged: " + key("total linear momentum and total energy")),
            ("5.3 Specify the forbidden regions and minimum energies for the PE graphs.",
             own("these depend on the shapes drawn in Fig. 5.11 of your book - the particle cannot enter any region where the potential energy exceeds its total energy, and the minimum energy equals the lowest point of each curve")))),
        tip("Zero of PE:", "the point of zero potential energy is a matter of choice, but once chosen it must be kept the same throughout a problem.")))
    s.append(card(5, "More reasoning and estimation", "89 to 91",
        do("\U0001F9EE", "Answers to Exercises 5.7, 5.8, 5.22, 5.23."),
        answers(((
            "5.7 True or False.",
            "(a) in an elastic collision the momentum and energy of each body is conserved - " + key("False") + " (only the totals); (b) a system's total energy is always conserved - " + key("True") + "; (c) work over a closed loop is zero for every force - " + key("False") + " (only conservative ones); (d) inelastic collision: final KE is always less - " + key("True")),
            ("5.8 Careful answers on two billiard balls.",
             "(a) during contact total KE is " + key("not") + " conserved (stored briefly as deformation); (b) momentum " + key("is") + " conserved during contact; (c) inelastic: momentum yes, KE no; (d) if PE depends only on separation the force is conservative, so the collision is " + key("elastic")),
            ("5.22 Dieter lifts 10 kg by 0.5 m, 1000 times.",
             "(a) work against gravity = mgh &times; 1000 = " + key("49000 J") + "; (b) fat used = 49000 &divide; 0.2 &divide; (3.8&times;10<sup>7</sup>) &asymp; " + key("6.45 &times; 10<sup>-3</sup> kg") + " (about 6.5 g)"),
            ("5.23 A family needs 8 kW; sunlight is 200 W/m<sup>2</sup> at 20% efficiency.",
             "(a) useful 40 W/m<sup>2</sup>, so area = 8000/40 = " + key("200 m<sup>2</sup>") + "; (b) that is roughly a 14 m &times; 14 m square - comparable to the roof of a house"))),
        tip("Energy chain:", "even a dieter's muscles are only about one fifth efficient, so most food energy becomes heat, not lifting work.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Centre of mass", "125 to 126",
        do("⚖️", "Worked answers to Exercises 6.1-6.3, 6.16."),
        answers(((
            "6.1 Where is the centre of mass of a uniform sphere, cylinder, ring and cube?",
            "at the " + key("geometric centre") + " of each; and " + key("no") + " - the CM need not lie inside the body (for a ring it sits in the empty middle)"),
            ("6.2 HCl: nuclei 1.27 &Aring; apart, chlorine 35.5 times the hydrogen mass. Locate the CM.",
             "x = 35.5 &times; 1.27 &divide; 36.5 &asymp; " + key("1.24 &Aring; from the hydrogen atom") + " (very close to the chlorine)"),
            ("6.3 A child runs about on a trolley gliding at V on a smooth floor. Speed of the CM?",
             key("V") + " - the running is an internal action, and with no external horizontal force the CM keeps its speed"),
            ("6.16 Two 5 g coins at the 12.0 cm mark balance a metre stick at 45.0 cm. Mass of the stick?",
             "taking moments about 45 cm: 10 g &times; 33 cm = m &times; 5 cm, so m = " + key("66 g")))),
        tip("Centre of mass:", "it moves as if all the mass and all the external forces were concentrated there.")))
    s.append(card(2, "Torque, angular momentum and equilibrium", "125 to 126",
        do("\U0001F504", "Worked answers to Exercises 6.6-6.9."),
        answers(((
            "6.6 Components of angular momentum l = r &times; p.",
            "l<sub>x</sub> = yp<sub>z</sub> - zp<sub>y</sub>, l<sub>y</sub> = zp<sub>x</sub> - xp<sub>z</sub>, l<sub>z</sub> = xp<sub>y</sub> - yp<sub>x</sub>; for motion in the x-y plane z = 0 and p<sub>z</sub> = 0, so only " + key("l<sub>z</sub>") + " survives"),
            ("6.7 Two particles, mass m and speed v, move opposite ways on lines a distance d apart.",
             "the total angular momentum is " + key("mvd") + " about every point - it is independent of the chosen origin"),
            ("6.8 Non-uniform bar (2 m) hung by strings at 36.9&deg; and 53.1&deg; to the vertical.",
             "the tensions are 0.8W and 0.6W; taking moments gives the centre of gravity at " + key("d = 0.72 m") + " from the left end"),
            ("6.9 Car 1800 kg, axles 1.8 m apart, CG 1.05 m behind the front axle.",
             "each front wheel carries " + key("3675 N") + " and each back wheel " + key("5145 N")))),
        tip("Equilibrium:", "a rigid body needs both zero net force (translational) and zero net torque (rotational).")))
    s.append(card(3, "Moment of inertia and rotation", "125 to 126",
        do("\U0001F300", "Worked answers to Exercises 6.10-6.15, 6.17."),
        answers(((
            "6.10 Equal torques on a hollow cylinder and a solid sphere (same mass, radius). Greater angular speed?",
            "the " + key("solid sphere") + " - its moment of inertia (2/5 MR<sup>2</sup>) is smaller than the cylinder's (MR<sup>2</sup>), so for the same torque &alpha; is larger"),
            ("6.11 Solid cylinder 20 kg, &omega; = 100 rad/s, R = 0.25 m. KE and angular momentum?",
             "I = &frac12;MR<sup>2</sup> = 0.625 kg m<sup>2</sup>; KE = &frac12;I&omega;<sup>2</sup> = " + key("3125 J") + "; L = I&omega; = " + key("62.5 kg m<sup>2</sup>/s")),
            ("6.12 Child on a turntable at 40 rev/min folds his arms, cutting I to 2/5.",
             "(a) &omega; rises to " + key("100 rev/min") + "; (b) the new KE is " + key("2.5 times") + " the old - the extra energy comes from the work the child does folding his arms"),
            ("6.13 Rope round a hollow cylinder, 3 kg, R = 0.40 m, pulled with 30 N.",
             "&alpha; = &tau;/I = 12/0.48 = " + key("25 rad/s<sup>2</sup>") + "; linear acceleration of the rope = &alpha;R = " + key("10 m/s<sup>2</sup>")),
            ("6.14 A rotor held at 200 rad/s needs 180 N m of torque. Power?",
             "P = &tau;&omega; = 180 &times; 200 = " + key("36 kW")),
            ("6.15 From a disc of radius R, a hole of radius R/2 is cut with its centre at R/2. New CG?",
             "at " + key("R/6 from the centre") + ", on the side away from the hole"),
            ("6.17 O<sub>2</sub> molecule, I = 1.94&times;10<sup>-46</sup> kg m<sup>2</sup>, mean speed 500 m/s, KE<sub>rot</sub> = (2/3)KE<sub>trans</sub>.",
             "KE<sub>rot</sub> = 4.42&times;10<sup>-21</sup> J, so &omega; = &radic;(2 KE<sub>rot</sub>/I) &asymp; " + key("6.7 &times; 10<sup>12</sup> rad/s")))),
        tip("Flywheels:", "a large moment of inertia resists sudden changes in speed, smoothing out a rotating machine's motion.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Gravity: concept questions", "141 to 142",
        do("\U0001F30D", "Answers to Exercises 7.1, 7.2, 7.6-7.11."),
        answers(((
            "7.1 Three posers on gravity.",
            "(a) " + key("no") + " - gravity cannot be shielded by any sphere or means; (b) " + key("yes") + " - in a large station the variation of g across it (a tidal effect) can be felt; (c) the Moon's tidal effect wins because tides depend on the field's gradient (~1/r<sup>3</sup>) and the Moon is far closer"),
            ("7.2 Choose the correct alternative.",
             "(a) g " + key("decreases") + " with altitude; (b) g " + key("decreases") + " with depth; (c) g is " + key("independent of the mass of the body") + "; (d) the formula -GMm(1/r<sub>2</sub> - 1/r<sub>1</sub>) is " + key("more") + " accurate"),
            ("7.6 Choose the correct alternative.",
             "(a) the total energy of an orbiting satellite is the " + key("negative") + " of its kinetic energy; (b) the energy to launch it clear of Earth is " + key("less") + " than for a stationary object at the same height"),
            ("7.7 Does escape speed depend on the mass, location, direction or launch height?",
             "it is " + key("independent of the body's mass and of the direction") + " of projection; it depends only on the location/height (the distance from Earth's centre)"),
            ("7.8 In a highly elliptical comet orbit, what stays constant?",
             "only the " + key("angular momentum (c)") + " and the " + key("total energy (f)") + "; speed, angular speed, KE and PE all vary"),
            ("7.9 Which symptoms afflict an astronaut?",
             "(b) swollen face, (c) headache and (d) orientational problems are likely; " + key("not (a) swollen feet")),
            ("7.10 / 7.11 Direction of gravitational intensity (Fig. 7.11).",
             "at the centre of the hemispherical shell it is " + key("(iii) c") + "; at the arbitrary point P it is " + key("(ii) e")))),
        tip("Tides:", "the Moon raises bigger tides than the Sun because tidal pull falls off as 1/r<sup>3</sup>, and the Moon is much nearer.")))
    s.append(card(2, "Kepler's laws and weighing bodies", "142 to 143",
        do("\U0001FA90", "Worked answers to Exercises 7.3-7.5, 7.13, 7.14."),
        answers(((
            "7.3 A planet goes round the Sun twice as fast as Earth. Its orbital size?",
            "T&prime; = T/2, and T<sup>2</sup> &prop; R<sup>3</sup>, so R&prime; = R(1/4)<sup>1/3</sup> &asymp; " + key("0.63 times Earth's")),
            ("7.4 Io: period 1.769 days, orbit 4.22&times;10<sup>8</sup> m. Show M<sub>Jupiter</sub> &asymp; Sun/1000.",
             "M = 4&pi;<sup>2</sup>R<sup>3</sup>/GT<sup>2</sup> &asymp; " + key("1.9 &times; 10<sup>27</sup> kg") + ", which is about " + key("1/1000") + " of the Sun's 2&times;10<sup>30</sup> kg"),
            ("7.5 A star 50000 ly from the centre of a galaxy of 2.5&times;10<sup>11</sup> solar masses. Period?",
             "T = 2&pi;&radic;(r<sup>3</sup>/GM) &asymp; 1.1&times;10<sup>16</sup> s &asymp; " + key("3.5 &times; 10<sup>8</sup> years")),
            ("7.13 Weigh the Sun, given Earth's orbit radius 1.5&times;10<sup>8</sup> km.",
             "M = 4&pi;<sup>2</sup>r<sup>3</sup>/GT<sup>2</sup> (T = 1 year) &asymp; " + key("2 &times; 10<sup>30</sup> kg")),
            ("7.14 A Saturn year is 29.5 Earth years. Saturn's distance from the Sun?",
             "R = 1.5&times;10<sup>8</sup> km &times; (29.5)<sup>2/3</sup> &asymp; " + key("1.43 &times; 10<sup>9</sup> km")))),
        tip("Kepler's third law:", "T<sup>2</sup> = k R<sup>3</sup>, with the same k for every body orbiting the same central mass.")))
    s.append(card(3, "Acceleration due to gravity, escape and orbits", "142 to 143",
        do("\U0001F6F0️", "Worked answers to Exercises 7.12, 7.15-7.21."),
        answers(((
            "7.12 Rocket toward the Sun: where does the net gravitational force vanish?",
            "where Earth's pull equals the Sun's: x = r/(1 + &radic;(M<sub>s</sub>/M<sub>e</sub>)) &asymp; " + key("2.6 &times; 10<sup>8</sup> m") + " from Earth's centre"),
            ("7.15 A body weighs 63 N on the surface. Its weight at a height R/2?",
             "W = 63 &times; (R/(1.5R))<sup>2</sup> = 63 &times; 4/9 = " + key("28 N")),
            ("7.16 A body weighing 250 N on the surface, halfway to the centre?",
             "g at depth = g(1 - d/R) = g/2, so W = " + key("125 N")),
            ("7.17 A rocket fired up at 5 km/s. How far does it rise?",
             "energy conservation gives R + h = 8.0&times;10<sup>6</sup> m, so it rises " + key("1.6 &times; 10<sup>6</sup> m") + " (1600 km) above the surface"),
            ("7.18 Body launched at thrice the escape speed (11.2 km/s). Speed far away?",
             "v = &radic;((3v<sub>e</sub>)<sup>2</sup> - v<sub>e</sub><sup>2</sup>) = 2&radic;2 &times; 11.2 &asymp; " + key("31.7 km/s")),
            ("7.19 A 200 kg satellite at 400 km. Energy to send it clear of Earth?",
             "E = GMm/2(R+h) &asymp; " + key("5.9 &times; 10<sup>9</sup> J")),
            ("7.20 Two one-solar-mass stars (radius 10<sup>4</sup> km) fall together from 10<sup>9</sup> km. Collision speed?",
             "energy conservation gives v = &radic;(Gm/2R) &asymp; " + key("2.6 &times; 10<sup>6</sup> m/s")),
            ("7.21 Two 100 kg spheres 1.0 m apart. Field and potential at the midpoint?",
             "net force = " + key("0") + "; potential = -2Gm/r = " + key("-2.7 &times; 10<sup>-8</sup> J/kg") + "; the equilibrium there is " + key("unstable")))),
        tip("Escape speed:", "from Earth's surface it is &radic;(2gR) &asymp; 11.2 km/s - and the Moon's low 2.3 km/s is why it keeps no atmosphere.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Units and Measurement.pdf",
         title="Units and Measurement",
         unit="Physics Part I &middot; Measurement", build=ch1),
    dict(number=2, file="02 - Motion in a Straight Line.pdf",
         title="Motion in a Straight Line",
         unit="Physics Part I &middot; Kinematics", build=ch2),
    dict(number=3, file="03 - Motion in a Plane.pdf",
         title="Motion in a Plane",
         unit="Physics Part I &middot; Vectors and Projectiles", build=ch3),
    dict(number=4, file="04 - Laws of Motion.pdf",
         title="Laws of Motion",
         unit="Physics Part I &middot; Newton's Laws", build=ch4),
    dict(number=5, file="05 - Work, Energy and Power.pdf",
         title="Work, Energy and Power",
         unit="Physics Part I &middot; Energy", build=ch5),
    dict(number=6, file="06 - System of Particles and Rotational Motion.pdf",
         title="System of Particles and Rotational Motion",
         unit="Physics Part I &middot; Rotational Motion", build=ch6),
    dict(number=7, file="07 - Gravitation.pdf",
         title="Gravitation",
         unit="Physics Part I &middot; Gravity", build=ch7),
]

SOLUTIONS = CHAPTERS
