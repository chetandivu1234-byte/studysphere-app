"""Class 8 Maths "Ganita Prakash Part I" (English): notes for the Quick Summary
and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (hegp101-hegp107, Reprint 2026-27)
and their appended answer keys. The Quick Summary opens with a short "what this
chapter teaches" explanation, then the key points and words. The Question Bank
uses pick / blanks / ask (questions with answers).
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # A Square and a Cube
        teach="This chapter explores square numbers and cube numbers. The child learns to spot "
              "perfect squares and cubes, to find square roots and cube roots using prime "
              "factorisation and number patterns, and meets famous ideas like the locker puzzle "
              "and the Hardy-Ramanujan number 1729.",
        points=[("🔢", "A square number is n × n = n²; a cube number is n × n × n = n³."),
                ("🔍", "A number is a perfect square if its prime factors split into two equal groups, a cube if into three."),
                ("➕", "Every square is the sum of consecutive odd numbers starting from 1 (the nth odd number is 2n − 1)."),
                ("🔚", "Perfect squares can end only in 0, 1, 4, 5, 6 or 9.")],
        words=[("🟪", "square"), ("🧊", "cube"), ("√", "square root"), ("∛", "cube root"),
               ("🔢", "perfect square"), ("🧮", "prime factorisation"), ("1️⃣", "odd number"), ("🎯", "estimate")],
        remember="A number is a perfect square when its prime factors can be paired up completely.",
        pick=[("A square number has an odd / even number of factors.", "odd"),
              ("1089 is / is not a perfect square.", "is"),
              ("The cube root of 729 is 9 / 8.", "9"),
              ("Perfect squares can end in 7 / 6.", "6")],
        blanks=[("🔢", "The square of 21 is %s.", "441"),
                ("∛", "The cube root of 27000 is %s.", "30"),
                ("√", "The side of a square of area 441 m² is %s m.", "21"),
                ("🧊", "1729 = 1³ + 12³ = 9³ + %s.", "10³")],
        ask=[("Which lockers stay open in the puzzle?", "The <b>perfect squares</b>: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100."),
             ("Is 2048 a perfect square?", "<b>No</b> (it ends in 8, and its factors do not pair up)."),
             ("What is special about 1729?", "It is the smallest number that is a <b>sum of two cubes in two ways</b>.")]),
    2: dict(  # Power Play
        teach="This chapter is about exponents, or powers. The child learns to write repeated "
              "multiplication in exponential form, the laws of exponents, zero and negative powers, "
              "powers of 10, and scientific (standard) notation for very large and very small numbers.",
        points=[("📈", "nᵃ means n multiplied by itself a times; a is the exponent, n the base."),
                ("✖️", "Laws: nᵃ × nᵇ = nᵃ⁺ᵇ, (nᵃ)ᵇ = nᵃᵇ, nᵃ ÷ nᵇ = nᵃ⁻ᵇ."),
                ("0️⃣", "n⁰ = 1 and n⁻ᵃ = 1/nᵃ (for n ≠ 0), so the laws keep working."),
                ("🌐", "In standard form a number is written as x × 10ʸ with 1 ≤ x < 10.")],
        words=[("📈", "exponent"), ("🔟", "base"), ("✖️", "power"), ("🌐", "scientific notation"),
               ("➗", "negative power"), ("0️⃣", "zero power"), ("🔢", "standard form"), ("🧮", "prime factor")],
        remember="To multiply powers of the same base, add the exponents: nᵃ × nᵇ = nᵃ⁺ᵇ.",
        pick=[("n⁰ equals 1 / 0.", "1"),
              ("2⁻³ equals 1/8 / −8.", "1/8"),
              ("To multiply nᵃ × nᵇ we add / multiply the exponents.", "add"),
              ("In standard form x is between 1 and 10 / 0 and 1.", "1 and 10")],
        blanks=[("📈", "5⁴ = %s.", "625"),
                ("✖️", "648 as powers of primes is 2³ × %s.", "3⁴"),
                ("🌐", "34,30,000 in standard form is 3.43 × 10 to the power %s.", "6"),
                ("0️⃣", "For any n ≠ 0, n⁰ = %s.", "1")],
        ask=[("What does 2¹⁰ equal?", "<b>1024</b>."),
             ("Write 59,853 in standard form.", "<b>5.9853 × 10⁴</b>."),
             ("What is n⁻ᵃ equal to?", "<b>1/nᵃ</b> (for n ≠ 0).")]),
    3: dict(  # A Story of Numbers
        teach="This chapter tells the story of how people wrote numbers through history. The child "
              "meets tally marks, Roman numerals, the idea of a base, place value systems, and finally "
              "the Hindu (Indian) number system with its ten digits and the number zero.",
        points=[("🪵", "Early counting used one-to-one mapping with sticks, tallies or names."),
                ("🏛️", "Roman numerals (I, V, X, L, C, D, M) use landmark numbers but are hard to compute with."),
                ("🔢", "In a base-n system the landmark numbers are the powers of n (1, n, n², ...)."),
                ("0️⃣", "A place value system uses a symbol's position, and the digit 0, to write any number.")],
        words=[("🔢", "numeral"), ("🏛️", "Roman"), ("📍", "landmark number"), ("🔟", "base"),
               ("📊", "place value"), ("0️⃣", "zero"), ("🇮🇳", "Hindu numerals"), ("🧮", "decimal")],
        remember="The Hindu number system is a base-10 place value system using ten digits, 0 to 9.",
        pick=[("The Roman numeral for 1000 is M / D.", "M"),
              ("A base-10 system is also called decimal / binary.", "decimal"),
              ("The Mesopotamian system used base 60 / 20.", "60"),
              ("The digit 0 was treated as a real number first in India / Rome.", "India")],
        blanks=[("🏛️", "In Roman numerals, 715 is written as %s.", "DCCXV"),
                ("🔢", "The landmark numbers of a base-5 system are 1, 5, 25, %s, ...", "125"),
                ("📍", "The Mayan system used a dot for 1 and a bar for %s.", "5"),
                ("🔟", "The Hindu number system has a base of %s.", "10")],
        ask=[("Write 2999 in Roman numerals.", "<b>MMCMXCIX</b>."),
             ("What are the landmark numbers of a base-n system?", "The <b>powers of n</b>: 1, n, n², n³, ..."),
             ("Why is zero so important?", "It is a <b>placeholder and a number</b>, letting us write every number unambiguously.")]),
    4: dict(  # Quadrilaterals
        teach="This chapter studies four-sided figures. The child learns the definitions and "
              "properties of rectangles, squares, parallelograms, rhombuses, kites and trapeziums, "
              "deduces them using congruence, and uses the fact that the angles of a quadrilateral "
              "add up to 360°.",
        points=[("📐", "The angles of any quadrilateral add up to 360°."),
                ("⬜", "A rectangle has all angles 90° and equal diagonals that bisect each other."),
                ("🔷", "A parallelogram has opposite sides parallel and equal, and opposite angles equal."),
                ("💠", "A rhombus has all sides equal; its diagonals bisect each other at 90°.")],
        words=[("⬜", "rectangle"), ("🟥", "square"), ("🔷", "parallelogram"), ("💠", "rhombus"),
               ("🪁", "kite"), ("🔶", "trapezium"), ("📏", "diagonal"), ("📐", "angle")],
        remember="The four angles of any quadrilateral always add up to 360°.",
        pick=[("The angles of a quadrilateral add up to 360° / 180°.", "360°"),
              ("Diagonals of a rectangle are equal / unequal.", "equal"),
              ("Diagonals of a rhombus meet at 90° / 60°.", "90°"),
              ("A trapezium has at least one / no pair of parallel sides.", "at least one")],
        blanks=[("📐", "The angles of any quadrilateral add up to %s degrees.", "360"),
                ("💠", "The diagonals of a rhombus meet at an angle of %s degrees.", "90"),
                ("⬜", "A rectangle is a quadrilateral in which all angles are %s degrees.", "90"),
                ("🪁", "A kite has two adjacent pairs of %s sides.", "equal")],
        ask=[("What do the angles of a quadrilateral add up to?", "<b>360°</b>."),
             ("What are the diagonals of a square like?", "<b>Equal</b>, and they bisect each other at <b>90°</b>."),
             ("Is every rectangle a square?", "<b>No</b>, but every square is a rectangle.")]),
    5: dict(  # Number Play
        teach="This chapter plays with numbers using parity and divisibility. The child learns to "
              "reason with even and odd, to use quick divisibility tests for 3, 9 and 11, to find "
              "digital roots, and to solve cryptarithms where letters stand for digits.",
        points=[("⚖️", "If a divides M and a divides N, then a divides M + N and M − N."),
                ("9️⃣", "A number is divisible by 9 (or 3) when the sum of its digits is."),
                ("🔁", "The digital root equals the remainder left on dividing by 9."),
                ("🔤", "In a cryptarithm each letter is one digit and a leading digit is never 0.")],
        words=[("⚖️", "parity"), ("➗", "divisible"), ("🔢", "multiple"), ("🧮", "factor"),
               ("9️⃣", "digit sum"), ("🔁", "digital root"), ("🔤", "cryptarithm"), ("1️⃣1️⃣", "divisibility by 11")],
        remember="A number is divisible by 9 exactly when the sum of its digits is divisible by 9.",
        pick=[("A number is divisible by 9 if its digit sum is / its last digit is divisible by 9.", "its digit sum is"),
              ("The digital root of a multiple of 9 is 9 / 1.", "9"),
              ("Divisibility by 11 uses the alternating sum / product of digits.", "alternating sum"),
              ("405 is / is not divisible by 9.", "is")],
        blanks=[("9️⃣", "The smallest multiple of 9 with no odd digits is %s.", "288"),
                ("🔁", "The digital root of 489710 is %s.", "2"),
                ("➗", "Numbers with remainder 2 by both 3 and 4 have the form %s.", "12n + 2"),
                ("🔢", "The multiple of 9 closest to 6000 is %s.", "6003")],
        ask=[("Is 93547 divisible by 9?", "<b>No</b> (its digit sum, 28, is not)."),
             ("Solve ON + ON + ON = PO.", "<b>N = 1, O = 3, P = 9</b>."),
             ("Smallest number leaving remainders 2, 3, 4 by 3, 4, 5?", "<b>59</b> (one less than the LCM, 60).")]),
    6: dict(  # We Distribute, Yet Things Multiply
        teach="This chapter uses the distributive property to expand products and to discover "
              "algebraic identities. The child learns to multiply expressions term by term, quick ways "
              "to multiply by 11 and 101, and the identities for (a + b)², (a − b)² and (a + b)(a − b).",
        points=[("✖️", "Distributive property: a(b + c) = ab + ac, and (a + b)(c + d) = ac + ad + bc + bd."),
                ("🟦", "(a + b)² = a² + 2ab + b²."),
                ("🟥", "(a − b)² = a² − 2ab + b²."),
                ("➖", "(a + b)(a − b) = a² − b².")],
        words=[("✖️", "distributive"), ("🧮", "expand"), ("🟰", "identity"), ("🔲", "square of a sum"),
               ("➖", "difference of squares"), ("➕", "term"), ("🔤", "like terms"), ("📐", "area model")],
        remember="(a + b)(a − b) = a² − b² — a difference of squares is a product of the sum and the difference.",
        pick=[("a(b + c) equals ab + ac / ab + c.", "ab + ac"),
              ("(a + b)² equals a² + 2ab + b² / a² + b².", "a² + 2ab + b²"),
              ("(a + b)(a − b) equals a² − b² / a² + b².", "a² − b²"),
              ("(a − b)² and (b − a)² are equal / different.", "equal")],
        blanks=[("🟦", "(a + b)² = a² + %s + b².", "2ab"),
                ("➖", "(a + b)(a − b) = a² − %s.", "b²"),
                ("✖️", "45 × 55 = 50² − 5² = %s.", "2475"),
                ("🟥", "65² worked as (60 + 5)² is %s.", "4225")],
        ask=[("Expand (a + b)².", "<b>a² + 2ab + b²</b>."),
             ("Use an identity for 397 × 403.", "<b>(400 − 3)(400 + 3) = 159991</b>."),
             ("Which is larger, 16 × 24 or 14 × 26?", "<b>16 × 24</b> (closer numbers give a bigger product).")]),
    7: dict(  # Proportional Reasoning-1
        teach="This chapter is about ratios and proportion. The child learns to write and simplify "
              "ratios, to tell when two ratios are proportional, to solve Rule of Three problems by "
              "cross multiplication, to share a quantity in a given ratio, and to use unit conversions.",
        points=[("⚖️", "A ratio a : b compares two quantities; reduce it by the HCF to its simplest form."),
                ("🟰", "Two ratios are proportional, a : b :: c : d, exactly when ad = bc (cross multiplication)."),
                ("📏", "Rule of Three: knowing three terms of a proportion, cross-multiply to find the fourth."),
                ("🤝", "To share x in the ratio m : n, the parts are m × x/(m+n) and n × x/(m+n).")],
        words=[("⚖️", "ratio"), ("🟰", "proportion"), ("➗", "simplest form"), ("🔢", "terms"),
               ("📏", "Rule of Three"), ("✖️", "cross multiply"), ("🤝", "share"), ("🔄", "unit conversion")],
        remember="Two ratios a : b and c : d are proportional exactly when ad = bc.",
        pick=[("The ratio 60 : 40 in simplest form is 3 : 2 / 2 : 3.", "3 : 2"),
              ("a : b :: c : d means ad = bc / a + d = b + c.", "ad = bc"),
              ("4 : 7 :: 12 : 21 is a true / false proportion.", "true"),
              ("To share in the ratio 3 : 1, you make 4 / 3 equal groups.", "4")],
        blanks=[("⚖️", "60 : 40 in simplest form is 3 : %s.", "2"),
                ("📏", "6 : 10 :: 18 : %s.", "30"),
                ("🤝", "₹4,500 shared in the ratio 2 : 3 gives ₹1,800 and ₹%s.", "2,700"),
                ("🔄", "A tap filling 500 mL in 15 s fills a 10-litre bucket in %s seconds.", "300")],
        ask=[("Is 4 : 7 :: 12 : 21 a true proportion?", "<b>Yes</b> (4 × 21 = 7 × 12 = 84)."),
             ("Share ₹4,000 profit in the ratio 3 : 1.", "<b>₹3,000 and ₹1,000</b>."),
             ("A car does 90 km in 150 min; how far in 4 hours?", "<b>144 km</b>.")]),
}

SUMMARY, QBANK = sheets("class8_maths_p1", DATA, "en")
