"""Class 5 Maths Mela (English): illustrated solution cards.

Same house style as the Class 1 and Class 2 modules (class1_maths_en,
class2_maths_en). Every answer is read from the official NCERT pages
(eemm1 series, Reprint 2026-27), which are image-based, so counts and
numbers were read from the rendered pages. Items that depend on the
child or on a picture the reader must look at are marked as own /
"look at your book" instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Numbers beyond 10,000", "2 to 4",
        do("\U0001F522", "Ten thousands make the new TTh place. Write the number and its name."),
        answers(((" 10 thousands joined together", key("10,000") + " (ten thousand)"),
                 ("Ten thousand thirty-three", key("10,033")),
                 ("Ten thousand four hundred fifty-eight", key("10,458")),
                 ("Thirteen thousand five hundred twenty", key("13,520")),
                 ("Forty-five thousand eight hundred sixty-seven", key("45,867")))),
        tip("Place value:", "after Ones, Tens, Hundreds and Thousands comes Ten Thousand (TTh). A comma is put before the last three digits to read big numbers.")))
    s.append(card(2, "Number names and ordering", "6",
        do("✏️", "Write the number name, then arrange in order."),
        answers((("7,209", key("Seven thousand two hundred nine")),
                 ("10,599", key("Ten thousand five hundred ninety-nine")),
                 ("Fifty-six thousand four hundred ninety-one", key("56,491")),
                 ("Ninety thousand nine", key("90,009")),
                 ("Increasing: 40,347  34,407  40,473  34,740  73,404  74,430  47,340  18,926",
                  key("18,926, 34,407, 34,740, 40,347, 40,473, 47,340, 73,404, 74,430")))),
        tip("Compare:", "line the numbers up by place value and compare the biggest place first.")))
    s.append(card(3, "Continue the patterns", "5",
        do("➕", "Find the jump, then carry the pattern on."),
        answers((("456, 567, 678, ...", key("789, 900, 1011, 1122") + " (add 111)"),
                 ("1,050, ___, 3,150, 4,200, ...", key("2,100") + " then 5,250, 6,300 (add 1,050)"),
                 ("5,501, 6,401, 7,301, ...", key("8,201, 9,101, 10,001, 10,901") + " (add 900)"),
                 ("10,105, 10,125, ...", key("10,145, 10,165, 10,185") + " (add 20)"),
                 ("73,005, 72,004, ...", key("71,003, 70,002, 69,001") + " (take away 1,001)"),
                 ("82,350, 83,350, ...", key("84,350, 85,350, 86,350") + " (add 1,000)"))),
        tip("A pattern:", "work out how much is added or taken away each step, then keep doing it.")))
    s.append(card(4, "Nearest ten, hundred and thousand", "7 and 8",
        do("\U0001F407", "Round each number by jumping to the closer neighbour."),
        answers((("3,176 -> nearest ten / hundred / thousand", key("3,180 / 3,200 / 3,000")),
                 ("4,017 -> ...", key("4,020 / 4,000 / 4,000")),
                 ("5,789 -> ...", key("5,790 / 5,800 / 6,000")),
                 ("8,203 -> ...", key("8,200 / 8,200 / 8,000")),
                 ("Same when rounded to nearest 100 and nearest 1,000?", key("7,030 and 6,999") + " (both round to 7,000)"))),
        tip("Rounding:", "look at the next smaller place; 5 or more rounds up, less than 5 rounds down.")))
    s.append(card(5, "Travel distances and trips", "10",
        do("\U0001F6B2", "Multiply or divide for each travel problem."),
        answers((("A cyclist does 15 km/hour. In 4 hours?", key("60 km")),
                 ("461 girls + 439 boys go on a trip - how many people?", key("900")),
                 ("Cars that seat 4 each for 900 people", key("225 cars")),
                 ("Minibuses that seat 25 each", key("36 minibuses")),
                 ("Aeroplanes that seat 180 each", key("5 aeroplanes")))),
        tip("How many vehicles:", "divide the total number of people by how many fit in one vehicle.")))
    s.append(card(6, "Expanded form and notes", "14 and 15",
        do("\U0001F9FE", "Break numbers into their place values and into notes."),
        answers((("8,062 in expanded form", key("8,000 + 60 + 2")),
                 ("23,004 in expanded form", key("20,000 + 3,000 + 4")),
                 ("How many " + R + "10 notes in " + R + "7,934?", key("793")),
                 ("How many " + R + "100 notes in " + R + "7,934?", key("79")),
                 ("How many " + R + "500 notes in " + R + "65,342?", key("130") + " (130 x 500 = 65,000)"))),
        tip("Notes:", "the number of " + R + "10 notes is the number with the last zero dropped; " + R + "100 notes drop two places.")))
    s.append(card(7, "Pastime mathematics puzzles", "11 to 13",
        do("\U0001F9E9", "Solve the travelling-time puzzles."),
        answers((("River crossing: lion, sheep and grass, one at a time",
                  key("7 trips") + " - take the sheep over, come back; take the lion over, bring the sheep back; take the grass over, come back; take the sheep over"),
                 ("Pile of pebbles (two equal piles of 7): how to always win?",
                  "be the " + key("second player") + " and copy the other player's move in the other pile, keeping the piles equal"),
                 ("Swap-and-subtract digits until one digit is left - what do you get?",
                  key("always 9") + " (every difference is a multiple of 9)"))),
        tip("Why 9:", "a 2-digit number minus the number with its digits swapped is always a multiple of 9, so the digit sum ends at 9.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Equivalent fractions", "18 to 21",
        do("\U0001F967", "The same part of a whole can have many names."),
        answers((("1/2 = ?", key("2/4 = 3/6 = 4/8 = 5/10") + " (all one half)"),
                 ("1/3 = ?", key("2/6 = 3/9 = 4/12 = 8/24 = 12/36")),
                 ("2/5 = ?", key("4/10 = 6/15 = 8/20 = 20/50 = 40/100")),
                 ("Make 1/2 into twelfths", key("6/12")),
                 ("How many 1/5 pieces make a whole?", key("5")))),
        tip("How to make them:", "multiply the top and the bottom by the same number; the fraction keeps the same value.")))
    s.append(card(2, "How many small pieces fit?", "19",
        do("\U0001F9E9", "Count how many small equal pieces make the fraction."),
        answers((("How many 1/6 make 1/3?", key("2")),
                 ("How many 1/8 make 1/4?", key("2")),
                 ("How many 1/8 make 1/2?", key("4")),
                 ("How many 1/12 make 1/2 / 1/3 / 1/4 / 1/6?", key("6 / 4 / 3 / 2")))),
        tip("Why:", "if 12 small pieces make a whole, then half the whole is 6 of them.")))
    s.append(card(3, "Fill the box; tick the equivalent", "22",
        do("✔️", "Make the fractions equal, and tick the pairs that match."),
        answers((("2/5 = ?/10", key("4/10")),
                 ("3/4 = ?/16", key("12/16")),
                 ("5/9 = 25/?", key("45")),
                 ("Which pairs are equivalent: 3/5 & 6/10,  4/12 & 2/6,  6/9 & 1/3?",
                  key("3/5 = 6/10 and 4/12 = 2/6") + "; 6/9 is 2/3, not 1/3"))),
        tip("Check:", "cross-multiply or simplify both fractions and see if they match.")))
    s.append(card(4, "Compare fractions", "22 and 23",
        do("⚖️", "Same bottom: bigger top wins. Same top: smaller bottom wins."),
        answers((("1/4 ___ 3/4", key("1/4 < 3/4")),
                 ("5/7 ___ 2/7", key("5/7 > 2/7")),
                 ("4/6 ___ 4/5 (same numerator)", key("4/6 < 4/5")),
                 ("3/8 ___ 3/7", key("3/8 < 3/7")),
                 ("2/7 ___ 2/5", key("2/7 < 2/5")),
                 ("6/9 ___ 6/10", key("6/9 > 6/10")))),
        tip("Same numerator:", "the more pieces you cut a whole into, the smaller each piece is.")))
    s.append(card(5, "Fractions greater than one", "24 to 28",
        do("\U0001F35E", "Add up the half or quarter pieces and write as a mixed number."),
        answers((("5 pieces of 1/2 paratha", key("5/2 = 2 1/2 parathas")),
                 ("6 pieces of 1/2", key("6/2 = 3 parathas")),
                 ("7 pieces of 1/2", key("7/2 = 3 1/2 parathas")),
                 ("9 pieces of 1/4", key("9/4 = 2 1/4 parathas")),
                 ("Which are greater than 1: 5/4, 3/9, 7/3, 2/5, 12/8?", key("5/4, 7/3 and 12/8") + " (top bigger than bottom)"))),
        tip("Greater than 1:", "a fraction is more than a whole when the top number is bigger than the bottom.")))
    s.append(card(6, "Compare using 1 and 1/2", "29",
        do("\U0001F9ED", "Use 1 (and 1/2) as a yardstick to compare."),
        answers((("8/7 ___ 9/15", key("8/7 > 9/15") + " (8/7 is more than 1, 9/15 is less)"),
                 ("13/20 ___ 17/15", key("13/20 < 17/15")),
                 ("7/6 ___ 8/8", key("7/6 > 8/8") + " (8/8 = 1)"),
                 ("4/8 and 3/6 compared with 1/2", key("both equal 1/2")))),
        tip("A yardstick:", "if one fraction is less than a half or a whole and the other is more, you know at once which is bigger.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Angles are turns", "33 and 34",
        do("\U0001F504", "Name each angle by how big a turn it is."),
        answers((("A quarter (1/4) turn", key("a right angle")),
                 ("Less than a quarter turn", key("an acute angle")),
                 ("More than a quarter but less than a half turn", key("an obtuse angle")),
                 ("Two quarter turns (a half turn)", key("a straight angle")))),
        tip("A turn makes an angle:", "the more you turn, the bigger the angle. A right angle is a square corner.")))
    s.append(card(2, "The angle-measuring tool", "36 and 37",
        do("\U0001F7E0", "Fold a circle into 8 equal parts and turn the straw."),
        answers((("A 1/8 turn makes", key("half a right angle") + " (an acute angle)"),
                 ("A 2/8 (= 1/4) turn makes", key("a right angle")),
                 ("A 4/8 (= 1/2) turn makes", key("a straight angle")),
                 ("A 3/8 turn (1/4 + 1/8)", key("an obtuse angle")))),
        tip("Measuring in turns:", "eight 1/8-pieces make a full turn, so each piece is half of a right angle.")))
    s.append(card(3, "Turns of the minute hand", "39 and 40",
        do("⏰", "The minute hand goes right round (60 minutes) in one full turn."),
        answers((("15 minutes", key("1/4 turn")),
                 ("30 minutes", key("1/2 turn")),
                 ("45 minutes", key("3/4 turn")),
                 ("1/12 of a full turn", key("5 minutes")),
                 ("1/6 of a full turn", key("10 minutes")),
                 ("4/12 (1/3) of a full turn", key("20 minutes")),
                 ("A full circle", key("60 minutes")))),
        tip("Clock sense:", "a full turn is 60 minutes, so a quarter turn is 15 minutes and a twelfth is 5 minutes.")))
    s.append(card(4, "Which direction?", "40",
        do("\U0001F300", "The way clock hands move is clockwise; the other way is anti-clockwise."),
        answers((("The way a clock's hands move", key("clockwise")),
                 ("The opposite way", key("anti-clockwise")),
                 ("Opening a tap or unscrewing a lid usually turns", key("anti-clockwise")))),
        tip("Remember:", "clockwise follows 12 -> 3 -> 6 -> 9; anti-clockwise goes the other way round.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Addition and subtraction are linked", "44",
        do("\U0001F501", "Every addition fact gives you two subtraction facts, and the other way round."),
        answers((("If 46 + 21 = 67, then 67 - 21 and 67 - 46", key("46 and 21")),
                 ("If 189 + 98 = 287, then 287 - 98 and 287 - 189", key("189 and 98")),
                 ("If 78 + 164 = 242", key("242 - 164 = 78 and 242 - 78 = 164")),
                 ("If 921 - 137 = 784", key("137 + 784 = 921 and 921 - 784 = 137")),
                 ("Minibus: 18 l of fuel becomes 65 l - how much filled?", key("47 l")))),
        tip("Fact family:", "the three numbers in an addition make two addition facts and two subtraction facts.")))
    s.append(card(2, "Patterns in consecutive sums", "46",
        do("\U0001F9EE", "The sum of consecutive numbers is the count times the middle value."),
        answers((("67 + 68 + 69", key("204") + " (3 x 68)"),
                 ("24 + 25 + 26 + 27", key("102") + " (2 x 51)"),
                 ("48 + 49 + 50 + 51 + 52", key("250") + " (5 x 50)"),
                 ("237 + 238 + 239 + 240 + 241 + 242", key("1,437") + " (3 x 479)"))),
        tip("A shortcut:", "pair the first and last numbers; each pair adds to the same total.")))
    s.append(card(3, "Adding large numbers", "46 to 48",
        do("➕", "Line up the places and add, carrying where needed."),
        answers((("North-South Corridor: 1,855 km + 1,862 km", key("3,717 km")),
                 ("1,234 + 12,345", key("13,579")),
                 ("46,120 + 12,890", key("59,010")),
                 ("Road trip 1,600 + 590 + 670 + 1,055 km", key("3,915 km")))),
        tip("Carrying:", "add one column at a time; if a column makes ten or more, carry to the next place.")))
    s.append(card(4, "Subtracting large numbers", "49 and 50",
        do("➖", "Line up the places and take away, borrowing where needed."),
        answers((("Longest routes: 15,150 km - 10,228 km", key("4,922 km")),
                 ("15,324 - 11,780", key("3,544")),
                 ("5,423 - 423", key("5,000")),
                 ("77,777 - 777", key("77,000")))),
        tip("Borrowing:", "if a column is too small to subtract, open one from the next-higher place.")))
    s.append(card(5, "Clever shortcuts", "51 and 52",
        do("\U0001F9E0", "Use friendly numbers to add and subtract in your head."),
        answers((("877 + ___ = 1,000", key("123")),
                 ("4,103 + ___ = 10,000", key("5,897")),
                 ("187 - 99", key("88") + " (take 100, add 1 back)"),
                 ("763 - 99", key("664")),
                 ("32 - ___ = 9", key("23")))),
        tip("Subtracting 99:", "take away 100 and then add 1 back - it is quicker than borrowing.")))
    s.append(card(6, "Even and odd numbers", "54",
        do("\U0001F535", "Even numbers pair up fully; odd numbers have one left over."),
        answers((("Even among 297, 498, 724, 100, 199, 846, 222", key("498, 724, 100, 846, 222")),
                 ("even + even", key("even")),
                 ("odd + odd", key("even")),
                 ("odd + even", key("odd")),
                 ("Torch ON/OFF after the 23rd press?", key("ON") + " (odd press = ON)"))),
        tip("How to tell:", "a number is even if its last digit is 0, 2, 4, 6 or 8; odd if it ends in 1, 3, 5, 7 or 9.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Units of length", "59 and 62",
        do("\U0001F4CF", "Small lengths use mm and cm; long ones use m and km."),
        answers((("10 mm", key("1 cm")),
                 ("100 cm", key("1 m")),
                 ("1,000 m", key("1 km")),
                 ("'Kilo' stands for", key("thousand")))),
        tip("Choose the unit:", "a pencil is measured in cm, a room in m and the distance between towns in km.")))
    s.append(card(2, "How many ropes make 1 km?", "59",
        do("\U0001FAA2", "Find how many ropes of each length make up 1,000 m."),
        answers((("1,000 m rope", key("1")),
                 ("100 m rope", key("10")),
                 ("10 m rope", key("100")),
                 ("200 m rope", key("5")),
                 ("500 m rope", key("2")),
                 ("250 m rope", key("4")))),
        tip("Why:", "a kilometre is 1,000 m, so divide 1,000 by the rope's length.")))
    s.append(card(3, "Adding and subtracting lengths", "65 and 66",
        do("➕", "Keep the same units lined up, then add or subtract."),
        answers((("Ribbon 3 m 75 cm + 2 m 25 cm", key("6 m")),
                 ("Cable 63 m - 16 m 75 cm left", key("46 m 25 cm")),
                 ("Cable car 2 km 300 m + 2 km 650 m", key("4 km 950 m")),
                 ("Sanchi 48 km 700 m from Bhopal, waterfall 17 km 900 m - how far apart?", key("30 km 800 m")))),
        tip("Remember:", "100 cm make 1 m and 1,000 m make 1 km, so regroup just as with ordinary numbers.")))
    s.append(card(4, "Compare lengths and find the difference", "66",
        do("⚖️", "Change to the same unit, circle the bigger, then subtract."),
        answers((("11 mm and 1 cm", key("11 mm bigger; difference 1 mm")),
                 ("20 cm and 201 mm", key("201 mm bigger; difference 1 mm")),
                 ("2 m and 245 cm", key("245 cm bigger; difference 45 cm")),
                 ("5,678 m and 6 km", key("6 km bigger; difference 322 m")))),
        tip("Same unit first:", "you can only compare and subtract once both lengths are in the same unit.")))
    s.append(card(5, "Multiplying and dividing lengths", "66 and 67",
        do("✖️", "Scale a length up by multiplying or share it by dividing."),
        answers((("Shirt cloth 1 m 80 cm for 20 children", key("36 m")),
                 ("Cloth: 5 m costs " + R + "100, so 1 m costs", key(R + "20")),
                 ("Embroidery: 50 cm sari needs 1 m thread, so a 5 m border needs", key("10 m") + " (cost " + R + "500)"),
                 ("Road 12 km 600 m laid equally over 6 days", key("2 km 100 m each day")))),
        tip("Scaling:", "break the length into its two units, multiply or divide each, then join them back up.")))
    s.append(card(6, "Other units of length", "68",
        do("\U0001F4CF", "Height is often measured in feet and inches."),
        answers((("1 inch", key("about 2 cm 5 mm")),
                 ("1 foot", key("12 inches, about 30 cm")))),
        tip("Everyday units:", "a person's height is usually given in feet and inches; a ruler often shows both cm and inches.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Order does not matter", "72",
        do("✖️", "Turning a multiplication around does not change the answer."),
        answers((("2 x 3 and 3 x 2", key("both 6")),
                 ("5 x 8 and 8 x 5", key("both 40")),
                 ("6 x 13 and 13 x 6", key("both 78")),
                 ("9 x 0 and 0 x 9", key("both 0")),
                 ("20 x 50", key("1,000")),
                 ("80 x 10", key("800")))),
        tip("By 10 and 100:", "multiplying by 10 adds one zero, by 100 adds two zeros.")))
    s.append(card(2, "Doubling and halving", "75",
        do("\U0001F501", "Double one number and halve the other - the product stays the same."),
        answers((("3 x 18 = 6 x 9", key("54")),
                 ("22 x 5 = 11 x 10", key("110")),
                 ("14 x 3 (= 7 x 6)", key("42")),
                 ("16 x 4 (= 8 x 8)", key("64")),
                 ("35 x 14 (= 70 x 7)", key("490")))),
        tip("Why it helps:", "it turns an awkward multiplication into an easy one, like x10.")))
    s.append(card(3, "Multiplying larger numbers", "78 to 84",
        do("\U0001F9EE", "Split a number into its place values, multiply each, then add."),
        answers((("Dairy: 268 villagers x 4 cows", key("1,072 cows")),
                 ("Compost: " + R + "24 x 150 kg", key(R + "3,600")),
                 ("35 x 12", key("420")),
                 ("123 x 84", key("10,332")),
                 ("159 x 324", key("51,516")),
                 ("807 x 5", key("4,035")))),
        tip("Place value:", "35 x 12 is 35x10 plus 35x2; add the two partial products.")))
    s.append(card(4, "Build on a product you know", "87",
        do("\U0001F9E0", "If you know one product, you can reach nearby ones."),
        answers((("Given 17 x 23 = 391, find 17 x 24", key("408") + " (add one more 17)"),
                 ("17 x 22", key("374") + " (take away one 17)"),
                 ("16 x 23", key("368") + " (take away one 23)"),
                 ("18 x 23", key("414") + " (add one more 23)"))),
        tip("One more group:", "17 x 24 is 17 x 23 plus another 17; 18 x 23 is 17 x 23 plus another 23.")))
    s.append(card(5, "The gold coins puzzle", "88 and 89",
        do("\U0001FA99", "Which reward grows fastest over 7 days?"),
        answers((("Start 5, double every day for 7 days", key("640 coins")),
                 ("Start 3, triple every day for 7 days", key("6,561 coins")),
                 ("Start 1, multiply by 5 every day for 7 days", key("78,125 coins")),
                 ("Who gets the most?", key("Minister 3") + " - multiplying by 5 grows the fastest"))),
        tip("Growing fast:", "multiplying by a bigger number each day beats a bigger start.")))
    s.append(card(6, "Multiplication patterns", "89 and 90",
        do("\U0001F524", "Spot the pattern and fill the next line."),
        answers((("16 x 22 (from 16 x 44 = 704)", key("352")),
                 ("11 x 54", key("594")),
                 ("1111 x 1111", key("1,234,321")),
                 ("45 x 45", key("2,025")),
                 ("1,234 x 9 + 4", key("11,110")))),
        tip("Patterns:", "11 x 11 = 121, 111 x 111 = 12,321 - the digits climb up and back down.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Regular shapes and tessellation", "94",
        do("\U0001F536", "A regular shape has equal sides. Some fit around a point with no gaps."),
        answers((("A shape with all sides equal is", key("a regular shape")),
                 ("How many equilateral triangles fit around a point?", key("6")),
                 ("How many squares fit around a point?", key("4")),
                 ("How many regular hexagons fit around a point?", key("3")),
                 ("Do regular pentagons tessellate?", key("No") + " - they leave gaps"))),
        tip("Tessellation:", "shapes tessellate when copies fit together with no gaps and no overlaps.")))
    s.append(card(2, "Types of triangles", "97",
        do("\U0001F53A", "Triangles are named by their sides (and angles)."),
        answers((("All three sides equal", key("equilateral triangle") + " (all angles equal too)"),
                 ("Two sides equal", key("isosceles triangle") + " (two angles equal)"),
                 ("No sides equal", key("scalene triangle")))),
        tip("Fold to check:", "folding an isosceles or equilateral triangle shows its equal angles matching up.")))
    s.append(card(3, "Which quadrilateral am I?", "100",
        do("⬜", "Match each description to its four-sided shape."),
        answers((("All angles right, but not all sides equal", key("rectangle")),
                 ("All sides equal, but not all angles right", key("rhombus")),
                 ("All sides equal and all angles right", key("square")),
                 ("Two pairs of equal sides, no right angles", key("parallelogram")),
                 ("Opposite angles equal and sides make right angles", key("rectangle (or square)")))),
        tip("Many fit:", "a square is also a rectangle and a rhombus, so some clues describe more than one shape.")))
    s.append(card(4, "Painting a big cube", "102",
        do("\U0001F9CA", "27 small cubes make a big cube painted red on the outside."),
        answers((("Small cubes with 3 red faces (corners)", key("8")),
                 ("With 2 red faces (edges)", key("12")),
                 ("With 1 red face (face centres)", key("6")),
                 ("With no red face (the middle)", key("1")))),
        tip("Where they are:", "corners touch three faces, edges two, face-centres one and the hidden middle cube none.")))
    s.append(card(5, "The shape sequence puzzle", "102",
        do("\U0001F9E9", "Place 2 squares, 2 triangles, a circle, a hexagon and a rectangle by the clues."),
        answers([("The order that fits every clue",
                  key("circle, square, rectangle, triangle, square, triangle, hexagon"))]),
        tip("Logic clues:", "start from 'circle left of square' and 'square between circle and rectangle', then place the rest.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Comparing weights", "107",
        do("⚖️", "Change to the same unit, then compare."),
        answers((("Fruits: Watermelon 3 kg, Pineapple 1 kg 750 g, Apples 1 kg 250 g, Mangoes 2 kg - heaviest?", key("Watermelon")),
                 ("Lightest?", key("Apples")),
                 ("Descending order", key("Watermelon, Mangoes, Pineapple, Apples")),
                 ("1 kg 600 g ___ 1,700 g", key("1 kg 600 g < 1,700 g")),
                 ("10 kg 35 g ___ 10035 g", key("equal")),
                 ("5 kg 50 g ___ 4 kg 500 g", key("5 kg 50 g > 4 kg 500 g")))),
        tip("Same unit first:", "1 kg 600 g is 1,600 g, which is less than 1,700 g.")))
    s.append(card(2, "Units of weight", "110",
        do("\U0001F9EE", "Weights go from tiny milligrams up to heavy tonnes."),
        answers((("1,000 mg", key("1 g")),
                 ("1,000 g", key("1 kg")),
                 ("100 kg", key("1 quintal")),
                 ("10 quintals", key("1 tonne")))),
        tip("Choose the unit:", "a tablet is weighed in mg, vegetables in kg and a truckload of grain in quintals or tonnes.")))
    s.append(card(3, "Adding and subtracting weights", "110",
        do("➕", "Add or subtract the grams and the kilograms, regrouping at 1,000 g."),
        answers((("Rice 2 kg 500 g + 1 kg 750 g", key("4 kg 250 g")),
                 ("How much more for home than for Pongal? (2 kg 500 g - 1 kg 750 g)", key("750 g")),
                 ("900 g + 7,000 g", key("7 kg 900 g")))),
        tip("Regroup at 1,000:", "when the grams add up to 1,000 or more, carry 1 kg over.")))
    s.append(card(4, "Cost by weight", "113",
        do("\U0001F9FE", "Use the price of one amount to find the cost of another."),
        answers((("5 kg tomatoes cost " + R + "73, so 10 kg", key(R + "146")),
                 ("16 kg newspaper at " + R + "8 per kg", key(R + "128")),
                 ("20 kg iron at " + R + "200 per 10 kg", key(R + "400")),
                 ("10 kg plastic at " + R + "30 per 5 kg", key(R + "60")))),
        tip("Scale it:", "double the weight and double the cost; find the cost of 1 unit first if the weights do not match.")))
    s.append(card(5, "Measuring capacity", "113",
        do("\U0001F964", "Litres and millilitres measure how much liquid a container holds."),
        answers((("1 litre", key("1,000 ml")),
                 ("Two 500 ml bottles", key("1,000 ml = 1 l")),
                 ("Muskaan drinks 3 l; refills of a 500 ml bottle", key("6 times")),
                 ("A bucket holds about 20 ___", key("litres") + " (not ml)"))),
        tip("Right unit:", "a spoonful of medicine is in ml; a bucket or a big pot is measured in litres.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Sharing equally (division)", "122",
        do("➗", "Division splits a total into equal shares, or counts equal groups."),
        answers((("Sabina cycles 160 km in 20 days - per day?", key("8 km")),
                 (R + "4,200 in notes of " + R + "100 - how many notes?", key("42")),
                 (R + "5,500 shared among 5 employees", key(R + "1,100 each")),
                 ("The same " + R + "5,500 among 10 employees", key(R + "550 each") + " - less each"),
                 ("To give each of 10 the same " + R + "1,100, he needs", key(R + "11,000")))),
        tip("More sharers, smaller share:", "the same total split among more people gives each person less.")))
    s.append(card(2, "Dividing by 10 and 100", "122",
        do("\U0001F522", "Dividing by 10 or 100 undoes multiplying by them."),
        answers((("1,800 / 18", key("100")),
                 ("6,100 / 10", key("610")),
                 ("7,200 / 100", key("72")),
                 ("870 / 10", key("87")),
                 ("200 / ___ = 2", key("100")),
                 ("130 / ___ = 13", key("10")))),
        tip("Pattern:", "dividing by 10 drops one zero; dividing by 100 drops two.")))
    s.append(card(3, "Division with remainders", "126",
        do("\U0001F9E9", "Check each answer with N = D x Q + R."),
        answers((("887 / 3", key("295 remainder 2")),
                 ("283 / 8", key("35 remainder 3")),
                 ("745 / 5", key("149 remainder 0")),
                 ("767 / 26", key("29 remainder 13")),
                 ("888 / 67", key("13 remainder 17")))),
        tip("Check it:", "quotient x divisor + remainder should give back the number you started with.")))
    s.append(card(4, "Division word problems", "126",
        do("\U0001F68C", "Decide what to do with the remainder - round up or share it out."),
        answers((("342 students, 41 per bus - buses needed?", key("9 buses") + " (8 full, 1 for the rest)"),
                 ("Picnic " + R + "157 + " + R + "124 + " + R + "136 split 3 ways", key(R + "139 each")),
                 ("250 samosas in packs of 6 or 8 - which wastes less?", key("packs of 6") + " (42 packs, only 2 extra)"),
                 ("Sofia pays " + R + "520 with " + R + "50 and " + R + "20 notes", key("many ways, e.g. 8 fifties + 6 twenties")))),
        tip("Remainder matters:", "for buses you round up so no one is left behind; for sharing money it splits evenly.")))
    s.append(card(5, "Long division of large numbers", "126 to 130",
        do("➗", "Break the number into thousands, hundreds, tens and ones and divide each."),
        answers((("Coconut oil: 4,376 coconuts / 8", key("547 litres")),
                 ("7,032 / 6", key("1,172")),
                 ("3,005 / 5", key("601")),
                 ("2,874 / 14", key("205 remainder 4")))),
        tip("Place by place:", "divide the biggest place first, carry what is left to the next place and go on.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Rotational symmetry", "137 and 138",
        do("\U0001F504", "A shape has rotational symmetry if it looks the same part-way through a full turn."),
        answers((("The letter H", key("Yes") + " - same at a 1/2 turn"),
                 ("A firki (pinwheel)", key("Yes") + " - at 1/4, 1/2 and 3/4 turns"),
                 ("The letter I", key("Yes") + " - at a 1/2 turn"),
                 ("The letter Y", key("No rotational symmetry")))),
        tip("How to test:", "turn the shape; if it matches the original before a full turn, it has rotational symmetry.")))
    s.append(card(2, "Symmetry in digits", "138",
        do("\U0001F522", "Check each digit for mirror (reflection) and turn (rotational) symmetry."),
        answers((("Digits with reflection symmetry", key("0, 1, 3, 8")),
                 ("Digits with rotational (half-turn) symmetry", key("0, 1, 8")),
                 ("Digits with both", key("0, 1, 8")),
                 ("Does 1001 have both symmetries?", key("Yes")))),
        tip("A palindrome helps:", "numbers like 101 or 1881 read the same forwards and backwards and often have symmetry.")))
    s.append(card(3, "Reflection symmetry in designs", "139 and 140",
        do("\U0001FA9E", "A design has reflection symmetry if a mirror line splits it into matching halves."),
        answers((("Line of symmetry", "the fold line where one half exactly covers the other"),
                 ("A design can have", key("only rotational, only reflection, or both")))),
        own("Fold each block-printing design along a line, or turn it, to sort them into only-rotational, only-reflection or both, using the pictures in your book.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Measuring area with a grid", "144 and 145",
        do("\U0001F7E8", "Area is the number of unit squares that cover a region."),
        answers((("Area of a square with 1-unit sides", key("1 unit square")),
                 ("Rectangle A is 3 by 4 units", key("12 unit squares")),
                 ("Rectangle B is 2 by 4 units", key("8 unit squares")),
                 ("Which is largest - A, B or C?", key("A") + " (12 unit squares)"))),
        tip("Count squares:", "put a shape on a square grid and count the squares inside to get its area.")))
    s.append(card(2, "Area and perimeter of rectangles", "152",
        do("\U0001F4D0", "Area = length x breadth; perimeter = the distance all the way round."),
        answers((("A 5 by 5 square", key("area 25 cm square, perimeter 20 cm")),
                 ("A 3 by 8 rectangle", key("area 24 cm square, perimeter 22 cm")),
                 ("A 2 by 2 square", key("area 4 cm square, perimeter 8 cm")))),
        tip("Two measures:", "area tells how much surface is covered; perimeter tells how long the boundary is.")))
    s.append(card(3, "Same area, different perimeter", "149",
        do("\U0001F9E9", "Shapes can share the same area but have different perimeters."),
        answers((("Can two shapes have the same area but different perimeters?", key("Yes")),
                 ("A 1x12 strip and a 3x4 rectangle both have area", key("12 unit squares") + " - but different perimeters (26 vs 14)"))),
        own("On the grid in your book, draw more shapes with the same area as the given one and write each perimeter - the long thin ones have the largest perimeter.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Seconds, minutes and hours", "157",
        do("⏱️", "Seconds measure very short times."),
        answers((("1 minute", key("60 seconds")),
                 ("1 hour", key("60 minutes")),
                 ("Why use seconds in a race?", "they show the " + key("small differences") + " when everyone takes about a minute"))),
        tip("Second hand:", "the thin fast hand is the seconds hand; 60 of its steps move the minute hand by one.")))
    s.append(card(2, "Seconds or minutes?", "157",
        do("\U0001F914", "Estimate how long each activity takes."),
        answers((("Blinking your eyes / snapping fingers", key("seconds")),
                 ("Counting from 1 to 20", key("seconds")),
                 ("Filling / drinking a glass of water", key("seconds")),
                 ("Melting an ice cube", key("minutes")),
                 ("Making a phone call", key("minutes")))),
        tip("Pick the unit:", "quick, one-off actions take seconds; things you wait for take minutes.")))
    s.append(card(3, "Converting time", "162",
        do("\U0001F504", "Multiply by 60 to go minutes to seconds; divide by 60 to go back."),
        answers((("5 min", key("300 sec")),
                 ("320 sec", key("5 min 20 sec")),
                 ("700 sec", key("11 min 40 sec")),
                 ("10 min 13 sec", key("613 sec")),
                 ("15 min 40 sec", key("940 sec")))),
        tip("Back and forth:", "60 seconds make a minute, so 320 sec is 5 whole minutes (300) and 20 left over.")))
    s.append(card(4, "Time word problems", "162",
        do("\U0001F4DA", "Add up the times, trading 60 minutes for an hour."),
        answers((("4 subjects x 50 minutes each", key("3 hours 20 minutes") + " (200 min)"),
                 ("Raghu: 08:00 to 09:05", key("1 hour 5 minutes")))),
        tip("Regroup at 60:", "200 minutes is 3 full hours (180 min) with 20 minutes left over.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Common multiples", "165 and 166",
        do("\U0001F997", "A number you reach by jumping in equal steps is a multiple. Shared ones are common multiples."),
        answers((("Common multiples of 3 and 6", key("6, 12, 18, 24 ...")),
                 ("Common multiples of 4 and 6", key("12, 24, 36, 48 ...")),
                 ("5 common multiples of 2 and 3", key("6, 12, 18, 24, 30")),
                 ("5 common multiples of 5 and 10", key("10, 20, 30, 40, 50")),
                 ("5 common multiples of 6 and 9", key("18, 36, 54, 72, 90")))),
        tip("Why:", "the common multiples of two numbers are the multiples of their lowest common multiple.")))
    s.append(card(2, "Factors and common factors", "167 and 168",
        do("\U0001F9E9", "A factor divides a number exactly. A common factor divides two numbers."),
        answers((("Common factors of 24 and 36", key("1, 2, 3, 4, 6, 12")),
                 ("Common factors of 12 and 13", key("only 1") + " (they are neighbours)"),
                 ("1 and the number itself are always", key("factors")),
                 ("Jumps of 4 reach which of 10, 16, 27, 36, 48?", key("16, 36 and 48")))),
        tip("Neighbours:", "two numbers next to each other (like 12 and 13) share only the factor 1.")))
    s.append(card(3, "Common factors of pairs", "169",
        do("\U0001F50D", "List the factors each number shares."),
        answers((("12 and 16", key("1, 2, 4")),
                 ("8 and 12", key("1, 2, 4")),
                 ("12 and 15", key("1, 3")),
                 ("20 and 5", key("1, 5")),
                 ("6 and 27", key("1, 3")),
                 ("2 and 9", key("only 1")))),
        tip("Check by dividing:", "a number is a common factor only if it divides both numbers with no remainder.")))
    s.append(card(4, "True or false?", "169",
        do("✔️", "Decide if each statement about factors and multiples is true."),
        answers((("Factors of even numbers must be even", key("False") + " (3 is a factor of 6)"),
                 ("Factors of odd numbers cannot be even", key("True")),
                 ("The only common factor of two neighbours is 1", key("True")),
                 ("A common multiple of two neighbours is their product", key("True")),
                 ("0 cannot be a factor of any number", key("True")))),
        tip("Odd and even:", "an odd number has no factor of 2, so none of its factors can be even.")))
    s.append(card(5, "Factor and multiple puzzles", "168 and 169",
        do("\U0001F405", "Use multiples and factors to answer each riddle."),
        answers((("Sher Khan hunts every 3rd day, Bagheera every 5th - together every?", key("15th day")),
                 ("Reach Baloo at 30 but avoid Sher Khan at 25 - jump size?", key("2, 3, 6, 10, 15 or 30") + " (divides 30, not 25)"),
                 ("Meet Kaa at 21 and Akela at 35 - jump size?", key("7") + " (common factor of 21 and 35)"))),
        tip("Meeting up:", "to land on two numbers, your jump must be a common factor of both.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "The four directions", "172 and 173",
        do("\U0001F9ED", "A direction arrow shows North, East, South and West."),
        answers((("The sun rises in the", key("East")),
                 ("Opposite of East", key("West")),
                 ("Opposite of North", key("South")),
                 ("Clockwise from North", key("North, East, South, West")))),
        tip("Remember:", "face the rising sun and East is ahead, West behind, North to your left and South to your right.")))
    s.append(card(2, "Reading a metro map", "175",
        do("\U0001F687", "Different coloured lines show different metro routes."),
        answers((("What do the coloured lines mean?", "each colour is a different " + key("metro route")),
                 ("Qutb Minar station is on the", key("Yellow Line")),
                 ("Supreme Court station is on the", key("Blue Line")),
                 ("A circle on the map is a", key("metro station")))),
        tip("Using a map key:", "the key (legend) tells you what each colour and symbol stands for before you plan a route.")))
    s.append(card(3, "Giving directions on a grid", "177",
        do("\U0001F41C", "Describe a path as a number of steps in a direction."),
        answers((("To reach the laddoos, the ant crawls", key("2 cm towards the East")),
                 ("A route is written as", "a distance in cm and a " + key("direction") + " for each turn"),
                 ("Of several routes to the same place, the best is the", key("shortest")))),
        own("Trace the ant's dotted paths on the grid in your book to fill in the exact cm and directions to the sugar, bread and apple.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Reading a pictograph", "182",
        do("\U0001F6F5", "Each picture stands for a number - here one scooter means 3 two-wheelers."),
        answers((("Monday: 9 scooters", key("27 two-wheelers")),
                 ("Wednesday: 4 scooters", key("12")),
                 ("Friday: 14 scooters", key("42")),
                 ("Which day had the most?", key("Friday")),
                 ("Total over the three days", key("81")),
                 ("How many more on Friday than Wednesday?", key("30")))),
        tip("Mind the scale:", "multiply the number of pictures by what one picture stands for.")))
    s.append(card(2, "Reading a bar graph", "186",
        do("\U0001F4CA", "The height of each bar shows the amount."),
        answers((("Food wasted: Sandwich 5, Paratha 6, Khichdi 8, Puri-Sabzi 7, Idli-Sambar 4 kg - most?", key("Khichdi (8 kg)")),
                 ("Least wasted", key("Idli-Sambar (4 kg)")),
                 ("Total wastage", key("30 kg")),
                 ("If 1 kg feeds 3 children, 30 kg feeds", key("90 children")))),
        tip("Read the height:", "line the top of a bar across to the number scale to read its value.")))
    s.append(card(3, "Recording a day", "182",
        do("⏳", "Raman's day in a table where one tile means 1 hour."),
        answers((("Sleeping (9 tiles)", key("9 hours")),
                 ("In school (6) + studying (2)", key("8 hours")),
                 ("Eating and playing (6) + other (1)", key("7 hours")),
                 ("Total of all activities", key("24 hours") + " - a whole day"))),
        tip("A full day:", "all the hours in the table should add up to 24, the hours in one day.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - We the Travellers — I.pdf",
         title="We the Travellers &mdash; I", unit="Maths Mela &middot; Large Numbers", build=ch1),
    dict(number=2, file="02 - Fractions.pdf",
         title="Fractions", unit="Maths Mela &middot; Fractions", build=ch2),
    dict(number=3, file="03 - Angles as Turns.pdf",
         title="Angles as Turns", unit="Maths Mela &middot; Angles", build=ch3),
    dict(number=4, file="04 - We the Travellers — II.pdf",
         title="We the Travellers &mdash; II", unit="Maths Mela &middot; Addition and Subtraction", build=ch4),
    dict(number=5, file="05 - Far and Near.pdf",
         title="Far and Near", unit="Maths Mela &middot; Length", build=ch5),
    dict(number=6, file="06 - The Dairy Farm.pdf",
         title="The Dairy Farm", unit="Maths Mela &middot; Multiplication", build=ch6),
    dict(number=7, file="07 - Shapes and Patterns.pdf",
         title="Shapes and Patterns", unit="Maths Mela &middot; Shapes", build=ch7),
    dict(number=8, file="08 - Weight and Capacity.pdf",
         title="Weight and Capacity", unit="Maths Mela &middot; Weight and Capacity", build=ch8),
    dict(number=9, file="09 - Coconut Farm.pdf",
         title="Coconut Farm", unit="Maths Mela &middot; Division", build=ch9),
    dict(number=10, file="10 - Symmetrical Designs.pdf",
         title="Symmetrical Designs", unit="Maths Mela &middot; Symmetry", build=ch10),
    dict(number=11, file="11 - Grandmother's Quilt.pdf",
         title="Grandmother&rsquo;s Quilt", unit="Maths Mela &middot; Area and Perimeter", build=ch11),
    dict(number=12, file="12 - Racing Seconds.pdf",
         title="Racing Seconds", unit="Maths Mela &middot; Time", build=ch12),
    dict(number=13, file="13 - Animal Jumps.pdf",
         title="Animal Jumps", unit="Maths Mela &middot; Multiples and Factors", build=ch13),
    dict(number=14, file="14 - Maps and Locations.pdf",
         title="Maps and Locations", unit="Maths Mela &middot; Maps", build=ch14),
    dict(number=15, file="15 - Data Through Pictures.pdf",
         title="Data Through Pictures", unit="Maths Mela &middot; Data Handling", build=ch15),
]
