"""Class 8 Maths "Ganita Prakash Part II" (English): notes for the Quick Summary
and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hegp201-hegp207, Reprint 2026-27).
These Part II chapters carry no appended answer key, so every number was worked
out from the exercise pages and verified. The Quick Summary opens with a short
"what this chapter teaches" explanation, then the key points and words. The
Question Bank uses pick / blanks / ask (questions with answers).
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Fractions in Disguise
        teach="This chapter is all about percentages. The child learns that a percentage is just a "
              "fraction out of 100, how to switch between fractions, decimals and percentages, how to "
              "find a percentage of a quantity, and how to use percentages for profit and loss, "
              "discounts, taxes, compound growth and depreciation.",
        points=[("💯", "A percentage is a fraction with denominator 100: x% = x/100."),
                ("🧮", "y% of a value is (y/100) × that value."),
                ("📈", "Percentage change = (change ÷ original amount) × 100."),
                ("🏦", "With compounding the amount after t years is p × (1 + r)ᵗ; without it, p(1 + rt).")],
        words=[("💯", "per cent"), ("🧮", "fraction"), ("🔢", "decimal"), ("📈", "increase"),
               ("📉", "decrease"), ("💰", "profit and loss"), ("🏷️", "discount"), ("🏦", "compounding")],
        remember="To turn a fraction into a percentage, just multiply it by 100.",
        pick=[("3/4 as a percentage is 75% / 34%.", "75%"),
              ("A 25% discount on ₹300 leaves ₹225 / ₹275.", "₹225"),
              ("120% of a value is more / less than the whole value.", "more"),
              ("Compounding grows money faster / slower than simple interest.", "faster")],
        blanks=[("💯", "The fraction 2/5 as a percentage is %s.", "40%"),
                ("🧮", "25%% of 120 is %s.", "30"),
                ("📈", "A price rising from ₹30 to ₹42 is a %s increase.", "40%"),
                ("🏦", "₹6000 at 10%% for 3 years, compounded, becomes ₹%s.", "7986")],
        ask=[("What does 40% of a journey being 92 km make the total distance?", "<b>230 km</b> (so 138 km is left)."),
             ("A shirt's cost price is ₹75 and it sells for ₹110 - the profit margin?", "<b>46.67%</b> on the cost."),
             ("Which is cheaper on a ₹200 cake: 30% + 20% off or 50% off?", "The <b>50% off</b> (₹100 vs ₹112).")]),
    2: dict(  # The Baudhayana-Pythagoras Theorem
        teach="This chapter builds up the Baudhayana-Pythagoras Theorem. The child doubles and halves "
              "squares, meets the number √2, learns that for a right triangle a² + b² = c², and explores "
              "whole-number (Baudhayana) triples such as (3, 4, 5).",
        points=[("📐", "For a right triangle with legs a, b and hypotenuse c: a² + b² = c²."),
                ("🟦", "The square on a square's diagonal has double the area of the square."),
                ("➗", "√2 lies between 1.414 and 1.415 and cannot be written as a fraction."),
                ("🔢", "A triple (a, b, c) with a² + b² = c² is a Baudhayana (Pythagorean) triple.")],
        words=[("📐", "right triangle"), ("📏", "hypotenuse"), ("🟦", "square"), ("➗", "√2"),
               ("🔢", "Baudhayana triple"), ("🧮", "primitive triple"), ("🔁", "scaled triple"), ("♾️", "infinite")],
        remember="In any right-angled triangle, a² + b² = c², where c is the hypotenuse.",
        pick=[("For legs 3 and 4 the hypotenuse is 5 / 7.", "5"),
              ("√2 can / cannot be written as a fraction.", "cannot"),
              ("(6, 8, 10) is a primitive / scaled triple.", "scaled"),
              ("The hypotenuse is the longest / shortest side of a right triangle.", "longest")],
        blanks=[("📐", "If the shorter sides are 5 and 12, the hypotenuse is %s.", "13"),
                ("📏", "A short side 8 and hypotenuse 17 give a third side of %s.", "15"),
                ("🟦", "An isosceles right triangle obeys c² = %s.", "2a²"),
                ("🔢", "The side of a rhombus with diagonals 24 and 70 is %s.", "37")],
        ask=[("Why can √2 not be a fraction m/n?", "Then 2n² = m², but the prime 2 would appear an <b>odd</b> number of times on one side and an even number on the other."),
             ("Is (3k, 4k, 5k) always a Baudhayana triple?", "<b>Yes</b> - for every whole number k."),
             ("How deep is the lake in Bhaskara's lotus problem?", "<b>4 units</b>.")]),
    3: dict(  # Proportional Reasoning-2
        teach="This chapter extends ratios and proportion. The child works with ratios of many terms, "
              "reads map scales, divides a whole in a given ratio, draws pie charts, and meets inverse "
              "proportion, where one quantity goes down as the other goes up.",
        points=[("⚖️", "Ratios a : b : c : … can have many terms, all scaled by the same factor."),
                ("🤝", "To divide x in the ratio a : b : c, each part is x × a/(a+b+c), and so on."),
                ("🥧", "In a pie chart each slice's angle is its share of the full 360°."),
                ("🔄", "Two quantities are inversely proportional when x × y stays constant.")],
        words=[("⚖️", "ratio"), ("🟰", "proportion"), ("🗺️", "map scale"), ("🤝", "share"),
               ("🥧", "pie chart"), ("🔄", "inverse proportion"), ("📏", "rule of three"), ("🔢", "terms")],
        remember="If x and y are inversely proportional, then x × y is a constant.",
        pick=[("A map RF 1 : 60,00,000 means 1 cm is 60 km / 6 km.", "60 km"),
              ("Angles of a triangle in the ratio 1 : 3 : 5 add to 180° / 360°.", "180°"),
              ("More workers means fewer / more days for a fixed job.", "fewer"),
              ("A pie chart's full circle is 360° / 180°.", "360°")],
        blanks=[("🤝", "110 units of concrete in the ratio 1 : 1.5 : 3 gives %s units of cement.", "20"),
                ("🥧", "Grade data 6 : 5 : 4 : 3 : 2 gives Grade A an angle of %s degrees.", "108"),
                ("🔄", "If 20 workers take 4 days, then 10 workers take %s days.", "8"),
                ("📏", "A car doing a trip in 2 h at 60 km/h takes %s h at 80 km/h.", "1.5")],
        ask=[("Share 50 mL of purple paint in the ratio red : blue : white = 2 : 3 : 5.", "<b>10 mL, 15 mL and 25 mL</b>."),
             ("288 Odiya books in the ratio 3 : 2 : 1 - how many Hindi and English?", "<b>192 Hindi and 96 English</b>."),
             ("If 42 machines finish the toys in 63 days, how many for 54 days?", "<b>49 machines</b>.")]),
    4: dict(  # Exploring Some Geometric Themes
        teach="This chapter explores two geometric themes: fractals and solids. The child meets "
              "self-similar fractals like the Sierpinski Carpet and Koch Snowflake, counts faces, edges "
              "and vertices, folds nets into solids, and draws solids using front, top and side views "
              "and isometric projection.",
        points=[("◻️", "A fractal is self-similar - built from smaller copies of itself."),
                ("📦", "A cube has 6 faces, 12 edges and 8 vertices; a net folds up into a solid."),
                ("🔺", "An n-sided prism has n+2 faces, 3n edges, 2n vertices; a pyramid has n+1, 2n, n+1."),
                ("📐", "A solid is drawn using its front view, top view and side view.")],
        words=[("◻️", "fractal"), ("🔁", "self-similar"), ("📦", "net"), ("🧊", "solid"),
               ("🔺", "prism"), ("🔻", "pyramid"), ("📐", "projection"), ("⬡", "isometric")],
        remember="A cube has 6 faces, 12 edges and 8 vertices, and 11 different nets.",
        pick=[("A fractal repeats its pattern at larger / smaller scales.", "smaller"),
              ("A cube has 11 / 6 different nets.", "11"),
              ("The isometric projection of a cube looks like a hexagon / square.", "hexagon"),
              ("A regular tetrahedron has 2 / 11 nets.", "2")],
        blanks=[("◻️", "The Sierpinski Carpet keeps 8ⁿ squares and has %s holes growing each step.", "more"),
                ("📦", "A cube has %s edges.", "12"),
                ("🔺", "A 10-sided prism has %s faces.", "12"),
                ("📐", "A cuboid can be viewed from the front, top and %s.", "side")],
        ask=[("What is the shortest ant-to-laddu path when the net shows 24 and 32?", "<b>40 cm</b> (24² + 32² = 40²)."),
             ("How many nets does a dodecahedron have?", "<b>43,380</b>."),
             ("What shape is the net of a cylinder?", "A <b>rectangle</b> (height × circumference) with two circles.")]),
    5: dict(  # Tales by Dots and Lines
        teach="This chapter is about data handling. The child sees the mean as a balancing point, learns "
              "how the mean and median change when values are added, removed or shifted, finds unknown "
              "values from an average, and reads line graphs, infographics and activity strips.",
        points=[("⚖️", "At the mean, the total distance to the values on each side is equal."),
                ("➕", "Adding a fixed number to every value shifts the mean by that number."),
                ("📊", "The median is the middle value of the sorted data."),
                ("📉", "Line graphs are best for showing how a quantity changes over time.")],
        words=[("⚖️", "mean"), ("📊", "median"), ("➕", "sum"), ("🔢", "frequency"),
               ("📉", "line graph"), ("🎯", "outlier"), ("🧮", "average"), ("📈", "trend")],
        remember="The mean is the balance point where distances on both sides add up equally.",
        pick=[("Adding a value above the mean makes the mean rise / fall.", "rise"),
              ("Doubling every value doubles / halves the mean.", "doubles"),
              ("The median is the middle / largest value of sorted data.", "middle"),
              ("A line graph is best for change over time / one moment.", "change over time")],
        blanks=[("⚖️", "The mean of the first 50 odd numbers is %s.", "50"),
                ("➕", "The sum of 15 values whose mean is 134 is %s.", "2010"),
                ("📊", "The median of the 16-value list 8, 10, … , 92 is %s.", "41"),
                ("🧮", "If shoes add 1 cm and the measured average is 150.2, the true average is %s cm.", "149.2")],
        ask=[("The wrestlers average 39.2 kg over 10 players - what is the smudged weight?", "<b>43 kg</b>."),
             ("Mean of 8, 13, 10, 4, 5, 20, y, 10 is 10.375 - find y.", "<b>13</b>."),
             ("For the dart data, what are the mean and median?", "About <b>7.6 and 8</b>.")]),
    6: dict(  # Algebra Play
        teach="This chapter has fun with algebra. The child uses letters to explain 'Think of a Number' "
              "and date tricks, fills number pyramids and calendar grids, finds the largest product from "
              "given digits, decodes divisibility tricks, and solves word problems with one equation.",
        points=[("🧠", "Using a letter for the unknown shows why a number trick always works."),
                ("🔺", "In a number pyramid, each box is the sum of the two directly below it."),
                ("✖️", "For the largest product, use the biggest digit as the multiplier."),
                ("🔢", "A 2-digit number minus its reverse is 9(b − a), a multiple of 9.")],
        words=[("🧠", "number trick"), ("🔺", "number pyramid"), ("🔲", "grid"), ("✖️", "product"),
               ("🔢", "divisibility"), ("🔤", "letter-number"), ("🟰", "equation"), ("💡", "puzzle")],
        remember="Replacing the unknown with a letter turns a mystery trick into plain algebra.",
        pick=[("Double, add 4, halve, subtract the start always gives 2 / 4.", "2"),
              ("The top of a 3-row pyramid a, b, c is a + 2b + c / a + b + c.", "a + 2b + c"),
              ("A 2-digit number plus its reverse is a multiple of 11 / 9.", "11"),
              ("For the largest product, the biggest digit is the multiplier / a units digit.", "multiplier")],
        blanks=[("🔺", "The top of a 4-row pyramid a, b, c, d is a + 3b + 3c + %s.", "d"),
                ("✖️", "The largest product from the digits 3, 5 and 9 is %s.", "477"),
                ("🔲", "A 2 by 2 calendar grid with top-left a has sum %s.", "4a + 16"),
                ("🔢", "abcabc equals abc × %s.", "1001")],
        ask=[("A farm has 55 heads and 150 legs of horses and hens - how many of each?", "<b>20 horses and 35 hens</b>."),
             ("A mother is 5 times her daughter's age; in 6 years 3 times. Daughter now?", "<b>6 years</b>."),
             ("How many coins did Karim start with in the genie trick?", "<b>7 coins</b>.")]),
    7: dict(  # Area
        teach="This chapter is about area. The child measures area by counting unit squares, learns why "
              "perimeter is not a measure of area, and derives the area formulas for triangles, "
              "parallelograms, rhombuses and trapeziums, often by dissecting a shape into a rectangle.",
        points=[("▭", "Area of a rectangle = length × width; of a triangle = ½ × base × height."),
                ("🔷", "Area of a parallelogram = base × height (the perpendicular height)."),
                ("💠", "Area of a rhombus = ½ × product of its diagonals."),
                ("🔶", "Area of a trapezium = ½ × height × sum of the parallel sides.")],
        words=[("▭", "rectangle"), ("🔺", "triangle"), ("🔷", "parallelogram"), ("💠", "rhombus"),
               ("🔶", "trapezium"), ("📏", "base"), ("📐", "height"), ("✂️", "dissection")],
        remember="Area of a triangle = ½ × base × height, and any polygon splits into triangles.",
        pick=[("A triangle's area is ½ × base × height / base × height.", "½ × base × height"),
              ("A parallelogram's area uses its height / slant side.", "height"),
              ("A rhombus's area is ½ × product of diagonals / sum of diagonals.", "½ × product of diagonals"),
              ("Perimeter can / cannot be used to measure area.", "cannot")],
        blanks=[("▭", "A 7 cm by 4 cm rectangle has area %s sq. cm.", "28"),
                ("💠", "A rhombus with diagonals 20 cm and 15 cm has area %s sq. cm.", "150"),
                ("🔶", "A trapezium with parallel sides 24 m and 36 m and height 14 m has area %s sq. m.", "420"),
                ("🔷", "A parallelogram of base 7 and height 4 has area %s sq. cm.", "28")],
        ask=[("Find the area of a quadrilateral with AC = 22 and perpendiculars BM = DN = 3.", "<b>66 sq. cm</b>."),
             ("A regular hexagon splits into a trapezium, triangle and rhombus - the area ratio?", "<b>3 : 1 : 2</b>."),
             ("What is the area of an A4 sheet (21 cm by 29.7 cm)?", "<b>623.7 sq. cm</b>.")]),
}

SUMMARY, QBANK = sheets("class8_maths_p2", DATA, "en")
