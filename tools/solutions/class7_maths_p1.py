"""Class 7 Maths "Ganita Prakash Part I" (English): illustrated solution cards.

Same house style as the Class 6 Maths module (class6_maths). Every answer is
read from the official NCERT chapter PDFs (gegp101-gegp108, Reprint 2026-27),
most of which carry an appended "Chapter - SOLUTIONS" answer key; answers were
cross-checked against the exercise pages. Items that depend on the child, on a
construction the reader must carry out, or that have many valid answers are
marked as own / "look at your book" instead of inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Lakhs, place value and number names", "2 to 5",
        do("\U0001F522", "Read and write large numbers in the Indian system."),
        answers((("Largest 3-digit / smallest 4-digit number", key("999 / 1,000")),
                 ("Largest 5-digit / smallest 6-digit number", key("99,999 / 1,00,000 (one lakh)")),
                 ("How much less than a lakh is 75,000?", key("25,000") + " less"),
                 ("How much more than a lakh is 1,06,000?", key("6,000") + " more"),
                 ("3,00,600 in words", key("Three lakh six hundred")),
                 ("'One lakh twenty three thousand four hundred fifty six' in figures", key("1,23,456")))),
        tip("Indian commas:", "after the first three digits from the right, commas come every two digits - thousands, then lakhs, then crores.")))
    s.append(card(2, "The Land of Tens calculators", "5 to 7",
        do("\U0001F9EE", "Count how many button presses build each number."),
        answers((("+1000 button: presses to reach one lakh", key("100")),
                 ("How many thousands make one lakh?", key("100")),
                 ("+10 button: presses to reach one lakh", key("10,000")),
                 ("+100 button: presses to reach one lakh", key("1,000")),
                 ("How many hundreds make ten thousand?", key("100")),
                 ("Fewest clicks to build a number equals", key("the sum of its digits")))),
        tip("Why the digit sum:", "the fewest-clicks way uses each place-value button as many times as that digit, so the clicks add up to the digit sum.")))
    s.append(card(3, "Crores, and the Indian and American systems", "8 and 9",
        do("\U0001F310", "Count the zeroes and compare the two naming systems."),
        answers((("1 lakh / 1 crore has how many zeroes?", key("5 / 7")),
                 ("1 million / 1 arab has how many zeroes?", key("6 / 9") + " (1 arab = 1 billion)"),
                 ("Zeroes in a thousand lakh / a hundred thousand", key("8 / 5")),
                 ("30 thousand ___ 3 lakhs", key("<")),
                 ("500 lakhs ___ 5 million", key(">") + " (500 lakh = 5 crore = 50 million)"),
                 ("640 crore ___ 60 billion", key("<") + " (640 crore = 6.4 billion)"))),
        tip("Two groupings:", "the Indian system groups digits 3-2-2-2 (thousand, lakh, crore); the American system groups them 3-3-3 (thousand, million, billion).")))
    s.append(card(4, "Approximation and nearest neighbours", "11 to 13",
        do("\U0001F4CD", "Round large numbers and read the city table."),
        answers((("Nearest thousand / lakh / crore of 3,87,69,957", key("3,87,70,000 / 3,88,00,000 / 4,00,00,000")),
                 ("Exact value of 4,63,128 + 4,19,682", key("8,82,810")),
                 ("Exact value of 14,63,128 &minus; 4,90,020", key("9,73,108")),
                 ("Which city grew the most from 2001 to 2011?", key("Bengaluru") + " (by 41,24,644)"),
                 ("Cities whose population almost doubled", key("Bengaluru, Hyderabad, Surat, Vadodara")))),
        tip("Rounding both ways:", "round up (750 sweets for 732 people) or round down (about " + R + "450 for " + R + "470) depending on what the situation needs.")))
    s.append(card(5, "Patterns in products and number puzzles", "14 to 21",
        do("✖️", "Use shortcuts and digit patterns on large numbers."),
        answers((("Why is &times;5 the same as &divide;2 then &times;10?", key("5 = 10 &divide; 2")),
                 ("Digits in a product: most is the sum of the two lengths,", key("the least is one less")),
                 ("Largest 10-digit multiple of 5 using 0-9 once", key("98,76,54,32,10")),
                 ("Smallest 10-digit even number using 0-9 once", key("1,02,34,56,798")),
                 ("7-digit number name with the most letters", key("77,77,777") + " (60 letters)"),
                 ("How many lakhs make one billion?", key("10,000")))),
        tip("Build from the ends:", "to make the biggest number put the largest digits in the highest places; a multiple of 5 must end in 0 or 5.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Reading and comparing expressions", "24 to 26",
        do("\U0001F7F0", "Make both sides equal, then order the expressions."),
        answers((("13 + 4 = ___ + 6", fill("11")),
                 ("22 + ___ = 6 &times; 5", fill("8")),
                 ("8 &times; ___ = 64 &divide; 2", fill("4")),
                 ("Ascending order of 67&minus;19, 67&minus;20, 35+25, 5&times;11, 120&divide;3",
                  key("120&divide;3 &lt; 67&minus;20 &lt; 67&minus;19 &lt; 5&times;11 &lt; 35+25")),
                 ("245 + 289 ___ 246 + 285", key(">")),
                 ("273 &minus; 145 ___ 272 &minus; 144", key("=")))),
        tip("Compare by reasoning:", "you can often tell which side is bigger by seeing how each number changed, without working out the values.")))
    s.append(card(2, "Brackets and terms", "27 to 33",
        do("\U0001F9EE", "Brackets first; otherwise split the expression into terms."),
        answers((("Value of 30 + (5 &times; 4)", key("50")),
                 ("Irfan's change: 100 &minus; (15 + 56)", key(R + "29")),
                 ("Terms of 83 &minus; 14 (a subtraction becomes + the inverse)", key("83 and &minus;14")),
                 ("Ruby's 6 &times; 5 + 3 means", key("3 more than 6&times;5 = 33 students")),
                 ("Teacher calls '4': Ruby writes", key("8 &times; 4 + 1")),
                 ("28 &minus; 7 + 8 / 39 &minus; 2&times;6 + 11", key("29 / 38")))),
        tip("What a term is:", "terms are the parts added together; a product like 5&times;4 is one term, worked out before the terms are added.")))
    s.append(card(3, "Removing brackets", "35 to 38",
        do("➖", "A minus sign in front of a bracket flips every sign inside."),
        answers((("200 &minus; (40 + 3) without brackets", key("200 &minus; 40 &minus; 3")),
                 ("500 &minus; (250 &minus; 100) without brackets", key("500 &minus; 250 + 100")),
                 ("Add brackets: 34 &minus; 9 + 12 = 13", key("34 &minus; (9 + 12)")),
                 ("Add brackets: 56 &minus; 14 &minus; 8 = 34", key("(56 &minus; 14) &minus; 8")),
                 ("Which equal 14 + (12+10)? [14&minus;(12+10), 14&minus;(&minus;12&minus;10)]", key("14 &minus; (&minus;12 &minus; 10)")),
                 ("73 &minus; 14 + 1 equals 73 + (&minus;14 + 1)?", key("Yes")))),
        tip("Think, don't memorise:", "removing a bracket after a minus means you were taking away the whole bracket, so each part inside changes sign.")))
    s.append(card(4, "The distributive property", "39 to 42",
        do("✖️", "Multiplying a sum means multiplying each term."),
        answers((("2 &times; (43 + 24) equals", key("2&times;43 + 2&times;24")),
                 ("4 &times; 5 + 3 &times; 5 equals", key("(4 + 3) &times; 5 = 35")),
                 ("97 &times; 25 using (100 &minus; 3) &times; 25", key("2,425")),
                 ("95 &times; 8 using (100 &minus; 5) &times; 8", key("760")),
                 ("3 &times; (5 + 8) = 3&times;5 + 3 &times; ___", fill("8")),
                 ("5 &times; (9 &minus; 2) = 5&times;9 &minus; 5 &times; ___", fill("2")))),
        tip("A handy shortcut:", "writing 97 as 100 &minus; 3 turns a hard multiplication into two easy ones, which is quicker to do in your head.")))
    s.append(card(5, "Expressions from stories", "42 to 44",
        do("\U0001F4DD", "Turn each situation into an expression, then find its value."),
        answers((("Mangoes in a week: 7 &times; (9 + 11)", key("140 kg")),
                 ("Binu's yearly saving: 12&times;20000 &minus; 12&times;12000", key(R + "96,000")),
                 ("Snail on a 10 cm post (up 3, slips 2 each day)", key("8 days")),
                 ("Melvin's stories in 8 weeks (reads 5 days a week)", key("40") + " - matches (7&minus;2)&times;8"),
                 ("Metro: four adults + three children at " + R + "40 / " + R + "20", key(R + "220")))),
        tip("Read before you solve:", "writing the expression first, with brackets where the story needs them, keeps the order of operations correct.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Tenths: splitting a unit into ten", "47 to 52",
        do("\U0001F4CF", "A tenth is one of ten equal parts of a unit."),
        answers((("Length 2 7/10 cm means", key("2 cm and 7 tenths") + " = 2.7 cm"),
                 ("10 one-tenths make", key("1 unit")),
                 ("Honeybee total: 2 3/10 + 5 4/10 + 7 5/10 units", key("15 2/10")),
                 ("Shylaja's finger: 12 4/10 &minus; 6 7/10 units", key("5 7/10")),
                 ("Danio 2 4/10 cm and Goby 9/10 cm differ by", key("1 5/10 cm")))),
        tip("Carrying tenths:", "13 one-tenths is 1 unit and 3 one-tenths, just as 13 ones is 1 ten and 3 ones.")))
    s.append(card(2, "Hundredths and the decimal point", "53 to 64",
        do("\U0001F522", "A point separates whole units from the fractional part."),
        answers((("100 one-hundredths make / 10 one-hundredths make", key("1 unit / 1 tenth")),
                 ("70.5 is read as", key("seventy point five")),
                 ("7.05 is read as", key("seven point zero five")),
                 ("0.274 is read as", key("zero point two seven four")),
                 ("234 tenths / 234 hundredths in decimal form", key("23.4 / 2.34")),
                 ("105 tenths in decimal form", key("10.5")))),
        tip("Place value extends:", "each place is ten times smaller than the one to its left, so tenths, hundredths and thousandths follow the ones.")))
    s.append(card(3, "Units of measurement", "64 to 69",
        do("\U0001F4CF", "Decimals make unit conversions easy."),
        answers((("70 mm / 134 mm in cm", key("7.0 cm / 13.4 cm")),
                 ("0.9 cm in mm", key("9 mm")),
                 ("36 cm / 325 cm in metres", key("0.36 m / 3.25 m")),
                 ("2.07 m in cm", key("207 cm")),
                 ("465 g / 1560 g in kg", key("0.465 kg / 1.56 kg")),
                 ("75 paise / 250 paise in rupees", key(R + "0.75 / " + R + "2.50")))),
        tip("Why ten matters:", "because 10 mm = 1 cm, 100 cm = 1 m and 1000 g = 1 kg, each conversion just shifts the decimal point.")))
    s.append(card(4, "Comparing and locating decimals", "70 to 73",
        do("⚖️", "Compare digit by digit from the biggest place value."),
        answers((("Are 0.2, 0.20 and 0.200 equal?", key("Yes") + " - all are 2 tenths"),
                 ("Smallest of 0.2, 0.02, 0.002", key("0.002")),
                 ("Greater: 1.23 or 1.32 / 3.81 or 13.800", key("1.32 / 13.800")),
                 ("Greater: 1.009 or 1.090", key("1.090")),
                 ("Closest to 1.09 among 0.9, 1.1, 1.01, 1.11", key("1.1")),
                 ("Closest to 4 among 3.56, 3.65, 3.099", key("3.65")))),
        tip("Zeros on the right:", "adding zeros after the last decimal digit does not change the value, so 0.2 = 0.20 = 0.200.")))
    s.append(card(5, "Adding, subtracting and converting", "75 to 80",
        do("➕", "Line up the decimal points, then add or subtract."),
        answers((("2.15 + 5.26 / 29.19 + 9.91", key("7.41 / 39.10")),
                 ("17 &minus; 16.198 / 9.9 &minus; 9.09", key("0.802 / 0.81")),
                 ("1/2 / 3/4 / 1/5 as decimals", key("0.5 / 0.75 / 0.2")),
                 ("Mahi's shopping: 0.25+0.3+0.5+0.2+0.05 kg", key("1.3 kg")),
                 ("Tinku: 35.75 kg then 34.50 kg", key("lost 1.25 kg")),
                 ("Insurance at 45 paise for 1 lakh people", key(R + "45,000")))),
        tip("Keep points aligned:", "write the numbers so the decimal points line up; then the ordinary addition and subtraction steps work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Letter-numbers and formulas", "82 to 84",
        do("\U0001F524", "A letter can stand for a number in a relationship."),
        answers((("Shabnam is 3 years older than Aftab: s =", key("a + 3")),
                 ("If Aftab is 23, Shabnam's age", key("26")),
                 ("Matchsticks for n L-shapes (2 sticks each)", key("2n")),
                 ("Perimeter of a regular pentagon / hexagon with side a", key("5a / 6a")),
                 ("Munirathna joins a pipe of length k to a 20 m pipe", key("(20 + k) m")),
                 ("Cost of 8 coconuts (" + R + "35) and 9 kg jaggery (" + R + "60)", key(R + "820")))),
        tip("Why use letters:", "a letter-number lets one short formula describe the relationship for every value at once.")))
    s.append(card(2, "Writing and evaluating expressions", "84 to 87",
        do("\U0001F9EE", "Build the expression, then put numbers in for the letters."),
        answers((("Grind y kg: 10 s to start, 8 s per kg", key("10 + 8 &times; y")),
                 ("'5 more than a number' / '4 less than a number'", key("d + 5 / d &minus; 4")),
                 ("'2 less than 13 times a number'", key("13d &minus; 2")),
                 ("'13 less than 2 times a number'", key("2d &minus; 13")),
                 ("Value of 5m + 3 when m = 2", key("13")),
                 ("Krithika's total: 8 notes of 100, 4 of 20, z of 5", key("880 + 5z")))),
        tip("A letter times a number:", "we write 5 &times; m simply as 5m - number first, then the letter.")))
    s.append(card(3, "Simplifying and like terms", "88 to 94",
        do("✖️", "Only like terms (same letter) can be added together."),
        answers((("Perimeter of a rectangle l + b + l + b simplifies to", key("2l + 2b")),
                 ("5c + 3c + 10c", key("18c")),
                 ("Can 18c + 11d be simplified?", key("No") + " - unlike terms"),
                 ("(40x + 75y) &minus; (6x + 10y)", key("34x + 65y")),
                 ("Correct simplest form of 6(p + 2)", key("6p + 12")),
                 ("Correct simplest form of (4x + 3y) &minus; (3x + 4y)", key("x &minus; y")))),
        tip("Like and unlike:", "3a and 2b stay apart because they count different things; 5c and 3c both count c, so they join into 8c.")))
    s.append(card(4, "Finding patterns with algebra", "95 to 101",
        do("\U0001F50D", "A letter captures a rule that holds for every case."),
        answers((("Number machine 'twice the first minus the second'", key("2a &minus; b")),
                 ("Saree border: Design C appears at position", key("3n") + " (B at 3n&minus;1, A at 3n&minus;2)"),
                 ("Design at position 99 / 122 / 148", key("C / B / A")),
                 ("Both diagonal sums of a calendar 2&times;2 square", key("2a + 8") + " (equal)"),
                 ("Matchsticks for Step y of the triangle pattern", key("2y + 1")),
                 ("Plus-shape sum compared with its centre a", key("5a") + " (5 times the centre)"))),
        tip("Algebra as proof:", "writing the numbers in terms of one letter shows a pattern must hold for every case, not just the ones you tried.")))
    s.append(card(5, "Pattern word problems", "102 to 105",
        do("\U0001F3AF", "Match each situation to the right expression."),
        answers((("Jowar roti " + R + "30, pulao " + R + "20: earnings for x and y plates", key("30x + 20y")),
                 ("Flags for p champak-only, q marigold-only, r both buyers", key("p + q + r")),
                 ("Snail up u, down d, for 10 days and nights", key("10(u &minus; d)")),
                 ("Radha cycles 5 km/day, +z km each week, after 3 weeks", key("105 + 21z km")),
                 ("Rope folded r times then cut: pieces", key("r + 2")),
                 ("Matchsticks for w squares in a row", key("3w + 1")))),
        tip("Describe, then write:", "say the rule in plain words first; the algebra then follows the words step by step.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "When two lines intersect", "107 and 108",
        do("✖️", "Two crossing lines make four angles with a pattern."),
        answers((("Two straight lines can intersect at most at", key("one point")),
                 ("Angles formed when two lines cross", key("four")),
                 ("Vertically opposite angles are", key("equal")),
                 ("A linear pair (two adjacent angles) adds up to", key("180&deg;")),
                 ("If one angle is 120&deg;, the other three are", key("60&deg;, 120&deg;, 60&deg;")),
                 ("Perpendicular lines meet so that each angle is", key("90&deg;")))),
        tip("A short proof:", "since each straight line gives 180&deg;, the opposite angles must match - this reasoning is a proof, not just a measurement.")))
    s.append(card(2, "Parallel lines and transversals", "109 to 116",
        do("\U0001F6E4️", "A transversal crosses two lines and makes eight angles."),
        answers((("Parallel lines on a plane", key("never meet, however far extended")),
                 ("Angles a transversal makes with two lines", key("8") + " (at most 4 distinct)"),
                 ("Corresponding angles equal means the lines are", key("parallel")),
                 ("Marking for parallel lines / perpendicular lines", key("arrow heads / a small square")),
                 ("Horizontal folds of a square sheet give parallel lines numbering", key("2n + 1 after n folds")))),
        tip("Test for parallel:", "if the corresponding angles a transversal makes are equal, the two lines are parallel - and the other way round too.")))
    s.append(card(3, "Corresponding, alternate and interior angles", "116 to 122",
        do("\U0001F4D0", "With parallel lines these angle pairs follow fixed rules."),
        answers((("Corresponding angles (parallel lines) are", key("equal")),
                 ("Alternate angles (parallel lines) are", key("equal")),
                 ("Interior angles on the same side add up to", key("180&deg;")),
                 ("If one angle is 135&deg;, its three equal partners are", key("135&deg;") + " and the rest 45&deg;"),
                 ("Fig 5.29: &ang;CAB, &ang;ABC, &ang;BCD", key("55&deg;, 60&deg;, 120&deg;")))),
        tip("Chain the rules:", "find one angle, then step to the next using corresponding, vertically opposite or linear-pair facts.")))
    s.append(card(4, "Finding the marked angles", "123 to 125",
        do("\U0001F50D", "Use the angle rules to read each marked angle."),
        answers((("a / b / c / d", key("48&deg; / 52&deg; / 81&deg; / 99&deg;")),
                 ("e / f / g", key("69&deg; / 48&deg; / 122&deg;")),
                 ("h / i / j", key("75&deg; / 54&deg; / 97&deg;")),
                 ("The four 'find a' answers", key("138&deg;, 118&deg;, 105&deg;, 23&deg;")),
                 ("&ang;GEH / &ang;HEF / &ang;FED", key("45&deg; / 57&deg; / 78&deg;")),
                 ("&ang;NOP (Fig 5.35)", key("108&deg;")))),
        tip("Add a helper line:", "drawing a line parallel to the given ones through a point often splits a tricky angle into two easy ones.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Arrangements and parity", "128 to 131",
        do("\U0001F522", "Even numbers pair up; odd numbers have one left over."),
        answers((("Largest number possible in a group of 8 (taller-in-front rule)", key("7")),
                 ("even + even / odd + odd", key("even / even")),
                 ("even + odd", key("odd")),
                 ("even &minus; odd / odd &minus; even", key("odd / odd")),
                 ("Sum of 8 odd numbers", key("even")),
                 ("Sum of an odd number of odd numbers", key("odd")))),
        tip("Parity:", "parity means being even or odd; pairing dots up is a picture-proof of why odd + odd is always even.")))
    s.append(card(2, "Formulas and number grids", "131 to 137",
        do("\U0001F9EE", "Letters give the nth even or odd number, and fill grids."),
        answers((("Formula for the nth even number / nth odd number", key("2n / 2n &minus; 1")),
                 ("The 100th odd number", key("199")),
                 ("A grid has an odd number of squares only when", key("both sides are odd")),
                 ("Parity of 27&times;13 / 42&times;78", key("odd / even")),
                 ("Magic sum of a 1-9 magic square, and its centre", key("15, centre 5")),
                 ("An expression that is always odd", key("2n + 1")))),
        tip("Odd from even:", "every odd number is one less than an even number, so the nth odd number is 2n &minus; 1.")))
    s.append(card(3, "Magic squares and Virah&#257;nka numbers", "137 to 142",
        do("\U0001FA84", "Rows, columns and diagonals of a magic square share one sum."),
        answers((("Row / column / diagonal sum with centre m", key("3m")),
                 ("Magic square with centre 25 has magic sum", key("75")),
                 ("The Virah&#257;nka (Fibonacci) sequence", key("1, 2, 3, 5, 8, 13, 21, 34, 55, ...")),
                 ("Rule for the next Virah&#257;nka number", key("add the two before it")),
                 ("Number after 55", key("89")),
                 ("Ways Angaan climbs 8 steps (1 or 2 at a time)", key("34")))),
        tip("Poetry and maths:", "the Virah&#257;nka numbers count the rhythms of 1- and 2-beat syllables, which is why climbing stairs gives the same sequence.")))
    s.append(card(4, "Cryptarithms and more parity", "143 to 145",
        do("\U0001F5A9", "Each letter stands for one digit; parity settles the rest."),
        answers((("T + T + T = UT gives", key("T = 5, so UT = 15")),
                 ("UT + TA = TAT gives", key("U = 9, T = 1, A = 0")),
                 ("A bulb toggled 77 times (starting ON) ends", key("OFF")),
                 ("Parity of the sum 1 + 2 + ... + 100", key("even")),
                 ("Parity of the 20th Virah&#257;nka number", key("even")),
                 ("Lakpa's " + R + "205 from odd+odd+even coin counts is", key("a mistake") + " - the total must be even"))),
        tip("Think parity first:", "an odd number of toggles leaves the switch flipped, and odd+odd+even is always even, so " + R + "205 is impossible.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Constructing triangles with a compass", "147 to 151",
        do("\U0001F4D0", "Arcs of the right radius pin down the third vertex."),
        answers((("Triangle with all sides equal is", key("equilateral")),
                 ("Triangle with two equal sides is", key("isosceles")),
                 ("Triangle with three different sides is", key("scalene")),
                 ("To place C for sides 4, 5, 6 cm: draw arcs of radius", key("5 cm from A and 6 cm from B")),
                 ("The third vertex is where", key("the two arcs cross")))),
        own("Construct the triangles (4,4,6), (3,4,5), (1,5,5), (4,6,8) and (3.5,3.5,3.5) cm with ruler and compass, following the arc method on page 149.")))
    s.append(card(2, "The triangle inequality", "152 to 159",
        do("\U0001F4CF", "A triangle needs each side shorter than the other two together."),
        answers((("Rule for three sides to form a triangle", key("each side < sum of the other two")),
                 ("Possible? 2,2,5 / 3,4,6 / 2,4,8", key("No / Yes / No")),
                 ("Possible? 5,5,8 / 10,20,25 / 10,20,35", key("Yes / Yes / No")),
                 ("Possible? 24,26,28", key("Yes")),
                 ("Possible? 1,100,100 / 3,6,9 / 1,1,5 / 5,10,12", key("Yes / No / No / Yes")))),
        tip("The quick check:", "compare the longest side with the sum of the other two; the direct path must be shorter than the way round.")))
    s.append(card(3, "Angles and the existence of triangles", "161 to 166",
        do("\U0001F4D0", "Given angles also decide whether a triangle can exist."),
        answers((("Two sides and included angle: no triangle if the angle is", key("180&deg; or more")),
                 ("Two angles and a side: a triangle exists only if the angles' sum is", key("less than 180&deg;")),
                 ("Angles of a triangle? 35&deg;,150&deg; / 70&deg;,30&deg;", key("No / Yes")),
                 ("Angles of a triangle? 90&deg;,85&deg; / 50&deg;,150&deg;", key("Yes / No")),
                 ("Third angle for 36&deg;,72&deg; / 90&deg;,30&deg;", key("72&deg; / 60&deg;")),
                 ("If &ang;B = &ang;C and &ang;A = 50&deg;", key("&ang;B = &ang;C = 65&deg;")))),
        tip("Angle sum does it:", "because the three angles total 180&deg;, two angles that already reach 180&deg; leave nothing for the third.")))
    s.append(card(4, "Angle sum, exterior angles and altitudes", "165 to 170",
        do("\U0001F4D0", "Key facts that every triangle obeys."),
        answers((("The three angles of any triangle add up to", key("180&deg;")),
                 ("An exterior angle equals", key("the sum of the two opposite interior angles")),
                 ("If &ang;A = 50&deg; and &ang;B = 60&deg;, exterior &ang;ACD", key("110&deg;")),
                 ("An altitude is a line from a vertex that is", key("perpendicular to the opposite side")),
                 ("A triangle where a side is also an altitude is", key("right-angled")),
                 ("Types by angles", key("acute, right, obtuse")))),
        own("Construct the altitude from A in a triangle with BC = 5, AB = 6, CA = 5 cm using a ruler and set square, and check the angle-sum fact by measuring.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Multiplying fractions", "174 to 182",
        do("✖️", "Multiply the tops together and the bottoms together."),
        answers((("Rule: a/b &times; c/d", key("(a&times;c)/(b&times;d)")),
                 ("7 &times; 3/5 / 4 &times; 1/3", key("4 1/5 / 1 1/3")),
                 ("9/7 &times; 6 / 13/11 &times; 6", key("7 5/7 / 7 1/11")),
                 ("1/2 &times; 1/4 / 2/3 &times; 4/5", key("1/8 / 8/15")),
                 ("5/12 &times; 7/18", key("35/216")),
                 ("Area of a rectangle with fractional sides equals", key("the product of the sides")))),
        tip("Brahmagupta's rule:", "multiply numerators and denominators; this matches the area of a rectangle whose sides are the two fractions.")))
    s.append(card(2, "Cancelling and comparing", "182 to 186",
        do("\U0001F9EE", "Cancel common factors first, then multiply."),
        answers((("12/7 &times; 5/24 in lowest form", key("5/14")),
                 ("14/15 &times; 25/42 in lowest form", key("5/9")),
                 ("Area of a 3 3/4 ft by 9 3/5 ft rectangle", key("36 sq ft")),
                 ("Four saplings 3/4 m apart: first to last", key("2 1/4 m")),
                 ("Heavier: 12/15 of 500 g or 3/20 of 4 kg?", key("3/20 of 4 kg") + " (600 g vs 400 g)"),
                 ("Multiplying by a number between 0 and 1 makes the product", key("smaller than the other number")))),
        tip("Cancel early:", "dividing top and bottom by a common factor before multiplying keeps the numbers small and the answer in lowest terms.")))
    s.append(card(3, "Dividing fractions", "186 to 191",
        do("➗", "To divide, multiply by the reciprocal of the divisor."),
        answers((("Rule: a/b &divide; c/d", key("a/b &times; d/c")),
                 ("Reciprocal of 3/5, and 1 &divide; 2/3", key("5/3, and 3/2")),
                 ("6 &divide; 1/4 / 4/3 &divide; 3/4", key("24 / 16/9")),
                 ("3 &divide; 7/9 / 8/2 &divide; 4/15", key("27/7 / 15")),
                 ("Milk per cup: 1/4 litre shared in 5 cups", key("1/20 litre")),
                 ("Four fountains fill 1+2+4+5 = 12 times a day, so together take", key("1/12 day")))),
        tip("Why reciprocal:", "dividing by 2/3 asks 'how many 2/3 fit in', which is the same as multiplying by its flip, 3/2.")))
    s.append(card(4, "Fraction word problems", "196 to 198",
        do("\U0001F4DD", "Pick multiply or divide to fit each story."),
        answers((("8 m of lace, 1/4 m per bag: bags", key("32") + " (8 &divide; 1/4)"),
                 ("5 kg flour, 1/6 kg per loaf: loaves", key("30")),
                 ("400-page novel, read 1/5 then 3/10: pages left", key("200")),
                 ("A car doing 16 km/litre on 2 3/4 litres", key("44 km")),
                 ("Cake: 3 friends share the last 1/5 equally", key("1/15 each")),
                 ("(1&minus;1/2)(1&minus;1/3)...(1&minus;1/n)", key("1/n")))),
        tip("Multiply or divide:", "sharing a quantity into equal parts is division; 'how many fit' is also division, so 8 &divide; 1/4 gives 32 bags.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Large Numbers Around Us.pdf",
         title="Large Numbers Around Us", unit="Ganita Prakash I &middot; Large Numbers", build=ch1),
    dict(number=2, file="02 - Arithmetic Expressions.pdf",
         title="Arithmetic Expressions", unit="Ganita Prakash I &middot; Expressions", build=ch2),
    dict(number=3, file="03 - A Peek Beyond the Point.pdf",
         title="A Peek Beyond the Point", unit="Ganita Prakash I &middot; Decimals", build=ch3),
    dict(number=4, file="04 - Expressions using Letter-Numbers.pdf",
         title="Expressions using Letter-Numbers", unit="Ganita Prakash I &middot; Algebra", build=ch4),
    dict(number=5, file="05 - Parallel and Intersecting Lines.pdf",
         title="Parallel and Intersecting Lines", unit="Ganita Prakash I &middot; Geometry", build=ch5),
    dict(number=6, file="06 - Number Play.pdf",
         title="Number Play", unit="Ganita Prakash I &middot; Number Play", build=ch6),
    dict(number=7, file="07 - A Tale of Three Intersecting Lines.pdf",
         title="A Tale of Three Intersecting Lines", unit="Ganita Prakash I &middot; Triangles", build=ch7),
    dict(number=8, file="08 - Working with Fractions.pdf",
         title="Working with Fractions", unit="Ganita Prakash I &middot; Fractions", build=ch8),
]
