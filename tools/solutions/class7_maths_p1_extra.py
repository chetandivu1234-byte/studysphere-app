"""Class 7 Maths "Ganita Prakash Part I" (English): notes for the Quick Summary
and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (gegp101-gegp108, Reprint 2026-27)
and their appended answer keys. The Quick Summary opens with a short "what this
chapter teaches" explanation, then the key points and words. The Question Bank
uses pick / blanks / ask (questions with answers).
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Large Numbers Around Us
        teach="This chapter explores large numbers - lakhs, crores and arabs, and millions and "
              "billions. The child learns to read and write them in the Indian and American systems, "
              "to round and estimate them, and to get a feel for how big such numbers really are.",
        points=[("🔢", "One lakh is 1,00,000 (1 followed by 5 zeroes); one crore is 1 followed by 7 zeroes."),
                ("🌐", "The Indian system groups digits 3-2-2 (thousand, lakh, crore); the American 3-3-3."),
                ("📏", "One million is ten lakhs, and one arab (a hundred crore) is one billion."),
                ("🎯", "We often round numbers up or down, as an estimate is usually enough.")],
        words=[("🔢", "lakh"), ("💯", "crore"), ("🌐", "million"), ("📈", "billion"),
               ("📊", "place value"), ("🎯", "estimate"), ("🔻", "round"), ("🧮", "arab")],
        remember="One lakh is a hundred thousand, and one crore is a hundred lakh.",
        pick=[("One lakh is written with 5 / 6 zeroes.", "5"),
              ("One crore equals 100 lakh / 10 lakh.", "100 lakh"),
              ("One million is the same as 10 lakh / 1 lakh.", "10 lakh"),
              ("The Indian system groups digits 3-2-2 / 3-3-3.", "3-2-2")],
        blanks=[("🔢", "One lakh is 1 followed by %s zeroes.", "5"),
                ("💯", "One crore is 100 times one %s.", "lakh"),
                ("🌐", "One million equals %s lakh.", "10"),
                ("📈", "The number of lakhs in one billion is %s.", "10,000")],
        ask=[("How many zeroes does one crore have?", "<b>7</b>."),
             ("How many lakhs make one million?", "<b>10 lakh</b>."),
             ("Which is larger, 500 lakhs or 5 million?", "<b>500 lakhs</b> (that is 50 million).")]),
    2: dict(  # Arithmetic Expressions
        teach="This chapter is about reading, comparing and evaluating arithmetic expressions. The "
              "child learns to split an expression into terms, to use brackets, to compare "
              "expressions by reasoning, and to use the distributive property.",
        points=[("🧮", "Every expression has a value; expressions are compared using <, > or =."),
                ("➕", "Terms are the parts added together; a subtraction becomes + the inverse."),
                ("➖", "A minus sign before a bracket flips the sign of each term inside."),
                ("✖️", "Distributive property: a × (b + c) = a × b + a × c.")],
        words=[("🧮", "expression"), ("🟰", "value"), ("➕", "term"), ("()", "bracket"),
               ("🔄", "commutative"), ("🔗", "associative"), ("✖️", "distributive"), ("🔍", "evaluate")],
        remember="When a bracket follows a minus sign, removing it changes the sign of every term inside.",
        pick=[("In 6 × 5 + 3 we do the multiplication / addition first.", "multiplication"),
              ("Swapping the order of terms keeps / changes the value.", "keeps"),
              ("2 × (43 + 24) equals 2×43 + 2×24 / 2×43 + 24.", "2×43 + 2×24"),
              ("Terms are separated by a + / × sign.", "+")],
        blanks=[("🧮", "30 + (5 × 4) = %s.", "50"),
                ("➖", "100 − (15 + 56) = %s.", "29"),
                ("✖️", "97 × 25 worked as (100 − 3) × 25 is %s.", "2,425"),
                ("➕", "4 × 5 + 3 × 5 = (4 + 3) × %s.", "5")],
        ask=[("What is the value of 30 + 5 × 4?", "<b>50</b> (multiply first)."),
             ("Write 97 × 25 the easy way.", "<b>100 × 25 − 3 × 25 = 2,425</b>."),
             ("Does swapping the order of terms change the value?", "<b>No</b>.")]),
    3: dict(  # A Peek Beyond the Point
        teach="This chapter extends the place value system beyond the units place to tenths, "
              "hundredths and thousandths, written using a decimal point. The child learns to read, "
              "compare, locate, add and subtract decimals, and to convert units of measurement.",
        points=[("📏", "One unit = 10 tenths, one tenth = 10 hundredths, one hundredth = 10 thousandths."),
                ("⚫", "A decimal point separates the whole-number part from the fractional part."),
                ("⚖️", "Compare decimals digit by digit, starting from the largest place value."),
                ("➕", "Line up the decimal points to add or subtract decimals.")],
        words=[("⚫", "decimal"), ("🔟", "tenth"), ("💯", "hundredth"), ("📏", "thousandth"),
               ("📊", "place value"), ("⚖️", "compare"), ("🔄", "convert"), ("➕", "add")],
        remember="Adding zeroes to the right of a decimal does not change its value: 0.2 = 0.20 = 0.200.",
        pick=[("0.2 and 0.20 are equal / different.", "equal"),
              ("7.05 is read as seven point zero five / seven point five.", "seven point zero five"),
              ("1 cm equals 10 mm / 100 mm.", "10 mm"),
              ("The larger of 1.009 and 1.090 is 1.090 / 1.009.", "1.090")],
        blanks=[("🔟", "234 tenths written as a decimal is %s.", "23.4"),
                ("📏", "70 mm equals %s cm.", "7"),
                ("⚫", "1/2 written as a decimal is %s.", "0.5"),
                ("💯", "100 one-hundredths make one %s.", "unit")],
        ask=[("How do you read 70.5?", "<b>Seventy point five</b>."),
             ("Which is greater, 1.23 or 1.32?", "<b>1.32</b>."),
             ("Write 3/4 as a decimal.", "<b>0.75</b>.")]),
    4: dict(  # Expressions using Letter-Numbers
        teach="This chapter introduces algebra: letters that stand for numbers. The child writes "
              "algebraic expressions and formulas, simplifies them by combining like terms, and uses "
              "them to describe and explain patterns.",
        points=[("🔤", "A letter-number stands for any number in a relationship or pattern."),
                ("✖️", "We write 5 × m simply as 5m - the number first, then the letter."),
                ("🧩", "Like terms (same letter) can be added; unlike terms cannot."),
                ("📐", "A formula captures a rule that holds for every value at once.")],
        words=[("🔤", "letter-number"), ("➗", "algebra"), ("🧮", "expression"), ("📐", "formula"),
               ("➕", "term"), ("🧩", "like terms"), ("✂️", "simplify"), ("🔁", "pattern")],
        remember="Only like terms can be added: 5c + 3c = 8c, but 8c + 11d stays as it is.",
        pick=[("5 × m is written as 5m / m5.", "5m"),
              ("5c + 3c + 10c simplifies to 18c / 18cd.", "18c"),
              ("Like terms have the same letter / different letters.", "the same letter"),
              ("The perimeter of a square of side q is 4q / q+4.", "4q")],
        blanks=[("🔤", "'3 more than a' is written as %s.", "a + 3"),
                ("📐", "The perimeter of a regular hexagon of side a is %s.", "6a"),
                ("🧩", "5c + 3c + 10c = %s.", "18c"),
                ("🔁", "The nth term of 4, 8, 12, 16, ... is %s.", "4n")],
        ask=[("Write '4 less than a number d'.", "<b>d − 4</b>."),
             ("Simplify 5c + 3c + 10c.", "<b>18c</b>."),
             ("What does the formula 2l + 2b give?", "The <b>perimeter of a rectangle</b>.")]),
    5: dict(  # Parallel and Intersecting Lines
        teach="This chapter studies lines on a plane. The child learns about intersecting lines and "
              "the angles they make, perpendicular and parallel lines, and the angle pairs formed "
              "when a transversal crosses a pair of lines.",
        points=[("✖️", "Two crossing lines make 4 angles; vertically opposite angles are equal."),
                ("📐", "A linear pair of adjacent angles adds up to 180°."),
                ("⟂", "Perpendicular lines meet so that each of the four angles is 90°."),
                ("🛤️", "Across parallel lines a transversal makes equal corresponding and alternate angles.")],
        words=[("✖️", "intersect"), ("🛤️", "parallel"), ("⟂", "perpendicular"), ("📏", "transversal"),
               ("🔄", "vertically opposite"), ("📐", "linear pair"), ("↗️", "corresponding"), ("↔️", "alternate")],
        remember="When a transversal crosses parallel lines, corresponding and alternate angles are equal.",
        pick=[("A linear pair of angles adds up to 180° / 90°.", "180°"),
              ("Vertically opposite angles are equal / unequal.", "equal"),
              ("Perpendicular lines meet at 90° / 60°.", "90°"),
              ("Corresponding angles are equal when the lines are parallel / perpendicular.", "parallel")],
        blanks=[("📐", "A linear pair adds up to %s degrees.", "180"),
                ("⟂", "Perpendicular lines meet at an angle of %s degrees.", "90"),
                ("↔️", "Interior angles on the same side of a transversal add to %s degrees.", "180"),
                ("✖️", "Two straight lines can cross at most at %s point.", "one")],
        ask=[("What is the sum of a linear pair of angles?", "<b>180°</b>."),
             ("Across parallel lines, what is true of corresponding angles?", "They are <b>equal</b>."),
             ("At what angle do perpendicular lines meet?", "<b>90°</b>.")]),
    6: dict(  # Number Play
        teach="This chapter plays with numbers to find patterns. The child learns about parity (odd "
              "and even), writes formulas for even and odd numbers, builds magic squares, meets the "
              "Virah&#257;nka-Fibonacci numbers, and solves cryptarithms.",
        points=[("🔢", "Even numbers pair up exactly; odd numbers always have one left over."),
                ("➗", "The nth even number is 2n and the nth odd number is 2n − 1."),
                ("🪄", "In a magic square every row, column and diagonal share the same sum."),
                ("🌻", "In the Virah&#257;nka sequence each number is the sum of the two before it.")],
        words=[("⚖️", "parity"), ("2️⃣", "even"), ("1️⃣", "odd"), ("🪄", "magic square"),
               ("🌻", "Virah&#257;nka"), ("🔁", "sequence"), ("🔤", "cryptarithm"), ("🧮", "pattern")],
        remember="Odd + odd = even, even + even = even, and even + odd = odd.",
        pick=[("The sum of two odd numbers is even / odd.", "even"),
              ("The nth odd number is 2n-1 / 2n.", "2n-1"),
              ("A 1-9 magic square has magic sum 15 / 18.", "15"),
              ("Each Virah&#257;nka number is the sum / product of the two before.", "sum")],
        blanks=[("➗", "The nth even number is %s.", "2n"),
                ("🪄", "A magic square using 1-9 has the number %s at its centre.", "5"),
                ("🌻", "The Virah&#257;nka number after 55 is %s.", "89"),
                ("1️⃣", "Odd + odd = %s.", "even")],
        ask=[("What is the 100th odd number?", "<b>199</b>."),
             ("What is the magic sum of a 1-9 magic square?", "<b>15</b>."),
             ("In how many ways can you climb 8 steps taking 1 or 2 at a time?", "<b>34</b>.")]),
    7: dict(  # A Tale of Three Intersecting Lines
        teach="This chapter is about triangles. The child constructs triangles with a compass, learns "
              "the triangle inequality and the angle conditions for a triangle to exist, proves the "
              "angle sum property, and meets exterior angles, altitudes and types of triangles.",
        points=[("📐", "A triangle exists only if each side is shorter than the sum of the other two."),
                ("➕", "Two angles can form a triangle only if their sum is less than 180°."),
                ("🔺", "The three angles of any triangle add up to 180°."),
                ("↗️", "An exterior angle equals the sum of the two opposite interior angles.")],
        words=[("🔺", "triangle"), ("📐", "equilateral"), ("🔻", "isosceles"), ("📏", "scalene"),
               ("⚖️", "inequality"), ("📍", "altitude"), ("↗️", "exterior angle"), ("🔼", "vertex")],
        remember="The three angles of any triangle always add up to 180°.",
        pick=[("Each side of a triangle must be less / greater than the sum of the other two.", "less"),
              ("The angles of a triangle add up to 180° / 360°.", "180°"),
              ("Sides 2, 4, 8 can / cannot form a triangle.", "cannot"),
              ("A triangle with two equal sides is isosceles / scalene.", "isosceles")],
        blanks=[("🔺", "The three angles of a triangle add up to %s degrees.", "180"),
                ("📐", "Sides 3, 4, 6 %s form a triangle.", "can"),
                ("📏", "A triangle with all three sides equal is called %s.", "equilateral"),
                ("↗️", "An exterior angle equals the sum of the two %s interior angles.", "opposite")],
        ask=[("Can 2, 4 and 8 be the sides of a triangle?", "<b>No</b> - 8 is not less than 2 + 4."),
             ("What do the three angles of a triangle add up to?", "<b>180°</b>."),
             ("If ∠B = ∠C and ∠A = 50°, find ∠B.", "<b>65°</b>.")]),
    8: dict(  # Working with Fractions
        teach="This chapter develops multiplication and division of fractions. The child learns "
              "Brahmagupta's rules, cancels common factors before multiplying, uses reciprocals to "
              "divide, and solves word problems with fractions.",
        points=[("✖️", "To multiply fractions: a/b × c/d = (a×c)/(b×d)."),
                ("➗", "To divide, multiply by the reciprocal: a/b ÷ c/d = a/b × d/c."),
                ("✂️", "Cancel common factors of the numerators and denominators before multiplying."),
                ("⚖️", "Multiplying by a number between 0 and 1 gives a smaller product.")],
        words=[("🍕", "fraction"), ("⬆️", "numerator"), ("⬇️", "denominator"), ("🔄", "reciprocal"),
               ("✖️", "multiply"), ("➗", "divide"), ("✂️", "cancel"), ("🍞", "mixed number")],
        remember="To divide by a fraction, multiply by its reciprocal (the flipped fraction).",
        pick=[("To multiply fractions, multiply tops and bottoms / add them.", "multiply tops and bottoms"),
              ("To divide by 2/3, multiply by 3/2 / 2/3.", "3/2"),
              ("The reciprocal of 3/5 is 5/3 / 3/5.", "5/3"),
              ("Multiplying by a number less than 1 makes a product smaller / larger.", "smaller")],
        blanks=[("✖️", "1/2 × 1/4 = %s.", "1/8"),
                ("🔄", "The reciprocal of 3/5 is %s.", "5/3"),
                ("➗", "6 ÷ 1/4 = %s.", "24"),
                ("✖️", "5/12 × 7/18 = %s.", "35/216")],
        ask=[("What is 2/3 × 4/5?", "<b>8/15</b>."),
             ("How do you divide by a fraction?", "<b>Multiply by its reciprocal</b>."),
             ("What is 6 ÷ 1/4?", "<b>24</b>.")]),
}

SUMMARY, QBANK = sheets("class7_maths_p1", DATA, "en")
