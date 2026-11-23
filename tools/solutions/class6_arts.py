"""Class 6 Arts — "Kriti I" (English): illustrated solution cards.

Kriti I is the Grade 6 arts/activity book, with four sections — Visual Arts
(Ch 1-5), Music (Ch 6-11), Dance (Ch 12-16) and Theatre (Ch 17-21). It is an
activity book: most tasks are the child's own creative work (drawing, singing,
acting, dancing), so those are marked own(...). Factual answers are given only
where the book states facts — colour terms, design principles, art/craft forms
and their regions, artists, instrument families, musical and dance terms, and so
on. Every fact is checked against the official NCERT pages (fekr1 series, Reprint
2026-27) that were downloaded and read; no "correct" answer is invented for an
open or creative task.
"""
from solution_kit import *  # noqa: F401,F403


# ================================================================ VISUAL ARTS

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Still life and seeing like an artist", "4, 6",
        answers((("What is a still life?", "an artwork that arranges a group of " + key("objects that do not move") + " — flowers, fruits, vegetables, tools or household things — chosen and placed with care"),
                 ("Why is it called a 'still life'?", "the objects are " + key("still") + " and do not move, yet in the artwork they are given a new " + key("'life'")),
                 ("What is the riddle's answer: 'wherever you go, I follow, I have no face or form, you can see me but cannot touch me'?", key("a shadow")),
                 ("How do we make a flat drawing look three-dimensional?", "by adding " + key("depth, light and shade") + " — pencil strokes from light to medium to dark tones, and the object's shadow"))),
        tip("Through an artist's eyes:", "artists study and arrange objects to make drawings, paintings, sculptures and photographs — these are called still life.")))
    s.append(card(2, "Perspective and the six limbs of art", "8, front matter",
        answers((("What is perspective in a drawing?", "editing a drawing so it shows " + key("dimension and depth") + ", giving the feeling of " + key("three-dimensional space")),
                 ("Name the seven elements (visual elements) of art.", key("line, shape, form, colour, value, texture") + " and " + key("space")),
                 ("What are the six limbs of art (shadanga)?", key("knowledge of appearance, proportion, emotions, aesthetics, similarity") + " and " + key("skilful use of tools and colours")))),
        tip("From the Vishnudharmottara Purana:", "the shadanga, or six limbs, are an ancient Indian idea of what makes a complete artwork.")))
    s.append(card(3, "Amrita Sher-Gil", "6",
        answers((("Who was Amrita Sher-Gil?", "an important " + key("modern Indian woman artist") + ", born in " + key("1913") + "; her mother was from Hungary and her father from India"),
                 ("Where did she study art, and what did she paint?", "she studied art in " + key("Paris") + ", returned to India at 21, and painted the " + key("life of common Indian people") + " in rich, earthy colours"))),
        tip("Observe to create:", "Sher-Gil travelled through small towns and villages with her canvases and paints, drawing from real life around her.")))
    s.append(card(4, "Draw, shade and make a flipbook", "4 to 9",
        own("Exploring and drawing objects from your surroundings, drawing in one continuous line, drawing from three angles, mapping light and shade, drawing furniture in perspective, making your own still life and a flipbook that makes an object move are all your own creative artwork.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Natural colours and how they are made", "13, 14",
        answers((("Where do natural colours come from?", "from " + key("plants, flowers, fruits, roots, soil, stones, minerals and charcoal") + " — for example turmeric makes dal yellow and lapis lazuli gives blue"),
                 ("What are the steps to make a natural colour?", key("1. source raw material, 2. powder and filter it, 3. add a binder, 4. apply") + " it to the artwork"),
                 ("What is a binder, and name some natural ones.", "a binder makes the colour " + key("stick to the surface") + "; natural binders are " + key("gum arabic") + " (sap of the babul tree), " + key("oils, milk, egg white and egg yolk")))),
        tip("Colour from the earth:", "before ready-made paints, people made their own colours from nature and used them for all kinds of art.")))
    s.append(card(2, "Colour tints and shades", "15",
        answers((("How do we make a colour tint?", "by adding " + key("white") + " to a colour  (Colour + White = Tint)"),
                 ("How do we make a colour shade?", "by adding " + key("black") + " to a colour  (Colour + Black = Shade)"),
                 ("Why are tints and shades useful in art?", "they let an artist show different " + key("moods and emotions") + ", from bright to dull or light to dark"))),
        tip("Like our moods:", "colours can be made vibrant, intense, pale or dark — just as our moods change through the day.")))
    s.append(card(3, "Surfaces and materials artists have used", "17",
        match([("\U0001FAA8", "Rock surface"), ("\U0001F3DB️", "Fresco surface"), ("\U0001F33F", "Leaf surface"),
               ("\U0001F3E0", "Wall / floor"), ("\U0001F9F5", "Cloth surface")],
              [("", "Earth colours — Bhimbetka"), ("", "Earth & mineral colours — Ajanta"), ("", "Natural colours — palm leaf"),
               ("", "Rice flour, earth colours — Kolam"), ("", "Natural dyes — Kalamkari")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("Before paper:", "artists painted on rocks, cave walls, mud plaster, palm leaves, wood and cloth, and carved terracotta, stone, bone, leather, wood and metal.")))
    s.append(card(4, "Your nature walk and natural-colour art", "11 to 16",
        own("The nature walk, the field trip to an artist's studio, making your own natural colours, creating an artwork with them, and mapping tints and shades from nature are your own observations and artwork.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "What is a portrait?", "21, 22",
        answers((("What is a portrait?", "a way of depicting a person where the focus is on the " + key("face, head, neck and shoulders") + " (it may include other parts of the body too)"),
                 ("Which parts make up every face?", key("eyes, eyebrows, nose, mouth, ears") + " and " + key("hair") + " — yet everyone looks different because of their shape, size and spacing"))),
        tip("Same parts, different faces:", "a portrait artist observes the shape of the face and the size and spacing of each feature to capture a likeness.")))
    s.append(card(2, "The Buddha in different periods and styles", "22",
        match([("\U0001F9D8", "Gandhar style"), ("\U0001F9D8", "Mathura style"), ("\U0001F9D8", "Ajanta style"),
               ("\U0001F9D8", "Sarnath style"), ("\U0001F9D8", "Thanka style")],
              [("", "Kushan Period, 100 BCE-400 CE"), ("", "Kushan Period, 300 CE"), ("", "Gupta Period, 500 CE"),
               ("", "Gupta Period, 500 CE"), ("", "painted scroll style")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("One subject, many styles:", "the Buddha has been shown by artists across many time periods and regions, each with its own facial features and style.")))
    s.append(card(3, "Your portraits and people in their roles", "21 to 24",
        own("Making a portrait of your partner, building a class group-portrait, drawing yourself in the roles you dream of, and drawing people around you in their different roles and clothes are all your own creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Origami and the thousand paper cranes", "26",
        answers((("What is origami?", "the art of " + key("folding paper") + ", which " + key("originated in Japan") + " and has spread across the world"),
                 ("Who was Sadako?", "a young Japanese girl who fell ill from the " + key("atomic bombing of Hiroshima (1945)") + "; she began making " + key("1000 paper cranes") + " hoping to live, and made 644 before she died"),
                 ("What has the paper crane become?", "a " + key("symbol of peace") + "; people send paper cranes to the Children's Peace Monument in Japan"))),
        tip("A fold with a meaning:", "a simple square of paper, folded with care, can become a crane that stands for hope and peace.")))
    s.append(card(2, "Paper cutting — Sanjhi and buntings", "27",
        answers((("What is Sanjhi?", "a traditional " + key("paper-cutting art") + " practised in " + key("Mathura") + " and nearby Uttar Pradesh; it was first used as a " + key("stencil for rangoli")),
                 ("What are buntings?", key("paper, cloth or plastic decorations") + " hung on strings during festivals, made colourful by cutting out shapes and patterns"),
                 ("What must you remember while paper cutting?", "follow all " + key("safety precautions") + " while handling scissors and sharp tools"))),
        tip("Cut to decorate:", "folding and cutting paper turns a plain sheet into lanterns, stencils and festive buntings.")))
    s.append(card(3, "Fold, cut and decorate", "25 to 28",
        own("Folding a paper crane and other shapes, planning your own stencils, and making lanterns and buntings by paper cutting are all your own craft work.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Seals and what they tell us", "30",
        answers((("What can a seal have on it?", "a " + key("picture symbol") + " or " + key("text") + " (often both, in different scripts)"),
                 ("What do seals tell us?", "they give clues about the " + key("lives, routines, social positions and beliefs") + " of people, societies, kingdoms and institutions"),
                 ("How can you test a seal or make a print?", "press objects (or a carved seal) onto " + key("wet clay or dough") + " to leave an " + key("impression") + ", or ink a flat seal and stamp it on paper"))),
        tip("A mark that stands for you:", "a seal is a small design that can be stamped again and again, each time leaving the same image.")))
    s.append(card(2, "Hand block printing", "33",
        answers((("What is hand block printing?", "a " + key("carved wooden block") + ", with its pattern " + key("raised") + ", is coated with colour and " + key("pressed on cloth") + " again and again to make a continuous pattern"),
                 ("What are such textiles called?", key("hand block printed textiles")),
                 ("Name a famous hand block printed textile and its region.", key("Ajrakh") + ", practised in " + key("Kutch, Gujarat")))),
        tip("The same block, over and over:", "like a rubber stamp on an ink pad, a printing block repeats one design to cover a whole cloth.")))
    s.append(card(3, "Make your own seal and prints", "31 to 33",
        own("Designing your personal symbol, carving or shaping a seal from clay, cardboard, rubber or sponge, testing it and printing a repeated pattern are all your own craft work.")))
    return s


# ===================================================================== MUSIC

# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "How music carries emotion", "36, 37",
        answers((("How does music influence us?", "it can " + key("evoke emotions") + " and influence our thoughts and feelings; listening and creating music can bring us joy"),
                 ("Can we feel a song's emotion if we do not know the words?", key("Yes") + " — music carries feeling through its " + key("melody and rhythm") + ", even when the lyrics are in an unfamiliar language"),
                 ("What is music-evoked memory?", "when a song " + key("triggers memories") + " of past events and the people who were part of them"))),
        tip("A feeling you can hear:", "the same tune can make us feel happy, calm or excited — music speaks straight to our emotions.")))
    s.append(card(2, "Listen, remember and draw music", "36 to 40",
        own("Listening to songs and noting the feelings they bring, collecting songs that hold memories, making a playlist, and drawing a picture to represent a piece of music are your own responses and artwork.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Melody and rhythm instruments", "48, 49",
        answers((("What are the two components of music used to group instruments?", key("melody") + " and " + key("tempo") + " — so instruments are either " + key("melody") + " or " + key("rhythm") + " instruments"),
                 ("Name two melody instruments.", key("veena") + " and " + key("flute") + " (also violin, santoor, shehnai, harmonium)"),
                 ("Name two rhythm instruments.", key("tabla") + " and " + key("dhol") + " (also ghatam, morsing, khartal)"))),
        tip("Tune or beat:", "melody instruments carry the tune; rhythm instruments keep the beat.")))
    s.append(card(2, "The four families of instruments", "49",
        match([("\U0001FA95", "String (Tata)"), ("\U0001F3BA", "Wind (Sushira)"), ("\U0001F941", "Percussion (Avanaddha)"),
               ("\U0001F514", "Solid (Ghana)")],
              [("", "plucked, bowed or struck strings — veena, violin, santoor"),
               ("", "blown air — flute, shehnai, harmonium, shankh"),
               ("", "a struck skin — tabla, dhol"),
               ("", "a ringing solid — ghatam, morsing, khartal")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Listen for how the sound is made:", "a plucked or bowed string, blown air, a struck skin, or a ringing solid tells you the family.")))
    s.append(card(3, "Ustad Bismillah Khan", "48",
        answers((("Who was Ustad Bismillah Khan?", "one of the greatest " + key("shehnai") + " players of India and a " + key("Bharat Ratna") + " awardee; he made the shehnai popular in Hindustani classical music"),
                 ("Why is he specially remembered?", "he was a symbol of " + key("religious harmony") + " and performed at the " + key("Red Fort on 15 August 1947") + ", the day India became independent"))),
        tip("A voice for the nation:", "the shehnai was once mostly a folk instrument; Bismillah Khan brought it to the concert stage.")))
    s.append(card(4, "Play the song with instruments", "47 to 50",
        own("Singing a song with a classroom instrument or with body percussion, and matching instruments by scanning the QR codes, are your own practice.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Taal, the beat of Indian music", "54, 53",
        answers((("What is taal (talam)?", "the pattern used to " + key("keep the beat") + "; each taal has a fixed number of beats (matra) that repeats — one cycle is an " + key("avartanam") + " (taal cycle)"),
                 ("What is the first beat of a taal called in Hindustani music?", key("sam")),
                 ("Name the three angams (parts) of a Carnatic talam.", key("laghu") + " (a clap and finger counts), " + key("dhrutam") + " (a clap and a wave, 2 beats) and " + key("anudhrutam") + " (a single clap, 1 beat)"))),
        tip("Counting the music:", "taal is the rhythmic framework; clapping and counting help a singer stay on the beat.")))
    s.append(card(2, "Raga, the melody of Indian music", "55, 56",
        answers((("What does the word raga mean, and what does a raga do?", "in Sanskrit raga means something that " + key("colours the mind") + "; every raga evokes a certain feeling, called " + key("rasa")),
                 ("What are the two styles of Indian classical music?", key("Carnatic") + " (South Indian) and " + key("Hindustani") + " (North Indian)"),
                 ("What are the ascending and descending notes of a raga called?", "ascending — " + key("aroha (arohana)") + "; descending — " + key("avaroha (avarohana)")),
                 ("A raga with 5, 6 or 7 notes is called?", key("audav") + " (5), " + key("shadav") + " (6) and " + key("sampoorna") + " (7) jaati"))),
        tip("A scale with a soul:", "a raga is more than a scale — its chosen notes and phrases give each raga its own mood.")))
    s.append(card(3, "The Trinity of Carnatic music", "59",
        answers((("Who are the Trinity of Carnatic music?", key("Tyagaraja, Muthuswami Dikshitar") + " and " + key("Shyama Shastri") + " — the pioneer composers of Carnatic music"),
                 ("What is a composition called in each style?", "a " + key("bandish") + " in Hindustani and a " + key("kriti") + " in Carnatic music"),
                 ("What is a geetam?", "a Carnatic composition in " + key("praise of a God or Goddess")))),
        tip("The great composers:", "Tyagaraja's songs were mostly in praise of Lord Rama; his signature word (mudra) was 'Tyagaraja'.")))
    s.append(card(4, "Sing the swaras, bandish and geetam", "56 to 59",
        own("Singing the raga bhoop and hamsadhwani notes, the swaramalika in raga bilawal, a bandish in raga yaman and a geetam in ragam kalyani are your own singing practice.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Match the song to its language and region", "62 to 66",
        match([("\U0001F6F6", "Vanchipattu"), ("\U0001F483", "Garba"), ("\U0001F33E", "Ei Maatire Moro Mote"),
               ("\U0001FA98", "O Jind Mahe Bajare"), ("\U0001F451", "Kshatriya Kulavatsana")],
              [("", "Malayalam — Kerala boat song"), ("", "Gujarati — Gujarat, Navaratri"), ("", "Assamese — Assam"),
               ("", "Punjabi — Punjab"), ("", "Marathi — Maharashtra (Shivaji)")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        tip("One country, many melodies:", "every region of India has its own folk songs, in its own language and style.")))
    s.append(card(2, "Garba and Bhupen Hazarika", "63, 64",
        answers((("What is Garba?", "a traditional form of music and " + key("folk dance of Gujarat") + ", often performed during the festival of " + key("Navaratri") + ", with dhol, dholak and dandiya sticks"),
                 ("What is a Vanchipattu?", "a " + key("boat song of Kerala") + ", linked with the snake boat races of the backwaters"),
                 ("Who was Bhupen Hazarika?", "a great musician from " + key("Assam") + " (born 1926), known as " + key("Sudha Kontho") + ", who used music as an 'instrument of social change' and won the " + key("Bharat Ratna")))),
        tip("Music of the people:", "folk songs carry the festivals, work, stories and heroes of each region of India.")))
    s.append(card(3, "Learn and sing songs from many regions", "62 to 66",
        own("Learning and singing the boat song, the Garba, and the folk songs in Assamese, Punjabi and Marathi, and finding songs from your own region, are your own singing practice.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Songwriting, rhyme and genres", "70, 71, 72",
        answers((("What is a nottuswaram?", "a set of Carnatic compositions by " + key("Muthuswami Dikshitar") + " based on " + key("Western melodies") + "; the word joins the English 'note' and the Tamil 'swaram' (note). He composed " + key("39") + " of them"),
                 ("Why is rhyming important in a song?", "rhymes help our ears " + key("understand where a line changes") + " and " + key("highlight the idea") + " the song is trying to convey"),
                 ("Name some genres of Indian music.", key("classical") + " (Hindustani and Carnatic), " + key("folk, semi-classical, devotional, patriotic") + " and " + key("film music")))),
        tip("Words that sing:", "a song pairs words with a melody; rhyme and rhythm make the words easy to sing and remember.")))
    s.append(card(2, "Write your own song", "69 to 72",
        own("Writing your own words for a familiar tune, writing lyrics to an unfamiliar melody, rhyming words and learning songs from different genres are all your own creative work.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Music, society and stereotypes", "75, 76",
        answers((("Name two things music can do in society.", "it can " + key("bring people together") + " and it can also " + key("create or reinforce stereotypes")),
                 ("What is a stereotype?", "a " + key("preconceived idea or generalisation") + " about people based on culture, race, colour, gender or other factors — but it can be changed"),
                 ("How can music bring positive change?", "an uplifting song can inspire us; " + key("Swami Vivekananda") + " urged, 'Arise! Awake! and stop not until the goal is reached'"))),
        tip("A force for good:", "the songs we sing shape how we see others, so we can choose songs that unite and uplift.")))
    s.append(card(2, "Change the song, be the change", "73 to 76",
        own("Finding songs that reinforce a stereotype and rewriting them, learning an uplifting song and making a book of songs that motivate you are your own creative and personal work.")))
    return s


# ====================================================================== DANCE

# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Movement and the parts of the body", "79, 80",
        answers((("What is movement?", "a " + key("change in position, place or posture") + " — walking, exercising, riding a bicycle or any action that involves the body"),
                 ("Name some parts of the body used in movement.", key("head, neck, shoulder, arms, wrist, hand, torso, hip, thigh, knee, calf, ankle") + " and " + key("foot")))),
        tip("Dance begins with the body:", "before learning dance steps, a dancer learns how each part of the body can move.")))
    s.append(card(2, "The eight classical dances and their states", "82, 83",
        match([("\U0001F483", "Bharatanatyam"), ("\U0001F483", "Kathak"), ("\U0001F483", "Kathakali"),
               ("\U0001F483", "Mohiniyattam"), ("\U0001F483", "Kuchipudi"), ("\U0001F483", "Odissi"),
               ("\U0001F483", "Sattriya"), ("\U0001F483", "Manipuri")],
              [("", "Tamil Nadu"), ("", "Northern India"), ("", "Kerala"),
               ("", "Kerala"), ("", "Andhra Pradesh & Telangana"), ("", "Odisha"),
               ("", "Assam"), ("", "Manipur")],
              [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7)]),
        tip("Eight classical forms:", "India has eight classical dances, each rooted in a region, and each using its own bends of the body (bhangas).")))
    s.append(card(3, "The bends of the body (bhangas)", "84",
        answers((("What are bhangas?", "the different " + key("bends of the body") + " used in Indian classical dance; the middle vertical line of the body is important"),
                 ("Name the bhangas from straight to deeply bent.", key("Samabhanga") + " (straight / balanced), " + key("Abhanga") + " (a slight bend), " + key("Dwibhanga") + " (two bends), " + key("Tribhanga") + " (three bends) and " + key("Atibhanga") + " (a deep bend)"))),
        tip("Reading a pose:", "the bhanga of a dancer's body — how many bends it has — is a big part of each classical style's look.")))
    s.append(card(4, "Your movements, postures and steps", "79 to 84",
        own("Demonstrating your routine actions with all your body parts, exhibiting postures like tribhanga and dwibhanga, and adding spinal bends and simple steps are your own dance practice.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Loka nritya (folk dance) and its forms", "91, 92",
        answers((("What is loka nritya?", key("folk dance") + " — performed with unique postures, gestures, ways of walking, steps, costumes and music"),
                 ("What is the Gotipua dance, and where is it from?", "a dance of " + key("Odisha") + " in which " + key("young boys dress as girls") + " and dance with acrobatic movements (the Maharis danced in the temple, the Gotipuas for the public)"),
                 ("Match a folk form to its state.", key("Lavani") + " / Lavni — Maharashtra; " + key("Purulia Chhau") + " — West Bengal; " + key("Yakshagana") + " — Karnataka"))),
        tip("Dances of the people:", "folk dances grow out of the festivals, work and worship of a region, outside the classical traditions.")))
    s.append(card(2, "Breaking gender barriers in dance", "93",
        answers((("How are dance stances and gaits linked to gender?", "they are " + key("not strictly limited by gender") + "; dancers blend styles and break traditional gender norms"),
                 ("Name dances that have crossed old gender lines.", key("Mohiniyattam") + " (once only women), and " + key("Kathakali") + " and " + key("Yakshagana") + " (once only men), are now danced by all"),
                 ("Which dances can both girls and boys practise?", key("Lavni") + " and " + key("Bhangra")))),
        tip("Dance for everyone:", "in modern times many dance forms have removed gender rules, so anyone can learn and perform them.")))
    s.append(card(3, "Watch, step and perform folk dances", "91 to 94",
        own("Watching videos of different loka nritya, practising their steps and bends, and performing the folk dances of your region are your own dance practice.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "What a traditional dance is made of", "97, 98",
        answers((("What does a dance include besides movement?", "also " + key("rhythm, music, costume, prop, make-up") + " and " + key("stage position") + "; all Indian dances are rooted in our cultural heritage"),
                 ("What are the two kinds of traditional dance?", key("shastriya nritya") + " (classical) and " + key("loka nritya") + " (folk)"),
                 ("What unusual instrument does the Bihu of Assam use?", "a wind instrument made of " + key("buffalo horn") + " called " + key("pepa") + ", along with the dhol"))),
        tip("More than steps:", "costume, props, make-up and music all work together with movement to make a complete dance.")))
    s.append(card(2, "Make dance jewellery, props and a dance", "97 to 99",
        own("Choosing and making dance jewellery and props (necklace, headgear, ghungroo, mask, crown) from cardboard and paper, and performing your regional dance with them, are your own craft and dance work.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Garba, the dance of Gujarat", "104, 105",
        answers((("When and why is Garba performed?", "during the festival of " + key("Navaratri") + ", when Goddess " + key("Durga") + " is worshipped; it celebrates culture, community spirit and togetherness"),
                 ("What are Garba's main features?", key("vibrant, energetic movements") + ", " + key("rhythmic clapping") + " and dancers moving in " + key("concentric circles")),
                 ("Which instruments and costumes go with Garba?", "instruments — " + key("dhol, tabla and dandia sticks") + "; costumes — " + key("chaniya choli") + " for women and " + key("kediyu-kafni") + " for men"))),
        tip("A dance of devotion and joy:", "Garba is danced in circles around a lamp or image of the goddess during Navaratri nights.")))
    s.append(card(2, "Match the folk dance to its state", "106",
        match([("\U0001F483", "Thiruvathira Kali"), ("\U0001F483", "Saila"), ("\U0001F483", "Rouf"), ("\U0001F483", "Garba")],
              [("", "Kerala"), ("", "Odisha"), ("", "Kashmir"), ("", "Gujarat")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Dances of our land:", "Thiruvathira Kali (Kerala), Saila (Odisha, tribal) and Rouf (Kashmir) each have their own songs, instruments, costumes and festivals.")))
    s.append(card(3, "Record and explore other dances", "103 to 106",
        own("Observing and recording a dance on a field trip, and exploring and comparing the folk dances of other regions, are your own observations.")))
    return s


# =================================================================== THEATRE

# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "Bhava and rasa, the navarasas", "116, 117",
        answers((("What is the difference between bhava and rasa?", key("bhava") + " is the attitude or thought you bring; " + key("rasa") + " is the feeling that is then experienced — a different bhava gives a different rasa"),
                 ("How many rasas are there, and what are they called together?", key("nine") + " — called the " + key("navarasas")),
                 ("Name the nine rasas and their feelings.", key("Sringara") + " (love), " + key("Hasya") + " (humour), " + key("Veera") + " (courage), " + key("Karuna") + " (sympathy/sad), " + key("Raudra") + " (anger), " + key("Bhayanaka") + " (fear), " + key("Bhibhatsa") + " (disgust), " + key("Adbhuta") + " (wonder) and " + key("Shanta") + " (peace)"))),
        tip("The colours of feeling:", "the great rishis of India studied emotions and grouped our experiences into the nine rasas.")))
    s.append(card(2, "The Natyashastra and Natyotpatti", "118, 119",
        answers((("What is the Natyashastra?", "the ancient " + key("book on the performing arts") + ", said to draw from all four " + key("Vedas") + " — it is even called the " + key("fifth Veda")),
                 ("Who wrote the Natyashastra?", "the rishi " + key("Bharata Muni")),
                 ("From which Vedas did Brahma take the parts of the Natya Veda?", "dialogue from the " + key("Rigveda") + ", movement from the " + key("Yajurveda") + ", music from the " + key("Samaveda") + " and emotions from the " + key("Atharvaveda")))),
        tip("How performing art began:", "the story of Natyotpatti tells how Brahma created the Natya Veda and Bharata Muni simplified it into the Natyashastra.")))
    s.append(card(3, "Experience and express emotions", "113 to 122",
        own("Playing the POSITION-FREEZE-LOOK (hot seat) game, reacting to stories, showing two emotions at once, and making an emotion mask are your own creative drama work.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Why stage make-up matters", "128",
        answers((("Why do stage actors wear make-up?", "for " + key("visibility and projection") + ", " + key("character transformation") + ", " + key("highlighting facial expressions") + " and " + key("harmony with the strong stage lighting")),
                 ("What is the make-up room also called?", "the " + key("green room") + " — it should be bright, well-lit and airy"),
                 ("Name some types of theatre make-up.", key("straight") + " (simple highlight), " + key("character") + " (age, profession, personality), " + key("special effects") + " (wounds, scars, horns), " + key("fantasy / abstract") + " and " + key("mime / pattern")))),
        tip("Not just looking good:", "make-up helps the audience, even those far away, read an actor's face and believe in the character.")))
    s.append(card(2, "Designing a costume", "129, 130",
        answers((("What do an actor's costumes help the audience do?", key("recognise and relate") + " to the character"),
                 ("On what is a costume's design based?", "the character's " + key("gender, age, occupation and features") + ", and the play's " + key("timeline") + " and " + key("geographical location")),
                 ("What do a costume's colours and patterns show?", "the " + key("time period") + " and meaning (a negative character wears dark shades; red is avoided in mourning scenes), and whether it is " + key("royal, tribal or rural")))),
        tip("The character you can see:", "a well-chosen costume tells the audience who a character is before they even speak.")))
    s.append(card(3, "Design your own make-up and costume", "127 to 131",
        own("Trying out and identifying types of make-up, and designing the costumes for the characters of your play, are your own design work.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Company theatre and the Parsi theatre", "141, 142",
        answers((("What is company theatre?", "a large, " + key("self-sufficient theatre troupe") + " with everyone it needs — make-up men, costume tailors, set designers, light technicians, actors, singers, writers and more — often whole families; such troupes were in Kolkata as early as the " + key("1700s")),
                 ("What were the Parsi theatre companies?", "theatre companies from " + key("Bombay, Maharashtra") + " that performed all over India from the " + key("1850s to 1930s") + " in the proscenium style"),
                 ("What is Surabhi Theatre?", "a " + key("family theatre company") + " formed in " + key("1885 in Andhra Pradesh") + " (Sri Venkateshwara Natya Mandali); it performs Hindu mythological stories with magic and stage effects"))),
        tip("A whole world on tour:", "a company theatre carried its actors, crew and families from place to place, living and performing together.")))
    s.append(card(2, "Explore the world of theatre", "140 to 143",
        own("Finding out about theatre companies, their popular shows and stories, and sharing what you learn, are your own research and discussion.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "Puppetry in India", "148, 149",
        answers((("How long has puppetry been used in India?", "for more than " + key("three thousand years") + "; a story by Rishi Vyasa in the " + key("Bhagavata Purana") + " mentions wooden puppets controlled with strings"),
                 ("Match the puppet form to its state.", key("Sakhi Kundei") + " / Sakhi Nach — Odisha; " + key("Pavakathakali") + " (Pavakoothu) — Kerala; " + key("Putul Nach") + " — Bengal"),
                 ("What are these puppets made of?", "Sakhi Kundei — " + key("papier mache, wood or cloth") + "; Pavakathakali — " + key("wood") + " (inspired by Kathakali, telling Ramayana and Mahabharata stories); Putul Nach — " + key("clay")))),
        tip("Many kinds of puppets:", "India's traditions include string, rod, glove and shadow puppets, each with its own region and stories.")))
    s.append(card(2, "Make puppets and put on a show", "145 to 151",
        own("Making finger, sock, glove and stick puppets, giving them names and characters, writing a simple conversation and presenting a puppet show are all your own creative work.")))
    return s


# --------------------------------------------------------------- Chapter 20 --
def ch20():
    s = []
    s.append(card(1, "How to review a performance", "154, 155",
        answers((("Name the parts of a play you review at the finale.", "the " + key("script") + " (was the story and conflict clear?), the " + key("costume and make-up") + ", the " + key("stage") + " design and props, and the " + key("overall show")),
                 ("How should you take feedback?", "take both " + key("positive and negative feedback") + " the same way — it only helps you do better next time"))),
        tip("The artist's mirror:", "discussing each part of your work after a performance is how every artist learns and improves.")))
    s.append(card(2, "Perform your grand finale", "153 to 155",
        own("Putting together your script, costume, make-up, stage design and puppets into a final performance, and giving and receiving feedback, are your own work.")))
    return s


# --------------------------------------------------------------- Chapter 21 --
def ch21():
    s = []
    s.append(card(1, "Integrating all the art forms", "157, 158",
        answers((("What are the Pancha Tattva (Pancha Bhuta)?", "the five basic elements of nature — " + key("earth, water, fire, air") + " and " + key("space")),
                 ("Which four art forms can you bring together in one project?", key("theatre, music, dance") + " and " + key("visual art")),
                 ("What does each art form contribute?", key("theatre") + " — emotions, actions, words; " + key("music") + " — sounds, rhythms; " + key("dance") + " — movement, expressions; " + key("visual art") + " — lines, shapes, colours, textures"))),
        tip("All the arts together:", "a single theme, like 'Earth and Water', can be expressed through theatre, music, dance and visual art at once — even as a nukkad natak (street play).")))
    s.append(card(2, "Create an integrated art project", "157 to 158",
        own("Choosing a theme from the five elements and expressing your ideas and concerns about it through a project that combines theatre, music, dance and visual art is your own creative work.")))
    return s


CHAPTERS = [
    dict(number=1, file='01 - Objects and Still Life.pdf',
         title='Objects and Still Life', unit="Kriti I &middot; Visual Arts", build=ch1),
    dict(number=2, file='02 - Changing the Typical Picture.pdf',
         title='Changing the Typical Picture', unit="Kriti I &middot; Visual Arts", build=ch2),
    dict(number=3, file='03 - Portraying People.pdf',
         title='Portraying People', unit="Kriti I &middot; Visual Arts", build=ch3),
    dict(number=4, file='04 - Paper Crafts.pdf',
         title='Paper Crafts', unit="Kriti I &middot; Visual Arts", build=ch4),
    dict(number=5, file='05 - Seals to Prints.pdf',
         title='Seals to Prints', unit="Kriti I &middot; Visual Arts", build=ch5),
    dict(number=6, file='06 - Music and your Emotions.pdf',
         title='Music and your Emotions', unit="Kriti I &middot; Music", build=ch6),
    dict(number=7, file='07 - Musical Instruments.pdf',
         title='Musical Instruments', unit="Kriti I &middot; Music", build=ch7),
    dict(number=8, file='08 - Taal or Talam and Raga or Ragam in Indian Music.pdf',
         title='Taal or Talam and Raga or Ragam in Indian Music', unit="Kriti I &middot; Music", build=ch8),
    dict(number=9, file='09 - Melodies of Diversity.pdf',
         title='Melodies of Diversity', unit="Kriti I &middot; Music", build=ch9),
    dict(number=10, file='10 - Songwriting.pdf',
         title='Songwriting', unit="Kriti I &middot; Music", build=ch10),
    dict(number=11, file='11 - Music and Society.pdf',
         title='Music and Society', unit="Kriti I &middot; Music", build=ch11),
    dict(number=12, file='12 - My Body in Motion.pdf',
         title='My Body in Motion', unit="Kriti I &middot; Dance", build=ch12),
    dict(number=13, file='13 - Breaking Barriers with Dance.pdf',
         title='Breaking Barriers with Dance', unit="Kriti I &middot; Dance", build=ch13),
    dict(number=14, file='14 - Harmony in Motion.pdf',
         title='Harmony in Motion', unit="Kriti I &middot; Dance", build=ch14),
    dict(number=15, file='15 - Dances of Our Land.pdf',
         title='Dances of Our Land', unit="Kriti I &middot; Dance", build=ch15),
    dict(number=16, file='16 - Emotions Unveiled!.pdf',
         title='Emotions Unveiled!', unit="Kriti I &middot; Theatre", build=ch16),
    dict(number=17, file="17 - Let's Design.pdf",
         title='Let’s Design', unit="Kriti I &middot; Theatre", build=ch17),
    dict(number=18, file='18 - In the Company of Theatre.pdf',
         title='In the Company of Theatre', unit="Kriti I &middot; Theatre", build=ch18),
    dict(number=19, file='19 - Stories of Shadows and Strings — Puppetry.pdf',
         title='Stories of Shadows and Strings — Puppetry', unit="Kriti I &middot; Theatre", build=ch19),
    dict(number=20, file='20 - The Grand Finale.pdf',
         title='The Grand Finale', unit="Kriti I &middot; Theatre", build=ch20),
    dict(number=21, file='21 - Integration of All Art Forms.pdf',
         title='Integration of All Art Forms', unit="Kriti I &middot; Theatre", build=ch21),
]
