"""Class 4 Arts — "Bansuri" (English): illustrated solution cards.

Same house style as the Class 2 / Class 4 modules. Bansuri is an ARTS and
ACTIVITY book (Visual Arts, Theatre, Music and Dance), so most items are the
child's own creative work and are marked as own(...). Factual answers are given
only where the book itself states a fact — instrument and art-form names, folk
traditions, artists, technique definitions and step orders — all read from the
official NCERT chapter pages (debu1 series, Reprint 2026-27) that were
downloaded and checked. Nothing creative is given an invented "correct" answer,
and songs and stories are not reproduced.
"""
from solution_kit import *  # noqa: F401,F403


# ================================================================ VISUAL ARTS

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "A Picture Gallery — Nandalal Bose", "10",
        do("\U0001F3B5", "Find the musical instruments in the painter's pictures."),
        answers((("In which picture is the Tanpura?", key("Picture 4")),
                 ("In which picture is the Dhak?", key("Picture 6")),
                 ("In which picture is the Ghatam?", key("Picture 5")),
                 ("In which picture is the Singa?", key("Picture 1")))),
        tip("Nandalal Bose:", "a famous Indian artist; these paintings show people in many different occupations.")))
    s.append(card(2, "Complete the music band", "9",
        do("\U0001F3B6", "Some animals have formed a music band."),
        own("Draw the missing musical instruments and objects, colour the picture, add more animals if you like, and compose your own short poem for it in any language.")))
    s.append(card(3, "Arrange and draw objects", "11",
        do("\U0001F58C️", "Arrange a group of objects artistically and draw them."),
        own("Pick any one set — nature-walk items, stationery, farming or carpentry tools, clothes, utensils or grooming items — arrange them in an interesting way and draw them large, colouring the objects first and then the space around them.")))
    s.append(card(4, "Visual hide-and-seek with objects", "13 and 14",
        do("\U0001F50D", "Hide objects inside patterns, step by step."),
        answers((("Step 1", "draw " + key("two or three objects") + " that do not overlap"),
                 ("Step 2", "draw a " + key("squiggly line") + " wandering over them, splitting each into smaller shapes"),
                 ("Step 3", "choose a " + key("symbol and a colour") + " for each object"),
                 ("Steps 4-6", "fill the shapes and the background with " + key("two patterns") + " each"))),
        tip("The idea:", "once the objects are broken into patterned shapes, friends have to search to find them again.")))
    s.append(card(5, "Make a diorama", "16",
        do("\U0001F4E6", "What is a diorama?"),
        answers((("What is a diorama?",
                  "a " + key("three-dimensional artwork") + " that arranges objects to show a scene"),)),
        own("Design and draw a room, then build it inside a shoe box — matchboxes for furniture, rags for curtains — and arrange it beautifully.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Three texture techniques", "18",
        do("\U0001F343", "Learn the three ways of capturing texture."),
        answers((("What is frottage?", key("rubbing") + " on a textured surface to capture its pattern"),
                 ("What is collage?", key("cutting and pasting") + " pieces of paper, leaf, etc. on a surface"),
                 ("What is leaf printing?",
                  key("painting a leaf") + " and pressing it onto a surface"))),
        tip("Texture:", "is how a surface feels to touch — rough, smooth, bumpy or soft.")))
    s.append(card(2, "Imagine a wish-fulfilling tree", "19",
        do("\U0001F333", "What is a Kalpavriksha?"),
        answers((("What is the Kalpavriksha?",
                  "a " + key("wish-fulfilling tree") + " mentioned in ancient texts"),)),
        own("Sketch two or three ideas for your own Kalpavriksha — it can be any size, shape or colour.")))
    s.append(card(3, "Make your frottage", "22",
        do("✏️", "Follow the frottage steps outdoors."),
        answers((("Step 1", "place a sheet of paper on a " + key("textured surface")),
                 ("Steps 2-4", "rub a crayon or coloured pencil on it, pressing " + key("harder") + " for more detail"),
                 ("Step 5", "repeat on " + key("different surfaces") + " like bark, leaves and stones"))),
        own("Collect all your frottage rubbings — you will use them to build your tree.")))
    s.append(card(4, "Collage and leaf-printing the tree", "23 and 24",
        do("\U0001F33F", "Build the trunk, then add leaves."),
        answers((("How do you make the trunk and branches?",
                  "draw their outline, then " + key("paste frottage pieces") + " inside it"),
                 ("How do you add the leaves?",
                  key("leaf printing") + " — paint a leaf and press it on the branches"))),
        own("Complete your wish-fulfilling tree and invite your friends to make wishes.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Aqua words", "26",
        do("\U0001F4A7", "What does 'aqua' mean?"),
        answers((("What does the word 'aqua' mean?", key("water")),
                 ("A floor design is called what in Tamil Nadu?", key("Kolam")),
                 ("What is a mobile (in art)?",
                  "a " + key("decorative hanging artwork") + " that moves"))),
        tip("Kolam:", "is drawn with stone powder, rice flour or chalk; it has other names in other regions.")))
    s.append(card(2, "Patterns, shells and scales", "27 and 28",
        do("\U0001F41A", "Draw water patterns and animal patterns."),
        own("Draw the lines and patterns made by droplets, ripples and waves, then draw three or more aquatic animals and add the shell and scale patterns you see on each.")))
    s.append(card(3, "Reflections in water", "29",
        do("\U0001FA9E", "Mirror a reflection to complete the picture."),
        own("Draw the animal by mirroring its reflection in the water, colour it, and on another sheet draw the Panchatantra lion peeping into the well with its reflection.")))
    s.append(card(4, "Underwater professionals and Kolams", "31 and 33",
        do("\U0001F419", "Imagine aquatic animals with jobs, and draw Kolams."),
        own("Draw aquatic animals in different professions (a teacher crab, a doctor fish, a chef tortoise...), then practise a fish and a snake Kolam with dots and lines, and make a hanging mobile of animal forms.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Channapatna — the toy town", "42",
        do("\U0001FA86", "Read the 'Do you know?' box about Indian toys."),
        answers((("Which town in Karnataka is known as the toy town?", key("Channapatna")),
                 ("What is it famous for?", key("colourful wooden toys")),
                 ("Which geometric forms are seen in the toys?",
                  key("cylinders, spheres, cubes and cuboids")))),
        tip("Indian toys:", "are made of clay, wood, cloth, jute, palm leaves, paper mache, shells and metal.")))
    s.append(card(2, "Drawing body movements", "40",
        do("⚪", "Which shapes make up the human body?"),
        answers((("Which simple forms is the body drawn with?",
                  key("circles and ovals") + " (spherical and cylindrical forms)"),)),
        own("Play the statue game and make quick one-minute sketches of your friends' poses — it is fine if they look sketchy.")))
    s.append(card(3, "Make a spinning paper doll", "44 to 46",
        do("\U0001F483", "Build the doll from paper shapes."),
        answers((("How do you make the head?", "roll the smaller rectangle into a " + key("cone")),
                 ("How do you make the torso?", "roll the bigger rectangle into a " + key("cylinder")),
                 ("What goes on at the end?", "assemble the parts on a " + key("stick") + " so the doll can spin"))),
        own("Decorate your doll, change the costume and the arm and leg positions to make it different from everyone else's.")))
    return s


# ==================================================================== THEATRE

# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "What does 'explore' mean?", "54",
        do("\U0001F50E", "A theatre word to know."),
        answers((("What does 'exploring' mean in theatre?", key("finding out") + " more"),
                 ("Who is Vidushaka?",
                  "a character from " + key("traditional Indian (Sanskrit) theatre") + " who guides the children"))),
        tip("Teamwork with focus:", "theatre is teamwork, but each person must still concentrate on their own task.")))
    s.append(card(2, "The game “Ram says …”", "55",
        do("\U0001F9CD", "Know the rule of the focus game."),
        answers((("Which instructions do you follow?", "only the ones that begin with " + key("“Ram says…”")),
                 ("If you hear an instruction without 'Ram says'?",
                  key("do not follow it") + " — keep doing your previous action"))),
        own("Share what was hardest in the game, how you managed, and new ideas to make it more fun.")))
    s.append(card(3, "Wild walks and animal antics", "58 and 59",
        do("\U0001F43E", "Move and freeze like an animal."),
        own("Pick your favourite animal and copy its walk, eating and sleeping without naming it, then let your friends guess which animal you are.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Imagination and visualisation", "68",
        do("\U0001F4AD", "Two theatre words to know."),
        answers((("What is visualisation?",
                  "the mind's power to " + key("create pictures or scenes") + " you have not seen before"),
                 ("What are the two kinds of imagination in theatre?",
                  key("thinking up a story") + ", and " + key("picturing how to present it")))),
        tip("Why it matters:", "good imagination helps you make new ideas, tell new stories and solve problems.")))
    s.append(card(2, "Object improvisation in a group", "65 and 66",
        do("\U0001F961", "Give an everyday object a brand-new meaning."),
        own("The teacher picks one object (say a water bottle); each of you uses it as something else — a mic, a trophy, a phone — with no repeats, then build a scene together around it.")))
    s.append(card(3, "Group scene building", "69",
        do("\U0001F3AD", "Plan and visualise a short scene."),
        own("In your group, decide the story, then visualise it: what is on stage at the start, when and from where the actors enter and exit, and how it ends. Perform it when you are ready.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Imitation and symmetry", "74 and 75",
        do("\U0001FA9E", "Two theatre words from the mirror game."),
        answers((("What is imitation in theatre?",
                  key("observing and copying") + " the actions, voice or expressions of others"),
                 ("Why does the mirror raise the opposite hand?",
                  "because of " + key("symmetry") + " — your left is the mirror's right"),
                 ("What is symmetry?",
                  "when " + key("both sides look the same") + " across a line drawn in the middle"))),
        tip("Good observation:", "to imitate well, you must watch very closely.")))
    s.append(card(2, "Role-play and its challenges", "77 to 79",
        do("\U0001F9D1‍⚕️", "Know the two role-play challenges."),
        answers((("What is role-play?",
                  key("taking on a character") + " and performing as them in a situation"),
                 ("Challenge 1 — Interactive", "the " + key("audience") + " adds a prop, a character or a new problem"),
                 ("Challenge 2 — Switch", "on 'switch', the actors " + key("swap characters") + " with no time to think"))),
        own("Try the mirror and role-play with the Panchatantra story — act the lion and its reflection, with the hare beside it.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Art forms based on animals", "86 and 87",
        do("\U0001F405", "Two folk performances about animals."),
        answers((("What is Huli Vesha / Pili Vesha?",
                  "a " + key("tiger dance") + " with the body painted yellow and black and a tiger mask"),
                 ("Where is it popular, and who is it a tribute to?",
                  key("Karnataka and Andhra Pradesh") + ", a tribute to Goddess Durga"),
                 ("What is Pasu Nritya / Pashu Mukha?",
                  "the " + key("animal mask dance") + " of Odisha, with two performers in a big costume"))),
        tip("Voice modulation:", "changing your voice to sound like a character — try it when you act the puppy in the rain.")))
    s.append(card(2, "A story about nature", "83 and 84",
        do("⛈️", "Build and act a nature-theme story."),
        own("In a team, make a short story on a nature theme (thunderstorm, river, drought...) with birds, fish or animals, and create the sounds of rain and wind with your body or objects.")))
    s.append(card(3, "Art in the Olympics", "87",
        do("\U0001F3C5", "A piece of theatre trivia."),
        answers((("Was art ever part of the Olympics?",
                  key("Yes") + " — from 1912 to 1948, with medals for architecture, literature, music, painting and sculpture"),)),
        own("What do you think — should art events be brought back to the Olympics? Share your reason.")))
    return s


# ====================================================================== MUSIC

# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Warm up your voice", "94",
        do("\U0001F3A4", "The vocal warm-up exercises."),
        answers((("Exercise 1 — Hum", "make a steady " + key("'mmmmm'") + " sound, low to high and back"),
                 ("Exercise 2 — Lip trills", "blow air through the lips like a " + key("motorbike")),
                 ("Fun exercise", key("whistling") + " — a long, smooth sound to control the airflow"))),
        tip("Why warm up:", "it gently wakes the vocal cords so you can sing freely and easily.")))
    s.append(card(2, "The sargam and your range", "95 and 96",
        do("\U0001F3B5", "The seven swaras and the words for notes."),
        answers((("The notes going up (arohana)", key("Sa Ri Ga Ma Pa Dha Ni Sa") + "  (S R G M P D N S)"),
                 ("The notes coming down", key("Sa Ni Dha Pa Ma Ga Ri Sa")),
                 ("What is your 'range'?", "the set of notes you can " + key("comfortably sing")),
                 ("What is a saptak / sthayi?", "an " + key("octave") + " — from a lower Sa to the next higher Sa"))),
        tip("Janti Varisai:", "singing each note twice — Sa Sa, Ri Ri, Ga Ga... — is a Janti Varisai pattern.")))
    s.append(card(3, "Continue the sargam patterns", "95",
        do("✏️", "Fill the ascending and descending patterns."),
        answers((("SRGM  RGMP  GMPD  ____  ____",
                  key("MPDN  PDNS") + " (each group starts one note higher)"),
                 ("SNDP  NDPM  DPMG  ____",
                  key("MGRS") + " (each group starts one note lower)"))),
        tip("The rule:", "each little group of four slides up (or down) by one swara from the last.")))
    s.append(card(4, "Voices of music", "97 and 98",
        do("\U0001F426", "High and low sounds, and a joyful song."),
        answers((("Name artists known for a wide vocal range.",
                  key("Pandit Jasraj, Dr. M. Balamuralikrishna and Parveen Sultana")),
                 ("What language is the song 'Aadona Banni' in?", key("Kannada")))),
        own("List some birds and animals that make high-pitched sounds and some that make low-pitched sounds, then sing 'Aadona Banni' with your group.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Indian classical music", "100 and 101",
        do("\U0001F3B6", "The roots and the two main styles."),
        answers((("Where did Indian classical music begin?", "from the " + key("Vedas")),
                 ("What are its two main styles?",
                  key("Carnatic") + " (South Indian) and " + key("Hindustani") + " (North Indian)"),
                 ("How is it passed down?",
                  "by " + key("oral tradition") + ", from guru to shishya over many years"))),
        tip("Guru-shishya:", "the student spends years with the teacher, building a very special bond.")))
    s.append(card(2, "Raga and Tala", "101",
        do("\U0001F3B9", "Two key words of Indian classical music."),
        answers((("What is a raga?", "a " + key("melodic form") + " based on a set of notes (swaras)"),
                 ("What is Arohana and Avarohana?",
                  "the " + key("ascending") + " scale and the " + key("descending") + " scale"),
                 ("What is tala / taal?",
                  "a " + key("rhythm cycle") + " that measures time in the music"))),
        tip("Before you sing:", "sing the Arohana and Avarohana of the raga and keep count of the tala.")))
    s.append(card(3, "Beats, bols and composers", "103 to 106",
        do("\U0001F941", "Konnakkol, talas and famous composers."),
        answers((("What is Konnakkol?",
                  "the " + key("language of percussion") + " in Carnatic music (called Bols in Hindustani)"),
                 ("How many beats are in Teen Taal?", key("16 beats")),
                 ("How many beats are in Rupaka tala?", key("6 beats")),
                 ("How many notes does Raga Bhupali have?", key("five")),
                 ("Who is the 'Father of Carnatic music'?",
                  key("Purandara Dasa") + "; Muthuswami Dikshitar was one of its Trinity"))),
        tip("Bandish:", "a Hindustani composition set to a particular raga and taal is called a bandish.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "What is a music genre?", "108",
        do("\U0001F3BC", "Sorting music into kinds."),
        answers((("What is a music genre?",
                  "a " + key("category") + " that groups music by shared sounds or patterns"),
                 ("The four major categories are",
                  key("Folk, Classical, other traditional forms, and popular/creative music")))),
        tip("Many styles:", "folk, classical, devotional, film and pop songs all sound different.")))
    s.append(card(2, "Harvest and festival songs", "110",
        do("\U0001F33E", "Songs for the seasons."),
        answers((("Which harvest festival is the Punjabi song about?", key("Baisakhi")),)),
        own("Find a harvest song from another part of the country, write down its words, learn to sing it, and say whether it sounds similar to or different from the Baisakhi song.")))
    s.append(card(3, "Songs for unity", "113",
        do("\U0001F1EE\U0001F1F3", "Our national song and anthem."),
        answers((("What is 'Vande Mataram' known as?", "the " + key("National Song")),
                 ("Who wrote it?", key("Bankim Chandra Chattopadhyay")),
                 ("Which is the National Anthem?", key("Jana Gana Mana")),
                 ("In which raga is Vande Mataram usually sung?", key("Raga Des")))),
        own("Find a patriotic song in your own language, learn it, and share it with your class.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "The power of sound", "116 and 118",
        do("\U0001F50A", "How sound changes a story."),
        answers((("What do music and sound effects add to a story?",
                  key("emotion and drama") + " — they set the mood and build tension"),
                 ("What is voice modulation?",
                  "changing the " + key("pitch, volume and speed") + " of your voice, not a flat monotone"))),
        tip("Try it:", "watch a movie scene on mute, then with sound — the sound changes everything.")))
    s.append(card(2, "The Four Friends", "117",
        do("\U0001F422", "A Panchatantra story to feel through sound."),
        answers((("Who are the four friends in the story?",
                  "a " + key("deer, a crow, a turtle and a rat")),
                 ("What does the story teach?",
                  "that " + key("friends working together") + " can solve any problem"))),
        own("Read the story aloud, adding soft whispers, loud parts, high and low voices and pauses, then say which way of reading was more interesting.")))
    s.append(card(3, "Listening to and imagining music", "120 and 122",
        do("\U0001F3A7", "Active listening and abstract music."),
        answers((("What does 'abstract' music mean?",
                  "music that can be " + key("understood differently") + " by different people"),)),
        own("Attend or watch a music performance and note the style, instruments and how the audience reacted; then close your eyes to instrumental music and imagine a scene, a mood and a title for it.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Why instruments make sound", "130",
        do("\U0001F50A", "The idea behind every instrument."),
        answers((("What makes all sound?", key("vibrations") + " that travel as sound waves to our ears"),
                 ("How are instruments grouped?",
                  "by " + key("which part vibrates") + " to make the sound"))),
        tip("Body percussion:", "stomp, snap and clap make rhythm using only your body.")))
    s.append(card(2, "The four families of instruments", "130 and 131",
        do("\U0001F3B8", "The four categories and an example of each."),
        answers((("String — Tata vadya", "example: the " + key("Veena")),
                 ("Wind — Sushira vadya", "example: the " + key("Bansuri")),
                 ("Percussion (membrane) — Avanaddha vadya", "example: the " + key("Tabla")),
                 ("Solid — Ghana vadya", "example: the " + key("Manjira")))),
        tip("An old idea:", "this classification is from the Natya Shastra by Bharata Muni, about 2500 years ago, and began in India.")))
    s.append(card(3, "Classify the instrument", "131",
        do("\U0001F941", "Match each picture to its family (Activity 13.4)."),
        answers((("The drum", key("Percussion")),
                 ("The small cymbals (Manjira)", key("Solid")),
                 ("The Veena", key("String")),
                 ("The Shehnai (a pipe)", key("Wind")))),
        own("Make your own popsicle-stick harmonica, then bring a real instrument to class and describe its shape, parts and sound in your own words.")))
    return s


# ======================================================================= DANCE

# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Festival and animal dances", "140 and 146",
        do("\U0001F483", "Dances from around the country."),
        answers((("Name the Navratri dances shown.",
                  key("Garba (Gujarat), Dhunuchi (West Bengal) and Kolata (Karnataka)")),
                 ("Name the three animal dances.",
                  key("Mayilattam (peacock), Purulia Chhau (lion) and Pulikkali (tiger)")))),
        tip("Animal dances:", "copy the movements of an animal — like the peacock or the tiger.")))
    s.append(card(2, "Hastas — animal hand gestures", "147",
        do("\U0001F990", "Hand gestures that stand for animals."),
        answers((("Matsya hasta", key("fish")),
                 ("Kurma hasta", key("tortoise")),
                 ("Mayura hasta", key("peacock")),
                 ("Vyaghra hasta", key("tiger")),
                 ("Garuda hasta", key("eagle")),
                 ("Bhramari hasta", key("bee")))),
        tip("A hasta:", "is a hand gesture (mudra) used in Indian dance to show an animal, object or idea.")))
    s.append(card(3, "Match the movement to the emotion", "145",
        do("\U0001F642", "A suggested match for the worksheet."),
        answers((("A lion looking at his reflection", key("Anger") + " — it thinks a rival is challenging it"),
                 ("Looking up at the stars in the clear sky", key("Wonder")),
                 ("Animals not wanting to go to the lion", key("Fear")),
                 ("Looking at the plastic bottles in the lake", key("Sadness")),
                 ("The hare going to the lion", key("Bravery")),
                 ("The animals rejoicing after the lion falls in the well", key("Happiness")))),
        tip("Feelings, not facts:", "these are head-and-neck feelings, so a close emotion is fine — show it with your face and neck.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Hastas for the animal game", "151",
        do("\U0001F418", "Hand gestures to use while you act animals."),
        answers((("Which hasta shows an elephant's big ears?", key("Sarpasheersha hasta")),
                 ("Which hasta shows the elephant's trunk?", key("Simhamukha hasta")),
                 ("Which hasta shows a monkey's hands?", key("Mukula hasta")))),
        own("Stand in a circle and, when the teacher calls an animal, quickly show its movements using these hastas — or invent your own.")))
    s.append(card(2, "The Hunter and the Birds", "153",
        do("\U0001F54A️", "A Panchatantra story to dance."),
        answers((("How did the trapped pigeons escape the net?",
                  "they " + key("flew up together") + " with the net, then a mouse cut it"),
                 ("What does the story teach?",
                  "the " + key("strength of unity") + " — working as a team overcomes any hurdle"))),
        own("Pretend your arms are wings and act out flying, pecking at grain, and walking like a bird.")))
    s.append(card(3, "Bird flight formations", "155",
        do("\U0001F985", "Making shapes together is the start of choreography."),
        answers((("Making formations and standing in structures is the first step in what?",
                  key("choreography")),
                 ("Name two flight formations to try.", "a " + key("“V” formation") + " and a " + key("round formation")))),
        own("With your group, build a 'V' and a round bird-flight formation and move together to a 4-beat rhythm.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "Foot positions for dance", "157",
        do("\U0001F9B6", "The parts of the feet used in steps."),
        answers((("What is the 'Sama' position?",
                  key("feet together") + ", standing with complete balance"),
                 ("Name other foot movements used.",
                  key("heel front, toe front, heel side and cross toe")))),
        own("Try the stomp, heel, toe and cross-toe step combinations, counting 1 for the right foot and 2 for the left.")))
    s.append(card(2, "Vigorous and gentle movements", "164 and 165",
        do("\U0001F343", "Two qualities of movement."),
        answers((("What are vigorous movements?",
                  key("forceful") + " — like stomping hard, beating a big drum or jumping high"),
                 ("What are gentle movements?",
                  key("soft") + " — like tiptoeing, walking on your toes or picking a flower"))),
        tip("Same move, different feel:", "the very same movement can feel vigorous or gentle depending on how you do it.")))
    s.append(card(3, "Tick the animal movement", "165",
        do("\U0001F981", "Vigorous or gentle?"),
        answers((("A lion chasing a deer", key("Vigorous")),
                 ("An elephant caring for her baby", key("Gentle")),
                 ("A deer grazing grass", key("Gentle")),
                 ("A mouse running away from a cat", key("Vigorous")))),
        own("Make your own colourful paper dance-stick and use it as you try these vigorous and gentle movements.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Emotion and expression", "170",
        do("\U0001F60A", "How feelings show on us."),
        answers((("What is expressing emotion?", "showing on your " + key("face and body") + " what you feel"),
                 ("Complete the phrase: 'Face is the index of your ___.'", key("mind")),
                 ("Name the four emotions shown with emojis.",
                  key("happiness, fearfulness, anger and sadness")))),
        tip("Show it in dance:", "use footsteps, arm movements and hastas together to show each emotion.")))
    s.append(card(2, "Which emotion for each situation?", "172",
        do("\U0001F914", "A suggested feeling for each situation."),
        answers((("Your parents give you a surprise gift", key("Happiness")),
                 ("Someone is beating an animal", key("Anger (or sadness)")),
                 ("You see a rainbow", key("Wonder / joy")),
                 ("You are sick and cannot play with friends", key("Sadness")),
                 ("There is a storm", key("Fear")))),
        own("Draw an emoji of your own feeling for each situation — your honest emotion is the right answer.")))
    s.append(card(3, "Animal emotions", "173",
        do("\U0001F981", "Show a feeling without words."),
        own("Pick an animal from the Panchatantra story and show one of its emotions with your face and hand gestures, then let your friends guess the emotion.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Dances around the country", "175",
        do("\U0001F30D", "Each region has its own dance."),
        answers((("Chirmi dance is from which state?", key("Rajasthan")),
                 ("Chham dance is from which state?", key("Sikkim")),
                 ("Kommu Koya dance is from which state?", key("Andhra Pradesh")),
                 ("Sammi dance is from which state?", key("Punjab")))),
        tip("Culture:", "every region has its own unique music and dance along with its culture and traditions.")))
    s.append(card(2, "My dance and nature", "176",
        do("\U0001F33F", "Many local dances are connected to nature."),
        own("Choose a nature song (such as the Kannada 'Aadona Banni') and put together foot steps, hand gestures, gentle and vigorous movements and facial expressions to dance to its rhythm.")))
    s.append(card(3, "Learning my regional dance", "177",
        do("\U0001F3B6", "Find out about the dance of your own region."),
        own("Find out your region's dance style, its traditional music and any paintings of it, then choose one dance of your region and perform it.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Panchatantra and Arrangements of Objects.pdf",
         title="Panchatantra and Arrangements of Objects", unit="Bansuri &middot; Visual Arts", build=ch1),
    dict(number=2, file="02 - Textures in Nature.pdf",
         title="Textures in Nature", unit="Bansuri &middot; Visual Arts", build=ch2),
    dict(number=3, file="03 - Aqua World.pdf",
         title="Aqua World", unit="Bansuri &middot; Visual Arts", build=ch3),
    dict(number=4, file="04 - People in Action.pdf",
         title="People in Action", unit="Bansuri &middot; Visual Arts", build=ch4),
    dict(number=5, file="05 - Explore!.pdf",
         title="Explore!", unit="Bansuri &middot; Theatre", build=ch5),
    dict(number=6, file="06 - Imagine.pdf",
         title="Imagine", unit="Bansuri &middot; Theatre", build=ch6),
    dict(number=7, file="07 - Let's Create.pdf",
         title="Let’s Create", unit="Bansuri &middot; Theatre", build=ch7),
    dict(number=8, file="08 - Look Around.pdf",
         title="Look Around", unit="Bansuri &middot; Theatre", build=ch8),
    dict(number=9, file="09 - Sing and Play.pdf",
         title="Sing and Play", unit="Bansuri &middot; Music", build=ch9),
    dict(number=10, file="10 - Making Music.pdf",
         title="Making Music", unit="Bansuri &middot; Music", build=ch10),
    dict(number=11, file="11 - Songs and Stories.pdf",
         title="Songs and Stories", unit="Bansuri &middot; Music", build=ch11),
    dict(number=12, file="12 - Think, Feel, Create.pdf",
         title="Think, Feel, Create", unit="Bansuri &middot; Music", build=ch12),
    dict(number=13, file="13 - Sounds and Instruments.pdf",
         title="Sounds and Instruments", unit="Bansuri &middot; Music", build=ch13),
    dict(number=14, file="14 - My Body in Dance.pdf",
         title="My Body in Dance", unit="Bansuri &middot; Dance", build=ch14),
    dict(number=15, file="15 - My Dance Tells Stories.pdf",
         title="My Dance Tells Stories", unit="Bansuri &middot; Dance", build=ch15),
    dict(number=16, file="16 - Creating My Dance.pdf",
         title="Creating My Dance", unit="Bansuri &middot; Dance", build=ch16),
    dict(number=17, file="17 - Emotion and Expression in Dance.pdf",
         title="Emotion and Expression in Dance", unit="Bansuri &middot; Dance", build=ch17),
    dict(number=18, file="18 - Dances Around Me.pdf",
         title="Dances Around Me", unit="Bansuri &middot; Dance", build=ch18),
]
