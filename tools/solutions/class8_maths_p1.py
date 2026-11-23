"""Class 8 Maths "Ganita Prakash Part I" (English): illustrated solution cards.

Same house style as the Class 7 Maths module (class7_maths_p1). Every answer is
read from the official NCERT chapter PDFs (hegp101-hegp107, Reprint 2026-27),
each of which carries an appended "Chapter - SOLUTIONS" answer key; answers were
cross-checked against the "Figure it Out" exercise pages. Items that depend on a
construction the reader must carry out, or that have many valid answers, are
marked as own / "look at your book" instead of inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Square numbers and the locker puzzle", "1 to 7",
        do("\U0001F522", "A square number has an odd number of factors."),
        answers((("A number multiplied by itself (n &times; n) is a", key("square number") + " = n&sup2;"),
                 ("Lockers left open in the puzzle (the perfect squares to 100)", key("1, 4, 9, 16, 25, 36, 49, 64, 81, 100")),
                 ("Why those stay open", key("squares have an odd number of factors")),
                 ("Passcode: first five numbers touched exactly twice (the primes)", key("2, 3, 5, 7, 11")),
                 ("A perfect square can end only in", key("0, 1, 4, 5, 6 or 9")),
                 ("A number ending in 2, 3, 7 or 8 is", key("never a square")),
                 ("Sum of the first n odd numbers is", key("n&sup2;")))),
        tip("The nth odd number:", "is 2n &minus; 1, so adding odd numbers 1, 3, 5, ... in turn builds the squares 1, 4, 9, ...")))
    s.append(card(2, "Square roots and Figure it Out (page 10)", "8 to 11",
        do("\U0001F50D", "Use prime factorisation and odd-number patterns."),
        answers((("Not perfect squares among 2032, 2048, 1027, 1089", key("2032, 2048, 1027") + " (1089 = 33&sup2;)"),
                 ("Which of 64&sup2;, 108&sup2;, 292&sup2;, 36&sup2; end in 4", key("108&sup2; and 292&sup2;")),
                 ("Given 125&sup2; = 15625, value of 126&sup2;", key("15625 + 251")),
                 ("Side of a square of area 441 m&sup2;", key("21 m")),
                 ("Smallest square divisible by 4, 9 and 10", key("900")),
                 ("Multiply 9408 by ___ for a square; its root", key("3; 168")))),
        tip("Prime factors in pairs:", "a number is a perfect square exactly when its prime factors split into two identical groups.")))
    s.append(card(3, "Cubes, cube roots and taxicab numbers", "11 to 16",
        do("\U0001F9CA", "A cube multiplies a number by itself three times."),
        answers((("1, 8, 27, 64, ... are", key("perfect cubes") + " (n&sup3;)"),
                 ("Cube roots of 64, 512, 729", key("4, 8, 9")),
                 ("The Hardy&ndash;Ramanujan number 1729 =", key("1&sup3; + 12&sup3; = 9&sup3; + 10&sup3;")),
                 ("Numbers lying between 16&sup2; and 17&sup2; / 99&sup2; and 100&sup2;", key("32 / 198")),
                 ("Pattern 4&sup2; + 5&sup2; + 20&sup2; = ___&sup2; and 9&sup2; + 10&sup2; + ___&sup2; = ___&sup2;", key("21&sup2; ; 90&sup2; = 91&sup2;")))),
        tip("Grouping in threes:", "a number is a perfect cube exactly when its prime factors split into three identical groups.")))
    s.append(card(4, "Figure it Out (page 16)", "16 and 17",
        do("\U0001F9EE", "Cube roots, true/false and comparing differences."),
        answers((("Cube roots of 27000 and 10648", key("30 and 22")),
                 ("Multiply 1323 by ___ to make a cube", key("7")),
                 ("True or false: cube of an odd number is even; no cube ends in 8; a 2-digit cube may be 3-digit; may have 7+ digits; cubes have an odd number of factors", key("all False")),
                 ("Cube roots of 1331, 4913, 12167, 32768", key("11, 17, 23, 32")),
                 ("Greatest of 67&sup3;&minus;66&sup3;, 43&sup3;&minus;42&sup3;, 67&sup2;&minus;66&sup2;, 43&sup2;&minus;42&sup2;", key("67&sup3; &minus; 66&sup3;")))),
        tip("A last-digit trick:", "a cube keeps a unique last digit, so the last digit of the cube root is fixed by the last digit of the cube.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Exponents and the laws of powers", "20 to 29",
        do("\U0001F4C8", "n&#8319; means n multiplied by itself a times."),
        answers((("Thickness doubles each fold: 10 folds multiply it by", key("2&#185;&#8304; = 1024")),
                 ("n&#7491; &times; n&#7495; / (n&#7491;)&#7495; / n&#7491; &divide; n&#7495;", key("n&#7491;&#8314;&#7495; / n&#7491;&#7495; / n&#7491;&#8315;&#7495;")),
                 ("n&#8304; (for n &ne; 0) equals", key("1")),
                 ("n&#8315;&#7491; equals", key("1 / n&#7491;")),
                 ("Thickness after 10 folds, initial thickness v", key("2&#185;&#8304;v")),
                 ("(&minus;1)&#8309; / (&minus;1)&#8309;&#8310;", key("&minus;1 / +1")))),
        tip("Zero and negative powers:", "they are defined so the power laws keep working, which forces n&#8304; = 1 and n&#8315;&#7491; = 1/n&#7491;.")))
    s.append(card(2, "Exponential form and Figure it Out (page 22)", "22 and 23",
        do("\U0001F9EE", "Write numbers using prime factors and powers."),
        answers((("6&times;6&times;6&times;6 / 5&times;5&times;7&times;7&times;7 in exponential form", key("6&#8308; / 5&sup2;&times;7&sup3;")),
                 ("a&times;a&times;a&times;c&times;c&times;c&times;c&times;d", key("a&sup3;c&#8308;d")),
                 ("648 / 405 / 540 / 3600 as powers of primes", key("2&sup3;&times;3&#8308; / 3&#8308;&times;5 / 2&sup2;&times;3&sup3;&times;5 / 2&#8308;&times;3&sup2;&times;5&sup2;")),
                 ("2&times;10&sup3; / 7&sup2;&times;2&sup3; / 3&times;4&#8308;", key("2000 / 392 / 768")),
                 ("(&minus;3)&sup2;&times;(&minus;5)&sup2; / 3&sup2;&times;10&#8308; / (&minus;2)&#8309;&times;(&minus;10)&#8310;", key("225 / 90000 / &minus;3,20,00,000")))),
        tip("Why prime factors:", "every number breaks into primes in just one way, so its exponential form is a tidy fingerprint of the number.")))
    s.append(card(3, "Powers of 10 and scientific notation", "30 to 45",
        do("\U0001F310", "Any number is a value from 1 to 10 times a power of 10."),
        answers((("59,853 / 65,950 / 34,30,000 in standard form", key("5.9853&times;10&#8308; / 6.595&times;10&#8308; / 3.43&times;10&#8310;")),
                 ("70,04,00,00,000 in standard form", key("7.004&times;10&#185;&#8304;")),
                 ("A lakh / crore / arab as a power of 10", key("10&#8309; / 10&#8311; / 10&#8313;")),
                 ("A million / billion as a power of 10", key("10&#8310; / 10&#8313;")),
                 ("Total clothing if 8.2&times;10&#8313; people own 30 each", key("2.46&times;10&#185;&#185;")),
                 ("A dairy needs IDs for 8.5 billion packets: digits", key("10")))),
        tip("Read the exponent first:", "in standard form the power of 10 tells you how big the number is; the first digits are only fine detail.")))
    s.append(card(4, "Figure it Out (pages 44-45)", "44 and 45",
        do("\U0001F9EE", "Compare and simplify powers."),
        answers((("Units digit of 22&#8308; &divide; 4&sup3;&sup2;", key("6")),
                 ("Which are equal: 2&#8308;&times;3&#8310;, 6&#8308;&times;3&sup2;, 6&#185;&#8304;, 18&sup2;&times;6&sup2;, 6&sup2;&#8308;", key("2&#8308;&times;3&#8310;, 6&#8308;&times;3&sup2; and 18&sup2;&times;6&sup2;")),
                 ("Greater: 4&sup3; or 3&#8308; / 2&#8312; or 8&sup2; / 100&sup2; or 2&#185;&#8304;&#8304;", key("3&#8308; / 2&#8312; / 2&#185;&#8304;&#8304;")),
                 ("10&#8315;&sup2;&times;10&#8315;&#8309; / 5&#8311;&divide;5&#8308; / (13&#8315;&sup2;)&#8315;&sup3;", key("10&#8315;&#8311; / 5&sup3; / 13&#8310;")),
                 ("Total of sheep (&asymp;10&#8313;) and goats (&asymp;10&#8313;)", key("2&times;10&#8313;")),
                 ("Both a square and a cube means the number is a", key("6th power (n&#8310;)")))),
        tip("Same base wins:", "to compare or simplify powers, rewrite them with the same base, then just compare or add the exponents.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Counting, number systems and landmark numbers", "48 to 61",
        do("\U0001F9EE", "Early people counted with sticks, tallies and names."),
        answers((("Matching each object to one stick or name is a", key("one-to-one mapping")),
                 ("Gumulgal of Australia counted in groups of", key("2") + " (urapon 1, ukasar 2)"),
                 ("Written symbols for numbers are called", key("numerals")),
                 ("Special reference numbers given their own symbol are", key("landmark numbers")),
                 ("Roman symbols I, V, X, L, C, D, M stand for", key("1, 5, 10, 50, 100, 500, 1000")))),
        tip("Why group at all:", "most people cannot see more than four or five objects at a glance, so counting in fixed-size groups made numbers easier to handle.")))
    s.append(card(2, "Roman numerals (Figure it Out, page 59)", "58 to 61",
        do("Ⅰ", "Write numbers as sums of landmark numbers."),
        answers((("1222 in Roman numerals", key("MCCXXII")),
                 ("2999 in Roman numerals", key("MMCMXCIX")),
                 ("302 / 715 in Roman numerals", key("CCCII / DCCXV")),
                 ("V &times; L / VII &times; IX", key("CCL (250) / LXIII (63)")),
                 ("Why multiplication is hard in Roman numerals", key("landmark numbers are not powers of one base")))),
        tip("Grouping, largest first:", "to write a Roman numeral, take out as many 1000s as possible, then 500s, 100s and so on down to 1s.")))
    s.append(card(3, "The idea of a base", "61 to 73",
        do("\U0001F522", "In a base-n system the landmark numbers are powers of n."),
        answers((("Landmark numbers of a base-5 system", key("1, 5, 25, 125, 625, ...")),
                 ("Landmark numbers of a base-7 system", key("1, 7, 49, 343, ...")),
                 ("The Egyptian system is a base-___ system", key("10") + " (decimal)"),
                 ("The Mesopotamian (Babylonian) system had base", key("60") + " (sexagesimal)"),
                 ("25 written in base 8 / base 5", key("31 / 100")),
                 ("Landmark numbers of a base-n system", key("the powers of n: 1, n, n&sup2;, n&sup3;, ...")))),
        tip("Why a base helps:", "when landmark numbers are powers of one number, their products are again landmark numbers, so multiplication becomes easy.")))
    s.append(card(4, "Place value, zero and the Hindu number system", "70 to 80",
        do("0️⃣", "Position and the digit 0 complete the number system."),
        answers((("A system that uses a symbol's position to fix its value is a", key("place value system")),
                 ("Place value systems were used by the", key("Mesopotamian, Mayan, Chinese and Indian civilisations")),
                 ("Mayan dot and bar stand for", key("1 and 5") + "; their 3rd landmark is 360"),
                 ("The number system used worldwide today is the", key("Hindu (Indian) number system")),
                 ("It is a base-10 place value system with", key("ten digits, 0 to 9")),
                 ("The great breakthrough was treating 0 as", key("a number in its own right")))),
        tip("Zero, two jobs:", "0 both holds an empty place and acts as a number you can add and multiply, which is what makes writing every number possible.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Rectangles and squares", "82 to 93",
        do("▭", "Diagonals reveal what makes a rectangle or square."),
        answers((("A rectangle is a quadrilateral in which", key("all angles are 90&deg;")),
                 ("Diagonals of a rectangle are", key("equal and bisect each other")),
                 ("A square is a rectangle with", key("all sides equal")),
                 ("Diagonals of a square bisect each other at", key("90&deg;") + " and bisect the angles"),
                 ("Two perpendicular diameters of a circle join to form a", key("square")),
                 ("Every square is a rectangle; is every rectangle a square?", key("No")))),
        tip("Definition from diagonals:", "a quadrilateral is a rectangle exactly when its diagonals are equal and bisect each other - a fact carpenters use to build true corners.")))
    s.append(card(2, "Angle sum, parallelograms and rhombuses", "94 to 103",
        do("\U0001F4D0", "Opposite sides parallel gives many angle facts."),
        answers((("Sum of all angles of any quadrilateral", key("360&deg;")),
                 ("A parallelogram has opposite sides", key("parallel") + "; opposite angles equal, adjacent add to 180&deg;"),
                 ("Diagonals of a parallelogram", key("bisect each other")),
                 ("A rhombus has", key("all sides equal") + "; its diagonals bisect at 90&deg; and bisect the angles"),
                 ("Rectangle with 30&deg; between diagonals: &ang;ABD, &ang;CAD", key("30&deg;, 60&deg;")),
                 ("Rhombus angles when a diagonal makes 50&deg; (p.100)", key("50&deg;, 130&deg;, 50&deg;, 130&deg;")))),
        tip("A chain of reasons:", "once opposite sides are parallel, the transversal angle rules give all the angle and side facts of a parallelogram.")))
    s.append(card(3, "Kites, trapeziums and Figure it Out (page 107)", "105 to 107",
        do("\U0001FA81", "Relax the rules to get kites and trapeziums."),
        answers((("A kite has two adjacent pairs of", key("equal sides")),
                 ("A trapezium has at least one pair of", key("parallel sides")),
                 ("Trapezium (p.107): angles 105&deg;, 135&deg; give &ang;R, &ang;S", key("75&deg;, 45&deg;")),
                 ("Isosceles trapezium with 100&deg;: the base angles", key("80&deg; and 80&deg;")),
                 ("Rectangles PAIR and RODS (30&deg;): &ang;IOD", key("30&deg;")),
                 ("Quadrilateral that is both a kite and a parallelogram", key("a rhombus (or square)")))),
        tip("Same-side angles:", "because PQ is parallel to SR, the angles on each slanting side of a trapezium add up to 180&deg;.")))
    s.append(card(4, "True or false about quadrilaterals (page 109)", "108 and 109",
        do("✔️", "Decide each statement and give the reason."),
        answers((("Diagonals equal and bisecting each other must be a square", key("False") + " - that is a rectangle"),
                 ("A quadrilateral with three right angles must be a rectangle", key("True")),
                 ("Diagonals bisecting each other must be a parallelogram", key("True")),
                 ("Diagonals perpendicular to each other must be a rhombus", key("False") + " - could be a kite"),
                 ("Opposite angles equal must be a parallelogram", key("True")),
                 ("Isosceles trapeziums are parallelograms", key("False")))),
        tip("Four equal sides, one right angle:", "that forces a square, because a rhombus with one 90&deg; angle has all four angles 90&deg;.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Parity, multiples and Figure it Out (page 122)", "112 to 123",
        do("⚖️", "Use algebra to settle questions about multiples."),
        answers((("Four consecutive numbers adding to 34", key("7, 8, 9, 10")),
                 ("Four numbers below p (the greatest of five consecutive)", key("p&minus;1, p&minus;2, p&minus;3, p&minus;4")),
                 ("Sum of a multiple of 6 and a multiple of 9 is a multiple of", key("3") + " (always)"),
                 ("Numbers with remainder 2 by both 3 and 4", key("12n + 2")),
                 ("The riddle: &equiv;1 (mod 3, 2, 5), exact by 7, under 100", key("91")),
                 ("Smallest number leaving 2, 3, 4 (by 3, 4, 5)", key("59") + " = LCM&minus;1"))),
        tip("One short of the LCM:", "when each remainder is one less than its divisor, the number is one less than the LCM of the divisors.")))
    s.append(card(2, "Divisibility shortcuts for 9, 3 and 11", "123 to 129",
        do("\U0001F9EE", "Digit sums and alternating sums reveal multiples."),
        answers((("Divisible by 9 among 123, 405, 8888, 93547, 358095", key("only 405")),
                 ("Smallest multiple of 9 with no odd digits", key("288")),
                 ("Multiple of 9 closest to 6000", key("6003")),
                 ("Multiples of 9 between 4300 and 4400", key("11")),
                 ("Remainders of 158, 841, 481, 5529 by 11", key("4, 5, 8, 7")),
                 ("A number is divisible by 9 exactly when", key("the sum of its digits is")))),
        tip("Why digit sums work:", "each place value is one more than a multiple of 9, so a number and its digit sum leave the same remainder on division by 9.")))
    s.append(card(3, "Digital roots and Figure it Out (page 131)", "130 and 131",
        do("\U0001F501", "Add digits again and again to one digit."),
        answers((("Digital root of 489710", key("2")),
                 ("Digital root of a number 5 more by 10: here it becomes", key("6") + " (5 + 1)"),
                 ("Digital root of 9a + 36b + 13", key("4")),
                 ("Digital root of any multiple of 9", key("9")),
                 ("Digital root and remainder on division by 9", key("they are the same (9 means 0)")))),
        tip("A built-in check:", "Aryabhata II used digital roots to check arithmetic, because the digital root equals the remainder after dividing by 9.")))
    s.append(card(4, "Cryptarithms (pages 131-132)", "131 and 132",
        do("\U0001F5A9", "Each letter is one digit; reason it out."),
        answers((("A1 + 1B = B0 gives", key("A = 7, B = 9")),
                 ("ON + ON + ON = PO gives", key("N = 1, O = 3, P = 9")),
                 ("UT &times; 3 = PUT gives", key("U = 5, T = 0, P = 1")),
                 ("AB &times; 5 = BC gives", key("A = 1, B = 9, C = 5")),
                 ("PP &times; QQ = PRP gives", key("P = 2, Q = 1, R = 4")),
                 ("EF &times; E = GGG gives", key("E = 3, F = 7, G = 1")))),
        tip("Start where it is forced:", "a leading digit cannot be 0 and a carry is at most 1, so the first digit of a sum or product is usually pinned down first.")))
    s.append(card(5, "More divisibility puzzles (Figure it Out, page 132)", "132 and 133",
        do("\U0001F9E9", "Combine divisibility rules."),
        answers((("31z5 is a multiple of 9: z =", key("0 or 9")),
                 ("48a23b a multiple of 18: pairs (a, b)", key("(1,0), (8,2), (6,4), (4,6), (2,8)")),
                 ("3p7q8 divisible by 44: pairs (p, q)", key("(7,0), (5,2), (3,4), (1,6)")),
                 ("Three consecutive &equiv; multiples of 2, 3, 4", key("2, 3, 4 (then 14, 15, 16, ...)")),
                 ("Five consecutive even numbers, middle 5p", key("5p&minus;4, 5p&minus;2, 5p+2, 5p+4")),
                 ("Product of 4 / 5 consecutive integers is a multiple of", key("24 / 120")))),
        tip("Split the divisor:", "to test a number like 18 or 44, check its coprime factors (2 and 9, or 4 and 11) separately.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Distributivity and expanding products", "136 to 143",
        do("✖️", "Multiply each term of one bracket by each of the other."),
        answers((("The distributive property: a(b + c) =", key("ab + ac")),
                 ("(a + m)(b + n) =", key("ab + an + mb + mn")),
                 ("(3 + u)(v &minus; 3)", key("3v &minus; 3u + uv &minus; 9")),
                 ("(10a + b)(10c + d)", key("100ac + 10ad + 10bc + bd")),
                 ("(a &minus; b)(a + b) / (a &minus; b)(a&sup2; + ab + b&sup2;)", key("a&sup2; &minus; b&sup2; / a&sup3; &minus; b&sup3;")),
                 ("Increase in ab when both a, b rise by 1", key("a + b + 1")))),
        tip("Area picture:", "a(b + c) = ab + ac is the area of one big rectangle split into two, which is why the rule always holds.")))
    s.append(card(2, "Fast multiplication by 11, 101, ...", "143 to 145",
        do("⚡", "Writing 11 as 10 + 1 turns a product into a sum."),
        answers((("Why &times;11 works: dcba &times; 11 =", key("dcba &times; 10 + dcba")),
                 ("495 &times; 11 / 94 &times; 11", key("5445 / 1034")),
                 ("265831 &times; 1001", key("26,60,96,831")),
                 ("9734 &times; 99 using (100 &minus; 1)", key("9,63,666")),
                 ("45 &times; 55 using (a &minus; b)(a + b)", key("2475") + " = 50&sup2; &minus; 5&sup2;"))),
        tip("Brahmagupta's trick:", "he called this ista-gunana - break a multiplier into easy parts, multiply by each part, then add.")))
    s.append(card(3, "The square and difference identities", "145 to 149",
        do("\U0001F7E6", "Three identities speed up squares and products."),
        answers((("(a + b)&sup2; =", key("a&sup2; + 2ab + b&sup2;")),
                 ("(a &minus; b)&sup2; =", key("a&sup2; &minus; 2ab + b&sup2;")),
                 ("(a + b)(a &minus; b) =", key("a&sup2; &minus; b&sup2;")),
                 ("65&sup2; using (60 + 5)&sup2; / 55&sup2; using (60 &minus; 5)&sup2;", key("4225 / 3025")),
                 ("2(a&sup2; + b&sup2;) =", key("(a + b)&sup2; + (a &minus; b)&sup2;")),
                 ("Is (a &minus; b)&sup2; or (b &minus; a)&sup2; greater?", key("they are equal")))),
        tip("Squaring near a round number:", "write the number as a round number plus or minus a little, then the identities make the square easy to do in your head.")))
    s.append(card(4, "Figure it Out (pages 149 & 155)", "149 to 156",
        do("\U0001F9EE", "Use the identities to compute and compare."),
        answers((("100 as a difference of two squares", key("26&sup2; &minus; 24&sup2;")),
                 ("406&sup2; / 72&sup2; / 145&sup2;", key("164836 / 5184 / 21025")),
                 ("397 &times; 403 / 43 &times; 45", key("159991 / 1935")),
                 ("(p &minus; 1)(p + 11) / (6x + 5y)&sup2;", key("p&sup2; + 10p &minus; 11 / 36x&sup2; + 60xy + 25y&sup2;")),
                 ("Larger: 14&times;26 or 16&times;24 / 25&times;75 or 26&times;74", key("16&times;24 / 26&times;74")),
                 ("Middle&sup2; minus product of its two neighbours is always", key("1")))),
        tip("Products near a centre:", "two numbers with the same middle give a bigger product the closer together they are - n&sup2; beats (n&minus;1)(n+1) by 1.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Ratios and proportion", "159 to 165",
        do("⚖️", "Two ratios match when their simplest forms are equal."),
        answers((("A ratio a : b means for every a of one quantity there are", key("b of the other")),
                 ("Two ratios are proportional (a : b :: c : d) exactly when", key("ad = bc")),
                 ("60 : 40 in simplest form (divide by the HCF 20)", key("3 : 2")),
                 ("True proportions among 4:7::12:21, 21:6::35:10, 24:8::9:3", key("all three true")),
                 ("Three ratios proportional to 4 : 9", key("8:18, 12:27, 16:36")),
                 ("Fill 18 : 24 :: 3 : ___ / 12 : ___ / 27 : ___", key("4 / 16 / 36")))),
        tip("Simplest form first:", "reduce each ratio by its HCF; if the two simplest forms match, the ratios are in proportion.")))
    s.append(card(2, "The Rule of Three (Trairasika)", "167 to 172",
        do("\U0001F4CF", "Three terms are known; cross-multiply for the fourth."),
        answers((("Lemonade 6 : 10 :: 18 : ___ spoons of sugar", key("30")),
                 ("Mid-day meal 120 : 15 :: 80 : ___ kg of rice", key("10")),
                 ("A car doing 90 km in 150 min covers, in 4 hours (240 min)", key("144 km")),
                 ("Which tea costs more: 200 g for " + R + "200 or 1 kg for " + R + "800?", key("the Himachal tea") + " (" + R + "1000/kg vs " + R + "800/kg)"),
                 ("Earth's 940 million km a year is, per week", key("about 1.8 crore km")),
                 ("Bricks for the whole house (10 ft needs 1450)", key("15,660")))),
        tip("Watch the units:", "before cross-multiplying, write both ratios in the same units - 4 hours must become 240 minutes to match 150 minutes.")))
    s.append(card(3, "Sharing in a given ratio", "172 to 177",
        do("\U0001F91D", "Split into m + n equal groups, then hand them out."),
        answers((("To share x in the ratio m : n, each part is", key("m&middot;x/(m+n) and n&middot;x/(m+n)")),
                 (R + "4,500 split in the ratio 2 : 3", key(R + "1,800 and " + R + "2,700")),
                 ("240 mL of solution, acid : water = 1 : 5", key("40 mL acid, 200 mL water")),
                 ("40 mL green paint, blue : yellow 3 : 5", key("15 mL blue, 25 mL yellow")),
                 ("Profit " + R + "4,000 shared as investments 75000 : 25000 (3 : 1)", key(R + "3,000 and " + R + "1,000")),
                 ("40 kg sand:cement 3:1, cement to add for 5 : 2", key("2 kg")))),
        tip("Count the groups:", "the ratio m : n means m + n equal groups, so one share is x divided into (m+n) parts, taken m (or n) times.")))
    s.append(card(4, "Unit conversions and Figure it Out (page 176)", "175 to 177",
        do("\U0001F504", "Convert to the same unit, then reason proportionally."),
        answers((("600 mL : 900 mL orange to apple juice, simplest form", key("2 : 3")),
                 ("This year 204 travellers (54 per bus): buses needed", key("4") + " (12 seats spare)"),
                 ("More crowded: Delhi (30 m / 1484 km&sup2;) or Mumbai (20 m / 550 km&sup2;)?", key("Mumbai")),
                 ("Mass of 1 litre of gold if gold : water = 37 : 2", key("18.5 kg")),
                 ("A tap filling 500 mL in 15 s fills a 10-litre bucket in", key("300 s = 5 minutes")),
                 ("Oxen plough a 20-acre field in 120 h; a tractor (4&times; faster) in", key("30 hours")))),
        own("Measure the width and height of your blackboard and write their ratio, then draw a rectangle of the same width-to-height ratio in your notebook (page 163).")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - A Square and a Cube.pdf",
         title="A Square and a Cube", unit="Ganita Prakash I &middot; Squares and Cubes", build=ch1),
    dict(number=2, file="02 - Power Play.pdf",
         title="Power Play", unit="Ganita Prakash I &middot; Exponents", build=ch2),
    dict(number=3, file="03 - A Story of Numbers.pdf",
         title="A Story of Numbers", unit="Ganita Prakash I &middot; Number Systems", build=ch3),
    dict(number=4, file="04 - Quadrilaterals.pdf",
         title="Quadrilaterals", unit="Ganita Prakash I &middot; Quadrilaterals", build=ch4),
    dict(number=5, file="05 - Number Play.pdf",
         title="Number Play", unit="Ganita Prakash I &middot; Number Play", build=ch5),
    dict(number=6, file="06 - We Distribute, Yet Things Multiply.pdf",
         title="We Distribute, Yet Things Multiply", unit="Ganita Prakash I &middot; Distributivity", build=ch6),
    dict(number=7, file="07 - Proportional Reasoning-1.pdf",
         title="Proportional Reasoning-1", unit="Ganita Prakash I &middot; Proportion", build=ch7),
]

SOLUTIONS = CHAPTERS
