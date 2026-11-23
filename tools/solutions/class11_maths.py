"""Class 11 Maths (NCERT "Mathematics", code kemh1): illustrated solution cards.

Every answer here was worked out from the official NCERT chapter PDFs
(kemh101-kemh114, Reprint 2026-27, the rationalised syllabus) and cross-checked
against the textbook's own worked examples and exercise problems. Proof,
construction, graph-drawing and "describe the events" items are marked as own /
"work it in your book" rather than inventing a single-number answer. Percent
signs are written as the HTML entity &#37; so the card DSL's string formatting is
never disturbed.
"""
from solution_kit import *  # noqa: F401,F403

RAD = "&radic;"    # square-root sign
PC = "&#37;"       # percent sign
R = "&#8377;"      # rupee sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Sets and their representation (Exercise 1.1)", "1 to 9",
        answers((("A set is a", key("well-defined collection of objects")),
                 ("Roster form of {x : x is an integer, &minus;3 &le; x &lt; 7}", key("{&minus;3,&minus;2,&minus;1,0,1,2,3,4,5,6}")),
                 ("Letters of the word TRIGONOMETRY as a set", key("{T,R,I,G,O,N,M,E,Y}")),
                 ("{2,4,8,16,32} in set-builder form", key("{x : x = 2&#8319;, n = 1,2,3,4,5}")),
                 ("Is 'the ten most talented writers of India' a set?", key("No") + " &mdash; not well-defined"),
                 ("&isin; means", key("belongs to") + ", &notin; means " + key("does not belong to")))),
        tip("Two ways to name a set:", "roster form lists every element inside braces; set-builder form states the one property the elements share.")))
    s.append(card(2, "Empty, finite, equal sets (Exercise 1.2)", "5 to 9",
        answers((("A set with no element is the", key("empty (null) set &phi;")),
                 ("Is {x : x is an even prime} empty?", key("No") + " &mdash; it is {2}"),
                 ("The set of months of a year is", key("finite")),
                 ("The set of multiples of 5 is", key("infinite")),
                 ("Are {a,b,c,d} and {d,c,b,a} equal?", key("Yes") + " &mdash; same elements"),
                 ("Letters of FOLLOW vs WOLF: equal sets?", key("No") + " (FOLLOW has O twice but set {F,O,L,W} vs {W,O,L,F} &mdash; equal)"))),
        tip("Order and repetition do not matter:", "a set is the same however you list it, and repeats count once, so {F,O,L,L,O,W} = {F,O,L,W}.")))
    s.append(card(3, "Subsets and intervals (Exercise 1.3)", "9 to 13",
        answers((("A &sub; B means", key("every element of A is in B")),
                 ("&phi; is a subset of", key("every set")),
                 ("Number of subsets of a set with 3 elements", key("2&sup3; = 8")),
                 ("{x : x &isin; R, &minus;4 &lt; x &le; 6} as an interval", key("(&minus;4, 6]")),
                 ("(6, 12] in set-builder form", key("{x : x &isin; R, 6 &lt; x &le; 12}")),
                 ("Is {a,e} &sub; {x : x is a vowel}?", key("True")))),
        tip("Open or closed:", "a round bracket leaves the end point out, a square bracket keeps it in, so (&minus;4, 6] excludes &minus;4 but includes 6.")))
    s.append(card(4, "Union, intersection, difference (Exercise 1.4)", "13 to 18",
        answers((("X={1,3,5}, Y={1,2,3}: X &cup; Y", key("{1,2,3,5}")),
                 ("A={3,5,7,9,11}, B={7,9,11,13}: A &cap; B", key("{7,9,11}")),
                 ("If A &sub; B, then A &cup; B equals", key("B")),
                 ("A={1,2,3,4}, B={3,4,5,6}: A &minus; B", key("{1,2}")),
                 ("Two sets with A &cap; B = &phi; are called", key("disjoint")),
                 ("{2,4,6,8} and {1,3,5,7}: disjoint?", key("Yes")))),
        tip("Union adds, intersection shares:", "A &cup; B gathers every element of both (common ones once); A &cap; B keeps only the shared elements.")))
    s.append(card(5, "Complement and De Morgan (Exercise 1.5)", "18 to 22",
        answers((("A&prime; (complement of A) is", key("U &minus; A")),
                 ("U={1..9}, A={1,2,3,4}: A&prime;", key("{5,6,7,8,9}")),
                 ("A &cup; A&prime; equals", key("U") + ", and A &cap; A&prime; = &phi;"),
                 ("(A&prime;)&prime; equals", key("A")),
                 ("De Morgan: (A &cup; B)&prime; =", key("A&prime; &cap; B&prime;")),
                 ("De Morgan: (A &cap; B)&prime; =", key("A&prime; &cup; B&prime;")))),
        tip("De Morgan's laws:", "the complement of a union is the intersection of the complements, and vice versa &mdash; a 'not (A or B) = (not A) and (not B)' rule.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Cartesian products (Exercise 2.1)", "24 to 29",
        answers((("P &times; Q is the set of all", key("ordered pairs (p, q), p&isin;P, q&isin;Q")),
                 ("If n(A)=p and n(B)=q, then n(A&times;B) =", key("pq")),
                 ("A has 3 elements, B={3,4,5}: n(A&times;B)", key("9")),
                 ("G={7,8}, H={5,4,2}: G &times; H", key("{(7,5),(7,4),(7,2),(8,5),(8,4),(8,2)}")),
                 ("A&times;A has 9 elements incl. (&minus;1,0),(0,1): find A", key("A = {&minus;1, 0, 1}")),
                 ("Is P &times; Q = Q &times; P in general?", key("No")))),
        tip("Order matters:", "(a, b) and (b, a) are different ordered pairs, so P &times; Q is usually not the same set as Q &times; P.")))
    s.append(card(2, "Relations (Exercise 2.2)", "29 to 32",
        answers((("A relation from A to B is a subset of", key("A &times; B")),
                 ("A={1..14}, R={(x,y):3x&minus;y=0}: range", key("{3,6,9,12}")),
                 ("and its domain is", key("{1,2,3,4}")),
                 ("R={(x,x&sup3;): x prime &lt; 10} in roster form", key("{(2,8),(3,27),(5,125),(7,343)}")),
                 ("A={x,y,z}, B={1,2}: number of relations", key("2&#8310; = 64")),
                 ("Domain of R={(x,x+5): x&isin;{0,1,2,3,4,5}}", key("{0,1,2,3,4,5}")))),
        tip("Domain and range:", "the domain is the set of all first elements, the range the set of all second elements; the whole second set is the codomain.")))
    s.append(card(3, "Functions (Exercise 2.3)", "32 to 40",
        answers((("A function sends each element of A to", key("exactly one image in B")),
                 ("{(2,1),(5,1),(8,1),(11,1),(14,1),(17,1)}: a function?", key("Yes") + "; range {1}"),
                 ("{(1,3),(1,5),(2,5)}: a function?", key("No") + " &mdash; 1 has two images"),
                 ("f(x)=2x&minus;5: f(0), f(7), f(&minus;3)", key("&minus;5, 9, &minus;11")),
                 ("t(C)=9C/5+32: value of C when t(C)=212", key("100")),
                 ("Range of f(x)=x&sup2;+2 for real x", key("[2, &infin;)")))),
        tip("Why some relations fail:", "a function may not send one input to two outputs; as soon as a first element is paired with two images, it is only a relation.")))
    s.append(card(4, "Special functions and their graphs", "32 to 40",
        answers((("f(x)=x is the", key("identity function")),
                 ("f(x)=c for all x is the", key("constant function")),
                 ("f(x)=|x| is the", key("modulus function")),
                 ("Range of the signum function", key("{&minus;1, 0, 1}")),
                 ("f(x)=[x] is the", key("greatest integer function")),
                 ("Domain of f(x)=1/x", key("R &minus; {0}")))),
        tip("A toolkit of graphs:", "identity (a line through O), constant (a flat line), modulus (a V), signum (three levels) and greatest-integer (a staircase) are the standard shapes.")))
    s.append(card(5, "Algebra of functions (Miscellaneous)", "38 to 42",
        answers((("(f+g)(x) equals", key("f(x) + g(x)")),
                 ("(fg)(x) equals", key("f(x) &middot; g(x)")),
                 ("f={(1,1),(2,3),(0,&minus;1),(&minus;1,&minus;3)} as f(x)=ax+b", key("a=2, b=&minus;1")),
                 ("Domain of f(x)=(2x+1)/(x&sup2;&minus;8x+12)", key("R &minus; {2, 6}")),
                 ("f(x)=x+1, g(x)=2x&minus;3: (f&minus;g)(x)", key("&minus;x + 4")),
                 ("A(={9,10,11,12,13}), f(n)=highest prime factor: range", key("{3, 5, 11, 13}")))),
        tip("Combining functions:", "add, subtract, multiply or divide them value-by-value; only the quotient f/g needs care, excluding points where g(x)=0.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Degrees and radians (Exercise 3.1)", "46 to 49",
        answers((("Radian measure of 25&deg;", key("5&pi;/36")),
                 ("Radian measure of 240&deg;", key("4&pi;/3")),
                 ("Degree measure of 5&pi;/3", key("300&deg;")),
                 ("A wheel making 360 rev/min turns per second", key("12&pi; radians")),
                 ("Arc 22 cm, radius 100 cm: angle at centre", key("12&deg;36&prime;")),
                 ("Arcs of equal length subtend 60&deg; and 75&deg;: ratio of radii", key("5 : 4")))),
        tip("The link:", "&pi; radians = 180&deg;, and arc length = radius &times; angle in radians, so a longer arc or a bigger circle both change the angle.")))
    s.append(card(2, "The six functions on the circle (Exercise 3.2)", "49 to 57",
        answers((("cos&sup2;x + sin&sup2;x equals", key("1")),
                 ("cos x = &minus;1/2 in QIII: sin x and tan x", key("&minus;" + RAD + "3/2 and " + RAD + "3")),
                 ("sin x = 3/5 in QII: cos x", key("&minus;4/5")),
                 ("sin 765&deg;", key("1/" + RAD + "2")),
                 ("tan(19&pi;/3)", key(RAD + "3")),
                 ("sin(&minus;11&pi;/3)", key(RAD + "3/2")))),
        tip("Reduce first:", "subtract whole turns (2&pi; or 360&deg;) and use the quadrant signs &mdash; sine is positive in QI, QII; cosine in QI, QIV; tangent in QI, QIII.")))
    s.append(card(3, "Standard-angle values", "51 to 57",
        answers((("sin 30&deg;, sin 45&deg;, sin 60&deg;", key("1/2, 1/" + RAD + "2, " + RAD + "3/2")),
                 ("cos 0&deg;, cos 45&deg;, cos 90&deg;", key("1, 1/" + RAD + "2, 0")),
                 ("tan 45&deg; and tan 60&deg;", key("1 and " + RAD + "3")),
                 ("cosec(&minus;1410&deg;)", key("2")),
                 ("cot(&minus;15&pi;/4)", key("1")),
                 ("sec x = 13/5 in QIV: sin x and tan x", key("&minus;12/13 and &minus;12/5")))),
        tip("Build the triangle:", "from one ratio draw the right triangle, use Pythagoras for the third side, then the quadrant fixes each sign.")))
    s.append(card(4, "Sum and difference formulae (Exercise 3.3)", "57 to 72",
        answers((("cos(x+y) equals", key("cos x cos y &minus; sin x sin y")),
                 ("sin(x+y) equals", key("sin x cos y + cos x sin y")),
                 ("tan(x+y) equals", key("(tan x + tan y)/(1 &minus; tan x tan y)")),
                 ("sin 75&deg;", key("(" + RAD + "6 + " + RAD + "2)/4")),
                 ("tan 15&deg;", key("2 &minus; " + RAD + "3")),
                 ("cos 2x in terms of tan x", key("(1 &minus; tan&sup2;x)/(1 + tan&sup2;x)")))),
        tip("One family of identities:", "every sum, difference, double- and half-angle formula comes from the two basic cos(x&plusmn;y) and sin(x&plusmn;y) results.")))
    s.append(card(5, "Proving identities (Exercise 3.3)", "66 to 72",
        answers((("Best first step in a trig proof", key("write everything in sin and cos")),
                 ("sin&sup2;(&pi;/6) + cos&sup2;(&pi;/3) &minus; tan&sup2;(&pi;/4)", key("&minus;1/2")),
                 ("2sin&sup2;(&pi;/6) + cosec&sup2;(7&pi;/6)cos&sup2;(&pi;/3)", key("3/2")),
                 ("cot&sup2;(&pi;/6) + cosec(5&pi;/6) + 3tan&sup2;(&pi;/6)", key("6")))),
        own("Exercise 3.3 is mostly 'prove that' identities (for example the latus questions Q6&ndash;Q25 proving cos/sin relations). Work each in your notebook: convert to sine and cosine, simplify both sides and show they meet &mdash; the answer is the finished proof, not a number.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Powers of i and a+ib form (Exercise 4.1)", "76 to 83",
        answers((("(5i)(&minus;3/5 i)", key("3")),
                 ("i&#8313; + i&sup1;&#8313;", key("0")),
                 ("i&#8315;&sup3;&#8313;", key("i")),
                 ("3(7+7i) + i(7+7i)", key("14 + 28i")),
                 ("(1&minus;i) &minus; (&minus;1+6i)", key("2 &minus; 7i")),
                 ("(1&minus;i)&#8308;", key("&minus;4")))),
        tip("The powers of i cycle:", "i, &minus;1, &minus;i, 1 repeat every four, so reduce the exponent mod 4; here i&sup2; = &minus;1 does all the work.")))
    s.append(card(2, "Cubes and inverses (Exercise 4.1)", "83 to 85",
        answers((("(1/3 + 3i)&sup3;", key("&minus;242/27 &minus; 26i")),
                 ("(&minus;2 &minus; i/3)&sup3;", key("&minus;22/3 &minus; (107/27)i")),
                 ("Multiplicative inverse of 4 &minus; 3i", key("4/25 + (3/25)i")),
                 ("Multiplicative inverse of " + RAD + "5 + 3i", key("(" + RAD + "5 &minus; 3i)/14")),
                 ("Multiplicative inverse of &minus;i", key("i")),
                 ("The conjugate of a + ib is", key("a &minus; ib")))),
        tip("Inverse = conjugate over modulus:", "z&#8315;&sup1; = z&#772;/|z|&sup2;, so multiply top and bottom by the conjugate to clear i from the denominator.")))
    s.append(card(3, "Modulus and conjugate (Miscellaneous)", "83 to 87",
        answers((("|x + iy| equals", key(RAD + "(x&sup2; + y&sup2;)")),
                 ("z&#8321;=2&minus;i, z&#8322;=1+i: |(z&#8321;+z&#8322;+1)/(z&#8321;&minus;z&#8322;+1)|", key(RAD + "2")),
                 ("(x&minus;iy)(3+5i) is conjugate of &minus;6&minus;24i: x, y", key("x = 3, y = &minus;3")),
                 ("Modulus of (1+i)/(1&minus;i) &minus; (1&minus;i)/(1+i)", key("2")),
                 ("z&#8321;=2&minus;i, z&#8322;=&minus;2+i: Re(z&#8321;z&#8322;/z&#772;&#8321;)", key("&minus;2/5")),
                 ("The Argand plane represents a+ib as the point", key("(a, b)")))),
        tip("A complex number is a point:", "a + ib sits at (a, b) on the Argand plane, its modulus is its distance from the origin and its conjugate is its mirror image in the real axis.")))
    s.append(card(4, "Least power and solution count (Miscellaneous)", "86",
        answers((("|1 &minus; i|&#8339; = 2&#8339;: number of non-zero integer x", key("0")),
                 ("((1+i)/(1&minus;i))&#8349; = 1: least positive integer m", key("4")),
                 ("(1+i)/(1&minus;i) simplifies to", key("i")),
                 ("z&#8321;=2&minus;i, z&#8322;=&minus;2+i: Im(1/(z&#8321;z&#772;&#8321;))", key("0")))),
        tip("Use the simplest form:", "since (1+i)/(1&minus;i)=i, the equation becomes i&#8349;=1, true when m is a multiple of 4 &mdash; so the least is 4.")))
    s.append(card(5, "Working with expressions (Miscellaneous)", "86",
        own("Several Miscellaneous items (Q4, Q6, Q10, Q13) ask you to PROVE an identity &mdash; for example that if x &minus; iy = " + RAD + "((a&minus;ib)/(c&minus;id)) then (x&sup2;+y&sup2;)&sup2; = (a&sup2;+b&sup2;)/(c&sup2;+d&sup2;). Work these in your notebook using |z&#8321;z&#8322;| = |z&#8321;||z&#8322;| and conjugate rules; the answer is a reasoned argument, not a single value.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Solving in integers and reals (Exercise 5.1)", "92 to 96",
        answers((("24x &lt; 100, x a natural number", key("{1, 2, 3, 4}")),
                 ("&minus;12x &gt; 30, x an integer", key("x &lt; &minus;5/2, i.e. {&minus;3,&minus;4,...}")),
                 ("5x &minus; 3 &lt; 7, x a real number", key("(&minus;&infin;, 2)")),
                 ("3x + 8 &gt; 2, x a real number", key("(&minus;2, &infin;)")),
                 ("4x + 3 &lt; 5x + 7", key("x &gt; &minus;4")),
                 ("3(x&minus;1) &le; 2(x&minus;3)", key("x &le; &minus;3")))),
        tip("The one golden rule:", "treat it like an equation, but whenever you multiply or divide by a negative number, flip the inequality sign.")))
    s.append(card(2, "More linear inequalities (Exercise 5.1)", "95 and 96",
        answers((("x + x/2 + x/3 &lt; 11", key("x &lt; 6")),
                 ("x/3 &gt; x/2 + 1", key("x &lt; &minus;6")),
                 ("3(x&minus;2)/5 &le; 5(2&minus;x)/3", key("x &le; 2")),
                 ("2(2x+3) &minus; 10 &lt; 6(x&minus;2)", key("x &gt; 4")),
                 ("37 &minus; (3x+5) &gt; 9x &minus; 8(x&minus;3)", key("x &lt; 2")),
                 ("3x &minus; 2 &lt; 2x + 1 (for the number line)", key("x &lt; 3")))),
        tip("Clearing fractions:", "multiply both sides by the LCM of the denominators first &mdash; it is positive, so the inequality sign is safe.")))
    s.append(card(3, "Word problems (Exercise 5.1)", "96",
        answers((("Ravi scored 70, 75; least on third test for average &ge; 60", key("35 marks")),
                 ("Sunita 87,92,94,95; least fifth mark for average &ge; 90", key("82 marks")),
                 ("Consecutive odd positive integers &lt;10 with sum &gt;11", key("(5,7) and (7,9)")),
                 ("Consecutive even positive integers &gt;5 with sum &lt;23", key("(6,8), (8,10), (10,12)")),
                 ("Triangle: longest = 3&times;shortest, third = longest&minus;2, perimeter &ge; 61; shortest", key("&ge; 9 cm")),
                 ("Board 91 cm: shortest x if third &ge; second + 5", key("8 &le; x &le; 22 cm")))),
        tip("Turn words into an inequality:", "name the unknown, write 'at least' as &ge; and 'less than' as &lt;, solve, then keep only the values that make sense.")))
    s.append(card(4, "Double inequalities (Miscellaneous)", "98 and 99",
        answers((("2 &le; 3x &minus; 4 &le; 5", key("[2, 3]")),
                 ("6 &le; &minus;3(2x&minus;4) &lt; 12", key("(0, 1]")),
                 ("5x + 1 &gt; &minus;24 and 5x &minus; 1 &lt; 24", key("(&minus;5, 5)")),
                 ("2(x&minus;1) &lt; x+5 and 3(x+2) &gt; 2&minus;x", key("(&minus;1, 7)")),
                 ("3x &minus; 7 &gt; 2(x&minus;6) and 6&minus;x &gt; 11&minus;2x", key("(5, &infin;)")))),
        tip("Two conditions at once:", "solve each inequality separately, then take the overlap of the two solution sets &mdash; the values that satisfy both.")))
    s.append(card(5, "Mixtures and temperature (Miscellaneous)", "97 to 99",
        answers((("30&deg;&lt;C&lt;35&deg;, C=5(F&minus;32)/9: range of F", key("86&deg;F to 95&deg;F")),
                 ("68&deg;F&lt;F&lt;77&deg;F, F=9C/5+32: range of C", key("20&deg;C to 25&deg;C")),
                 ("Add x L of 30&#37; acid to 600 L of 12&#37; for 15&ndash;18&#37;", key("120 &lt; x &lt; 300 L")),
                 ("Add x L of 2&#37; acid to 640 L of 8&#37; for 4&ndash;6&#37;", key("320 &lt; x &lt; 1280 L")),
                 ("IQ=100&times;MA/CA, CA=12, 80&le;IQ&le;140: mental age", key("9.6 to 16.8 years")))),
        tip("Set up the concentration:", "acid stays acid &mdash; write (acid before + acid added) over (total mixture) between the two percentage limits, then solve the pair.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Counting principle (Exercise 6.1)", "101 to 104",
        answers((("3-digit numbers from 1&ndash;5, repetition allowed", key("125")),
                 ("same, repetition not allowed", key("60")),
                 ("3-digit even numbers from 1&ndash;6, digits repeatable", key("108")),
                 ("4-letter codes from 10 letters, no repeat", key("5040")),
                 ("5-digit phone numbers starting 67, no digit repeats", key("336")),
                 ("Signals from 5 flags, two one below the other", key("20")))),
        tip("Multiply the choices:", "the fundamental principle says if one step has m ways and the next has n ways, together they have m &times; n ways.")))
    s.append(card(2, "Factorials and permutations (Exercises 6.2, 6.3)", "104 to 114",
        answers((("8!", key("40320")),
                 ("8!/(6!&times;2!)", key("28")),
                 ("Permutations &#8313;P&#8323; (NUMBER-style, 3 of 9 digits)", key("504")),
                 ("Words from all letters of EQUATION", key("8! = 40320")),
                 ("Permutations of MISSISSIPPI with the four I's apart", key("33810")),
                 ("Arrangements of PERMUTATIONS starting P ending S", key("1814400")))),
        tip("Permutation = order counts:", "&#8319;P&#8341; = n!/(n&minus;r)! arranges r of n things; divide by the factorial of each repeated letter when some are alike.")))
    s.append(card(3, "Combinations (Exercise 6.4)", "114 to 120",
        answers((("&#8319;C&#8328; = &#8319;C&#8322; gives n, then &#8319;C&#8322;", key("n = 10, &#8321;&#8320;C&#8322; = 45")),
                 ("Chords through 21 points on a circle", key("&sup2;&sup1;C&#8322; = 210")),
                 ("Teams of 3 boys, 3 girls from 5 boys, 4 girls", key("40")),
                 ("9 balls, 3 of each colour from 6 red, 5 white, 5 blue", key("2000")),
                 ("5-card hands with exactly one ace", key("778320")),
                 ("2 black, 3 red from 5 black and 6 red balls", key("200")))),
        tip("Combination = order ignored:", "&#8319;C&#8341; = n!/(r!(n&minus;r)!) chooses r of n with no regard to order &mdash; a team, a hand of cards, a committee.")))
    s.append(card(4, "Mixed counting (Miscellaneous)", "122 to 124",
        answers((("2 vowels, 3 consonants from DAUGHTER (5-letter words)", key("3600")),
                 ("Committee of 7 from 9 boys, 4 girls with exactly 3 girls", key("504")),
                 ("Words before the first E-word in EXAMINATION list", key("907200")),
                 ("6-digit numbers from 0,1,3,5,7,9 divisible by 10", key("120")),
                 ("Paper: 8 of 12 questions, &ge;3 from each of two parts (5 and 7)", key("420")),
                 ("Arrangements of ASSASSINATION with all S's together", key("151200")))),
        tip("Select, then arrange:", "first choose the right objects with combinations, then arrange the chosen ones with permutations &mdash; multiply the two counts.")))
    s.append(card(5, "Seating and all-or-none (Miscellaneous)", "123 and 124",
        answers((("Seat 5 men, 4 women with women in the 4 even places", key("2880")),
                 ("From 25 students pick 10; 3 friends join all or none", key("817190")),
                 ("Two different vowels and two consonants (5 vowels, 21 consonants)", key("50400")),
                 ("Words from INVOLUTE with 3 vowels and 2 consonants", key("2880")))),
        tip("All-or-none splits into cases:", "count the 'all three in' case and the 'none in' case separately, then add &mdash; the two cannot happen at once.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The binomial expansion (Exercise 7.1)", "126 to 133",
        answers((("(1 &minus; 2x)&#8309;", key("1 &minus; 10x + 40x&sup2; &minus; 80x&sup3; + 80x&#8308; &minus; 32x&#8309;")),
                 ("(x + 1/x)&#8310;", key("x&#8310;+6x&#8308;+15x&sup2;+20+15/x&sup2;+6/x&#8308;+1/x&#8310;")),
                 ("The coefficients are read from", key("Pascal's triangle")),
                 ("Number of terms in (a+b)&#8319;", key("n + 1")),
                 ("General term T&#8342;&#8330;&#8321; of (a+b)&#8319;", key("&#8319;C&#8342; a&#8319;&#8315;&#8342; b&#8342;")),
                 ("(a+b)&#8319; = &#8319;C&#8320;a&#8319; + &#8319;C&#8321;a&#8319;&#8315;&sup1;b + ...", key("+ &#8319;C&#8319;b&#8319;")))),
        tip("Pascal's triangle gives the coefficients:", "each row is built by adding the two numbers above, and row n holds &#8319;C&#8320;, &#8319;C&#8321;, ..., &#8319;C&#8319;.")))
    s.append(card(2, "Evaluating with the theorem (Exercise 7.1)", "132 and 133",
        answers((("(96)&sup3; using (100&minus;4)&sup3;", key("884736")),
                 ("(102)&#8309; using (100+2)&#8309;", key("11040808032")),
                 ("(101)&#8308; using (100+1)&#8308;", key("104060401")),
                 ("(99)&#8309; using (100&minus;1)&#8309;", key("9509900499")),
                 ("Which is larger, (1.1)&sup1;&#8304;&#8304;&#8304;&#8304; or 1000?", key("(1.1)&sup1;&#8304;&#8304;&#8304;&#8304;")),
                 ("(a+b)&#8308; &minus; (a&minus;b)&#8308;", key("8ab(a&sup2;+b&sup2;)")))),
        tip("Split the number:", "write 96 as 100 &minus; 4 (or 102 as 100 + 2); the binomial theorem then turns a hard power into a short, exact sum.")))
    s.append(card(3, "Short evaluations (Exercise 7.1, Miscellaneous)", "133",
        answers((("(" + RAD + "3+" + RAD + "2)&#8308; &minus; (" + RAD + "3&minus;" + RAD + "2)&#8308;", key("40" + RAD + "6")),
                 ("(x+1)&#8310; + (x&minus;1)&#8310;; then (" + RAD + "2+1)&#8310;+(" + RAD + "2&minus;1)&#8310;", key("198")),
                 ("(" + RAD + "3+" + RAD + "2)&#8310; &minus; (" + RAD + "3&minus;" + RAD + "2)&#8310;", key("396" + RAD + "6")),
                 ("First three terms give (0.99)&#8309; &asymp;", key("0.951")),
                 ("(a&sup2;+" + RAD + "(a&sup2;&minus;1))&#8308; + (a&sup2;&minus;" + RAD + "(a&sup2;&minus;1))&#8308;", key("2a&#8312;+12a&#8310;&minus;10a&#8308;&minus;4a&sup2;+2")))),
        tip("Odd terms cancel, even terms double:", "in (p+q)&#8319; &minus; (p&minus;q)&#8319; only the odd-position terms survive (doubled); in the sum only the even ones do.")))
    s.append(card(4, "Divisibility and sums (Exercise 7.1)", "133",
        own("Exercise 7.1 Q13 and Q14 are PROOFS: show 9&#8319;&#8314;&sup1; &minus; 8n &minus; 9 is divisible by 64, and prove &Sigma; &#8319;C&#8341; 3&#8341; = 4&#8319;. Expand 9&#8319;&#8314;&sup1;=(1+8)&#8319;&#8314;&sup1; and 4&#8319;=(1+3)&#8319; with the binomial theorem and simplify &mdash; the answer is the completed argument, not a number.")))
    s.append(card(5, "Expansions to practise (Miscellaneous)", "133",
        own("Miscellaneous Q5 and Q6 ask you to expand (x/2 + 2/x... )&#8308; and (3x&sup2; &minus; 2ax + 3a&sup2;)&sup3; fully using the binomial theorem. Work each term with &#8319;C&#8341; in your notebook and simplify &mdash; these are multi-term expansions to write out, best checked against Pascal's triangle.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Sequences from a rule (Exercise 8.1)", "135 to 139",
        answers((("First five terms of a&#8345; = n(n+2)", key("3, 8, 15, 24, 35")),
                 ("First five terms of a&#8345; = n/(n+1)", key("1/2, 2/3, 3/4, 4/5, 5/6")),
                 ("a&#8345; = 4n &minus; 3: a&#8321;&#8327; and a&#8322;&#8324;", key("65 and 93")),
                 ("a&#8345; = (&minus;1)&#8319;&#8315;&sup1; n&sup3;: a&#8329;", key("729")),
                 ("a&#8345; = n(n&minus;2)/(n+3): a&#8322;&#8320;", key("360/23")),
                 ("Fibonacci a&#8345;&#8322;/a&#8345;&#8321; ratios for n=1..5", key("1, 2, 3/2, 5/3, 8/5")))),
        tip("A sequence is a function of n:", "put n = 1, 2, 3, ... into the rule to list the terms; a series is what you get when you add those terms.")))
    s.append(card(2, "Geometric progressions (Exercise 8.2)", "139 to 147",
        answers((("20th term of 5/2, 5/4, 5/8, ...", key("5/2&sup2;&#8304;")),
                 ("12th term of a G.P., 8th term 192, r=2", key("3072")),
                 ("4th term = square of 2nd, first term &minus;3: 7th term", key("&minus;2187")),
                 ("Which term of 2, 2" + RAD + "2, 4, ... is 128?", key("13th term")),
                 ("Which term of 1/3, 1/9, 1/27, ... is 1/19683?", key("9th term")),
                 ("x for which &minus;2/7, x, &minus;7/2 are in G.P.", key("x = &plusmn;1")))),
        tip("A G.P. multiplies:", "each term is the previous one times a fixed ratio r, so the nth term is ar&#8319;&#8315;&sup1;.")))
    s.append(card(3, "Sums of a G.P. (Exercise 8.2)", "143 to 147",
        answers((("&Sigma; from k=1 to 11 of (2 + 3&#8342;)", key("265741")),
                 ("Three G.P. terms, sum 39/10, product 1", key("r = 5/2 or 2/5; terms 2/5, 1, 5/2")),
                 ("Terms of 3, 3&sup2;, 3&sup3;, ... giving sum 120", key("4 terms")),
                 ("a=729, 7th term 64: S&#8327;", key("2059")),
                 ("Products of 2,4,8,16,32 and 128,32,8,2,1/2", key("496")),
                 ("Four G.P. numbers: 3rd exceeds 1st by 9, 2nd exceeds 4th by 18", key("3, &minus;6, 12, &minus;24")))),
        tip("Sum of a G.P.:", "S&#8345; = a(r&#8319; &minus; 1)/(r &minus; 1) when r &ne; 1 &mdash; a single formula adds any number of terms at once.")))
    s.append(card(4, "G.P. applications (Exercise 8.2)", "146 and 147",
        answers((("Insert two numbers between 3 and 81 for a G.P.", key("9 and 27")),
                 ("Bacteria doubling from 30: end of 2nd, 4th, nth hour", key("120, 480, 30&middot;2&#8319;")),
                 (R + "500 at 10&#37; compounded for 10 years", key(R + "500(1.1)&sup1;&#8304; &asymp; " + R + "1296.87")),
                 ("A.M. 8 and G.M. 5 of roots: the quadratic", key("x&sup2; &minus; 16x + 25 = 0")),
                 ("Sum of 8, 88, 888, ... to n terms", key("(8/81)(10&#8319;&#8314;&sup1; &minus; 9n &minus; 10)")),
                 ("Depreciation of " + R + "15625 at 20&#37;/yr for 5 years", key(R + "5120")))),
        tip("Growth and decay are geometric:", "doubling, compound interest and depreciation all multiply by a fixed factor each step, so they form a G.P.")))
    s.append(card(5, "G.P. word problems (Miscellaneous)", "147 to 149",
        answers((("f(x+y)=f(x)f(y), f(1)=3, &Sigma;f(x)=120: n", key("4")),
                 ("G.P. sum 315, a=5, r=2: number of terms and last term", key("6 terms, last 160")),
                 ("Three G.P. numbers sum 56; &minus;1,&minus;7,&minus;21 give an A.P.", key("8, 16, 32")),
                 ("5+55+555+... to n terms", key("(5/81)(10&#8319;&#8314;&sup1; &minus; 9n &minus; 10)")),
                 ("20th term of 2&times;4 + 4&times;6 + 6&times;8 + ...", key("1680")))),
        tip("Spot the hidden G.P.:", "numbers like 8, 88, 888 or 5, 55, 555 become geometric once you write each as a sum of a constant times powers of 10.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Slopes and points (Exercise 9.1)", "155 to 159",
        answers((("Area of the quadrilateral (&minus;4,5),(0,7),(5,&minus;5),(&minus;4,&minus;2)", key("60.5 sq units")),
                 ("Equilateral triangle, base 2a on y-axis, mid at O: vertices", key("(0,a), (0,&minus;a), (&plusmn;" + RAD + "3a, 0)")),
                 ("Point on x-axis equidistant from (7,6) and (3,4)", key("(15/2, 0)")),
                 ("Slope through O and midpoint of (0,&minus;4),(8,0)", key("&minus;1/2")),
                 ("Slope of a line at 30&deg; to the positive y-axis", key("&minus;" + RAD + "3")),
                 ("Angle of the line joining (3,&minus;1),(4,&minus;2) with x-axis", key("135&deg;")))),
        tip("Slope first:", "the slope m = (y&#8322;&minus;y&#8321;)/(x&#8322;&minus;x&#8321;) measures steepness; tan of the angle with the x-axis equals the slope.")))
    s.append(card(2, "Forms of a line (Exercise 9.2)", "159 to 167",
        answers((("Through (&minus;4,3) with slope 1/2", key("x &minus; 2y + 10 = 0")),
                 ("Through (&minus;1,1) and (2,&minus;4)", key("5x + 3y + 2 = 0")),
                 ("Intercepting x-axis 3 left of O, slope &minus;2", key("2x + y + 6 = 0")),
                 ("Equal intercepts, through (2,3)", key("x + y = 5")),
                 ("Intercepts summing to 9, through (2,2)", key("2x+y=6 or x+2y=6")),
                 ("Perpendicular from O meets a line at (&minus;2,9)", key("2x &minus; 9y + 85 = 0")))),
        tip("Pick the handy form:", "point-slope when you know a point and slope, two-point when you know two points, intercept form when you know where it cuts the axes.")))
    s.append(card(3, "Line applications (Exercise 9.2)", "163 to 167",
        answers((("Median of &#916;PQR through R(4,5), P(2,1), Q(&minus;2,3)", key("3x &minus; 4y + 8 = 0")),
                 ("Through (&minus;3,5) perpendicular to line of (2,5),(&minus;3,6)", key("5x &minus; y + 20 = 0")),
                 ("Copper rod L: 124.942 at 20&deg;, 125.134 at 110&deg;", key("L = 0.00213C + 124.9")),
                 ("Milk demand: 980 L at " + R + "14, 1220 at " + R + "16; at " + R + "17", key("1340 L")),
                 ("R(h,k) divides axis-segment 1:2: line", key("2kx + hy = 3hk")),
                 ("Through (0,2) at 120&deg;; parallel crossing y at &minus;2", key(RAD + "3x + y &minus; 2 = 0; " + RAD + "3x + y + 2 = 0")))),
        tip("Perpendicular slopes multiply to &minus;1:", "if one line has slope m, a line at right angles to it has slope &minus;1/m &mdash; the key to altitudes and bisectors.")))
    s.append(card(4, "Slope-intercept and distance (Exercise 9.3)", "167 to 173",
        answers((("6x + 3y &minus; 5 = 0: slope and y-intercept", key("&minus;2 and 5/3")),
                 ("3x + 2y &minus; 12 = 0: x- and y-intercepts", key("4 and 6")),
                 ("Distance of (&minus;1,1) from 12(x+6)=5(y&minus;2)", key("5 units")),
                 ("Points on x-axis at distance 4 from x/3+y/4=1", key("(8,0) and (&minus;2,0)")),
                 ("Distance between 15x+8y&minus;34=0 and 15x+8y+31=0", key("65/17")),
                 ("Angle between " + RAD + "3x+y=1 and x+" + RAD + "3y=1", key("30&deg;")))),
        tip("Distance from a point to a line:", "d = |Ax&#8321; + By&#8321; + C| / " + RAD + "(A&sup2;+B&sup2;) &mdash; put the line in Ax+By+C=0 form first.")))
    s.append(card(5, "Feet, images and areas (Exercise 9.3, Misc)", "167 to 173",
        answers((("Foot of perpendicular from (&minus;1,3) to 3x&minus;4y&minus;16=0", key("(68/25, &minus;49/25)")),
                 ("Altitude from A(2,3) in &#916; with B(4,&minus;1),C(1,2)", key("x &minus; y + 1 = 0, length " + RAD + "2")),
                 ("p for 3x+y&minus;2=0, px+2y&minus;3=0, 2x&minus;y&minus;3=0 concurrent", key("5")),
                 ("Ratio in which x+y=4 divides (&minus;1,1)&ndash;(5,7)", key("1 : 2")),
                 ("Image of (3,8) in the mirror x+3y=7", key("(&minus;1, &minus;4)")),
                 ("Area of triangle from y=x, x+y=0, x=k", key("k&sup2;")))),
        tip("Concurrent means one meeting point:", "three lines are concurrent when the point where two of them cross also lies on the third &mdash; substitute to find the unknown.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Circles (Exercise 10.1)", "176 to 181",
        answers((("Circle, centre (0,2), radius 2", key("x&sup2; + y&sup2; &minus; 4y = 0")),
                 ("Centre and radius of x&sup2;+y&sup2;&minus;4x&minus;8y&minus;45=0", key("(2,4), r = " + RAD + "65")),
                 ("Centre and radius of x&sup2;+y&sup2;&minus;8x+10y&minus;12=0", key("(4,&minus;5), r = " + RAD + "53")),
                 ("Through (4,1),(6,5), centre on 4x+y=16", key("(x&minus;3)&sup2;+(y&minus;4)&sup2;=10")),
                 ("Radius 5, centre on x-axis, through (2,3)", key("centre (&minus;2,0) or (6,0)")),
                 ("Does (&minus;2.5, 3.5) lie on x&sup2;+y&sup2;=25?", key("Inside") + " (18.5 &lt; 25)"))),
        tip("Complete the square:", "x&sup2;+y&sup2;+2gx+2fy+c=0 has centre (&minus;g,&minus;f) and radius " + RAD + "(g&sup2;+f&sup2;&minus;c); group and complete squares to read them off.")))
    s.append(card(2, "The parabola (Exercise 10.2)", "181 to 187",
        answers((("y&sup2; = 12x: focus, directrix, latus rectum", key("(3,0), x=&minus;3, LR 12")),
                 ("x&sup2; = 6y: focus and directrix", key("(0, 3/2), y = &minus;3/2")),
                 ("y&sup2; = &minus;8x: focus and directrix", key("(&minus;2,0), x = 2")),
                 ("Focus (6,0), directrix x=&minus;6: equation", key("y&sup2; = 24x")),
                 ("Vertex O, through (2,3), axis along x-axis", key("y&sup2; = (9/2)x")),
                 ("Vertex O, through (5,2), symmetric about y-axis", key("x&sup2; = (25/2)y")))),
        tip("y&sup2; = 4ax is the key form:", "the focus is at (a,0), the directrix is x = &minus;a and the latus rectum has length 4a &mdash; sign shows which way it opens.")))
    s.append(card(3, "The ellipse (Exercise 10.3)", "187 to 195",
        answers((("x&sup2;/36 + y&sup2;/16 = 1: foci and eccentricity", key("(&plusmn;2" + RAD + "5, 0), e = " + RAD + "5/3")),
                 ("x&sup2;/4 + y&sup2;/25 = 1: vertices and major axis", key("(0,&plusmn;5), major axis 10")),
                 ("Vertices (&plusmn;5,0), foci (&plusmn;4,0)", key("x&sup2;/25 + y&sup2;/9 = 1")),
                 ("Length of major axis 26, foci (&plusmn;5,0)", key("x&sup2;/169 + y&sup2;/144 = 1")),
                 ("Major axis on y, through (3,2) and (1,6)", key("x&sup2;/10 + y&sup2;/40 = 1")),
                 ("Major axis on x, through (4,3) and (6,2)", key("x&sup2;/52 + y&sup2;/13 = 1")))),
        tip("a, b, c of an ellipse:", "with a the semi-major and b the semi-minor axis, c&sup2; = a&sup2; &minus; b&sup2;, eccentricity e = c/a &lt; 1 and latus rectum = 2b&sup2;/a.")))
    s.append(card(4, "The hyperbola (Exercise 10.4)", "195 to 203",
        answers((("x&sup2;/16 &minus; y&sup2;/9 = 1: foci and eccentricity", key("(&plusmn;5,0), e = 5/4")),
                 ("y&sup2;/9 &minus; x&sup2;/27 = 1: foci and eccentricity", key("(0,&plusmn;6), e = 2")),
                 ("Vertices (&plusmn;2,0), foci (&plusmn;3,0)", key("x&sup2;/4 &minus; y&sup2;/5 = 1")),
                 ("Foci (0,&plusmn;13), conjugate axis length 24", key("y&sup2;/25 &minus; x&sup2;/144 = 1")),
                 ("Foci (&plusmn;4,0), latus rectum 12", key("x&sup2;/4 &minus; y&sup2;/12 = 1")),
                 ("Foci (0,&plusmn;" + RAD + "10), through (2,3)", key("y&sup2;/5 &minus; x&sup2;/5 = 1")))),
        tip("For a hyperbola c&sup2; = a&sup2; + b&sup2;:", "the eccentricity e = c/a is greater than 1, and the latus rectum is again 2b&sup2;/a &mdash; note the plus sign, unlike the ellipse.")))
    s.append(card(5, "Conics in the world (Miscellaneous)", "202 to 205",
        answers((("Parabolic reflector 20 cm wide, 5 cm deep: focus", key("5 cm from the vertex")),
                 ("Parabolic arch 10 m high, 5 m wide: width 2 m from vertex", key("&asymp; 2.23 m (" + RAD + "5 m)")),
                 ("Rod 15 cm between axes, P with AP=6 cm: locus", key("ellipse x&sup2;/81 + y&sup2;/36 = 1")),
                 ("Parabolic mirror focus 5 cm from vertex, 45 cm deep: AB", key("60 cm")))),
        tip("Model it with a standard conic:", "place the vertex or centre at the origin, write the matching standard equation, then substitute the given measurements.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Coordinates in space (Exercise 11.1)", "208 to 212",
        answers((("A point on the x-axis has", key("y = 0 and z = 0")),
                 ("A point in the XZ-plane has", key("y = 0")),
                 ("Octant of (1, 2, 3)", key("I (all positive)")),
                 ("Octant of (4, &minus;2, &minus;5)", key("VIII")),
                 ("The x- and y-axes together give the", key("XY-plane")),
                 ("The coordinate planes divide space into", key("eight octants")))),
        tip("Three signs name the octant:", "the signs of (x, y, z) &mdash; which side of each coordinate plane the point is on &mdash; place it in one of the eight octants.")))
    s.append(card(2, "Distance in space (Exercise 11.2)", "212 to 214",
        answers((("Distance formula for (x&#8321;,y&#8321;,z&#8321;),(x&#8322;,y&#8322;,z&#8322;)", key(RAD + "[(x&#8322;&minus;x&#8321;)&sup2;+(y&#8322;&minus;y&#8321;)&sup2;+(z&#8322;&minus;z&#8321;)&sup2;]")),
                 ("Distance between (2,3,5) and (4,3,1)", key("2" + RAD + "5")),
                 ("Distance between (&minus;3,7,2) and (2,4,&minus;1)", key(RAD + "43")),
                 ("Distance between (&minus;1,3,&minus;4) and (1,&minus;3,4)", key("2" + RAD + "26")),
                 ("Set equidistant from (1,2,3) and (3,2,&minus;1)", key("x &minus; 2z = 0")),
                 ("Sum of distances from (4,0,0),(&minus;4,0,0) = 10", key("9x&sup2;+25y&sup2;+25z&sup2;=225")))),
        tip("Pythagoras in 3D:", "the distance is the square root of the squared gaps in x, y and z added together &mdash; the plane formula with one extra term.")))
    s.append(card(3, "Collinear and special triangles (Exercise 11.2)", "213 and 214",
        own("Exercise 11.2 Q2 and Q3 ask you to SHOW points are collinear, or form an isosceles / right-angled triangle / parallelogram. Compute the three or six distances with the distance formula and compare them (equal sides, or the Pythagoras relation) in your notebook &mdash; the answer is the verified relationship, not one number.")))
    s.append(card(4, "Midpoints and the fourth vertex (Miscellaneous)", "214 to 216",
        answers((("Fourth vertex D of parallelogram A(3,&minus;1,2),B(1,2,&minus;4),C(&minus;1,1,2)", key("(1, &minus;2, 8)")),
                 ("Medians of triangle (0,0,6),(0,4,0),(6,0,0)", key("7, " + RAD + "34, 7")),
                 ("O is centroid of P(2a,2,6),Q(&minus;4,3b,&minus;10),R(8,14,2c)", key("a=&minus;2, b=&minus;16/3, c=2")))),
        tip("Centroid is the average:", "the centroid of a triangle is the mean of its three vertices' coordinates; setting it to the origin gives three quick equations.")))
    s.append(card(5, "A locus in space (Miscellaneous)", "215",
        answers((("PA&sup2;+PB&sup2;=k&sup2; for A(3,4,5),B(&minus;1,3,&minus;7): equation", key("2x&sup2;+2y&sup2;+2z&sup2;&minus;4x&minus;14y+4z = k&sup2;&minus;109")),
                 ("P is the point", key("(x, y, z)")),
                 ("The resulting locus is a", key("sphere")))),
        tip("Build a locus from a condition:", "let P be (x, y, z), write the given distance condition with the distance formula, square, and simplify to an equation in x, y, z.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Limits of polynomials and rationals (Exercise 12.1)", "225 to 239",
        answers((("lim (x&rarr;3) of (x + 3)", key("6")),
                 ("lim (x&rarr;4) of (4x+3)/(x&minus;2)", key("19/2")),
                 ("lim (x&rarr;&minus;1) of (x&sup1;&#8304;+x&#8309;+1)/(x&minus;1)", key("1/2")),
                 ("lim (x&rarr;2) of (3x&sup2;&minus;x&minus;10)/(x&sup2;&minus;4)", key("11/4")),
                 ("lim (x&rarr;3) of (x&#8308;&minus;81)/(2x&sup2;&minus;5x&minus;3)", key("108/7")),
                 ("lim (x&rarr;0) of [(x+1)&#8309;&minus;1]/x", key("5")))),
        tip("Substitute, then factor:", "put the value in first; if you get 0/0, factor and cancel the common (x &minus; a) before substituting again.")))
    s.append(card(2, "Limits of trigonometric functions (Exercise 12.1)", "238",
        answers((("lim (x&rarr;0) of sin(ax)/(bx)", key("a/b")),
                 ("lim (x&rarr;0) of sin(ax)/sin(bx)", key("a/b")),
                 ("lim (x&rarr;0) of (cos2x &minus; 1)/(cos x &minus; 1)", key("4")),
                 ("lim (x&rarr;0) of (cosec x &minus; cot x)", key("0")),
                 ("lim (x&rarr;&pi;/2) of tan2x/(x &minus; &pi;/2)", key("2")),
                 ("lim (x&rarr;&pi;) of sin(&pi;&minus;x)/(&pi;(&pi;&minus;x))", key("1/&pi;")))),
        tip("The master limit:", "lim (x&rarr;0) sin x / x = 1; rewrite every trig limit to lean on it, after factoring out the constants.")))
    s.append(card(3, "One-sided limits (Exercise 12.1)", "238 and 239",
        answers((("f(x)=2x+3 (x&le;0), 3(x+1) (x&gt;0): lim at 0", key("3")),
                 ("same f: lim at 1", key("6")),
                 ("f(x)=x&sup2;&minus;1 (x&le;1), &minus;x&sup2;&minus;1 (x&gt;1): lim at 1", key("does not exist")),
                 ("f(x)=|x|/x (x&ne;0): lim at 0", key("does not exist")),
                 ("For a+bx (x&lt;1), 4 (x=1), b&minus;ax (x&gt;1), lim = f(1)", key("a = 0, b = 4")),
                 ("f(x)=(x&minus;a&#8321;)(x&minus;a&#8322;)...(x&minus;a&#8345;): lim at a&#8321;", key("0")))),
        tip("Check both sides:", "a limit exists only when the left-hand and right-hand limits agree; a jump between the pieces means the limit does not exist.")))
    s.append(card(4, "Derivative from first principle (Exercise 12.2)", "239 to 249",
        answers((("Derivative of x&sup2; &minus; 2 at x = 10", key("20")),
                 ("Derivative of 99x", key("99")),
                 ("Derivative of x&sup3; &minus; 27 (first principle)", key("3x&sup2;")),
                 ("Derivative of (x&minus;1)(x&minus;2)", key("2x &minus; 3")),
                 ("Derivative of 1/x&sup2;", key("&minus;2/x&sup3;")),
                 ("Derivative of (x+1)/(x&minus;1)", key("&minus;2/(x&minus;1)&sup2;")))),
        tip("First principle:", "f&prime;(x) = lim (h&rarr;0) [f(x+h) &minus; f(x)]/h &mdash; the slope of the tangent, found as the secant's step shrinks to zero.")))
    s.append(card(5, "Rules of differentiation (Exercise 12.2)", "248 to 254",
        answers((("Derivative of (ax&sup2;+b)&sup2;", key("4ax(ax&sup2; + b)")),
                 ("Derivative of (5x&sup3;+3x&minus;1)(x&minus;1)", key("20x&sup3;&minus;15x&sup2;+6x&minus;4")),
                 ("Derivative of sin x cos x", key("cos 2x")),
                 ("Derivative of sec x", key("sec x tan x")),
                 ("Derivative of 5 sin x &minus; 6 cos x + 7", key("5 cos x + 6 sin x")),
                 ("Derivative of cos x/(1 + sin x)", key("&minus;1/(1 + sin x)")))),
        tip("Product and quotient rules:", "(fg)&prime; = f&prime;g + fg&prime; and (f/g)&prime; = (f&prime;g &minus; fg&prime;)/g&sup2; &mdash; with (sin x)&prime; = cos x, (cos x)&prime; = &minus;sin x as the trig building blocks.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Mean deviation, ungrouped (Exercise 13.1)", "267 to 271",
        answers((("Mean deviation about mean of 4,7,8,9,10,12,13,17", key("3")),
                 ("Mean deviation about mean of the 10 values (mean 50)", key("8.4")),
                 ("Median of 13,17,16,...,17 (12 values)", key("13.5")),
                 ("Mean deviation about that median", key("2.33")),
                 ("Mean deviation about median of the 10 values", key("7")),
                 ("Mean deviation measures", key("spread about a central value")))),
        tip("Mean deviation:", "find the centre (mean or median), take each distance from it ignoring sign, and average those distances.")))
    s.append(card(2, "Mean deviation, grouped (Exercise 13.1)", "268 to 272",
        answers((("MD about mean, x=5,10,15,20,25 f=7,4,6,3,5 (mean 14)", key("6.32")),
                 ("MD about mean, x=10,30,50,70,90 f=4,24,28,16,8", key("16")),
                 ("MD about median, x=5,7,9,10,12,15 f=8,6,2,2,2,6", key("3.23")),
                 ("MD about mean of the income data (mean " + R + "358)", key("157.92")),
                 ("MD about median of the marks data", key("10.34")),
                 ("MD about median of the 100-person age data", key("7.35")))),
        tip("Weight by frequency:", "with grouped data use class marks as the x-values and multiply every distance by its frequency before dividing by the total N.")))
    s.append(card(3, "Mean and variance (Exercise 13.2)", "272 to 282",
        answers((("Mean and variance of 6,7,10,12,13,4,8,12", key("mean 9, variance 9.25")),
                 ("Variance of the first n natural numbers", key("(n&sup2; &minus; 1)/12")),
                 ("Mean and variance of the first 10 multiples of 3", key("16.5 and 74.25")),
                 ("Variance, x=6..30 f=2,4,7,12,8,4,3 (mean 19)", key("43.4")),
                 ("Mean and variance, x=92..109 (mean 100)", key("100 and 29.09")),
                 ("Variance of classes 0-10..40-50, f=5,8,15,16,6", key("132")))),
        tip("Variance of spread:", "variance is the mean of the squared distances from the mean, &Sigma;f(x &minus; x&#772;)&sup2;/N; its square root is the standard deviation.")))
    s.append(card(4, "Standard deviation and short-cut (Exercise 13.2)", "280 to 282",
        answers((("Mean and SD, x=60..68 f=2,1,12,29,25,12,10,4,5", key("mean 64, SD 1.69")),
                 ("Mean and variance of classes 0-30..180-210", key("107 and 2276")),
                 ("Mean, variance, SD of the height data (9 classes)", key("93, 105.58, 10.28")),
                 ("Mean diameter and SD of the circles data", key("43.5 mm and 5.55")))),
        tip("Short-cut (assumed mean):", "shift every value by a guessed mean A and scale by the class width h; it gives the same answer with far lighter arithmetic.")))
    s.append(card(5, "Finding missing data (Miscellaneous)", "283 to 287",
        answers((("Mean 9, variance 9.25 of 8 obs; six given: the other two", key("4 and 8")),
                 ("Mean 8, variance 16 of 7 obs; five given: the other two", key("6 and 8")),
                 ("Mean 8, SD 4; each obs &times;3: new mean and SD", key("24 and 12")),
                 ("20 obs mean 10 SD 2, wrong 8 omitted: new mean, SD", key("10.1 and 2.0")),
                 ("100 obs mean 20 SD 3, drop wrong 21,21,18: mean, SD", key("20 and 3.04")))),
        tip("Use the two totals:", "from the mean you know &Sigma;x, and from the variance you know &Sigma;x&sup2;; two equations then pin down the missing values.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Sample space and events (Exercise 14.1)", "291 to 295",
        answers((("A sample space is the set of all", key("possible outcomes")),
                 ("Two events with A &cap; B = &phi; are", key("mutually exclusive")),
                 ("Die: E 'shows 4', F 'even': mutually exclusive?", key("No") + " &mdash; 4 is in both"),
                 ("Three coins: 'three heads' is a", key("simple event")),
                 ("'Two heads and one tail' is a", key("compound event")),
                 ("The impossible event is", key("the empty set &phi;")))),
        tip("Mutually exclusive = no overlap:", "two events are mutually exclusive when they share no outcome, so they cannot both happen on the same trial.")))
    s.append(card(2, "Classical probability (Exercise 14.2)", "295 to 307",
        answers((("Which assignment is valid: sum of all P equals", key("1, with each P &ge; 0")),
                 ("Two coins: P(at least one tail)", key("3/4")),
                 ("Die: P(prime), P(&ge; 3), P(&lt; 6)", key("1/2, 2/3, 5/6")),
                 ("One card from 52: P(ace), P(black card)", key("1/13, 1/2")),
                 ("Coin(1 or 6) and die: P(sum 3), P(sum 12)", key("1/12, 1/12")),
                 ("Council 4 men 6 women: P(a woman)", key("3/5")))),
        tip("Favourable over total:", "for equally likely outcomes, P(E) = n(E)/n(S) &mdash; count the ways E can happen over all the ways anything can happen.")))
    s.append(card(3, "Coins, letters and lotteries (Exercise 14.2)", "306 and 307",
        answers((("Three coins: P(exactly 2 heads), P(at least 2 heads)", key("3/8, 1/2")),
                 ("Three coins: P(at most 2 tails)", key("7/8")),
                 ("If P(A) = 2/11, then P(not A)", key("9/11")),
                 ("ASSASSINATION: P(a vowel), P(a consonant)", key("6/13, 7/13")),
                 ("Lottery: six numbers from 1&ndash;20, P(win)", key("1/38760")),
                 ("Letter of ASSASSINATION is chosen; 13 letters in all", key("yes &mdash; 6 vowels, 7 consonants")))),
        tip("Complement trick:", "'at least one' is easiest as 1 &minus; P(none); P(E) + P(not E) = 1 saves a lot of counting.")))
    s.append(card(4, "Adding probabilities (Exercise 14.2)", "307 and 308",
        answers((("P(A)=0.5, P(B)=0.7, P(A&cap;B)=0.6: consistent?", key("No") + " &mdash; A&cap;B cannot exceed A"),
                 ("P(A)=1/3, P(B)=1/5, P(A&cap;B)=1/15: P(A&cup;B)", key("7/15")),
                 ("P(A)=3/5, P(B)=1/5 mutually exclusive: P(A or B)", key("4/5")),
                 ("P(E)=1/4, P(F)=1/2, P(E&cap;F)=1/8: P(E&cup;F)", key("5/8")),
                 ("same: P(not E and not F)", key("3/8")),
                 ("P(not E or not F)=0.25: are E, F mutually exclusive?", key("No") + " &mdash; P(E&cap;F)=0.75"))),
        tip("The addition rule:", "P(A&cup;B) = P(A) + P(B) &minus; P(A&cap;B); the overlap is subtracted once so it is not counted twice.")))
    s.append(card(5, "Mixed probability (Miscellaneous)", "310 and 311",
        answers((("Loaded die (two 1's, three 2's, one 3): P(2), P(1 or 3)", key("1/2, 1/2")),
                 ("Lottery 10000 tickets, 10 prizes: P(no prize, 1 ticket)", key("999/1000")),
                 ("100 students into 40 and 60: P(you both same section)", key("17/33")),
                 ("Three letters in random envelopes: P(at least one correct)", key("2/3")),
                 ("P(A)=0.54, P(B)=0.69, P(A&cap;B)=0.35: P(A&cup;B)", key("0.88")),
                 ("4-digit &gt;5000 from 0,1,3,5,7 (no repeat) divisible by 5", key("3/8")))),
        tip("Count the arrangements:", "many of these reduce to permutation or combination counts &mdash; favourable arrangements over total arrangements &mdash; so set up the counting first.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Sets.pdf",
         title="Sets",
         unit="Mathematics &middot; Sets", build=ch1),
    dict(number=2, file="02 - Relations and Functions.pdf",
         title="Relations and Functions",
         unit="Mathematics &middot; Relations and Functions", build=ch2),
    dict(number=3, file="03 - Trigonometric Functions.pdf",
         title="Trigonometric Functions",
         unit="Mathematics &middot; Trigonometric Functions", build=ch3),
    dict(number=4, file="04 - Complex Numbers and Quadratic Equations.pdf",
         title="Complex Numbers and Quadratic Equations",
         unit="Mathematics &middot; Complex Numbers", build=ch4),
    dict(number=5, file="05 - Linear Inequalities.pdf",
         title="Linear Inequalities",
         unit="Mathematics &middot; Linear Inequalities", build=ch5),
    dict(number=6, file="06 - Permutations and Combinations.pdf",
         title="Permutations and Combinations",
         unit="Mathematics &middot; Permutations and Combinations", build=ch6),
    dict(number=7, file="07 - Binomial Theorem.pdf",
         title="Binomial Theorem",
         unit="Mathematics &middot; Binomial Theorem", build=ch7),
    dict(number=8, file="08 - Sequences and Series.pdf",
         title="Sequences and Series",
         unit="Mathematics &middot; Sequences and Series", build=ch8),
    dict(number=9, file="09 - Straight Lines.pdf",
         title="Straight Lines",
         unit="Mathematics &middot; Straight Lines", build=ch9),
    dict(number=10, file="10 - Conic Sections.pdf",
         title="Conic Sections",
         unit="Mathematics &middot; Conic Sections", build=ch10),
    dict(number=11, file="11 - Introduction to Three Dimensional Geometry.pdf",
         title="Introduction to Three Dimensional Geometry",
         unit="Mathematics &middot; Three Dimensional Geometry", build=ch11),
    dict(number=12, file="12 - Limits and Derivatives.pdf",
         title="Limits and Derivatives",
         unit="Mathematics &middot; Limits and Derivatives", build=ch12),
    dict(number=13, file="13 - Statistics.pdf",
         title="Statistics",
         unit="Mathematics &middot; Statistics", build=ch13),
    dict(number=14, file="14 - Probability.pdf",
         title="Probability",
         unit="Mathematics &middot; Probability", build=ch14),
]

SOLUTIONS = CHAPTERS
