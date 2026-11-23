"""Class 4 Maths Mela (English): illustrated solution cards, chapters 1 to 14.

Same house style as the Class 1 and Class 2 modules. Every answer is checked
against the official NCERT pages (demm1 series) that were downloaded and read.
Worked numbers (place value, even/odd, fractions, add/subtract, multiply/divide,
time and data counts) are computed from the real exercises; items that depend on
the child's own measurement, drawing or a picture that cannot be resolved are
marked as own / "look at your book" instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Prisms and pyramids", "3",
        do("\U0001F4E6", "Look at the prisms and pyramids made from nets. Tell the faces they share."),
        answers((("What shape of face is common to all the prisms?", key("rectangle") + " &ndash; every prism has flat rectangular side faces"),
                 ("All the triangular faces of a pyramid meet at...", "one " + key("point") + " called the apex (top)"),
                 ("Is a cube also a prism?", key("Yes") + " &ndash; a cube is a square prism"))),
        tip("Prism or pyramid:", "a prism has two matching end faces joined by rectangles; a pyramid has one flat base and triangles that meet at a top point.")))
    s.append(card(2, "Faces, corners and edges", "4",
        do("\U0001F9CA", "Make each shape with straws and count its faces (F), corners (V) and edges (E)."),
        answers((("Cube / Square Prism", key("6 faces, 8 corners, 12 edges")),
                 ("Cuboid / Rectangular Prism", key("6 faces, 8 corners, 12 edges")),
                 ("Triangular Pyramid", key("4 faces, 4 corners, 6 edges")),
                 ("Square Pyramid", key("5 faces, 5 corners, 8 edges")),
                 ("Triangular Prism", key("5 faces, 6 corners, 9 edges")))),
        tip("A neat pattern:", "for every one of these solids, F + V &minus; E = 2. Try it: 6 + 8 &minus; 12 = 2.")))
    s.append(card(3, "Sort by flat faces and edges", "4",
        do("\U0001F7E6", "Sort the 3D shapes by how many flat faces and straight edges they have."),
        answers((("1 flat face", key("cone")),
                 ("2 flat faces", key("cylinder")),
                 ("4 flat faces", key("triangular pyramid")),
                 ("5 flat faces", key("square pyramid, triangular prism")),
                 ("6 flat faces", key("cube, cuboid")),
                 ("Shapes with 12 straight edges", key("cube and cuboid")))),
        tip("No corners:", "a sphere has 0 flat faces, 0 edges and 0 corners &ndash; it is round all over.")))
    s.append(card(4, "The die (dice) faces", "5",
        do("\U0001F3B2", "On a die the faces 1 and 6 are opposite. Find the other opposite faces."),
        answers((("Face opposite 2?", key("5")),
                 ("Face opposite 3?", key("4")),
                 ("Face opposite 4?", key("3")),
                 ("Which faces share an edge with face 1?", "the faces " + key("2, 3, 4 and 5") + " all touch face 1"),
                 ("Which face has no common edge with face 1?", key("face 6") + " (it is opposite)"))),
        tip("Opposite faces of a die:", "they always add up to 7: 1+6, 2+5, 3+4.")))
    s.append(card(5, "Sorting 3D shapes", "6",
        do("\U0001F50D", "Sort the solids into the right boxes."),
        answers((("All faces look the same", key("cube, sphere")),
                 ("All faces do not look the same", key("cuboid, cone, cylinder, pyramids, prisms")),
                 ("Shapes with curved edges", key("cone, cylinder, sphere")),
                 ("Shapes with only straight edges", key("cube, cuboid, prisms, pyramids")))),
        own("Make a model of a building, like the Qutub Minar, using boxes, cans and a cone. Tell which shape you used for each part &ndash; that is your own model.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Views: top, front and side", "25 and 26",
        do("\U0001F440", "The same brick is drawn by three children. Each drew a different view."),
        answers((("Why are the three drawings of one brick different?",
                  "each child drew it from a different side &ndash; the " + key("top view, front view and side view") + " all look different"),
                 ("A photo clicked from the front shows the...", key("front view")),
                 ("A drone flying above the school shows the...", key("top view")))),
        tip("Views:", "top view is looking straight down; front view is looking from the front; side view is from the side.")))
    s.append(card(2, "The cat finds Jagat (position)", "28",
        do("\U0001F408", "The cat sees Jagat on the third desk in the first row. Read the positions."),
        own("Mark Jagat on the third desk of row 1, and describe the blue bag, the middle desk of row 2 and the notebook by looking at the picture in your book &ndash; the positions depend on your page.")))
    s.append(card(3, "Bholu's grid game", "29",
        do("\U0001F5FA️", "Follow Rani's clues and place each object in the 3&times;3 grid."),
        answers((("Ball", key("bottom-left") + " = row 3, column 1"),
                 ("Pencil", key("top-left") + " = row 1, column 1"),
                 ("Eraser", key("top-right") + " = row 1, column 3"),
                 ("Apple", key("middle") + " = row 2, column 2"),
                 ("Water bottle", key("row 3, column 2")))),
        tip("Reading a grid:", "first say the row (top to bottom), then the column (left to right).")))
    s.append(card(4, "Treasure hunt &ndash; counting steps", "30 and 31",
        do("\U0001F9ED", "Move up, down, left or right (no diagonals) and count the steps to reach the object."),
        answers((("Mini goes 4 steps right, then 2 left and 1 up. The object Jagat thought of was an...", key("orange")),
                 ("To reach the flower, which path is better?", "the one that uses the " + key("fewer steps")))),
        own("Trace your own paths to the mango and the orange and count the steps for each. Shorter path = fewer steps &ndash; read it from your map.")))
    s.append(card(5, "Map of the school", "32",
        do("\U0001F3EB", "Use the sight map to trace paths from Grade 4 to other places."),
        own("Trace the route from the Grade 4 room to the stage, and find the shortest way to the medical room. The routes depend on the map in your book, so follow it with your finger.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Even and odd numbers", "35 and 36",
        do("\U0001F7E3", "Numbers that can be put in pairs are even; those with one left over are odd."),
        answers((("Which numbers are even?", "numbers that end in " + key("0, 2, 4, 6 or 8") + " &ndash; they pair up fully"),
                 ("Which numbers are odd?", "numbers that end in " + key("1, 3, 5, 7 or 9") + " &ndash; one is always left over"),
                 ("Are all numbers in the times-2 table even?", key("Yes") + " &ndash; 2, 4, 6, 8, 10... are all even"))),
        tip("Quick check:", "look only at the ones digit. 38 ends in 8, so 38 is even; 69 ends in 9, so 69 is odd.")))
    s.append(card(2, "Circle odd, box even", "37",
        do("⭕", "Circle the odd numbers and draw a square around the even numbers."),
        answers((("5, 51, 43, 37, 69", "all " + key("odd")),
                 ("30, 38, 52, 22, 8, 36", "all " + key("even")),
                 ("Odd or even: 300?", key("even")),
                 ("Odd or even: 415?", key("odd")),
                 ("Odd or even: 154?", key("even")))),
        tip("Big numbers too:", "300 ends in 0 (even), 415 ends in 5 (odd). The last digit decides it.")))
    s.append(card(3, "The even-odd pattern", "38",
        do("\U0001F522", "Look at the numbers just before and after an odd number."),
        answers((("Before and after an odd number, the numbers are...", key("even") + " (odd, even, odd, even... keep taking turns)"),
                 ("Make two 2-digit numbers from the digits 1 and 6", key("16 and 61")),
                 ("Which of 16 and 61 is even?", key("16") + " (it ends in 6); 61 is odd"),
                 ("Are there more even or odd numbers between 1 and 100?", key("equal") + " &ndash; 50 even and 50 odd"))),
        tip("Taking turns:", "even and odd numbers come one after another all along the number line.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Write the number", "39",
        do("\U0001F371", "Jaspreet and Gulnaz note the langar donations. Write each as a number."),
        answers((("4 Ones + 7 Tens", key("74")),
                 ("100 &minus; 7", key("93")),
                 ("Twelve", key("12")),
                 ("10+10+10+10+10", key("50")),
                 ("Ten more than three hundred twelve", key("322")))),
        tip("Place value:", "7 tens means 70, and 4 ones means 4, so together it is 74.")))
    s.append(card(2, "Make 3-digit numbers", "41",
        do("\U0001F3B2", "Make numbers with the given digits and compare them."),
        answers((("3-digit numbers from the digits 3 and 7", "for example " + key("337, 373, 733, 377, 773, 737")),
                 ("Smallest of 333, 373, 733...", key("333")),
                 ("6 numbers from 3, 5, 0, 8 that are less than 550", "for example " + key("305, 308, 350, 380, 503, 508")))),
        tip("Smallest and largest:", "to make the largest number put the biggest digit first; for the smallest, put the smallest non-zero digit first.")))
    s.append(card(3, "One more, one less", "42",
        do("➕", "Fill the blanks. Each row goes up by 1 or by 10."),
        answers((("787, 788, ___", key("789")),
                 ("338, ___, 348 (jumps of ___)", "jumps of 5: 338, " + key("343") + ", 348"),
                 ("679, 689, ___ (jumps of 10)", key("699")),
                 ("933, 934, ___", key("935")))),
        tip("Find the jump:", "see how much the number grows between two boxes, then keep adding that jump.")))
    s.append(card(4, "Numbers up to 1000 and beyond", "43",
        do("\U0001F9EE", "Gulnaz counts people coming for lunch. After 999 comes a new number."),
        answers((("What comes after 999?", key("1000") + " (one thousand)"),
                 ("1000 is how many hundreds?", key("10 hundreds")),
                 ("After 1000 comes...", key("1001, 1002, 1003...")),
                 ("How many people came if the 1000th person just arrived?", key("1000")))),
        tip("The Indian number system:", "with only ten symbols 0 to 9 we can write any number, however big.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Half or two quarters?", "62",
        do("\U0001F4C4", "Ikra shares the paper. Samina wants two quarters instead of one half."),
        answers((("Is one half the same as two quarters?", key("Yes") + " &ndash; they are the same size, so the share is equal"),
                 ("Did Ikra share the paper equally?", key("Yes") + " &ndash; one half = two quarters"))),
        tip("Halves and quarters:", "when a whole is cut into 2 equal parts each is a half (1/2); into 4 equal parts each is a quarter (1/4).")))
    s.append(card(2, "Making halves and quarters", "63 and 64",
        do("✂️", "Fold or cut shapes into equal parts."),
        answers((("Each of 2 equal parts is called a...", key("half") + " &ndash; written 1/2"),
                 ("Each of 4 equal parts is called a...", key("quarter") + " &ndash; written 1/4"),
                 ("If a whole is cut into 5 equal parts, each part is...", key("one-fifth") + " &ndash; written 1/5"))),
        own("Fold a rectangle to show halves and quarters in different ways. There are many correct ways &ndash; draw yours.")))
    s.append(card(3, "Sharing the dhokla", "66 and 67",
        do("\U0001F9C7", "As more guests arrive, the dhokla is cut into more equal parts."),
        answers((("2 halves of a dhokla make...", key("1 whole dhokla")),
                 ("Shared among 4, each gets...", key("one-fourth (1/4)")),
                 ("Shared among 5, each gets...", key("one-fifth (1/5)")),
                 ("Who gets a bigger piece &ndash; shared among 9 or 11?", key("among 9") + " (fewer people = bigger share)"),
                 ("How many pieces of 1/6 make a whole?", key("6 pieces")))),
        tip("More sharers, smaller share:", "the more people share one dhokla, the smaller each piece becomes.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Metres and centimetres", "84 and 89",
        do("\U0001F4CF", "A metre scale is split into 100 equal parts called centimetres."),
        answers((("1 metre = how many centimetres?", key("100 cm")),
                 ("1/2 m = ___ cm", key("50 cm")),
                 ("1/4 m = ___ cm", key("25 cm")),
                 ("Is 120 cm the same as 1 m 20 cm?", key("Yes") + " &ndash; both Ramu and Shamu are correct"))),
        tip("Changing units:", "to go from metres to centimetres, each metre becomes 100 cm. 2 m = 200 cm.")))
    s.append(card(2, "Same depth wells", "90",
        do("\U0001F6B0", "Fill in so the two depths are equal, then match the equal wells."),
        answers((("2 m = ___ cm", key("200 cm")),
                 ("___ m = 400 cm", key("4 m")),
                 ("6 m = ___ cm", key("600 cm")),
                 ("Match 1 m 40 cm", "= " + key("140 cm")),
                 ("Match 2 m 30 cm", "= " + key("230 cm")),
                 ("Match 4 m 60 cm", "= " + key("460 cm")),
                 ("Match 5 m 50 cm", "= " + key("550 cm")))),
        tip("Mixed units:", "1 m 40 cm means 100 cm + 40 cm = 140 cm.")))
    s.append(card(3, "Border stickers (perimeter)", "89",
        do("\U0001F4CF", "A 2 m board is covered with 20 cm stickers along its length."),
        answers((("A board is 2 m = 200 cm long. A sticker is 20 cm.", "200 &divide; 20 = " + key("10 stickers")),)),
        tip("Perimeter:", "the length of the boundary of a shape is its perimeter. Count the unit lengths all the way round.")))
    s.append(card(4, "Measure it yourself", "83 to 93",
        do("✋", "Measure lengths and perimeters around you with a scale or your handspan."),
        own("The length of your textbook, the height of your chair and the width of your desk are your own measurements. Guess first, then measure in cm and write what you find.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Shopping balances", "98",
        do("\U0001F9FE", "Balance = money paid &minus; cost. Fill the missing amounts."),
        answers((("Cost " + R + "435, paid " + R + "500. Balance?", key(R + "65")),
                 ("Cost " + R + "185, paid " + R + "200. Balance?", key(R + "15")),
                 ("Cost " + R + "149, paid " + R + "500. Balance?", key(R + "351")),
                 ("Paid " + R + "200, balance " + R + "75. Cost?", key(R + "125")),
                 ("Balance " + R + "120, cost " + R + "580. Paid?", key(R + "700")))),
        tip("Balance:", "the change you get back is the money you paid minus the cost of the things.")))
    s.append(card(2, "The orange puzzle", "99",
        do("\U0001F34A", "Each child buys 2 oranges at " + R + "21 each, so each spends " + R + "42."),
        answers((("Krishna pays a " + R + "50 note. Balance?", "50 &minus; 42 = " + key(R + "8")),
                 ("Sudama pays a " + R + "100 note. Balance?", "100 &minus; 42 = " + key(R + "58")),
                 ("Mala pays a " + R + "200 note. Balance?", "200 &minus; 42 = " + key(R + "158")),
                 ("Neela pays a " + R + "500 note. Balance?", "500 &minus; 42 = " + key(R + "458")))),
        tip("Two oranges:", "2 &times; " + R + "21 = " + R + "42 is the cost. Then take it away from each note.")))
    s.append(card(3, "Adding on the trip", "101 to 104",
        do("➕", "Add with regrouping (10 ones make 1 ten, 10 tens make 1 hundred)."),
        answers((("24 teachers + 28 teachers", "24 + 28 = " + key("52")),
                 ("438 children + 476 children", "438 + 476 = " + key("914")),
                 ("Pusaw: " + R + "38 + " + R + "16", "= " + key(R + "54")),
                 ("Piggy bank " + R + "185 + " + R + "125", "= " + key(R + "310")))),
        tip("Regrouping:", "add the ones first; if they make 10 or more, carry one group over to the next column.")))
    s.append(card(4, "Taking away on the trip", "106 to 108",
        do("➖", "Subtract with regrouping when there are not enough ones or tens."),
        answers((("83 bought pusaw, 46 bought fruit. How many more pusaw?", "83 &minus; 46 = " + key("37")),
                 ("438 children, 215 have gone. How many waiting?", "438 &minus; 215 = " + key("223")),
                 ("Had " + R + "310, left with " + R + "179. Spent?", "= " + key(R + "131")),
                 ("527 mangoes this year, 264 last year. How many more?", "= " + key("263")),
                 ("639 dolls made, 531 sold. Left?", "= " + key("108")))),
        tip("Borrowing:", "when the ones are too few, open one ten into 10 ones before taking away.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Grams and kilograms", "116 and 117",
        do("⚖️", "1000 g make 1 kg. Write the smaller packets as a fraction of a kg."),
        answers((("1000 g = ___ kg", key("1 kg")),
                 ("500 g = ___ kg", key("1/2 kg")),
                 ("250 g = ___ kg", key("1/4 kg")),
                 ("How many 250 g packets balance a 500 g packet?", key("2 packets")))),
        tip("Weight units:", "kg is for heavy things, g for light things. 1 kg = 1000 g.")))
    s.append(card(2, "Boxes to pack 1 kg sweets", "119",
        do("\U0001F9C1", "How many boxes are needed to pack 1 kg (1000 g) of kaju-katli?"),
        answers((("Boxes of 500 g each", "1000 &divide; 500 = " + key("2 boxes")),
                 ("Boxes of 250 g each", "= " + key("4 boxes")),
                 ("Boxes of 100 g each", "= " + key("10 boxes")),
                 ("Boxes of 50 g each", "= " + key("20 boxes")),
                 ("10 g erasers to match 50 g haldi", key("5 erasers")),
                 ("Erasers (10 g) to match 250 g sugar", key("25 erasers")))),
        tip("How many fit:", "divide the total weight by the size of one box.")))
    s.append(card(3, "Litres and millilitres", "123 to 125",
        do("\U0001F9EA", "1000 ml make 1 litre. Count how many small bottles fill a 1 l bottle."),
        answers((("500 ml bottles to fill 1 l", key("2")),
                 ("250 ml bottles to fill 1 l", key("4")),
                 ("100 ml bottles to fill 1 l", key("10")),
                 ("10 ml cups to fill 1 l", key("100")),
                 ("1 l oil in 50 ml bottles", key("20 bottles")))),
        tip("Capacity:", "litre (l) is for a lot of liquid, millilitre (ml) for a little. 1 l = 1000 ml.")))
    s.append(card(4, "Heaviest to lightest", "115 and 121",
        do("\U0001F418", "Order things by weight, and match objects to sensible weights."),
        answers((("An elephant weighs about...", key("more than 1000 kg")),
                 ("A cat weighs about...", key("3 kg to 5 kg")),
                 ("A pen weighs about...", key("10 g to 15 g")),
                 ("A leaf weighs about...", key("1 g to 5 g")))),
        own("Write the heaviest object at your home and your own weight. These are your own answers &ndash; find out and fill them in.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Animal jumps &ndash; multiples", "128 and 129",
        do("\U0001F438", "Each animal jumps equal steps. The numbers it lands on are its multiples."),
        answers((("The frog jumps 3s. Will it touch 67?", key("No") + " &ndash; 67 is not a multiple of 3"),
                 ("Squirrel jumps 4s. Jumps to reach 60?", "60 &divide; 4 = " + key("15 jumps")),
                 ("Rabbit jumps 6s. Smallest 3-digit number it lands on?", key("102") + " (17 jumps)"),
                 ("To reach 48: rabbit (6s) and kangaroo (8s) jumps?", "rabbit " + key("8 jumps") + ", kangaroo " + key("6 jumps")))),
        tip("Multiples:", "the multiples of 3 are 3, 6, 9, 12... A number is a multiple of 3 only if it is in that list.")))
    s.append(card(2, "Common multiples and the chase", "130",
        do("\U0001F408", "Find numbers two animals share, and play the cat-and-rat game."),
        answers((("A few common multiples of 3 and 4", key("12, 24, 36")),
                 ("A few common multiples of 6 and 8", key("24, 48, 72")),
                 ("Cat on 6 (+3 each turn), rat on 12 (+2 each turn). Where does the cat catch the rat?",
                  "at " + key("24") + " &ndash; after 6 turns both reach 24"))),
        tip("Common multiples:", "numbers that appear in both animals' jump-lists are their common multiples.")))
    s.append(card(3, "Gulabo's garden (multiply)", "131 and 132",
        do("\U0001F33C", "Equal groups of petals. Multiply to find the total."),
        answers((("12 lily flowers, 3 petals each", "12 &times; 3 = " + key("36 petals")),
                 ("Hibiscus has 5 petals. 80 petals means how many flowers?", "80 &divide; 5 = " + key("16 flowers")),
                 ("Radha bakes 18 cupcakes a tray. 2 trays?", "= " + key("36 cupcakes")),
                 ("108 cupcakes, 18 per tray. How many trays?", "= " + key("6 trays")))),
        tip("Multiplication:", "equal groups added again and again. 12 groups of 3 is 12 &times; 3 = 36.")))
    s.append(card(4, "Doubling magic", "134",
        do("\U0001FA84", "Double each number (add it to itself)."),
        answers((("Double of 32", key("64")), ("Double of 14", key("28")), ("Double of 26", key("52")),
                 ("Double of 17", key("34")), ("Double of 39", key("78")), ("Double of 45", key("90")))),
        tip("Doubling:", "doubling always gives an even number, so the ones digit is 0, 2, 4, 6 or 8.")))
    s.append(card(5, "Multiples of tens", "137",
        do("\U0001F6B2", "Use tens to multiply quickly."),
        answers((("10 &times; 3 (wheels in 10 tricycles)", key("30")),
                 ("20 &times; 3", key("60")),
                 ("30 &times; 4", key("120")),
                 ("40 &times; 6", key("240")),
                 ("60 &times; 8", key("480")))),
        tip("Times a multiple of ten:", "6 &times; 8 = 48, so 60 &times; 8 = 480 (ten times as much).")))
    s.append(card(6, "Multiply using 10s", "138 and 139",
        do("\U0001F9C1", "Split the groups into tens and ones, then add."),
        answers((("18 boxes, 4 cupcakes each", "18 &times; 4 = " + key("72 cupcakes")),
                 ("23 carts, 8 bamboo rods each", "23 &times; 8 = " + key("184 rods")),
                 ("25 geese (2 legs) and 12 sheep (4 legs). Total legs?", "50 + 48 = " + key("98 legs")),
                 ("8 children a row, 15 rows", "8 &times; 15 = " + key("120 children")),
                 ("9 books a pile, 14 piles", "9 &times; 14 = " + key("126 books")))),
        tip("Split to multiply:", "18 &times; 4 = (10 &times; 4) + (8 &times; 4) = 40 + 32 = 72.")))
    s.append(card(7, "Division &ndash; sharing legs", "140 and 141",
        do("➗", "Take away equal groups to divide. Note any remainder."),
        answers((("58 wheels, 3 per tempo. Tempos?", "58 &divide; 3 = " + key("19 tempos, 1 wheel left")),
                 ("88 legs, 4 per cow. Cows?", "88 &divide; 4 = " + key("22 cows")),
                 ("72 octopus legs, 8 each. Octopuses?", "= " + key("9 octopuses")),
                 ("50 shuttlecocks, 4 a box. Boxes?", "= " + key("12 boxes, 2 left")),
                 ("75 rose saplings, 5 a row. Rows?", "= " + key("15 rows")))),
        tip("Remainder:", "when things do not share out evenly, the few left over are the remainder.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The NIM game", "149",
        do("\U0001F3AF", "Players add 1 or 2 each turn to reach 10 first."),
        answers((("Other player reached 8, it is your turn. Can you win?", key("Yes") + " &ndash; add 2 to make 10"),
                 ("Other player reached 7, your turn. Can you reach 10 safely?", key("No") + " &ndash; whatever you add (to 8 or 9), they finish 10"),
                 ("The safe number to be on is...", key("7") + " (then you always reach 10)"))),
        tip("Winning trick:", "try to land on 7. From 7 your friend reaches 8 or 9, and then you make 10.")))
    s.append(card(2, "How many elephants?", "152 and 155",
        do("\U0001F418", "Add the 4-digit populations with regrouping."),
        answers((("Karnataka 6049 + Kerala 3054 elephants", "= " + key("9103")),
                 ("Assam has 5719, that is 3965 more than Meghalaya. Meghalaya?", "5719 &minus; 3965 = " + key("1754")))),
        tip("Regroup to thousands:", "10 ones = 1 ten, 10 tens = 1 hundred, 10 hundreds = 1 thousand.")))
    s.append(card(3, "Leopards and tigers", "153 and 154",
        do("\U0001F405", "Add and compare the big numbers."),
        answers((("Leopards: Gujarat 1355 + Karnataka 1131 + MP 1817", "= " + key("4303")),
                 ("Maharashtra 444 tigers. MP has 341 more. MP tigers?", "444 + 341 = " + key("785")),
                 ("Uttarakhand has 116 more than Maharashtra. Uttarakhand tigers?", "444 + 116 = " + key("560")),
                 ("Total tigers in the three states?", "444 + 785 + 560 = " + key("1789")))),
        tip("Read carefully:", "“more than” means add to the first number.")))
    s.append(card(4, "Visitors and vehicles", "157 and 158",
        do("\U0001F697", "Solve the more-or-less word problems."),
        answers((("Kaziranga: Dec 8591, Nov 6415. How many more in December?", "= " + key("2176")),
                 ("November is 1587 more than October. October visitors?", "6415 &minus; 1587 = " + key("4828")),
                 ("Jeeps 6304; buses 253 more. Buses?", "= " + key("6557")),
                 ("Tractors 5247 less than buses. Tractors?", "6557 &minus; 5247 = " + key("1310")),
                 ("Taxis 1579 more than tractors. Taxis?", "1310 + 1579 = " + key("2889")))),
        tip("Step by step:", "find one amount first, then use it to find the next.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "The line of symmetry", "164",
        do("\U0001FA9E", "A line of symmetry divides a shape into two matching halves."),
        answers((("What is a line of symmetry?", "a line that splits a shape into " + key("two equal mirror halves")),
                 ("Fold a shape along its line of symmetry &ndash; the two halves...", key("match exactly")))),
        tip("Mirror halves:", "if you fold along the line of symmetry, one half sits exactly on the other.")))
    s.append(card(2, "Lines of symmetry in shapes", "167 and 170",
        do("\U0001F536", "Count the lines of symmetry of each shape."),
        answers((("A square", key("4 lines")),
                 ("A rectangle", key("2 lines")),
                 ("An equilateral triangle", key("3 lines")),
                 ("A circle", key("many (countless) lines")))),
        tip("How to check:", "trace the shape, fold it different ways, and see which folds make the halves match.")))
    s.append(card(3, "Mirror numbers and letters", "168 and 169",
        do("\U0001FA9E", "Some numbers and letters look the same in a mirror."),
        answers((("Which digits look the same in a vertical mirror?", key("0, 1 and 8")),
                 ("A 3-digit number near 120 that reads the same in a mirror", key("101") + " (or 111, 181)"),
                 ("Why is “AMBULANCE” written reversed on the front?", "so it reads the " + key("right way in a driver's mirror")))),
        own("Make your own 4-digit number that looks the same in a mirror (using 0, 1, 8) and show where the mirror goes &ndash; there are many answers.")))
    s.append(card(4, "Tiling patterns", "170 and 171",
        do("\U0001F9E9", "Find the repeating tile and continue the pattern with no gaps or overlaps."),
        own("Identify the repeating unit in each tile pattern and carry it on. Tiles can be slid, flipped or turned &ndash; draw your own pattern to fit perfectly.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Leap years", "175 and 176",
        do("\U0001F4C5", "A leap year has one extra day and comes every four years."),
        answers((("Days in February 2024?", key("29") + " (leap year)"),
                 ("Days in February 2025?", key("28")),
                 ("How many days in a leap year?", key("366")),
                 ("Leap years around 2024", key("2016, 2020, 2024, 2028, 2032")))),
        tip("Leap year:", "every 4th year February gets a 29th day, so that year has 366 days instead of 365.")))
    s.append(card(2, "Days and dates", "176",
        do("\U0001F5D3️", "Read the calendar in DD/MM/YYYY form."),
        answers((("July 1 is Monday. The next two Mondays?", key("July 8 and July 15")),
                 ("Laali born 04/07/2014, Chotu born 04/12/2019. Who is older?", key("Laali") + " (born earlier)"),
                 ("Laali turns 5 on...", key("04/07/2019")),
                 ("Chotu's 10th birthday is on...", key("04/12/2029")))),
        tip("DD/MM/YYYY:", "04/07/2024 means the 4th day of the 7th month (July), year 2024.")))
    s.append(card(3, "Hours and minutes", "181 and 182",
        do("⏰", "1 hour = 60 minutes. Work out the finishing times."),
        answers((("Half an hour = ___ minutes", key("30")),
                 ("Quarter of an hour = ___ minutes", key("15")),
                 ("Three quarters of an hour = ___ minutes", key("45")),
                 ("Raghav: leaves 8:20, returns 8:35. Time taken?", key("15 minutes")),
                 ("Homework starts 10:20, takes 25 min. Finishes at?", key("10:45")),
                 ("Reading starts 4:15 PM, takes 45 min. Finishes at?", key("5:00 PM")))),
        tip("Add the minutes:", "count on from the start time. 10:20 + 25 min = 10:45.")))
    s.append(card(4, "AM, PM and the digital clock", "180",
        do("\U0001F552", "AM is before noon, PM is after. Write time the digital way."),
        answers((("9:45 AM in digital time", key("09:45")),
                 ("11:20 hours is...", key("11:20 AM")),
                 ("3:00 PM in digital time", key("15:00")),
                 ("5:20 PM in digital time", key("17:20")),
                 ("20:00 hours is...", key("8:00 PM")))),
        tip("After noon:", "for PM times on a digital clock, add 12 to the hour: 3 PM is 15:00.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Times-10 and splitting", "184 and 185",
        do("\U0001F522", "Multiply by 10, and split a number into tens and ones."),
        answers((("2 &times; 10", key("20")), ("5 &times; 10", key("50")), ("8 &times; 10", key("80")),
                 ("10 &times; 10", key("100")),
                 ("5 &times; 15 = 5&times;10 + 5&times;5", "50 + 25 = " + key("75")))),
        tip("Times ten:", "multiplying by 10 just adds a zero: 8 &times; 10 = 80.")))
    s.append(card(2, "Building the times-15 table", "186",
        do("\U0001F9EE", "Make the 15 table by adding 15 each time."),
        answers((("1&times;15 to 5&times;15", key("15, 30, 45, 60, 75")),
                 ("6&times;15 to 10&times;15", key("90, 105, 120, 135, 150")),
                 ("3 &times; 14 (split and double 3&times;7)", "21 + 21 = " + key("42")),
                 ("6 &times; 14", "= " + key("84")))),
        tip("Doubling trick:", "6 &times; 14 is double of 6 &times; 7 = double of 42 = 84.")))
    s.append(card(3, "Multiplying tens together", "189 and 190",
        do("\U0001F68C", "Think in tens to multiply bigger numbers."),
        answers((("14 &times; 10", key("140")), ("20 &times; 10", key("200")),
                 ("12 &times; 20", key("240")), ("24 &times; 40", key("960")),
                 ("13 &times; 30", key("390")), ("70 &times; 80", key("5600")))),
        tip("Groups of ten:", "12 &times; 20 = 12 &times; 2 tens = 24 tens = 240.")))
    s.append(card(4, "The toy train", "190 and 191",
        do("\U0001F686", "Each coach seats 14. Multiply and divide."),
        answers((("15 coaches, 14 children each", "15 &times; 14 = " + key("210 children")),
                 ("324 children, 14 a coach. Coaches needed?", "324 &divide; 14 = 23 remainder 2, so " + key("24 coaches") + " (2 children in the last)"),
                 ("Vande Bharat: 64 flights, 152 people each", "64 &times; 152 = " + key("9728 people")))),
        tip("Area way to multiply:", "15 &times; 14 = 100 + 40 + 50 + 20 = 210 (split both into tens and ones).")))
    s.append(card(5, "Dividing by 10 and 100", "197 and 198",
        do("➗", "Share into equal groups of 10 or 100."),
        answers((("960 participants, 64 a boat. Boats?", "960 &divide; 64 = " + key("15 boats")),
                 ("870 bananas, 10 a bunch. Bunches?", key("87 bunches")),
                 (R + "1000 shared among 10 children", key(R + "100 each")),
                 ("Punjab Mail: 96 passengers in 3 coaches. Per coach?", "96 &divide; 3 = " + key("32")),
                 ("24 coaches, 72 passengers each. Total?", "24 &times; 72 = " + key("1728 people")))),
        tip("Divide by ten:", "870 &divide; 10 = 87 &ndash; dividing by 10 drops one zero.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "The favourite subject survey", "204 and 205",
        do("\U0001F4CA", "45 children named their favourite subject. Count each one from the list."),
        answers((("Mathematics (M)", key("10 children")),
                 ("Languages (L)", key("8 children")),
                 ("The World Around Us (T)", key("7 children")),
                 ("Physical Education (P.E.)", key("11 children")),
                 ("Arts (A)", key("9 children")))),
        tip("Check your count:", "10 + 8 + 7 + 11 + 9 = 45 &ndash; the total must match the 45 children.")))
    s.append(card(2, "Reading the table", "205",
        do("\U0001F50D", "Use your counts to answer."),
        answers((("Most common favourite subject?", key("Physical Education") + " (11 children)"),
                 ("Least common favourite subject?", key("The World Around Us") + " (7 children)"),
                 ("Which way of showing the data is easier?", "the " + key("table") + " &ndash; the numbers are easy to compare"))),
        tip("Most and least:", "the biggest number is the most liked, the smallest number is the least liked.")))
    s.append(card(3, "Golas, games and the Bal Mela", "206 to 208",
        do("\U0001F367", "Count tallies and read the pictograph."),
        own("Count the golas of each colour, and the children who play chess, cricket, both or neither, from the picture in your book. The most-eaten colour and the best-selling day come from your own counts."),
        tip("Pictograph:", "each picture stands for a number; count the pictures in a row to read its total.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Shapes Around Us.pdf",
         title="Shapes Around Us", unit="Maths Mela &middot; 3D Shapes", build=ch1),
    dict(number=2, file="02 - Hide and Seek.pdf",
         title="Hide and Seek", unit="Maths Mela &middot; Views and Position", build=ch2),
    dict(number=3, file="03 - Patterns Around Us.pdf",
         title="Patterns Around Us", unit="Maths Mela &middot; Even and Odd", build=ch3),
    dict(number=4, file="04 - Thousands Around Us.pdf",
         title="Thousands Around Us", unit="Maths Mela &middot; Numbers to 1000", build=ch4),
    dict(number=5, file="05 - Sharing and Measuring.pdf",
         title="Sharing and Measuring", unit="Maths Mela &middot; Fractions", build=ch5),
    dict(number=6, file="06 - Measuring Length.pdf",
         title="Measuring Length", unit="Maths Mela &middot; Length and Perimeter", build=ch6),
    dict(number=7, file="07 - The Cleanest Village.pdf",
         title="The Cleanest Village", unit="Maths Mela &middot; Addition and Subtraction", build=ch7),
    dict(number=8, file="08 - Weigh it, Pour it.pdf",
         title="Weigh it, Pour it", unit="Maths Mela &middot; Weight and Capacity", build=ch8),
    dict(number=9, file="09 - Equal Groups.pdf",
         title="Equal Groups", unit="Maths Mela &middot; Multiplication and Division", build=ch9),
    dict(number=10, file="10 - Elephants, Tigers, and Leopards.pdf",
         title="Elephants, Tigers, and Leopards", unit="Maths Mela &middot; 4-digit Numbers", build=ch10),
    dict(number=11, file="11 - Fun with Symmetry.pdf",
         title="Fun with Symmetry", unit="Maths Mela &middot; Symmetry", build=ch11),
    dict(number=12, file="12 - Ticking Clocks and Turning Calendar.pdf",
         title="Ticking Clocks and Turning Calendar", unit="Maths Mela &middot; Time", build=ch12),
    dict(number=13, file="13 - The Transport Museum.pdf",
         title="The Transport Museum", unit="Maths Mela &middot; Multiplication and Division", build=ch13),
    dict(number=14, file="14 - Data Handling.pdf",
         title="Data Handling", unit="Maths Mela &middot; Data Handling", build=ch14),
]
