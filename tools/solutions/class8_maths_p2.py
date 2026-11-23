"""Class 8 Maths "Ganita Prakash Part II" (English): illustrated solution cards.

Same house style as the Class 7 Maths Part II module (class7_maths_p2) and the
just-finished Class 8 Part I module (class8_maths_p1). Every answer is read from
the official NCERT chapter PDFs (hegp201-hegp207, Reprint 2026-27). These Part II
chapters carry no appended answer key, so the numeric answers were worked out from
the "Figure it Out" exercise pages and the worked examples, and verified. Items
that depend on the child, on a construction the reader must carry out, or that need
a figure that cannot be resolved cleanly from the page, are marked as own /
"look at your book" instead of inventing a single answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign
DEG = "&deg;"
RT = "&radic;"  # square-root sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Expressing fractions as percentages", "1 to 4",
        do("\U0001F4AF", "A percentage is a fraction whose denominator is 100."),
        answers((("Per cent means", key("out of a hundred") + "; x% = x/100"),
                 ("3/4 as a percentage", key("75%") + " (3/4 = 75/100)"),
                 ("2/5 as a percentage", key("40%")),
                 ("24% written as a fraction", key("24/100 = 6/25")),
                 ("3/5, 9/20, 72/150 as percentages", key("60%, 45%, 48%")),
                 ("Nandini's 15 white marbles out of 25", key("60%") + "; 15 of 80 walking is 18.75%"))),
        tip("Why 100:", "fixing the denominator at 100 lets us compare proportions at a glance - 26.47% is clearly less than 28.88%.")))
    s.append(card(2, "Percentage of a quantity", "6 to 14",
        do("\U0001F9EE", "y% of a value is (y/100) &times; that value."),
        answers((("25% of 120 g of biscuit (sugar eaten)", key("30 g")),
                 ("25% of 160 / 62% of 360 / 140% of 40", key("40 / 223.2 / 56")),
                 ("7% of 10 kg", key("0.7 kg = 700 g")),
                 ("40% of a journey is 92 km; the remaining distance", key("138 km") + " (total 230 km)"),
                 ("A 90-min session split warm-up : play : cool-down = 10% : 80% : 10%", key("9, 72 and 9 minutes")),
                 ("A number increased by 20% becomes 90; the number", key("75")))),
        tip("Build from easy parts:", "20% is double 10%, and 25% = 20% + 5%, so many percentages can be found mentally without long multiplication.")))
    s.append(card(3, "Comparing, increase and profit/loss", "14 to 19",
        do("\U0001F4C8", "Percentage change = change &divide; original &times; 100."),
        answers((("Better score: 42/50 English or 70/80 Science", key("Science") + " (84% vs 87.5%)"),
                 ("Tomatoes " + R + "30 to " + R + "42: percentage increase", key("40%")),
                 ("Geometry box: CP " + R + "75, SP " + R + "110: profit margin", key("46.67%")),
                 ("Chair costing " + R + "475 with a 50% profit margin sells at", key(R + "712.50")),
                 ("A 25% discount on a " + R + "300 shirt: price paid", key(R + "225")),
                 ("Rice: 10 kg bought for " + R + "350, sold for " + R + "300", key("14.28% loss")))),
        tip("Always on the original:", "a percentage increase, profit or loss is measured against the starting amount (the cost price), not the new one.")))
    s.append(card(4, "Tricky percentage puzzles", "19 to 30",
        do("\U0001F9E9", "Percentages compare proportions, not absolute amounts."),
        answers((("Petrol " + R + "60 to " + R + "100: percentage increase", key("66.66%")),
                 ("“Demand fell by 85%” means demand now is", key("15% of the demand a decade ago")),
                 ("1600 votes, winner got 500: his vote share", key("31.25%") + "; at least 4 candidates stood"),
                 ("Deals A (buy 1 get 1), B (buy 2 get 1), C (buy 3 get 1) on " + R + "100 items", key(R + "50, " + R + "66.67, " + R + "75") + " each - A is cheapest"),
                 ("Room of 100 people, 99% left-handed: how many lefties must leave for 98%", key("50")),
                 ("30% + 20% off vs 50% off a " + R + "200 cake", key(R + "112 vs " + R + "100") + " - the 50% shop is cheaper"))),
        tip("Discounts compound:", "“30% + 20%” takes 20% off the already-reduced price, so it is less than a single 50% cut.")))
    s.append(card(5, "Growth, compounding and depreciation", "20 to 30",
        do("\U0001F3E6", "With compounding, each year's interest earns interest too."),
        answers((("Interest on " + R + "6000 at 10% for 3 years", key(R + "7800 simple, " + R + "7986 compounded")),
                 (R + "20,000 at 10% for 2 years", key(R + "24,000 simple, " + R + "24,200 compounded")),
                 ("Simple interest on " + R + "50,000 at 7% for 3 years", key(R + "10,500")),
                 ("A " + R + "21,000 TV depreciating 5% in a year is worth", key(R + "19,950")),
                 ("Bengaluru 2025 is 250% of its 2000 count of 50 lakh", key("1.25 crore")),
                 ("Amount with compounding for t years (principal p, rate r)", key("p &times; (1 + r) to the power t")))),
        tip("Compounding multiplies:", "without compounding we add p(1 + rt); with compounding we multiply by (1 + r) each term, which grows faster.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Doubling a square and the number &radic;2", "33 to 39",
        do("\U0001F7E6", "The square on a diagonal has double the area."),
        answers((("A square built on the diagonal of a square has", key("double the area")),
                 ("Hypotenuse of an isosceles right triangle with equal sides 1", key(RT + "2 units")),
                 ("Area of the square on that hypotenuse", key("2 sq. units") + ", so c&sup2; = 2"),
                 ("Where " + RT + "2 lies", key("between 1.414 and 1.415")),
                 ("Can " + RT + "2 be written as a fraction m/n or as a terminating decimal", key("No") + " - its decimal never ends"))),
        tip("A square proof:", "if 2 = m&sup2;/n&sup2; then 2n&sup2; = m&sup2;, but the prime 2 would appear an odd number of times on one side and an even number on the other - impossible.")))
    s.append(card(2, "Isosceles right triangles (c&sup2; = 2a&sup2;)", "39 to 41",
        do("\U0001F4D0", "For equal sides a and hypotenuse c, c&sup2; = 2a&sup2;."),
        answers((("Hypotenuse when the equal sides are 3", key(RT + "18") + " (between 4.2 and 4.3)"),
                 ("Hypotenuse when the equal sides are 4 / 6", key(RT + "32 / " + RT + "72")),
                 ("Equal sides when the hypotenuse is 12", key(RT + "288") + " (between 16 and 17)"),
                 ("If the hypotenuse is " + RT + "72, each equal side is", key("6")),
                 ("Equal sides when the hypotenuse is 10", key(RT + "50 &asymp; 7.07")))),
        tip("Use the area:", "the square on the hypotenuse has twice the area of the square on a side, which gives the tidy relation c&sup2; = 2a&sup2;.")))
    s.append(card(3, "The Baudhayana-Pythagoras Theorem", "42 to 47",
        do("\U0001F4D0", "For a right triangle with legs a, b and hypotenuse c: a&sup2; + b&sup2; = c&sup2;."),
        answers((("Shorter sides 5 cm and 12 cm: hypotenuse", key("13 cm")),
                 ("A short side 8 cm, hypotenuse 17 cm: third side", key("15 cm")),
                 ("Legs 3 and 4: hypotenuse", key("5")),
                 ("a = 9 and c = 15: the other leg b", key("12")),
                 ("Legs 8 and 12: hypotenuse", key(RT + "208 &asymp; 14.4")))),
        tip("Baudhayana first:", "Baudhayana stated this relation in his Sulba-Sutra around 800 BCE, a couple of centuries before Pythagoras.")))
    s.append(card(4, "Applications and Figure it Out (page 52)", "52 to 54",
        do("\U0001F9EE", "Use a&sup2; + b&sup2; = c&sup2; in squares, rhombuses and lakes."),
        answers((("Diagonal of a square of side 5 cm", key("5" + RT + "2 &asymp; 7.07 cm")),
                 ("Missing side: legs 7 and 9 / legs 9 and 40 / sides 27 and hypotenuse 45", key(RT + "130 / 41 / 36")),
                 ("Side of a rhombus with diagonals 24 and 70", key("37 units")),
                 ("Depth of the lake in Bhaskara's lotus problem", key("4 units")),
                 ("Area of an equilateral triangle of side 6", key("9" + RT + "3 &asymp; 15.6 sq. units")))),
        tip("Half the diagonals:", "a rhombus splits into four right triangles whose legs are half of each diagonal, so the side is " + RT + "(12&sup2; + 35&sup2;) = 37.")))
    s.append(card(5, "Baudhayana (Pythagorean) triples", "48 to 50",
        do("\U0001F522", "Whole-number triples (a, b, c) with a&sup2; + b&sup2; = c&sup2;."),
        answers((("Primitive triples with numbers up to 20", key("(3,4,5), (5,12,13), (8,15,17)")),
                 ("Triples that are scaled copies of (3,4,5)", key("(6,8,10), (9,12,15), (12,16,20)")),
                 ("Is (3k, 4k, 5k) always a triple", key("Yes") + " - it checks out for every whole k"),
                 ("A primitive triple is one with", key("no common factor greater than 1")),
                 ("How many Baudhayana triples are there", key("infinitely many")))),
        tip("Scaling keeps it:", "if (a,b,c) is a triple then so is (ka,kb,kc), because k&sup2;(a&sup2;+b&sup2;) = k&sup2;c&sup2; - one primitive triple makes an endless family.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Ratios with many terms, and maps", "55 to 58",
        do("⚖️", "Ratios can have many terms, all scaled by the same factor."),
        answers((("Two ratios a : b and c : d are proportional when", key("a &times; d = b &times; c")),
                 ("On a map RF 1 : 60,00,000, one cm stands for", key("60 km")),
                 ("Purple paint R:B:W = 2:3:5, with 10 L white: red and blue", key("4 L red, 6 L blue") + " (20 L total)"),
                 ("Concrete 1 : 1.5 : 3 from 3 bags of cement: total mixture", key("16.5 bags")),
                 ("Spice 8:4:2:1 scaled to 2 red chillies", key("4 : 2 : 1 : 0.5")))),
        tip("Scale every term:", "halving one ingredient means halving all of them, so the whole ratio keeps the same taste - and the same proportion.")))
    s.append(card(2, "Dividing a whole in a given ratio", "58 to 60",
        do("\U0001F91D", "Split into (a + b + c + ...) equal parts, then share."),
        answers((("110 units of concrete in the ratio 1 : 1.5 : 3", key("20, 30 and 60 units")),
                 ("50 mL of purple paint, red : blue : white = 2 : 3 : 5", key("10, 15 and 25 mL")),
                 ("A triangle with angles in the ratio 1 : 3 : 5", key("20" + DEG + ", 60" + DEG + ", 100" + DEG)),
                 ("A 150-min session, 3 : 4 : 3 : 5", key("30, 40, 30 and 50 minutes")),
                 ("288 Odiya books, Odiya : Hindi : English = 3 : 2 : 1", key("192 Hindi, 96 English")),
                 ("100 coins as " + R + "10:" + R + "5:" + R + "2:" + R + "1 = 4:3:2:1: total money", key(R + "600")))),
        tip("Count the parts:", "the ratio 1 : 1.5 : 3 makes 5.5 parts, so each unit of the whole is the total divided by 5.5.")))
    s.append(card(3, "Pie charts", "60 to 62",
        do("\U0001F967", "Each slice angle is its share of the full 360" + DEG + "."),
        answers((("To draw a slice, the angle is proportional to", key("the data for that slice")),
                 ("Grades 12:10:8:6:4 (simplest 6:5:4:3:2) give angles", key("108" + DEG + ", 90" + DEG + ", 72" + DEG + ", 54" + DEG + ", 36" + DEG)),
                 ("360 people: summer 90, rainy 120, winter 150", key("90" + DEG + ", 120" + DEG + ", 150" + DEG)),
                 ("TV: Entertainment 50%, Sports 25%, News 15%, Information 10%", key("180" + DEG + ", 90" + DEG + ", 54" + DEG + ", 36" + DEG)))),
        tip("Reduce first:", "dividing all the data by their HCF gives smaller numbers, so the angle for each part is the share times 360" + DEG + ".")))
    s.append(card(4, "Inverse proportion", "63 to 68",
        do("\U0001F504", "When x and y are inversely proportional, x &times; y stays constant."),
        answers((("5 workers move 4500 bricks a day; for 18000 bricks", key("20 workers")),
                 ("20 workers take 4 days; 10 workers take", key("8 days")),
                 ("2 pumps fill a tank in 18 h; 4 pumps take", key("9 hours")),
                 ("Provisions last 80 students 15 days; for 100 students", key("12 days")),
                 ("Transport pie: most common mode / fraction by car", key("Bus (120" + DEG + ") / 1/12") + "; 18 by car means 216 surveyed"),
                 ("42 machines make the toys in 63 days; in 54 days", key("49 machines")))),
        tip("Product stays fixed:", "more workers means fewer days, but workers &times; days (the total work) does not change, so x&#8321;y&#8321; = x&#8322;y&#8322;.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Fractals: the Sierpinski shapes", "70 to 72",
        do("◻", "A fractal repeats the same pattern at smaller and smaller scales."),
        answers((("A fractal is a shape that is", key("self-similar") + " - made of smaller copies of itself"),
                 ("Sierpinski Carpet: squares remaining at step n", key("8 to the power n (R&#8345; = 8&#8319;)")),
                 ("Number of holes grows as", key("H&#8345;&#8330;&#8321; = H&#8345; + R&#8345;")),
                 ("Area remaining at step n of the Carpet", key("(8/9) to the power n")),
                 ("Sierpinski Triangle: triangles remaining / area left", key("3&#8319; / (3/4)&#8319;")))),
        tip("Each step shrinks:", "the Carpet keeps 8 of every 9 squares, so after n steps the area left is (8/9)&#8319;, which slowly tends to zero.")))
    s.append(card(2, "Koch Snowflake and counting solids", "73 to 79",
        do("❄️", "Faces, edges and vertices follow neat formulas."),
        answers((("Koch Snowflake: number of sides at step n", key("3 &times; 4&#8319;")),
                 ("Perimeter at step n (starting side 1)", key("3 &times; (4/3)&#8319;")),
                 ("A cube (or cuboid) has", key("6 faces, 12 edges, 8 vertices")),
                 ("A prism on an n-sided polygon", key("n+2 faces, 3n edges, 2n vertices")),
                 ("A pyramid on an n-sided base", key("n+1 faces, 2n edges, n+1 vertices")))),
        tip("A 10-sided prism:", "put n = 10 to get 12 faces, 30 edges and 20 vertices; a 10-sided pyramid gives 11 faces, 20 edges and 11 vertices.")))
    s.append(card(3, "Nets of solids", "80 to 84",
        do("\U0001F4E6", "A net is a solid unfolded flat so it can be folded back."),
        answers((("A net is", key("the flat shape obtained by unfolding a solid")),
                 ("Number of different nets of a cube", key("11")),
                 ("Number of nets of a regular tetrahedron", key("2")),
                 ("Nets of an octahedron / a dodecahedron", key("11 / 43,380")),
                 ("Net of a cylinder", key("a rectangle (height &times; circumference) with two circles")),
                 ("Net of a cone", key("a sector (part) of a circle")))),
        tip("Fold to check:", "the surest test of a net is to cut it out and fold it - a cube has exactly 11 nets once rotations and flips are counted as the same.")))
    s.append(card(4, "Shortest paths and projections", "85 to 98",
        do("\U0001F4CF", "Three views - front, top and side - describe a solid."),
        answers((("The shortest path on a cuboid is found by", key("unfolding it into a net")),
                 ("Ant-to-laddu path (24 and 32 on the net)", key("40 cm") + " (24&sup2; + 32&sup2; = 40&sup2;)"),
                 ("The three standard projections are the", key("front view, top view and side view")),
                 ("The isometric projection of a cube is a", key("regular hexagon")),
                 ("Projection of a pair of parallel lines", key("stays parallel")))),
        tip("Straight on the net:", "a path on the surface becomes a path of the same length on the net, so the shortest route is just the straight line there.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The mean as a balancing point", "103 to 108",
        do("⚖️", "At the mean, the total distance to the left equals that to the right."),
        answers((("The mean of two numbers sits", key("exactly halfway between them")),
                 ("Including a value greater than the mean makes the mean", key("increase")),
                 ("Adding a fixed number k to every value changes the mean by", key("+k")),
                 ("Doubling every value", key("doubles the mean")),
                 ("Mean of 3 and 7", key("5")))),
        tip("Balance, not midpoint:", "the mean need not be halfway between the extremes; it is the point where the distances on both sides add up equally.")))
    s.append(card(2, "Finding an unknown value", "109 to 110",
        do("\U0001F50D", "Use mean = sum &divide; count to recover a missing number."),
        answers((("Wrestlers' weights average 39.2 kg over 10 players: the smudged weight", key("43 kg")),
                 ("Coconut harvest, one tree over-counted by 3, average 25.6 over 15 trees", key("25.4") + " (correct average)"),
                 ("Average family size of the class (frequencies counted)", key("5.22")),
                 ("Median family size of that class", key("5")))),
        tip("Weight the repeats:", "when a value occurs many times, multiply it by its frequency before adding - otherwise the average is wrong.")))
    s.append(card(3, "Mean of sequences and more", "113 to 114",
        do("\U0001F4CA", "Means of regular sequences follow simple rules."),
        answers((("Mean of the first 50 natural numbers", key("25.5")),
                 ("Mean of the first 50 odd numbers", key("50")),
                 ("Mean of the first 50 multiples of 4", key("102")),
                 ("Shoes add 1 cm; measured average 150.2 cm, so true average", key("149.2 cm")),
                 ("Mean of 8, 13, 10, 4, 5, 20, y, 10 is 10.375: y", key("13")),
                 ("Sum of 15 values whose mean is 134", key("2010")))),
        tip("Shift the whole set:", "taking 1 cm off every height takes exactly 1 cm off the average, so there is no need to measure again.")))
    s.append(card(4, "How the median behaves", "108 to 128",
        do("⚖️", "The median is the middle value of the sorted data."),
        answers((("Median of the 16-value list (8, 10, ... , 91, 92)", key("41")),
                 ("Including a value greater than the median makes it", key("increase")),
                 ("“Including a value less than the mean lowers the mean” is", key("always true")),
                 ("“Removing a value below the median lowers it” is", key("never true")),
                 ("Mean 6.5 for 3, 11, _, _, 15, 6 (counting numbers): the two blanks sum to 4, so", key("3 possibilities")),
                 ("Values of p giving 12, 47, 8, ... , p a median of 29", key("29, 30, 40, 47 or 100")))),
        tip("Middle, not total:", "one very large or small value barely shifts the median, while it can pull the mean a long way.")))
    s.append(card(5, "Reading data and line graphs", "116 to 131",
        do("\U0001F4C9", "Summarise data with its minimum, maximum, mean and median."),
        answers((("Dart data (trials 1-10, 62 students): minimum and maximum", key("1 and 10")),
                 ("Mean and median of that dart data", key("about 7.6 and 8")),
                 ("Line graphs are best for showing", key("change over time")),
                 ("Punjab vs Kerala monthly temperatures", key("Punjab varies much more")),
                 ("West-coast cities (Kovalam, Udupi, Mumbai) get", key("more rain than east-coast cities")))),
        tip("Pick the right graph:", "a line graph joins points over time so trends stand out; a crowded cluster of 52 bars would hide the same story.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "‘Think of a Number’ tricks", "135 to 137",
        do("\U0001F9E0", "Follow the steps with a letter to see why the trick works."),
        answers((("Double, add 4, halve, subtract the start: you always get", key("2")),
                 ("The date trick builds the number", key("100M + 165 + D")),
                 ("Final answer 1269 gives the date", key("4th November")),
                 ("Final answer 394 gives the date", key("29th February")),
                 ("Final answer 296 gives the date", key("31st January")))),
        tip("Subtract the constant:", "because the steps always add 165, subtracting 165 leaves 100M + D, whose last two digits are the day and the rest is the month.")))
    s.append(card(2, "Number pyramids", "137 to 140",
        do("\U0001F53A", "Each box is the sum of the two directly below it."),
        answers((("Top of a 3-row pyramid with bottom a, b, c", key("a + 2b + c")),
                 ("Tops for bottoms (4,13,8), (7,11,3), (10,14,25)", key("38, 32, 63")),
                 ("Top of a 4-row pyramid with bottom a, b, c, d", key("a + 3b + 3c + d")),
                 ("Tops for bottoms (8,19,21,13) and (9,7,5,11)", key("141 and 56")),
                 ("Bottom 1, 2, 3 (Virahanka-Fibonacci): the grid and top", key("3, 5, 8") + " - all Virahanka-Fibonacci numbers"))),
        tip("Weights from Pascal:", "the top of a pyramid weights the bottom row by 1, 2, 1 (three rows) or 1, 3, 3, 1 (four rows) - the binomial numbers.")))
    s.append(card(3, "Grids and the largest product", "141 to 144",
        do("✖️", "Set up the sum or product with a letter, then solve."),
        answers((("Sum of a 2 by 2 calendar grid (top-left a)", key("4a + 16")),
                 ("A 2 by 2 grid adding to 36", key("5, 6, 12, 13") + " (a = 5)"),
                 ("Largest product rule: use the biggest digit as the", key("multiplier") + ", the rest in decreasing order"),
                 ("Largest product from the digits 1, 3, 7", key("31 &times; 7 = 217")),
                 ("Largest product from the digits 3, 5, 9", key("53 &times; 9 = 477")))),
        tip("Tens matter most:", "putting the big digits in the tens places (and the largest as the multiplier) gives the biggest product.")))
    s.append(card(4, "Decoding divisibility tricks", "144 to 145",
        do("\U0001F9EE", "Write a number as 10a + b and the magic becomes algebra."),
        answers((("A 2-digit number minus its reverse equals", key("9(b &minus; a)") + ", always a multiple of 9"),
                 ("The quotient after dividing that difference by 9", key("b &minus; a") + " (the digit difference)"),
                 ("A 2-digit number plus its reverse equals", key("11(a + b)") + ", a multiple of 11"),
                 ("abc + bca + cab equals", key("111(a + b + c) = 3 &times; 37 &times; (a+b+c)")),
                 ("abcabc divided by 7, 11 and 13 gives back", key("abc") + " (since abcabc = abc &times; 1001)")),
        ),
        tip("1001 = 7 &times; 11 &times; 13:", "repeating a 3-digit block multiplies it by 1001, so dividing by 7, 11 and 13 in turn returns the original number.")))
    s.append(card(5, "Algebra word problems (Figure it Out)", "145 to 147",
        do("\U0001F4DD", "Name the unknown, build one equation, then solve."),
        answers((("Three doubling ponds, equal flowers in each shrine: flowers to start / placed", key("7 to start, 8 in each shrine")),
                 ("A farm: 55 heads and 150 legs of horses and hens", key("20 horses and 35 hens")),
                 ("Mother is 5 times her daughter; in 6 years 3 times: the daughter now", key("6 years")),
                 ("Naina has twice Gauri's cows; giving 3 makes them equal", key("Gauri 6, Naina 12")),
                 ("Dosa cart (rent " + R + "5000, cost " + R + "10): price for " + R + "2000 profit on 100 dosas", key(R + "80") + "; at " + R + "50 each, sell 175"),
                 ("Karim and the genie (double, pay 8, left with 8 after 3 rounds): starting coins", key("7")))),
        tip("One letter is enough:", "write the second quantity in terms of the first (hens = 55 &minus; horses), so a single equation solves the whole puzzle.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Area of rectangles and triangles", "148 to 157",
        do("▭", "Area is the number of unit squares a region holds."),
        answers((("Area of a rectangle", key("length &times; width")),
                 ("A 7 cm by 4 cm rectangle, and each triangle its diagonal makes", key("28 sq. cm, 14 sq. cm")),
                 ("Can perimeter measure area", key("No") + " - same perimeter can give different areas"),
                 ("Area of a triangle", key("&frac12; &times; base &times; height")),
                 ("Triangles with base 4 & height 3 / base 5 & height 3.2", key("6 and 8 sq. cm")),
                 ("Isosceles &Delta;SUB when half of it, &Delta;SEB, has area 24", key("48 sq. units")))),
        tip("Half a rectangle:", "a diagonal cuts a rectangle into two congruent triangles, which is why a triangle's area is half of base &times; height.")))
    s.append(card(2, "Altitudes and triangle facts", "155 to 159",
        do("\U0001F4D0", "The same area can be found from different base-height pairs."),
        answers((("Area of &Delta;ABC with base BC = 6 and height AX = 4", key("12 sq. units")),
                 ("Its altitude BY onto AC = 8 (from area 12)", key("BY = 3 units")),
                 ("A line from a vertex to the midpoint of the opposite side", key("splits the triangle into two equal areas")),
                 ("The two diagonals of a rectangle make", key("four triangles of equal area")),
                 ("With M, N the midpoints of XY, XZ, area of &Delta;XMN is", key("one quarter of &Delta;XYZ")))),
        tip("Two ways, one area:", "writing the area with each base-height pair lets you solve for an unknown height, as with &frac12; &times; 8 &times; BY = 12.")))
    s.append(card(3, "Area of any polygon", "159 to 160",
        do("\U0001F9E9", "Split a polygon into triangles and add their areas."),
        answers((("Any polygon can be divided into", key("triangles")),
                 ("Quadrilateral ABCD, AC = 22, BM = DN = 3 (both perpendicular to AC)", key("66 sq. cm")),
                 ("To find a regular hexagon's area you need", key("its side and the distance from centre to a side")),
                 ("Area of a quadrilateral split by a diagonal", key("the sum of the two triangle areas")))),
        tip("Diagonal does it:", "joining one diagonal of a quadrilateral makes two triangles, so &frac12; &times; 22 &times; 3 twice gives the area, 66 sq. cm.")))
    s.append(card(4, "Parallelograms and rhombuses", "161 to 166",
        do("\U0001F537", "Dissect a parallelogram into a rectangle of the same area."),
        answers((("Area of a parallelogram", key("base &times; height")),
                 ("Parallelograms: base 7 ht 4 / base 5 ht 3 / base 4.8 ht 5 / base 4.4 ht 2", key("28, 15, 24, 8.8 sq. cm")),
                 ("QN when the parallelogram's area is 12 &times; 6 = 72 and side PS = 7.6", key("72 &divide; 7.6 &asymp; 9.47 cm")),
                 ("Rectangle vs parallelogram of the same sides 5 and 4", key("the rectangle has the greater area")),
                 ("Area of a rhombus", key("&frac12; &times; product of its diagonals")),
                 ("Rhombus with diagonals 20 cm and 15 cm", key("150 sq. cm")))),
        tip("Height, not slant:", "a parallelogram's area uses the perpendicular height, so leaning it over (keeping the sides) shrinks the area below the rectangle's.")))
    s.append(card(5, "Trapeziums and real-life areas", "167 to 171",
        do("\U0001F4CF", "A trapezium is half the height times the sum of the parallel sides."),
        answers((("Area of a trapezium", key("&frac12; &times; height &times; sum of parallel sides")),
                 ("Parallel sides 24 m and 36 m, height 14 m", key("420 sq. m")),
                 ("Parallel sides 14 in and 6 in, height 10 in", key("100 sq. in")),
                 ("Parallel sides 12 ft and 18 ft, height 8 ft", key("120 sq. ft")),
                 ("A regular hexagon split into trapezium : triangle : rhombus", key("3 : 1 : 2")),
                 ("Area of an A4 sheet (21 cm by 29.7 cm)", key("623.7 sq. cm") + "; 1 sq. in = 6.4516 sq. cm"))),
        tip("Two copies trick:", "two copies of a trapezium join into a parallelogram of base (a + b) and height h, so one trapezium is &frac12; h(a + b).")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Fractions in Disguise.pdf",
         title="Fractions in Disguise", unit="Ganita Prakash II &middot; Percentages", build=ch1),
    dict(number=2, file="02 - The Baudhayana-Pythagoras Theorem.pdf",
         title="The Baudhayana-Pythagoras Theorem", unit="Ganita Prakash II &middot; Pythagoras Theorem", build=ch2),
    dict(number=3, file="03 - Proportional Reasoning-2.pdf",
         title="Proportional Reasoning-2", unit="Ganita Prakash II &middot; Proportion", build=ch3),
    dict(number=4, file="04 - Exploring Some Geometric Themes.pdf",
         title="Exploring Some Geometric Themes", unit="Ganita Prakash II &middot; Fractals and Solids", build=ch4),
    dict(number=5, file="05 - Tales by Dots and Lines.pdf",
         title="Tales by Dots and Lines", unit="Ganita Prakash II &middot; Data Handling", build=ch5),
    dict(number=6, file="06 - Algebra Play.pdf",
         title="Algebra Play", unit="Ganita Prakash II &middot; Algebra", build=ch6),
    dict(number=7, file="07 - Area.pdf",
         title="Area", unit="Ganita Prakash II &middot; Area", build=ch7),
]

SOLUTIONS = CHAPTERS
