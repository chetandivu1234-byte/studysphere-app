"""Class 7 Maths "Ganita Prakash Part II" (English): illustrated solution cards.

Same house style as the Class 7 Part I module (class7_maths_p1) and the Class 6
Maths module (class6_maths). Every answer is read from the official NCERT chapter
PDFs (gegp201-gegp207, Reprint 2026-27) and cross-checked against the exercise
pages. These chapters carry no appended answer key, so the numeric answers were
worked out from the exercise text and verified. Items that depend on the child,
on a construction the reader must carry out, or that need a figure that cannot
be resolved from the page, are marked as own / "look at your book" instead of
inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign
DEG = "&deg;"


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Congruence and the SSS condition", "1 to 8",
        do("\U0001F4D0", "Figures with the same shape and size are congruent."),
        answers((("Measurements that fix the signboard shape", key("the two arm lengths AB, BC and the angle &ang;ABC")),
                 ("Two triangles whose three sides match are congruent by the", key("SSS condition")),
                 ("&Delta;HEN &cong; &Delta;BIG. Another correct way to write it", key("&Delta;HNE &cong; &Delta;BGI")),
                 ("In rectangle ABCD, with common side BD, &Delta;ABD is congruent to", key("&Delta;CDB")),
                 ("Two congruent figures can be", key("superimposed exactly, even after a turn or flip")))),
        tip("Order matters:", "in &Delta;ABC &cong; &Delta;XYZ the first letters match (A with X), so the equal sides and angles line up correctly.")))
    s.append(card(2, "The five congruence conditions", "10 to 17",
        do("\U0001F4CF", "Decide which measurements guarantee congruence."),
        answers((("Two sides and the included angle equal", key("SAS") + " - congruent"),
                 ("Two angles and the included side equal", key("ASA") + " - congruent"),
                 ("Two angles and a non-included side equal", key("AAS") + " - congruent"),
                 ("Right angle, hypotenuse and one side equal", key("RHS") + " - congruent"),
                 ("Two sides and a non-included angle (SSA)", key("does not always guarantee congruence")))),
        tip("Why SSA fails:", "an arc from one end can cut the line at two points, giving two different triangles with the same SSA measurements.")))
    s.append(card(3, "Isosceles and equilateral triangles", "17 to 19",
        do("\U0001F53A", "Use congruence to find angles in special triangles."),
        answers((("In an isosceles triangle, the angles opposite the equal sides are", key("equal")),
                 ("If AB = AC and &ang;A = 80" + DEG + ", then &ang;B = &ang;C =", key("50" + DEG)),
                 ("Each angle of an equilateral triangle is", key("60" + DEG)),
                 ("The three angles of any triangle add up to", key("180" + DEG)))),
        tip("A neat deduction:", "because all three sides are equal, all three angles are equal; three equal angles summing to 180" + DEG + " must each be 60" + DEG + ".")))
    s.append(card(4, "Figure it Out: which pairs are congruent?", "20",
        do("\U0001F50D", "Name the condition, or say congruence is not guaranteed."),
        answers((("AB = DE, BC = EF, CA = DF", key("SSS") + " - congruent"),
                 ("AB = EF, &ang;A = &ang;E, AC = ED", key("SAS") + " - congruent"),
                 ("AB = DF, &ang;B = &ang;D = 90" + DEG + ", AC = FE", key("RHS") + " - congruent"),
                 ("&ang;A = &ang;D, &ang;B = &ang;E, AC = DF", key("AAS") + " - congruent"),
                 ("AB = DF, &ang;B = &ang;F, AC = DE", key("SSA - not necessarily congruent")))),
        tip("Check the angle's place:", "an angle counts for SAS only when it sits between the two equal sides; otherwise it is the unreliable SSA case.")))
    s.append(card(5, "More Figure it Out", "20 and 21",
        do("\U0001F9E9", "Apply congruence to the circle and square figures."),
        answers((("A is the centre of the circle and &ang;A = 120" + DEG + ", so &ang;B = &ang;C =", key("30" + DEG) + " (AB = AC are radii)"),
                 ("In square ABCD, with common side AC, &Delta;ABC is congruent to", key("&Delta;ADC")),
                 ("If &Delta;AIR &cong; &Delta;FLY, side AI corresponds to", key("FL") + " (IR to LY, AR to FY)"),
                 ("Splitting the white-square region into 6 equal pieces", own("Draw the dividing lines in your book so every piece is the same shape and size."))))))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Two numbers from their sum and difference", "1 and 2",
        do("\U0001F522", "Bigger = (sum + difference) &divide; 2; smaller = (sum &minus; difference) &divide; 2."),
        answers((("Sum = 27, Difference = 9", key("18 and 9")),
                 ("Sum = 4, Difference = 12", key("8 and &minus;4")),
                 ("Sum = 0, Difference = 10", key("5 and &minus;5")),
                 ("Sum = &minus;7, Difference = &minus;1", key("&minus;4 and &minus;3")),
                 ("Sum = &minus;7, Difference = &minus;13", key("&minus;10 and 3")))),
        tip("A quick trick:", "swapping the two numbers simply changes the sign of the difference, so one table solves both puzzles.")))
    s.append(card(2, "Multiplying integers", "26 to 34",
        do("✖️", "Like signs give a positive product, unlike signs a negative one."),
        answers((("3 &times; (&minus;2)", key("&minus;6")),
                 ("(&minus;6) &times; (&minus;3)", key("18")),
                 ("(&minus;8) &times; 4", key("&minus;32")),
                 ("(&minus;9) &times; 10", key("&minus;90")),
                 ("Given 123 &times; 456 = 56,088, then (&minus;123) &times; (&minus;456) =", key("56,088")),
                 ("and (123) &times; (&minus;456) =", key("&minus;56,088")))),
        tip("Count the minus signs:", "an even number of negative factors gives a positive product, an odd number gives a negative one.")))
    s.append(card(3, "Division and real-life integers", "35 to 38",
        do("➕", "Profit and gain are positive, loss and fall are negative."),
        answers((("14 &times; (&minus;15)", key("&minus;210")),
                 ("36 &divide; (&minus;18)", key("&minus;2")),
                 ("Room at 32" + DEG + "C cooling 5" + DEG + "C each hour, after 10 hours", key("&minus;18" + DEG + "C")),
                 ("Cement: 3,000 white bags (+" + R + "8) and 5,000 grey bags (&minus;" + R + "5)", key("a loss of " + R + "1,000")),
                 ("Grey bags = 6,400: white bags needed for no profit or loss", key("4,000 bags")))),
        tip("Model with signs:", "30 &times; 5 + 20 &times; (&minus;2) turns a word problem into one tidy integer expression.")))
    s.append(card(4, "Expressions with integers", "40 to 43",
        do("\U0001F9EE", "Multiplication is commutative, associative and distributive."),
        answers((("(&minus;5) &times; (18 + (&minus;3))", key("&minus;75")),
                 ("(&minus;2) &times; (&minus;1) &times; (&minus;5) &times; (&minus;3)", key("30")),
                 ("84 &divide; (&minus;4)", key("&minus;21")),
                 ("Temperature 8" + DEG + "C falling 5" + DEG + "C an hour, after 4 hours", key("8 + 4 &times; (&minus;5) = &minus;12" + DEG + "C")),
                 ("3 consecutive numbers with product &minus;6", key("&minus;3, &minus;2, &minus;1")),
                 ("3 consecutive numbers with product 120", key("4, 5, 6")))),
        tip("Brackets first:", "work out what is inside the brackets before multiplying, or use the distributive rule to open them.")))
    s.append(card(5, "Harder Figure it Out", "43 and 44",
        do("\U0001F9E0", "Use known products and patterns instead of long sums."),
        answers((("Increasing order of (a) &minus;1412, (b) 716, (c) 1412, (d) 370272, (e) &minus;370272, (f) 335472",
                  key("e &lt; a &lt; b &lt; c &lt; f &lt; d")),
                 ("Given (&minus;548) &times; 972 = &minus;532656, then (&minus;547) &times; 972 =", key("&minus;531684")),
                 ("207 &times; (&minus;33 + 7) = &minus;5382, so &minus;207 &times; (33 &minus; 7) =", key("&minus;5382")),
                 ("Pibs: coins of +13 and &minus;9 to make +8", key("two +13 coins and two &minus;9 coins")),
                 ("Can an item costing 1,568 pibs be paid for?", key("Yes") + " (any whole amount is possible)")))))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Tiles, bags and the HCF", "1 to 2",
        do("\U0001F9F1", "The largest equal piece that fits both numbers is their HCF."),
        answers((("Largest whole-foot square tile for a 12 ft by 16 ft room", key("4 ft") + " (HCF of 12 and 16)"),
                 ("Number of such tiles needed", key("12 tiles")),
                 ("Equal whole-kg bags for 84 kg and 108 kg of rice", key("12 kg") + " each"),
                 ("Fewest bags in all", key("16 bags")),
                 ("Longest jump landing on both 30 and 50", key("10")),
                 ("Longest jump landing on both 28 and 42", key("14")))),
        tip("Fewest means largest:", "a bigger common tile or bag means fewer of them, so we pick the highest common factor.")))
    s.append(card(2, "Finding the HCF", "53 and 54",
        do("\U0001F9EE", "Multiply the primes common to both numbers, fewest times each."),
        answers((("HCF of 24 and 180", key("12")),
                 ("HCF of 42, 75 and 24", key("3")),
                 ("HCF of 240 and 378", key("6")),
                 ("HCF of 400 and 2,500", key("100")),
                 ("HCF of 300 and 800", key("100")))),
        tip("Prime factorisation helps:", "list each number as a product of primes, then take each shared prime the smaller number of times it appears.")))
    s.append(card(3, "Finding the LCM", "55 to 57",
        do("\U0001F501", "Take each prime the greatest number of times it appears."),
        answers((("First 'idli-vada' number for 4 and 6", key("12")),
                 ("First 'idli-vada' number for 15 and 55", key("165")),
                 ("LCM of 30 and 72", key("360")),
                 ("LCM of 36 and 54", key("108")),
                 ("LCM of 105, 195 and 65", key("1,365")),
                 ("LCM of 222 and 370", key("1,110")))),
        tip("The first common multiple:", "the smallest number both counts land on together is their lowest common multiple.")))
    s.append(card(4, "HCF, LCM and their uses", "62 to 63",
        do("\U0001F517", "A handy link ties the HCF and LCM to the product."),
        answers((("HCF &times; LCM equals", key("the product of the two numbers")),
                 ("Two numbers with HCF 1 and LCM 66", key("6 and 11")),
                 ("Cows split equally through gates of 3, 5 and 7, fewer than 200", key("105 cows")),
                 ("Dog gaining 2 ft each leap on a 150 ft head start", key("75 leaps")))),
        tip("Divisible by all:", "a number sharing out evenly through 3, 5 and 7 gates must be a common multiple of 3, 5 and 7.")))
    s.append(card(5, "Mixed Figure it Out", "63 and 64",
        do("\U0001F9E9", "Pick HCF or LCM to match each situation."),
        answers((("Largest number dividing both 306 and 36", key("18")),
                 ("Smallest number divisible by 3, 4, 5, 7 but leaving remainder 10 on &divide; 11", key("2,100")),
                 ("Smallest number that is a multiple of 1, 2, 3, 4, 5, 6, 8, 9, 10", key("360")),
                 ("Cube sizes that pack a 12 cm by 18 cm by 36 cm box with no gaps", key("2 cm, 3 cm and 6 cm")),
                 ("Mahavira's sum 8/15 + 1/20 + 7/36 + 11/63 + 1/21", key("1")))),
        tip("A common denominator:", "with denominator 1260, Mahavira's five fractions add to 1260/1260, which is exactly 1.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Multiplying decimals", "68 to 73",
        do("✖️", "Multiply as whole numbers, then count the decimal places."),
        answers((("6 &times; 4 tenths", key("2.4")),
                 ("9 &times; 5 hundredths", key("0.45")),
                 ("27.34 &times; 6", key("164.04")),
                 ("4.23 &times; 3.7", key("15.651")),
                 ("0.432 &times; 0.23", key("0.09936")))),
        tip("Place the point:", "the product has as many decimal places as the two numbers have in total (here 3 + 2 = give 5).")))
    s.append(card(2, "Decimal money and measures", "73",
        do("\U0001F4B0", "Everyday decimal multiplications."),
        answers((("Cloth for 3 shirts at 1.65 m each", key("4.95 m")),
                 ("4 notebooks at " + R + "15.50 and 3 erasers at " + R + "2.75", key(R + "70.25")),
                 ("Height of 36 coins, each 1.45 mm thick", key("5.22 cm")),
                 ("Price of 2.250 kg of oranges at " + R + "56.50 per kg", key(R + "127.125")),
                 ("Profit on 50 notebooks bought at " + R + "23.60, sold at " + R + "30", key(R + "320")))),
        tip("Trailing zeroes:", "2.250 is the same as 2.25 and 56.50 the same as 56.5, so dropping the extra zero does not change the product.")))
    s.append(card(3, "When is the product small?", "73",
        do("\U0001F50D", "Multiplying by a number below 1 makes things smaller."),
        answers((("Given 18 &times; 12 = 216: 18 &times; 1.2", key("21.6")),
                 ("18 &times; 0.12", key("2.16")),
                 ("0.18 &times; 0.12", key("0.0216")),
                 ("0.018 &times; 0.012", key("0.000216")),
                 ("Of 7&times;0.6, 0.7&times;0.6, 0.7&times;6, 0.07&times;0.06, the products below 1 are", key("0.7 &times; 0.6 and 0.07 &times; 0.06")))),
        tip("Both below one:", "when both factors are between 0 and 1, the product is smaller than either of them.")))
    s.append(card(4, "Dividing decimals", "86 and 87",
        do("➗", "Divide using place value, placing the point above the ones."),
        answers((("2/5 as a decimal", key("0.4")),
                 ("13/4 as a decimal", key("3.25")),
                 ("5/8 as a decimal", key("0.625")),
                 ("1526 &divide; 4", key("381.5")),
                 ("3567 &divide; 8", key("445.875")),
                 ("Given 156 &times; 12 = 1872: 187.2 &divide; 1.2", key("156")))),
        tip("Shift the point:", "dividing by a decimal, multiply both numbers by 10, 100, ... until the divisor becomes a whole number.")))
    s.append(card(5, "Division word problems", "93 and 94",
        do("\U0001F4DD", "Share decimal amounts equally."),
        answers((("2.46 &divide; 1.5", key("1.64")),
                 ("2.46 &divide; 0.15", key("16.4")),
                 ("Side of a 12-sided regular polygon of perimeter 208.8 cm", key("17.4 cm")),
                 ("3 litres of juice shared among 8 friends", key("375 mL") + " each"),
                 ("13.5 kg of flour shared among 15 students", key("0.9 kg") + " each"),
                 ("Given 756 &divide; 36 = 21: 756 &divide; 0.36", key("2,100")))),
        tip("Same digits, moved point:", "2.46 &divide; 1.5 and 24.6 &divide; 15 give the same answer, because both numbers were scaled by 10.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The average (arithmetic mean)", "99 to 101",
        do("\U0001F4CA", "Mean = sum of the values &divide; number of values."),
        answers((("Average of 6, 2, 9, 5, 4, 6, 3, 5 bounces", key("5")),
                 ("Mean enrolment of 1555, 1670, 1750, 2013, 2040, 2126", key("1,859")),
                 ("Shreyas' group shares 30 guavas among 5", key("6 guavas each")),
                 ("Parag's group shares 30 guavas among 6", key("5 guavas each")),
                 ("Nikhil's and Sunil's running times (both total 122 s over 7 days)", key("equal averages, about 17.4 s")))),
        tip("Fair share:", "the mean is what each would get if the whole total were shared out equally.")))
    s.append(card(2, "Median and outliers", "105 to 106",
        do("⚖️", "The median is the middle value of the sorted data."),
        answers((("Median height of Poovizhi's family (118, 165, 170, 173, 175)", key("170 cm")),
                 ("Mean height of Poovizhi's family", key("160.2 cm")),
                 ("The outlier in that family", key("118 cm")),
                 ("Median height of Yaangba's family (6 values)", key("164.5 cm") + " - average of the two middle numbers"),
                 ("Poovizhi's mean once the outlier 118 is left out", key("170.75 cm")))),
        tip("When the mean misleads:", "one very low or high value (an outlier) drags the mean, but barely moves the median.")))
    s.append(card(3, "Comparing the onion prices", "102 to 112",
        do("\U0001F9C5", "Summarise data with mean and median."),
        answers((("Mean monthly price at Yahapur (total 458 over 12 months)", key("about " + R + "38.17")),
                 ("Mean monthly price at Wahapur (total 450 over 12 months)", key(R + "37.5")),
                 ("Median price at Yahapur", key(R + "37")),
                 ("Median price at Wahapur", key(R + "38.5")))),
        tip("More than one measure:", "comparing totals, means, medians and the spread together gives a fuller picture than any single number.")))
    s.append(card(4, "Statistical questions and game scores", "100 to 130",
        do("❓", "A statistical question is answered by collecting data."),
        answers((("Statistical questions among (a)-(g)", key("(a), (b), (c) and (g)")),
                 ("Average points per game for A (14, 16, 10, 10)", key("12.5")),
                 ("For C (played only 3 games), divide the total by", key("3")),
                 ("Best performer of A, B, C", key("A")),
                 ("Other section's mean height, knowing one section's is 154.2 cm", key("cannot be determined")))),
        tip("Count what was played:", "C's mean uses only the 3 games actually played; a 'did not play' is not a score of 0.")))
    s.append(card(5, "Comparing groups", "113 and 130",
        do("\U0001F4CF", "Mean and median describe two groups side by side."),
        answers((("Sumo wrestlers (mean about 240 kg) are heavier than ballet dancers (about 42 kg) by about", key("6 times")),
                 ("Group 1 GK marks: mean", key("73") + ", median " + key("78.5")),
                 ("Group 2 GK marks: mean", key("about 75.7") + ", median " + key("79")))),
        tip("Mean versus median:", "when the two are close the data is fairly even; a gap between them points to an outlier pulling the mean.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The perpendicular bisector", "137 to 140",
        do("\U0001F4D0", "Points equally far from X and Y lie on its perpendicular bisector."),
        answers((("Where the joining line AB meets segment XY", key("at its midpoint")),
                 ("The angle AB makes with XY", key("90" + DEG)),
                 ("A point the same distance from X and Y lies on", key("the perpendicular bisector of XY")),
                 ("Constructing it with ruler and compass", own("Draw equal arcs from X and Y above and below XY and join the two crossing points.")))),
        tip("Congruence proves it:", "the two triangles formed are congruent, so OX = OY and the equal angles at O are each 90" + DEG + ".")))
    s.append(card(2, "Constructing angles", "141 to 153",
        do("\U0001F4CF", "Bisecting halves an angle; 60" + DEG + " comes from an equilateral triangle."),
        answers((("Each angle when 360" + DEG + " is split into 8 equal parts", key("45" + DEG)),
                 ("A 45" + DEG + " angle is made by bisecting a", key("90" + DEG + " angle")),
                 ("A 30" + DEG + " angle by bisecting a", key("60" + DEG + " angle") + "; 15" + DEG + " by bisecting 30" + DEG),
                 ("A 60" + DEG + " angle comes from constructing an", key("equilateral triangle")),
                 ("Can a 65.5" + DEG + " angle be made by these bisections?", key("No")))),
        tip("Only halving and 60s:", "ruler-and-compass bisection makes 90, 60, 45, 30, 22.5, 15 ... degrees, but not 65.5" + DEG + ".")))
    s.append(card(3, "Hexagons and angles round a point", "151 to 153",
        do("\U0001F53B", "Angles meeting at a point add up to 360" + DEG + "."),
        answers((("Six equilateral-triangle corners meeting at a point total", key("360" + DEG) + " (6 &times; 60" + DEG + ")"),
                 ("Each interior angle of a regular hexagon", key("120" + DEG) + " (60" + DEG + " + 60" + DEG + ")"),
                 ("Gap angle when 40" + DEG + "+60" + DEG + "+50" + DEG + "+30" + DEG + "+40" + DEG + "+90" + DEG + " are placed round a point", key("50" + DEG)),
                 ("So does the 70" + DEG + " angle fit that gap?", key("No") + " - the gap is only 50" + DEG))),
        tip("Why six triangles work:", "each equilateral angle is 60" + DEG + ", and six of them fill exactly the 360" + DEG + " around the centre with no gap.")))
    s.append(card(4, "Tiling a grid", "157 to 159",
        do("\U0001F9F1", "A 2 &times; 1 tile covers two unit squares at a time."),
        answers((("Can a 4 &times; 6 grid be tiled with 2 &times; 1 tiles?", key("Yes")),
                 ("Can a 4 &times; 7 grid be tiled?", key("Yes") + " - one side is even"),
                 ("Can a 5 &times; 7 grid be tiled?", key("No") + " - 35 squares is odd"),
                 ("A grid with both sides odd is", key("not tileable")))),
        tip("Even area is needed:", "each tile covers 2 squares, so a grid with an odd number of unit squares can never be tiled.")))
    s.append(card(5, "Colours and whole-plane tiling", "159 to 161",
        do("⚫", "Colour the grid like a chessboard to test tiling."),
        answers((("A 5 &times; 3 grid with one square removed tiles only when the removed square is", key("of the colour that appears 8 times")),
                 ("Fig. 6.14 has 8 white and 6 black squares, so it is", key("not tileable")),
                 ("Regular polygons that tile the whole plane", key("triangle, square and hexagon")),
                 ("Making the ruler-and-compass designs", own("Construct them in your book using perpendicular bisectors, 60" + DEG + " and copied angles.")))),
        tip("Equal colours:", "every 2 &times; 1 tile covers one black and one white square, so a tileable region needs equal numbers of each.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Equations and the matchstick pattern", "166 to 170",
        do("\U0001F9EE", "An equation balances; do the same to both sides."),
        answers((("Position using 99 sticks, where position n needs 2n + 1", key("n = 49")),
                 ("Can an arrangement use exactly 200 sticks?", key("No") + " - 2n + 1 = 200 has no whole-number answer"),
                 ("Solve 3x &minus; 10 = 35", key("x = 15")),
                 ("Solve 3u &minus; 7 = 2u + 3", key("u = 10")),
                 ("Solve u &divide; 15 = 6", key("u = 90")),
                 ("Solve 5s = 3s", key("s = 0")))),
        tip("Keep it balanced:", "adding, subtracting, multiplying or dividing by the same number on both sides keeps LHS = RHS.")))
    s.append(card(2, "Word problems into equations", "175 to 178",
        do("\U0001F4DD", "Name the unknown, build the equation, then solve."),
        answers((("Friends Madhubanti can invite (25p + 50 = 500, p includes 5 family)", key("13 friends")),
                 ("Months until Jahnavi (4000 + 650m) and Sunita (5050 + 500m) are equal", key("7 months")),
                 ("Riyaz's trick: final answer 24 came from the number", key("7")),
                 ("Ramesh and Suresh share 60 marbles, Ramesh 30 more", key("Ramesh 45, Suresh 15")))),
        tip("Collect the unknown:", "move all the letter terms to one side and the plain numbers to the other, then divide.")))
    s.append(card(3, "Solving equations", "185",
        do("⚖️", "Find the value that makes both sides equal."),
        answers((("2y = 60", key("y = 30")),
                 ("&minus;8 = 5x &minus; 3", key("x = &minus;1")),
                 ("13 &minus; z = 8", key("z = 5")),
                 ("k + 8 = 12 &minus; k", key("k = 2")),
                 ("3n = 10 + n", key("n = 5")),
                 ("Given 4k + 1 = 13: then 8k + 2 =", key("26") + ", and 4k &minus; 1 = " + key("11")))),
        tip("Check your answer:", "put the value back into the equation and make sure the two sides really do match.")))
    s.append(card(4, "More word problems", "185 to 188",
        do("\U0001F9E0", "Translate each story into one equation."),
        answers((("A brick weighs 1 kg more than half its weight", key("2 kg")),
                 ("A giraffe is 2.5 m more than half its height", key("5 m")),
                 ("Taxi: 800 + 20k = 2200 kilometres travelled", key("70 km")),
                 ("Juice is " + R + "15 less than a milkshake; 4 juices + 7 milkshakes = " + R + "600", key("juice " + R + "45, milkshake " + R + "60")),
                 ("28 heads and 80 feet of children and donkeys", key("12 donkeys, 16 children")),
                 ("Bakhshali: shares are a, 2a, 6a, 24a totalling 132; first person gets", key(R + "4")))),
        tip("Two unknowns, one letter:", "write the second quantity in terms of the first (like Ramesh = y + 30) so one equation is enough.")))
    s.append(card(5, "Solve, and mend the mistake", "181 to 188",
        do("\U0001F527", "Solve carefully; a wrong sign gives a wrong answer."),
        answers((("5(r + 2) = 10", key("r = 0")),
                 ("2(x &minus; 4) = &minus;16", key("x = &minus;4")),
                 ("2(7 &minus; 2n) = &minus;6", key("n = 5")),
                 ("6(x &minus; 1) = 2(x &minus; 1) &minus; 4", key("x = 0")),
                 ("Brahmagupta's rule x = (D &minus; B)/(A &minus; C): solve 2x + 3 = 4x + 5", key("x = &minus;1")),
                 ("'Mind the mistake': 4x + 6 = 10 correctly gives", key("x = 1") + " (subtract 6, not add)"))),
        tip("Move, don't drop:", "a term taken from one side reappears on the other with the opposite sign - 4x + 6 = 10 becomes 4x = 10 &minus; 6.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Geometric Twins.pdf",
         title="Geometric Twins", unit="Ganita Prakash II &middot; Congruence", build=ch1),
    dict(number=2, file="02 - Operations with Integers.pdf",
         title="Operations with Integers", unit="Ganita Prakash II &middot; Integers", build=ch2),
    dict(number=3, file="03 - Finding Common Ground.pdf",
         title="Finding Common Ground", unit="Ganita Prakash II &middot; HCF and LCM", build=ch3),
    dict(number=4, file="04 - Another Peek Beyond the Point.pdf",
         title="Another Peek Beyond the Point", unit="Ganita Prakash II &middot; Decimals", build=ch4),
    dict(number=5, file="05 - Connecting the Dots….pdf",
         title="Connecting the Dots…", unit="Ganita Prakash II &middot; Data Handling", build=ch5),
    dict(number=6, file="06 - Constructions and Tilings.pdf",
         title="Constructions and Tilings", unit="Ganita Prakash II &middot; Constructions", build=ch6),
    dict(number=7, file="07 - Finding the Unknown.pdf",
         title="Finding the Unknown", unit="Ganita Prakash II &middot; Algebra", build=ch7),
]
