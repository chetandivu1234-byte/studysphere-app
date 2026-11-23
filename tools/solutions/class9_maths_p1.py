"""Class 9 Maths "Ganita Manjari Part I" (English): illustrated solution cards.

Class 9 is a new NEP textbook with no lower-grade content twin, so every answer
here was worked out directly from the official NCERT chapter PDFs (iemh101-
iemh108) and verified against each chapter's own exercises and worked examples.
These chapters carry no appended answer key, so every numerical answer was
computed and cross-checked by hand against the real pages. Items that depend on
a construction the reader must carry out, on a figure that cannot be resolved,
or that have many valid answers, are marked as own / "look at your book" instead
of inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign
RAD = "&radic;"  # square-root sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The coordinate plane and the axes", "1 to 11",
        do("\U0001F4CD", "Two perpendicular number lines locate every point."),
        answers((("The horizontal and vertical reference lines are the", key("x-axis and y-axis")),
                 ("Their point of intersection, with coordinates (0, 0), is the", key("origin O")),
                 ("In P (x, y), x is the distance from the y-axis and y is the", key("distance from the x-axis")),
                 ("A point on the x-axis has the form (x, 0); on the y-axis", key("(0, y)")),
                 ("The axes divide the plane into four", key("quadrants")),
                 ("Signs of (x, y) in the four quadrants", key("(+,+), (&minus;,+), (&minus;,&minus;), (+,&minus;)")),
                 ("Distance between (x1, y1) and (x2, y2)", key(RAD + "[(x2&minus;x1)&sup2; + (y2&minus;y1)&sup2;]")))),
        tip("Reading a point:", "the first number always moves you left-right, the second always up-down, so (3, &minus;5) and (&minus;5, 3) are different points.")))
    s.append(card(2, "Study table and distances (Exercise Set 1.2)", "7 to 11",
        do("\U0001F4D0", "Use the coordinates to find missing corners and lengths."),
        answers((("Fourth foot of a table with feet (8, 9), (11, 9), (11, 7)", key("(8, 7)")),
                 ("Width and length of that table", key("3 units wide, 2 units long")),
                 ("Can the height of the table be read from this map?", key("No") + " &mdash; the map is only the floor (2-D)"),
                 ("Distance from A (3, 4) to D (7, 1)", key("5 units")),
                 ("Distance from D (7, 1) to M (9, 6)", key(RAD + "29 units")),
                 ("Reflecting a triangle in an axis keeps its side lengths", key("unchanged")))),
        tip("Why Pythagoras works here:", "the horizontal and vertical gaps between two points are the legs of a right triangle whose hypotenuse is the distance between them.")))
    s.append(card(3, "End-of-Chapter: points, lines and midpoints", "12 and 13",
        do("\U0001F9EE", "Reason about coordinates without always plotting."),
        answers((("x- and y-coordinates of the point where the axes meet", key("0 and 0")),
                 ("Point H on the line through W (x = &minus;5) parallel to the y-axis", key("x = &minus;5") + "; H lies in Quadrant II or III"),
                 ("In RAMP with R (3,0), A (0,&minus;2), M (&minus;5,&minus;2), P (&minus;5,2): a side parallel to an axis", key("AM (y = &minus;2) or MP (x = &minus;5)")),
                 ("Mirror-image pair in RAMP and the axis", key("M and P, in the x-axis")),
                 ("Are M (&minus;3,&minus;4), A (0,0), G (6,8) collinear?", key("Yes") + " &mdash; all have slope 4/3 through O"),
                 ("Are R (&minus;5,&minus;1), B (&minus;2,&minus;5), C (4,&minus;12) collinear?", key("No") + " (slopes &minus;4/3 and &minus;7/6 differ"))),
        tip("The midpoint shortcut:", "the midpoint of a segment has coordinates that are the averages of the endpoints' coordinates.")))
    s.append(card(4, "End-of-Chapter: midpoint, circle and square", "13 to 16",
        do("\U0001F4CF", "Averages of coordinates and the distance formula."),
        answers((("Midpoints: is M (0,0) of (&minus;3,0),(3,0)? of (2,3),(3,4),(4,5)?", key("Yes to both") + " (0 and (3,4) are the averages)"),
                 ("B if M (&minus;7,1) is the midpoint of A (3,&minus;4) and B", key("B = (&minus;17, 6)")),
                 ("Trisection points of A (4,7), B (16,&minus;2)", key("P (8, 4) and Q (12, 1)")),
                 ("Radius of circle through A (1,&minus;8), B (&minus;4,7), C (&minus;7,&minus;4) centred at O", key(RAD + "65 units")),
                 ("Are D (&minus;5,6) and E (0,9) inside, on, or outside that circle?", key("D inside (" + RAD + "61), E outside (9)")),
                 ("Is A (2,1), B (&minus;1,2), C (&minus;2,&minus;1), D (1,&minus;2) a square? Its area", key("Yes; area 10 sq units")))),
        tip("Checking a square:", "all four sides equal AND the two diagonals equal forces the figure to be a square &mdash; here each side is " + RAD + "10 and each diagonal " + RAD + "20.")))
    s.append(card(5, "Screen and city grid (End-of-Chapter 15 & 14)", "13 and 14",
        do("\U0001F5A5", "Compare distances with radii and grid labels."),
        answers((("Does circle centre A (100,150) r 80 go off an 800&times;600 screen?", key("No") + " (it spans x 20-180, y 70-230)"),
                 ("Do the icons centre A (100,150) r 80 and B (250,230) r 100 meet?", key("Yes") + " &mdash; centres are 170 apart, radii sum 180"),
                 ("City streets 200 m apart, 1 cm = 200 m: streets each way", key("10")),
                 ("How many crossings are named (4, 3)?", key("Exactly one")),
                 ("Is the crossing (3, 4) the same as (4, 3)?", key("No") + " &mdash; the order of the street numbers matters"))),
        own("Problems 4, 8 and the city sketch (Q14 i) ask you to plot your own triangles and draw the model &mdash; do these on graph paper; the exact points are your own choice.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Degree, coefficients and values", "16 to 21",
        do("\U0001F524", "The degree is the highest power of the variable."),
        answers((("Degrees of 2x&sup2;&minus;5x+3, y&sup3;+2y&minus;1, &minus;9, 4z&minus;3", key("2, 3, 0, 1")),
                 ("Coefficients of x&sup2; and x&sup3; in x&#8308;&minus;3x&sup3;+6x&sup2;&minus;2x+7", key("6 and &minus;3")),
                 ("Coefficient of z in 4z&sup3;+5z&sup2;&minus;11", key("0")),
                 ("Constant term of 9x&sup3;+5x&sup2;&minus;8x&minus;10", key("&minus;10")),
                 ("Value of 5x&minus;3 at x = 0, &minus;1, 2", key("&minus;3, &minus;8, 7")),
                 ("Value of 7s&sup2;&minus;4s+6 at s = 0, &minus;3, 4", key("6, 81, 102")))),
        tip("Degree names:", "degree 1 is linear, 2 is quadratic, 3 is cubic, and a lone number is a degree-0 constant polynomial.")))
    s.append(card(2, "Word problems with linear equations", "21 and 37",
        do("\U0001F4DD", "Turn each sentence into one linear equation."),
        answers((("Salil and his mother (3&times; his age), ages add to 70 in 5 years", key("15 and 45 years")),
                 ("Two positive integers, difference 63, ratio 2 : 5", key("42 and 105")),
                 ("Ruby has thrice as many " + R + "2 coins as " + R + "5 coins, total " + R + "88", key("24 two-rupee and 8 five-rupee coins")),
                 ("A 300 ft fence cut so one piece is 4&times; the other", key("60 ft and 240 ft")),
                 ("Rectangle: length = twice width + 3, perimeter 24 cm", key("9 cm by 3 cm")),
                 ("Two-digit number, digits differ by 3, number + reverse = 143", key("58 and 85")))),
        tip("Name the unknown:", "call the quantity you want x, write every other quantity in terms of x, then the single condition becomes one solvable equation.")))
    s.append(card(3, "Linear patterns, growth and decay", "22 to 39",
        do("\U0001F4C8", "A fixed step each time is a linear pattern."),
        answers((("Tiles at stage n in the 1, 3, 5, 7, ... pattern", key("2n &minus; 1")),
                 ("Savings: " + R + "500 plus " + R + "150 each month, nth month", key(R + "(500 + 150n)")),
                 ("Rally of 120 losing 9 members an hour, nth hour", key("120 &minus; 9n")),
                 ("Plant 1.75 ft growing 0.5 ft a month: height after 7 months, rule", key("5.25 ft; h = 1.75 + 0.5t")),
                 ("Phone " + R + "10,000 losing " + R + "800 a year: value after 3 years, rule", key(R + "7,600; v = 10000 &minus; 800t")),
                 ("Recharge " + R + "600 losing " + R + "15 a day: days to run out", key("40 days")))),
        tip("Growth or decay:", "a positive step (adding each time) is linear growth; a negative step (subtracting each time) is linear decay.")))
    s.append(card(4, "Lines y = ax + b (slope and intercept)", "26 to 37",
        do("\U0001F4CA", "a is the slope, b is where the line cuts the y-axis."),
        answers((("Modules bill: 10 &rarr; " + R + "400, 14 &rarr; " + R + "500, find a and b", key("a = 25, b = 150")),
                 ("Badminton: 10 h &rarr; " + R + "800, 15 h &rarr; " + R + "1100", key("a = 60, b = 200")),
                 ("&deg;C = a&middot;&deg;F + b from (0,32) and (100,212)", key("a = 5/9, b = &minus;160/9")),
                 ("Slope and y-intercept of 2y = 4x + 7", key("slope 2, intercept 3.5")),
                 ("Which of y=&minus;3x+4, 2y=4x+7, 5y=6x&minus;10, 3y=6x&minus;11 are parallel?", key("2y = 4x+7 and 3y = 6x&minus;11") + " (both slope 2)"),
                 ("Where a line y = ax + b cuts the y-axis", key("(0, b)")))),
        tip("Same slope, parallel lines:", "changing b slides a line up or down but keeps its slope, so lines with equal a never meet.")))
    s.append(card(5, "End-of-Chapter: finding the polynomial", "36 to 39",
        do("\U0001F9EE", "Use two points or two conditions to pin down a line."),
        answers((("Number with (5/2)n + 2/3 = &minus;7/12", key("&minus;1/2")),
                 ("Positive number 5&times; another; +21 to both makes one twice the other", key("7 and 35")),
                 ("Two-digit matchstick hexagons: rule, 15th stage, can 200 occur?", key("5n + 1; 76; No")),
                 ("Linear p(x) through (1,5) and (3,11); where it cuts the axes", key("p(x) = 3x + 2; (0,2) and (&minus;2/3, 0)")),
                 ("313 K in &deg;F, and 158 &deg;F in K, using y = (9/5)(x&minus;273)+32", key("104 &deg;F; 343 K")),
                 ("What every f(x) = ax + a (a &gt; 0) has in common", key("they all pass through (&minus;1, 0)")))),
        tip("A line from two facts:", "a linear polynomial has only two unknowns (slope and intercept), so any two points or two conditions fix it completely.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Counting, integers and Brahmagupta's rules", "41 to 46",
        do("\U0001F9EE", "From tally marks to zero and negative numbers."),
        answers((("Lothal trade: 15 ingots per 2 bags, so 12 bags give", key("90 ingots")),
                 ("11, 13, 17, 19 are primes; the next three such numbers", key("23, 29, 31")),
                 ("Are the natural numbers closed under subtraction?", key("No") + " (e.g. 3 &minus; 5 = &minus;2 is not natural)"),
                 ("Ladakh 4 &deg;C dropping 15 &deg;C by midnight", key("&minus;11 &deg;C")),
                 ("Loan 850, profit 1200, loss 450: &minus;850 + 1200 &minus; 450", key("&minus;100 (a debt of " + R + "100)")),
                 ("(&minus;12)&times;5, (&minus;8)&times;(&minus;7), 0&minus;(&minus;14), (&minus;20)&divide;4", key("&minus;60, 56, 14, &minus;5")))),
        tip("Two debts make a fortune:", "removing a debt leaves you richer, which is why a negative times a negative is positive.")))
    s.append(card(2, "Arithmetic of rational numbers", "46 to 50",
        do("➗", "Add over a common denominator; multiply across."),
        answers((("2/5 + 3/10, 7/12 + 5/8, &minus;4/7 + 3/14", key("7/10, 29/24, &minus;5/14")),
                 ("5/6 &minus; 1/4, 11/8 &minus; 3/4, &minus;7/9 &minus; (&minus;2/3)", key("7/12, 5/8, &minus;1/9")),
                 ("2/3 &times; 3/10, 7/11 &times; 5/8, &minus;4/7 &times; 5/14", key("1/5, 35/88, &minus;10/49")),
                 ("2/3 &divide; 3/10, 7/11 &divide; 5/8, &minus;4/7 &divide; 5/14", key("20/9, 56/55, &minus;8/5")),
                 ("(7/9)(6/7 &minus; 3/4) using distributivity", key("1/12")),
                 ("Solve x/3 + x/5 = 16/15", key("x = 2")))),
        tip("Divide by flipping:", "dividing by a fraction is the same as multiplying by its reciprocal (the fraction turned upside down).")))
    s.append(card(3, "Density, number line and " + RAD + "2", "50 to 56",
        do("\U0001F4CF", "Between any two rationals lies another one."),
        answers((("A rational number strictly between &minus;1/2 and 1/4", key("0 (or &minus;1/4, 1/8)")),
                 ("Simplify &minus;(1/4) + 5/12", key("1/6")),
                 ("Kurtas from 15&frac34; m of silk at 2&frac14; m each", key("7 kurtas")),
                 ("Three rationals between 3.1415 and 3.1416", key("3.14151, 3.14152, 3.14153")),
                 ("Why is " + RAD + "2 not a fraction p/q?", key("assuming it is forces p and q both even") + " &mdash; a contradiction"),
                 ("A rational always lies between a and b: take their", key("average (a + b)/2")))),
        tip("A quick in-between:", "the average of two numbers always sits exactly halfway between them, so you can never run out of rationals.")))
    s.append(card(4, "Terminating and repeating decimals", "57 to 65",
        do("\U0001F501", "Prime factors of the denominator decide the type."),
        answers((("Terminating or repeating: 7/20, 4/15, 13/250", key("terminating, repeating, terminating")),
                 ("3/50 and 2/9 as decimals", key("0.06 and 0.2222... (0.2 repeating)")),
                 ("12.6 (6 repeating) as a fraction", key("38/3")),
                 ("0.0120 and 0.23 (23 repeating) as fractions", key("3/250 and 23/99")),
                 ("2.05 (5 repeating) as a fraction", key("37/18")),
                 ("Decimal places of 18/125, and of a number with denominator 2&sup3;&times;5", key("3 and 3")))),
        tip("When a decimal stops:", "p/q in lowest terms terminates exactly when q has only 2s and/or 5s as prime factors, because then q can be scaled to a power of 10.")))
    s.append(card(5, "Finding numbers in between and 0.999...", "62 to 66",
        do("\U0001F522", "List rationals between two given numbers."),
        answers((("Six rational numbers between 3 and 4", key("3.1, 3.2, 3.3, 3.4, 3.5, 3.6")),
                 ("Five rational numbers between 2/5 and 3/5", key("21/50, 23/50, 25/50, 27/50, 29/50")),
                 ("Five rational numbers between 1/6 and 2/5", key("6/30, 7/30, 8/30, 9/30, 10/30")),
                 ("Rational x with x/3 + x/5 = 16/15", key("2")),
                 ("Why 0.999... equals 1 (let x = 0.9..., 10x &minus; x)", key("9x = 9, so x = 1")),
                 ("Classify " + RAD + "81, " + RAD + "12, 0.333..., 1.0100100010...", key("rational, irrational, rational, irrational")))),
        tip("Same-denominator trick:", "write both fractions with a large common denominator and the whole numbers in between give you as many rationals as you need.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The square identities", "68 to 75",
        do("\U0001F7E6", "(a &plusmn; b)&sup2; comes from a square split into parts."),
        answers((("(a + b)&sup2; and (a &minus; b)&sup2;", key("a&sup2;+2ab+b&sup2; and a&sup2;&minus;2ab+b&sup2;")),
                 ("Expand (7x + 4y)&sup2;", key("49x&sup2; + 56xy + 16y&sup2;")),
                 ("Expand (2.5p + 1.5q)&sup2;", key("6.25p&sup2; + 7.5pq + 2.25q&sup2;")),
                 ("64&sup2;, 105&sup2;, 205&sup2; using (a + b)&sup2;", key("4096, 11025, 42025")),
                 ("79&sup2;, 193&sup2;, 299&sup2; using (a &minus; b)&sup2;", key("6241, 37249, 89401")),
                 ("Why the three consecutive squares trick always gives 2", key("(n&minus;1)&sup2; + (n+1)&sup2; &minus; 2n&sup2; = 2")))),
        tip("Squaring near a round number:", "write 299 as 300 &minus; 1 or 64 as 60 + 4, then one identity turns the square into easy mental arithmetic.")))
    s.append(card(2, "Factorising with identities", "71 to 82",
        do("\U0001F9E9", "Recognise a perfect-square or sum/product pattern."),
        answers((("Factor 9x&sup2; + 24xy + 16y&sup2; and 49x&sup2; + 28xy + 4y&sup2;", key("(3x+4y)&sup2; and (7x+2y)&sup2;")),
                 ("Factor 9a&sup2;+4b&sup2;+c&sup2;&minus;12ab+6ac&minus;4bc", key("(3a &minus; 2b + c)&sup2;")),
                 ("Factor s&sup2; &minus; 11s + 24", key("(s &minus; 3)(s &minus; 8)")),
                 ("Fill: 10x&sup2; &minus; 11x &minus; 6 = (2x &minus; 3)(___)", key("(5x + 2)")),
                 ("Factor 6x&sup2; + 7x + 2", key("(2x + 1)(3x + 2)")),
                 ("Factor r&sup2; &minus; r &minus; 42", key("(r &minus; 7)(r + 6)")))),
        tip("Splitting the middle term:", "to factor x&sup2; + (a+b)x + ab, find two numbers that add to the x-coefficient and multiply to the constant.")))
    s.append(card(3, "Cubes and the three-variable identity", "82 to 86",
        do("\U0001F9CA", "A cube of edge a + b splits into cubes and cuboids."),
        answers((("(a + b)&sup3; and (a &minus; b)&sup3;", key("a&sup3;+3a&sup2;b+3ab&sup2;+b&sup3; and a&sup3;&minus;3a&sup2;b+3ab&sup2;&minus;b&sup3;")),
                 ("Side of a cube of volume p&sup3;+6p&sup2;q+12pq&sup2;+8q&sup3;", key("p + 2q")),
                 ("(x &minus; y)(x&sup2; + xy + y&sup2;) and (x + y)(x&sup2; &minus; xy + y&sup2;)", key("x&sup3; &minus; y&sup3; and x&sup3; + y&sup3;")),
                 ("x&sup3;+y&sup3;+z&sup3;&minus;3xyz equals", key("(x+y+z)(x&sup2;+y&sup2;+z&sup2;&minus;xy&minus;yz&minus;zx)")),
                 ("Sum of cubes if x+y+z=10, xyz=25, x&sup2;+y&sup2;+z&sup2;=38", key("145")),
                 ("(a+b+c)&sup2;+(a+b&minus;c)&sup2;+(a&minus;b+c)&sup2;+(a&minus;b&minus;c)&sup2;", key("4(a&sup2; + b&sup2; + c&sup2;)")))),
        tip("Reuse an identity:", "replacing b by &minus;b in (a+b)&sup3; instantly gives (a&minus;b)&sup3;, with its signs alternating.")))
    s.append(card(4, "End-of-Chapter: products and factors", "88 to 90",
        do("\U0001F9EE", "Pick the identity that matches the shape."),
        answers((("(2s + 7)(2s &minus; 7) and (s &minus; 2t)(s&sup2; + 2st + 4t&sup2;)", key("4s&sup2; &minus; 49 and s&sup3; &minus; 8t&sup3;")),
                 ("17&times;21, 104&times;96, 24&times;16 using a&sup2; &minus; b&sup2;", key("357, 9984, 384")),
                 ("147&sup3; and 199&sup3;", key("3176523 and 7880599")),
                 ("Factor 9m&sup2; &minus; 12m + 4 and p&sup3;+q&sup3;+27r&sup3;&minus;9pqr", key("(3m &minus; 2)&sup2; and (p+q+3r)(p&sup2;+q&sup2;+9r&sup2;&minus;pq&minus;3qr&minus;3pr)")),
                 ("Area 25a&sup2;&minus;30ab+9b&sup2; and 36s&sup2;&minus;49t&sup2; as length&times;breadth", key("(5a&minus;3b)&sup2; and (6s+7t)(6s&minus;7t)")),
                 ("Pool area 2x&sup2;+7x+3, width 2x+1: its length", key("x + 3 hastas")))),
        tip("A difference of squares:", "any product like 104&times;96 becomes (100+4)(100&minus;4) = 100&sup2; &minus; 4&sup2;, done in one step.")))
    s.append(card(5, "End-of-Chapter: proofs and clever values", "89 and 90",
        do("✔", "Identities prove general facts, not just sums."),
        answers((("Number plus its reciprocal equals 10/3", key("3 or 1/3")),
                 ("If x&minus;2 and x&minus;1/2 are factors of px&sup2;+5x+r", key("p = r = &minus;2, so p = r")),
                 ("Prove a&sup3;+b&sup3;+c&sup3;&minus;3abc with a+b+c=5, ab+bc+ca=10", key("= 5&times;(&minus;5) = &minus;25")),
                 ("Why n&sup3; &minus; n is always divisible by 6", key("n(n&minus;1)(n+1) is a product of 3 consecutive integers")),
                 ("x&sup3;+y&sup3;&minus;12xy+64 when x + y = &minus;4", key("0")),
                 ("x&sup3;&minus;8y&sup3;&minus;36xy&minus;216 when x = 2y + 6", key("0")))),
        tip("Spot a hidden identity:", "x&sup3;+y&sup3;+z&sup3;&minus;3xyz is zero whenever x+y+z = 0, which is why both of the last answers collapse to 0.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Circles, chords and how many circles", "93 to 98",
        do("⭕", "A circle is all points one radius from the centre."),
        answers((("A chord through the centre of a circle is a", key("diameter")),
                 ("Longest chord in a circle of radius 5", key("10 (the diameter)")),
                 ("Number of circles through two given points A and B", key("infinitely many")),
                 ("Their centres all lie on the", key("perpendicular bisector of AB")),
                 ("Number of circles through three non-collinear points", key("exactly one")),
                 ("Least radius of a circle through two points A and B", key("half of AB")))),
        tip("The circumcircle:", "the perpendicular bisectors of a triangle's sides all meet at one point, the circumcentre, which is the centre of the one circle through all three vertices.")))
    s.append(card(2, "Chords and the angles they subtend", "98 to 105",
        do("\U0001F9F5", "Equal chords and equal distances go together."),
        answers((("Equal chords subtend, at the centre,", key("equal angles") + " (and the converse)"),
                 ("The line from the centre to a chord's midpoint is", key("perpendicular to the chord")),
                 ("A perpendicular from the centre to a chord", key("bisects the chord")),
                 ("Chords of equal length are, from the centre,", key("equidistant") + " (and the converse)"),
                 ("Of two unequal chords, the longer one is", key("closer to the centre")),
                 ("Chord length when radius is r and distance is d", key("2" + RAD + "(r&sup2; &minus; d&sup2;)")))),
        tip("Why the formula works:", "the radius, the distance from the centre and half the chord form a right triangle, so the Baudhayana-Pythagoras theorem gives the chord length.")))
    s.append(card(3, "Computing chord lengths and distances", "101 to 110",
        do("\U0001F4D0", "Use 2" + RAD + "(r&sup2; &minus; d&sup2;) and its rearrangements."),
        answers((("Chord of a radius-7 circle, 6 from the centre", key("2" + RAD + "13 cm")),
                 ("Two parallel chords 6 and 8 on opposite sides, radius 5", key("7 cm apart")),
                 ("Chord 5 cm from the centre, radius 13", key("24 cm")),
                 ("Radius 15, chord 9 cm from the centre: chord length", key("24 cm")),
                 ("Diameter 26, chord 24: distance from the centre", key("5 cm")),
                 ("Chord of length 16 a distance 6 from the centre: radius", key("10 cm")))),
        tip("Half the chord:", "always drop the perpendicular from the centre first &mdash; it splits the chord in half and makes a right triangle you can solve.")))
    s.append(card(4, "Angles of arcs and cyclic quadrilaterals", "107 to 114",
        do("\U0001F310", "The centre angle is twice the circle-point angle."),
        answers((("Arc subtending 70&deg; at the centre: angle at a point on the circle", key("35&deg;")),
                 ("Central angle 60&deg;, radius 12: the chord AB", key("12 cm")),
                 ("Angle in a semicircle (subtended by a diameter)", key("90&deg;")),
                 ("Find x in Fig. 5.26 (cyclic 4-gon, opposite angle 100&deg;)", key("80&deg;")),
                 ("Cyclic quadrilateral: &ang;A = 75&deg; and &ang;B = 110&deg; give", key("&ang;C = 105&deg; and &ang;D = 70&deg;")),
                 ("&ang;P = (2x+10)&deg;, &ang;R = (3x&minus;20)&deg; opposite in a cyclic 4-gon", key("x = 38, so &ang;P = 86&deg;, &ang;R = 94&deg;")))),
        tip("Opposite angles add to 180&deg;:", "in any cyclic quadrilateral a pair of opposite angles always sums to a straight angle, because together their arcs make the whole circle.")))
    s.append(card(5, "End-of-Chapter: areas and hexagons", "114 and 115",
        do("\U0001F9EE", "Combine the chord and cyclic facts."),
        answers((("Area of a cyclic quadrilateral with sides 5, 5, 12, 12", key("60 sq units") + " (two 5-12-13 right triangles)"),
                 ("Two parallel chords 10 and 24, same side, 7 cm apart: radius", key("13 cm")),
                 ("Side of a regular hexagon inscribed in a circle of radius r", key("r")),
                 ("Distance of each hexagon side from the centre", key("(" + RAD + "3 / 2) r")),
                 ("Three non-collinear points determine", key("exactly one circle")))),
        own("The 'draw the circumcircle', 'construct a chord 3 cm from the centre' and similar construction tasks (Exercise 5.1, Q13) are done with ruler and compass in your notebook &mdash; follow the steps, there is no single number answer.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Circumference and arc length", "118 to 128",
        do("⭕", "Use &pi; &asymp; 22/7 unless told otherwise."),
        answers((("Radius of a circle of perimeter 44 cm", key("7 cm")),
                 ("Circumference for radii 7, 10, 12 cm", key("44, 62.9, 75.4 cm")),
                 ("Arc: radius 3.5 cm at 60&deg;, and radius 6.3 m at 120&deg;", key("3.67 cm and 13.2 m")),
                 ("Perimeter of a sector, radius 14 cm, angle 75&deg;", key("46.33 cm")),
                 ("Tyre of diameter 56 cm: distance in one turn", key("176 cm")),
                 ("Ratio of radii if two circles' perimeters are 5 : 4", key("5 : 4")))),
        tip("Arc length:", "an arc is a fraction of the whole circle, so its length is 2&pi;r &times; (angle / 360&deg;).")))
    s.append(card(2, "Area of triangles (Heron's formula)", "132 to 143",
        do("\U0001F53A", "s is half the perimeter; then " + RAD + "[s(s&minus;a)(s&minus;b)(s&minus;c)]."),
        answers((("Trapezium: parallel sides 40 and 20, equal arms 26", key("720 cm&sup2;")),
                 ("Triangle with sides 8, 11 and perimeter 32 (third side 13)", key("8" + RAD + "30 cm&sup2;")),
                 ("Triangular plot, sides 3 : 5 : 7, perimeter 300 m", key("1500" + RAD + "3 m&sup2;")),
                 ("Rhombus, one diagonal twice the other, area 128 cm&sup2;", key("shorter diagonal 8" + RAD + "2 cm")),
                 ("P, Q on side AB of a parallelogram: area(&#9651;PCD) : area(&#9651;QCD)", key("1 : 1")),
                 ("Square ABCD, P inside: red (PAB+PCD) : green (PBC+PDA)", key("1 : 1")))),
        tip("A median halves the area:", "a median splits a triangle into two triangles of equal area, since they share the same height and have equal bases.")))
    s.append(card(3, "Area of a circle and its sectors", "144 to 148",
        do("\U0001F7E0", "Area = &pi;r&sup2;; a sector is &pi;r&sup2; &times; (angle/360&deg;)."),
        answers((("Sector area, radius 7 cm, angle 60&deg;", key("25.67 cm&sup2;")),
                 ("Area of a quadrant whose circumference is 44 cm", key("38.5 cm&sup2;")),
                 ("Area swept by a 7 cm minute hand in 10 minutes (60&deg;)", key("25.67 cm&sup2;")),
                 ("Radius 10, 90&deg; sector (&pi; = 3.14): minor and major", key("78.5 cm&sup2; and 235.5 cm&sup2;")),
                 ("Two wipers, 28 cm blades, each sweeping 120&deg;", key("1642.67 cm&sup2;")),
                 ("Area of a circle in terms of its circumference C", key("C&sup2; / 4&pi;")))),
        tip("Slicing a circle:", "cut the disc into thin sectors and lay them alternately &mdash; they form a near-rectangle of base &pi;r and height r, giving area &pi;r&sup2;.")))
    s.append(card(4, "End-of-Chapter: areas and wheels", "149 to 151",
        do("\U0001F9EE", "Heron's formula and right-triangle areas."),
        answers((("Isosceles triangle, perimeter 40 cm, equal sides 15", key("50" + RAD + "2 cm&sup2;")),
                 ("Isosceles triangle, base 10 cm, area 60 cm&sup2;: equal sides", key("13 cm each")),
                 ("Right triangle, area 54 cm&sup2;, one leg 12: perimeter", key("36 cm")),
                 ("Triangle sides 2 : 3 : 4, perimeter 45 cm", key("(75" + RAD + "15)/4 cm&sup2;")),
                 ("Triangle with sides 7, 24, 25 (two ways)", key("84 cm&sup2;")),
                 ("Wheel of diameter 60 cm turning 100 times", key("188.57 m")))),
        tip("Spotting a right triangle:", "7, 24, 25 satisfies 7&sup2; + 24&sup2; = 25&sup2;, so area is simply half of 7 &times; 24 &mdash; and Heron's formula agrees.")))
    s.append(card(5, "Path and playground areas", "90 and 153",
        do("\U0001F7E9", "Outer area minus inner area gives a border."),
        answers((("Area of a path width s around a 40 m square playground", key("4s&sup2; + 160s sq m")),
                 ("Quadrant area whose circumference is 66 cm (radius 10.5)", key("86.625 cm&sup2;")),
                 ("Car wheel outer radius 28 cm: distance in one turn", key("176 cm = 1.76 m")),
                 ("Turns of that wheel in 1 km", key("about 568")),
                 ("Area of a triangle from its incircle radius r and sides", key("r(a + b + c)/2")))),
        own("The figure-based starred problems (shaded fractions, the 4-petalled flower, the nine stacked rectangles) depend on reading the exact figure, so work them from your own copy; a single number is not given here for those.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Probability, randomness and the scale", "155 to 161",
        do("\U0001F3B2", "Probability runs from 0 (impossible) to 1 (certain)."),
        answers((("Probability of an impossible event, and of a certain one", key("0 and 1")),
                 ("Probability of heads on one toss of a fair coin", key("1/2")),
                 ("Probability of an even number on a fair die", key("1/2")),
                 ("Rolling a die 50 times, a 4 appears 8 times: experimental P", key("8/50 = 0.16")),
                 ("Probability of the letter B from the word PROBABILITY", key("2/11")),
                 ("As trials increase, experimental P approaches", key("the theoretical probability") + " (Law of Large Numbers)"))),
        tip("The gambler's fallacy:", "each toss is independent, so after six heads the next toss is still 1/2 for tails &mdash; the coin has no memory.")))
    s.append(card(2, "Experimental probability from samples", "164 to 166",
        do("\U0001F36C", "Estimate from counts, then scale to the whole group."),
        answers((("30 sweets, 8 green: probability a pick is green", key("4/15")),
                 ("7 of those 30 are yellow: likely yellow in 600", key("140")),
                 ("40 students, 11 like Arts club: probability of Arts", key("11/40")),
                 ("9 of 40 like Sports: estimate for 800 students", key("180")),
                 ("Roll a die 12 times, a 3 thrice: experimental vs theoretical P", key("1/4 vs 1/6")),
                 ("Why those two differ, and what happens with 6000 rolls", key("small samples vary; it nears 1/6")))),
        tip("Scaling up:", "multiply the sample's fraction by the whole population to estimate the count &mdash; (7/30) of 600 is 140 yellow sweets.")))
    s.append(card(3, "Sample spaces, events and tree diagrams", "166 to 169",
        do("\U0001F333", "The sample space lists every possible outcome."),
        answers((("Sample size when a single die is rolled", key("6")),
                 ("Sample space for a die and a coin together", key("12 outcomes")),
                 ("Snacks (Samosa, Pakora, Bhaji) with Chai or Lassi", key("6 combinations")),
                 ("Two coins tossed: event 'at least one head'", key("{HH, HT, TH}")),
                 ("Basket A (1 apple, 2 oranges), B (banana, mango): P(apple, banana)", key("1/6")),
                 ("Tossing a fair coin twice: probability of two heads", key("1/4")))),
        tip("Multiplying along branches:", "on a tree diagram the probability of a full path is the product of the probabilities along its branches.")))
    s.append(card(4, "End-of-Chapter: theoretical probability", "169 to 172",
        do("\U0001F9EE", "Favourable outcomes over total outcomes."),
        answers((("Two coins: probability of at least one head", key("3/4")),
                 ("Cards 1 to 10: probability of an even number", key("1/2")),
                 ("Die: probability of a number greater than 4", key("1/3")),
                 ("Bag 3 red, 2 blue, 1 green: probability not red", key("1/2")),
                 ("Three coins: probability of exactly two heads", key("3/8")),
                 ("Tyres (20, 210, 325, 445 of 1000): P(4000-14000 km)", key("0.535")))),
        tip("Count carefully:", "theoretical probability assumes every listed outcome is equally likely, so you just count the favourable ones and divide by the total.")))
    s.append(card(5, "End-of-Chapter: spinners, draws and dice", "171 to 173",
        do("\U0001F3AF", "List outcomes, then count the favourable ones."),
        answers((("Spinner 1-8: P(8), P(odd), P(a number &gt; 2)", key("1/8, 1/2, 3/4")),
                 ("Spinner 1-8: P(less than 9), P(a multiple of 3)", key("1 and 1/4")),
                 ("PEACE cards: P(P, E or C) and P(not E)", key("4/5 and 3/5")),
                 ("4 red, 5 blue, draw two: P(red then blue), P(two blue)", key("5/18 and 5/18")),
                 ("Two dice: probability the sum is a prime greater than 5", key("2/9")),
                 ("A dye on a 2 m &times; 3 m board: P(inside a 1 m circle)", key("&pi;/24 &asymp; 0.13")))),
        tip("Without replacement:", "when a ball is kept aside, the second draw has one fewer ball, so the denominators change from 9 to 8 as you go.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Sequences, explicit and recursive rules", "174 to 180",
        do("\U0001F522", "An explicit rule uses the position n directly."),
        answers((("First five terms of tn = 3n &minus; 4", key("&minus;1, 2, 5, 8, 11")),
                 ("First five terms of tn = 2 &minus; 5n", key("&minus;3, &minus;8, &minus;13, &minus;18, &minus;23")),
                 ("First five terms of tn = n&sup2; &minus; 2n + 3", key("2, 3, 6, 11, 18")),
                 ("10th and 15th terms of tn = 5n &minus; 3", key("47 and 72")),
                 ("Are 97 and 172 terms of tn = 5n &minus; 3?", key("Yes: 20th and 35th terms")),
                 ("Recursive rule u1 = 1, un = 2un&minus;1 + 3: first four terms", key("1, 5, 13, 29")))),
        tip("Explicit vs recursive:", "an explicit rule finds any term straight from n; a recursive rule builds each term from the ones before it.")))
    s.append(card(2, "Arithmetic progressions (APs)", "180 to 186",
        do("\U0001F4C8", "An AP adds a fixed common difference each time."),
        answers((("nth term of an AP with first term a and difference d", key("a + (n &minus; 1)d")),
                 ("10th and 26th terms of 3, 8, 13, 18, ...", key("48 and 128")),
                 ("Which term of 21, 18, 15, ... is &minus;81? Is 0 a term?", key("35th; yes, 0 is the 8th term")),
                 ("nth term of 11, 8, 5, 2, ...", key("14 &minus; 3n")),
                 ("50-term AP: 3rd term 12, last 106: the 29th term", key("64")),
                 ("Two-digit multiples of 3: how many, and their sum", key("30 numbers, sum 1665")))),
        tip("Reverse-and-add:", "writing a sum of consecutive numbers forwards and backwards and adding gives the pairing trick: 1 + 2 + ... + n = n(n+1)/2.")))
    s.append(card(3, "Sums and more APs", "183 to 186",
        do("➕", "Sum of the first n natural numbers is n(n+1)/2."),
        answers((("Sum of the first 10 natural numbers", key("55")),
                 ("Sum 25 + 26 + ... + 58", key("1411")),
                 ("Marbles in rows 1, 2, 3, ..., 25", key("325")),
                 ("Harish: " + R + "5,00,000 rising " + R + "20,000 a year, reaching " + R + "7,00,000", key("after 10 years")),
                 ("The nth triangular number", key("n(n + 1)/2")),
                 ("T4..T8 for T1=1, T2=2, T3=4, Tn = Tn&minus;1+Tn&minus;2+Tn&minus;3", key("7, 13, 24, 44, 81")))),
        tip("A running total:", "a sum like 25 + ... + 58 is S58 &minus; S24, each found with the n(n+1)/2 formula, then subtracted.")))
    s.append(card(4, "Geometric progressions (GPs)", "186 to 194",
        do("✖", "A GP multiplies by a fixed common ratio each time."),
        answers((("nth term of a GP with first term a and ratio r", key("a r^(n&minus;1)")),
                 ("12th term of a GP, ratio 2, 8th term 192", key("3072")),
                 ("10th and nth terms of 5, 25, 125, ...", key("5^10 and 5^n")),
                 ("Which term of 2, 6, 18, ... is 4374?", key("8th term")),
                 ("Which term of " + RAD + "2, 2, 2" + RAD + "2, 4, ... is 128?", key("14th term")),
                 ("Black triangles at stage n of the Sierpinski triangle", key("3^n") + "; area (3/4)^n")),),
        tip("Constant ratio:", "divide any term by the one before it; if that ratio is always the same, the sequence is a GP.")))
    s.append(card(5, "End-of-Chapter: APs, GPs and sums", "194 to 196",
        do("\U0001F9EE", "Set up equations from the given terms."),
        answers((("31st term of an AP with 11th term 38 and 16th term 73", key("178")),
                 ("AP with 3rd term 16 and 7th &minus; 5th = 12", key("4, 10, 16, 22, ... (a = 4, d = 6)")),
                 ("Three-digit numbers divisible by 7; multiples of 4 between 10 and 250", key("128 and 60")),
                 ("Bacteria doubling from 30: at the 2nd, 4th, nth hour", key("120, 480, 30&middot;2^n")),
                 ("Smallest n with 1 + 2 + ... + n greater than 1000", key("45")),
                 ("GP: first three terms sum 26, squares sum 364", key("2, 6, 18 (or 18, 6, 2)")))),
        tip("Two terms fix an AP or GP:", "any two given terms give two equations in a and d (or a and r), which you solve together for the rule.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Orienting Yourself - The Use of Coordinates.pdf",
         title="Orienting Yourself: The Use of Coordinates",
         unit="Ganita Manjari I &middot; Coordinates", build=ch1),
    dict(number=2, file="02 - Introduction to Linear Polynomials.pdf",
         title="Introduction to Linear Polynomials",
         unit="Ganita Manjari I &middot; Linear Polynomials", build=ch2),
    dict(number=3, file="03 - The World of Numbers.pdf",
         title="The World of Numbers",
         unit="Ganita Manjari I &middot; Number Systems", build=ch3),
    dict(number=4, file="04 - Exploring Algebraic Identities.pdf",
         title="Exploring Algebraic Identities",
         unit="Ganita Manjari I &middot; Algebraic Identities", build=ch4),
    dict(number=5, file="05 - I'm Up and Down, and Round and Round.pdf",
         title="I&rsquo;m Up and Down, and Round and Round",
         unit="Ganita Manjari I &middot; Circles", build=ch5),
    dict(number=6, file="06 - Measuring Space - Perimeter and Area.pdf",
         title="Measuring Space: Perimeter and Area",
         unit="Ganita Manjari I &middot; Perimeter and Area", build=ch6),
    dict(number=7, file="07 - The Mathematics of Maybe - Introduction to Probability.pdf",
         title="The Mathematics of Maybe: Introduction to Probability",
         unit="Ganita Manjari I &middot; Probability", build=ch7),
    dict(number=8, file="08 - Predicting What Comes Next - Exploring Sequences and Progressions.pdf",
         title="Predicting What Comes Next: Exploring Sequences and Progressions",
         unit="Ganita Manjari I &middot; Sequences and Progressions", build=ch8),
]

SOLUTIONS = CHAPTERS
