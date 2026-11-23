"""Class 9 Maths "Ganita Manjari Part II" (English): notes for the Quick Summary
and Question Bank sheets.

Class 9 is a new NEP textbook, so these notes are built from this book's own
pages (official NCERT PDFs iemh201-iemh206). Every number was worked out from the
chapter exercises and verified. The Quick Summary opens with a short "what this
chapter teaches" note, then the key points and words. The Question Bank uses pick
/ blanks / ask (questions with answers). Literal percent signs are written %% in
the blanks (sheet_extra formats those strings with %s).
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Propositions and their Converses
        teach="This chapter is about propositions and their converses. The child learns that a proposition "
              "is a statement that is true or false, that the converse of &lsquo;if X then Y&rsquo; is "
              "&lsquo;if Y then X&rsquo;, and that a converse may be true or false. A single counterexample is "
              "enough to show a statement is false.",
        points=[("\U0001F4AC", "A proposition is a statement that is either true or false."),
                ("\U0001F501", "The converse of &lsquo;if X then Y&rsquo; is &lsquo;if Y then X&rsquo;."),
                ("❌", "A counterexample is one case that shows a proposition is false."),
                ("⚖️", "A proposition and its converse are judged separately - either, both, or neither can be true.")],
        words=[("\U0001F4AC", "proposition"), ("\U0001F501", "converse"), ("❌", "counterexample"),
               ("➡️", "implies"), ("✅", "true"), ("\U0001F6AB", "false"),
               ("\U0001F7E6", "perfect square"), ("\U0001F522", "factor")],
        remember="A proposition can be true while its converse is false, so check each one on its own.",
        pick=[("The converse of &lsquo;if X then Y&rsquo; is &lsquo;if Y then X&rsquo; / &lsquo;X and Y&rsquo;.", "if Y then X"),
              ("To prove a statement false you need a proof / a counterexample.", "a counterexample"),
              ("&lsquo;If a number is a multiple of 6, then it is a multiple of 3&rsquo; is true / false.", "true"),
              ("A number has an odd number of factors exactly when it is a perfect square / a prime.", "a perfect square")],
        blanks=[("\U0001F4AC", "A statement that is either true or false is called a %s.", "proposition"),
                ("❌", "One case that breaks a claim is a %s.", "counterexample"),
                ("\U0001F522", "A number with an odd number of factors is a %s.", "perfect square"),
                ("\U0001F501", "The converse of &lsquo;if P then Q&rsquo; is &lsquo;if %s&rsquo;.", "Q then P")],
        ask=[("Is the converse of a true proposition always true?", "<b>No</b> - it may be true or false, so each must be judged on its own."),
             ("Give a counterexample to &lsquo;if n is prime, then 2&#8319;&minus;1 is prime&rsquo;.", "<b>n = 11</b>: 2&#8321;&#8321;&minus;1 = 2047 = 23 &times; 89."),
             ("Why is the converse of the Baudhayana-Pythagoras theorem true?", "A right triangle with legs a, b has hypotenuse c, so <b>SSS</b> makes it congruent to the given triangle.")]),
    2: dict(  # How Quantities Combine: Understanding Data
        teach="This chapter extends averages to the weighted mean, where each value counts as much as its "
              "weight. The child finds averages of averages, concentrations of mixtures, and combined "
              "scores, and reads stacked bar charts and 100% stacked bar charts.",
        points=[("⚖️", "Weighted mean = (w&#8321;x&#8321; + ... + w&#8345;x&#8345;) &divide; (w&#8321; + ... + w&#8345;)."),
                ("\U0001F9EA", "A mixture's concentration lies between its parts, nearer the larger quantity."),
                ("\U0001F4CA", "A stacked bar chart is used when the total of each cluster also matters."),
                ("\U0001F967", "A 100% stacked bar chart, like a pie chart, shows shares, not actual numbers.")],
        words=[("⚖️", "weighted mean"), ("➕", "weight"), ("\U0001F9EA", "mixture"),
               ("\U0001F4C8", "concentration"), ("\U0001F4CA", "stacked bar"), ("\U0001F967", "100% bar"),
               ("\U0001F5FA️", "proportion"), ("\U0001F9EE", "average")],
        remember="In a weighted mean, each value is multiplied by how big or important it is.",
        pick=[("The average of 8 seniors (165.5) and 3 juniors (149.33) is 161.09 / 157.4.", "161.09"),
              ("A mixture's concentration is always between / outside the two it is made from.", "between"),
              ("A 100% stacked bar chart shows shares / actual totals.", "shares"),
              ("Doubling every weight keeps / changes the weighted average.", "keeps")],
        blanks=[("⚖️", "Sections scoring 72 (30 students) and 76 (25 students) combine to %s.", "73.82"),
                ("\U0001F9EA", "Brass batches 200 kg(70%%), 120 kg(50%%) and C(45%%) give 55%%, so C is %s kg.", "240"),
                ("\U0001F4C8", "A stork averaging 44.5 km over 20 days then 55 km averages %s km.", "45"),
                ("\U0001F967", "A 100%% stacked bar, like a pie chart, compares %s.", "proportions")],
        ask=[("Of 60 langurs the average weight is 14.925 kg (males 16.5, females 13.8). How many males?", "<b>25 males</b> (and 35 females)."),
             ("Mix 500 mL of 10% and 200 mL of 20% jaggery lemonade - what is the concentration?", "About <b>12.86%</b> (90/700), closer to 10%."),
             ("Can you read actual flower counts from a 100% stacked bar chart?", "<b>No</b> - it only shows each season's share of a garden's total.")]),
    3: dict(  # The World of Algorithms
        teach="This chapter is about algorithms - precise step-by-step procedures. The child studies the "
              "column-addition rule, finds divisors and the gcd by listing, and meets Euclid's subtraction "
              "method and Aryabhata's faster division (remainder) method.",
        points=[("\U0001F4DD", "An algorithm is a systematic step-by-step procedure to solve a problem."),
                ("\U0001F9EE", "gcd(m, n) is the largest number that divides both m and n."),
                ("➖", "Euclid's rule: gcd(m, n) = gcd(n, m &minus; n), stopping at gcd(m, 0) = m."),
                ("➗", "Aryabhata replaces m &minus; n by m mod n, so the steps match the number of digits.")],
        words=[("\U0001F4DD", "algorithm"), ("\U0001F501", "step"), ("\U0001F522", "divisor"),
               ("\U0001F91D", "gcd"), ("➖", "subtraction"), ("➗", "division"),
               ("\U0001F4E6", "list"), ("\U0001F504", "remainder")],
        remember="gcd(m, n) = gcd(n, m mod n), and gcd(m, 0) = m - that is Aryabhata's fast method.",
        pick=[("An algorithm is a step-by-step procedure / a single answer.", "a step-by-step procedure"),
              ("In column addition a carry can be at most 1 / 2.", "1"),
              ("Euclid's method stops when one number becomes 0 / 1.", "0"),
              ("Using remainders instead of subtraction makes gcd faster / slower.", "faster")],
        blanks=[("\U0001F9EE", "The divisors of 18 are 1, 2, 3, 6, 9 and %s.", "18"),
                ("\U0001F91D", "gcd(375, 825) is %s.", "75"),
                ("➗", "gcd(51000, 81000) is %s.", "3000"),
                ("\U0001F504", "Euclid's rule says gcd(m, n) = gcd(n, m &minus; %s).", "n")],
        ask=[("What is gcd(54000, 81000)?", "<b>27000</b> - the largest common divisor."),
             ("Why is Aryabhata's division method faster than Euclid's subtraction?", "Finding m mod n does many subtractions at once, so the steps grow with the <b>number of digits</b>."),
             ("Is gcd(1789287, 237656) more than 1?", "<b>No</b> - it is 1, so they are coprime.")]),
    4: dict(  # Quadrilaterals
        teach="This chapter studies quadrilaterals, especially parallelograms. The child defines a "
              "quadrilateral precisely, learns tests for a parallelogram, proves the Midpoint and Centroid "
              "theorems, meets the Varignon parallelogram, and sees that the plane can be tiled with any 4-gon.",
        points=[("□", "A quadrilateral is convex when every internal angle is less than 180&deg;."),
                ("\U0001F537", "If the opposite sides (or angles, or bisected diagonals) match, the 4-gon is a parallelogram."),
                ("\U0001F4D0", "Midpoint Theorem: the segment joining two midpoints is parallel to the third side and half its length."),
                ("\U0001F4CD", "The three medians meet at the centroid, which divides each in the ratio 2 : 1.")],
        words=[("□", "quadrilateral"), ("\U0001F537", "parallelogram"), ("\U0001F53A", "convex"),
               ("\U0001F4D0", "midpoint"), ("\U0001F4CD", "centroid"), ("✂️", "diagonal"),
               ("\U0001F9E9", "Varignon"), ("\U0001F3A8", "tiling")],
        remember="Join the midpoints of any 4-gon's sides and you always get a parallelogram.",
        pick=[("A convex quadrilateral has every angle less than 180&deg; / 90&deg;.", "180&deg;"),
              ("The centroid divides each median in the ratio 2 : 1 / 1 : 1.", "2 : 1"),
              ("The midpoints of a 4-gon's sides form a parallelogram / a square.", "a parallelogram"),
              ("The plane can be tiled with any 4-gon / only a rectangle.", "any 4-gon")],
        blanks=[("\U0001F4D0", "The segment joining two midpoints of a triangle is %s the third side.", "half"),
                ("\U0001F4CD", "The medians of a triangle meet at the %s.", "centroid"),
                ("➕", "The sum of the angles of a quadrilateral is %s degrees.", "360"),
                ("\U0001F537", "If the diagonals of a 4-gon bisect each other, it is a %s.", "parallelogram")],
        ask=[("What does the Midpoint Theorem say?", "The segment joining the midpoints of two sides is <b>parallel to the third side and half its length</b>."),
             ("A trapezium has AD = 3 and BC = 5; E, F are midpoints of the slant sides. Find EF.", "<b>EF = 4</b> = (AD + BC)/2."),
             ("How many diagonals does a 6-gon have?", "<b>9</b>, using n(n&minus;3)/2.")]),
    5: dict(  # Two Variables, One Line
        teach="This chapter is about linear equations in two variables. The child writes ax + by + c = 0, "
              "plots its line of solutions, finds the slope and slope-intercept form, and solves a pair of "
              "equations by substitution, elimination and graphs - and reads off when there is one, none or "
              "infinitely many solutions.",
        points=[("\U0001F4C8", "ax + by + c = 0 is a linear equation; its graph is a straight line."),
                ("\U0001F4D0", "In y = mx + d, m is the slope (rise &divide; run) and d is the y-intercept."),
                ("\U0001F91D", "A pair of equations is solved by substitution or elimination."),
                ("\U0001F500", "The ratios a&#8321;/a&#8322;, b&#8321;/b&#8322;, c&#8321;/c&#8322; tell us whether there is one, no, or infinitely many solutions.")],
        words=[("\U0001F4C8", "linear equation"), ("\U0001F522", "variable"), ("\U0001F4CD", "ordered pair"),
               ("\U0001F4D0", "slope"), ("↕️", "intercept"), ("\U0001F91D", "elimination"),
               ("\U0001F501", "substitution"), ("➗", "coefficient")],
        remember="A linear equation in two variables has infinitely many solutions, all lying on one line.",
        pick=[("The graph of a linear equation in two variables is a line / a curve.", "a line"),
              ("In y = mx + d, the slope is m / d.", "m"),
              ("When a&#8321;/a&#8322; = b&#8321;/b&#8322; = c&#8321;/c&#8322; the lines coincide / are parallel.", "coincide"),
              ("A horizontal line has slope 0 / undefined.", "0")],
        blanks=[("\U0001F4C8", "A linear equation in two variables has %s many solutions.", "infinitely"),
                ("\U0001F4D0", "The slope of a line through A(2,0) and B(4,3) is %s.", "3/2"),
                ("\U0001F91D", "Incomes 9:7 and expenses 4:3 with " + R + "2000 saved give incomes " + R + "18000 and " + R + "%s.", "14000"),
                ("\U0001F500", "When a&#8321;/a&#8322; &ne; b&#8321;/b&#8322;, the pair has a %s solution.", "unique")],
        ask=[("Solve 7 bats + 6 balls = " + R + "8880 and 3 bats + 5 balls = " + R + "4000.", "<b>Bat " + R + "1200, ball " + R + "80</b>."),
             ("When does a pair of linear equations have no solution?", "When a&#8321;/a&#8322; = b&#8321;/b&#8322; &ne; c&#8321;/c&#8322; - the lines are <b>parallel</b>."),
             ("At how many minutes do Plan A (50 + 0.2m) and Plan B (30 + 0.3m) cost the same?", "<b>200 minutes</b>.")]),
    6: dict(  # Math of Space: Surface Area and Volume
        teach="This chapter is about surface area and volume. The child learns the formulas for cuboids, "
              "cubes, cylinders, cones, pyramids, spheres and hemispheres, sees why a cone is one-third of a "
              "cylinder, and uses these to solve real-life and guesstimate problems.",
        points=[("\U0001F4E6", "Cuboid: surface area 2(lw + wh + lh), volume lwh."),
                ("\U0001F9CA", "Cylinder: curved area 2&pi;rh, volume &pi;r&sup2;h."),
                ("\U0001F366", "Cone: curved area &pi;rl, volume (1/3)&pi;r&sup2;h, with l&sup2; = h&sup2; + r&sup2;."),
                ("⚽", "Sphere: surface area 4&pi;r&sup2;, volume (4/3)&pi;r&sup3;.")],
        words=[("\U0001F4E6", "cuboid"), ("\U0001F9CA", "cylinder"), ("\U0001F366", "cone"),
               ("⚽", "sphere"), ("\U0001F963", "hemisphere"), ("\U0001F4D0", "slant height"),
               ("\U0001F4CF", "surface area"), ("\U0001F9CA", "volume")],
        remember="A cone has exactly one-third the volume of a cylinder of the same base and height.",
        pick=[("The volume of a cuboid is lwh / 2(lw + wh + lh).", "lwh"),
              ("The curved surface area of a cylinder is 2&pi;rh / &pi;r&sup2;.", "2&pi;rh"),
              ("A cone is one-third / one-half of a cylinder of the same base and height.", "one-third"),
              ("The surface area of a sphere is 4&pi;r&sup2; / (4/3)&pi;r&sup3;.", "4&pi;r&sup2;")],
        blanks=[("\U0001F4E6", "A cube of volume 64 cm&sup3; has total surface area %s cm&sup2;.", "96"),
                ("\U0001F366", "A cone with slant 10 cm and radius 7 cm has curved surface area %s cm&sup2;.", "220"),
                ("⚽", "The moon's diameter is 1/4 of the earth's, so their surface areas are in the ratio 1 : %s.", "16"),
                ("\U0001F9CA", "A cube of side 12 cm recasts into about %s rods of radius 2 cm, height 12 cm.", "11")],
        ask=[("A right triangle 6, 8, 10 is spun about the side 8. Find the volume and curved surface area.", "Cone h=8, r=6: volume <b>96&pi; cm&sup3;</b>, curved area <b>60&pi; cm&sup2;</b>."),
             ("A string 1 m longer than the equator is lifted evenly - how high does it sit?", "About <b>15.9 cm</b> (1 &divide; 2&pi;), the same for any sphere."),
             ("How many 1 cm marbles raise the water 4 cm in a glass of radius 4 cm?", "<b>48 marbles</b> (64&pi; &divide; (4/3)&pi;).")]),
}

SUMMARY, QBANK = sheets("class9_maths_p2", DATA, "en")
