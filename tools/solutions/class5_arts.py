"""Class 5 Arts — "Bansuri" (English): illustrated solution cards.

Bansuri is the Grade 5 arts/activity book, with four sections — Visual Arts
(Ch 1-5), Theatre (Ch 6-9), Music (Ch 10-14) and Dance (Ch 15-19). It is an
activity book: most tasks are the child's own creative work (drawing, singing,
acting, dancing), so those are marked own(...). Factual answers are given only
where the book states facts — colour names, design principles, folk art forms
and their states, instrument families, musical terms, hand gestures and so on.
Every fact is checked against the official NCERT pages (eebu1 series, Reprint
2026-27) that were downloaded and read; no "correct" answer is invented for an
open or creative task.
"""
from solution_kit import *  # noqa: F401,F403


# ================================================================ VISUAL ARTS

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The wheel and the parts of a picture", "4 to 7",
        answers((("How old is the wheel, and what was it first used as?", "the wheel was invented more than " + key("5000 years ago") + " as a " + key("potter's wheel") + "; later it was used in carts and chariots"),
                 ("What are the parts of a picture or artwork called?", key("visual elements")),
                 ("What do we look for in a vehicle before drawing it?", "its " + key("geometrical shapes") + " (circles, rectangles, triangles), its details and its shadow"))),
        tip("Just like a machine:", "a bicycle has a seat, a bell, a pedal and a handlebar — and a picture, too, is made of parts called visual elements.")))
    s.append(card(2, "Draw, build and design", "5 to 11",
        own("Drawing a vehicle, making a pattern from vehicle parts, solving the parts puzzle, building a model of your dream vehicle and designing a better bus stop are all your own creative artwork. Choose your own shapes, colours and road-safety message.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Primary, secondary, warm and cool colours", "16, 17",
        answers((("What are primary colours?", "colours that " + key("cannot be made by mixing") + " others — " + key("red, blue and yellow")),
                 ("What is a secondary colour?", "the colour made when " + key("two primary colours are mixed")),
                 ("Which colours are warm, and which are cool?", "warm — " + key("red, yellow, orange") + "; cool — " + key("blue, green, purple")))),
        tip("The colour wheel:", "it is the artist's tool for seeing how colours mix and how warm and cool colours sit together.")))
    s.append(card(2, "Spaces in a picture and low relief", "14, 18, 19",
        answers((("Name the three spaces in a picture.", key("foreground") + " (nearest, big, most detail), " + key("middle ground") + " (behind the subject) and " + key("background") + " (farthest, least detail, light colours)"),
                 ("What is low relief?", "a design whose lines feel " + key("raised") + ", not flat — like dried " + key("mehndi") + " on the skin, or a carving"),
                 ("What is mehndi made from?", "a paste of fresh or dried " + key("henna leaves") + ", filled into a cone and applied on the palms, arms and feet"))),
        tip("Depth in a drawing:", "putting the main subject in the foreground and lighter, smaller things in the background makes a flat picture look deep.")))
    s.append(card(3, "Your scenes of seasons and times", "19 to 21",
        own("Listing the colours of the seasons and of the sky at different times, and drawing outdoor scenes for a chosen season and time of day, are your own observations and artwork.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Shadows and shadow puppetry", "24, 26",
        answers((("When is a shadow formed?", "when " + key("light is blocked") + " by an object or a living creature, a shadow falls on the surface behind it"),
                 ("What is shadow puppetry?", "an ancient art form where " + key("light passes through puppets") + " to cast moving, colourful shadows that tell stories"),
                 ("In which states is it still practised?", key("Andhra Pradesh, Telangana, Odisha, Tamil Nadu, Kerala, Karnataka") + " and " + key("Maharashtra")),
                 ("What are the puppets traditionally made of?", key("leather") + " (today other materials are used too)"))),
        tip("Same thing, new shape:", "a shadow can look quite different from the object that made it — that is what makes shadow play magical.")))
    s.append(card(2, "Emoticons, emojis and the storyboard", "28, 30",
        answers((("What is an emoticon?", "a simple face made from " + key("punctuation marks") + " — tilt your head to read it"),
                 ("What do these emoticons show?", key(":-) happy") + ", " + key(":-( sad") + ", " + key(";-) winking") + ", " + key(":-P tongue out")),
                 ("How is an emoji different from an emoticon?", "an emoji is a " + key("more detailed picture") + " used in online messages"),
                 ("What is a storyboard?", "a set of drawings that " + key("narrates the moments of a story") + " in order — like a comic, used to plan plays, films and animation"))),
        tip("Our face tells the story:", "we read a person's mood from their face, so artists show emotion through facial expressions and body postures.")))
    s.append(card(3, "Your shadow creatures and emojis", "24 to 31",
        own("Making shadow creatures with your body, drawing them, turning them into a story, designing your own personal emojis and building a four-scene storyboard of someone's day are all your own creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Navagunjara — a being of nine animals", "33, 34",
        answers((("What is the Navagunjara?", "an imaginary being from Indian (Odia) tradition, made of parts of " + key("nine different beings") + "; it stands on three legs and a human hand holds a flower"),
                 ("Which animals make up the nine parts?", "in the traditional Navagunjara — crown of a " + key("cock") + ", beak of a " + key("parrot") + ", neck of a " + key("peacock") + ", hump of a " + key("bull") + ", belly of a " + key("lion") + ", front leg of an " + key("elephant") + ", one hind leg of a " + key("tiger") + ", the other of a " + key("horse") + ", and a " + key("serpent") + " for a tail"))),
        tip("Ask for the story:", "the book asks you to find out the Navagunjara story from your teacher or parents — it comes from the Mahabharata tradition of Odisha.")))
    s.append(card(2, "Your own imaginary being", "35 to 39",
        own("Choosing the qualities of a person, animal, plant and object, combining them into your ideal being, naming it, and drawing it in a world of its own are all your own imagination and artwork.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Poster design — emphasis and hierarchy", "42 to 46",
        answers((("What is a poster made of?", "a mix of " + key("visuals and words") + " that catch attention and share a message quickly"),
                 ("What is the design principle of emphasis?", "giving " + key("importance to one part") + " more than others, so the eye goes there first"),
                 ("How can a part be emphasised?", "by making its " + key("size big") + ", its " + key("colour bright") + ", or by " + key("highlighting or underlining") + " it"),
                 ("What is the Order of Importance (hierarchy)?", "arranging parts from " + key("most to least important") + " — like big, bold newspaper headlines read first and small details last"))),
        tip("Why it works:", "emphasis and hierarchy guide the viewer's eye, so the main message is understood in a glance.")))
    s.append(card(2, "Make your own poster and card", "46 to 50",
        own("Choosing your message, planning the images and text, drawing a rough layout on an A3 sheet with a 3 cm margin, and creating an invitation card are your own design work.")))
    return s


# =================================================================== THEATRE

# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What is a scene, and stage etiquette", "55, 56",
        answers((("What makes a part of a play a 'scene'?", "it " + key("takes the story forward") + ", happens in a " + key("specific place and time") + ", and has something " + key("interesting or dramatic")),
                 ("What should you DO on stage?", key("speak clearly and loudly") + ", " + key("stay in character") + " and " + key("respect your fellow actors")),
                 ("What should you NOT do on stage?", "do not " + key("turn your back to the audience") + ", do not " + key("talk backstage") + ", and do not " + key("block others") + " from being seen"))),
        tip("Stage etiquette:", "these are the behaviour rules that make a show pleasant for both the actors and the audience.")))
    s.append(card(2, "Where, When and Who of a scene", "57 to 60",
        answers((("How do you establish the place (Where)?", "arrange " + key("sets, props and costumes") + " that suit the location — chairs and a table for a home, files and laptops for an office"),
                 ("How do you show the time (When)?", "the " + key("time period") + " through costumes and language, and the " + key("time of day") + " through actions and speech"),
                 ("A character eats breakfast in a hurry, worried about being late for school. What time is it?", key("morning")),
                 ("How should a character's nature be shown?", "not by announcing it, but " + key("through the action and dialogue") + " of the scene itself"))),
        tip("Show, don't tell:", "the audience should learn the place, time and character from what happens, not from someone announcing it.")))
    s.append(card(3, "Guess Where, Time it Right and the scene", "58 to 61",
        own("Acting out a place for others to guess, showing a time of day, and performing a full scene with your group are your own creative drama work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Stitching a story — the storyboard", "63 to 65",
        answers((("What is stitching?", "joining or attaching things, especially fabric, using " + key("stitches") + " — loops or turns of thread"),
                 ("How is making a story like stitching?", "different situations are " + key("connected") + " to each other, just as a needle joins different pieces of cloth"),
                 ("What is the 'flow' of a story?", "the " + key("continuity") + " of situations, so they do not seem like unconnected pieces"),
                 ("What is a storyboard, and who uses it?", "a sequence of pictures that " + key("connects the situations") + " of a story; it is used by " + key("professionals and film-makers")))),
        tip("A tailor of tales:", "like a tailor joins cloth, you join situations — and small added bits in between give the story its flow.")))
    s.append(card(2, "Build your own story", "66, 67",
        own("Inventing situations, changing their order, adding your own connecting ideas and enacting the story with your group are your own creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "The five steps and the timeline of a play", "69 to 74",
        answers((("What are the five steps of putting up a play?", key("1. storyboard and script, 2. planning, 3. timeline, 4. rehearsals, 5. the show")),
                 ("How long should the play be?", "short and simple — about " + key("5 to 8 minutes")),
                 ("How early should you start planning?", "at least " + key("15 to 20 days") + " before the show date"),
                 ("Name the different teams a play needs.", key("story and script, stage set, props, make-up, costume, music and sound, acting and dance")))),
        tip("The stars behind the curtain:", "a play shines because of the backstage (tech) team too, not only the actors on stage.")))
    s.append(card(2, "Rehearsals and beating nervousness", "75 to 80",
        answers((("In what order do rehearsals go?", key("script reading") + ", " + key("casting") + ", " + key("scene blocking") + ", practise with dialogue and movement, then the " + key("full play")),
                 ("What is the best way to beat nervousness?", key("rehearsal") + " — practice and more practice, including a full final run-through"),
                 ("What should you avoid the day of a show?", "do not eat a " + key("heavy meal") + ", do not be " + key("late") + ", avoid " + key("videos or games") + ", and " + key("sleep well") + " the night before"))),
        tip("Nerves are normal:", "even professional actors feel nervous — a little nervousness can actually help you perform better.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Folk theatre forms of India", "84, 85",
        match([("\U0001F3AD", "Jatra"), ("\U0001F3AD", "Nautanki"), ("\U0001F3AD", "Bhand Pather"),
               ("\U0001F3AD", "Tamasha"), ("\U0001F3AD", "Yakshagana"), ("\U0001F3AD", "Koodiyattam")],
              [("", "West Bengal, Odisha, Assam"), ("", "Uttar Pradesh"), ("", "Kashmir"),
               ("", "Maharashtra"), ("", "Karnataka"), ("", "Kerala")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]),
        tip("More forms to know:", "Chhau (Odisha/Jharkhand/WB), Maach (MP), Nacha (Chhattisgarh), Swang (Haryana), Bhavai and Garba theatre (Gujarat), Therukoothu (Tamil Nadu), Ankia Naat (Assam).")))
    s.append(card(2, "How to review a performance", "86, 87",
        answers((("What should a good reviewer do?", key("watch carefully") + ", " + key("understand the story and plot") + ", notice the " + key("audience reactions") + " and " + key("make notes")),
                 ("How do you share your opinion about a show?", "share " + key("honestly") + " — give praise for the good, and say the weak points " + key("kindly") + ", so the performer is encouraged, not hurt"))),
        tip("Be a kind critic:", "every show has strong and weak points; how you say the weak ones matters as much as what you say.")))
    s.append(card(3, "Map the drama and critics' corner", "85, 87",
        own("Matching the theatre forms on the India map, performing your own short situation and reviewing other groups are your own classroom work.")))
    return s


# ===================================================================== MUSIC

# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Singing together, beatboxing and a cappella", "96, 98, 99",
        answers((("What should a group keep the same while singing?", "everyone should " + key("start and stop together") + " and sing in the same " + key("pitch, tempo and volume")),
                 ("What is a duet and a trio?", "singing with one partner is a " + key("duet") + " (two); with two partners it is a " + key("trio") + " (three)"),
                 ("What is beatboxing?", "making the " + key("sounds of drums with your mouth") + " (also called vocal percussion)"),
                 ("What is a cappella?", "a style where " + key("all the parts are sung by voices") + ", with no instruments"))),
        tip("Blend your voices:", "good group singing is not about one loud voice — it is many voices blending into one.")))
    s.append(card(2, "Sing, clap and play", "95 to 99",
        own("Singing the prayer and folk songs, clapping the time, singing with accompaniment, the cup song and trying beatboxing patterns are your own practice and performance.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Words to describe music", "102",
        answers((("Pitch", "whether a sound is " + key("high or low")),
                 ("Melody", "the " + key("tune") + " made by a pattern of notes"),
                 ("Rhythm", "the " + key("beat") + " and the pattern of sound and silence"),
                 ("Tempo", "the " + key("speed") + " of the music — fast or slow"),
                 ("Harmony", "the sound of " + key("two or more notes") + " played together"),
                 ("Timbre", "the " + key("quality") + " that makes one voice or instrument sound different from another"),
                 ("Dynamics", "the " + key("volume") + " — whether it gets louder or softer"))),
        tip("A musician's toolbox:", "these words let you describe exactly how a piece of music sounds and feels.")))
    s.append(card(2, "Your music-around-me chart", "101, 102",
        own("Making a chart of the sounds and music in your day, recording sounds around you and describing them with these words are your own observations.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "The four families of instruments", "106",
        answers((("Into how many categories are musical instruments divided?", key("four")),
                 ("Name the four families.", key("string") + " (tata vadya), " + key("wind") + " (sushira vadya), " + key("percussion") + " (avanaddha vadya) and " + key("solid") + " (ghana vadya)"))),
        tip("Know the family:", "listen for how a sound is made — plucked string, blown wind, struck skin, or a ringing solid — to place an instrument in its family.")))
    s.append(card(2, "Santoor, Rudraveena and Ektara", "108 to 110",
        answers((("What is the geometrical shape of a santoor?", key("a trapezoid")),
                 ("Tell two facts about the santoor.", "it is played by striking " + key("mallets (mizrab)") + " on its strings, has about " + key("100 strings") + ", comes from " + key("Kashmir") + ", and is called Shatatantri Veena in old texts"),
                 ("What is the rudraveena?", "a large " + key("plucked string") + " instrument with two resonators (thumba), used for Hindustani " + key("dhrupad") + " music"),
                 ("What is an ektara?", "a " + key("one-stringed") + " instrument that gives a drone and sometimes plays a tune"))),
        tip("Pandit Shivkumar Sharma:", "he and Pandit Bhajan Sopori won the santoor its place in Hindustani classical music.")))
    s.append(card(3, "Decorate and make an instrument", "108, 110",
        own("Decorating the rudraveena and making your own ektara from a coconut shell and wire are your own craft work.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Dhwani, Naada and the seven notes", "113, 114",
        answers((("What is Dhwani?", key("sound") + " — all the sounds around us, musical or not"),
                 ("What is Naada?", key("musical sound") + " — a pleasant sound with a steady, regular pattern of vibration"),
                 ("Where did Indian classical notes evolve from?", "the ritual chanting of the " + key("Samaveda")),
                 ("What were the first three notes?", key("Udatta") + " (medium), " + key("Anudatta") + " (lower) and " + key("Svarita") + " (higher) — these grew into the seven notes (sapta swara)"))),
        tip("From chant to song:", "the seven swaras we sing today grew out of just three notes used in Vedic chanting.")))
    s.append(card(2, "Box breathing, classical forms and riyaaz", "113, 116, 122",
        answers((("What is box breathing?", "breathe in, hold, breathe out and hold, each for " + key("four counts") + " — it steadies the breath for singing and calms the mind"),
                 ("What are the two classical music forms of India?", key("Carnatic") + " and " + key("Hindustani")),
                 ("What is regular music practice called?", key("riyaaz") + " (also abhyaasa or saadhakam) — many great artists practise 6 to 8 hours a day"))),
        tip("Breath is the engine:", "smooth, regulated breathing powers singing the way an engine powers a car.")))
    s.append(card(3, "Sargam patterns and practice journal", "115, 122",
        own("Completing and singing the sargam / swara patterns and keeping a practice journal of your riyaaz are your own practice.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Musicians who inspire us", "128",
        answers((("Who was DK Pattammal?", "an eminent " + key("Carnatic vocalist") + ", born in " + key("1919") + ", who sang patriotic songs; she was the " + key("first woman") + " to sing Ragam Thanam Pallavi on stage"),
                 ("Who is Purna Das Baul?", "an " + key("eighth-generation Baul") + " musician from Bengal, born in " + key("1933") + ", who has performed in over " + key("168 countries")),
                 ("Who are the Bauls?", "a group from " + key("Bengal") + " who believe music is the main form of spiritual expression"))),
        tip("Different paths:", "some musicians inspire us by overcoming hardship, others by working tirelessly for excellence.")))
    s.append(card(2, "Choosing music and your speech", "125 to 129",
        own("Choosing music for each part of the Monkey and the Crocodile story, comparing two songs, and preparing a speech on a musician who inspires you are your own creative and personal work.")))
    return s


# ====================================================================== DANCE

# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Hand gestures (hastas) in daily life", "137, 138",
        answers((("Where does a movement start and end?", "from a " + key("still point") + ", then it returns to a " + key("stopping posture")),
                 ("What do these hand gestures stand for?", key("Tripataka") + " — a flag; " + key("Kartarimukha") + " — scissors; " + key("Trishula") + " — a three / trishul; " + key("Katakamukha") + " — wearing earrings"),
                 ("A few more gestures and their meanings?", key("Utsanga") + " — hugging; " + key("Swastika") + " — an alligator; " + key("Karkata") + " — stretching the limbs; " + key("Dola") + " — standing in equal posture"))),
        tip("Hands that speak:", "hand gestures (hastas) are a powerful way to show meanings and tell stories in dance.")))
    s.append(card(2, "Arms and eyes in geometrical shapes", "139 to 141",
        answers((("In what shapes can the arms move?", key("circular") + " (a big circle), " + key("semi-circular") + " (like the letter C), " + key("horizontal") + ", " + key("vertical") + " and " + key("diagonal")),
                 ("Which imaginary lines do the eyes follow?", key("parallel, horizontal, diagonal") + " and " + key("circular") + " lines — this also strengthens the eye muscles"))),
        tip("The whole body dances:", "arms, eyes and eyebrows all join in to shape movement and express feeling.")))
    s.append(card(3, "Your dance and gesture sentences", "135 to 141",
        own("The welcome dance, the statue game, framing a sentence only with hand gestures and making up your own arm movements are your own creative dance.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "Rhythm and tempo", "143, 144",
        answers((("What is rhythm?", "keeping a " + key("constant beat") + " — like a steady four-beat count"),
                 ("What is tempo?", "the " + key("speed of the rhythm") + "; changing it faster or slower is a change of tempo"),
                 ("You walk 8 beats, then take 16 quick steps in the same 8 beats. What changed?", "the " + key("tempo became faster") + " — twice as fast — while the beats stayed the same"))),
        tip("Same beat, new speed:", "rhythm is the steady pulse; tempo is how fast or slow you move to that pulse.")))
    s.append(card(2, "Your jumps, spins and combinations", "145 to 151",
        own("Combining steps, jumps (jham) and spins (thei) with four- and three-beat rhythms, and matching arm and feet movements to sargam, are your own dance practice.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Match the dance to its state", "155",
        match([("\U0001F483", "Ghoomar"), ("\U0001F483", "Bhangra"), ("\U0001F483", "Garba"),
               ("\U0001F483", "Lavani"), ("\U0001F483", "Bihu"), ("\U0001F483", "Rauf"),
               ("\U0001F483", "Yakshagana"), ("\U0001F483", "Kathakali")],
              [("", "Rajasthan"), ("", "Punjab"), ("", "Gujarat"),
               ("", "Maharashtra"), ("", "Assam"), ("", "Kashmir"),
               ("", "Karnataka"), ("", "Kerala")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7)]),
        tip("More from the wheel:", "Chapeli is from Uttarakhand, and Chhau is danced in Jharkhand, Odisha and West Bengal.")))
    s.append(card(2, "Your dance collage and patriotic dance", "153 to 156",
        own("Collecting and imitating dance pictures, spinning the dance wheel, and setting a patriotic song like Vande Mataram to hand gestures and steps are your own creative dance.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Emotions, gestures, props and senses", "159, 161, 163",
        answers((("Which gesture suits each emotion?", "anger — " + key("suchi") + " (go away); joy — " + key("pushpaputa") + " (holding flowers); sadness — " + key("utsanga") + " (wanting a hug); hiding — " + key("samputa")),
                 ("Name some props used in Indian dances.", key("sticks") + " in Garba (Gujarat) and " + key("bamboo poles") + " in the Cheraw dance (Mizoram)"),
                 ("Which dances play with an imaginary ball?", "the " + key("Panthattam of Mohiniattam") + " and the " + key("Kanduk khel of Manipuri")),
                 ("What are the five senses?", key("seeing, hearing, smelling, tasting and feeling")))),
        tip("The eyes are a mirror:", "coordinated eyes, eyebrows and hand gestures let a dancer show feelings and tell a whole story.")))
    s.append(card(2, "Your emotions and storytelling dance", "158 to 164",
        own("Expressing emotions with your eyes and hands, showing two opposite emotions, using real and imaginary props, and dancing a story through your five senses are your own creative dance.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "My dance and my neighbour's dance", "166, 167",
        answers((("What can you compare between two folk dances?", "their " + key("name") + ", " + key("costume") + ", " + key("main instrument") + " and " + key("props")),
                 ("Does every region of India have a dance?", key("Yes") + " — every region has one or more traditional, folk or ritual dances"))),
        tip("Learn from a practitioner:", "the best way to learn a regional dance is from an artist who performs it — on a field trip or in a workshop.")))
    s.append(card(2, "Learn, compare and perform", "166 to 168",
        own("Learning your regional dance from a practitioner, learning a neighbouring region's dance, filling the comparison table and presenting the finale are your own work.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Objects on the Move.pdf",
         title="Objects on the Move", unit="Bansuri &middot; Visual Arts", build=ch1),
    dict(number=2, file="02 - Peeping Out of the Window.pdf",
         title="Peeping Out of the Window", unit="Bansuri &middot; Visual Arts", build=ch2),
    dict(number=3, file="03 - Picturing Stories.pdf",
         title="Picturing Stories", unit="Bansuri &middot; Visual Arts", build=ch3),
    dict(number=4, file="04 - Imaginary Beings.pdf",
         title="Imaginary Beings", unit="Bansuri &middot; Visual Arts", build=ch4),
    dict(number=5, file="05 - Spreading the Message.pdf",
         title="Spreading the Message", unit="Bansuri &middot; Visual Arts", build=ch5),
    dict(number=6, file="06 - Create a Scene.pdf",
         title="Create a Scene", unit="Bansuri &middot; Theatre", build=ch6),
    dict(number=7, file="07 - Stitch it for a Story.pdf",
         title="Stitch it for a Story", unit="Bansuri &middot; Theatre", build=ch7),
    dict(number=8, file="08 - Time, Team, Technique.pdf",
         title="Time, Team, Technique", unit="Bansuri &middot; Theatre", build=ch8),
    dict(number=9, file="09 - View and Review.pdf",
         title="View and Review", unit="Bansuri &middot; Theatre", build=ch9),
    dict(number=10, file="10 - Sing and Play.pdf",
         title="Sing and Play", unit="Bansuri &middot; Music", build=ch10),
    dict(number=11, file="11 - Music Around Me.pdf",
         title="Music Around Me", unit="Bansuri &middot; Music", build=ch11),
    dict(number=12, file="12 - Sounds and Instruments.pdf",
         title="Sounds and Instruments", unit="Bansuri &middot; Music", build=ch12),
    dict(number=13, file="13 - Building Blocks.pdf",
         title="Building Blocks", unit="Bansuri &middot; Music", build=ch13),
    dict(number=14, file="14 - Ideas and Inspiration.pdf",
         title="Ideas and Inspiration", unit="Bansuri &middot; Music", build=ch14),
    dict(number=15, file="15 - My Everyday Activities in Modes of Dance.pdf",
         title="My Everyday Activities in Modes of Dance", unit="Bansuri &middot; Dance", build=ch15),
    dict(number=16, file="16 - Dancing with Rhythm and Tempos.pdf",
         title="Dancing with Rhythm and Tempos", unit="Bansuri &middot; Dance", build=ch16),
    dict(number=17, file="17 - Dances of My Nation.pdf",
         title="Dances of My Nation", unit="Bansuri &middot; Dance", build=ch17),
    dict(number=18, file="18 - My Dance Expresses Emotions and Narrates Stories.pdf",
         title="My Dance Expresses Emotions and Narrates Stories", unit="Bansuri &middot; Dance", build=ch18),
    dict(number=19, file="19 - My Dance and Your Dance.pdf",
         title="My Dance and Your Dance", unit="Bansuri &middot; Dance", build=ch19),
]
