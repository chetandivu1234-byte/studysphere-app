"""Class 9 Maths "Ganita Manjari Part II" (English): illustrated solution cards.

Class 9 is a new NEP textbook, so these cards are authored entirely from this
book's own pages. Every answer is read from the official NCERT chapter PDFs
(iemh201-iemh206) listed in the book's book.json, and each numeric answer was
worked out from the chapter's "Exercise Set" / "End-of-Chapter" problems and the
worked examples, then verified. Items that depend on a figure that cannot be
resolved cleanly from the page, or on a construction/estimate the reader must
carry out, are marked with own(...) instead of inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign
DEG = "&deg;"
RT = "&radic;"  # square-root sign
PI = "&pi;"


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Propositions and converses", "9 to 11",
        do("\U0001F4AC", "A proposition is a statement that is true or false."),
        answers((("A statement that is either true or false is a", key("proposition")),
                 ("The converse of &lsquo;if X then Y&rsquo; is", key("&lsquo;if Y then X&rsquo;")),
                 ("&lsquo;If it rains, then the road is wet&rsquo; is true, but its converse", key("need not be true") + " - a tanker could wet the road"),
                 ("A short example that shows a proposition is false is a", key("counterexample")),
                 ("Is the converse of a true proposition always true?", key("No") + " - sometimes true, sometimes false"))),
        tip("Separate truths:", "a proposition and its converse are different statements; each has to be judged, and justified or disproved, on its own.")))
    s.append(card(2, "When both are true (or both false)", "10 to 13",
        do("\U0001F501", "Perfect squares and the Baudhayana-Pythagoras theorem."),
        answers((("&lsquo;n is a perfect square&rsquo; and &lsquo;n has an odd number of factors&rsquo;", key("imply each other") + " - both true"),
                 ("&lsquo;If two triangles are congruent, then they have equal area&rsquo; is", key("true") + "; its converse is false (equal area need not be congruent)"),
                 ("Fermat&rsquo;s claim that every 2^(2&#8319;)+1 is prime was disproved by", key("Euler") + " (2^32 + 1 is composite)"),
                 ("The converse of the Baudhayana-Pythagoras theorem is", key("also true") + " - a&sup2;+b&sup2;=c&sup2; forces a right angle),"),
                 ("It is possible for a proposition and its converse to be", key("both false")))),
        tip("Build the right triangle:", "to prove the converse, construct a right triangle with legs a and b; its hypotenuse is c by the theorem, so the SSS test makes it congruent to the given triangle.")))
    s.append(card(3, "Exercise Set 9.1 - converses (Q1-7)", "13 to 14",
        do("⚖️", "Frame the converse, then decide if each statement is true."),
        answers((("Q1 Parallel lines give equal corresponding angles", key("both true")),
                 ("Q2 A square has all equal angles", key("true; converse false") + " - a rectangle also has equal angles"),
                 ("Q4 If x=y then a+x=a+y", key("both true")),
                 ("Q5 a,b perfect squares " + RT + " ab a perfect square", key("true; converse false") + " - e.g. a=2, b=8, ab=16"),
                 ("Q6 If x=y then x&sup2;=y&sup2;", key("true; converse false") + " - x=2, y=&minus;2"),
                 ("Q7 If x=y then x&sup3;=y&sup3;", key("both true") + " (for real numbers)"))),
        tip("One counterexample is enough:", "to show a statement is false you need just a single case that breaks it; to show it is true you must argue for every case.")))
    s.append(card(4, "Exercise Set 9.1 - divisibility (Q8-12)", "14",
        do("\U0001F9EE", "n is a positive integer in each of these."),
        answers((("Q8 Divisible by 24 " + RT + " divisible by 4 and 6", key("true; converse false") + " - 12 is divisible by 4 and 6, not 24"),
                 ("Q9 Divisible by 60 " + RT + " divisible by 5 and 12", key("both true") + " (lcm of 5 and 12 is 60)"),
                 ("Q10 n is the square of a prime " + RT + " exactly 3 factors", key("both true")),
                 ("Q11 n is a product of two unequal primes " + RT + " 4 divisors", key("true; converse false") + " - 8 has 4 divisors but is 2&sup3;"),
                 ("Q12 n, n+3 share no factor " + RT + " n is not a multiple of 3", key("both true")))),
        tip("Why 9 and 12 differ:", "60 = lcm(5,12), so divisibility by 5 and 12 forces divisibility by 60; but 24 is more than lcm(4,6)=12, so 4 and 6 do not force 24.")))
    s.append(card(5, "Exercise Set 9.1 - counterexamples (Q13-16)", "14 to 15",
        do("\U0001F50D", "Find one value that breaks each claim."),
        answers((("Q13(i) 4n&sup2;+1 is always prime", key("n=4: 65 = 5&times;13")),
                 ("Q13(ii) n&sup2;+n+11 is always prime", key("n=10: 121 = 11&sup2;")),
                 ("Q13(iii) 4&#8319;+3 is always prime", key("n=4: 259 = 7&times;37")),
                 ("Q14(i) n prime " + RT + " 2&#8319;&minus;1 prime", key("n=11: 2047 = 23&times;89")),
                 ("Q14(ii) n even " + RT + " 2&#8319;+1 prime", key("n=6: 65 = 5&times;13")),
                 ("Q16 Divisible by 3 and digit-sum a multiple of 3", key("each implies the other")))),
        tip("No prime formula:", "no simple expression is known that produces only primes - these questions show how a neat-looking rule quietly fails at some value.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The weighted mean", "10 to 16",
        do("⚖️", "Each value counts as much as its weight."),
        answers((("Weighted mean of values x&#8321;..x&#8345; with weights w&#8321;..w&#8345;", key("(w&#8321;x&#8321;+...+w&#8345;x&#8345;) &divide; (w&#8321;+...+w&#8345;)")),
                 ("Average height of 8 seniors (165.5) and 3 juniors (149.33)", key("161.09 cm") + ", not the plain 157.4"),
                 ("When all collections are the same size, the weighted mean is", key("just the average of the averages")),
                 ("Mix 500 mL of 10% and 200 mL of 20% jaggery lemonade", key("about 12.86%") + " (90/700)"),
                 ("Brass: 200 kg (70%) + 120 kg (50%) + Batch C (45%) gives 55%", key("Batch C = 240 kg")),
                 ("Rehmat's 60, 64, 73 combined in the ratio 3 : 2 : 5", key("67.3%")))),
        tip("Weights, not counts:", "the plain average treats every group equally; the weighted mean multiplies each value by how big or important it is, so a larger group pulls the result its way.")))
    s.append(card(2, "Exercise Sets 10.1-10.3", "16 to 17",
        do("\U0001F9EE", "Combine averages and mixtures."),
        answers((("10.1 Q1 Sections: 72 (30 students) and 76 (25 students)", key("73.82")),
                 ("10.1 Q3 Gold 9@12, 5@10, 17@11 varna", key("345/31 &asymp; 11.13 varna")),
                 ("10.1 Q5 Spice 100 mL(5%)+200 mL(10%)+300 mL(15%)", key("11.67%") + "; reversed gives 8.33%"),
                 ("10.3 Q1 Profit: " + R + "8000 at 30% and " + R + "1000 at 50%", key("32.22% of total sales")),
                 ("10.3 Q2 Stork: 44.5 km over 20 days, then 55 km", key("45 km average")),
                 ("10.3 Q4 Panipuri 8% to reduce to 3/4 (6%)", key("add 3.33 L of water")))),
        tip("Guess, then check:", "before mixing, note the mixture's value must land between the two concentrations and nearer the larger quantity - a quick sanity check on the arithmetic.")))
    s.append(card(3, "Exercise Set 10.4 - langurs and seas", "16 to 18",
        do("\U0001F9EE", "Recover a missing value from an average."),
        answers((("Q7 All-langur average 14.925 is closer to the females' 13.8, so", key("there are more females")),
                 ("Q7(ii) Of 60 langurs, number of males (average 16.5)", key("25 males") + " (and 35 females)"),
                 ("Q7(iii) A 15.2 kg female joins the 35 females", key("new average 13.84 kg")),
                 ("Q8(i) 1 L Dead Sea (34%) + 2 L purified (0.001%)", key("about 11.33% salinity")),
                 ("Q8(iii) Dead Sea + groundwater down to purified salinity", key("impossible") + " - a mixture cannot fall below both sources"))),
        tip("Mixtures stay in between:", "a mixture's concentration always lies between the two it is made from, so you can never reach a value lower (or higher) than both.")))
    s.append(card(4, "Stacked bars and 100% bars", "18 to 26",
        do("\U0001F4CA", "Totals and shares, read from one chart."),
        answers((("A stacked bar chart is chosen when we also care about", key("the total of each cluster")),
                 ("A 100% stacked bar chart, like a pie chart, compares", key("proportions, not actual numbers")),
                 ("From a stacked bar you can build a 100% bar, but", key("not the other way round")),
                 ("Fatima's bar: 50% summer, 30% monsoon means she had", key("more blooms in summer than monsoon")),
                 ("Comparing two gardens' summer shares (50% vs 40%) tells us", key("nothing about actual counts")))),
        tip("Share is not size:", "a 100% bar hides totals - 40% of a big garden can be more flowers than 50% of a small one, so cross-garden counts cannot be read off.")))
    s.append(card(5, "End-of-Chapter Exercises", "30 to 36",
        do("\U0001F3CF", "Run rates, shares and a pool."),
        answers((("Q1 T20: 6 then 12 runs; run rate after 2 overs", key("9 runs/over") + "; after 20 overs (12 in last) it is 6.3"),
                 ("Q3(i) 25 shares @" + R + "150 + 10 shares @" + R + "30", key(R + "115.71 per share")),
                 ("Q3(ii) 5 shares @" + R + "150 + n @" + R + "30 averages " + R + "70", key("n = 10 shares")),
                 ("Q4 Pool depths 9,7,7,3,2 over lengths 4,5,6,7,8", key("mean depth 5 hastas") + " (150/30)"),
                 ("Q6 Double every weight: the weighted average", key("stays the same")),
                 ("Q16 Shares of cows/sheep/chickens after all decrease", key("cases (iii), (iv), (v)") + " are possible; (i),(ii) are not"))),
        tip("Scaling weights:", "multiplying every weight by the same number leaves the weighted mean unchanged, because the factor cancels top and bottom.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "What an algorithm is", "37 to 39",
        do("\U0001F4DD", "A precise, step-by-step procedure."),
        answers((("An algorithm is a", key("systematic step-by-step procedure to solve a problem")),
                 ("The column-addition rule is an algorithm because it is", key("a precise sequence of basic steps")),
                 ("A carry in addition can be", key("at most 1")),
                 ("Adding by the digit method beats counting dots because the work grows with", key("the number of digits, not the value")),
                 ("The word &lsquo;algorithm&rsquo; comes from", key("Al-Khwarizmi") + ", for Indian methods of arithmetic"))),
        tip("Why right to left:", "aligning digits by place value and carrying tens leftward is exactly grouping into units, tens, hundreds - which is why the shortcut gives the true sum.")))
    s.append(card(2, "Divisors and the gcd", "40 to 45",
        do("\U0001F9EE", "List divisors, then take the largest common one."),
        answers((("divisors(18)", key("[1, 2, 3, 6, 9, 18]")),
                 ("divisors(375)", key("[1, 3, 5, 15, 25, 75, 125, 375]")),
                 ("gcd(375, 825) from the common divisors [1,3,5,15,25,75]", key("75")),
                 ("gcd(54000, 81000)", key("27000")),
                 ("A common divisor can be no larger than", key("the smaller of the two numbers")))),
        tip("Scan once, not twice:", "checking each number up to min(m, n) and keeping the most recent common divisor finds the gcd without storing the whole list.")))
    s.append(card(3, "Euclid and Aryabhata", "46 to 49",
        do("➖", "Replace a pair by a smaller pair with the same gcd."),
        answers((("Euclid's key fact", key("gcd(m, n) = gcd(n, m &minus; n)")),
                 ("Euclid stops when", key("n = 0; then the answer is m")),
                 ("Subtraction is slow for gcd(99, 2) - it needs about", key("49 steps")),
                 ("Aryabhata's faster step replaces m&minus;n by", key("m mod n") + " (the remainder)"),
                 ("With the division step, gcd(99, 2) needs only", key("2 steps")),
                 ("Long-division gcd(60, 16)", key("4")))),
        tip("Remainder beats subtraction:", "subtracting 2 from 99 again and again is the same as finding 99 mod 2 in one go, so the division version is proportional to the number of digits.")))
    s.append(card(4, "End-of-Chapter Exercises", "50",
        do("\U0001F9EE", "Compute gcds with the improved Euclid method."),
        answers((("Q1(i) gcd(375, 825)", key("75")),
                 ("Q1(ii) gcd(51000, 81000)", key("3000") + " (2&sup3; &times; 3 &times; 5&sup3;)"),
                 ("Q1(iii) gcd(1789287, 237656)", key("1") + " - they are coprime"),
                 ("Q1(iv) gcd(2587392, 157656)", key("24")),
                 ("Q3 An algorithm prime(n) uses divisors(n) and checks it has", key("exactly two divisors")))),
        own("Q4 primedivisors(n) and Q5 prime-factorisation ask you to write out an algorithm in your own steps - compute divisors(n), then keep only the primes.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "What a quadrilateral is", "51 to 55",
        do("□", "Four points, four sides, no three in a line."),
        answers((("ABCD is a quadrilateral when every point other than a vertex lies on", key("exactly one side")),
                 ("To avoid a triangle like NOPE, we require", key("no three vertices collinear")),
                 ("A figure like BENT, with vertices not all in one plane, is", key("non-planar")),
                 ("A quadrilateral is convex when all its internal angles are", key("less than 180" + DEG)),
                 ("The diagonals of a convex quadrilateral", key("intersect") + "; a non-convex one's do not"))),
        tip("Care with definitions:", "the strange figures (self-intersecting, non-planar, dented) show why a quadrilateral needs an exact definition, not just &lsquo;four straight sides&rsquo;.")))
    s.append(card(2, "Tests for a parallelogram", "56 to 60",
        do("\U0001F537", "Each property of a parallelogram has a true converse."),
        answers((("If opposite sides are equal, then the 4-gon is", key("a parallelogram")),
                 ("If opposite angles are equal, then it is", key("a parallelogram")),
                 ("If the diagonals bisect each other, then it is", key("a parallelogram")),
                 ("If one pair of sides is equal and parallel, then it is", key("a parallelogram")),
                 ("Q1 True/False: a parallelogram with a right angle is a rectangle", key("true")),
                 ("Q1 A rhombus with perpendicular diagonals is a square", key("false") + " - every rhombus has perpendicular diagonals"))),
        tip("Run the proof backwards:", "each converse is proved by retracing the original proof, often using a different congruence test (SSS in place of ASA) to reach the parallel conclusion.")))
    s.append(card(3, "Midpoint and Centroid theorems", "62 to 66",
        do("\U0001F4D0", "Join midpoints, and meet the medians."),
        answers((("Midpoint Theorem: the segment joining two midpoints is", key("parallel to the third side and half its length")),
                 ("Converse: a line through one midpoint parallel to a side", key("bisects the third side")),
                 ("The midpoints of the three sides cut the triangle into", key("4 congruent smaller triangles")),
                 ("The three medians of a triangle are", key("concurrent") + " - they meet at one point"),
                 ("That point, the centroid, divides each median in the ratio", key("2 : 1") + " (longer part to the vertex)"))),
        tip("A magic extra line:", "the proof draws a line through C parallel to BA; this auxiliary construction turns the problem into congruent triangles - a classic trick worth remembering.")))
    s.append(card(4, "Varignon's theorem and tiling", "67 to 83",
        do("\U0001F9E9", "Midpoints make a parallelogram; 4-gons tile the plane."),
        answers((("The midpoints of the sides of any 4-gon form", key("a parallelogram (the Varignon parallelogram)")),
                 ("End Q9 Trapezium AD=3, BC=5: areas of AEFD and EBCF", key("7 : 9") + " (EF = 4)"),
                 ("End Q19 Fourth side of a 4-gon with sides 2, 5, 11", key("must be between 4 and 18") + " - 10 works, 100 and 1 do not"),
                 ("End Q20 Diagonals of an n-gon", key("n(n&minus;3)/2") + "; a 6-gon has 9"),
                 ("End Q21 Sum of the angles of an n-gon", key("(n&minus;2) &times; 180" + DEG)),
                 ("The plane can be tiled using", key("any given 4-gon")))),
        tip("Angles meet at 360:", "four copies of a 4-gon fit around a point because its four angles add to 360&deg;; rotating about edge-midpoints then repeats the pattern to fill the plane.")))
    s.append(card(5, "More triangle and 4-gon facts", "68 to 82",
        do("\U0001F4CF", "Equal and parallel sides, and point counts."),
        answers((("End Q10 4 points, no three collinear, form", key("3 quadrilaterals in all")),
                 ("Of those 3, when the points are in convex position", key("1 is convex and 2 are self-intersecting")),
                 ("End Q4 In parallelogram ABCD with DP = BQ on BD, APCQ is", key("a parallelogram")),
                 ("End Q7 Trapezium: E, F midpoints of the slant sides, EF" + RT + "AB", key("EF = (AB + CD)/2")),
                 ("End Q12 DM and BN (M, N midpoints) cut diagonal AC into", key("three equal parts (trisect it)")))),
        own("End Q11 (PQ parallel to BC with AP/PB = AQ/QC), Q24 (fraction of a square shaded) and the tiling constructions depend on the figures/your own drawing - read the lengths off your book's diagram.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Linear equations and their graphs", "85 to 93",
        do("\U0001F4C8", "ax + by + c = 0, with a line of solutions."),
        answers((("Standard form of a linear equation in two variables", key("ax + by + c = 0") + " (a, b not both 0)"),
                 ("A solution is an", key("ordered pair (x, y)") + " that satisfies the equation"),
                 ("How many solutions does one such equation have?", key("infinitely many")),
                 ("The graph of a linear equation in two variables is", key("a straight line")),
                 ("Ex4: (&minus;3, 4) solves 3ax+4y=&minus;2 and 2x+by=14", key("a = 2, b = 5")),
                 ("When c = 0, the line ax + by = 0 always passes through", key("the origin")))),
        tip("Two points fix a line:", "put x = 0, then y = 0, to get where the line meets each axis - two points are enough to draw the whole line.")))
    s.append(card(2, "Slope and slope-intercept form", "94 to 102",
        do("\U0001F4D0", "Slope = rise &divide; run; y = mx + d."),
        answers((("Slope of a line through (x&#8321;,y&#8321;) and (x&#8322;,y&#8322;)", key("(y&#8322;&minus;y&#8321;) &divide; (x&#8322;&minus;x&#8321;)")),
                 ("In y = mx + d, m is the", key("slope") + " and d is the y-intercept"),
                 ("Slope of the line through A(2,0) and B(4,3)", key("3/2")),
                 ("A horizontal line (y = 5) has slope", key("0") + "; a vertical line (x = 2) has undefined slope"),
                 ("Q2 A ramp rising 2.5 m over a 4 m run has slope", key("0.625 (5/8)")),
                 ("Q4 Ramp 1 : 12 for an 18 cm rise needs a run of", key("216 cm")))),
        tip("Read off the slope:", "writing an equation as y = mx + d lets you see the slope m at once; the slope is the same between any two points on the line.")))
    s.append(card(3, "Substitution and elimination", "106 to 109",
        do("\U0001F91D", "Reduce a pair of equations to one variable."),
        answers((("Ex7: 7x&minus;15y=2 and x+2y=3 by substitution", key("x = 49/29, y = 19/29")),
                 ("Ex8: angles x" + DEG + ", y" + DEG + " with y=4x and third angle 50" + DEG, key("26" + DEG + ", 104" + DEG + ", 50" + DEG)),
                 ("Ex9: incomes 9:7, expenses 4:3, each saves " + R + "2000", key(R + "18000 and " + R + "14000")),
                 ("Ex10: two-digit number, reverse-sum 66, digits differ by 2", key("42")),
                 ("Elimination works by", key("making one variable's coefficients equal, then subtracting")))),
        tip("Pick the easy variable:", "in substitution, solve for whichever variable has coefficient 1; in elimination, scale the equations so one variable cancels when you subtract.")))
    s.append(card(4, "How many solutions?", "110 to 118",
        do("\U0001F4CA", "Read the ratios of the coefficients."),
        answers((("Unique solution when", key("a&#8321;/a&#8322; &ne; b&#8321;/b&#8322;") + " (lines intersect)"),
                 ("Infinitely many when", key("a&#8321;/a&#8322; = b&#8321;/b&#8322; = c&#8321;/c&#8322;") + " (lines coincide)"),
                 ("No solution when", key("a&#8321;/a&#8322; = b&#8321;/b&#8322; &ne; c&#8321;/c&#8322;") + " (parallel lines)"),
                 ("Q3(i) 5x&minus;4y+8=0, 7x+6y&minus;9=0", key("intersecting (unique)")),
                 ("Q3(ii) 9x+3y+12=0, 18x+6y+24=0", key("coincident")),
                 ("Q3(iii) 6x&minus;3y+10=0, 2x&minus;y+9=0", key("parallel (no solution)")))),
        tip("Lines tell the tale:", "two lines either cross once, run parallel, or lie on top of each other - exactly the three solution cases, visible straight from the coefficient ratios.")))
    s.append(card(5, "Exercise Set 13.5 - word problems", "116 to 119",
        do("\U0001F4DD", "Frame two equations, then solve."),
        answers((("Q1(iii) 7 bats + 6 balls = " + R + "8880; 3 bats + 5 balls = " + R + "4000", key("bat " + R + "1200, ball " + R + "80")),
                 ("Q1(iv) Taxi: 10 km=" + R + "155, 15 km=" + R + "220", key("fixed " + R + "25, " + R + "13/km; 25 km costs " + R + "350")),
                 ("Q1(v) Fraction: +2 gives 9/11, +3 gives 5/6", key("7/9")),
                 ("Q1(vii) Nuri was thrice Sonu 5 yr ago, twice in 10 yr", key("Nuri 50, Sonu 20")),
                 ("Q1(ix) " + R + "2000 in 25 notes of " + R + "50 and " + R + "100", key("10 fifties, 15 hundreds")),
                 ("Q7 Mahavira: 9x+7y=107, 7x+9y=101", key("citron " + R + "8, wood-apple " + R + "5")))),
        tip("Add and subtract:", "when the x and y coefficients are swapped between two equations, adding them and subtracting them gives x+y and x-y at once - a quick route to the answer.")))
    s.append(card(6, "End-of-Chapter Exercises", "119 to 121",
        do("\U0001F321️", "Graphs, temperature and robots."),
        answers((("Q1 Line y = 3x: slope and y-intercept", key("slope 3, y-intercept 0")),
                 ("Q1(iii) Height after 5 min, and time to reach 21 cm", key("15 cm, 7 minutes")),
                 ("Q2 F = (9/5)C + 32: 30" + DEG + "C and 95" + DEG + "F", key("86" + DEG + "F and 35" + DEG + "C")),
                 ("Q2(v) Temperature equal in both scales", key("&minus;40" + DEG)),
                 ("Q6 Plan A (50 + 0.2m) vs Plan B (30 + 0.3m)", key("equal at 200 min") + "; A cheaper above, B below"),
                 ("Q11(i) Robots y=(4/3)x and y=2(x&minus;10) meet at", key("(30, 40)")),
                 ("Q14 Cyclic quad angles", key("37" + DEG + ", 48" + DEG + ", 143" + DEG + ", 132" + DEG)),
                 ("Q15 Train takes 6 h less at +6 km/h, 6 h more at &minus;4 km/h", key("720 km at 24 km/h")))),
        tip("x-intercept of y = mx + c:", "set y = 0 to get x = &minus;c/m - the point where the line crosses the x-axis.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Cuboids and cubes", "123 to 126",
        do("\U0001F4E6", "Six faces, and unit cubes inside."),
        answers((("Total surface area of a cuboid", key("2(lw + wh + lh)") + "; volume lwh"),
                 ("A cube of side a has", key("surface area 6a&sup2;, volume a&sup3;")),
                 ("Q1 A cube of volume 64 cm&sup3; has surface area", key("96 cm&sup2;")),
                 ("Q2 20 cm cubes in a 2 m cube", key("1000")),
                 ("Q4 Two 125 cm&sup3; cubes joined end to end", key("surface area 250 cm&sup2;")),
                 ("Q6 Corner faces 6, 15, 10 cm&sup2; give volume", key("30 cm&sup3;")),
                 ("Q7 Painted 5 cm cube cut into 1 cm cubes", key("8 / 36 / 54 / 27") + " with 3/2/1/0 faces painted"),
                 ("Q8 Integer cuboids with surface area 100 cm&sup2;", key("1&times;2&times;16 and 2&times;4&times;7")))),
        tip("Same volume, different skin:", "a cube and a cuboid can hold the same volume yet the cube has less surface area - which is why it needs less covering material.")))
    s.append(card(2, "Right circular cylinder", "127 to 130",
        do("\U0001F9CA", "Unroll the curved surface into a rectangle."),
        answers((("Curved surface area of a cylinder", key("2" + PI + "rh")),
                 ("Total surface area (both ends closed)", key("2" + PI + "r(h + r)") + "; volume " + PI + "r&sup2;h"),
                 ("Ex2 Chart paper for r=3.5 cm, h=25 cm (" + PI + "=22/7)", key("550 cm&sup2;")),
                 ("Q1 Radius doubled, height halved: ratio of CSA, then volume", key("1 : 1 and 1 : 2")),
                 ("Q3 Largest cylinder from a cube of edge r", key(PI + "r&sup3;/4")),
                 ("Q4 Radius up 10%, volume unchanged: height falls by", key("about 17.36%")),
                 ("Q5 A 12 cm cube recast into rods (r=2, h=12)", key("11 complete rods") + " (1728 &divide; &asymp;150.86)"))),
        tip("Curved area is a rectangle:", "cut and unroll the curved surface and it opens into a rectangle of width 2" + PI + "r (the circumference) and height h, so its area is 2" + PI + "rh.")))
    s.append(card(3, "Cones", "130 to 134",
        do("\U0001F366", "A cone is a cylinder's one-third in volume."),
        answers((("For a cone, slant l, height h, radius r", key("l&sup2; = h&sup2; + r&sup2;")),
                 ("Curved surface area of a cone", key(PI + "rl") + "; total " + PI + "r(l + r)"),
                 ("Volume of a cone", key("(1/3)" + PI + "r&sup2;h")),
                 ("Q2 CSA with l=10 cm, r=7 cm (" + PI + "=22/7)", key("220 cm&sup2;")),
                 ("Q4 Height 15 cm, volume 1570 cm&sup3;: base radius", key("10 cm")),
                 ("Q6 Joker cap r=7, h=24: sheet for 10 caps", key("5500 cm&sup2;") + " (slant 25, 550 each)"),
                 ("Q8 Triangle 6,8,10 spun about 8: volume and CSA", key("96" + PI + " cm&sup3; and 60" + PI + " cm&sup2;")),
                 ("Q9 Cone cup filled to half its depth", key("1/8 of the cup")))),
        tip("Three cones fill a cylinder:", "a cone and a cylinder of equal base and height satisfy V(cone) = (1/3)V(cylinder) - pour a cone of salt three times to fill the cylinder.")))
    s.append(card(4, "Spheres and hemispheres", "136 to 141",
        do("⚽", "Archimedes' sphere formulas."),
        answers((("Surface area of a sphere", key("4" + PI + "r&sup2;") + "; volume (4/3)" + PI + "r&sup3;"),
                 ("A hemisphere has curved area 2" + PI + "r&sup2; and total", key("3" + PI + "r&sup2;") + "; volume (2/3)" + PI + "r&sup3;"),
                 ("Q1 Ball bearing r=0.7 cm: surface area", key("6.16 cm&sup2;")),
                 ("Q2 Spheres 5920 g and 740 g (ratio 8), small d=5", key("larger radius 5 cm")),
                 ("Q3 Moon diameter is 1/4 of earth's: surface-area ratio", key("1 : 16")),
                 ("Q4 Hemisphere r=21: curved and total surface area", key("2772 cm&sup2; and 4158 cm&sup2;")),
                 ("Q7 Radius up x%, volume up 72.8%", key("x = 20")),
                 ("Q8 Dome circumference 35.2 m (r=5.6): cost at " + R + "10/100 cm&sup2;", key(R + "1,97,120")))),
        tip("Sphere from cones:", "split the sphere into many thin cones with apex at the centre and height r; their volumes add to (r/3)&times;4" + PI + "r&sup2; = (4/3)" + PI + "r&sup3;.")))
    s.append(card(5, "Guesstimates and End-of-Chapter", "141 to 147",
        do("\U0001F9CA", "Model, approximate, and estimate."),
        answers((("Q2 Unit cubes to grow a cube from side a to a+1", key("3a&sup2; + 3a + 1")),
                 ("Q4 One 50 mm cube vs a hundred 10 mm cubes", key("the single cube") + " (125000 vs 100000 mm&sup3;)"),
                 ("Q6 1600 glasses (d=7, h=12 cm) of milk", key("739.2 litres")),
                 ("Q7 Sphere r=5 area is 5&times; a cone's CSA (r=4)", key("height 3 cm, volume 16" + PI + " cm&sup3;")),
                 ("Q10 A string 1 m longer around the equator sits", key("about 15.9 cm up") + " - the same for any sphere"),
                 ("Q11 Square pyramid inside a cylinder: volume ratio", key("2 : 3" + PI)),
                 ("Q13 Cube of volume V has surface area", key("S = 6V^(2/3)")),
                 ("Q15 Marbles (r=1) to raise water 4 cm in an r=4 glass", key("48 marbles")))),
        own("The open guesstimates (ice-cream scoops, bricks, chapatis, fitting books, the human-population cube) and projects have no single answer - make reasonable assumptions and estimate, as the chapter asks.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Propositions and their Converses.pdf",
         title="Propositions and their Converses",
         unit="Ganita Manjari II &middot; Propositions", build=ch1),
    dict(number=2, file="02 - How Quantities Combine - Understanding Data.pdf",
         title="How Quantities Combine: Understanding Data",
         unit="Ganita Manjari II &middot; Weighted Average", build=ch2),
    dict(number=3, file="03 - The World of Algorithms.pdf",
         title="The World of Algorithms",
         unit="Ganita Manjari II &middot; Algorithms", build=ch3),
    dict(number=4, file="04 - Quadrilaterals.pdf",
         title="Quadrilaterals",
         unit="Ganita Manjari II &middot; Quadrilaterals", build=ch4),
    dict(number=5, file="05 - Two Variables, One Line.pdf",
         title="Two Variables, One Line",
         unit="Ganita Manjari II &middot; Linear Equations", build=ch5),
    dict(number=6, file="06 - Math of Space - Surface Area and Volume.pdf",
         title="Math of Space: Surface Area and Volume",
         unit="Ganita Manjari II &middot; Surface Area and Volume", build=ch6),
]

SOLUTIONS = CHAPTERS
