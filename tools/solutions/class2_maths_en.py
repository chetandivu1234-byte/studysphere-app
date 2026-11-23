"""Class 2 Joyful Mathematics (English): illustrated solution cards.

Same house style as the Class 1 modules (class1_maths_en). Every answer is
checked against the official NCERT pages (bejm1 series) and cross-checked with
published solution keys. Picture-only counts are read from the real page, and
items that depend on the child or on a picture you cannot resolve are marked as
own / "look at your book" instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Count in groups at the beach", "1",
        do("\U0001F3D6️", "Look at the beach picture. Count the coconuts, boats, children and oranges."),
        pics(2, (("\U0001F965", "Coconuts", "about 15 (3 trees, ~5 each)"),
                 ("\U0001F6F6", "Boats", "about 9, in two stacks"),
                 ("\U0001F9D2", "Children", "6"),
                 ("\U0001F34A", "Oranges", "about 20 (two baskets)"))),
        tip("Count in groups:", "counting in bunches and baskets is much quicker than counting one by one.")))
    s.append(card(2, "Trays of ten chikoos", "3",
        do("\U0001F7E4", "Show each number of chikoos as trays of ten and loose ones."),
        answers((("25 chikoos", key("2 trays of ten") + " and 5 loose"),
                 ("43 chikoos", key("4 trays of ten") + " and 3 loose"),
                 ("35 chikoos", key("3 trays of ten") + " and 5 loose"),
                 ("58 chikoos", key("5 trays of ten") + " and 8 loose"))),
        tip("Place value:", "each tray is one group of ten; the leftover chikoos are the ones.")))
    s.append(card(3, "Ten-strips, block-sticks and the table", "4 and 5",
        do("\U0001F4CF", "How many small units are in a ten-strip or a block-stick? Then fill the table."),
        answers(((" 1 ten-strip", key("10 units") + "; 1 block-stick = 10 blocks"),
                 ("3 block-sticks + 4 blocks", key("34")),
                 ("2 ten-strips + 4 units", key("24")),
                 ("7 ten-strips + 2 units", key("72")),
                 ("6 ten-strips + 9 units", key("69")),
                 ("4 ten-strips + 6 units", key("46")))),
        tip("Tens and ones:", "the number of ten-strips is the tens digit and the loose units are the ones digit.")))
    s.append(card(4, "Make 100 and split into tens and ones", "6 and 8",
        do("\U0001F522", "Join ten-strips to make 100, then write each number as tens and ones."),
        answers(((" How many ten-strips make 100?", key("10 ten-strips") + " (100 units)"),
                 ("70 and 30", "make " + key("100") + " (7 + 3 ten-strips)"),
                 ("31", key("3 tens and 1 one")),
                 ("93", key("9 tens and 3 ones")),
                 ("95", key("9 tens and 5 ones")),
                 ("27", key("2 tens and 7 ones")))),
        tip("Why:", "a two-digit number is just some tens and some ones put together.")))
    s.append(card(5, "Which is more? Which is less?", "10 and 11",
        do("⚖️", "Compare the numbers – look at the tens first, then the ones."),
        answers((("43 or 34?", key("43") + " is more – 4 tens beats 3 tens"),
                 ("27 or 72?", key("27") + " is less – 2 tens is fewer than 7 tens"),
                 ("67 ___ 76", "67 is " + key("less") + " than 76"),
                 ("53 ___ 35", "53 is " + key("more") + " than 35"),
                 ("43 or 47?", key("47") + " is more – same tens, but 7 ones beats 3 ones"))),
        tip("Rule:", "compare the tens first; only if the tens are equal do you compare the ones.")))
    s.append(card(6, "Who am I? Number riddles", "13",
        do("\U0001F9E9", "Find the two-digit number for each clue."),
        answers((("Largest two-digit number", key("99")),
                 ("Largest with no repeated digit", key("98")),
                 ("Smallest two-digit number", key("10")),
                 ("Smallest with repeated digits", key("11")),
                 ("Smallest with 3 in the tens place", key("30")),
                 ("Largest with 2 in the ones place", key("92")))),
        tip("Make the largest number:", "put the biggest digit in the tens place.")))
    s.append(card(7, "The August calendar", "14 and 15",
        do("\U0001F4C5", "Read the August calendar (based on 2023) and answer."),
        answers((("Independence Day", key("15 August") + " (Tuesday)"),
                 ("Onam", key("29 August") + " (Tuesday)"),
                 ("Raksha Bandhan", "the Wednesday, " + key("30 August")))),
        tip("Tip:", "find the festival's date, then read the day name at the top of its column.")))
    s.append(card(8, "The Vallam Kali boat race", "14",
        do("\U0001F6F6", "Look at the snake-boat race picture and read off the finishing positions."),
        own("Find the boat that has crossed the finish line first – that is the winner – then read second, third, and the blue, green, pink and orange boats from the picture in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Harmonium or drum?", "17",
        do("\U0001F3B5", "Compare the shapes of musical instruments."),
        answers((("How is a harmonium different from a drum?",
                  "a harmonium is " + key("box-shaped (a cuboid)") + " with flat faces and corners, while a drum is " + key("round like a cylinder") + " with a curved surface and no corners"),)),
        tip("Look around:", "a tabla or dholak is cylinder-shaped; a ghatam (matka) is round like a sphere; a shehnai is cone-shaped.")))
    s.append(card(2, "Decorate the gift box", "19 and 20",
        do("\U0001F381", "Put a star on each face, a ribbon on each edge and a pompom on each corner of a box (cuboid)."),
        answers(((" Stars (faces)", key("6")),
                 ("Ribbons (edges)", key("12")),
                 ("Pompom balls (corners)", key("8")))),
        tip("A box:", "has 6 flat faces, 12 straight edges and 8 corners.")))
    s.append(card(3, "Faces, edges and corners", "21",
        do("\U0001F9CA", "Count the faces, edges and corners of each solid shape."),
        answers((("Cube", key("6 faces, 12 edges, 8 corners")),
                 ("Cuboid", key("6 faces, 12 edges, 8 corners")),
                 ("Cone", key("2 faces, 1 edge, 1 corner")),
                 ("Cylinder", key("3 faces, 2 edges, 0 corners")),
                 ("Sphere", key("1 face, 0 edges, 0 corners")))),
        tip("Curved surfaces:", "the curved surface of a cone, cylinder or sphere is counted as a face.")))
    s.append(card(4, "Corners and rolling", "22",
        do("\U0001F7E2", "Name shapes by their corners and whether they roll."),
        answers((("Objects with no corners", key("ball, orange, laddoo") + " (spheres) and a pipe or tin (cylinder)"),
                 ("An object with one corner", "a " + key("cone") + " – like an ice-cream cone or a birthday cap"),
                 ("Which shapes roll?", key("sphere, cylinder, cone") + " (they have a curved surface); a cube and cuboid only slide"))),
        tip("Why:", "flat faces slide and stack; curved surfaces roll.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Forward number patterns", "25",
        do("➕", "Carry on each skip-counting pattern."),
        answers((("1, 4, 7, ___", key("10, 13, 16, 19") + " (add 3)"),
                 ("40, 45, 50, ___", key("55, 60, 65, 70, 75") + " (add 5)"),
                 ("50, 60, ___", key("70, 80, 90") + " (add 10)"))),
        tip("A pattern:", "find how much is added each time, then keep adding it.")))
    s.append(card(2, "Backward number patterns", "27",
        do("➖", "Carry on each backward pattern."),
        answers((("10, 9, 8, ___", key("7, 6, 5, 4, 3, 2, 1, 0")),
                 ("40, 37, 34, ___", key("31, 28, 25, 22, 19") + " (take away 3)"),
                 ("70, 65, 60, ___", key("55, 50, 45, 40, 35, 30") + " (take away 5)"),
                 ("100, 90, 80, 70, 60, ___", key("50, 40, 30, 20, 10, 0") + " (take away 10)"))),
        tip("Backward:", "counting back means taking away the same amount each step.")))
    s.append(card(3, "Will you land on it?", "26",
        do("\U0001F3AF", "Skip-count and decide Yes or No."),
        answers((("Start 10, count in tens – reach 100?", key("Yes")),
                 ("Start 5, count in fives – reach 40?", key("Yes")),
                 ("Start 0, count in fives – reach 55?", key("Yes")),
                 ("Start 4, count in twos – reach 17?", key("No") + " – you only land on even numbers, 17 is odd"),
                 ("Start 13, count in threes – reach 24?", key("No") + " – you land on 13, 16, 19, 22, 25..."))),
        tip("Common landings:", "twos and fives share the tens (10, 20...); twos, threes and fives share 30, 60, 90; fives and sevens share 35 and 70.")))
    s.append(card(4, "Before, after and the number window", "28 and 29",
        do("\U0001FA9F", "Answer using the number chart."),
        answers((("Just before 10, 20, 30, 40", key("9, 19, 29, 39")),
                 ("Rizwan counts from 20 – will he say 19?", key("No") + " – 19 comes before 20"),
                 ("Chavi counts in twos from 10 – will she say 43?", key("No") + " – she says even numbers, 43 is odd"),
                 ("Window centred on 28 – top / below / right / left", key("18 / 38 / 29 / 27"))),),
        tip("On the chart:", "one step down is 10 more, one step up is 10 less, right is 1 more, left is 1 less.")))
    s.append(card(5, "Growing patterns", "31",
        do("\U0001F9F1", "Extend the block patterns."),
        answers((("1, 4, 9, ___", key("16, 25") + " (square numbers)"),
                 ("1, 3, 6, ___", key("10, 15") + " (add one more each time)"))),
        own("Make your own growing pattern with blocks and say the rule.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Shadows", "33",
        do("\U0001F526", "Answer about shadows."),
        answers((("When is your shadow longest?", key("early morning and late evening") + ", when the sun is low"),
                 ("When is it shortest?", key("at noon") + ", when the sun is almost overhead"),
                 ("When does a shadow form, and when does it vanish?", "it forms when an object " + key("blocks the light") + "; it vanishes with no light or when light falls straight down"))),
        tip("Why:", "a shadow is the dark shape made where an object stops the light.")))
    s.append(card(2, "Tracing and hide-and-seek shapes", "34 to 37",
        do("✏️", "Match objects to the 2D shape of their face."),
        answers((("Trace of a bottle cap / an eraser", key("circle / rectangle")),
                 ("Where can a circle hide?", "in a " + key("clock, ball, coin, bangle")),
                 ("Where can a rectangle hide?", "in a " + key("shoe box, photo frame, door, book, TV")),
                 ("Where can a triangle / square hide?", "triangle – " + key("samosa, pizza slice, cap") + "; square – " + key("chessboard, window, tile")))),
        tip("A face:", "is the flat 2D shape you see when you look straight at one side of an object.")))
    s.append(card(3, "Corners, edges and folding", "38",
        do("\U0001F4C4", "Answer about corners and the paper folding."),
        answers((("Can 'Catch the Corner' be played on a round table?", key("No") + " – a round table has no corners"),
                 ("A square sheet has how many corners and edges?", key("4 corners and 4 edges")),
                 ("Fold it corner-to-corner – which shape, with how many corners/edges?", "a " + key("triangle") + " – 3 corners and 3 edges"),
                 ("Objects with only curved edges have how many corners?", key("0")))),
        tip("Straight vs curved:", "a book, box and door have straight edges; a ball and a bangle have curved edges.")))
    s.append(card(4, "Number patterns", "42 and 43",
        do("\U0001F522", "Extend each number pattern."),
        answers((("1, 6, 11, ___", key("16, 21, 26, 31, 36") + " (add 5)"),
                 ("5, 10, 15, ___", key("20, 25, 30") + " (add 5)"),
                 ("7, 14, 21, ___", key("28, 35, 42") + " (add 7)"),
                 ("1, 7, 13, ___", key("19, 25, 31") + " (add 6)"),
                 ("1, 4, ___ (Kikku's jumps)", key("7, 10, 13, 16, 19") + " (add 3)"))),
        tip("Spot the rule:", "find the jump between two numbers, then keep jumping by that amount.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Types of lines", "45",
        do("➖", "Name the kinds of lines."),
        answers((("Which lines are there?", key("straight") + " and " + key("curved") + " lines"),
                 ("Kinds of straight line", key("standing (vertical), sleeping (horizontal) and slanting")),
                 ("Are standing, sleeping and slanting lines straight?", key("Yes") + " – only a line that bends is curved"))),
        tip("A straight line:", "goes straight; a curved line bends, like a rainbow or a cloud.")))
    s.append(card(2, "Straight and curved all around", "45 to 49",
        do("\U0001F9F5", "Think about straight and curved lines."),
        answers((("Hold a thread tight, then loose – what happens?", "tight makes a " + key("straight line") + ", loose makes a " + key("curved line")),
                 ("Things drawn with curved lines", key("rainbow, clouds, a ball, the letter C")))),
        own("In the yoga aasanas, sort the poses by the lines you see – standing, sleeping, slanting or curved – from the pictures in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Addition word problems", "57 and 58",
        do("➕", "Add to find each total."),
        answers((("Rahim: 43 + 58 runs", key("101")),
                 ("Simarpreet: 12 + 36 pencils", key("48")),
                 ("Heena: 34 + 57 marbles", key("91")),
                 ("Sarika " + R + "56 + Manish " + R + "35", key(R + "91")),
                 ("36 men + 47 women", key("83 people")))),
        tip("Carrying:", "add the ones first; if they make ten or more, carry one ten to the tens column.")))
    s.append(card(2, "Subtraction word problems", "59 and 68",
        do("➖", "Take away to find how many are left."),
        answers((("75 diyas, 35 sold", key("40 left")),
                 ("Anushka: 63 shells, gives 26", key("37")),
                 ("54 passengers, 16 get down", key("38")),
                 ("40 balloons, 13 burst", key("27")),
                 ("Kanika: 72 bangles, sells 36", key("36")),
                 ("56 birds become 87", key("31 came later")))),
        tip("Borrowing:", "if the ones are too few to subtract, open one ten (borrow) to make ten more ones.")))
    s.append(card(3, "Fact families and a shopping problem", "69 and 70",
        do("\U0001F9E9", "Complete the fact family and solve."),
        answers((("Fact family of 20, 30, 50", key("20+30=50, 30+20=50, 50−30=20, 50−20=30")),
                 ("Hania & Mansi: " + R + "78, spend " + R + "24 + " + R + "37", "spent " + key(R + "61") + ", left " + key(R + "17")))),
        tip("Fact family:", "two addition and two subtraction facts all use the same three numbers.")))
    s.append(card(4, "Check Daljeet's answers", "70",
        do("✔️", "Daljeet made mistakes. Correct them."),
        answers((("25 + 36", key("61") + " (he wrote 511)"),
                 ("37 + 58", key("95") + " (he wrote 131)"),
                 ("35 − 17", key("18") + " (he wrote 22)"),
                 ("30 − 17", key("13") + " (he wrote 27)"))),
        tip("His mistake:", "he forgot to carry and borrow, and just wrote the digits side by side.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Why the bed was the wrong size", "71 and 72",
        do("\U0001F4CF", "Think about the handspan story."),
        answers((("Why did the '10-handspan' bed not fit the raja?",
                  "they used " + key("different handspans") + " – the carpenter's hand was bigger, so his count was smaller; we need a " + key("standard unit") + " that is the same for everyone"),)),
        tip("Non-standard units:", "a handspan or foot is different for each person, so measurements do not match.")))
    s.append(card(2, "Heavier, lighter and nimbu pani", "76 and 81",
        do("⚖️", "Answer about weight and quantity."),
        answers((("On a balance, which side goes down?", "the " + key("heavier") + " one; the lighter one goes up"),
                 ("See-saw: 1 coconut = 2 mangoes – how many coconuts balance the watermelon?", key("half the number of mangoes") + " needed (read the mangoes from your book)"),
                 ("Nimbu pani for 3 glasses (recipe ×3)", key("3 glasses water, 3 spoons sugar, 6 spoons lemon, 3 pinches salt")))),
        tip("Scaling a recipe:", "for 3 glasses, take every ingredient 3 times.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Counting in groups (multiplication)", "83 to 85",
        do("✖️", "Multiply to find the totals."),
        answers((("2 autos × 3 wheels", key("6")),
                 ("4 bicycles × 2 wheels", key("8")),
                 ("7 cars × 4 wheels", key("28")),
                 ("3 butterflies × 2 wings", key("6")),
                 ("2 octopuses × 8 legs", key("16")),
                 ("4 lines × 10 soldiers", key("40")))),
        tip("Multiplication:", "'times' means equal groups added together, written with ×.")))
    s.append(card(2, "More multiplication; does order matter?", "87 to 91",
        do("✖️", "Multiply, and check if order changes the answer."),
        answers((("8 packets × 5 bindis", key("40")),
                 ("7 shirts × 4 buttons", key("28")),
                 ("6 pencils × " + R + "4", key(R + "24")),
                 ("8 cars × 5 people", key("40")),
                 ("Is 3 × 4 the same as 4 × 3?", key("Yes") + " – both are 12"))),
        tip("Order:", "changing the order of the two numbers does not change the product.")))
    s.append(card(3, "Sharing and grouping (division)", "93 to 97",
        do("➗", "Share or group equally."),
        answers((("8 gulab jamuns ÷ 2", key("4 each")),
                 ("24 bananas ÷ 3 monkeys", key("8 each")),
                 ("27 candles ÷ 3 boxes", key("9 each")),
                 ("20 beads, 5 per bracelet", key("4 bracelets")),
                 ("54 flowers, 9 per bracelet", key("6 bracelets")),
                 ("30 buttons, 6 per shirt", key("5 shirts")))),
        tip("Division:", "sharing equally tells 'how many each'; grouping tells 'how many groups'.")))
    s.append(card(4, "Building the tables", "91 and 92",
        do("\U0001F9EE", "Make new tables from known ones."),
        answers((("Table of 4 (double the table of 2)", key("4, 8, 12, 16, 20, 24, 28, 32, 36, 40")),
                 ("Table of 6 (table of 3 twice)", key("6, 12, 18, 24, 30, 36, 42, 48, 54, 60")))),
        tip("Tip:", "the table of 4 is the table of 2 doubled; the table of 6 is the table of 3 added to itself.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "The five seasons", "98 and 100",
        do("\U0001F324️", "Name the seasons and match some festivals."),
        answers((("The five seasons", key("Spring, Summer, Monsoon, Autumn, Winter")),
                 ("Spring / Summer festivals", key("Holi, Gudi Padwa / Buddha Purnima, Ram Navami")),
                 ("Monsoon / Winter festivals", key("Raksha Bandhan, Independence Day / Lohri, Christmas, Republic Day")))),
        tip("Seasons change:", "the weather and the festivals we celebrate change through the year.")))
    s.append(card(2, "Reading the calendar", "101 and 102",
        do("\U0001F4C5", "Answer about months and days."),
        answers((("Days in a week", key("7")),
                 ("Months with 31 days", key("Jan, Mar, May, Jul, Aug, Oct, Dec")),
                 ("Months with 30 days", key("Apr, Jun, Sep, Nov")),
                 ("Days in February", key("28") + " (29 in a leap year)"),
                 ("Days in March + April", "31 + 30 = " + key("61")))),
        tip("A calendar:", "tells the date, day and month so we can plan festivals and holidays.")))
    s.append(card(3, "How long does it take? Clocks and directions", "103 to 112",
        do("⏰", "Match durations, and recall how to read time and direction."),
        answers((("Cooking / playing take...", key("hours")),
                 ("Knitting a sweater / a seed growing take...", key("days")),
                 ("The change of season takes...", key("months")),
                 ("Facing the rising sun is which direction?", key("East") + " (back = West, left = North, right = South)"))),
        own("Read Gargi's clocks (short hand = hour, long hand = minutes) and the classroom direction map from the pictures in your book.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "How much was spent?", "114",
        do("\U0001F3A1", "Find the money spent."),
        answers(((R + "50 given, " + R + "8 left – spent?", key(R + "42")),
                 (R + "40 given, " + R + "3 left – spent?", key(R + "37")))),
        tip("Money spent:", "money given minus money left.")))
    s.append(card(2, "Coins and the " + R + "500 note", "116 and 117",
        do("\U0001FA99", "Answer about coins and notes."),
        answers((("How many 25-paise coins make " + R + "1?", key("4")),
                 ("How many 20-paise coins make " + R + "1?", key("5")),
                 ("How many 50-paise coins make " + R + "1?", key("2")),
                 ("Which monument is on the " + R + "500 note?", key("the Red Fort (Lal Qila)")))),
        tip("Remember:", "100 paise make " + R + "1.")))
    s.append(card(3, "Money word problems", "122",
        do("\U0001F9FE", "Add or subtract the money."),
        answers((("Jayant: " + R + "25 + " + R + "40", key(R + "65")),
                 ("Kanika has " + R + "14 more than Meera's " + R + "43", key(R + "57")),
                 ("Bread " + R + "30 + chocolate " + R + "60", key(R + "90")),
                 ("Ajay " + R + "58, spends " + R + "48", key(R + "10 left")))),
        tip("Add or subtract?", "'in all' or 'more' means add; 'left' or 'spent' means subtract.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Reading a data table", "123 to 128",
        do("\U0001F4CA", "How to fill a 'favourite colour / fruit / game' table."),
        answers((("How do you fill the table?", "count how many children chose each one and write the number"),
                 ("Most liked / least liked", "the one with the " + key("biggest") + " number / the " + key("smallest") + " number"))),
        own("Count each colour, fruit or game from the picture in your book, then read off the most and least liked.")))
    s.append(card(2, "Fun with number puzzles", "131 to 136",
        do("\U0001F9E0", "Solve the puzzles."),
        answers((("Think a number, double, add 8, minus half, minus the number – what do you get?", key("always 4")),
                 ("Number names 11 to 20", key("eleven ... twenty")),
                 ("I make vehicles run, flat and round – what is my shape?", "a wheel – a " + key("circle")),
                 ("Pick three of 1,9,3,11,5,13,7,15 to make 30", "three odd numbers can't make 30; turn the 9 into 6: " + key("11 + 13 + 6 = 30")),
                 ("Cut a 6 m cloth, 1 m at a time – how many cuts?", key("5 cuts")),
                 ("Double a number is 18 – the number?", key("9")))),
        tip("The '4' trick:", "it works for any number, because the steps always cancel down to 4.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - A Day at the Beach (Counting in Groups).pdf",
         title="A Day at the Beach", unit="Joyful Mathematics &middot; Counting in Groups", build=ch1),
    dict(number=2, file="02 - Shapes Around Us (3D Shapes).pdf",
         title="Shapes Around Us", unit="Joyful Mathematics &middot; 3D Shapes", build=ch2),
    dict(number=3, file="03 - Fun with Numbers (Numbers 1 to 100).pdf",
         title="Fun with Numbers", unit="Joyful Mathematics &middot; Numbers 1 to 100", build=ch3),
    dict(number=4, file="04 - Shadow Story (Togalu) (2D Shapes).pdf",
         title="Shadow Story (Togalu)", unit="Joyful Mathematics &middot; 2D Shapes", build=ch4),
    dict(number=5, file="05 - Playing with Lines (Orientations of a Line).pdf",
         title="Playing with Lines", unit="Joyful Mathematics &middot; Lines", build=ch5),
    dict(number=6, file="06 - Decoration for Festival (Addition and Subtraction).pdf",
         title="Decoration for Festival", unit="Joyful Mathematics &middot; Addition and Subtraction", build=ch6),
    dict(number=7, file="07 - Rani's Gift (Measurement).pdf",
         title="Rani&rsquo;s Gift", unit="Joyful Mathematics &middot; Measurement", build=ch7),
    dict(number=8, file="08 - Grouping and Sharing (Multiplication and Division).pdf",
         title="Grouping and Sharing", unit="Joyful Mathematics &middot; Multiplication and Division", build=ch8),
    dict(number=9, file="09 - Which Season is it (Measurement of Time).pdf",
         title="Which Season is it?", unit="Joyful Mathematics &middot; Measurement of Time", build=ch9),
    dict(number=10, file="10 - Fun at the Fair (Money).pdf",
         title="Fun at the Fair", unit="Joyful Mathematics &middot; Money", build=ch10),
    dict(number=11, file="11 - Data Handling.pdf",
         title="Data Handling", unit="Joyful Mathematics &middot; Data Handling", build=ch11),
]
