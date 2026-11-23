"""Class 9 Maths "Ganita Manjari Part I" (English): notes for the Quick Summary
and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (iemh101-iemh108). Class 9 is a new
NEP textbook with no lower-grade twin, so every point and answer was worked out
and checked directly against the real chapter pages and their exercises. The
Quick Summary opens with a short "what this chapter teaches" explanation, then
the key points and words. The Question Bank uses pick / blanks / ask.
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Orienting Yourself: The Use of Coordinates
        teach="This chapter sets up the two-dimensional coordinate (Cartesian) plane. The child learns "
              "the x-axis, y-axis, origin and quadrants, how to write a point as (x, y), how to read off "
              "its signs, and how to find the distance between two points using the "
              "Baudhayana-Pythagoras theorem.",
        points=[("📍", "Two perpendicular lines, the x-axis and y-axis, meet at the origin (0, 0)."),
                ("🧭", "A point P (x, y): x is its distance from the y-axis, y its distance from the x-axis."),
                ("🔢", "The axes make four quadrants with sign patterns (+,+), (−,+), (−,−), (+,−)."),
                ("📐", "Distance between (x1, y1) and (x2, y2) is √[(x2−x1)² + (y2−y1)²].")],
        words=[("📍", "coordinate"), ("➡️", "x-axis"), ("⬆️", "y-axis"), ("⊙", "origin"),
               ("🔲", "quadrant"), ("📏", "distance"), ("🪞", "reflection"), ("🎯", "midpoint")],
        remember="A point is written (x, y): the first number moves left-right, the second up-down.",
        pick=[("The point of intersection of the axes is the origin / midpoint.", "origin"),
              ("A point on the y-axis has the form (0, y) / (x, 0).", "(0, y)"),
              ("In the second quadrant the signs are (−, +) / (+, −).", "(−, +)"),
              ("The distance of a point from the x-axis is its y-coordinate / x-coordinate.", "y-coordinate")],
        blanks=[("📍", "The coordinates of the origin are (%s).", "0, 0"),
                ("📏", "The distance from A (3, 4) to D (7, 1) is %s units.", "5"),
                ("🎯", "If M (−7, 1) is the midpoint of A (3, −4) and B, then B is %s.", "(−17, 6)"),
                ("🔲", "Points in the third quadrant have both coordinates %s.", "negative")],
        ask=[("Is the point (2, 1), (−1, 2), (−2, −1), (1, −2) a square?", "<b>Yes</b>, and its area is <b>10</b> square units."),
             ("Are M (−3, −4), A (0, 0) and G (6, 8) on one straight line?", "<b>Yes</b> — they all have slope 4/3 through the origin."),
             ("How do you find the midpoint of a segment?", "Take the <b>average of the endpoints' coordinates</b>.")]),
    2: dict(  # Introduction to Linear Polynomials
        teach="This chapter introduces polynomials in one variable, focusing on linear polynomials "
              "(degree 1). The child learns degree and coefficients, how to build and solve linear "
              "equations from word problems, linear growth and decay, and how y = ax + b draws a "
              "straight line with slope a and y-intercept b.",
        points=[("🔤", "The degree of a polynomial is the highest power of its variable."),
                ("📏", "A degree-1 polynomial like 2x + 3 is a linear polynomial."),
                ("📈", "In y = ax + b, a is the slope and b is the y-intercept (where it cuts the y-axis)."),
                ("↕️", "Linear growth has a positive slope; linear decay has a negative slope.")],
        words=[("🔤", "polynomial"), ("🔢", "degree"), ("✖️", "coefficient"), ("📏", "linear"),
               ("📈", "slope"), ("🎯", "y-intercept"), ("➕", "linear growth"), ("➖", "linear decay")],
        remember="A line y = ax + b has slope a and cuts the y-axis at (0, b).",
        pick=[("The degree of 4z − 3 is 1 / 0.", "1"),
              ("In y = ax + b, the slope is a / b.", "a"),
              ("Lines with equal slopes but different intercepts are parallel / perpendicular.", "parallel"),
              ("A negative slope shows linear decay / growth.", "decay")],
        blanks=[("🔢", "The degree of the polynomial 2x² − 5x + 3 is %s.", "2"),
                ("✖️", "The coefficient of z in 4z³ + 5z² − 11 is %s.", "0"),
                ("📈", "The line 2y = 4x + 7 has slope %s.", "2"),
                ("🎯", "A line y = ax + b cuts the y-axis at the point (0, %s).", "b")],
        ask=[("Salil is x and his mother 3x; in 5 years their ages add to 70. Their ages?", "<b>15 and 45 years</b>."),
             ("Find the linear polynomial through (1, 5) and (3, 11).", "<b>p(x) = 3x + 2</b>."),
             ("What do all lines f(x) = ax + a (a &gt; 0) share?", "They all pass through <b>(−1, 0)</b>.")]),
    3: dict(  # The World of Numbers
        teach="This chapter tells the story of numbers: natural numbers, zero and the negative numbers "
              "(Brahmagupta), rational numbers and their arithmetic, the density of rationals, irrational "
              "numbers like √2 and π, and how terminating or repeating decimals reveal whether a number "
              "is rational.",
        points=[("🪵", "Natural numbers count; integers add zero and the negatives (fortunes and debts)."),
                ("➗", "A rational number is p/q with integers p, q and q ≠ 0."),
                ("🌊", "Rationals are dense: the average (a + b)/2 always lies between a and b."),
                ("♾️", "Irrational numbers like √2 and π have non-terminating, non-repeating decimals.")],
        words=[("🔢", "natural number"), ("➖", "integer"), ("➗", "rational"), ("0️⃣", "zero"),
               ("♾️", "irrational"), ("📏", "number line"), ("🔁", "repeating"), ("🟰", "terminating")],
        remember="p/q in lowest terms terminates exactly when q has only 2s and/or 5s as prime factors.",
        pick=[("√2 is a rational / an irrational number.", "an irrational"),
              ("4/15 has a terminating / repeating decimal.", "repeating"),
              ("Between any two rationals there is / is not another rational.", "is"),
              ("0.999... is exactly equal to 1 / just below 1.", "1")],
        blanks=[("➗", "A rational number is written p/q where q is not equal to %s.", "0"),
                ("🔁", "12.6 with 6 repeating equals the fraction %s.", "38/3"),
                ("🟰", "The fraction 18/125 has %s decimal places.", "3"),
                ("➖", "4 °C dropping by 15 °C gives %s °C.", "−11")],
        ask=[("Why is √2 irrational?", "Assuming √2 = p/q in lowest terms forces p and q both even — a <b>contradiction</b>."),
             ("Give three rational numbers between 3.1415 and 3.1416.", "<b>3.14151, 3.14152, 3.14153</b>."),
             ("How many kurtas from 15¾ m of silk at 2¼ m each?", "<b>7 kurtas</b> (63/4 ÷ 9/4 = 7).")]),
    4: dict(  # Exploring Algebraic Identities
        teach="This chapter develops algebraic identities and uses them to expand, factorise and simplify. "
              "The child meets (a ± b)², (a + b + c)², (a + b)(a − b), the cube identities (a ± b)³, and "
              "the sum and difference of cubes, and learns to factorise quadratics by splitting the "
              "middle term.",
        points=[("🟦", "(a + b)² = a² + 2ab + b² and (a − b)² = a² − 2ab + b²."),
                ("➖", "(a + b)(a − b) = a² − b², a difference of squares."),
                ("🧊", "(a + b)³ = a³ + 3a²b + 3ab² + b³, and x³ ± y³ factor using (x ± y)."),
                ("🧩", "To factor x² + (a+b)x + ab, split the middle term into a and b.")],
        words=[("🟰", "identity"), ("🟦", "square of a sum"), ("➖", "difference of squares"), ("🧊", "cube"),
               ("🧩", "factorise"), ("✖️", "expand"), ("➗", "common factor"), ("📐", "area model")],
        remember="(a + b)(a − b) = a² − b² turns a product into a difference of squares.",
        pick=[("(a + b)² equals a² + 2ab + b² / a² + b².", "a² + 2ab + b²"),
              ("(s − 2t)(s² + 2st + 4t²) equals s³ − 8t³ / s³ + 8t³.", "s³ − 8t³"),
              ("x² − 11x + 24 factors as (x − 3)(x − 8) / (x + 3)(x + 8).", "(x − 3)(x − 8)"),
              ("n³ − n is always divisible by 6 / 5.", "6")],
        blanks=[("🟦", "(a + b)² = a² + %s + b².", "2ab"),
                ("➖", "104 × 96 worked as (100 + 4)(100 − 4) is %s.", "9984"),
                ("🧊", "The side of a cube of volume p³ + 6p²q + 12pq² + 8q³ is %s.", "p + 2q"),
                ("🧩", "6x² + 7x + 2 factors as (2x + 1)(%s).", "3x + 2")],
        ask=[("Expand (7x + 4y)².", "<b>49x² + 56xy + 16y²</b>."),
             ("A number plus its reciprocal is 10/3; find the number.", "<b>3 or 1/3</b>."),
             ("Find x³ + y³ − 12xy + 64 when x + y = −4.", "<b>0</b> (since x + y + 4 = 0).")]),
    5: dict(  # I'm Up and Down, and Round and Round
        teach="This chapter is about circles. The child learns the circle and its chords, that infinitely "
              "many circles pass through two points but exactly one through three non-collinear points, "
              "facts about chords and their distances from the centre, the angle an arc subtends, and "
              "cyclic quadrilaterals.",
        points=[("⭕", "A circle is all points at a fixed distance (the radius) from its centre."),
                ("🧵", "Equal chords subtend equal angles at the centre and lie equally far from it."),
                ("📐", "A chord of length 2√(r² − d²) lies a distance d from the centre."),
                ("🔄", "The angle an arc makes at the centre is twice the angle it makes on the circle.")],
        words=[("⭕", "circle"), ("➖", "chord"), ("📏", "radius"), ("🎯", "centre"),
               ("🌙", "arc"), ("🔵", "circumcircle"), ("🔗", "cyclic quadrilateral"), ("📐", "subtend")],
        remember="In a cyclic quadrilateral, opposite angles always add up to 180°.",
        pick=[("Exactly one circle passes through three non-collinear / collinear points.", "non-collinear"),
              ("Of two unequal chords, the longer one is closer to / farther from the centre.", "closer to"),
              ("The angle in a semicircle is 90° / 60°.", "90°"),
              ("Opposite angles of a cyclic quadrilateral add to 180° / 360°.", "180°")],
        blanks=[("📏", "A chord of radius 13 that is 5 cm from the centre has length %s cm.", "24"),
                ("🌙", "An arc subtending 70° at the centre subtends %s° on the circle.", "35"),
                ("🔗", "If one angle of a cyclic quadrilateral is 100°, its opposite angle is %s°.", "80"),
                ("⭕", "A regular hexagon inscribed in a circle of radius r has side %s.", "r")],
        ask=[("How many circles pass through two given points?", "<b>Infinitely many</b>, with centres on the perpendicular bisector."),
             ("Find the area of a cyclic quadrilateral with sides 5, 5, 12, 12.", "<b>60</b> square units (two 5-12-13 right triangles)."),
             ("Two parallel chords 6 and 8, on opposite sides of a radius-5 circle, are how far apart?", "<b>7 cm</b>.")]),
    6: dict(  # Measuring Space: Perimeter and Area
        teach="This chapter measures perimeter and area. The child learns π as the circumference-to-"
              "diameter ratio, the circumference and arc length of a circle, the area of triangles "
              "(including Heron's formula), the area of a circle and its sectors, and Brahmagupta's "
              "formula for a cyclic quadrilateral.",
        points=[("⭕", "Circumference is 2πr and arc length is 2πr × (angle / 360°)."),
                ("🔺", "Heron's formula: area = √[s(s−a)(s−b)(s−c)], with s half the perimeter."),
                ("🟠", "The area of a circle is πr², and a sector is πr² × (angle / 360°)."),
                ("🔗", "A median of a triangle splits it into two triangles of equal area.")],
        words=[("🥧", "pi"), ("⭕", "circumference"), ("🌙", "arc"), ("🔺", "Heron's formula"),
               ("🟠", "area"), ("🍰", "sector"), ("📐", "semi-perimeter"), ("🔷", "trapezium")],
        remember="The area of a circle is πr²; the circumference is 2πr.",
        pick=[("The area of a circle is πr² / 2πr.", "πr²"),
              ("Heron's s is half the perimeter / the full perimeter.", "half the perimeter"),
              ("A sector's area is πr² × (angle / 360°) / πr² × angle.", "πr² × (angle / 360°)"),
              ("A median divides a triangle into two equal / unequal areas.", "equal")],
        blanks=[("⭕", "A circle of perimeter 44 cm has radius %s cm.", "7"),
                ("🔺", "A triangle with sides 7, 24, 25 has area %s cm².", "84"),
                ("🟠", "A quadrant of a circle whose circumference is 44 cm has area %s cm².", "38.5"),
                ("🔷", "A path of width s around a 40 m square playground has area %s sq m.", "4s² + 160s")],
        ask=[("Find the area of a trapezium with parallel sides 40 and 20 and equal arms 26.", "<b>720 cm²</b> (height 24)."),
             ("A right triangle has area 54 cm² and one leg 12 cm; find its perimeter.", "<b>36 cm</b> (legs 12, 9, hypotenuse 15)."),
             ("How far does a tyre of diameter 56 cm travel in one turn?", "<b>176 cm</b> (using π = 22/7).")]),
    7: dict(  # The Mathematics of Maybe: Introduction to Probability
        teach="This chapter introduces probability. The child learns the probability scale from 0 to 1, "
              "experimental probability from data, theoretical probability from equally likely outcomes, "
              "sample spaces and events, tree diagrams, and ideas like the Law of Large Numbers and the "
              "gambler's fallacy.",
        points=[("🎲", "Probability runs from 0 (impossible) to 1 (certain)."),
                ("📊", "Experimental probability = times the event happened ÷ total trials."),
                ("🧮", "Theoretical probability = favourable outcomes ÷ total possible outcomes."),
                ("🌳", "A sample space lists every outcome; a tree diagram shows multi-step outcomes.")],
        words=[("🎲", "random"), ("📏", "probability"), ("📊", "experimental"), ("🧮", "theoretical"),
               ("🗂️", "sample space"), ("⭐", "event"), ("🌳", "tree diagram"), ("🔁", "trial")],
        remember="Theoretical probability = favourable outcomes ÷ total possible outcomes.",
        pick=[("The probability of an impossible event is 0 / 1.", "0"),
              ("The probability of heads on a fair coin is 1/2 / 1/4.", "1/2"),
              ("Experimental probability comes from data / assumptions.", "data"),
              ("Each roll of a fair die is independent / linked to the last.", "independent")],
        blanks=[("🎲", "The probability of getting an even number on a fair die is %s.", "1/2"),
                ("🧮", "The probability of picking the letter B from PROBABILITY is %s.", "2/11"),
                ("📊", "Rolling a die 50 times with eight 4s gives experimental probability %s.", "0.16"),
                ("🗂️", "The sample space of a die rolled with a coin tossed has %s outcomes.", "12")],
        ask=[("Three coins are tossed; what is the probability of exactly two heads?", "<b>3/8</b>."),
             ("Two dice are rolled; probability the sum is a prime greater than 5?", "<b>2/9</b> (sums 7 and 11)."),
             ("A bag has 3 red, 2 blue, 1 green ball; probability a pick is not red?", "<b>1/2</b>.")]),
    8: dict(  # Predicting What Comes Next
        teach="This chapter explores sequences and progressions. The child learns explicit and recursive "
              "rules, arithmetic progressions (a fixed common difference) with nth term a + (n−1)d, the "
              "sum of the first n natural numbers, and geometric progressions (a fixed common ratio) with "
              "nth term ar^(n−1), including fractals like the Sierpinski triangle.",
        points=[("🔢", "An explicit rule gives tn from n; a recursive rule builds each term from earlier ones."),
                ("📈", "An AP adds a fixed common difference d: nth term is a + (n − 1)d."),
                ("✖️", "A GP multiplies by a fixed common ratio r: nth term is ar^(n−1)."),
                ("➕", "The sum of the first n natural numbers is n(n + 1)/2.")],
        words=[("🔢", "sequence"), ("📍", "term"), ("📈", "arithmetic progression"), ("✖️", "geometric progression"),
               ("➗", "common difference"), ("🔁", "common ratio"), ("➕", "sum"), ("🔺", "triangular number")],
        remember="AP nth term: a + (n − 1)d. GP nth term: ar^(n−1).",
        pick=[("An AP adds / multiplies a fixed number each time.", "adds"),
              ("A GP has a common ratio / common difference.", "common ratio"),
              ("The sum 1 + 2 + ... + n equals n(n + 1)/2 / n².", "n(n + 1)/2"),
              ("The nth term of an AP is a + (n − 1)d / arⁿ.", "a + (n − 1)d")],
        blanks=[("📈", "The 10th term of the AP 3, 8, 13, 18, ... is %s.", "48"),
                ("➕", "The sum of the first 10 natural numbers is %s.", "55"),
                ("✖️", "Which term of the GP 2, 6, 18, ... is 4374? The %s term.", "8th"),
                ("🔺", "The nth triangular number is %s.", "n(n + 1)/2")],
        ask=[("Which term of the AP 21, 18, 15, ... is −81, and is 0 a term?", "<b>The 35th term</b>; and yes, <b>0 is the 8th term</b>."),
             ("How many two-digit numbers are divisible by 3, and what is their sum?", "<b>30 numbers</b>, summing to <b>1665</b>."),
             ("A GP's first three terms sum to 26 and their squares to 364; find the terms.", "<b>2, 6, 18</b> (or 18, 6, 2).")]),
}

SUMMARY, QBANK = sheets("class9_maths_p1", DATA, "en")
