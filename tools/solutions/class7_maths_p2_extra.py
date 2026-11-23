"""Class 7 Maths "Ganita Prakash Part II" (English): notes for the Quick Summary
and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (gegp201-gegp207, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Every answer was worked out from the chapter's own
exercises and examples and checked.
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Geometric Twins
        teach="This chapter is about congruence - figures that have exactly the same shape and size. "
              "The child learns to recognise congruent figures and triangles, and the conditions "
              "SSS, SAS, ASA, AAS and RHS that guarantee two triangles are congruent.",
        points=[("📐", "Congruent figures have the same shape and size and can be made to overlap exactly."),
                ("🔺", "SSS, SAS, ASA, AAS and RHS are conditions that guarantee two triangles are congruent."),
                ("⚠️", "Two sides and a non-included angle (SSA) do not always guarantee congruence."),
                ("🔻", "Angles opposite equal sides are equal; every angle of an equilateral triangle is 60°.")],
        words=[("📐", "congruent"), ("🔺", "triangle"), ("📏", "side"), ("🔄", "angle"),
               ("✅", "SSS"), ("📐", "SAS"), ("🔁", "ASA"), ("⬛", "RHS")],
        remember="SSS, SAS, ASA, AAS and RHS guarantee congruence, but SSA does not.",
        pick=[("Two triangles with equal three sides are congruent by SSS / SAS.", "SSS"),
              ("The angles of an equilateral triangle are each 60° / 90°.", "60°"),
              ("Two sides and a non-included angle (SSA) always / do not always guarantee congruence.", "do not always"),
              ("In an isosceles triangle, angles opposite the equal sides are equal / unequal.", "equal")],
        blanks=[("🔺", "When two sides and the included angle are equal, the condition is called %s.", "SAS"),
                ("📐", "The angle opposite the right angle in a right triangle is called the %s.", "hypotenuse"),
                ("🔻", "If AB = AC and ∠A = 80°, then ∠B = ∠C = %s.", "50°"),
                ("⭕", "If A is the centre of a circle and ∠A = 120°, then ∠B = ∠C = %s.", "30°")],
        ask=[("Which five conditions guarantee that two triangles are congruent?", "<b>SSS, SAS, ASA, AAS and RHS</b>."),
             ("What are the angles of an equilateral triangle?", "Each one is <b>60°</b>."),
             ("If ΔHEN ≅ ΔBIG, give one other correct way to write it.", "<b>ΔHNE ≅ ΔBGI</b> (the matching order is kept).")]),
    2: dict(  # Operations with Integers
        teach="This chapter extends multiplication and division to integers (positive and negative "
              "whole numbers and zero). The child learns the sign rules, sees them as patterns and "
              "token models, and uses the commutative, associative and distributive properties.",
        points=[("✖️", "Like signs give a positive product; unlike signs give a negative product."),
                ("➗", "The same sign rule works for division of integers."),
                ("🔁", "Integer multiplication is commutative, associative and distributive over addition."),
                ("🧮", "To find two numbers from their sum and difference, use (sum ± difference) ÷ 2.")],
        words=[("➕", "positive"), ("➖", "negative"), ("✖️", "product"), ("➗", "quotient"),
               ("🔁", "commutative"), ("🔗", "associative"), ("📦", "distributive"), ("0️⃣", "integer")],
        remember="A product or quotient is positive when the signs are the same, negative when they differ.",
        pick=[("The product (−6) × (−3) is 18 / −18.", "18"),
              ("The product (−8) × 4 is −32 / 32.", "−32"),
              ("An even number of negative factors gives a positive / negative product.", "positive"),
              ("36 ÷ (−18) equals −2 / 2.", "−2")],
        blanks=[("✖️", "3 × (−2) = %s.", "−6"),
                ("➗", "84 ÷ (−4) = %s.", "−21"),
                ("🌡️", "A room at 32°C cooling 5°C each hour for 10 hours reaches %s.", "−18°C"),
                ("🔢", "If sum = 27 and difference = 9, the two numbers are 18 and %s.", "9")],
        ask=[("What is the sign of the product of two negative integers?", "<b>Positive</b>."),
             ("Given 123 × 456 = 56,088, what is (−123) × (−456)?", "<b>56,088</b>."),
             ("Find three consecutive integers whose product is −6.", "<b>−3, −2 and −1</b>.")]),
    3: dict(  # Finding Common Ground
        teach="This chapter is about the Highest Common Factor (HCF) and the Lowest Common Multiple "
              "(LCM). The child finds them by prime factorisation, explores their patterns, and uses "
              "the fact that HCF × LCM equals the product of the two numbers.",
        points=[("🔝", "The HCF is the greatest factor shared by the numbers."),
                ("🔽", "The LCM is the smallest multiple shared by the numbers."),
                ("🧱", "Prime factorisation gives both: common primes (fewest times) for HCF, all primes (most times) for LCM."),
                ("🔗", "For any two numbers, HCF × LCM = the product of the numbers.")],
        words=[("🔝", "HCF"), ("🔽", "LCM"), ("🧱", "factor"), ("🔁", "multiple"),
               ("✖️", "prime"), ("🧩", "common"), ("🤝", "co-prime"), ("📐", "divisor")],
        remember="HCF × LCM = product of the two numbers.",
        pick=[("The HCF of 24 and 180 is 12 / 6.", "12"),
              ("The LCM of 30 and 72 is 360 / 180.", "360"),
              ("HCF × LCM equals the sum / product of the two numbers.", "product"),
              ("The largest square tile for a 12 ft by 16 ft room has side 4 ft / 6 ft.", "4 ft")],
        blanks=[("🧱", "The HCF of 400 and 2500 is %s.", "100"),
                ("🔁", "The LCM of 36 and 54 is %s.", "108"),
                ("🐄", "Cows split equally through gates of 3, 5 and 7, fewer than 200, number %s.", "105"),
                ("🔝", "The largest number dividing both 306 and 36 is %s.", "18")],
        ask=[("How do you find the HCF from prime factorisations?", "Take each <b>common prime</b> the <b>fewest</b> times it appears."),
             ("Find two numbers whose HCF is 1 and LCM is 66.", "<b>6 and 11</b>."),
             ("What is the smallest number that is a multiple of 1, 2, 3, 4, 5, 6, 8, 9 and 10?", "<b>360</b>.")]),
    4: dict(  # Another Peek Beyond the Point
        teach="This chapter develops multiplication and division of decimals. The child multiplies as "
              "with whole numbers and then places the decimal point, divides using place value (long "
              "division), and sees that some decimal divisions never end.",
        points=[("✖️", "To multiply decimals, multiply as whole numbers, then count the decimal places."),
                ("➗", "To divide by a decimal, scale both numbers by 10, 100, ... to make the divisor whole."),
                ("📉", "Multiplying by a number between 0 and 1 makes the result smaller."),
                ("🔁", "Some decimal divisions, like 10 ÷ 3, never end and repeat.")],
        words=[("🔟", "decimal"), ("✖️", "multiply"), ("➗", "divide"), ("📍", "place value"),
               ("🧮", "quotient"), ("📏", "tenth"), ("💯", "hundredth"), ("🔁", "recurring")],
        remember="The product of two decimals has as many decimal places as the two numbers together.",
        pick=[("27.34 × 6 equals 164.04 / 16.404.", "164.04"),
              ("The product of two numbers between 0 and 1 is smaller / larger than both.", "smaller"),
              ("1526 ÷ 4 equals 381.5 / 38.15.", "381.5"),
              ("13/4 as a decimal is 3.25 / 3.4.", "3.25")],
        blanks=[("✖️", "0.432 × 0.23 = %s.", "0.09936"),
                ("➗", "3 litres of juice shared among 8 friends is %s each.", "375 mL"),
                ("📏", "A 12-sided regular polygon of perimeter 208.8 cm has side %s.", "17.4 cm"),
                ("🧮", "Given 156 × 12 = 1872, 187.2 ÷ 1.2 = %s.", "156")],
        ask=[("Where do you place the decimal point in a product?", "After as many digits as the <b>two factors have in total</b>."),
             ("What is 2.46 ÷ 0.15?", "<b>16.4</b>."),
             ("Does 10 ÷ 3 end?", "<b>No</b> - it is 3.333... and never ends.")]),
    5: dict(  # Connecting the Dots
        teach="This chapter is about statistics: using a single value to represent data. The child "
              "finds the mean and the median, learns how outliers affect them, reads dot plots, and "
              "compares data using double-bar graphs.",
        points=[("📊", "The mean = sum of the values ÷ number of values; it is the fair share."),
                ("⚖️", "The median is the middle value of the sorted data."),
                ("🚩", "An outlier is a value far from the rest; it shifts the mean but barely moves the median."),
                ("📈", "Dot plots and double-bar graphs help us compare and understand data.")],
        words=[("📊", "mean"), ("⚖️", "median"), ("🚩", "outlier"), ("🔢", "data"),
               ("📈", "bar graph"), ("⚫", "dot plot"), ("➕", "average"), ("📏", "range")],
        remember="The mean is pulled by outliers, but the median stays near the middle of the data.",
        pick=[("The mean of 6, 2, 9, 5, 4, 6, 3, 5 is 5 / 6.", "5"),
              ("The middle value of sorted data is the mean / median.", "median"),
              ("An outlier affects the mean more / less than the median.", "more"),
              ("For an even number of values, the median is the average of the two middle / first values.", "two middle")],
        blanks=[("📊", "The mean of 1555, 1670, 1750, 2013, 2040, 2126 is %s.", "1859"),
                ("⚖️", "The median height of 118, 165, 170, 173, 175 is %s.", "170 cm"),
                ("🔢", "Player A scoring 14, 16, 10, 10 has an average of %s.", "12.5"),
                ("🚩", "In Poovizhi's family, the outlier height is %s.", "118 cm")],
        ask=[("How is the arithmetic mean calculated?", "<b>Sum of the values ÷ number of values</b>."),
             ("Why can the median represent data better than the mean?", "Because it is <b>not pulled by outliers</b>."),
             ("Is 'Do you like reading?' a statistical question?", "<b>No</b> - it is not answered by collecting varying data.")]),
    6: dict(  # Constructions and Tilings
        teach="This chapter uses only a ruler and compass to construct figures, and explores tiling. "
              "The child constructs perpendicular bisectors, 90°, 60°, 45° and 30° angles, copies and "
              "bisects angles, and learns when a region can be covered by tiles without gaps.",
        points=[("📐", "A perpendicular bisector cuts a segment in half at a right angle."),
                ("🧭", "A 60° angle comes from an equilateral triangle; bisecting halves any angle."),
                ("🔺", "Angles meeting at a point add up to 360°."),
                ("🧱", "Tiling covers a region with no gaps or overlaps; colouring helps test it.")],
        words=[("📐", "bisector"), ("🧭", "compass"), ("📏", "ruler"), ("🔄", "angle"),
               ("🔺", "equilateral"), ("⬡", "hexagon"), ("🧱", "tiling"), ("✂️", "perpendicular")],
        remember="A 2 × 1 tile covers two squares, so a region must have an even number of unit squares to be tiled.",
        pick=[("Splitting 360° into 8 equal parts gives 45° / 60°.", "45°"),
              ("A 60° angle is built from an equilateral triangle / a square.", "an equilateral triangle"),
              ("Angles meeting at a point add up to 360° / 180°.", "360°"),
              ("A 5 × 7 grid can / cannot be tiled with 2 × 1 tiles.", "cannot")],
        blanks=[("📐", "A perpendicular bisector meets the segment at a %s angle.", "90°"),
                ("🔺", "Each interior angle of a regular hexagon is %s.", "120°"),
                ("🧭", "A 45° angle is made by bisecting a %s angle.", "90°"),
                ("🧱", "A region tiled with 2 × 1 tiles must have equal numbers of black and %s squares.", "white")],
        ask=[("How do you make a 60° angle with a ruler and compass?", "By constructing an <b>equilateral triangle</b>."),
             ("Why can a 5 × 7 grid not be tiled with 2 × 1 tiles?", "It has <b>35 squares</b>, an odd number."),
             ("Which regular polygons tile the whole plane?", "The <b>triangle, square and hexagon</b>.")]),
    7: dict(  # Finding the Unknown
        teach="This chapter is about equations. The child frames equations from weighing scales, "
              "patterns and word problems, and solves them by doing the same operation on both sides "
              "so the unknown is found.",
        points=[("⚖️", "An equation states that two expressions are equal (LHS = RHS)."),
                ("🔁", "Doing the same operation to both sides keeps the equation balanced."),
                ("📝", "Word problems are solved by naming the unknown and forming an equation."),
                ("🧮", "A term moved across the equals sign changes to its inverse.")],
        words=[("⚖️", "equation"), ("❓", "unknown"), ("🔤", "letter-number"), ("🟰", "LHS = RHS"),
               ("➕", "inverse"), ("🔁", "balance"), ("📝", "solve"), ("🔢", "solution")],
        remember="Whatever you do to one side of an equation, do exactly the same to the other side.",
        pick=[("The solution of 3x − 10 = 35 is x = 15 / x = 10.", "x = 15"),
              ("Solving 5s = 3s gives s = 0 / s = 1.", "s = 0"),
              ("A term moved to the other side changes to its inverse / stays the same.", "inverse"),
              ("Position n of the matchstick pattern needs 2n + 1 / 2n − 1 sticks.", "2n + 1")],
        blanks=[("🧩", "The matchstick position using 99 sticks is n = %s.", "49"),
                ("⚖️", "Solving 2y = 60 gives y = %s.", "30"),
                ("🧱", "A brick weighing 1 kg more than half its weight weighs %s.", "2 kg"),
                ("🚕", "If 800 + 20k = 2200, the kilometres travelled are %s.", "70")],
        ask=[("How do you keep an equation balanced?", "Do the <b>same operation on both sides</b>."),
             ("Solve 2(x − 4) = −16.", "<b>x = −4</b>."),
             ("28 heads and 80 feet of children and donkeys - how many donkeys?", "<b>12 donkeys</b> (and 16 children).")]),
}

SUMMARY, QBANK = sheets("class7_maths_p2", DATA, "en")
