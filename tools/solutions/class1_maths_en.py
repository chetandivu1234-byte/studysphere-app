"""Class 1 Joyful Mathematics (English): chapters 1 to 13.

Every answer is checked against the official NCERT pages (aejm1 series).
Counting activities were verified by rendering the real textbook pages.
Where the correct answer is the child's own (their body, family, choices) the
card says so instead of inventing a number.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"  # rupee sign


# ----------------------------------------------------------------------------
# Chapter 1 - Finding the Furry Cat! (Pre-number Concepts)
# ----------------------------------------------------------------------------
def ch1():
    s = []
    s.append(card(1, "Position words from the song", "1 and 2",
        do("\U0001F408", "Sing the furry-cat song. As you sing, point to where the cat is: on, under, inside, outside, above, below, top, bottom."),
        pics(4, (("\U0001FA9F", "on the window"), ("\U0001F6CF️", "under the bed"),
                 ("\U0001F392", "inside the backpack"), ("\U0001F534", "outside the rack"),
                 ("\U0001F408", "above the hat"), ("\U0001F9F6", "below the mat"),
                 ("\U0001F697", "top of the car"), ("\U0001FAD9", "bottom of the jar"))),
        tip("These words tell WHERE:", "<b>on / under</b>, <b>inside / outside</b>, <b>above / below</b>, <b>top / bottom</b>. They are called position words.")))
    s.append(card(2, "Encircle the correct word", "3",
        do("✏️", "Look at the picture of the poem. Circle the word that tells the right place."),
        answers((("The red ball is above / under / on the bed.", "<b>under</b> &nbsp;(the ball is under the bed)"),
                 ("The cat is inside / outside / on the car.", "<b>on</b> &nbsp;(the cat sits on top of the car)"),
                 ("The man is lying under / inside / on the tree.", "<b>under</b> &nbsp;(he lies in the shade under the tree)"),
                 ("The cow is inside / top of / outside the house.", "<b>outside</b> &nbsp;(the cow stands outside the house)"))),
        tip("Think and Answer:", "Where do you put your shoes? <b>Outside</b> the room. Where do you throw the garbage? <b>Inside</b> the dustbin.")))
    s.append(card(3, "Tick the things that are inside", "4",
        do("✅", "Throw-the-ball game: say IN when the ball is inside the basket, OUT when it is outside. Then tick the things that are inside."),
        pics(2, (("\U0001F697", "the girl is inside the car", "tick this"),
                 ("\U0001F33C", "flowers inside the basket", "tick this"))),
        tip("Leave these:", "the man standing <b>outside</b> the car, and the flowers that spilled <b>outside</b> the basket. Only tick what is truly inside.")))
    s.append(card(4, "Tick the things that are outside", "5",
        do("✅", "Look at the den and the toy box. Tick the animals and toys that are outside."),
        pics(3, (("\U0001F43B", "bear outside the den", "tick"),
                 ("\U0001F986", "duck outside the box", "tick"),
                 ("\U0001F699", "car outside the box", "tick"))),
        tip("Inside / outside:", "the bear peeping from the cave and the doll sitting in the box are <b>inside</b> — do not tick them.")))
    s.append(card(5, "Look and tick the correct word", "5",
        do("\U0001F333", "Look at the picture of the boy and the tree. Tick the right word."),
        answers((("A boy is sitting on / under the tree.", "<b>under</b> &nbsp;(he sits in the shade under the tree)"),
                 ("Birds are on / under the tree.", "<b>on</b> &nbsp;(the birds sit on the branches)"))),
        own("Draw a smile <b>below</b> the nose and two eyebrows <b>above</b> the eyes on the face in your book.")))
    s.append(card(6, "Our National Flag — the Tiranga", "6",
        do("\U0001F1EE\U0001F1F3", "Look at our National Flag. Tick the correct words."),
        FLAG,
        answers((("How many colours are there?", "<b>Three</b> colours: saffron, white and green."),
                 ("Which colour is at the top of the tiranga?", "<b>saffron</b>"),
                 ("Which colour is below the white colour?", "<b>green</b>"),
                 ("Which colour is above the green colour?", "<b>white</b>"),
                 ("Where is the Ashoka Chakra?", "<b>in the middle</b> (in the white band)"))),
        tip("Remember:", "the Ashoka Chakra is blue and has 24 spokes. We stand up straight when we sing the National Anthem.")))
    s.append(card(7, "Chhuk Chhuk goes our Train!", "7",
        do("\U0001F682", "Look at the train picture. The engine is in front. Count the bogies and answer."),
        pics(4, (("\U0001F682", "engine", "red, in front"), ("\U0001F683", "1 bogie", "white"),
                 ("\U0001F683", "red bogie", "has a child"), ("\U0001F683", "1 bogie", "white"))),
        answers((("How many bogies are there after the engine?", "<b>3</b> bogies."),
                 ("How many bogies are there before the red bogie?", "<b>1</b> bogie."),
                 ("Fill orange in the bogies after the red bogie.", "There is <b>1</b> bogie after the red bogie — colour it orange."),
                 ("Fill blue in the bogies before the red bogie.", "There is <b>1</b> bogie before the red bogie — colour it blue."))),
        tip("Before / after:", "“before” means in front of (towards the engine). “after” means behind.")))
    s.append(card(8, "Make a train and tell before / after", "8",
        do("\U0001F9D2", "Hold each other's shoulders to make a train. Each child tells who is before and who is after."),
        own("Say it like the rhyme: “No one is before me and Meera is after me.” Use your own friends' names."),
        tip("Sorting:", "Suwali put all the leaves in one group and the chalk pieces in another. Things that are the same go together — that is called a <b>group</b>.")))
    s.append(card(9, "Sorting buttons into groups", "9",
        do("\U0001F7E3", "Suwali sorted her buttons into groups. Think about why they go together, then sort them a new way."),
        own("You can group buttons by their <b>colour</b>, by their <b>size</b> (big / small), or by the number of <b>holes</b>. Draw your own groups."),
        tip("Project:", "arrange the class cupboard — put two things on the bottom rack and one thing on the top rack. Use position words as you do it.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 2 - What is Long? What is Round? (Shapes)
# ----------------------------------------------------------------------------
def ch2():
    s = []
    s.append(card(1, "Look Around — long and round", "10",
        do("\U0001F440", "Sit in a circle. Name one long thing and one round thing. Say a new thing each time."),
        pics(4, (("✏️", "pencil box", "long"), ("⚽", "ball", "round"),
                 ("\U0001F9B5", "legs", "long"), ("\U0001F600", "face", "round"))),
        tip("Long or round?", "<b>long</b> things are more in one direction (a stick, a pencil). <b>round</b> things are the same all around (a ball, a laddoo).")))
    s.append(card(2, "Draw round and long objects", "11",
        do("\U0001F58D️", "Draw round objects in the round box and long objects in the long box. Here are ideas."),
        pics(4, (("\U0001F34E", "apple", "round"), ("⚽", "ball", "round"),
                 ("✏️", "pencil", "long"), ("\U0001F96B", "chalk", "long"))),
        own("Round: ball, laddoo, orange, bangle. Long: pencil, stick, flute, spoon. Draw any you like.")))
    s.append(card(3, "Match objects of the same shape", "12",
        do("✏️", "Draw a line between two objects that have the same shape."),
        match([("\U0001F941", "Drum (long / round side)"), ("⚽", "Football (round)"),
               ("\U0001F4E6", "Open box (box shape)"), ("\U0001F9C1", "Laddoo on a plate (round)"),
               ("\U0001F383", "Party cap (cone)")],
              [("\U0001F56F️", "Candle (long / round side)"), ("\U0001F3D0", "Beach ball (round)"),
               ("\U0001F4D8", "Flat box (box shape)"), ("⚪", "Round sweet (round)"),
               ("\U0001F367", "Paper cone (cone)")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Check:", "drum – candle, football – beach ball, box – box, laddoo – round sweet, cap – cone.")))
    s.append(card(4, "Tick the matching shape", "12 and 13",
        do("✅", "Tick the object that has the same shape as the one named."),
        answers((("Same shape as a ball?", "<b>watermelon</b> (it is round like a ball)"),
                 ("Same shape as a cap?", "<b>paper cone</b> (both are cone-shaped)"),
                 ("Same shape as a glass?", "<b>water bottle</b> (both are long with a round side)"),
                 ("Same shape as a matchbox?", "<b>eraser box</b> (both are box / cuboid shaped)"))),
        tip("Shapes around us:", "ball & watermelon are round, cap & cone are pointed, glass & bottle roll, matchbox & eraser box have flat faces.")))
    s.append(card(5, "Rolling and sliding", "16",
        do("\U0001FA99", "In carrom the striker slides. Write R for things that roll and S for things that slide."),
        pics(3, (("⚽", "ball", "R – rolls"), ("\U0001FAA3", "box", "S – slides"),
                 ("\U0001FAE7", "bottle", "rolls"))),
        tip("Why?", "things with a <b>round</b> side <b>roll</b>. Things with only <b>flat</b> faces <b>slide</b>.")))
    s.append(card(6, "Roll, slide, or both?", "17",
        do("✅", "Find whether each object rolls, slides, or does both. Put a tick in the right box."),
        answers((("Football ⚽", "Rolls"),
                 ("Eraser box", "Slides"),
                 ("Book \U0001F4D8", "Slides"),
                 ("Orange \U0001F34A", "Rolls"),
                 ("Water bottle \U0001FAE7", "Rolls as well as slides"),
                 ("Paper cup", "Rolls as well as slides"),
                 ("Spoon \U0001F944", "Slides"),
                 ("Paper cone", "Rolls as well as slides"))),
        tip("Both:", "a bottle, a cup and a cone have a round side (so they roll) and a flat end (so they slide).")))
    return s


# ----------------------------------------------------------------------------
# Chapter 3 - Mango Treat (Numbers 1 to 9)
# ----------------------------------------------------------------------------
def ch3():
    s = []
    s.append(card(1, "The Mango Treat story — one more", "18 and 19",
        do("\U0001F96D", "A squirrel eats a mango. One more bird joins each time. Count as they join."),
        pics(5, (("\U0001F43F️", "1", "squirrel"), ("\U0001F426", "2"), ("\U0001F426", "3"),
                 ("\U0001F426", "4"), ("\U0001F426", "5"),
                 ("\U0001F426", "6"), ("\U0001F426", "7"), ("\U0001F426", "8"), ("\U0001F426", "9"))),
        answers((("How many were eating in the beginning?", "<b>1</b> (only the squirrel)."),
                 ("How many joined each time?", "<b>1 more</b> each time."),
                 ("What is 1 more than 1, 2, 3 ... up to 9?", "1 more than 1 is 2, 1 more than 2 is 3, ... 1 more than 8 is <b>9</b>."),
                 ("How many ate the mango at the end?", "<b>9</b> birds and animals."))),
        tip("Counting on:", "each number is just <b>one more</b> than the number before it.")))
    s.append(card(2, "Match numbers with fingers and dots", "20 and 21",
        do("✋", "Show numbers on your fingers. Match the number of birds to the same number of fingers, and fingers to dots."),
        pics(5, (("☝️", "1"), ("✌️", "2"), ("\U0001F91F", "3"),
                 ("\U0001F590️", "4"), ("✋", "5"))),
        tip("Many ways:", "you can show the same number in different ways on your hands. 3 can be any three fingers.")))
    s.append(card(3, "More, less and equal", "23 and 24",
        do("⚖️", "Match each child to one object. Then tell if the objects are more than, less than, or the same as the children."),
        pairs((("\U0001F9D2", "More objects than children?", "Some children will not get one — there are extra objects."),
               ("\U0001F381", "Less objects than children?", "Some children will be left out — there are not enough."),
               ("\U0001F91D", "Same (equal) number?", "Every child gets exactly one — none left over."))),
        tip("Share:", "when there are more children than things, we <b>share</b>. This is the idea of Ekta Diwas (31 October) — staying united.")))
    s.append(card(4, "Numbers 1, 2, 3 ... Go!", "25, 26 and 27",
        do("✏️", "Look at the big picture. Circle the objects that are one, two, three ... up to nine, and write the number."),
        pics(3, (("1️⃣", "one"), ("2️⃣", "two"), ("3️⃣", "three"),
                 ("4️⃣", "four"), ("5️⃣", "five"), ("6️⃣", "six"),
                 ("7️⃣", "seven"), ("8️⃣", "eight"), ("9️⃣", "nine"))),
        tip("Did you know?", "the group of <b>seven</b> stars in the night sky is called Saptarshi (the Big Dipper).")))
    s.append(card(5, "Count, colour and match", "28",
        do("\U0001F58D️", "Count and colour exactly the right number. Then match each group to its number."),
        answers((("Colour 8 stars.", "Colour any <b>8</b> stars."),
                 ("Colour 5 flowers.", "Colour any <b>5</b> flowers."),
                 ("Colour 6 balls.", "Colour any <b>6</b> balls."))),
        tip("Count and match:", "count the things in each group, then join the group to the matching number (3, 5 or 7).")))
    s.append(card(6, "Order and missing numbers", "29 and 30",
        do("\U0001F522", "Join the numbers 1 to 9 in order. Then put the shuffled cards smallest to largest, and fill the cat's missing numbers."),
        answers((("Smallest to largest (one example).", "<b>1, 2, 3, 4, 5, 6, 7, 8, 9</b>"),
                 ("___, 5, 6, ___, 8", "<b>4</b>, 5, 6, <b>7</b>, 8"),
                 ("___, 2, ___, 4, 5", "<b>1</b>, 2, <b>3</b>, 4, 5"),
                 ("5, ___, ___, ___, 9", "5, <b>6</b>, <b>7</b>, <b>8</b>, 9"),
                 ("3, ___, ___, 6, ___", "3, <b>4</b>, <b>5</b>, 6, <b>7</b>"))),
        tip("Tip:", "to fill a missing number, say the counting order and find the number that fits between its neighbours.")))
    s.append(card(7, "Count the pictures", "31",
        do("\U0001F50D", "Count carefully and write the number."),
        answers((("How many yellow boxes are there?", "On the front face there are <b>7</b> yellow boxes (and 5 blue). With the yellow box on the side, that makes <b>8</b> yellow in all — count them with your finger."),
                 ("How many jamuns are there?", "<b>8</b> jamuns (4 in the top row and 4 in the bottom row)."),
                 ("How many sheep are in the picture?", "<b>7</b> sheep."))),
        tip("Count once:", "touch each thing as you count so you do not count it twice or miss one.")))
    s.append(card(8, "Fruit, umbrella and cup puzzles", "32",
        do("⭕", "Count each group, then answer."),
        answers((("Which two groups together have 8 fruits?", "The <b>2 red apples</b> and the <b>6 green guavas</b> (2 + 6 = 8). Encircle them."),
                 ("Which two groups together have 7 umbrellas?", "The group of <b>3</b> and the group of <b>4</b> (3 + 4 = 7). Encircle them."),
                 ("Which are less in number — cups or spoons?", "<b>Spoons</b> are less. There are 7 cups and only 5 spoons."))),
        own("Draw any 4 fruits of your choice in the box.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 4 - Making 10 (Numbers 10 to 20)
# ----------------------------------------------------------------------------
def ch4():
    s = []
    s.append(card(1, "Dotty Bug and her dots", "33 and 34",
        do("\U0001F41E", "A ladybug has dots on her body. Count the dots and write the number on each bug."),
        pics(5, (("1️⃣", "1 dot"), ("2️⃣", "2 dots"), ("3️⃣", "3 dots"),
                 ("4️⃣", "4 dots"), ("5️⃣", "5 dots"))),
        tip("Fast counting:", "with practice you can see a dot pattern and say the number without counting. This is called subitising.")))
    s.append(card(2, "Vanishing Buttons — meet zero", "35 and 36",
        do("0️⃣", "Gola monkey's shirt has 4 buttons. One pops off each time he eats too many bananas. Count down."),
        pics(5, (("\U0001F7E4\U0001F7E4\U0001F7E4\U0001F7E4", "4", "four"), ("\U0001F7E4\U0001F7E4\U0001F7E4", "3", "three"),
                 ("\U0001F7E4\U0001F7E4", "2", "two"), ("\U0001F7E4", "1", "one"), ("\U0001F6AB", "0", "zero"))),
        answers((("Birds on the branch (4 pictures).", "<b>3</b>, then <b>2</b>, then <b>1</b>, then <b>0</b> birds."),
                 ("How many suns do you see at night?", "<b>0</b> (zero) — there is no sun at night."),
                 ("How many moons do you see at noon?", "<b>0</b> (zero) — there is no moon at noon."))),
        tip("Zero:", "when nothing is left, the number is <b>0</b>. Zero is a number too.")))
    s.append(card(3, "Making 10", "37 and 38",
        do("\U0001F9EE", "It is Aastha's tenth birthday. 9 and 1 more makes 10. Count the objects and make strings and frames of 10."),
        pics(3, (("\U0001F4FF", "beads"), ("\U0001F9C1", "laddoos"), ("\U0001F58D️", "crayons"),
                 ("\U0001F34C", "bananas"), ("\U0001F343", "leaves"), ("\U0001FA94", "diyas"))),
        tip("9 and 1:", "9 and 1 more makes <b>10</b>. Draw more beads or buttons until each string or ten-frame has exactly 10.")))
    s.append(card(4, "Number pairs of 5 and 10", "39 and 40",
        do("✋", "Show some fingers, your friend shows the rest to make 5, then 10. Write the pairs."),
        answers((("Pairs that make 5", "1 and 4, 2 and 3, 3 and 2, 4 and 1, 5 and 0."),
                 ("Pairs that make 10", "1 and 9, 2 and 8, 3 and 7, 4 and 6, 5 and 5, 6 and 4, 7 and 3, 8 and 2, 9 and 1."))),
        tip("Handy ten:", "both your hands have 10 fingers. If some are up, the folded ones make the pair of 10.")))
    s.append(card(5, "Counting up to 20", "41, 42 and 43",
        do("\U0001F9FA", "A box holds 10 oranges. 10 and some more makes the teen numbers. Read them."),
        pics(5, (("\U0001F51F", "10 ten"), ("", "11 eleven"), ("", "12 twelve"), ("", "13 thirteen"), ("", "14 fourteen"),
                 ("", "15 fifteen"), ("", "16 sixteen"), ("", "17 seventeen"), ("", "18 eighteen"),
                 ("", "19 nineteen"), ("", "20 twenty"))),
        tip("Ten and more:", "10 and 1 is 11, 10 and 2 is 12 ... 10 and 9 is 19, and 10 and 10 is <b>20</b>.")))
    s.append(card(6, "Count, colour and sequence", "44",
        do("✏️", "Count the ten-frames, colour them, and write the numbers in order."),
        answers((("Colour the ten-frames to show 14, 19, 16.", "Fill 1 ten and 4 ones for 14; 1 ten and 9 ones for 19; 1 ten and 6 ones for 16."),
                 ("Write the numbers in sequence.", "1, 2, <b>3</b>, 4, 5, 6, 7, 8, 9, ... up to 20 — fill the gaps in counting order."))),
        tip("Group of ten:", "to count past ten, make one group of 10 first, then count the ones left over.")))
    s.append(card(7, "Encircle a group of ten and match", "45",
        do("⭕", "Encircle a group of ten in each picture, then match it to the correct number."),
        match([("\U0001F33C", "Flowers"), ("\U0001F4FF", "Beads string"),
               ("\U0001F534", "Red buttons"), ("\U0001F343", "Leaves on a branch")],
              [("", "10"), ("", "16"), ("", "20"), ("", "17")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Check:", "flowers → 10, beads → 16, buttons → 20, leaves → 17. Circle ten first, then count the rest.")))
    s.append(card(8, "Smallest, biggest and order", "46",
        do("⭕", "Circle the smallest or biggest number, fill the hidden numbers, and write in order."),
        answers((("Circle the smallest: (i) 8, 12, 6", "<b>6</b>"),
                 ("Circle the smallest: (ii) 14, 11, 19", "<b>11</b>"),
                 ("Circle the biggest: (i) 16, 19, 11", "<b>19</b>"),
                 ("Circle the biggest: (ii) 11, 17, 9", "<b>17</b>"),
                 ("Hidden under the paw", "(i) <b>14</b>, 15, 16, <b>17</b>, 18 &nbsp; (ii) <b>11</b>, 12, <b>13</b>, 14, 15 &nbsp; (iii) 15, <b>16</b>, <b>17</b>, <b>18</b>, 19 &nbsp; (iv) 13, <b>14</b>, 15, <b>16</b>, <b>17</b>"),
                 ("Biggest to smallest: 11, 3, 16, 20, 13, 9", "<b>20, 16, 13, 11, 9, 3</b>"))),
        tip("Bigger number:", "15 is bigger than 11 because it is 4 more than 11.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 5 - How Many? (Addition and Subtraction, single digit)
# ----------------------------------------------------------------------------
def ch5():
    s = []
    s.append(card(1, "Tell how many altogether", "49 and 50",
        do("➕", "Put the two groups together and count. “Make” is +, “altogether” is =."),
        answers((("4 children and 2 children", "4 + 2 = <b>6</b>"),
                 ("3 tops and 1 top", "3 + 1 = <b>4</b>"),
                 ("3 ants and 2 ants", "3 + 2 = <b>5</b>"),
                 ("4 pencils and 3 pencils", "4 + 3 = <b>7</b>"),
                 ("6 balls and 2 balls", "6 + 2 = <b>8</b>"),
                 ("7 and 1", "7 + 1 = <b>8</b>"))),
        tip("Fingers and feet:", "both hands and both feet together have 10 + 10 = <b>20</b> fingers and toes.")))
    s.append(card(2, "Count and add the fingers", "51",
        do("✋", "Count the fingers on both hands and write the total."),
        answers((("4 + 3", "<b>7</b>"), ("3 + 2", "<b>5</b>"), ("5 + 3", "<b>8</b>"),
                 ("4 + 0", "<b>4</b>"), ("4 + 4", "<b>8</b>"))),
        tip("Add zero:", "4 + 0 = 4. Adding zero does not change the number.")))
    s.append(card(3, "Beads, string and hopping", "53 and 54",
        do("\U0001F4FF", "Colour the beads and hop on the strip. Write the sum."),
        answers((("3 + 4", "<b>7</b>"), ("4 + 2", "<b>6</b>"), ("5 + 4", "<b>9</b>"),
                 ("2 + 7", "<b>9</b>"), ("7 + 3", "<b>10</b>"),
                 ("4 + 2", "<b>6</b>"), ("3 + 2", "<b>5</b>"), ("5 + 3", "<b>8</b>"), ("6 + 3", "<b>9</b>"))),
        tip("Hop to add:", "start on the first number and hop forward as many steps as the second number.")))
    s.append(card(4, "Add in your own way", "55 and 56",
        do("\U0001F9E0", "Abdul and Rihana add in two ways. Help them find the sum."),
        answers((("2 + 3", "<b>5</b>"), ("5 + 1", "<b>6</b>"), ("3 + 3", "<b>6</b>"), ("9 + 1", "<b>10</b>"))),
        tip("Number pairs:", "8 = 5+3 = 7+1 = 2+6 = 3+5. &nbsp; 7 = 5+2 = 6+1 = 3+4. &nbsp; 9 = 1+8 = 2+7 = 3+6 = 5+4.")))
    s.append(card(5, "Add and match", "56",
        do("✏️", "Work out each sum and join it to its answer."),
        answers((("1 + 4 and 3 + 2", "both make <b>5</b>"),
                 ("4 + 2 and 0 + 6", "both make <b>6</b>"),
                 ("6 + 3 and 5 + 4", "both make <b>9</b>"),
                 ("3 + 4 and 5 + 2", "both make <b>7</b>"))),
        tip("Many ways to a number:", "different sums can give the same answer.")))
    s.append(card(6, "Addition stories", "57",
        do("\U0001F41A", "Read each story and add."),
        answers((("Raghav has 4 shells, Sarita has 5 shells. Altogether?", "4 + 5 = <b>9</b> shells"),
                 ("Ranjeet has 3 marbles, Meenakshi has 6. In total?", "3 + 6 = <b>9</b> marbles"),
                 ("3 coconuts in one bag, 4 in another. In all?", "3 + 4 = <b>7</b> coconuts"))),
        tip("Konark magic square:", "write 1, 2 and 3 so each line adds up to 6, for example 1 + 2 + 3 = 6.")))
    s.append(card(7, "How many are left?", "60 and 61",
        do("➖", "When some go away, we take away (subtract). Count what is left."),
        answers((("6 frogs, 2 jumped away", "6 − 2 = <b>4</b> left"),
                 ("7 balloons, 2 flew away", "7 − 2 = <b>5</b> left"),
                 ("9 bananas, 6 taken away", "9 − 6 = <b>3</b> left"),
                 ("7 ladoos, 4 eaten", "7 − 4 = <b>3</b> left"),
                 ("Manisha: 9 bananas, ate 3", "9 − 3 = <b>6</b> left"),
                 ("8 butterflies, 5 flew away", "8 − 5 = <b>3</b> left"))),
        tip("Take away:", "subtraction tells how many are left when some go away.")))
    s.append(card(8, "Hidden dots and hopping back", "62 and 63",
        do("\U0001F91A", "Hide some of 10 dots and find the hidden ones. Then hop backwards to subtract."),
        answers((("10 dots, how many hidden if 10 visible?", "0 hidden (all visible)."),
                 ("Jump 3 back from 9", "9 − 3 = <b>6</b>"),
                 ("Jump 4 back from 7", "7 − 4 = <b>3</b>"),
                 ("8 − 2, 7 − 3, 9 − 5", "<b>6</b>, <b>4</b>, <b>4</b>"),
                 ("6 − 3, 5 − 1, 4 − 2", "<b>3</b>, <b>4</b>, <b>2</b>"))),
        tip("Hop back:", "to subtract, start on the bigger number and hop backwards.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 6 - Vegetable Farm (Addition and Subtraction up to 20)
# ----------------------------------------------------------------------------
def ch6():
    s = []
    s.append(card(1, "Rumi and Shami's baskets", "65",
        do("\U0001F345", "Add the vegetables from both baskets."),
        answers((("7 tomatoes and 5 tomatoes", "7 + 5 = <b>12</b> tomatoes"),
                 ("9 carrots and 4 carrots", "9 + 4 = <b>13</b> carrots"),
                 ("8 radishes and 8 radishes", "8 + 8 = <b>16</b> radishes"))),
        tip("Counting on:", "hold the bigger number in your head and count on the smaller one: 7 ... 8, 9, 10, 11, 12.")))
    s.append(card(2, "Add on the ginladi (bead line)", "66 and 67",
        do("\U0001F4FF", "Count the first number, then count on the rest. Write the sum."),
        answers((("13 + 4", "<b>17</b>"), ("14 + 5", "<b>19</b>"), ("6 + 8", "<b>14</b>"),
                 ("5 + 7", "<b>12</b>"), ("8 + 5", "<b>13</b>"), ("13 + 3", "<b>16</b>"),
                 ("2 + 16", "<b>18</b>"), ("4 + 12", "<b>16</b>"))),
        tip("Tip:", "it is easier to count on from the bigger number: for 6 + 8 start at 8 and count on 6.")))
    s.append(card(3, "Add in your own way", "67 and 68",
        do("\U0001F9E0", "Help Sapna, Aman and Sheena add. One way is to break a number into tens and ones."),
        answers((("Sapna: 12 coloured pencils and 6 more", "12 + 6 = <b>18</b> pencils"),
                 ("Aman: 8 laddoos and 6 more", "8 + 6 = <b>14</b> laddoos"),
                 ("Sheena: 12 bangles and 6 more", "12 + 6 = <b>18</b> bangles"))),
        tip("Break it up:", "12 + 6 = 10 + 2 + 6 = 10 + 8 = <b>18</b>.")))
    s.append(card(4, "Subtraction up to 20", "69",
        do("➖", "Take away and write what is left."),
        answers((("16 − 4", "<b>12</b>"), ("12 − 5", "<b>7</b>"), ("14 − 7", "<b>7</b>"),
                 ("16 − 6", "<b>10</b>"), ("15 − 5", "<b>10</b>"), ("15 − 0", "<b>15</b>"),
                 ("17 − 9", "<b>8</b>"), ("13 − 3", "<b>10</b>"))),
        tip("Take away zero:", "15 − 0 = 15. Taking away nothing leaves the number the same.")))
    s.append(card(5, "Add, subtract and match", "70",
        do("\U0001F501", "Different jumps can reach the same place. Match the ones that are equal."),
        answers((("8 + 7 and 18 − 3", "both make <b>15</b>"),
                 ("9 + 9 and 18 − 0 and 16 + 1 …", "9 + 9 = <b>18</b>, 18 − 0 = <b>18</b>"),
                 ("10 + 2 and 15 − 3", "both make <b>12</b>"),
                 ("17 − 2 and 15", "both are <b>15</b>"),
                 ("11 + 3 and 16 − 2", "both make <b>14</b>"),
                 ("16 + 1 and 18 − 1", "both make <b>17</b>"))),
        tip("Same place:", "adding forward or jumping back can land on the same number.")))
    s.append(card(6, "Problem stories", "71",
        do("\U0001FA94", "Read each story and write the answer in the box."),
        answers((("Potter: 9 diyas, sold 5, made 7 more.", "9 − 5 + 7 = 4 + 7 = <b>11</b> diyas"),
                 ("Bus: 6 get in, then 8 more, then 7 get down.", "6 + 8 − 7 = 14 − 7 = <b>7</b> children"),
                 ("18 seats, 9 children sitting. How many more can sit?", "18 − 9 = <b>9</b> more"),
                 ("Kuljeet had 14 toffees, left with 6. How many shared?", "14 − 6 = <b>8</b> toffees"),
                 ("Raman had 12 bananas, left with 5. How many eaten?", "12 − 5 = <b>7</b> bananas"))),
        tip("Read slowly:", "find what joins (add) and what goes away (subtract) before you solve.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 7 - Lina's Family (Measurement)
# ----------------------------------------------------------------------------
def ch7():
    s = []
    s.append(card(1, "Tall and short in Lina's family", "72 and 73",
        do("\U0001F46A", "Look at the family get-together. Compare how tall each person is."),
        answers((("Circle the tallest member.", "The <b>grandfather</b> is the tallest (Lina only looks tall because she stands on a stool)."),
                 ("Draw a cap on the shortest member.", "The <b>youngest child / baby</b> is the shortest."),
                 ("Who is taller than Lina's mother but shorter than her father?", "Someone of middle height, such as an <b>uncle or aunt</b> — compare heights in your picture."))),
        own("Who is the tallest and shortest in YOUR family? Who is the tallest child in your class? These are your own answers.")))
    s.append(card(2, "Near and far", "74",
        do("\U0001F3E0", "Lina's hut is in a hilly place. Circle near or far."),
        tip("Amazing fact:", "the <b>Statue of Unity</b> in Gujarat (Sardar Vallabhbhai Patel) is the tallest statue in the world."),
        own("Look at your own picture to answer near / far for the shop, school, bus and houses — it depends on where each one is drawn.")))
    s.append(card(3, "Longest, shortest, thickest, thinnest", "75",
        do("✅", "Tick the right one in each pair."),
        answers((("Tick the longest.", "the object that stretches the farthest from end to end."),
                 ("Tick the shortest.", "the object that is the least long."),
                 ("Tick the thickest.", "the widest / fattest object."),
                 ("Tick the thinnest.", "the narrowest / slimmest object."))),
        tip("Compare:", "put two things side by side with their ends in a line, then see which is longer, shorter, thicker or thinner.")))
    s.append(card(4, "Measuring with handspan and footspan", "76 to 78",
        do("✋", "Use your handspan for small things and your footspan for long distances."),
        own("My table is ___ handspans, my bag is ___ handspans, my arm is ___ handspans. Measure and write YOUR own numbers — everyone's handspan is a little different."),
        tip("Guess first:", "guess the length, then measure. Use a <b>handspan</b> for a book or pencil, and <b>fingers</b> for very small things.")))
    s.append(card(5, "Heavy and light", "79 and 80",
        do("⚖️", "Tick or colour the heavier or lighter object."),
        answers((("Tick the heavier object.", "the one that is harder to lift (for example an elephant is heavier than a mouse)."),
                 ("Tick the lighter object.", "the one that is easy to lift (for example a feather is lighter than a stone)."))),
        own("Who is heavier — you or your friend? Find out by using a see-saw or a weighing machine. This is your own answer.")))
    s.append(card(6, "How much water? (holds more / less)", "81 and 82",
        do("\U0001F4A7", "Fill the bucket with a jug, a glass and a bowl. Count and compare."),
        answers((("Which holds more water?", "The <b>bigger</b> container holds more water."),
                 ("Water for brushing teeth", "a <b>mug</b> full is enough"),
                 ("Water for bathing", "a <b>bucket</b> full"),
                 ("Water for 2 glasses of lemon water", "a <b>jug</b> of water"),
                 ("Water for watering a plant", "a <b>mug</b> of water"))),
        tip("Save water:", "use a bucket for bathing, not a running shower. Close the tap when you are not using it — water is precious.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 8 - Fun with Numbers (Numbers 21 to 99)
# ----------------------------------------------------------------------------
def ch8():
    s = []
    s.append(card(1, "Packing oranges — 21 to 30", "84, 85 and 86",
        do("\U0001F9FA", "Each box holds 10 oranges. 2 tens and some ones make the twenties. Read and write 21 to 30."),
        pics(5, (("", "21 twenty one"), ("", "22 twenty two"), ("", "23 twenty three"),
                 ("", "24 twenty four"), ("", "25 twenty five"),
                 ("", "26 twenty six"), ("", "27 twenty seven"), ("", "28 twenty eight"),
                 ("", "29 twenty nine"), ("", "30 thirty"))),
        tip("Tens and ones:", "23 is <b>2 tens and 3 ones</b>. The 2 boxes of oranges are the tens.")))
    s.append(card(2, "Numbers 31 to 50", "87 and 88",
        do("\U0001F522", "Count the flowers and neem daatun. Read and write the numbers 31 to 50."),
        pics(5, (("", "31"), ("", "35"), ("", "40"), ("", "45"), ("", "50"))),
        tip("Thirty, forty, fifty:", "after 39 comes 40 (forty), after 49 comes 50 (fifty).")))
    s.append(card(3, "Count, write and tens-frames", "89",
        do("✏️", "Count the groups of ten and the ones, then write the number and fill the ten-frames."),
        answers((("Fill a ten-frame for 29", "fill <b>2 tens</b> and <b>9 ones</b>"),
                 ("Fill a ten-frame for 41", "fill <b>4 tens</b> and <b>1 one</b>"),
                 ("Fill a ten-frame for 30", "fill <b>3 tens</b> and 0 ones"))),
        tip("Count tens first:", "count full groups of ten, then the loose ones. 4 tens and 1 one is 41.")))
    s.append(card(4, "Fill the missing numbers (milestones)", "90",
        do("\U0001F6E3️", "The milestones go in counting order. Fill the numbers that are missing."),
        answers((("Between 46 and 42", "45, 44, 43"),
                 ("Between 42 and 39", "41, 40"),
                 ("Between 39 and 34", "38, 37, 36, 35"))),
        tip("In order:", "each milestone is one less than the one before it as the road goes up. Fill the number that fits between its neighbours.")))
    s.append(card(5, "Numbers 51 to 100", "91, 92 and 93",
        do("\U0001FA9E", "Count the mirrors in the design. Read and write the numbers all the way to 100."),
        pics(5, (("", "51 fifty one"), ("", "60 sixty"), ("", "70 seventy"), ("", "80 eighty"),
                 ("", "90 ninety"), ("", "99 ninety nine"), ("", "100 hundred"))),
        tip("Hundred:", "after 99 comes <b>100</b> (hundred), which is 10 tens.")))
    s.append(card(6, "Slide and ladder — fill the grid", "95",
        do("\U0001F3B2", "Fill the missing numbers from 1 to 100 so each row counts up by ones and each column by tens."),
        tip("How to fill:", "go <b>across</b> a row adding 1 (41, 42, 43 ...). Go <b>down</b> a column adding 10 (41, 51, 61 ...). Use the numbers already there as a guide.")))
    s.append(card(7, "Warli painting picture talk", "96 and 97",
        do("\U0001F5E3️", "Look at the Warli painting and talk about it."),
        answers((("What is the special name of this painting?", "It is a <b>Warli</b> painting."),
                 ("Which part of India is famous for Warli art?", "<b>Maharashtra</b> is famous for Warli painting."))),
        own("How many houses and people do you see? Count them in your book — and make your own Warli drawing with lines, dots and triangles.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 9 - Utsav (Patterns)
# ----------------------------------------------------------------------------
def ch9():
    s = []
    s.append(card(1, "Patterns in our festivals", "98 and 99",
        do("\U0001F387", "Festivals like Makar Sankranti, Pongal, Bihu and Lohri are full of shapes and patterns. Look for things that repeat."),
        own("Find the repeating shapes, colours and designs in the festival picture and talk about them with your friends."),
        tip("What is a pattern?", "a pattern is something that <b>repeats</b> again and again in the same order.")))
    s.append(card(2, "Extend the patterns", "100",
        do("✏️", "Find the part that repeats (the unit), then draw what comes next."),
        answers((("A. pebble, stick, pebble, stick ...", "next: <b>pebble, stick</b> (unit = pebble, stick)"),
                 ("B. leaf, leaf, flower, leaf, leaf ...", "next: <b>flower</b>, then leaf, leaf, flower (unit = leaf, leaf, flower)"),
                 ("C. diya, candle, diya, candle ...", "next: <b>diya, candle</b> (unit = diya, candle)"),
                 ("D. star, star, beads, star, star ...", "next: <b>beads</b>, then star, star, beads (unit = star, star, beads)"),
                 ("E. flags: orange, blue, orange, blue ...", "colour the next flags <b>orange, blue, orange, blue</b>"),
                 ("G / H. plate: disc, stick ... / tomato, cucumber ...", "continue the same repeat: disc, stick, disc, stick / tomato, cucumber, tomato, cucumber"))),
        tip("Trick:", "say the pattern out loud. The part you keep repeating is the unit. Draw the unit again.")))
    s.append(card(3, "Extend by colouring", "102",
        do("\U0001F58D️", "Look at the colour pattern and carry it on. For example, after pink comes the next colour of the repeat."),
        own("Carry the colours on in the same order. Also make your own pattern using your thumb and finger prints."),
        tip("Colour patterns:", "colours can repeat too, like red, blue, red, blue, red, blue ...")))
    s.append(card(4, "Number patterns — fill the missing numbers", "103",
        do("\U0001F522", "Study how each number pattern grows, then fill the blanks."),
        answers((("Flags: 1, 3, 5, 7, __, 11, __", "9 and 13 &nbsp;(add 2 each time: odd numbers)"),
                 ("Caterpillar: 22, 21, 20, __, __, 17, 16", "19 and 18 &nbsp;(count back by 1)"),
                 ("Train: 20, 30, __, 50, __", "40 and 60 &nbsp;(add 10 each time)"),
                 ("Beads: 11, 22, 33, __, __, 66, __", "44, 55 and 77 &nbsp;(add 11 each time)"),
                 ("Lily pads: 5, 10, __, 20, __", "15 and 25 &nbsp;(add 5 each time)"),
                 ("Flowers: 2, 5, 8, 11, __, __, __", "14, 17 and 20 &nbsp;(add 3 each time)"))),
        tip("Find the jump:", "see how much the pattern adds (or takes away) each step, then keep using the same jump.")))
    s.append(card(5, "Complete the kolam", "103 and 104",
        do("\U0001F3A8", "Help finish the kolam (rangoli) so both sides look the same."),
        own("A kolam is the same on both sides. Copy the dots and lines to complete it, then make your own pattern with pebbles, leaves or bangles.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 10 - How do I Spend my Day? (Time)
# ----------------------------------------------------------------------------
def ch10():
    s = []
    s.append(card(1, "Pihu's day — morning to night", "105 and 106",
        do("\U0001F31E", "Pihu tells her daily routine. The sky tells the time of day."),
        steps((("\U0001F305", "Morning: get up, yoga, brush, bath, breakfast, school."),
               ("☀️", "Afternoon: wash hands and have lunch with friends."),
               ("\U0001F307", "Evening: play, then study."),
               ("\U0001F319", "Night: dinner, a story, and sleep.")), arrows=False),
        tip("Sky clues:", "sun rising = morning, sun high = afternoon, sun setting = evening, moon and stars = night.")))
    s.append(card(2, "Tick the activities", "107",
        do("✅", "Tick what you do in the morning and at night."),
        own("Morning: get up, brush teeth, take a bath, do yoga, eat breakfast, go to school. Night: eat dinner, read a story, sleep. Tick the ones that are true for you."),
        tip("Talk:", "when do you brush your teeth? When do you take a bath? Tell your own routine.")))
    s.append(card(3, "Which takes longer?", "108",
        do("\U0001F58D️", "Colour the activity that usually takes a longer time."),
        answers((("A. Cooking food OR eating a bite", "Colour <b>cooking food</b> — it takes longer than eating a quick bite."),
                 ("B. Filling a bottle OR filling a big water tank", "Colour the <b>big water tank</b> — it takes longer to fill than a small bottle."))),
        tip("Guess the time:", "sunrise = morning, bright sun = afternoon, orange sky = evening, stars = night.")))
    s.append(card(4, "Match objects to the season", "109 and 110",
        do("\U0001F33B", "Match the things to the right season."),
        match([("\U0001F366", "Ice cream, cold drink, beach ball, sun"),
               ("\U0001F9E3", "Cap, socks, scarf, hot tea, soup"),
               ("\U0001F438", "Frog, umbrella, rain, pakoras, jalebi"),
               ("\U0001F98B", "Flowers, butterfly, bee, cherries, sprout")],
              [("", "Summer"), ("", "Winter"), ("", "Monsoon"), ("", "Spring")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Four seasons:", "Summer is hot, Winter is cold, Monsoon is rainy, Spring is full of flowers.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 11 - How Many Times? (Multiplication)
# ----------------------------------------------------------------------------
def ch11():
    s = []
    s.append(card(1, "A visit to the amusement park", "111 and 112",
        do("\U0001F3A0", "Equal groups join again and again. Add the equal groups to find how many in all."),
        answers((("Horse swing: 2 + 2 + 2 + 2", "= <b>8</b> &nbsp;(4 times 2 = 8)"),
                 ("Toy train, 3 bogies: 3 + 3 + 3", "= <b>9</b> &nbsp;(3 times 3 = 9)"),
                 ("Jalebi, 6 plates of 3: 3 + 3 + 3 + 3 + 3 + 3", "= <b>18</b> &nbsp;(6 times 3 = 18)"),
                 ("Big wheel, 5 cabins of 4: 4 + 4 + 4 + 4 + 4", "= <b>20</b> &nbsp;(5 times 4 = 20)"))),
        tip("How many times:", "adding the same number again and again is counting “how many times.” 4 times 2 means 2 taken 4 times.")))
    s.append(card(2, "Travelling in the bus", "113",
        do("\U0001F68C", "Equal groups again — add to find the total."),
        answers((("9 rows of 2: 2 added 9 times", "9 times 2 = <b>18</b> people"),
                 ("4 crates of 5 bottles: 5 + 5 + 5 + 5", "4 times 5 = <b>20</b> bottles"))),
        tip("Groups of:", "4 crates with 5 bottles each is 4 groups of 5 = 20.")))
    s.append(card(3, "At Cheenu's shop", "114",
        do("\U0001F6D2", "Find the total of each item by adding the equal groups."),
        answers((("5 packs of 3 pencils", "5 times 3 = <b>15</b> pencils"),
                 ("3 groups of 3 apples", "3 times 3 = <b>9</b> apples"),
                 ("4 packs of 2 erasers", "4 times 2 = <b>8</b> erasers"))),
        tip("Project:", "a cycle has 2 wheels. If you have 3 cycles, that is 3 times 2 = 6 wheels.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 12 - How Much Can We Spend? (Money)
# ----------------------------------------------------------------------------
def ch12():
    s = []
    s.append(card(1, "Coins and notes", "115",
        do("\U0001FA99", "Look at the coins and notes and write how much each one is worth."),
        answers((("Coins", "%s1, %s2, %s5, %s10" % (R, R, R, R)),
                 ("Notes", "%s10, %s20, %s50, %s100" % (R, R, R, R)))),
        tip("Rupees:", "we count money in rupees (%s). A %s5 coin is worth the same as five %s1 coins." % (R, R, R))))
    s.append(card(2, "Rahim Kaka — the toy seller", "116",
        do("\U0001F9F8", "The toys cost: flute (been) %s10, car %s14, elephant %s15, ball %s20. Now answer." % (R, R, R, R)),
        answers((("A ball costs %s20. How many %s5 coins for it?" % (R, R), "<b>4</b> coins of %s5 (4 &times; 5 = 20). And <b>2</b> notes of %s10." % (R, R)),
                 ("Which toy can you buy for %s10?" % R, "the <b>flute (been)</b>, which costs %s10." % R),
                 ("Which toy can you buy for %s20?" % R, "the <b>ball</b>, which costs %s20." % R),
                 ("Car is %s14, Riya has %s10. How much more?" % (R, R), "%s14 − %s10 = <b>%s4</b> more." % (R, R, R)),
                 ("Riya and Sahil have %s30 together. What can they buy?" % R, "for example the <b>ball (%s20) and the flute (%s10)</b> — that is exactly %s30." % (R, R, R)))),
        tip("Count the cost:", "add the prices of the toys and check it is not more than the money you have.")))
    s.append(card(3, "Find the total amount", "117",
        do("✅", "Add up the coins and notes, then tick the correct total."),
        answers((("%s1 + %s1 + %s5" % (R, R, R), "= <b>%s7</b> &nbsp;(tick 7)" % R),
                 ("%s10 + %s1 + %s1 + %s1" % (R, R, R, R), "= <b>%s13</b> &nbsp;(tick 13)" % R),
                 ("%s5 + %s5 + %s5 + %s2 + %s2" % (R, R, R, R, R), "= <b>%s19</b> &nbsp;(tick 19)" % R))),
        tip("Add in steps:", "add the big coins and notes first, then the small ones.")))
    s.append(card(4, "Match the same amount", "118 and 119",
        do("✏️", "Work out each amount and join the two groups that are equal."),
        answers((("%s5 + %s10" % (R, R), "= %s15, matches <b>%s5 + %s5 + %s5</b>" % (R, R, R, R)),
                 ("%s5 + %s2" % (R, R), "= %s7, matches <b>%s1 + %s1 + %s5</b>" % (R, R, R, R)),
                 ("%s5 + %s5 + %s2" % (R, R, R), "= %s12, matches <b>%s10 + %s2</b>" % (R, R, R))),),
        tip("Saving:", "saving money is a good habit. You can make your own <b>gullak</b> (money box) from a spare box.")))
    return s


# ----------------------------------------------------------------------------
# Chapter 13 - So Many Toys (Data Handling)
# ----------------------------------------------------------------------------
def ch13():
    s = []
    s.append(card(1, "Count the toys in the shop", "120",
        do("\U0001F9F8", "Count each kind of toy, write the number, then compare using more than / less than / equal to."),
        pics(4, (("\U0001F9F8", "Teddy bears", "3"), ("\U0001FA86", "Dolls", "5"),
                 ("\U0001F697", "Cars", "2"), ("\U0001F418", "Elephants", "4"))),
        answers((("The number of dolls (5) is ___ the number of cars (2).", "<b>more than</b>"),
                 ("The number of elephants (4) is ___ the number of dolls (5).", "<b>less than</b>"),
                 ("The number of teddy bears (3) is ___ the number of elephants (4).", "<b>less than</b>"),
                 ("The number of cars (2) is ___ the number of teddy bears (3).", "<b>less than</b>"))),
        tip("Count first:", "count each toy group, write the number, then compare the two numbers.")))
    s.append(card(2, "Colourful flowers", "121",
        do("\U0001F33C", "Count the flowers of each colour in the border, then compare."),
        own("Count the red, blue, orange and purple flowers on your page. Name the colour that is the <b>most</b> in number and the one that is the <b>least</b> in number from your count."),
        tip("True or False:", "to check “red is more than blue” or “orange is less than purple,” count each colour and compare the two numbers.")))
    s.append(card(3, "Puzzles — hidden numbers and logs", "122",
        do("\U0001F9E9", "Try these fun puzzles."),
        answers((("Numbers hidden under the bowls", "Read the part you can see: <b>2, 3, 8, 9, 0</b> and <b>5, 4</b>."),
                 ("Count the logs — 3 or 4?", "It is a <b>trick picture</b> (an illusion). One end looks like 3 logs and the other like 4, so it cannot really be a solid set — that is the puzzle."),
                 ("Zarina's glasses: 1, then 3, then 6 ...", "the next piles are <b>10</b> and <b>15</b> glasses (1, 3, 6, 10, 15 — each pile adds one more row)."))),
        tip("Look closely:", "some puzzle pictures are drawn to trick your eyes. Count slowly and carefully.")))
    s.append(card(4, "Who am I? number riddles", "125",
        do("\U0001F914", "Read each clue and find the number."),
        answers((("I am between 5 and 10, and become three more when read upside down.", "<b>6</b> (turned over it looks like 9)"),
                 ("I am 3 more than 8 and 3 less than 14.", "<b>11</b>"),
                 ("I am after 50 and before 54, and my digits add to 7.", "<b>52</b>"),
                 ("I am just before 40.", "<b>39</b>"),
                 ("Add 5 to me and you get 24.", "<b>19</b>"),
                 ("I am just after 35.", "<b>36</b>"),
                 ("Take 8 from me and 14 is left.", "<b>22</b>"))),
        tip("Work backwards:", "for “add 5 and get 24,” take 5 away from 24 to find the number.")))
    s.append(card(5, "More number puzzles", "126 and 128",
        do("\U0001F501", "Try these number tricks."),
        answers((("How many times can you subtract 5 from 25?", "<b>5</b> times (25, 20, 15, 10, 5, 0)."),
                 ("3 numbers from the chart that add to 17 (one way).", "for example <b>8 + 6 + 3 = 17</b> (there are a few ways)."),
                 ("Minimum coins to pay %s49 from %s1, %s2, %s5, %s10 ... (example)" % (R, R, R, R, R), "use the biggest coins first, then smaller ones, to use the <b>fewest</b> coins."))),
        tip("Fewest coins:", "to use the least number of coins, start with the biggest coin that fits, then work down.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Finding the Furry Cat! (Pre-number Concepts).pdf",
         title="Finding the Furry Cat!", unit="Joyful Mathematics &middot; Pre-number Concepts", build=ch1),
    dict(number=2, file="02 - What is Long What is Round (Shapes).pdf",
         title="What is Long? What is Round?", unit="Joyful Mathematics &middot; Shapes", build=ch2),
    dict(number=3, file="03 - Mango Treat (Numbers 1 to 9).pdf",
         title="Mango Treat", unit="Joyful Mathematics &middot; Numbers 1 to 9", build=ch3),
    dict(number=4, file="04 - Making 10 (Numbers 10 to 20).pdf",
         title="Making 10", unit="Joyful Mathematics &middot; Numbers 10 to 20", build=ch4),
    dict(number=5, file="05 - How Many (Addition and Subtraction of Single Digit Numbers).pdf",
         title="How Many?", unit="Joyful Mathematics &middot; Addition and Subtraction", build=ch5),
    dict(number=6, file="06 - Vegetable Farm (Addition and Subtraction up to 20).pdf",
         title="Vegetable Farm", unit="Joyful Mathematics &middot; Addition and Subtraction up to 20", build=ch6),
    dict(number=7, file="07 - Lina's Family (Measurement).pdf",
         title="Lina&rsquo;s Family", unit="Joyful Mathematics &middot; Measurement", build=ch7),
    dict(number=8, file="08 - Fun with Numbers (Numbers 21 to 99).pdf",
         title="Fun with Numbers", unit="Joyful Mathematics &middot; Numbers 21 to 99", build=ch8),
    dict(number=9, file="09 - Utsav (Patterns).pdf",
         title="Utsav", unit="Joyful Mathematics &middot; Patterns", build=ch9),
    dict(number=10, file="10 - How do I Spend my Day (Time).pdf",
         title="How do I Spend my Day?", unit="Joyful Mathematics &middot; Time", build=ch10),
    dict(number=11, file="11 - How Many Times (Multiplication).pdf",
         title="How Many Times?", unit="Joyful Mathematics &middot; Multiplication", build=ch11),
    dict(number=12, file="12 - How Much Can We Spend (Money).pdf",
         title="How Much Can We Spend?", unit="Joyful Mathematics &middot; Money", build=ch12),
    dict(number=13, file="13 - So Many Toys (Data Handling).pdf",
         title="So Many Toys", unit="Joyful Mathematics &middot; Data Handling", build=ch13),
]
