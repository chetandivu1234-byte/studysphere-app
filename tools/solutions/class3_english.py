"""Class 3 Santoor (English): illustrated solution cards.

House style follows the Class 1 and Class 2 modules. Every answer is checked
against the official NCERT Santoor pages (cesa1 series) that were downloaded
and read. Comprehension answers come from the story on the page; anything that
is the child's own choice is marked as own / "look at your book".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Animals and their young ones", "3",
        do("\U0001F424", "Match each animal to its baby."),
        match([("\U0001F986", "Duck"), ("\U0001F414", "Hen"), ("\U0001F404", "Cow"),
               ("\U0001F408", "Cat"), ("\U0001F415", "Dog")],
              [("\U0001F423", "Duckling"), ("\U0001F425", "Chick"), ("\U0001F42E", "Calf"),
               ("\U0001F431", "Kitten"), ("\U0001F436", "Puppy")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Young ones:", "a duck's baby is a duckling, a hen's a chick, a cow's a calf, a cat's a kitten, a dog's a puppy.")))
    s.append(card(2, "The poem 'Colours'", "4 and 5",
        do("\U0001F58D️", "Answer about the crayon poem."),
        answers((("How many children are there in the poem?", key("Two") + " children"),
                 ("Why did they want to share the crayons?", "so that together they had " + key("all the colours") + " – a full pack"),
                 ("How can they have a full pack?", "by " + key("sharing their crayons") + " with each other"))),
        tip("Sharing:", "when friends share, everyone gets to use more than they had alone.")))
    s.append(card(3, "Hidden colours (rearrange the letters)", "6",
        do("\U0001F524", "Unscramble each word to find the colour."),
        answers((("LEBU", key("BLUE")),
                 ("LYLEWO", key("YELLOW")),
                 ("RENEG", key("GREEN")),
                 ("RUPPEL", key("PURPLE")),
                 ("NROBW", key("BROWN")))),
        tip("Alphabetical order:", "blue, green, purple, red, yellow – sort by the first letter.")))
    s.append(card(4, "Action words", "7 and 8",
        do("\U0001F3C3", "Circle the words that show an action (doing words)."),
        answers((("Action words in the list", key("laugh, dance, eat, cry, swim, sleep, play, dig, jump, run, write, smile, push")),
                 ("Not action words (naming words)", "carrot, leg, potato, sun, book, face, cat"),
                 ("Action words hidden in the grid", key("walk, yawn, pour, cough, give, see, open, help")))),
        tip("Action words:", "a word that tells what someone does – run, eat, jump – is an action word (verb).")))
    s.append(card(5, "Friend-words (compound words)", "14",
        do("\U0001F9E9", "Join each word with its friend to make a new word."),
        answers((("rain + bow", key("rainbow")),
                 ("news + paper", key("newspaper")),
                 ("blue + berry", key("blueberry")),
                 ("basket + ball", key("basketball")),
                 ("earth + worm", key("earthworm")))),
        tip("Compound word:", "two small words joined together make one new word.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Badal and Moti – the story", "18",
        do("\U0001F436", "Answer about the story."),
        answers((("What did Badal come across by the road?", "a " + key("puppy") + " shivering in the cold"),
                 ("What did they name the puppy?", key("Moti")),
                 ("What did Badal fall into?", "a " + key("deep pit") + " on a muddy lane"),
                 ("How did Moti find Badal?", "Moti caught Badal's " + key("scent") + ", went near the pit and started barking"))),
        tip("A true friend:", "Moti used his nose to find Badal and barked to call for help.")))
    s.append(card(2, "True or False", "18",
        do("✔️", "Write T for true and F for false."),
        answers((("Badal lived with his grandmother.", key("F") + " – he lived with his mother"),
                 ("Moti grew up and loved Badal.", key("T")),
                 ("Badal's mother was worried when he did not come home.", key("T")),
                 ("Moti caught Badal's photo.", key("F") + " – Moti caught his scent"),
                 ("Badal hugged Moti and thanked him.", key("T")))),
        tip("Read closely:", "check each sentence against the story before you decide.")))
    s.append(card(3, "Past-tense 'ed' words", "19",
        do("✍️", "Add 'ed' to make the past-tense word."),
        answers((("walk + ed", key("walked")),
                 ("play + ed", key("played")),
                 ("talk + ed", key("talked")),
                 ("ask + ed", key("asked")),
                 ("touch + ed", key("touched")))),
        tip("Past tense:", "adding 'ed' shows the action has already happened.")))
    s.append(card(4, "The dove and the ant (cloze)", "22",
        do("\U0001F54A️", "Fill the blanks: leaf, flew, branch, climbed, fell, stream, hunter."),
        answers((("A dove was resting on a ___ near a ___", key("branch") + " ... " + key("stream")),
                 ("An ant ___ into the stream and cried for help", key("fell")),
                 ("The dove dropped a ___ into the stream", key("leaf")),
                 ("The ant ___ on the leaf and landed safely", key("climbed")),
                 ("The ant saw a ___ aiming at the dove; the dove ___ away", key("hunter") + " ... " + key("flew")))),
        tip("A good turn:", "the dove saved the ant, and later the ant saved the dove.")))
    s.append(card(5, "Full stop or question mark?", "22",
        do("❓", "Add a . or a ? to each sentence."),
        answers((("The sun rises in the east", "east" + key(".")),
                 ("What is your name", "name" + key("?")),
                 ("I like to eat mangoes", "mangoes" + key(".")),
                 ("May I borrow your English textbook", "textbook" + key("?")),
                 ("Whose shoes are these", "these" + key("?")))),
        tip("Marks:", "a telling sentence ends with a full stop; a question ends with a question mark.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Best Friends – the story", "29",
        do("\U0001F53A", "Answer about the four shapes."),
        answers((("Who were the four friends?", key("Circle, Square, Triangle and Rectangle")),
                 ("Why were they fighting?", "each one said " + key("it was the best")),
                 ("Who helped them end the fight?", "a wise " + key("star")),
                 ("What lesson did they learn?", "together they can make " + key("beautiful pictures") + "; friends should not fight"))),
        tip("Together is better:", "each shape is special, and joined together they make wonderful patterns.")))
    s.append(card(2, "True or False", "29",
        do("✔️", "Write T for true and F for false."),
        answers((("The circle does not have sharp edges.", key("T")),
                 ("A square has four sides but not all are equal.", key("F") + " – all four sides are equal"),
                 ("The triangle has two sides.", key("F") + " – it has three sides"),
                 ("The friends could decide who was the best.", key("F") + " – they could not, so they asked the star"))),
        tip("Shapes:", "a square has 4 equal sides; a triangle has 3 sides.")))
    s.append(card(3, "'a' or 'an'", "30 and 31",
        do("\U0001F520", "Use 'a' before a consonant sound, 'an' before a vowel sound."),
        answers((("___ dog is barking", key("A") + " dog"),
                 ("I saw ___ eagle", key("an") + " eagle"),
                 ("Maya bought ___ umbrella", key("an") + " umbrella"),
                 ("A brown hen laid ___ egg", key("an") + " egg"),
                 ("Mary ate ___ apricot, ___ chikoo and ___ orange", key("an") + " apricot, " + key("a") + " chikoo and " + key("an") + " orange"))),
        tip("a / an:", "use 'an' before words starting with a vowel sound (a, e, i, o, u).")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The poem 'Out in the Garden'", "41",
        do("⛹️", "Answer about the garden poem."),
        answers((("What do the children do with the ball?", "they " + key("bounce, throw and catch") + " it"),
                 ("How do they play with the kite?", "they " + key("tug, pull and fly") + " it"),
                 ("Where are the children playing?", "out in the " + key("garden")))),
        tip("Play words:", "notice the action words – bounce, throw, catch, fly, run, skip, jump.")))
    s.append(card(2, "Joining words with 'and'", "42",
        do("\U0001F517", "Join the two words using 'and'."),
        answers((("give, take", key("give and take")),
                 ("sing, dance", key("sing and dance")),
                 ("eat, drink", key("eat and drink")),
                 ("catch, throw", key("catch and throw")),
                 ("run, catch", key("run and catch")))),
        tip("'and':", "the word 'and' links two words or ideas together.")))
    s.append(card(3, "The games picture", "37",
        do("\U0001FA81", "About the picture of children playing."),
        answers((("Name some games the children are playing", key("marbles, hopscotch, spinning tops") + ", flying a kite"),
                 ("What is a blindfolded boy playing?", key("blind man's buff") + " (a catching game)"))),
        own("Count the children, girls, boys, women and animals in the picture, and tell what each person is doing, from the picture in your book.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Talking Toys – the story", "49",
        do("\U0001F9F8", "Answer about the toy shop."),
        answers((("Name some toys in the toy shop", key("wooden toys, soft toys, board games, bats, balls") + ", a doll, an elephant, a train, an aeroplane"),
                 ("What toy did the little boy ask his mother to buy?", "the " + key("Vande Bharat toy train")),
                 ("What did the group of children buy?", "a toy " + key("elephant, a spinning top and dancing dolls")))),
        tip("Describing words:", "words like 'talking', 'dancing' and 'soft' tell us more about the toys.")))
    s.append(card(2, "Describing words (adjectives)", "49 and 50",
        do("\U0001F3A8", "Add a describing word to the naming word."),
        answers((("yellow mango, ___ food", "for example " + key("cold") + " food"),
                 ("___ kurta", key("cotton") + " kurta"),
                 ("___ water", key("cold") + " water"),
                 ("___ paper", key("white") + " paper"),
                 ("___ tree", key("large") + " tree"))),
        tip("Adjective:", "a describing word tells more about a naming word – its colour, size or feel.")))
    s.append(card(3, "Making plurals", "50 and 51",
        do("➕", "Add 's' or 'es' for more than one."),
        answers((("cat, cup, doll, shop, train", key("cats, cups, dolls, shops, trains") + " (add s)"),
                 ("box, class, bus", key("boxes, classes, buses") + " (add es)"),
                 ("pouch, brush, mango", key("pouches, brushes, mangoes") + " (add es)"))),
        tip("Plurals:", "most words add 's'; words ending in x, s, ch, sh or o often add 'es'.")))
    s.append(card(4, "Colours in 'My Top'", "51 and 52",
        do("\U0001F300", "About the poem 'My Top'."),
        answers((("Which colours are in the poem?", key("red, green, yellow and brown")),
                 ("What does the top do?", "it goes " + key("round and round")))),
        own("In the 'Making a Kite' story, the mother bird used onion peel for colour, thread from a spider's web, gum from a tree and a palm-leaf blade – read the order from your book.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Paper Boats – the story", "58 and 59",
        do("⛵", "Answer about Meena and the boy."),
        answers((("What was Meena playing with?", key("paper boats") + " in the stream"),
                 ("Why was Meena angry?", "a naughty boy was " + key("overturning her paper boats")),
                 ("How did Meena help the boy?", "she gave him paper and " + key("showed him how to fold a boat")))),
        tip("Kindness:", "instead of staying angry, Meena taught the boy, and they became friends.")))
    s.append(card(2, "True or False", "59",
        do("✔️", "Say whether each is true or false."),
        answers((("The boy thought it was fun to overturn paper boats.", key("True")),
                 ("Meena ran home to complain about the boy.", key("False")),
                 ("The boy did not know how to make paper boats.", key("True")),
                 ("Meena had only white paper.", key("False") + " – she had coloured paper of different sizes"))),
        tip("Check the story:", "find the line in the story that proves your answer.")))
    s.append(card(3, "'he' or 'she'", "61",
        do("\U0001F9D2", "Fill in with 'he' or 'she'."),
        answers((("Rani likes playing outside. ___ likes flying kites.", key("She")),
                 ("Sahil has a top. ___ plays with it every day.", key("He")),
                 ("Durga is five years old. ___ is going to school.", key("She")),
                 ("Ranjit goes to school. ___ likes reading stories.", key("He")))),
        tip("he / she:", "use 'he' for a boy or man and 'she' for a girl or woman.")))
    s.append(card(4, "Where is it? (on / in / under)", "62",
        do("\U0001F4E6", "Choose the correct position word."),
        answers((("The bat is ___ the bed.", key("under")),
                 ("The bag is ___ the chair.", key("on")),
                 ("The ball is ___ the box.", key("in")),
                 ("The car is ___ the table.", key("under")),
                 ("The books are ___ the shelves.", key("on")))),
        tip("Position words:", "on, in and under tell where a thing is.")))
    s.append(card(5, "Toys and games crossword", "65",
        do("\U0001F9E9", "All answers are toys or games."),
        answers((("Across 2: round object that spins on a needle", key("TOP")),
                 ("Across 3: object used to hit a ball", key("BAT")),
                 ("Across 4: round glass ball used for playing", key("MARBLE")),
                 ("Down 1: a game played with a ball and your foot", key("FOOTBALL")),
                 ("Down 5: a seat tied by ropes that moves to and fro", key("SWING")))),
        tip("Read the clue:", "picture the object the clue describes, then write its name.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The poem 'The Big Laddoo'", "70 and 71",
        do("\U0001F36C", "Answer about the big-laddoo rhyme."),
        answers((("If all the laddoos were one, it would be a", key("BIG laddoo")),
                 ("The big child threw the big laddoo into the", key("big sea")),
                 ("What a big ___ it would be!", key("SPLISH-SPLASH")))),
        tip("Imagine big:", "the poem is fun because it makes everything huge in our mind.")))
    s.append(card(2, "Round things – eat or not?", "72",
        do("⭕", "Sort the round things."),
        answers((("Round things we CAN eat", key("laddoo, orange, apple, watermelon")),
                 ("Round things we CANNOT eat", key("ball, marble, coin")))),
        tip("Look and think:", "many round things are food, but some, like a ball, are not.")))
    s.append(card(3, "Male and female animals", "74",
        do("\U0001F413", "Match the male to its female."),
        answers((("cock", key("hen")),
                 ("lion", key("lioness")),
                 ("peacock", key("peahen")),
                 ("mare (female) – male is", key("horse")),
                 ("bull", key("cow")),
                 ("drake", key("duck")))),
        tip("Pairs:", "many animals have a different name for the male and the female.")))
    s.append(card(4, "Float or sink", "75",
        do("\U0001F4A7", "Which objects float and which sink?"),
        answers((("Float on water", key("paper, green leaf, pencil, feather")),
                 ("Sink in water", key("stone, eraser, spoon")))),
        tip("Why:", "light things and things full of air tend to float; heavy things sink.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Thank God! – the story", "82",
        do("\U0001F347", "Answer about the farmer and the king."),
        answers((("What did the farmer grow on his farm?", "many " + key("fruits") + ", specially grapes and watermelons"),
                 ("What did his wife say?", "the best fruits this year are the " + key("watermelons and grapes")),
                 ("Why did the farmer take the grapes?", "the watermelons were too " + key("heavy") + " for the long journey"),
                 ("What did the king do playfully?", "he " + key("threw grapes") + " at the farmer"),
                 ("Why did the farmer say 'Thank God!'?", "he was glad he had brought " + key("grapes, not the heavy watermelons")))),
        tip("The lesson:", "a watermelon thrown at him would have hurt – so he thanked God for his choice.")))
    s.append(card(2, "Opposite words", "83",
        do("\U0001F504", "Write the opposite of the underlined word."),
        answers((("thick book", key("thin") + " book"),
                 ("long journey", key("short") + " journey"),
                 ("soft cotton", key("hard") + " rock"),
                 ("slow tortoise", key("fast") + " rabbit"))),
        tip("Opposites:", "heavy/light, thick/thin, long/short, soft/hard, slow/fast.")))
    s.append(card(3, "'is' or 'are'", "84",
        do("\U0001F9E9", "Use 'is' for one, 'are' for many."),
        answers((("There ___ animals in the jungle.", key("are")),
                 ("The table ___ made of wood.", key("is")),
                 ("These mangoes ___ sweet.", key("are")),
                 ("Raghuram ___ a tall boy.", key("is")),
                 ("The toys ___ on the shelf.", key("are")),
                 ("The car ___ on the road.", key("is")))),
        tip("is / are:", "use 'is' with one thing and 'are' with more than one.")))
    s.append(card(4, "Fruit-salad order and the word search", "86 and 87",
        do("\U0001F34C", "Put the salad steps in order."),
        answers((("The correct order of making the salad", key("1 Mother cuts fruits, 2 banana slices, 3 apple slices, 4 grapes, 5 papaya cubes, 6 mix all, 7 squeeze lemon + salt")),
                 ("Fruits hidden in the word grid", key("MANGO, PAPAYA, GRAPES, BANANA, GUAVA, PLUM, PEACH, PEAR")))),
        tip("Order words:", "first, then, next, after that and finally tell the order of steps.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Madhu's Wish – the story", "93",
        do("\U0001F961", "Answer about Madhu and the magic tree."),
        answers((("What did Madhu enjoy?", "eating " + key("different kinds of food and snacks")),
                 ("Did the old man have magical powers?", key("Yes") + " – Madhu's wishes from the tree came true"),
                 ("Why did the tree ask Madhu to think over his wish?", "he wished for " + key("only food and no water") + ", which was unwise"),
                 ("Name some things Madhu ate", key("laddoos, fruits and savouries") + " like samosas and vada"))),
        tip("The lesson:", "food cannot quench thirst – Madhu learns that water is the most important of all.")))
    s.append(card(2, "Sort the food into baskets", "94",
        do("\U0001F9FA", "Put each item in the right basket."),
        answers((("Fruits", key("banana, melon, guava, jackfruit")),
                 ("Sweets", key("kheer, laddoo")),
                 ("Salty snacks", key("kachori, potato chips, vada, samosa")))),
        tip("Sorting:", "group foods by what they are – fruit, sweet or salty snack.")))
    s.append(card(3, "Describing people", "95",
        do("\U0001F9D1", "Choose the word that describes each person."),
        answers((("Pramod doesn't share his toys. He is", key("selfish")),
                 ("The woman saved the boy from the robber. She is", key("brave")),
                 ("Advait is always lying in bed doing nothing. He is", key("lazy")),
                 ("Prerna wishes everyone in the morning. She is", key("polite")))),
        tip("Quality words:", "these words describe what a person is like.")))
    s.append(card(4, "Joining with 'and' / 'but'", "96 and 97",
        do("\U0001F517", "Join the sentences."),
        answers((("I eat an apple. an orange. a peach. (and)", "I eat " + key("an apple, an orange and a peach")),
                 ("I like cartoons. My sister likes movies. (but)", "I like cartoons " + key("but") + " my sister likes movies"),
                 ("Anita plays volleyball. Anju plays volleyball. (and)", key("Anita and Anju") + " play volleyball"),
                 ("Rajesh wants to go to the park. He hasn't finished homework. (but)", "Rajesh wants to go to the park " + key("but") + " he has not finished his homework"))),
        tip("and / but:", "'and' joins things that go together; 'but' shows a difference.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The poem 'Night'", "105 and 106",
        do("\U0001F31E", "Answer about the Sun poem."),
        answers((("Where does the Sun go after the day?", "it " + key("sinks behind a distant hill")),
                 ("Which of these need the Sun?", key("sunflower, plants and children") + " (living things) – toys and a table do not"),
                 ("What do you see when you look up at the sky?", "the " + key("Sun, clouds, birds") + " by day; the moon and stars by night"))),
        tip("Day and night:", "the Sun gives light and warmth that living things need to grow.")))
    s.append(card(2, "Things found in the sky", "108",
        do("☁️", "Circle the words that name things in the sky."),
        answers((("Found in the sky", key("Stars, Sun, Moon, Rain, Clouds, Rainbow")),
                 ("Not in the sky", "store, stain, bicycle, flowers, computer, shoes"))),
        tip("Look up:", "the Sun, Moon, stars, clouds and a rainbow are all seen in the sky.")))
    s.append(card(3, "Add 'Sun' to make new words", "108",
        do("\U0001F520", "Join 'Sun' to each word."),
        answers((("light / flower / rays", key("sunlight, sunflower, sunrays")),
                 ("set / rise / glasses", key("sunset, sunrise, sunglasses")),
                 ("day", key("Sunday")))),
        tip("Compound words:", "'Sun' joins with another word to make one new word.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Chanda Mama Counts the Stars", "112",
        do("\U0001F315", "Answer about the moon and the stars."),
        answers((("Does the Moon look the same every night?", key("No") + " – sometimes round, sometimes a different shape"),
                 ("What did Chanda Mama try to count?", "the " + key("stars") + " in the sky"),
                 ("Why did Chanda Mama fall asleep?", "the stars were " + key("too many to count") + ", so he grew tired"),
                 ("Who helped Chanda Mama?", "the " + key("Sun")),
                 ("The number of stars is the same as", "the number of " + key("lovely children")))),
        tip("Too many to count:", "some things, like stars, are far too many to count one by one.")))
    s.append(card(2, "'here' or 'there'", "114",
        do("\U0001F4CD", "Use 'here' for near, 'there' for far."),
        answers((("___ is your shirt.", key("Here")),
                 ("___ is my bicycle.", key("Here")),
                 ("I went to Chandigarh last year. My brother lives ___.", key("there")),
                 ("This is my bench. I sit ___ with my friends.", key("here")))),
        tip("here / there:", "'here' is close to me; 'there' is away from me.")))
    s.append(card(3, "Can it be counted?", "115",
        do("\U0001F522", "Sort the items by whether they can be counted easily."),
        answers((("Can be counted easily", key("children in the classroom, pencils in your box, fingers on one hand, pages in a notebook")),
                 ("Too many to be counted", key("flowers in a garden, books in a library, children in a city, hairs on your head")))),
        tip("Count or not:", "small groups are easy to count; very large groups are not.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Chandrayaan – the story", "122",
        do("\U0001F680", "Answer about Rani and the Moon mission."),
        answers((("How do you know Rani was curious?", "she " + key("asked many questions") + " to everyone"),
                 ("What did Pratik say in excitement?", "'" + key("India is on the Moon!") + "'"),
                 ("Who was Nandini Aunty?", "Vivaan's mother, a " + key("scientist")),
                 ("What do 'Chandra' and 'Yaan' mean?", key("Chandra = Moon") + ", " + key("Yaan = vehicle")),
                 ("Chandrayaan-3 landed on the Moon on", key("23 August 2023")))),
        tip("Chandrayaan:", "launched on 14 July 2023, it landed on the Moon on 23 August 2023.")))
    s.append(card(2, "'a' or 'an'", "124",
        do("\U0001F520", "Use 'a' before a consonant sound, 'an' before a vowel sound."),
        answers((("___ dog is barking", key("A") + " dog"),
                 ("I saw ___ eagle", key("an") + " eagle"),
                 ("Maya bought ___ umbrella", key("an") + " umbrella"),
                 ("A brown hen laid ___ egg", key("an") + " egg"),
                 ("Mary ate ___ apricot and ___ chikoo", key("an") + " apricot and " + key("a") + " chikoo"))),
        tip("a / an:", "it depends on the first sound of the word, not the letter.")))
    s.append(card(3, "Blends sk, sw, sp, st", "125",
        do("\U0001F9F1", "Complete each word with the right blend."),
        answers((("There are ___ings in the park", key("swings")),
                 ("The children throw ___ones in the river", key("stones")),
                 ("I need a ___oon and a bowl for soup", key("spoon")),
                 ("Have you heard the ___ory of the boy who cried wolf?", key("story")),
                 ("The blue ___irt matched the pink shirt", key("skirt")))),
        tip("Blends:", "two letters blended together make the start of the word, like sw, st, sp, sk.")))
    s.append(card(4, "Days of the week in order", "126",
        do("\U0001F4C5", "Which place is each day in the week?"),
        answers((("Sunday", key("first")),
                 ("Monday / Tuesday", key("second / third")),
                 ("Wednesday / Thursday", key("fourth / fifth")),
                 ("Friday / Saturday", key("sixth / seventh")))),
        tip("Ordinals:", "first, second, third ... tell the position in order.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Colours.pdf",
         title="Colours", unit="Santoor &middot; Fun with Friends", build=ch1),
    dict(number=2, file="02 - Badal and Moti.pdf",
         title="Badal and Moti", unit="Santoor &middot; Fun with Friends", build=ch2),
    dict(number=3, file="03 - Best Friends.pdf",
         title="Best Friends", unit="Santoor &middot; Fun with Friends", build=ch3),
    dict(number=4, file="04 - Out in the Garden.pdf",
         title="Out in the Garden", unit="Santoor &middot; Toys and Games", build=ch4),
    dict(number=5, file="05 - Talking Toys.pdf",
         title="Talking Toys", unit="Santoor &middot; Toys and Games", build=ch5),
    dict(number=6, file="06 - Paper Boats.pdf",
         title="Paper Boats", unit="Santoor &middot; Toys and Games", build=ch6),
    dict(number=7, file="07 - The Big Laddoo.pdf",
         title="The Big Laddoo", unit="Santoor &middot; Good Food", build=ch7),
    dict(number=8, file="08 - Thank God.pdf",
         title="Thank God!", unit="Santoor &middot; Good Food", build=ch8),
    dict(number=9, file="09 - Madhu's Wish.pdf",
         title="Madhu&rsquo;s Wish", unit="Santoor &middot; Good Food", build=ch9),
    dict(number=10, file="10 - Night.pdf",
         title="Night", unit="Santoor &middot; The Sky", build=ch10),
    dict(number=11, file="11 - Chanda Mama Counts the Stars.pdf",
         title="Chanda Mama Counts the Stars", unit="Santoor &middot; The Sky", build=ch11),
    dict(number=12, file="12 - Chandrayaan.pdf",
         title="Chandrayaan", unit="Santoor &middot; The Sky", build=ch12),
]
