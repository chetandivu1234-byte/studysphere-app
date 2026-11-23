"""Class 10 Maths (NCERT "Mathematics", code jemh1): illustrated solution cards.

Every answer here was worked out from the official NCERT chapter PDFs
(jemh101-jemh114, Reprint 2026-27, the rationalised syllabus) and cross-checked
against the textbook's own worked examples and the official Answers/Hints
appendix (jemh1an) at the back of the book. Graph-reading, construction and
"draw it yourself" items are marked as own / "look at your book" rather than
inventing a figure-only answer. Percent signs are written as the HTML entity
&#37; so the card DSL's string formatting is never disturbed.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"      # rupee sign
RAD = "&radic;"    # square-root sign
PC = "&#37;"       # percent sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Fundamental Theorem of Arithmetic", "2 to 5",
        answers((("Every composite number is a unique product of", key("prime factors")),
                 ("Prime factorisation of 140, 156, 3825", key("2&sup2;&times;5&times;7, 2&sup2;&times;3&times;13, 3&sup2;&times;5&sup2;&times;17")),
                 ("Prime factorisation of 5005 and 7429", key("5&times;7&times;11&times;13 and 17&times;19&times;23")),
                 ("HCF is the product of the", key("smallest power of each common prime")),
                 ("LCM is the product of the", key("greatest power of each prime")),
                 ("For two numbers a and b, HCF &times; LCM equals", key("a &times; b")))),
        tip("Why uniqueness matters:", "because the prime factorisation is one-of-a-kind, you can read the HCF and LCM straight off the prime powers.")))
    s.append(card(2, "LCM and HCF (Exercise 1.1)", "5 and 6",
        answers((("LCM and HCF of 26 and 91", key("182 and 13")),
                 ("LCM and HCF of 510 and 92", key("23460 and 2")),
                 ("LCM and HCF of 336 and 54", key("3024 and 6")),
                 ("LCM and HCF of 12, 15 and 21", key("420 and 3")),
                 ("LCM and HCF of 8, 9 and 25", key("1800 and 1")),
                 ("Given HCF(306, 657) = 9, their LCM", key("22338")))),
        tip("Check it:", "for just two numbers, HCF &times; LCM = their product, so 13 &times; 182 = 26 &times; 91 = 2366.")))
    s.append(card(3, "Composite numbers and ending digits", "5 and 6",
        answers((("Can 6&#8319; end in the digit 0 for any n?", key("No") + " &mdash; 6&#8319; has no factor 5, so never ends in 0"),
                 ("Why 7&times;11&times;13 + 13 is composite", key("= 13(7&times;11 + 1), a product of factors")),
                 ("Why 7&times;6&times;5&times;4&times;3&times;2&times;1 + 5 is composite", key("= 5(7&times;6&times;4&times;3&times;2&times;1 + 1)")),
                 ("Sonia 18 min, Ravi 12 min per round: meet again after", key("36 minutes") + " (LCM of 18 and 12)"))),
        tip("Spotting a composite:", "if a number has a common factor you can pull out, like 13 or 5 above, it cannot be prime.")))
    s.append(card(4, "Irrational numbers (Exercise 1.2)", "6 to 9",
        answers((("A number is irrational if it cannot be written as", key("p/q with integers p, q and q &ne; 0")),
                 ("If a prime p divides a&sup2;, then p also divides", key("a")),
                 (RAD + "2, " + RAD + "3 and " + RAD + "5 are", key("irrational") + " (proved by contradiction)"),
                 ("Is 3 + 2" + RAD + "5 rational or irrational?", key("irrational")),
                 ("A rational " + key("+") + " an irrational is always", key("irrational")),
                 ("A non-zero rational " + key("&times;") + " an irrational is always", key("irrational")))),
        tip("The contradiction idea:", "assume " + RAD + "2 = a/b in lowest terms; it forces a and b to both be even, which is impossible &mdash; so the assumption was wrong.")))
    s.append(card(5, "Proving a number irrational", "6 to 9",
        answers((("First step in 'prove " + RAD + "5 is irrational'", key("assume " + RAD + "5 = a/b with a, b coprime")),
                 ("From 5b&sup2; = a&sup2; we learn that 5 divides", key("a, then also b")),
                 ("So a and b share the factor 5, which", key("contradicts 'coprime'")),
                 ("Hence " + RAD + "5 is", key("irrational")))),
        own("Exercise 1.2 asks you to write out the full proofs for " + RAD + "5, 3 + 2" + RAD + "5, 1/" + RAD + "2, 7" + RAD + "5 and 6 + " + RAD + "2. Follow the same contradiction steps in your notebook &mdash; each proof is a short argument, not a single number.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Polynomials and their zeroes", "10 to 17",
        answers((("Degrees 1, 2, 3 polynomials are called", key("linear, quadratic, cubic")),
                 ("A real number k is a zero of p(x) when", key("p(k) = 0")),
                 ("Zero of the linear polynomial ax + b", key("&minus;b/a")),
                 ("A quadratic has at most ___ zeroes", key("2")),
                 ("A cubic has at most ___ zeroes", key("3")),
                 ("Zeroes are the x-coordinates where the graph meets the", key("x-axis")))),
        tip("Reading a graph:", "the number of times the curve y = p(x) crosses or touches the x-axis is the number of real zeroes.")))
    s.append(card(2, "Zeroes of quadratics (Exercise 2.2 Q1)", "22 and 23",
        answers((("Zeroes of x&sup2; &minus; 2x &minus; 8", key("&minus;2 and 4")),
                 ("Zeroes of 4s&sup2; &minus; 4s + 1", key("1/2 and 1/2")),
                 ("Zeroes of 6x&sup2; &minus; 3 &minus; 7x", key("&minus;1/3 and 3/2")),
                 ("Zeroes of 4u&sup2; + 8u", key("0 and &minus;2")),
                 ("Zeroes of t&sup2; &minus; 15", key(RAD + "15 and &minus;" + RAD + "15")),
                 ("Zeroes of 3x&sup2; &minus; x &minus; 4", key("&minus;1 and 4/3")))),
        tip("The relationships:", "for ax&sup2; + bx + c, the zeroes add to &minus;b/a and multiply to c/a &mdash; a quick way to check your factorising.")))
    s.append(card(3, "Building a quadratic (Exercise 2.2 Q2)", "23",
        answers((("Quadratic with zero-sum 1/4, product &minus;1", key("4x&sup2; &minus; x &minus; 4")),
                 ("Zero-sum " + RAD + "2, product 1/3", key("3x&sup2; &minus; 3" + RAD + "2 x + 1")),
                 ("Zero-sum 0, product " + RAD + "5", key("x&sup2; + " + RAD + "5")),
                 ("Zero-sum 1, product 1", key("x&sup2; &minus; x + 1")),
                 ("Zero-sum &minus;1/4, product 1/4", key("4x&sup2; + x + 1")),
                 ("Zero-sum 4, product 1", key("x&sup2; &minus; 4x + 1")))),
        tip("From sum and product:", "a quadratic with zeroes adding to S and multiplying to P is k(x&sup2; &minus; Sx + P); take k = 1, or clear fractions.")))
    s.append(card(4, "Number of zeroes from a graph (Exercise 2.1)", "18",
        answers((("Graph (i): crosses the x-axis nowhere", key("0 zeroes")),
                 ("Graph (ii): touches/crosses once", key("1 zero")),
                 ("Graph (iii)", key("3 zeroes")),
                 ("Graph (iv)", key("2 zeroes")),
                 ("Graph (v)", key("4 zeroes")),
                 ("Graph (vi)", key("3 zeroes")))),
        own("Exercise 2.1 gives you six drawn graphs (Fig. 2.10). The counts above are the official answers; to see WHY, count the points where each curve meets the x-axis in your own book.")))
    s.append(card(5, "Zeroes and coefficients (worked examples)", "19 to 22",
        answers((("Zeroes of x&sup2; + 7x + 10", key("&minus;2 and &minus;5")),
                 ("Their sum &minus;7 and product 10 match", key("&minus;b/a and c/a")),
                 ("Zeroes of x&sup2; &minus; 3", key(RAD + "3 and &minus;" + RAD + "3")),
                 ("A quadratic with zero-sum &minus;3 and product 2", key("x&sup2; + 3x + 2")),
                 ("Verify 3, &minus;1, &minus;1/3 are zeroes of 3x&sup3; &minus; 5x&sup2; &minus; 11x &minus; 3", key("each gives p = 0")))),
        tip("For a cubic ax&sup3;+bx&sup2;+cx+d:", "the three zeroes add to &minus;b/a, multiply to &minus;d/a, and their pair-products add to c/a.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Lines and how they meet (Exercise 3.1)", "24 to 29",
        answers((("Intersecting lines: a1/a2 &ne; b1/b2 &rarr;", key("one unique solution")),
                 ("Coincident lines: a1/a2 = b1/b2 = c1/c2 &rarr;", key("infinitely many solutions")),
                 ("Parallel lines: a1/a2 = b1/b2 &ne; c1/c2 &rarr;", key("no solution")),
                 ("10 students, girls 4 more than boys", key("7 girls and 3 boys")),
                 ("5 pencils + 7 pens = " + R + "50; 7 pencils + 5 pens = " + R + "46", key("pencil " + R + "3, pen " + R + "5")),
                 ("Garden: length 4 m more than width, half-perimeter 36 m", key("20 m by 16 m")))),
        tip("Consistent or not:", "a pair of lines is consistent if it has at least one solution (intersecting or coincident) and inconsistent only when the lines are parallel.")))
    s.append(card(2, "Substitution method (Exercise 3.2)", "30 to 34",
        answers((("x + y = 14, x &minus; y = 4", key("x = 9, y = 5")),
                 ("s &minus; t = 3, s/3 + t/2 = 6", key("s = 9, t = 6")),
                 ("0.2x + 0.3y = 1.3, 0.4x + 0.5y = 2.3", key("x = 2, y = 3")),
                 ("Difference 26, one number thrice the other", key("39 and 13")),
                 ("Larger of two supplementary angles exceeds smaller by 18&deg;", key("99&deg; and 81&deg;")),
                 ("7 bats + 6 balls = " + R + "3800; 3 bats + 5 balls = " + R + "1750", key("bat " + R + "500, ball " + R + "50")))),
        tip("The substitution step:", "make one variable the subject in one equation, then put that expression into the other equation to get a single-variable equation.")))
    s.append(card(3, "Substitution word problems", "33 and 34",
        answers((("Taxi: 10 km = " + R + "105, 15 km = " + R + "155; fixed and per-km", key("fixed " + R + "5, " + R + "10/km")),
                 ("Fare for 25 km by that rule", key(R + "255")),
                 ("Fraction &rarr; 9/11 if +2 to both parts, &rarr; 5/6 if +3", key("7/9")),
                 ("Jacob in 5 yrs thrice son; 5 yrs ago seven times", key("40 and 10 years")),
                 ("Solve 2x + 3y = 11, 2x &minus; 4y = &minus;24; then m in y = mx + 3", key("x = &minus;2, y = 5; m = &minus;1")))),
        tip("Naming the unknowns:", "give each unknown a letter, turn every sentence into an equation, then solve the pair &mdash; always check the answer back in the words.")))
    s.append(card(4, "Elimination method (Exercise 3.3)", "34 to 37",
        answers((("x + y = 5, 2x &minus; 3y = 4", key("x = 19/5, y = 6/5")),
                 ("3x + 4y = 10, 2x &minus; 2y = 2", key("x = 2, y = 1")),
                 ("3x &minus; 5y &minus; 4 = 0, 9x = 2y + 7", key("x = 9/13, y = &minus;5/13")),
                 ("Five years ago Nuri thrice Sonu; ten years later twice", key("Nuri 50, Sonu 20")),
                 (R + "2000 in " + R + "50 and " + R + "100 notes, 25 notes total", key("ten " + R + "50 and fifteen " + R + "100")),
                 ("Library: " + R + "27 for 7 days, " + R + "21 for 5 days", key("fixed " + R + "15, " + R + "3 per extra day")))),
        tip("Eliminating a variable:", "scale the two equations so one variable has equal coefficients, then add or subtract to cancel it.")))
    s.append(card(5, "Graphs and special cases", "27 to 37",
        answers((("Rails x + 2y &minus; 4 = 0 and 2x + 4y &minus; 12 = 0", key("parallel &mdash; never cross")),
                 ("2x + 3y = 8, 4x + 6y = 7 by elimination", key("no solution (0 = 9)")),
                 ("Two-digit number, reverse sum 66, digits differ by 2", key("42 and 24")),
                 ("Triangle from x &minus; y + 1 = 0, 3x + 2y &minus; 12 = 0 and x-axis", key("(&minus;1,0), (4,0), (2,3)")))),
        own("Exercise 3.1 Q6 asks you to write YOUR OWN second equation for intersecting, parallel and coincident lines with 2x + 3y &minus; 8 = 0 &mdash; any correct choice (for example 3x &minus; 2y &minus; 1 = 0 for intersecting) works, so do these on paper.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Is it a quadratic equation? (Exercise 4.1 Q1)", "38 to 41",
        answers((("(x + 1)&sup2; = 2(x &minus; 3)", key("Yes")),
                 ("x&sup2; &minus; 2x = (&minus;2)(3 &minus; x)", key("Yes")),
                 ("(x &minus; 2)(x + 1) = (x &minus; 1)(x + 3)", key("No")),
                 ("(x &minus; 3)(2x + 1) = x(x + 5)", key("Yes")),
                 ("x&sup2; + 3x + 1 = (x &minus; 2)&sup2;", key("No")),
                 ("(x + 2)&sup3; = 2x(x&sup2; &minus; 1)", key("No") + "; x&sup3;-4x&sup2;-x+1=(x-2)&sup3; is " + key("Yes")))),
        tip("Standard form:", "expand and simplify first; it is quadratic only if, after tidying, the highest power is exactly x&sup2; (so ax&sup2; + bx + c = 0).")))
    s.append(card(2, "Forming quadratics (Exercise 4.1 Q2)", "41 and 42",
        answers((("Plot area 528 m&sup2;, length one more than twice breadth", key("2x&sup2; + x &minus; 528 = 0")),
                 ("Product of two consecutive positive integers is 306", key("x&sup2; + x &minus; 306 = 0")),
                 ("Rohan's mother 26 yrs older; product of ages in 3 yrs is 360", key("x&sup2; + 32x &minus; 273 = 0")),
                 ("Train 480 km; 8 km/h slower takes 3 h more", key("u&sup2; &minus; 8u &minus; 1280 = 0")))),
        tip("Setting it up:", "name the unknown, write each quantity in terms of it, then turn the one given condition (an area, a product, a time) into the equation.")))
    s.append(card(3, "Roots by factorisation (Exercise 4.2)", "42 to 44",
        answers((("x&sup2; &minus; 3x &minus; 10 = 0", key("&minus;2 and 5")),
                 ("2x&sup2; + x &minus; 6 = 0", key("&minus;2 and 3/2")),
                 (RAD + "2 x&sup2; + 7x + 5" + RAD + "2 = 0", key("&minus;" + RAD + "2 and &minus;5/" + RAD + "2")),
                 ("2x&sup2; &minus; x + 1/8 = 0", key("1/4 and 1/4")),
                 ("100x&sup2; &minus; 20x + 1 = 0", key("1/10 and 1/10")),
                 ("Two numbers, sum 27 and product 182", key("13 and 14")))),
        tip("Factorising:", "split the middle term into two parts that add to b and multiply to a&times;c, then group &mdash; each bracket set to 0 gives a root.")))
    s.append(card(4, "Factorisation word problems", "42 to 44",
        answers((("Two consecutive positive integers, squares add to 365", key("13 and 14")),
                 ("Right triangle: altitude 7 cm less than base, hypotenuse 13", key("5 cm and 12 cm")),
                 ("Articles: cost each is 3 more than twice the number, total " + R + "90", key("6 articles at " + R + "15 each")),
                 ("Prayer hall area 300 m&sup2;, length 2x + 1, breadth x", key("12 m by 25 m")))),
        tip("Reject the impossible root:", "a quadratic gives two roots, but a length, age or count cannot be negative, so keep only the sensible one.")))
    s.append(card(5, "Nature of roots (Exercise 4.3)", "44 to 47",
        answers((("Discriminant of 2x&sup2; &minus; 3x + 5", key("&minus;31 &lt; 0, no real roots")),
                 ("3x&sup2; &minus; 4" + RAD + "3 x + 4 = 0", key("equal roots 2/" + RAD + "3, 2/" + RAD + "3")),
                 ("2x&sup2; &minus; 6x + 3 = 0", key("distinct roots (3 &plusmn; " + RAD + "3)/2")),
                 ("k for equal roots of 2x&sup2; + kx + 3 = 0", key("k = &plusmn;2" + RAD + "6")),
                 ("k for equal roots of kx(x &minus; 2) + 6 = 0", key("k = 6")),
                 ("Rectangular park, perimeter 80 m, area 400 m&sup2;", key("yes &mdash; 20 m by 20 m")))),
        tip("The discriminant b&sup2; &minus; 4ac:", "positive gives two real roots, zero gives one repeated root, negative means no real roots &mdash; so it tells you if a design is possible.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Spotting an AP (Exercise 5.1)", "49 to 56",
        answers((("An AP adds a fixed number, the", key("common difference d")),
                 ("Taxi " + R + "15 first km then " + R + "8 each km: is it an AP?", key("Yes, d = 8")),
                 ("Air left after a pump removes 1/4 each time: AP?", key("No") + " &mdash; it multiplies, not adds"),
                 ("Well-digging " + R + "150 first m, rising " + R + "50 each m: AP?", key("Yes, d = 50")),
                 ("First four terms when a = 10, d = 10", key("10, 20, 30, 40")),
                 ("First term and d of 3, 1, &minus;1, &minus;3, ...", key("a = 3, d = &minus;2")))),
        tip("The test:", "subtract each term from the next; if that difference is always the same number, the list is an AP.")))
    s.append(card(2, "The nth term a + (n&minus;1)d (Exercise 5.2)", "60 to 62",
        answers((("10th term of 2, 7, 12, ...", key("47")),
                 ("Which term of 3, 8, 13, 18, ... is 78?", key("16th term")),
                 ("Terms in 7, 13, 19, ..., 205", key("34 terms")),
                 ("a31 if a11 = 38 and a16 = 73", key("178") + " (a = &minus;32, d = 7)"),
                 ("a29 of a 50-term AP, a3 = 12, last = 106", key("64")),
                 ("How many three-digit numbers are divisible by 7?", key("128")))),
        tip("Finding any term:", "an = a + (n &minus; 1)d uses the first term and common difference &mdash; set an to a target value to find its position n.")))
    s.append(card(3, "More nth-term problems", "62",
        answers((("Which term of 3, 15, 27, 39, ... is 132 more than the 54th?", key("65th term")),
                 ("Multiples of 4 between 10 and 250", key("60 of them")),
                 ("n where 63, 65, 67, ... equals 3, 10, 17, ...", key("n = 13")),
                 ("AP whose 3rd term is 16 and 7th exceeds 5th by 12", key("4, 10, 16, 22, ...")),
                 ("20th term from the last of 3, 8, 13, ..., 253", key("158")),
                 ("Is &minus;150 a term of 11, 8, 5, 2, ...?", key("No")))),
        tip("From the last term:", "to count from the end, either reverse the AP (so d flips sign) or find the total number of terms first.")))
    s.append(card(4, "Sum of n terms (Exercise 5.3)", "63 to 69",
        answers((("Sum of 2, 7, 12, ... to 10 terms", key("245")),
                 ("Sum of &minus;37, &minus;33, &minus;29, ... to 12 terms", key("&minus;180")),
                 ("Sum of first 40 positive integers divisible by 6", key("4920")),
                 ("Sum of first 15 multiples of 8", key("960")),
                 ("Sum of odd numbers between 0 and 50", key("625")),
                 ("Terms of 9, 17, 25, ... giving sum 636", key("12 terms")))),
        tip("Gauss's trick:", "S = n/2 &times; (first term + last term) &mdash; pairing the ends makes every pair add to the same total.")))
    s.append(card(5, "AP in real life", "67 to 69",
        answers((("Penalty " + R + "200, 250, 300, ... for 30 days of delay", key(R + "27750")),
                 ("Seven prizes, each " + R + "20 less, total " + R + "700", key(R + "160, 140, 120, 100, 80, 60, 40")),
                 ("Trees by 3 sections of Classes I-XII (1+2+...+12 each)", key("234 trees")),
                 ("200 logs: 20 in the bottom row, one fewer each row up", key("16 rows, 5 logs on top")),
                 ("Subba Rao " + R + "5000 rising " + R + "200/yr reaches " + R + "7000", key("in the 11th year, 2005")))),
        tip("Why 16 rows, not 25:", "the sum equation gives n = 16 or 25, but the 25th row would need &minus;4 logs, which is impossible, so 16 is the answer.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Similar figures and triangles", "73 to 79",
        answers((("All circles are", key("similar")),
                 ("All squares are", key("similar")),
                 ("All ___ triangles are similar", key("equilateral")),
                 ("Two polygons are similar if angles are equal AND sides are", key("proportional")),
                 ("Congruent figures are always", key("similar") + " (but not the reverse)"),
                 ("The equal ratio of matching sides is the", key("scale factor")))),
        tip("Same shape, any size:", "similar figures look identical except for a uniform zoom &mdash; every length scales by the same factor and every angle stays the same.")))
    s.append(card(2, "Basic Proportionality (Thales) Theorem", "80 to 85",
        answers((("A line parallel to one side of a triangle divides the other two sides", key("in the same ratio")),
                 ("Converse: a line dividing two sides in the same ratio is", key("parallel to the third side")),
                 ("In " + "Fig. 6.17: with DE || BC, find EC", key("2 cm") + " (from the given lengths)"),
                 ("and find AD", key("2.4 cm")),
                 ("PE=3.9, EQ=3, PF=3.6, FR=2.4: is EF || QR?", key("No")),
                 ("PE=4, QE=4.5, PF=8, RF=9: is EF || QR?", key("Yes")))),
        tip("The BPT ratio:", "if DE || BC then AD/DB = AE/EC &mdash; equal ratios on the two sides is exactly what parallelism forces.")))
    s.append(card(3, "Similarity criteria (AAA, SSS, SAS)", "85 to 94",
        answers((("Two angles of one triangle equal two of another", key("AA similarity")),
                 ("All three pairs of sides in the same ratio", key("SSS similarity")),
                 ("One equal angle with the two including sides proportional", key("SAS similarity")),
                 ("In Fig. 6.35: ODC~OBA, BOC=125&deg;, CDO=70&deg;; DOC, DCO, OAB", key("55&deg;, 55&deg;, 55&deg;")),
                 ("Pole 6 m casts 4 m shadow; tower casts 28 m: tower height", key("42 m")),
                 ("In similar triangles, matching medians are in the", key("same ratio as the sides")))),
        tip("Why shadows work:", "the sun's rays make equal angles, so the pole-and-shadow triangle is similar to the tower-and-shadow triangle &mdash; heights share the shadow ratio.")))
    s.append(card(4, "Finding sides and angles", "91 to 94",
        answers((("Fig. 6.30: AB/RQ = BC/QP = CA/PR = 1/2, so triangles are", key("similar (SSS), &ang;P = 40&deg;")),
                 ("D on BC with &ang;ADC = &ang;BAC gives", key("CA&sup2; = CB &middot; CD")),
                 ("If &#916;ABC ~ &#916;PQR, then AB/PQ = AD/PM for medians", key("True")),
                 ("Two similar triangles have equal", key("corresponding angles")))),
        tip("Name vertices in order:", "write &#916;ABC ~ &#916;PQR so A&harr;P, B&harr;Q, C&harr;R &mdash; then matching sides and angles line up automatically.")))
    s.append(card(5, "Proof-and-figure exercises", "84 to 97",
        own("Most of Exercise 6.2 and 6.3 ask you to PROVE a statement (for example AO/BO = CO/DO for a trapezium's diagonals, or that altitudes make similar triangles) or depend on a drawn figure you must measure. Work these in your notebook with the BPT and the AA / SSS / SAS criteria &mdash; they have a reasoned proof, not a single number answer.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Distance formula (Exercise 7.1)", "99 to 106",
        answers((("Distance between (x1,y1) and (x2,y2)", key(RAD + "[(x2&minus;x1)&sup2; + (y2&minus;y1)&sup2;]")),
                 ("Distance between (2,3) and (4,1)", key("2" + RAD + "2")),
                 ("Distance between (&minus;5,7) and (&minus;1,3)", key("4" + RAD + "2")),
                 ("Distance between (a,b) and (&minus;a,&minus;b)", key("2" + RAD + "(a&sup2;+b&sup2;)")),
                 ("Distance between (0,0) and (36,15)", key("39 units")),
                 ("Distance of a point (x,y) from the origin", key(RAD + "(x&sup2; + y&sup2;)")))),
        tip("It is just Pythagoras:", "the horizontal gap and vertical gap are the two legs of a right triangle; the distance is its hypotenuse.")))
    s.append(card(2, "Using the distance formula", "102 to 106",
        answers((("Are (1,5), (2,3), (&minus;2,&minus;11) collinear?", key("No")),
                 ("Are (5,&minus;2), (6,4), (7,&minus;2) an isosceles triangle?", key("Yes")),
                 ("Point on the x-axis equidistant from (2,&minus;5) and (&minus;2,9)", key("(&minus;7, 0)")),
                 ("y so that distance from (2,&minus;3) to (10,y) is 10", key("y = 3 or &minus;9")),
                 ("x if Q(0,1) is equidistant from P(5,&minus;3) and R(x,6)", key("x = &plusmn;3")),
                 ("Relation if (x,y) is equidistant from (3,6) and (&minus;3,4)", key("3x + y &minus; 5 = 0")))),
        tip("Checking a shape:", "equal sides make it isosceles; equal sides AND equal diagonals make it a square &mdash; just compare the distances.")))
    s.append(card(3, "Section formula (Exercise 7.2)", "106 to 110",
        answers((("Point dividing A(x1,y1), B(x2,y2) in ratio m1:m2", key("((m1x2+m2x1)/(m1+m2), (m1y2+m2y1)/(m1+m2))")),
                 ("Point dividing (&minus;1,7) and (4,&minus;3) in 2:3", key("(1, 3)")),
                 ("Trisection points of (4,&minus;1) and (&minus;2,&minus;3)", key("(2, &minus;5/3) and (0, &minus;7/3)")),
                 ("Ratio in which (&minus;1,6) divides (&minus;3,10) and (6,&minus;8)", key("2 : 7")),
                 ("Ratio the x-axis divides A(1,&minus;5), B(&minus;4,5)", key("1 : 1; point (&minus;3/2, 0)")),
                 ("Midpoint of A(x1,y1) and B(x2,y2)", key("((x1+x2)/2, (y1+y2)/2)")))),
        tip("The weights:", "to divide AB in ratio m1:m2, the far point's coordinates get the bigger weight &mdash; the midpoint is simply the 1:1 case, an average.")))
    s.append(card(4, "Section-formula applications", "108 to 110",
        answers((("(1,2), (4,y), (x,6), (3,5) form a parallelogram: x and y", key("x = 6, y = 3")),
                 ("A if AB is a diameter, centre (2,&minus;3), B(1,4)", key("(3, &minus;10)")),
                 ("P on AB with AP = 3/7 AB, A(&minus;2,&minus;2), B(2,&minus;4)", key("(2/7, &minus;20/7)")),
                 ("Area of rhombus with vertices (3,0),(4,5),(&minus;1,4),(&minus;2,&minus;1)", key("24 sq units")))),
        tip("Parallelogram trick:", "its diagonals bisect each other, so the midpoint of one diagonal equals the midpoint of the other &mdash; that gives the missing vertex.")))
    s.append(card(5, "Sports-day grid (Exercise 7.2 Q3)", "109",
        answers((("Niharika's green flag: 1/4 of AD (100 m) on line 2", key("(2, 25)")),
                 ("Preet's red flag: 1/5 of AD on line 8", key("(8, 20)")),
                 ("Distance between the two flags", key(RAD + "61 m")),
                 ("Where Rashmi posts the blue flag (midpoint)", key("(5, 22.5)")))),
        tip("Reading the grid:", "each line number is the x-coordinate and the distance up AD is the y-coordinate; then the distance and midpoint formulas finish the job.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "The six trigonometric ratios", "113 to 121",
        answers((("sin A =", key("opposite / hypotenuse")),
                 ("cos A =", key("adjacent / hypotenuse")),
                 ("tan A =", key("opposite / adjacent = sin A / cos A")),
                 ("cosec A, sec A, cot A are the reciprocals of", key("sin A, cos A, tan A")),
                 ("In " + "a right triangle, sin A and cos A are each at most", key("1")),
                 ("The ratios depend only on the angle, not the triangle's", key("size")))),
        tip("SOH-CAH-TOA:", "Sine = Opp/Hyp, Cosine = Adj/Hyp, Tangent = Opp/Adj &mdash; a quick way to remember which sides make each ratio.")))
    s.append(card(2, "Finding ratios from one ratio (Exercise 8.1)", "118 to 121",
        answers((("AB=24, BC=7 (right-angled at B): sin A, cos A", key("7/25 and 24/25")),
                 ("sin C and cos C in that triangle", key("24/25 and 7/25")),
                 ("If sin A = 3/4, then cos A and tan A", key(RAD + "7/4 and 3/" + RAD + "7")),
                 ("If 15 cot A = 8, then sin A and sec A", key("15/17 and 17/8")),
                 ("PR + QR = 25 cm, PQ = 5 cm: sin P, cos P, tan P", key("12/13, 5/13, 12/5")),
                 ("If cos A = cos B for acute angles, then", key("A = B")))),
        tip("Build the triangle:", "from one ratio you know two sides; Pythagoras gives the third, and then every other ratio is just a fraction of those sides.")))
    s.append(card(3, "Specific angles (Exercise 8.2)", "122 to 127",
        answers((("sin 30&deg;, sin 45&deg;, sin 60&deg;", key("1/2, 1/" + RAD + "2, " + RAD + "3/2")),
                 ("cos 0&deg;, cos 45&deg;, cos 90&deg;", key("1, 1/" + RAD + "2, 0")),
                 ("tan 45&deg; and tan 60&deg;", key("1 and " + RAD + "3")),
                 ("sin 60&deg; cos 30&deg; + sin 30&deg; cos 60&deg;", key("1")),
                 ("2 tan&sup2;45&deg; + cos&sup2;30&deg; &minus; sin&sup2;60&deg;", key("2")),
                 ("A and B if tan(A+B) = " + RAD + "3, tan(A&minus;B) = 1/" + RAD + "3", key("A = 45&deg;, B = 15&deg;")))),
        tip("Learn the table:", "the 0, 30, 45, 60, 90 values of sin and cos are the backbone of this chapter &mdash; cos just reads the sin row backwards.")))
    s.append(card(4, "Trigonometric identities (Exercise 8.3)", "128 to 132",
        answers((("The first identity", key("sin&sup2;A + cos&sup2;A = 1")),
                 ("Dividing it by cos&sup2;A gives", key("1 + tan&sup2;A = sec&sup2;A")),
                 ("Dividing it by sin&sup2;A gives", key("1 + cot&sup2;A = cosec&sup2;A")),
                 ("9 sec&sup2;A &minus; 9 tan&sup2;A", key("9")),
                 ("(sec A + tan A)(1 &minus; sin A)", key("cos A")),
                 ("(1 + tan&sup2;A)/(1 + cot&sup2;A)", key("tan&sup2;A")))),
        tip("One identity, three forms:", "all three come from Pythagoras in the triangle; pick the one whose terms (sec/tan, or cosec/cot) match the expression you are simplifying.")))
    s.append(card(5, "Proving identities", "128 to 132",
        answers((("Best first move in a proof", key("write everything in sin and cos")),
                 ("Prove sec A(1 &minus; sin A)(sec A + tan A)", key("= 1")),
                 ("(sin A + cosec A)&sup2; + (cos A + sec A)&sup2;", key("7 + tan&sup2;A + cot&sup2;A")),
                 ("(cosec A &minus; sin A)(sec A &minus; cos A)", key("1/(tan A + cot A)")))),
        own("Exercise 8.3 Q4 is a long list of identities to PROVE (parts i to x). Work each in your notebook: convert to sin and cos, simplify both sides, and show they meet &mdash; the 'answer' is the completed proof, not a number.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Lines of sight, elevation and depression", "133 to 135",
        answers((("The line from the eye to the object is the", key("line of sight")),
                 ("Angle above the horizontal (looking up) is the", key("angle of elevation")),
                 ("Angle below the horizontal (looking down) is the", key("angle of depression")),
                 ("Angle of elevation from the ground and depression from above are", key("equal (alternate angles)")),
                 ("To find a height we use the ratio linking it to a known", key("horizontal distance (tan)")))),
        tip("Draw it first:", "sketch the right triangle, mark the known distance and angle, then choose the ratio (usually tan) that connects them to the unknown height.")))
    s.append(card(2, "Heights with one triangle (Exercise 9.1)", "141 to 143",
        answers((("Rope 20 m to a pole at 30&deg; to the ground: pole height", key("10 m")),
                 ("Tree snaps, top touches 8 m away at 30&deg;: tree height", key("8" + RAD + "3 m")),
                 ("Tower 30 m away, elevation 30&deg;: height", key("10" + RAD + "3 m")),
                 ("Kite at 60 m, string at 60&deg;: string length", key("40" + RAD + "3 m")),
                 ("Slides: 1.5 m high at 30&deg; and 3 m high at 60&deg;: lengths", key("3 m and 2" + RAD + "3 m")),
                 ("Circus rope at 30&deg;, the pole top is at height", key("half the rope")))),
        tip("Pick the right ratio:", "use sin when the hypotenuse (a rope or slide) is involved, tan when only the height and the ground distance matter.")))
    s.append(card(3, "Two-triangle problems", "141 to 143",
        answers((("1.5 m boy, 30 m building, elevation 30&deg; to 60&deg;: walk", key("19" + RAD + "3 m")),
                 ("Transmission tower on a 20 m building, 45&deg; and 60&deg;", key("20(" + RAD + "3 &minus; 1) m")),
                 ("Statue 1.6 m on a pedestal, 60&deg; and 45&deg;: pedestal", key("0.8(" + RAD + "3 + 1) m")),
                 ("Building from a tower: tower 50 m, 30&deg; and 60&deg;", key("50/3 m &asymp; 16.67 m")),
                 ("Two poles across an 80 m road, 60&deg; and 30&deg;", key("20" + RAD + "3 m; 20 m and 60 m")),
                 ("Cable tower from a 7 m building, 60&deg; up, 45&deg; down", key("7(" + RAD + "3 + 1) m")))),
        tip("Two unknowns, two triangles:", "each angle gives one equation; subtract or substitute to remove the shared distance and solve for the height.")))
    s.append(card(4, "Shadows, ships and moving objects", "138 to 143",
        answers((("Shadow 40 m longer at 30&deg; than at 60&deg;: tower height", key("20" + RAD + "3 m")),
                 ("Lighthouse 75 m, ships at 30&deg; and 45&deg;: distance apart", key("75(" + RAD + "3 &minus; 1) m")),
                 ("Bridge 3 m high, banks at 30&deg; and 45&deg;: river width", key("3(" + RAD + "3 + 1) m")),
                 ("1.2 m girl, balloon at 88.2 m, 60&deg; then 30&deg;: distance travelled", key("58" + RAD + "3 m")),
                 ("TV tower, 60&deg; then 30&deg; 20 m back: height and canal width", key("10" + RAD + "3 m and 10 m")))),
        tip("Longer shadow, lower sun:", "a smaller angle of elevation always makes a longer shadow &mdash; the two shadow lengths give two equations for the one height.")))
    s.append(card(5, "A timing problem (Exercise 9.1 Q15)", "142 and 143",
        answers((("Car seen at depression 30&deg;, then 60&deg; six seconds later", key("uniform speed")),
                 ("Distance ratio from tower at 30&deg; vs 60&deg;", key(RAD + "3 : 1")),
                 ("Six seconds cover the gap between the two points, so time left", key("3 seconds")))),
        tip("Same speed throughout:", "equal speed means time is proportional to distance; the 6-second stretch is twice the remaining stretch, so 3 seconds are left.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Tangents to a circle (Exercise 10.1)", "144 to 147",
        answers((("How many tangents can a circle have?", key("infinitely many")),
                 ("A tangent meets a circle in ___ point(s)", key("one")),
                 ("A line cutting a circle in two points is a", key("secant")),
                 ("A circle has at most ___ parallel tangents", key("two")),
                 ("The shared point of a tangent and circle is the", key("point of contact")),
                 ("Tangent PQ, radius 5, OQ = 12 through centre: PQ", key("119^(1/2) cm")))),
        tip("The key fact:", "a tangent is perpendicular to the radius at the point of contact, so OP, the radius, and the tangent make a right angle every time.")))
    s.append(card(2, "Tangent is perpendicular to the radius", "146 and 147",
        answers((("The tangent at any point is perpendicular to the", key("radius through that point")),
                 ("So at any point of a circle there is exactly", key("one tangent")),
                 ("The radius line at the point of contact is also called the", key("normal")),
                 ("For point Q outside, the shortest distance O to the tangent line is", key("OP, the radius")))),
        tip("Why right angle:", "OP is the shortest segment from the centre to the tangent line, and the shortest segment to a line is always perpendicular to it.")))
    s.append(card(3, "Two tangents from a point (Exercise 10.2)", "148 to 152",
        answers((("Tangent 24 cm long, point 25 cm from centre: radius", key("7 cm")),
                 ("TP and TQ with &ang;POQ = 110&deg;: &ang;PTQ", key("70&deg;")),
                 ("PA, PB inclined at 80&deg;: &ang;POA", key("50&deg;")),
                 ("Tangent 4 cm from a point 5 cm from the centre: radius", key("3 cm")),
                 ("Two concentric circles r = 5 and 3: chord of bigger touching smaller", key("8 cm")),
                 ("The two tangents from an external point are", key("equal in length")))),
        tip("Equal tangents:", "the two tangents from one outside point are equal, and the centre lies on the bisector of the angle between them &mdash; a right-angle-and-radius picture every time.")))
    s.append(card(4, "A circumscribed triangle (Exercise 10.2 Q12)", "152",
        answers((("Circle r = 4 cm inside &#916;ABC; BD = 8, DC = 6: find AB and AC", key("AB = 15 cm, AC = 13 cm")),
                 ("Tangent lengths from B are equal, so BF =", key("BD = 8 cm")),
                 ("Tangent lengths from C are equal, so CE =", key("DC = 6 cm")),
                 ("Letting AF = AE = x, the area gives", key("x = 7, so AB = 15, AC = 13")))),
        tip("Label equal tangents:", "from each vertex the two tangent segments are equal; name them and the perimeter/area equation solves the triangle.")))
    s.append(card(5, "Proof exercises", "148 to 153",
        own("Exercise 10.2 Q4, 5, 8, 9, 10, 11, 13 ask you to PROVE statements (for example AB + CD = AD + BC for a circle inside a quadrilateral, or that a parallelogram around a circle is a rhombus). Use 'two tangents from a point are equal' and 'radius &perp; tangent', and write out each proof in your notebook &mdash; there is no single number answer.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Sectors and segments (Exercise 11.1)", "154 to 159",
        answers((("Area of a sector of angle &theta; and radius r", key("(&theta;/360) &times; &pi;r&sup2;")),
                 ("Length of its arc", key("(&theta;/360) &times; 2&pi;r")),
                 ("Area of a sector, r = 6 cm, angle 60&deg;", key("132/7 cm&sup2; &asymp; 18.86")),
                 ("Area of a quadrant whose circumference is 22 cm", key("77/8 cm&sup2; &asymp; 9.63")),
                 ("Area a 14 cm minute hand sweeps in 5 minutes (30&deg;)", key("154/3 cm&sup2; &asymp; 51.33")),
                 ("Area of a segment = sector area minus", key("the triangle's area")))),
        tip("A slice of the circle:", "a sector is the fraction (angle/360) of the whole disc, so its area and arc are just that fraction of &pi;r&sup2; and 2&pi;r.")))
    s.append(card(2, "Segments and chords", "158 and 159",
        answers((("r = 10 cm, chord subtends 90&deg;: minor segment (&pi; = 3.14)", key("28.5 cm&sup2;")),
                 ("and the major sector area", key("235.5 cm&sup2;")),
                 ("r = 21 cm, arc at 60&deg;: arc length and sector area", key("22 cm and 231 cm&sup2;")),
                 ("Its minor segment area", key("231 &minus; (441" + RAD + "3)/4 cm&sup2; &asymp; 40.05")),
                 ("r = 15 cm, chord at 60&deg;: minor and major segments", key("20.4375 and 686.0625 cm&sup2;")),
                 ("r = 12 cm, chord at 120&deg;: segment area", key("88.44 cm&sup2;")))),
        tip("Cutting the triangle away:", "the segment is the sector with its triangle removed; for a 60&deg; sector that triangle is equilateral, so its area is (" + RAD + "3/4)r&sup2;.")))
    s.append(card(3, "Grazing, wires and wipers", "158 and 159",
        answers((("Horse tied at a corner with a 5 m rope (quarter circle)", key("19.625 m&sup2;")),
                 ("Extra grazing if the rope is 10 m instead of 5 m", key("58.875 m&sup2;")),
                 ("Brooch: wire for a 35 mm circle with 5 diameters", key("285 mm")),
                 ("Area of each of its 10 equal sectors", key("385/4 mm&sup2; &asymp; 96.25")),
                 ("Two wipers, 25 cm blades, 115&deg; each", key("158125/126 cm&sup2; &asymp; 1254.96")),
                 ("Lighthouse light over an 80&deg; sector to 16.5 km", key("189.97 km&sup2;")))),
        tip("A corner rope:", "tied at the corner of a field the animal grazes a quarter-circle (90&deg;), so the area is a quarter of &pi;r&sup2;.")))
    s.append(card(4, "Area between regions", "159",
        answers((("Round table cover r = 28 cm, six equal designs: cost at " + R + "0.35/cm&sup2;", key(R + "162.68")),
                 ("Umbrella, 8 ribs, flat circle r = 45 cm: area between two ribs", key("22275/28 cm&sup2;")),
                 ("Area of a sector of angle p&deg; and radius R", key("(p/720) &times; 2&pi;R&sup2;")))),
        tip("Designs on a cover:", "each design sits in a segment; the six-design area is six times (sector minus triangle), then multiply by the rate for the cost.")))
    s.append(card(5, "Figure-based area problems", "154 to 159",
        own("Several Exercise 11.1 problems rest on a drawn figure you must read carefully (the brooch Fig. 11.9, the designs Fig. 11.11). The numbers above are the official answers; redraw the figure in your book to see how each sector, segment or triangle is built up before combining the areas.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Surface area of combined solids (Exercise 12.1)", "161 to 167",
        answers((("Surface area of a combination = sum of the", key("exposed curved surfaces")),
                 ("Two cubes of volume 64 cm&sup3; joined end to end", key("160 cm&sup2;")),
                 ("Hollow hemisphere + cylinder, diam 14 cm, height 13: inner area", key("572 cm&sup2;")),
                 ("Cone on a hemisphere, r = 3.5 cm, total height 15.5 cm", key("214.5 cm&sup2;")),
                 ("Cube side 7 cm topped by the largest hemisphere", key("332.5 cm&sup2;; diameter 7 cm")),
                 ("Capsule: cylinder + 2 hemispheres, length 14 mm, diam 5 mm", key("220 mm&sup2;")))),
        tip("Join hides faces:", "where two solids meet, those faces vanish, so add only the surfaces still showing &mdash; not the full surface areas of the separate pieces.")))
    s.append(card(2, "More surface-area problems", "166 and 167",
        answers((("Tent: cylinder (h 2.1 m, diam 4 m) + cone (slant 2.8 m): canvas", key("44 m&sup2;")),
                 ("Cost of that canvas at " + R + "500 per m&sup2;", key(R + "22000")),
                 ("Cylinder with a cone hollowed out, h 2.4 cm, diam 1.4 cm", key("18 cm&sup2;")),
                 ("Cylinder (h 10 cm, r 3.5 cm) with a hemisphere scooped from each end", key("374 cm&sup2;")),
                 ("Cube with a hemispherical dent, diameter l = edge", key("surface = cube + curved hemisphere &minus; flat circle")))),
        tip("Scooping out:", "a hollow adds the inner curved surface but removes the flat circle it replaces &mdash; so you subtract one circle and add the hemisphere's curve.")))
    s.append(card(3, "Volume of combined solids (Exercise 12.2)", "167 to 170",
        answers((("Volume of a combination = ___ of the parts' volumes", key("the sum")),
                 ("Cone on a hemisphere, both r = 1 cm, cone height = r", key("&pi; cm&sup3;")),
                 ("Cylinder with a cone at each end, diam 3 cm, length 12 cm", key("66 cm&sup3;")),
                 ("Lead shots r 0.5 cm so 1/4 of a cone (h 8, r 5) overflows", key("100 shots")),
                 ("Iron pole: two cylinders, mass at 8 g/cm&sup3;", key("892.26 kg")),
                 ("Cone (h 120, r 60) on a hemisphere in a cylinder: water left", key("1.131 m&sup3;")))),
        tip("Volumes just add:", "unlike surface area, no volume is lost when solids join, so the total is simply the sum of each piece's volume.")))
    s.append(card(4, "Gulab jamun and syrup", "169",
        answers((("Gulab jamun: cylinder with two hemispherical ends, length 5 cm, diam 2.8 cm", key("volume &asymp; 25.05 cm&sup3;")),
                 ("Syrup is about 30&#37; of the volume, so per piece", key("&asymp; 7.5 cm&sup3;")),
                 ("Syrup in 45 such gulab jamuns", key("&asymp; 338 cm&sup3;")),
                 ("Pen stand: cuboid 15&times;10&times;3.5 with 4 conical holes", key("523.53 cm&sup3; of wood")))),
        tip("Remove the hollows:", "for a solid with holes, find the full volume and subtract the cones or hemispheres cut out &mdash; here the four pen-holes are taken off the cuboid.")))
    s.append(card(5, "Check-the-claim problems", "167 to 170",
        answers((("Child says a glass-vessel holds 345 cm&sup3;: is she correct?", key("No &mdash; it is 346.51 cm&sup3;")),
                 ("Juice glass with a raised hemispherical base, h 10 cm, diam 5 cm", key("actual capacity 163.54 cm&sup3;")),
                 ("Difference of a circumscribing cylinder and the toy (h 2, diam 4)", key("25.12 cm&sup3;")))),
        tip("Apparent vs actual:", "a raised base or a bump changes the real capacity &mdash; always subtract (or add) that extra solid before trusting a quick estimate.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Mean of grouped data (Exercise 13.1)", "171 to 183",
        answers((("The class mark is the average of the class's", key("upper and lower limits")),
                 ("Direct method mean", key("&Sigma;f&#8336;x&#8336; / &Sigma;f&#8336;")),
                 ("Mean plants per house (20 houses)", key("8.1 plants")),
                 ("Mean daily wage of 50 workers", key(R + "545.20")),
                 ("Missing frequency f when mean allowance is " + R + "18", key("f = 20")),
                 ("Mean heartbeats of 30 women", key("75.9 per minute")))),
        tip("Three methods, one answer:", "direct, assumed-mean and step-deviation all give the same mean; the assumed-mean and step methods just make the arithmetic lighter.")))
    s.append(card(2, "More means", "182 and 183",
        answers((("Mean mangoes per box (400 boxes)", key("57.19 mangoes")),
                 ("Mean daily food expenditure of 25 households", key(R + "211")),
                 ("Mean SO&#8322; concentration over 30 localities", key("0.099 ppm")),
                 ("Mean number of days a student was absent", key("12.48 days")),
                 ("Mean literacy rate of 35 cities", key("69.43&#37;")))),
        tip("Choosing a method:", "when the x and f values are small, use the direct method; when they are large, the step-deviation method saves a lot of multiplying.")))
    s.append(card(3, "Mode of grouped data (Exercise 13.2)", "183 to 188",
        answers((("Mode = l + [(f1 &minus; f0)/(2f1 &minus; f0 &minus; f2)] &times; h, where f1 is the", key("modal class frequency")),
                 ("Ages of patients: mode and mean", key("36.8 and 35.37 years")),
                 ("Modal lifetime of the electrical components", key("65.625 hours")),
                 ("Household expenditure: modal and mean", key(R + "1847.83 and " + R + "2662.5")),
                 ("Teacher-student ratio: mode and mean", key("30.6 and 29.2")),
                 ("Modal runs scored by the batsmen", key("4608.7 runs")))),
        tip("The modal class:", "the mode lives inside the class with the highest frequency; the formula nudges it toward whichever neighbour class is also tall.")))
    s.append(card(4, "Median of grouped data (Exercise 13.3)", "188 to 200",
        answers((("Median = l + [(n/2 &minus; cf)/f] &times; h; cf is the", key("cumulative frequency before the median class")),
                 ("The median class holds the", key("(n/2)th observation")),
                 ("Electricity: median, mean, mode", key("137, 137.05, 135.76 units")),
                 ("Find x and y when median is 28.5, total 60", key("x = 8, y = 7")),
                 ("Median age of 100 policy holders", key("35.76 years")),
                 ("Median weight of 30 students", key("56.67 kg")))),
        tip("Build the cumulative column:", "add up frequencies to find where n/2 lands; that class is the median class, and the formula reads off the exact middle value.")))
    s.append(card(5, "Comparing mean, median and mode", "197 to 201",
        answers((("Measure that uses every observation", key("the mean")),
                 ("Measure least disturbed by a few extreme values", key("the median")),
                 ("Measure for the most frequent or most popular item", key("the mode")),
                 ("The empirical relation between the three", key("3 Median = Mode + 2 Mean")),
                 ("For the surnames data: median, mean, mode letters", key("8.05, 8.32, 7.88")))),
        tip("Which average to use:", "the mean for a fair overall figure, the median when a few huge values would distort it, and the mode for the most common choice.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "What probability means (Exercise 14.1)", "202 to 209",
        answers((("P(E) =", key("favourable outcomes / all equally likely outcomes")),
                 ("P(E) + P(not E) equals", key("1")),
                 ("Probability of an impossible event", key("0")),
                 ("Probability of a sure (certain) event", key("1")),
                 ("Every probability lies between", key("0 and 1")),
                 ("Which cannot be a probability: 2/3, &minus;1.5, 15&#37;, 0.7", key("&minus;1.5")))),
        tip("The whole adds to 1:", "list every equally likely outcome; the favourable fraction is the probability, and an event plus its complement always fill up to 1.")))
    s.append(card(2, "Balls, candies and coins", "209 to 215",
        answers((("If P(E) = 0.05 then P(not E)", key("0.95")),
                 ("Bag of only lemon candies: P(orange) and P(lemon)", key("0 and 1")),
                 ("3 red and 5 black balls: P(red) and P(not red)", key("3/8 and 5/8")),
                 ("5 red, 8 white, 4 green marbles: P(red), P(white), P(not green)", key("5/17, 8/17, 13/17")),
                 ("Two students, P(not same birthday) 0.992: P(same)", key("0.008")),
                 ("Tossing a coin is fair because heads and tails are", key("equally likely")))),
        tip("Not red = everything else:", "it is quicker to count the ways an event fails and use P(not E) = 1 &minus; P(E) than to count every success.")))
    s.append(card(3, "Dice, spinners and a die (Exercise 14.1)", "214 and 215",
        answers((("Spinner 1-8: P(8), P(odd), P(&gt;2), P(&lt;9)", key("1/8, 1/2, 3/4, 1")),
                 ("Die: P(prime), P(between 2 and 6), P(odd)", key("1/2, 1/2, 1/2")),
                 ("Two dice: P(sum 8) and P(sum 13)", key("5/36 and 0")),
                 ("A die thrown twice: P(5 never) and P(5 at least once)", key("25/36 and 11/36")),
                 ("Piggy bank of 180 coins: P(50 p) and P(not a " + R + "5)", key("5/9 and 17/18")),
                 ("Coin tossed 3 times, Hanif wins only on all-same: P(lose)", key("3/4")))),
        tip("Two dice make 36:", "list the 6 &times; 6 = 36 ordered pairs; (1,4) and (4,1) are different, so count favourable pairs out of 36.")))
    s.append(card(4, "Cards and numbered discs", "214 and 215",
        answers((("One card from 52: P(ace) and P(not an ace)", key("1/13 and 12/13")),
                 ("P(red king), P(face card), P(red face card)", key("1/26, 3/13, 3/26")),
                 ("P(jack of hearts), P(a spade), P(queen of diamonds)", key("1/52, 1/4, 1/52")),
                 ("Disc 1 to 90: P(two-digit), P(perfect square), P(divisible by 5)", key("9/10, 1/10, 1/5")),
                 ("132 good and 12 defective pens: P(a good one)", key("11/12")),
                 ("144 pens, 20 defective: P(Nuri buys) and P(she won't)", key("31/36 and 5/36")))),
        tip("Know the deck:", "52 cards, 4 suits of 13, two red suits and two black, with 12 face cards &mdash; counting favourables is easy once this picture is clear.")))
    s.append(card(5, "Drawing without replacement", "215",
        answers((("Five diamond cards, pick one: P(the queen)", key("1/5")),
                 ("Queen set aside, second pick: P(an ace)", key("1/4")),
                 ("Queen set aside, second pick: P(a queen)", key("0")),
                 ("20 bulbs, 4 defective: P(first drawn is defective)", key("1/5")),
                 ("That good bulb kept out, from 19 left: P(next is good)", key("15/19")))),
        tip("The pool shrinks:", "once a card or bulb is kept aside, the total drops by one (and so may the favourables), so recount before the next draw.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Real Numbers.pdf",
         title="Real Numbers",
         unit="Mathematics &middot; Real Numbers", build=ch1),
    dict(number=2, file="02 - Polynomials.pdf",
         title="Polynomials",
         unit="Mathematics &middot; Polynomials", build=ch2),
    dict(number=3, file="03 - Pair of Linear Equations in Two Variables.pdf",
         title="Pair of Linear Equations in Two Variables",
         unit="Mathematics &middot; Linear Equations", build=ch3),
    dict(number=4, file="04 - Quadratic Equations.pdf",
         title="Quadratic Equations",
         unit="Mathematics &middot; Quadratic Equations", build=ch4),
    dict(number=5, file="05 - Arithmetic Progressions.pdf",
         title="Arithmetic Progressions",
         unit="Mathematics &middot; Arithmetic Progressions", build=ch5),
    dict(number=6, file="06 - Triangles.pdf",
         title="Triangles",
         unit="Mathematics &middot; Triangles", build=ch6),
    dict(number=7, file="07 - Coordinate Geometry.pdf",
         title="Coordinate Geometry",
         unit="Mathematics &middot; Coordinate Geometry", build=ch7),
    dict(number=8, file="08 - Introduction to Trigonometry.pdf",
         title="Introduction to Trigonometry",
         unit="Mathematics &middot; Trigonometry", build=ch8),
    dict(number=9, file="09 - Some Applications of Trigonometry.pdf",
         title="Some Applications of Trigonometry",
         unit="Mathematics &middot; Applications of Trigonometry", build=ch9),
    dict(number=10, file="10 - Circles.pdf",
         title="Circles",
         unit="Mathematics &middot; Circles", build=ch10),
    dict(number=11, file="11 - Areas Related to Circles.pdf",
         title="Areas Related to Circles",
         unit="Mathematics &middot; Areas Related to Circles", build=ch11),
    dict(number=12, file="12 - Surface Areas and Volumes.pdf",
         title="Surface Areas and Volumes",
         unit="Mathematics &middot; Surface Areas and Volumes", build=ch12),
    dict(number=13, file="13 - Statistics.pdf",
         title="Statistics",
         unit="Mathematics &middot; Statistics", build=ch13),
    dict(number=14, file="14 - Probability.pdf",
         title="Probability",
         unit="Mathematics &middot; Probability", build=ch14),
]

SOLUTIONS = CHAPTERS
