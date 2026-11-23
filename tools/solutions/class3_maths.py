"""Class 3 Maths Mela (English): illustrated solution cards.

Same house style as the Class 1 and Class 2 modules. Every answer is checked
against the official NCERT pages (cemm1 series) that were downloaded and read.
Computations are worked from the text; picture-only counts and anything that
depends on the child's own class/family are marked as own / "look at your book"
instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Counting without numbers (tally marks)", "1 and 2",
        do("\U0001F404", "Deba and Deep could not count. They made one mark for each cow that left, and struck off one mark as each cow came back."),
        answers((("How do the marks help?", "Make " + key("one mark for every cow") + " that leaves; strike off one as each returns. Marks still left = cows still out."),
                 ("Two marks were still left and no cows outside. Why worried?", "Those " + key("2 cows had not come home") + " yet, so they went to search and found them."),
                 ("Hemant has 36 cows and 23 sheep. How to keep track?", "Make " + key("36 marks for cows") + " and " + key("23 marks for sheep") + ", and strike them off as each returns."))),
        tip("Why it works:", "one mark stands for one animal, so you can match things one-to-one even without knowing how to count.")))
    s.append(card(2, "Longest and shortest names", "3",
        do("\U0001F981", "The captain of team 1 has the longest name (most letters); of team 2 the shortest name (fewest letters)."),
        answers((("Names: tiger, elephant, deer, rat, monkey, ox, dog, snake, goat, lion. Longest name?", key("elephant") + " – 8 letters (captain of the first team)"),
                 ("Shortest name?", key("ox") + " – 2 letters (captain of the second team)"),
                 ("A longer animal name than elephant?", "yes, for example " + key("rhinoceros") + " or " + key("chimpanzee")))),
        tip("Count the letters:", "the length of a word is how many letters it has, not how big the animal is.")))
    s.append(card(3, "Number names and their letters", "5 and 6",
        do("\U0001F524", "Count the letters in a number's name."),
        answers((("Roll number 43 = forty-three – how many letters?", key("10 letters")),
                 ("Roll number 17 = seventeen – how many letters?", key("9 letters")),
                 ("A number between 1 and 99 with 8 letters (like fifty-six)?", key("thirteen, fourteen, eighteen, nineteen") + " (and many like sixty-one, fifty-six)"),
                 ("Near 100: first word 6 letters, second word 5 letters. Who am I?", key("98") + " = ninety-eight (ninety + eight)"),
                 ("Of the numbers 63 to 78, whose name is the shortest?", key("70") + " = seventy, just 7 letters"))),
        tip("Tip:", "write the number in words, then count the letters one by one.")))
    s.append(card(4, "Grouping objects", "7 and 8",
        do("\U0001F4FA", "Sort the household objects into those that need electricity and those that do not."),
        answers((("Things that need electricity", key("TV, Lamp, Clock, Fan")),
                 ("Things that do NOT need electricity", key("Pillow, Chair, Bed, Blanket")))),
        own("Group the objects a different way too – for example by their colour, or by the room they are kept in. Make your own groups so every object fits in one group.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Faces, edges and corners", "9 to 11",
        do("\U0001F9CA", "Name the parts of a solid shape."),
        answers((("A cube and a cuboid have", key("6 flat faces, 12 edges, 8 corners")),
                 ("A cylinder has", key("2 flat faces, 1 curved face, 2 edges, 0 corners")),
                 ("A cone has", key("1 flat face, 1 curved face, 1 edge, 1 corner (tip)")),
                 ("A sphere (ball) has", key("1 curved face, 0 edges, 0 corners")),
                 ("Is a cube a special cuboid?", key("Yes") + " – a cube is a cuboid whose faces are all squares"))),
        tip("Face, edge, corner:", "a face is a flat (or curved) side, an edge is where two faces meet, a corner is where edges meet.")))
    s.append(card(2, "Which shapes roll, which slide", "11 to 13",
        do("\U0001F7E2", "Sort the shapes by what they do."),
        answers((("Shapes that can roll", key("sphere, cylinder, cone") + " – they have a curved surface"),
                 ("Shapes that only slide or stack", key("cube and cuboid") + " – only flat faces"),
                 ("A shape with no corners", "a " + key("sphere") + " (ball) or a " + key("cylinder")),
                 ("A shape with exactly one corner", "a " + key("cone") + ", like an ice-cream cone"))),
        tip("Why:", "flat faces slide and stack neatly; a curved surface lets a shape roll.")))
    s.append(card(3, "Opposite faces of a die", "14",
        do("\U0001F3B2", "A die has dots 1 to 6. Find the number opposite each face."),
        answers((("Opposite the face with 1", key("6")),
                 ("Opposite the face with 2", key("5")),
                 ("Opposite the face with 3", key("4")),
                 ("What pattern do you notice?", "the two numbers on opposite faces always " + key("add up to 7")))),
        tip("Remember:", "1+6, 2+5 and 3+4 are each 7 – that is how dice are always made.")))
    s.append(card(4, "Building and joining shapes", "15",
        do("\U0001F9F1", "Think about joining solid shapes."),
        answers((("Join a cube and a cuboid in a line", "you get a longer " + key("cuboid")),
                 ("Name the shapes in a rocket model", key("cone") + " on top, then a " + key("cylinder") + ", on a " + key("cuboid") + " base"))),
        own("Count how many of each shape (cubes, cuboids, cones, cylinders) are in the toy engine and rocket in your book – count them from the picture.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The story of our numbers", "16",
        do("\U0001F522", "How we learnt to write numbers."),
        answers((("How many symbols do we use to write any number?", "just " + key("ten") + ": 0, 1, 2, 3, 4, 5, 6, 7, 8, 9"),
                 ("Which symbol was the very important new idea?", key("zero (0)") + ", meaning 'nothing'"),
                 ("Who gave this way of writing numbers to the world?", "the " + key("ancient Indians")))),
        tip("Why it matters:", "with only ten symbols and zero we can write any number, however large.")))
    s.append(card(2, "Making 100", "19 and 20",
        do("\U0001F9EE", "Two numbers that add up to make 100."),
        answers((("60 and ___ make 100", key("40")),
                 ("45 and ___ make 100", key("55")),
                 ("___ and 25 make 100", key("75")),
                 ("___ and 85 make 100", key("15")),
                 ("65 and ___ make 100", key("35")),
                 ("9 and ___ make 100", key("91")))),
        tip("Jump to 100:", "10 bundles of 10 sticks make 100. To fill 100, find how far the number is from 100.")))
    s.append(card(3, "Numbers just above 100", "21 and 22",
        do("\U0001F520", "100 and some more."),
        answers((("100 and 3 makes", key("103") + ", one hundred three"),
                 ("100 and 5 makes", key("105") + ", one hundred five"),
                 ("100 and 9 makes", key("109") + ", one hundred nine"),
                 ("100 and 10 makes", key("110") + ", one hundred ten"),
                 ("1 hundred, 2 tens and 3 ones is", key("123")))),
        tip("Reading big numbers:", "say the hundreds, then the tens, then the ones.")))
    s.append(card(4, "1 less, number, 1 more", "26",
        do("\U0001F504", "Write the number just before and just after."),
        answers((("___, 160, ___", key("159") + ", 160, " + key("161")),
                 ("___, 129, ___", key("128") + ", 129, " + key("130")),
                 ("___, 187, ___", key("186") + ", 187, " + key("188")),
                 ("___, 134, ___", key("133") + ", 134, " + key("135")),
                 ("___, 158, ___", key("157") + ", 158, " + key("159")))),
        tip("Tip:", "1 less is the number just before; 1 more is the number just after.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Nani Maa's magic trick (make 9)", "29",
        do("\U0001F52E", "Total seeds stay the same. Hidden seeds = total − seeds on the table."),
        answers((("15 total, 12 on table → hidden", "15 − 12 = " + key("3")),
                 ("17 total, 10 on table → hidden", "17 − 10 = " + key("7")),
                 ("19 total, 8 on table → hidden", "19 − 8 = " + key("11")),
                 ("20 total, 9 on table → hidden", "20 − 9 = " + key("11")),
                 ("27 total, 12 on table → hidden", "27 − 12 = " + key("15")))),
        tip("The trick:", "if the total is fixed, the hidden number is total minus the seen number.")))
    s.append(card(2, "Sweets and books", "30 and 31",
        do("➕", "Add or take away."),
        answers((("7 balushahi + 5 balushahi", key("12")),
                 ("7 balushahi − 5 balushahi (how many eaten)", key("2")),
                 ("9 story books + 7 puzzle books", key("16 books")),
                 ("Tens frame: 6 + 8", key("14")),
                 ("Tens frame: 18 − 9", key("9")))),
        tip("Tens frame:", "fill a ten first, then count the extra ones.")))
    s.append(card(3, "The stamp collection", "32 and 33",
        do("\U0001F4EE", "Add and subtract to track the stamps."),
        answers((("15 stamps + 7 more", key("22")),
                 ("22 stamps + 30 more", key("52")),
                 ("52 stamps, 37 have faces – how many monuments?", "52 − 37 = " + key("15")),
                 ("They want 75 – how many more than 52?", "75 − 52 = " + key("23 more")))),
        tip("Number line:", "jump by tens first, then ones, to add or subtract quickly.")))
    s.append(card(4, "Nani Maa's field – radishes and more", "38 to 43",
        do("\U0001F345", "Add the two groups, or take one away."),
        answers((("25 red radishes + 36 white radishes", key("61")),
                 ("Box of 100 veg, 65 tomatoes – how many carrots?", "100 − 65 = " + key("35 carrots")),
                 ("85 apples + 67 apples", key("152")),
                 ("Who collected more and how many more (85 and 67)?", "85 − 67 = " + key("18 more")))),
        tip("Box diagram:", "draw the two parts and the whole, then decide to add or subtract.")))
    s.append(card(5, "Word problems", "42",
        do("\U0001F4D6", "Read, then add or subtract."),
        answers((("Babli sold 34 books Monday, 45 Tuesday. Total?", "34 + 45 = " + key("79 books")),
                 ("... how many more on Tuesday?", "45 − 34 = " + key("11 more")),
                 ("Cricket: 56 runs + 65 runs", key("121 runs")),
                 ("Gehu: 56 plants, left with 29 – how many dried?", "56 − 29 = " + key("27")))),
        tip("Slow reading:", "find what joins (add) and what goes away (subtract) before solving.")))
    s.append(card(6, "More or less than 100?", "43",
        do("⚖️", "Estimate without full working."),
        answers((("150 − 49", key("101") + " – more than 100"),
                 ("134 − 56", key("78") + " – less than 100"),
                 ("70 + 30 + 1", key("101") + " – more than 100"),
                 ("95 + 10 + 5", key("110") + " – more than 100"),
                 ("156 − 65", key("91") + " – less than 100"))),
        tip("Estimate first:", "round the numbers to the nearest ten to guess if the answer passes 100.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Rectangles all around", "49 and 50",
        do("▭", "Facts about a rectangle."),
        answers((("How many sides does a rectangle have?", key("4 sides")),
                 ("How many corners?", key("4 corners (all square corners)")),
                 ("Are any sides equal?", key("Yes") + " – the opposite sides are equal in length"),
                 ("The faces of a cuboid are", key("rectangles") + " (some can be " + key("squares") + ")"))),
        tip("Square corner:", "each corner of a rectangle is a 'square corner' (a right angle).")))
    s.append(card(2, "Square or rectangle?", "51 and 52",
        do("■", "Compare a square and a rectangle."),
        answers((("Both a square and a rectangle have", key("4 sides and 4 corners")),
                 ("In a square, the sides are", key("all equal") + " in length"),
                 ("In a rectangle, which sides are equal?", "only the " + key("opposite sides")),
                 ("Fold a square in half", "you get a " + key("rectangle")))),
        tip("The difference:", "a square must have all four sides equal; a rectangle only needs opposite sides equal.")))
    s.append(card(3, "Triangles and circles", "57 to 60",
        do("\U0001F53A", "Facts about triangles and circles."),
        answers((("A triangle has", key("3 sides and 3 corners")),
                 ("Name some round (circle) objects", key("bangle, coin, bottle cap, plate, ring")),
                 ("Fold a paper plate (circle) in half twice", "the two creases cross at the " + key("centre") + " of the circle"))),
        own("Count the triangles in the rangoli, and the square corners in the shapes, from the picture in your book – count them one by one.")))
    s.append(card(4, "Square corners and matchsticks", "54 and 56",
        do("\U0001FAA2", "Corners and building with sticks."),
        answers((("The corners of a square and a rectangle are", key("square corners") + " (all the same)"),
                 ("A corner smaller than a square corner is", key("less than a square corner")),
                 ("Murugan made 3 squares with 10 matchsticks. With 12 matchsticks?", "you can also make " + key("3 joined squares") + " (try it with sticks)"))),
        tip("Check a corner:", "fold a paper strip to make a square corner, then hold it against a corner to test it.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Counting beyond 200", "64 and 65",
        do("\U0001F53A", "Count the big groups at the mela."),
        answers((("Triangular torans: 200 and 50 more", key("250")),
                 ("Bangles: 200 and 80 more", key("280")),
                 ("Toffees: 298 and 2 more", key("300")),
                 ("How many more triangles make 300?", "300 − 250 = " + key("50")),
                 ("How many bangles less than 300?", "300 − 280 = " + key("20")),
                 ("Which is more: bangles (280) or triangles (250)?", key("bangles")))),
        tip("Count in tens:", "10, 20, 30 ... is much faster and surer than counting one by one.")))
    s.append(card(2, "Different ways to write a number", "67 and 68",
        do("\U0001FAB5", "The same number in more than one way."),
        answers((("235 as 'hundreds and more'", "200 + 35 = " + key("235")),
                 ("235 as 'less than'", "250 − 15 = " + key("235")),
                 ("300 and 16 more", key("316")),
                 ("285, increase by one", key("286")),
                 ("367, decrease by 2", key("365")),
                 ("290, increase by 20", key("310")))),
        tip("Many names:", "a number can be shown as a sum (200+35) or a difference (250−15).")))
    s.append(card(3, "Who am I? (place value)", "75",
        do("\U0001F9E9", "Find the number from the clues."),
        answers((("Digits 9, 1, 5; less than 200; 9 ones", key("159")),
                 ("Between 300 and 400; no tens; ones = hundreds digit", key("303")),
                 ("3-digit number using only the digits 4 and 0", key("400") + " (also 404 or 440)"))),
        tip("Place value:", "'9 ones' means the ones digit is 9; 'no tens' means the tens digit is 0.")))
    s.append(card(4, "Comparing and ordering", "79 to 81",
        do("⚖️", "Use > , < and put numbers in order."),
        answers((("199 ___ 201", "199 is " + key("less") + " than 201"),
                 ("285 ___ 275", "285 is " + key("more") + " than 275"),
                 ("Circle the smallest: 374, 473, 347, 437", key("347")),
                 ("Circle the greatest: 466, 437, 439, 447, 483", key("483")),
                 ("Smallest to biggest: 456, 389, 207, 99, 110", key("99, 110, 207, 389, 456")),
                 ("Make the greatest/smallest 3-digit number from 3, 2, 4", key("432") + " (greatest) and " + key("234") + " (smallest)"))),
        tip("Compare:", "look at the hundreds first; if they are equal, look at the tens, then the ones.")))
    s.append(card(5, "Boxes of hundreds and tens", "77",
        do("\U0001F4E6", "How tens fit inside hundreds."),
        answers((("Boxes of 10 in one box of 100", key("10")),
                 ("Boxes of 10 in two boxes of 100", key("20")),
                 ("Boxes of 10 in four boxes of 100", key("40")),
                 ("Open one box of 100 – how many boxes of 10?", key("10")))),
        tip("Trade:", "1 hundred is the same as 10 tens, and 1 ten is the same as 10 ones.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Making rakhis (equal groups)", "84 and 85",
        do("\U0001FAA2", "Each rakhi needs 1 flower, 2 threads and 4 beads."),
        answers((("For 5 rakhis, flowers needed", "5 × 1 = " + key("5")),
                 ("For 5 rakhis, threads needed", "5 × 2 = " + key("10")),
                 ("For 5 rakhis, beads needed", "5 × 4 = " + key("20")),
                 ("For 10 rakhis", key("10 flowers, 20 threads, 40 beads")),
                 ("With 30 flowers, 30 threads, 30 beads – how many rakhis?", key("7 rakhis") + " (beads run out first: 30 ÷ 4 = 7, with 2 left)"))),
        tip("Times:", "'5 times 2' means 2 taken 5 times, written 5 × 2 = 10.")))
    s.append(card(2, "Sharing laddoos and kaju katlis", "86 to 91",
        do("➗", "Share equally among the people."),
        answers((("3 + 3 + 3 laddoos", "3 × 3 = " + key("9")),
                 ("18 laddoos shared equally among 9", "18 ÷ 9 = " + key("2 each")),
                 ("20 kaju katlis shared among 5", "20 ÷ 5 = " + key("4 each")),
                 ("16 kaju katlis shared among 4", "16 ÷ 4 = " + key("4 each")),
                 ("15 pedas shared among 5", "15 ÷ 5 = " + key("3 each")),
                 ("12 wheels, each cycle needs 2", "12 ÷ 2 = " + key("6 cycles")))),
        tip("Division:", "sharing equally tells 'how many each'; grouping tells 'how many groups'.")))
    s.append(card(3, "Jalebis and plants", "92 and 93",
        do("\U0001F9AE", "Count in equal groups."),
        answers((("6 groups of 4 jalebis", "6 × 4 = " + key("24")),
                 ("9 people want 4 jalebis each – how many needed?", "9 × 4 = " + key("36")),
                 ("They have 24, so how many more to buy?", "36 − 24 = " + key("12 more")),
                 ("Plants in 8 rows of 6 (or 6 rows of 8)", "8 × 6 = 6 × 8 = " + key("48") + " – both are right"))),
        tip("Order does not matter:", "8 × 6 and 6 × 8 give the same answer.")))
    s.append(card(4, "Legs, wheels and spokes", "101 and 102",
        do("\U0001F577️", "Equal groups in real life."),
        answers((("A spider has 8 legs. 5 spiders?", "5 × 8 = " + key("40 legs")),
                 ("20 wheels, each needs 5 spokes", "20 × 5 = " + key("100 spokes")),
                 ("30 × 5", key("150") + " spokes"),
                 ("18 auto-rickshaws (3 wheels each)", "18 × 3 = " + key("54 wheels")),
                 ("A group of spiders has 32 legs – how many spiders?", "32 ÷ 8 = " + key("4")),
                 ("36 wheels in a garage of autos (3 each)", "36 ÷ 3 = " + key("12 autos")))),
        tip("Think in groups:", "to find a total, multiply; to find how many groups, divide.")))
    s.append(card(5, "Skip jumping and the tables", "95 to 99",
        do("\U0001F938", "Skip counting builds the times tables."),
        answers((("Skip by 3: 3, 6, 9, ___", key("12, 15, 18, 21, 24, 27, 30")),
                 ("4 × 2, 5 × 2, 6 × 2", key("8, 10, 12")),
                 ("Dhara's jumps 32, 40, 48, 56 – the step is", key("8") + " (the times-8 table)"),
                 ("Frog from 0, jumps of 7, largest before 50", "7 × 7 = " + key("49")))),
        tip("Tables:", "each row of a table is one more equal group, so 5×3 is just 3 more than 4×3.")))
    s.append(card(6, "Money and shells", "104 and 105",
        do("\U0001FA99", "Buying and sharing problems."),
        answers((("One wall-hanging costs " + R + "42. Two cost?", "2 × " + R + "42 = " + key(R + "84")),
                 ("5 rabdi cups at " + R + "75 each", "5 × " + R + "75 = " + key(R + "375") + "; give four " + R + "100 notes (" + R + "400), get " + key(R + "25") + " back"),
                 ("112 shells, necklaces of 28 for 3 friends – enough?", key("Yes") + " – 3 × 28 = 84, and 112 − 84 = 28 left"),
                 (R + "500 note into " + R + "50 notes", "500 ÷ 50 = " + key("10 notes")),
                 (R + "500 note into " + R + "10 notes", "500 ÷ 10 = " + key("50 notes")))),
        tip("Repeated subtraction:", "to divide big numbers you do not know a table for, keep taking the group away and count how many times.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "What is a half?", "108",
        do("½", "Sharing a whole equally between two."),
        answers((("A whole shared equally between 2 – each part is a", key("half")),
                 ("How many halves make one whole?", key("2 halves")),
                 ("Is a paratha torn into two unequal bits in halves?", key("No") + " – the two parts must be exactly equal"))),
        tip("Equal parts:", "'half' means the two parts are exactly the same size.")))
    s.append(card(2, "What is a quarter?", "112 and 113",
        do("¼", "Sharing a whole equally among four."),
        answers((("A whole shared equally among 4 – each part is a", key("quarter")),
                 ("How many quarters make a whole?", key("4 quarters")),
                 ("How many quarters make a half?", key("2 quarters")),
                 ("3 quarters and 1 quarter make", key("1 whole")))),
        tip("Quarter:", "a quarter is 'half of a half' – fold in half, then in half again.")))
    s.append(card(3, "Half and double", "111",
        do("\U0001F3B2", "Half is the number taken away; double is the number twice over."),
        answers((("4 marbles are ___ of 8", key("half")),
                 ("8 marbles are ___ of 4", key("double")),
                 ("10 marbles are ___ of 5", key("double")),
                 ("6 is half of", key("12")),
                 ("Double of 7 is", key("14") + ", so 13 is 1 away from it"))),
        tip("Double / half:", "double means 2 times; half means shared into 2 equal parts.")))
    s.append(card(4, "Guess the number", "112",
        do("\U0001F9E9", "Use the clues."),
        answers((("Less than double of 3, more than half of 8", "more than 4 and less than 6 → " + key("5")),
                 ("Less than double of 4, more than half of 10", "more than 5 and less than 8 → " + key("6 or 7")))),
        tip("Two clues:", "find the numbers that fit both clues at the same time.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Birbal counts the crows", "117",
        do("\U0001F426", "The clever answer in the story."),
        answers((("How many crows did Birbal say there were?", key("Nine hundred and sixty-three (963)")),
                 ("What if there are fewer?", "'the other crows have " + key("gone on a holiday") + "'"),
                 ("What if there are more?", "'crows from other places are " + key("visiting the city") + "'"))),
        tip("A smart guess:", "Birbal gave a reason for every case, so his answer could not be proved wrong.")))
    s.append(card(2, "Neighbouring hundreds, fifties, tens", "119",
        do("\U0001F4CF", "Between which round numbers does each number lie?"),
        answers((("468 lies between the hundreds", key("400 and 500") + "; fifties 450 and 500; tens 460 and 470"),
                 ("183", "hundreds " + key("100 and 200") + "; fifties 150 and 200; tens 180 and 190"),
                 ("345", "hundreds " + key("300 and 400") + "; fifties 300 and 350; tens 340 and 350"),
                 ("693", "hundreds " + key("600 and 700") + "; fifties 650 and 700; tens 690 and 700"),
                 ("899", "hundreds " + key("800 and 900") + "; fifties 850 and 900; tens 890 and 900"))),
        tip("Round numbers:", "find the ten (or fifty, or hundred) just below and just above the number.")))
    s.append(card(3, "Riddles about 3-digit numbers", "123",
        do("\U0001F50E", "Match each clue to its number."),
        answers((("Two zeroes as digits, very close to 99", key("100")),
                 ("3 hundreds, 6 tens and 7 ones", key("367")),
                 ("Zero tens and zero ones", key("400")),
                 ("A century plus a half-century (100 + 50)", key("150")),
                 ("Between 400 and 450, with 5 as a digit", key("425")))),
        tip("Read carefully:", "turn each clue into hundreds, tens and ones to find the number.")))
    s.append(card(4, "Making numbers with 6 slips", "125",
        do("\U0001F4C4", "Write 100, 10 or 1 on each of 6 slips."),
        answers((("Largest number from six slips", key("600") + " (write 100 on all six)"),
                 ("Smallest number from six slips", key("6") + " (write 1 on all six)"),
                 ("Slips to make 231", key("100, 100, 10, 10, 10, 1")),
                 ("Slips to make 123", key("100, 10, 10, 1, 1, 1")))),
        tip("Place value:", "231 is 2 hundreds, 3 tens and 1 one, so pick 2 hundred-slips, 3 ten-slips and 1 one-slip.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Measuring with body parts", "128 to 133",
        do("✋", "Why hand-spans do not always agree."),
        answers((("Leena and Adi measure the same table with their handspans – same answer?", key("No") + " – their hands are different sizes, so the counts differ"),
                 ("What do we need so everyone gets the same answer?", "a " + key("standard unit") + " that is the same for all, like a metre"))),
        tip("Fair measuring:", "a handspan or a footstep is different for each person, so measurements do not match.")))
    s.append(card(2, "How long is a metre?", "134 to 137",
        do("\U0001F4CF", "Folding a one-metre rope."),
        answers((("Fold a one-metre rope in half", "you get " + key("half a metre")),
                 ("Fold it in half again", "you get " + key("a quarter metre")),
                 ("Cut a one-metre rope into 4 equal pieces – how many cuts?", key("3 cuts")))),
        own("Mark one metre on the wall and measure your friends: list who is taller than a metre and who is shorter. These are your own class's answers.")))
    s.append(card(3, "Will the table fit through the door?", "131 and 132",
        do("\U0001F6AA", "Comparing lengths that you cannot put side by side."),
        answers((("How can they check without lifting the table?", "measure the table with a " + key("thread") + ", then compare the thread with the door"),
                 ("If both length and breadth are more than the door width?", "turn / tilt the table and take it through " + key("edgewise")))),
        tip("Use a common unit:", "when two things cannot be put next to each other, measure both with the same thread.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Who gets the most? (capacity)", "139 and 140",
        do("\U0001F943", "Bigger vessels hold more."),
        answers((("Why will Chintu not take the '6 glasses' challenge?", "the challenge glasses are " + key("bigger") + ", so 6 of them is much more to drink"),
                 ("To compare three different glasses of milk fairly", "pour each into " + key("same-sized glasses") + " and compare"),
                 ("Which holds more: a glass or a bowl, a bottle or a glass?", "the " + key("bigger") + " vessel holds more"))),
        tip("Capacity:", "capacity is how much a vessel can hold, whatever its shape.")))
    s.append(card(2, "Litres", "143 and 144",
        do("\U0001F4A7", "Measuring with a one-litre bottle."),
        answers((("A jug exactly fills the 1-litre bottle – the jug holds", key("exactly 1 litre")),
                 ("How many half-litre mugs make 1 litre?", key("2")),
                 ("How many quarter-litre glasses make 1 litre?", key("4")),
                 ("Does a bucket hold more or less than 1 litre?", key("more than 1 litre")))),
        tip("Did you know:", "making one 1-litre single-use plastic bottle uses about 5 litres of water – so reuse your own bottle.")))
    s.append(card(3, "Heavy and light; the tricky balls", "145 to 149",
        do("⚖️", "Weighing with a pan balance."),
        answers((("On a balance, which pan goes down?", "the " + key("heavier") + " one; the lighter pan goes up"),
                 ("3 balls, one heavier, only a balance – how many weighings?", "just " + key("one")),
                 ("How (in one weighing)?", "put one ball on each pan: if they balance, the " + key("third ball is the heavy one") + "; if not, the lower pan holds it"))),
        tip("Balance trick:", "a balance compares two things at once, so one weighing can already find the odd heavy ball.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Adding 3-digit numbers", "151 and 154",
        do("➕", "Carry when ten ones or ten tens are made."),
        answers((("364 saplings + 52 saplings", key("416")),
                 ("309 saplings + 80 more", key("389")),
                 ("456 + 10", key("466")),
                 ("481 + 19", key("500")),
                 ("405 + 23", key("428")))),
        tip("Carrying:", "add the ones first; if they make ten or more, carry one ten to the tens place.")))
    s.append(card(2, "Subtracting 3-digit numbers", "152 and 154",
        do("➖", "Borrow when there are too few ones or tens."),
        answers((("230 saplings − 75 (how many more to pack)", key("155")),
                 ("456 saplings − 63 given away", key("393")),
                 ("270 − 36 (how many more than the friend)", key("234")),
                 ("519 − 40", key("479")))),
        tip("Borrowing:", "if the ones are too few, open one ten into 10 ones, then subtract.")))
    s.append(card(3, "Money problems", "157 to 162",
        do("\U0001FA99", "Earning, spending and change."),
        answers((("How many " + R + "100 notes equal a " + R + "500 note?", key("5")),
                 ("Peter had " + R + "465, now has " + R + "756 – how much earned?", "756 − 465 = " + key(R + "291")),
                 ("Rice " + R + "640 + sugar " + R + "215", key(R + "855")),
                 ("Reena pays " + R + "500 for " + R + "209 of goods – change?", "500 − 209 = " + key(R + "291")),
                 ("Shireen: " + R + "150, then " + R + "100 each week for 4 weeks", "150 + 400 = " + key(R + "550")))),
        tip("Estimate first:", "round to the nearest hundred to check your answer is sensible.")))
    s.append(card(4, "Equal pairs and nearest hundred", "162 and 163",
        do("\U0001F50D", "Compare and round."),
        answers((("Which is more: 373 + 23 or 373 + 40?", key("373 + 40") + " = 413"),
                 ("Which is more: 900 + 9 or 890 + 60?", key("890 + 60") + " = 950"),
                 ("Equal pair: 516 + 100 = ?", key("816 − 200") + " (both 616)"),
                 ("105 + 195 to the nearest hundred", key("300")),
                 ("765 − 567 to the nearest hundred", key("200")))),
        tip("Mental maths:", "you can often tell which is bigger just by looking, without finding the exact answer.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Reading the July 2024 calendar", "166",
        do("\U0001F4C5", "In July 2024 the 1st is a Monday."),
        answers((("How many Sundays are in July 2024?", key("4") + " (7th, 14th, 21st, 28th)"),
                 ("Which dates are Thursdays?", key("4, 11, 18 and 25")),
                 ("Three days after July 22 is", key("July 25") + ", a Thursday"),
                 ("School closes July 7 for 15 days – it opens on", key("July 22")))),
        tip("Using a calendar:", "read down a column to find all the days with the same name.")))
    s.append(card(2, "Months, weeks and the year", "167",
        do("\U0001F5D3️", "Facts that stay the same every year."),
        answers((("How many months in a year?", key("12")),
                 ("Which month has fewer than 30 days?", key("February") + " (28 days, 29 in a leap year)"),
                 ("How many days in a year?", key("365") + " (366 in a leap year)"),
                 ("Is there 53 weeks in a year?", key("No") + " – there are " + key("52 weeks") + " (and 1 day)"))),
        tip("Same and changing:", "month names and days in a week stay the same; the day a date falls on changes each year.")))
    s.append(card(3, "Ages and the birth certificate", "168 and 169",
        do("\U0001F382", "Working out ages."),
        answers((("Hetal is twice as old as her brother and 10 years older – their ages?", key("brother 10, Hetal 20")),
                 ("Bincy born 02/05/2015 – the month is", key("May")),
                 ("How old on 2 May 2025?", key("10 years")),
                 ("Her 8th birthday was on", key("2 May 2023")),
                 ("On 2 August 2015 Bincy was", key("3 months old")))),
        tip("Age:", "to find an age, take away the birth year from the given year.")))
    s.append(card(4, "Clocks and time taken", "171 and 175",
        do("⏰", "Reading an analog clock."),
        answers((("Breakfast from 7:00 to 7:15 took", key("15 minutes")),
                 ("Which hand is the hour hand?", "the " + key("short") + " hand (the long hand shows minutes)"),
                 ("A clock that shows time with digits is a", key("digital") + " clock; one with hands is " + key("analog")))),
        own("Match each activity (wakes up, school, lunch, sleep) to its clock time from the pictures in your book, and draw the hands yourself.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Symmetry in malas and rangolis", "178 to 181",
        do("\U0001FA9E", "A shape is symmetrical if its two halves are exactly the same."),
        answers((("When is a mala symmetrical?", "when its " + key("two halves are exactly the same")),
                 ("A mala of 8 beads, 4 of each colour, can be", "arranged to be " + key("symmetrical") + " (same both sides)"),
                 ("How do you check a rangoli is symmetrical?", "fold it so one half " + key("lies exactly on the other half")))),
        tip("Line of symmetry:", "the fold line that makes the two halves match is called the line of symmetry.")))
    s.append(card(2, "The mirror trick", "183",
        do("\U0001FA9E", "Why the painter drew only half."),
        answers((("What was the painter's trick?", "he drew only " + key("half") + " and said a mirror would show the whole – it works only for " + key("symmetrical") + " things"),
                 ("What should Soni ask him to draw to stop the trick?", "something that is " + key("not symmetrical") + ", like the digit 4, a letter P, or a shoe"))),
        tip("Why:", "a mirror can complete a picture only if the two halves are mirror images of each other.")))
    s.append(card(3, "Tiling the paths", "186 and 187",
        do("\U0001F9E9", "Fitting shapes together to cover a path."),
        answers((("How should tiles fit on a path?", "with " + key("no gaps and no overlaps")),
                 ("Why did Dada's foot get stuck?", "there was a " + key("gap") + " between the tiles"))),
        tip("Tessellation:", "when the same tile repeats to cover a surface with no gaps, it is called tiling.")))
    s.append(card(4, "Reading the fair map", "189 and 190",
        do("\U0001F5FA️", "Finding places and directions on the map."),
        answers((("How many exit routes does the fair have?", key("2 exits")),
                 ("How do you reach a place on a map?", "follow the " + key("lanes and directions") + " (left, right, forward) shown"))),
        own("Read the map signs (ATM, restaurant, play area, chaupal) and the left/right directions from the picture in your book to trace each path.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - What's in a Name.pdf",
         title="What&rsquo;s in a Name?", unit="Maths Mela &middot; What&rsquo;s in a Name?", build=ch1),
    dict(number=2, file="02 - Toy Joy.pdf",
         title="Toy Joy", unit="Maths Mela &middot; 3D Shapes", build=ch2),
    dict(number=3, file="03 - Double Century.pdf",
         title="Double Century", unit="Maths Mela &middot; Numbers up to 200", build=ch3),
    dict(number=4, file="04 - Vacation with My Nani Maa.pdf",
         title="Vacation with My Nani Maa", unit="Maths Mela &middot; Addition and Subtraction", build=ch4),
    dict(number=5, file="05 - Fun with Shapes.pdf",
         title="Fun with Shapes", unit="Maths Mela &middot; 2D Shapes", build=ch5),
    dict(number=6, file="06 - House of Hundreds – I.pdf",
         title="House of Hundreds – I", unit="Maths Mela &middot; Numbers up to 500", build=ch6),
    dict(number=7, file="07 - Raksha Bandhan.pdf",
         title="Raksha Bandhan", unit="Maths Mela &middot; Multiplication and Division", build=ch7),
    dict(number=8, file="08 - Fair Share.pdf",
         title="Fair Share", unit="Maths Mela &middot; Fractions", build=ch8),
    dict(number=9, file="09 - House of Hundreds – II.pdf",
         title="House of Hundreds – II", unit="Maths Mela &middot; Numbers up to 1000", build=ch9),
    dict(number=10, file="10 - Fun at Class Party!.pdf",
         title="Fun at Class Party!", unit="Maths Mela &middot; Length", build=ch10),
    dict(number=11, file="11 - Filling and Lifting.pdf",
         title="Filling and Lifting", unit="Maths Mela &middot; Capacity and Weight", build=ch11),
    dict(number=12, file="12 - Give and Take.pdf",
         title="Give and Take", unit="Maths Mela &middot; Addition, Subtraction and Money", build=ch12),
    dict(number=13, file="13 - Time Goes On.pdf",
         title="Time Goes On", unit="Maths Mela &middot; Time", build=ch13),
    dict(number=14, file="14 - The Surajkund Fair.pdf",
         title="The Surajkund Fair", unit="Maths Mela &middot; Symmetry and Maps", build=ch14),
]
