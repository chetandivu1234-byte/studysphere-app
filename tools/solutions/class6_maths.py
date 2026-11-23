"""Class 6 Maths "Ganita Prakash" (English): illustrated solution cards.

Same house style as the Class 5 Maths module (class5_maths). Every answer is
read from the official NCERT chapter PDFs (fegp101-fegp110, Reprint 2026-27),
each of which carries an appended "CHAPTER N - SOLUTIONS" answer key; answers
were cross-checked against the exercise pages. Items that depend on the child,
on a picture, or on a construction the reader must carry out are marked as
own / "look at your book" instead of inventing a specific answer.

Note on Chapter 5: the official key's answer to "largest/smallest 4-digit
palindrome divisible by 4" (9999 and 1001) is mathematically wrong - those are
odd and not divisible by 4. The correct answers, 8888 and 2112, are given here.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Naming the number sequences", "3 to 5",
        do("\U0001F522", "Recognise each sequence in Table 1 and give the next numbers."),
        answers(((" 1, 1, 1, 1, ...", key("All 1's")),
                 ("1, 2, 3, 4, 5, ...", key("Counting numbers")),
                 ("1, 3, 6, 10, 15, ...", key("Triangular numbers") + " (next 21, 28)"),
                 ("1, 4, 9, 16, 25, ...", key("Square numbers") + " (next 36, 49)"),
                 ("1, 8, 27, 64, 125, ...", key("Cube numbers") + " (next 216)"),
                 ("1, 2, 3, 5, 8, 13, ...", key("Virah&#257;nka numbers") + " (next 21)"))),
        tip("Why the names:", "triangular numbers make a triangle of dots, square numbers a square, and cubes a cube; Virah&#257;nka numbers add the two numbers before.")))
    s.append(card(2, "Adding odd numbers and adding up-and-down", "7 and 8",
        do("➕", "Add the sequences and see which pattern appears."),
        answers((("Sum of the first 10 odd numbers", key("100")),
                 ("Sum of the first 100 odd numbers", key("10,000")),
                 ("1 + 2 + ... + 99 + 100 + 99 + ... + 2 + 1", key("10,000")),
                 ("Adding the counting numbers up (1, 1+2, 1+2+3, ...) gives", key("triangular numbers")),
                 ("Adding pairs of neighbouring triangular numbers (1+3, 3+6, ...) gives", key("square numbers")))),
        tip("Why odd numbers:", "adding the first n odd numbers always makes an n by n square of dots, so the total is n &times; n.")))
    s.append(card(3, "More number patterns", "8 and 9",
        do("\U0001F9EE", "Build each new sequence and name what you get."),
        answers((("Adding powers of 2 (1, 1+2, 1+2+4, ...) gives", key("1, 3, 7, 15, 31") + " - each is one less than a power of 2"),
                 ("Add 1 to each of those", key("2, 4, 8, 16, 32") + " (powers of 2)"),
                 ("Triangular numbers &times; 6 + 1 gives", key("7, 19, 37, 61, 91") + " (hexagonal numbers)"),
                 ("Adding hexagonal numbers (1, 1+7, 1+7+19, ...) gives", key("1, 8, 27, 64") + " (cube numbers)"),
                 ("Next hexagonal number after 1, 7, 19, 37", key("61")))),
        tip("A pattern and its reason:", "a picture can often explain why a pattern happens, which matters as much as the pattern itself.")))
    s.append(card(4, "Patterns in shapes", "11 and 12",
        do("\U0001F536", "Count sides, lines or little shapes and name the number sequence."),
        answers((("Number of sides of the regular polygons", key("3, 4, 5, 6, 7, ...") + " (counting numbers from 3)"),
                 ("Number of corners of the regular polygons", key("the same sequence") + " (sides = corners)"),
                 ("Number of lines in the complete graphs", key("1, 3, 6, 10, 15") + " (triangular numbers)"),
                 ("Little squares in the stacked squares", key("1, 4, 9, 16, 25") + " (square numbers)"),
                 ("Little triangles in the stacked triangles", key("1, 4, 9, 16, 25") + " (square numbers)"),
                 ("Line segments in the Koch snowflake", key("3, 12, 48, 192, ...") + " (3 &times; powers of 4)"))),
        tip("Shapes meet numbers:", "shape sequences often match a number sequence, which helps you understand both.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Points, lines, rays and segments", "15 to 17",
        do("↗️", "Use the figures to name lines, rays and segments."),
        answers((("How many lines pass through one marked point?", key("many (uncountable)")),
                 ("How many lines pass through two marked points?", key("only one")),
                 ("Is T the starting point of ray NB?", key("No") + " - T starts TA, TB and TN, but not NB"),
                 ("Ray OA also passes through B - can it be named OB?", key("Yes") + " (same start O, same direction)"),
                 ("Can ray OA be written as AO?", key("No") + " - AO would start at A instead"))),
        tip("Naming an angle:", "use three letters with the vertex in the middle, so angle APB (not just angle P) when several angles meet at P.")))
    s.append(card(2, "Types of angles by their measure", "50 to 53",
        do("\U0001F4D0", "Sort each angle by how many degrees it measures."),
        answers((("Acute angle", key("more than 0&deg; and less than 90&deg;")),
                 ("Right angle", key("exactly 90&deg;")),
                 ("Obtuse angle", key("more than 90&deg; and less than 180&deg;")),
                 ("Straight angle", key("exactly 180&deg;")),
                 ("Reflex angle", key("more than 180&deg; and less than 360&deg;")),
                 ("A full turn", key("360&deg;")))),
        tip("Turn into degrees:", "a full turn is cut into 360 equal parts; a straight angle is half of that (180&deg;) and a right angle half again (90&deg;).")))
    s.append(card(3, "Measuring angles with a protractor", "35 to 52",
        do("\U0001F7E0", "Read each angle from the protractor and classify it."),
        answers((("Full turn / straight angle / right angle", key("360&deg; / 180&deg; / 90&deg;")),
                 ("Angle KAL, WAL and TAK", key("30&deg;, 50&deg; and 120&deg;")),
                 ("Angle PTR and PTQ", key("30&deg; and 60&deg; (both acute)")),
                 ("Angle PTW", key("102&deg; (obtuse)")),
                 ("Angle WTP", key("258&deg; (reflex)")))),
        tip("Read it right:", "place the protractor's centre on the vertex and one arm on 0&deg;, then read the scale the arm started from.")))
    s.append(card(4, "Angles on a clock", "45",
        do("⏰", "The 12 hour marks split the full turn into equal angles."),
        answers((("Why is the angle at 1 o'clock 30&deg;?", key("360&deg; &divide; 12 = 30&deg;") + " between two marks"),
                 ("Angle at 2 o'clock", key("60&deg;")),
                 ("Angle at 4 o'clock", key("120&deg;")),
                 ("Angle at 6 o'clock", key("180&deg;")),
                 ("Angle at 3 o'clock / 9 o'clock", key("90&deg; / 270&deg;")))),
        tip("Count the gaps:", "each hour mark is 30&deg;, so multiply the number of gaps between the hands by 30&deg;.")))
    s.append(card(5, "Spokes, triangles and a puzzle", "41 to 54",
        do("\U0001F9E9", "Use what you know about degrees to answer each."),
        answers((("Ashoka Chakra has 24 spokes - angle between neighbours", key("15&deg;") + " (360 &divide; 24)"),
                 ("Largest acute angle between two spokes", key("75&deg;")),
                 ("Three angles of any triangle add up to", key("180&deg;")),
                 ("Angle TER = 80&deg;: angle BET and angle SET", key("100&deg; and 10&deg;")),
                 ("Acute angle whose &times;5 is obtuse but &times;4 still acute", key("19&deg;, 20&deg;, 21&deg; or 22&deg;")))),
        tip("Straight-line check:", "angles that together make a straight line add to 180&deg;, so 80&deg; + angle BET = 180&deg; gives 100&deg;.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Numbers that tell us things", "56",
        do("\U0001F9D2", "Each child says how many taller neighbours they have."),
        answers((("Can the children at the ends say '2'?", key("No") + " - no one stands on their outer side"),
                 ("Can everyone say only '0'?", key("Yes") + " - if all are the same height"),
                 ("Can two neighbours say the same number?", key("Yes")),
                 ("Among 5 of different heights, can four say '1' and one say '0'?", key("Yes") + " - standing in height order"),
                 ("Is the sequence 1, 1, 1, 1, 1 possible for five of them?", key("No") + " - the tallest cannot say 1"),
                 ("Is the sequence 0, 1, 2, 1, 0 possible?", key("Yes")))),
        tip("Think of the ends:", "a child at an end has only one neighbour, so can say at most '1'.")))
    s.append(card(2, "Supercells and counting digits", "57 to 61",
        do("\U0001F7E8", "A supercell holds a number bigger than all its neighbours."),
        answers((("A cell is a supercell when", key("its number is greater than every neighbour")),
                 ("How many 2-digit numbers are there?", key("90")),
                 ("How many 3-digit numbers?", key("900")),
                 ("How many 4-digit / 5-digit numbers?", key("9,000 / 90,000")),
                 ("How many times does '7' appear from 1 to 100?", key("20")),
                 ("How many times does '7' appear from 1 to 1000?", key("300")))),
        tip("A tidy pattern:", "there are nine 1-digit numbers, then each longer length has ten times as many.")))
    s.append(card(3, "Digit sums and palindromes", "60 to 65",
        do("\U0001F501", "Palindromes read the same forwards and backwards."),
        answers((("Smallest number with digit sum 14", key("59")),
                 ("Largest 5-digit number with digit sum 14", key("95,000")),
                 ("Digit sums of 123, 234, 345, ... are all", key("multiples of 3")),
                 ("Smallest and largest 5-digit palindrome", key("10,001 and 99,999")),
                 ("Their sum and difference", key("1,10,000 and 89,998")),
                 ("The 5-digit palindrome puzzle answer", key("12,421")))),
        tip("Build a palindrome:", "choose the first digits, then mirror them; a digit sum stays the same however you rearrange the digits.")))
    s.append(card(4, "Kaprekar's magic and clock numbers", "63 to 65",
        do("\U0001FA84", "Make the largest minus the smallest, over and over."),
        answers((("The 4-digit Kaprekar constant", key("6,174")),
                 ("The repeating number for 3-digit numbers", key("495")),
                 ("Rounds for 5683 to reach 6174", key("8 rounds")),
                 ("Next palindromic time after 10:01", key("11:11") + " (70 minutes later)"),
                 ("The one after that", key("12:21") + " (140 minutes after 10:01)"))),
        tip("Kaprekar's steps:", "arrange the digits biggest and smallest, subtract, and repeat - 4-digit numbers always settle on 6174.")))
    s.append(card(5, "Odd-digit numbers, Collatz and games", "69 to 73",
        do("\U0001F3B2", "Puzzles that mix estimation, patterns and strategy."),
        answers((("Largest 5-digit all-odd number between 35,000 and 75,000", key("73,999")),
                 ("Smallest such number", key("35,111")),
                 ("Such a number closest to 50,000", key("51,111")),
                 ("Does the Collatz rule reach 1 from 100?", key("Yes") + " (100, 50, 25, 76, ... , 2, 1)"),
                 ("In the 'reach 22' game (add 1-3), who can always win?", key("the first player")))),
        tip("Collatz rule:", "halve an even number, and for an odd number do 3 times it plus 1; it always seems to end at 1.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Collecting and organising data", "75 to 77",
        do("\U0001F5D2️", "Sort the raw data into a table, then read off answers."),
        answers((("Most popular game in Naresh and Navya's class", key("Hockey") + " (8 children)"),
                 ("Needs data collection: most popular TV show?", key("Yes")),
                 ("When did India get independence / capital of India?", key("No") + " - these are known facts"),
                 ("Sweets chosen: jalebi / barfi / gujiya / rasgulla / gulab jamun", key("6 / 3 / 13 / 7 / 9")),
                 ("Shoe sizes: largest / smallest", key("7 / 3")),
                 ("Students wearing size 5 / larger than 4", key("10 / 15")))),
        tip("Tally marks:", "a stroke for each item and a cross-stroke on every fifth makes counting large data quick.")))
    s.append(card(2, "Reading pictographs", "83 to 85",
        do("\U0001F5BC️", "Each picture stands for a number given by the key."),
        answers((("A pictograph shows data using", key("pictures, with a key for how many each stands for")),
                 ("Day fewest / most books were borrowed", key("Thursday / Saturday")),
                 ("Total books borrowed in the week", key("24")),
                 ("Rani bought 300 kites; symbols (1 = 100)", key("3 symbols")),
                 ("Who bought the most kites?", key("Poonam Ben")),
                 ("More kites - Jasmeet or Chaman?", key("Jasmeet")))),
        tip("Mind the key:", "multiply the number of symbols by what one symbol stands for; a part-symbol shows a part of that.")))
    s.append(card(3, "Reading bar graphs", "86 to 93",
        do("\U0001F4CA", "The height of each bar shows its value on the scale."),
        answers((("Students absent in Class 2", key("5")),
                 ("Class with the most absent / full attendance", key("Class 8 / Class 5")),
                 ("Total cars through the crossing, 6 a.m. to noon", key("4,450")),
                 ("Imran's family spends most / second most on", key("food / house rent")),
                 ("Is electricity about half the cost of education?", key("Yes")),
                 ("Is education less than one-fourth of food?", key("Yes") + " (800 < 850)"))),
        tip("Choose a scale:", "when numbers are large, let one unit length stand for 10, 100 or more so the graph fits the page.")))
    s.append(card(4, "Working with tables and graphs", "95 to 99",
        do("\U0001F3CF", "Read, compare and correct the data shown."),
        answers((("Matches in which Bumrah took 4 wickets", key("3")),
                 ("Total wickets in 30 matches", key("90") + " - multiply each count, then add"),
                 ("Tractors: fewest / most", key("Village D / Village C")),
                 ("Girl students: fewest in / Class 7 has", key("Class 8 / 12 girls")),
                 ("Saplings on Wednesday + Thursday", key("70")),
                 ("Saplings over the whole week", key("310")))),
        tip("Totals from a table:", "to total the wickets you add count &times; wickets for each row, not the wicket numbers themselves.")))
    s.append(card(5, "Making data look right", "103 to 105",
        do("\U0001F5FB", "Pick the kind of bar that fits the data honestly."),
        answers((("Heights of the tallest person in each class - use", key("vertical bars")),
                 ("Lengths of the longest river on each continent - use", key("horizontal bars")),
                 ("Taller triangles drawn wider can", key("mislead") + " - only height should change"))),
        tip("Honest pictures:", "keep every bar the same width so only the height carries meaning; fancy art can accidentally mislead.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Common multiples (idli-vada)", "108 to 110",
        do("\U0001F35C", "Say 'idli-vada' on numbers that are multiples of both."),
        answers((("First 'idli-vada' number for 3 and 5", key("15")),
                 ("Number at the 10th 'idli-vada'", key("150")),
                 ("From 1 to 90: times 'idli' is said", key("30")),
                 ("From 1 to 90: times 'vada' is said", key("18")),
                 ("From 1 to 90: times 'idli-vada' is said", key("6")),
                 ("Multiples of 40 between 310 and 410", key("320, 360, 400")))),
        tip("Common multiples:", "a number said as 'idli-vada' is a multiple of both numbers at once, i.e. a common multiple.")))
    s.append(card(2, "Factors and common factors", "110 and 111",
        do("\U0001F3AF", "Jump sizes that land on a number are its factors."),
        answers((("Perfect number between 1 and 10", key("6") + " (1+2+3)"),
                 ("Common factors of 20 and 28", key("1, 2, 4")),
                 ("Common factors of 35 and 50", key("1, 5")),
                 ("Number under 40, factor 7, digit sum 8", key("35")),
                 ("Jump sizes landing on both 28 and 70", key("1, 2, 7, 14")),
                 ("Smallest multiple of 1-10 (all) / except 7", key("2,520 / 360")))),
        tip("Common factor:", "a jump size reaches two treasures only if it is a factor of both numbers.")))
    s.append(card(3, "Prime and composite numbers", "112 to 114",
        do("\U0001F9F1", "A prime has exactly two factors: 1 and itself."),
        answers((("A prime number has", key("exactly two factors")),
                 ("A composite number has", key("more than two factors")),
                 ("The number 1 is", key("neither prime nor composite")),
                 ("The only even prime number", key("2")),
                 ("Which are prime: 23, 51, 37, 26?", key("23 and 37")),
                 ("Seven composite numbers in a row (1-100)", key("90, 91, 92, 93, 94, 95, 96")))),
        tip("Sieve idea:", "cross out the multiples of each prime in turn; the numbers left uncrossed are the primes.")))
    s.append(card(4, "Co-primes and prime factorisation", "116 to 122",
        do("✖️", "Break numbers into primes to test them."),
        answers((("Co-prime means", key("no common factor except 1")),
                 ("Co-prime pairs: 18&35, 15&37, 30&415, 17&69, 81&18", key("18&35, 15&37, 17&69")),
                 ("Prime factorisation of 105 / 1000", key("3&times;5&times;7 / 2&times;2&times;2&times;5&times;5&times;5")),
                 ("Number with one 2, two 3s and one 11", key("198")),
                 ("Three primes under 30 with product 1955", key("5 &times; 17 &times; 23")),
                 ("Smallest number with 3 / 4 different primes", key("30 / 210")))),
        tip("One factorisation:", "every number above 1 breaks into primes in only one way (apart from the order).")))
    s.append(card(5, "Divisibility tests", "122 to 126",
        do("\U0001F50D", "A quick look at the end digits settles divisibility."),
        answers((("Divisible by 10 / 5", key("ends in 0 / ends in 0 or 5")),
                 ("Divisible by 2", key("ends in 0, 2, 4, 6 or 8")),
                 ("Divisible by 4 / 8", key("last two digits / last three digits work")),
                 ("Largest 4-digit palindrome divisible by 4", key("8,888")),
                 ("Smallest 4-digit palindrome divisible by 4", key("2,112")),
                 ("From 572, 2352, 5600, 6000: divisible by 2, 4, 5, 8 and 10", key("5,600 and 6,000")))),
        tip("A note for parents:", "a palindrome needs an even first digit to be even, so the biggest is 8,888 and the smallest is 2,112.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Perimeter formulas", "132",
        do("\U0001F4CF", "Perimeter is the total distance once around the boundary."),
        answers((("Perimeter of a rectangle", key("2 &times; (length + breadth)")),
                 ("Perimeter of a square", key("4 &times; side")),
                 ("Perimeter of a triangle", key("sum of its three sides")),
                 ("Perimeter 14 cm, breadth 2 cm: length", key("5 cm")),
                 ("Perimeter 20 cm square: side", key("5 cm")),
                 ("Triangle perimeter 55 cm, sides 20 and 14 cm: third side", key("21 cm")))),
        tip("Same wire, new shape:", "a 5 cm by 3 cm rectangle (perimeter 16 cm) bent into a square gives a side of 4 cm.")))
    s.append(card(2, "Perimeter word problems", "132 to 135",
        do("\U0001F6B6", "Find the boundary length, then use it."),
        answers((("Fencing a 150 m by 120 m park at " + R + "40/m", key(R + "21,600") + " (perimeter 540 m)"),
                 ("36 cm string into a square: each side", key("9 cm")),
                 ("36 cm string into an equal-sided triangle / hexagon", key("12 cm / 6 cm")),
                 ("Field 230 m by 160 m, 3 rounds of rope", key("2,340 m")),
                 ("Akshi: 5 rounds of the 220 m outer track", key("1,100 m")),
                 ("Toshi: 7 rounds of the 180 m inner track", key("1,260 m - Toshi ran more")))),
        tip("Many rounds:", "find one round's perimeter first, then multiply by the number of rounds.")))
    s.append(card(3, "Area of rectangles and squares", "138",
        do("\U0001F7E8", "Area is the amount of surface a shape covers."),
        answers((("Area of a rectangle / square", key("length &times; breadth / side &times; side")),
                 ("Garden 25 m long, area 300 sq m: width", key("12 m")),
                 ("Tiling 500 m by 200 m at " + R + "8 per 100 sq m", key(R + "8,000")),
                 ("Coconut grove 100 m by 50 m, 25 sq m per tree", key("200 trees")),
                 ("Floor 5 m by 4 m with a 3 m square carpet: uncarpeted", key("11 sq m")))),
        tip("Area is in squares:", "it is measured in square units because unit squares tile a region with no gaps.")))
    s.append(card(4, "Area and perimeter together", "145 to 149",
        do("\U0001F9E9", "Two shapes can share area yet differ in perimeter."),
        answers((("Using 9 unit squares: smallest perimeter", key("12 units") + " (a 3 by 3 square)"),
                 ("Using 9 unit squares: largest perimeter", key("20 units") + " (a 1 by 9 strip)"),
                 ("Can two shapes have equal area but different perimeter?", key("Yes")),
                 ("Area of Charan's and Sharan's houses", key("both 1,050 sq ft")),
                 ("Perimeter of Charan's / Sharan's house", key("130 ft / 134 ft")))),
        tip("Fold-and-cut square:", "cutting a folded square into two rectangles makes their perimeters together 1&frac12; times the square's perimeter.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Fractional units and shares", "152 to 153",
        do("\U0001F967", "Sharing one whole equally makes a fractional unit."),
        answers((("3 guavas weigh 1 kg: each guava", key("1/3 kg")),
                 ("1 kg of rice in 4 equal packets: each", key("1/4 kg")),
                 ("3 glasses of juice shared by 4: each drinks", key("3/4 glass")),
                 ("Fish of 1/2 kg and 1/4 kg together", key("3/4 kg")),
                 ("Which is greater, 1/5 or 1/9?", key("1/5") + " - fewer sharers, bigger share"))),
        tip("Smaller pieces:", "the more people share one whole, the smaller each share, so 1/9 is less than 1/5.")))
    s.append(card(2, "Mixed numbers", "162 and 163",
        do("\U0001F35E", "A fraction bigger than one holds whole units plus a part."),
        answers((("Whole units in 7/2", key("3") + " (7/2 = 3 1/2)"),
                 ("Whole units in 4/3 and 7/3", key("1 and 2")),
                 ("9/2 as a mixed number", key("4 1/2")),
                 ("47/9 as a mixed number", key("5 2/9")),
                 ("3 1/4 as a fraction", key("13/4")),
                 ("7 2/3 as a fraction", key("23/3")))),
        tip("Greater than one:", "a fraction is more than a whole when its top number is bigger than its bottom number.")))
    s.append(card(3, "Equivalent fractions and lowest terms", "164 to 173",
        do("\U0001F9F1", "Equivalent fractions are the same size with new numbers."),
        answers((("Two fractions equal to 1/2", key("2/4 and 3/6")),
                 ("2/3 as equivalent fractions", key("4/6 = 6/9")),
                 ("17/51 in lowest terms", key("1/3")),
                 ("64/144 in lowest terms", key("4/9")),
                 ("126/147 in lowest terms", key("6/7")),
                 ("525/112 in lowest terms", key("75/16")))),
        tip("How to simplify:", "divide the top and bottom by their common factor; when the only common factor is 1, it is in lowest terms.")))
    s.append(card(4, "Comparing fractions", "174",
        do("⚖️", "Give fractions the same denominator, then compare tops."),
        answers((("8/3 compared with 5/2", key("8/3 > 5/2")),
                 ("4/9 compared with 3/7", key("4/9 > 3/7")),
                 ("9/4 compared with 5/2", key("9/4 < 5/2")),
                 ("Ascending: 7/10, 11/15, 2/5", key("2/5 < 7/10 < 11/15")),
                 ("Descending: 25/16, 7/8, 13/4, 17/32", key("13/4 > 25/16 > 7/8 > 17/32")))),
        tip("Same unit first:", "rewrite the fractions with one common denominator; then the one with the bigger numerator is larger.")))
    s.append(card(5, "Adding and subtracting fractions", "179 to 182",
        do("➕", "Make the denominators the same, then add or subtract tops."),
        answers((("2/7 + 5/7 + 6/7", key("13/7")),
                 ("3/4 + 1/3", key("13/12")),
                 ("2/3 + 5/6", key("3/2")),
                 ("5/6 - 4/9", key("7/18")),
                 ("Rahim: 2/3 l + 3/4 l of paint", key("1 5/12 litres")),
                 ("Jaya walks 7/10 km - 1/2 km by auto", key("1/5 km")))),
        tip("Brahmagupta's method:", "change the fractions to a common denominator, then add or subtract the numerators and keep that denominator.")))
    s.append(card(6, "A fractional-unit puzzle", "184 and 185",
        do("\U0001F9E9", "Add different unit fractions to make exactly 1."),
        answers([("Three different fractional units that add to 1", key("1/2 + 1/3 + 1/6 = 1") + " - the only way")]),
        tip("Why only one:", "one unit must be 1/2 (the largest), then 1/3, which forces the last to be 1/6.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "The compass and the circle", "188 to 191",
        do("\U0001F9ED", "A compass draws every point the same distance from a centre."),
        answers((("All the points 4 cm from a point P form", key("a circle")),
                 ("The fixed middle point is the", key("centre")),
                 ("The distance from centre to the circle is the", key("radius")),
                 ("Half-circle wave on an 8 cm line: radius", key("2 cm")),
                 ("Where the wave's half-circle starts, AX", key("4 cm")))),
        tip("Keep it fixed:", "hold the compass point still and swing only the pencil to get a smooth curve.")))
    s.append(card(2, "What makes a square or rectangle", "193 to 197",
        do("⬜", "Check the sides and the angles."),
        answers((("A rectangle has", key("opposite sides equal and all angles 90&deg;")),
                 ("A square has", key("all sides equal and all angles 90&deg;")),
                 ("A valid name travels", key("around the corners in order")),
                 ("Of PQSR, SPQR, RSPQ, QRSP - not a valid name", key("PQSR")),
                 ("A 4-sided figure with all angles 90&deg; but unequal opposite sides?", key("Not possible")))),
        tip("Rotation keeps it:", "turning a square or rectangle does not change its side lengths or its right angles, so it stays a square or rectangle.")))
    s.append(card(3, "Diagonals of rectangles and squares", "203 and 204",
        do("↗️", "Join opposite corners and compare."),
        answers((("The two diagonals of a rectangle are", key("equal in length")),
                 ("A diagonal splits the opposite angles equally only when", key("the rectangle is a square")),
                 ("If a diagonal makes 45&deg; and 45&deg;, the rectangle is a", key("square")))),
        own("Construct a rectangle, draw both diagonals, and measure the eight angles and the diagonals to check these facts for yourself.")))
    s.append(card(4, "Constructing and exploring", "208 to 215",
        do("\U0001F4D0", "Plan with a rough figure, then use compass and ruler."),
        answers((("To mark a corner a fixed distance away, draw", key("a circle (or arc) of that radius")),
                 ("Rectangle with side 5 cm and diagonal 7 cm: find the corner with", key("an arc of radius 7 cm")),
                 ("A 4-sided figure with all sides equal but not a square?", key("Yes - a rhombus")))),
        own("Recreate the 'House' and the three equal squares in a rectangle using a ruler and compass, planning each step with a rough sketch first.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Lines of symmetry", "219 to 221",
        do("\U0001FA9E", "A line of symmetry folds a figure into matching halves."),
        answers((("A line of symmetry is", key("a fold line where the two halves overlap exactly")),
                 ("Lines of symmetry of a square", key("4")),
                 ("Lines of symmetry of a non-square rectangle", key("2")),
                 ("Is a rectangle's diagonal a line of symmetry?", key("No")),
                 ("Lines of symmetry: flower / rangoli / butterfly", key("6 / 4 / 1")))),
        tip("Reflection:", "a figure with a line of symmetry has reflection symmetry - one half is the mirror image of the other.")))
    s.append(card(2, "Counting lines of symmetry", "226 and 236",
        do("\U0001F53A", "Different shapes have different numbers of fold lines."),
        answers((("Equilateral triangle (equal sides and angles)", key("3 lines")),
                 ("Regular hexagon", key("6 lines")),
                 ("Regular polygons' lines of symmetry", key("equal to the number of sides")),
                 ("A triangle with exactly two lines of symmetry?", key("Not possible")))),
        tip("A neat rule:", "a regular polygon has as many lines of symmetry as it has sides - a triangle 3, a square 4, a hexagon 6.")))
    s.append(card(3, "Rotational symmetry", "230 to 236",
        do("\U0001F504", "A figure has rotational symmetry if a turn leaves it unchanged."),
        answers((("Angles of symmetry of a windmill (or square)", key("90&deg;, 180&deg;, 270&deg;, 360&deg;")),
                 ("A figure with 3 equal radial arms turns onto itself at", key("120&deg;, 240&deg;, 360&deg;")),
                 ("Smallest angle of symmetry 60&deg;: the others", key("120&deg;, 180&deg;, 240&deg;, 300&deg;, 360&deg;")),
                 ("360&deg; is always an angle of symmetry because", key("a full turn returns the figure to its start")))),
        tip("Centre of rotation:", "the fixed point a figure turns about; the smaller angles of symmetry are all multiples of the smallest one.")))
    s.append(card(4, "More symmetry questions", "237 to 239",
        do("⭕", "Judge which symmetries each figure can have."),
        answers((("Can the smallest angle of symmetry be 45&deg;?", key("Yes") + " - 360 is a multiple of 45"),
                 ("Can it be 17&deg;?", key("No") + " - 360 is not a multiple of 17"),
                 ("60&deg; is a symmetry with two smaller ones: smallest angle", key("20&deg;")),
                 ("A circle: angles of symmetry", key("every angle")),
                 ("Ashoka Chakra: lines and angles of symmetry", key("24 of each")))),
        tip("Factor of 360:", "if a smallest angle of symmetry is a whole number of degrees, it must divide 360 exactly.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Floors above and below zero", "245 to 247",
        do("\U0001F6D7", "Floors above the ground are positive, below are negative."),
        answers((("Start at Floor +2 and press -3: reach", key("-1") + " (the Toy Store)"),
                 ("(+4) + (-3)", key("+1")),
                 ("(-1) + (+2)", key("+1")),
                 ("Inverse of +4 / -3 / 0", key("-4 / +3 / 0")),
                 ("Compare: -2 and +5", key("-2 < +5")),
                 ("Compare: -5 and -3", key("-5 < -3")))),
        tip("Lower is less:", "every floor below the ground is a negative number, so all negatives are less than 0.")))
    s.append(card(2, "Which button to press (subtraction)", "249 to 251",
        do("➖", "Target floor minus starting floor gives the movement."),
        answers((("(+1) - (+4)", key("-3")),
                 ("(0) - (-2)", key("+2")),
                 ("(+4) - (-3)", key("+7")),
                 ("(-4) - (-3)", key("-1")),
                 ("(+3) - (-3)", key("+6")),
                 ("(+40) + ___ = +200", key("+160")))),
        tip("Subtracting a negative:", "going from a lower floor up is a positive move, so (+4) - (-3) is the same as (+4) + (+3).")))
    s.append(card(3, "The number line and the rules", "253 to 256",
        do("\U0001F4CF", "Negative numbers sit to the left of 0 on the line."),
        answers((("-5 + 0", key("-5")),
                 ("7 + (-7)", key("0")),
                 ("-10 + 20", key("10")),
                 ("10 - 20", key("-10")),
                 ("7 - (-7)", key("14")),
                 ("-8 - (-10)", key("2")))),
        tip("Brahmagupta's rule:", "to add a positive and a negative, subtract the smaller size from the larger and keep the larger one's sign.")))
    s.append(card(4, "Tokens for adding and subtracting", "257 to 259",
        do("\U0001F7E2", "A green (+) and a red (-) token cancel as a zero pair."),
        answers((("(+5) + (-3)", key("+2")),
                 ("(+5) + (-8)", key("-3")),
                 ("(+10) - (+7)", key("+3")),
                 ("(-8) - (-4)", key("-4")),
                 ("+4 - (-6)", key("+10")),
                 ("-3 - (+5)", key("-8")))),
        tip("Add a zero pair:", "if you cannot take enough tokens away, add zero pairs first - they do not change the value.")))
    s.append(card(5, "Integers all around us", "260 to 265",
        do("\U0001F3E6", "Credits are positive, debits are negative."),
        answers((("Start " + R + "0; credits 30, 40, 50; debits 40, 50, 60: balance", key("-" + R + "30")),
                 ("Start " + R + "0; debit 1, 2, 4, ... 128; credit 256: balance", key("+" + R + "1")),
                 ("Highest point on Earth and its height", key("Mount Everest, +8,848 m")),
                 ("Lowest point and its height", key("Challenger Deep, about -10,994 m")),
                 ("8 - 13 / (-8) - 13 / 13 - (-8)", key("-5 / -21 / 21")))),
        tip("Everyday integers:", "heights above and below sea level, temperatures above and below 0&deg;C, and bank credits and debits are all integers.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Patterns in Mathematics.pdf",
         title="Patterns in Mathematics", unit="Ganita Prakash &middot; Patterns", build=ch1),
    dict(number=2, file="02 - Lines and Angles.pdf",
         title="Lines and Angles", unit="Ganita Prakash &middot; Geometry", build=ch2),
    dict(number=3, file="03 - Number Play.pdf",
         title="Number Play", unit="Ganita Prakash &middot; Numbers", build=ch3),
    dict(number=4, file="04 - Data Handling and Presentation.pdf",
         title="Data Handling and Presentation", unit="Ganita Prakash &middot; Data Handling", build=ch4),
    dict(number=5, file="05 - Prime Time.pdf",
         title="Prime Time", unit="Ganita Prakash &middot; Factors and Multiples", build=ch5),
    dict(number=6, file="06 - Perimeter and Area.pdf",
         title="Perimeter and Area", unit="Ganita Prakash &middot; Perimeter and Area", build=ch6),
    dict(number=7, file="07 - Fractions.pdf",
         title="Fractions", unit="Ganita Prakash &middot; Fractions", build=ch7),
    dict(number=8, file="08 - Playing with Constructions.pdf",
         title="Playing with Constructions", unit="Ganita Prakash &middot; Constructions", build=ch8),
    dict(number=9, file="09 - Symmetry.pdf",
         title="Symmetry", unit="Ganita Prakash &middot; Symmetry", build=ch9),
    dict(number=10, file="10 - The Other Side of Zero.pdf",
         title="The Other Side of Zero", unit="Ganita Prakash &middot; Integers", build=ch10),
]
