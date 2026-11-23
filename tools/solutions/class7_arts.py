"""Class 7 Arts — "Kriti II" (English): illustrated solution cards.

Kriti II is the Grade 7 arts/activity book, with four sections — Theatre
(Ch 1-4), Music (Ch 5-9), Dance (Ch 10-14) and Visual Arts (Ch 15-20). It is an
activity book: most tasks are the child's own creative work (acting, miming,
singing, dancing, drawing, stitching), so those are marked own(...). Factual
answers are given only where the book states facts — theatre/acting terms,
music terms, ragas and talas, dance vocabulary, art/craft forms and their
regions, instruments, artists, monuments and traditions. Every fact is checked
against the official NCERT pages (gekr1 series, Reprint 2026-27) that were
downloaded and read; no "correct" answer is invented for an open or creative
task.
"""
from solution_kit import *  # noqa: F401,F403


# ===================================================================== THEATRE

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Emotions, bhava and rasa", "5, 6",
        answers((("What is bhava and what is rasa?", key("bhava") + " is the inherent attitude and state of mind of the individual; " + key("rasa") + " is the feeling that is felt in a situation as a result of the bhava within"),
                 ("How many predominant emotions did Bharata Muni describe?", key("eight") + " predominant emotional experiences; the ninth was added later, making it the " + key("Navarasa")),
                 ("What is intensity?", "the " + key("measurable quality or degree") + " of a property or condition — the same emotion (like anger) can be shown at different levels, from mild to rage"))),
        tip("From the Natyashastra:", "Bharata Muni researched the performing arts over 2500 years ago; emotions connect the performer with the audience.")))
    s.append(card(2, "The two styles of acting", "12, 13",
        answers((("What are the two styles of acting defined by Bharata Muni?", key("Natya Dharmi") + " (stylised) and " + key("Loka Dharmi") + " (realistic), from the Natyashastra, Chapter VI"),
                 ("What is Natya Dharmi?", "bigger, " + key("exaggerated movement") + ", over-the-top expressions, loud voice, elaborate bright costume, make up and jewellery"),
                 ("What is Loka Dharmi?", "performing like in " + key("real life") + " — actions, expressions and costume are all natural and resemble reality"),
                 ("Name two acting styles that can be applied universally.", key("Brecht style") + " and " + key("method acting")))),
        tip("Stylised or natural:", "Natya Dharmi is dramatic and theatrical; Loka Dharmi looks like the situation is really happening on stage.")))
    s.append(card(3, "Emotions in ancient architecture", "14, 15",
        match([("\U0001F9BE", "Sala fighting a lion"), ("\U0001F9CC", "Dvarapalaka (gate guardian)"), ("\U0001F5FF", "Trimurti, three faces of Shiva")],
              [("", "Veera rasa (courage) — Chennakeshava Temple, Belur, Karnataka"),
               ("", "Bhayanaka rasa (fear) — Brihadeeshwara Temple, Tanjavur, Tamil Nadu"),
               ("", "Three emotions in one — Elephanta Caves, Maharashtra")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("Navarasas in stone:", "Indian temple sculptures depict emotions; the Trimurti's three faces stand for creation, sustenance and destruction.")))
    s.append(card(4, "Play, act and find emotions", "6 to 17",
        own("Playing Emotional Corners with the rasas and their intensity levels, choosing your own style in 'Pick Your Style!', and finding a temple sculpture to write about its emotion are all your own creative drama work — there is no single correct answer.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "What is mime?", "20, 21",
        answers((("What is mime?", "a form of acting that uses " + key("no words or sound") + "; in India it is called " + key("Mukaabhinaya") + ", and the performer is also called a 'mime'"),
                 ("Who was Marcel Marceau?", "a well-known " + key("French mime artist")),
                 ("What is pantomime?", "a theatrical performance that involves " + key("multiple actors and music") + ", mostly in comedy"),
                 ("What are the first two rules of mime?", "1. " + key("use the object") + " (do not become it), and 2. establish the " + key("space (size) and weight") + " of the object"))),
        tip("The loudest silence:", "mime makes the invisible visible; emotions are universal, so a mime act is understood anywhere in the world.")))
    s.append(card(2, "The three pillars of a mime show", "25, 26",
        answers((("What are the three pillars of a mime show?", key("imagination") + ", " + key("exaggeration") + " and " + key("costume and make up")),
                 ("Why is exaggeration used in mime?", "to make movements and expressions " + key("larger than life") + " so subtle details are visible — like the Natyadharmi style"),
                 ("What is the costume and make up like in mime?", "costume is " + key("black") + " (or black and white stripes); make up is " + key("white, black and red") + ", mostly neutral with subtle character hints"))),
        tip("Breaking barriers:", "the neutral costume and make up remove stereotypes based on clothes and can even break gender stereotypes on stage.")))
    s.append(card(3, "Try some mime", "22 to 28",
        own("Miming an everyday object, passing an imaginary object around the circle, performing your daily routine in mime, and making up a mime story with expressions are all your own silent performance.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Backstage work and the three bells", "32, 36",
        answers((("Name the four aspects of backstage work.", key("set and properties") + ", " + key("costume and make up") + ", " + key("music") + " and " + key("lighting")),
                 ("How many people work backstage for a play with 8-10 actors?", "at least " + key("15 to 18") + " people (sometimes more)"),
                 ("What do the three bells in theatre mean?", "First Bell — " + key("audience to be silent") + ", play starts soon; Second Bell — " + key("actors in position") + ", mics on, announcement made; Third Bell — " + key("the show begins")))),
        tip("The invisible pillar:", "backstage work happens in silence during the show; like a tree's roots, it is the hidden support behind every performance.")))
    s.append(card(2, "History of backstage and the green room", "36, 37",
        answers((("What is the history of backstage called in the Natyashastra?", key("Poorvaranga Vidhi") + " — described in Chapter 5 (Poorvaranga) of the Natyashastra, written over 2500 years ago"),
                 ("What were Natya Gruha and Nepathya?", key("Natya Gruha") + " was the place where performances were held; " + key("Nepathya") + " was the backstage (the space around the stage except the audience)"),
                 ("Why is the make up room called the Green Room?", "in Greek theatre the actors got ready behind the stage, covered by " + key("green vineyards, trees and bushes") + " — the name is still used today"))),
        tip("Lights that travelled:", "lighting designer Tapas Sen was invited to light the year-2000 new year celebrations at the Eiffel Tower, Paris.")))
    s.append(card(3, "Writing a script", "39, 42",
        answers((("What are the four elements of a story's structure?", key("protagonist") + " (who the story is about), " + key("goal") + " (what they want), " + key("conflict") + " (the obstacle) and " + key("resolution") + " (how the goal is reached)"),
                 ("What is a character arc?", "the " + key("change in a character") + " through the story — how they grow or see things differently by the end"),
                 ("What are scenes?", "divisions that mark a " + key("change in time, place or action")))),
        tip("The Ramayana as structure:", "protagonist Rama, goal to rule Ayodhya on the path of Dharma, conflict the exile and Sita's abduction, resolution the return to Ayodhya.")))
    s.append(card(4, "Solve it and write it", "38 to 43",
        own("Solving the backstage emergency scenarios, listing theatre skills you use in everyday life, and writing your own script with characters and scenes are your own problem-solving and creative writing.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Harikathe and Kaavad Katha", "48, 49",
        answers((("What is Harikathe?", "a storytelling form where the " + key("Bhagavatar") + " community tells the stories of Lord Hari through " + key("songs and dance") + "; the storyteller is called a " + key("Harikathe Dasa")),
                 ("Where did Harikathe become popular?", key("Andhra Pradesh, Telangana, Maharashtra, Karnataka") + " and " + key("Tamil Nadu")),
                 ("What is Kaavad Katha?", "a " + key("picture") + " storytelling tradition over 500 years old, told with the " + key("Kaavad") + " — a box of pictures made from mango-tree wood — by the " + key("Bhaats") + " of Rajasthan; the teller is a Kaavadiya"))),
        tip("Stories need no language:", "the Kaavad's pictures can be understood by anyone; the storyteller travels village to village keeping the tales alive.")))
    s.append(card(2, "Painted storytelling traditions", "50",
        match([("\U0001F3A8", "Phad paintings"), ("\U0001F5BC️", "Thangka")],
              [("", "Rajasthan — Puranas, kings and local deities Pabuji and Devnarayan"),
               ("", "Ladakh, Sikkim, Jammu, Kashmir, Arunachal Pradesh — Buddhist scriptures and saints' lives")],
              [(0, 0), (1, 1)]),
        tip("A fading treasure:", "these are oral traditions passed down for generations; if the storytellers are gone, the stories go with them, so we must keep them alive.")))
    s.append(card(3, "Become a storyteller", "50, 51",
        own("Connecting the traditional paintings into your own story, narrating it in a sing-song tone with dance steps or rhyming words, and performing it for your class are all your own creative storytelling.")))
    return s


# ======================================================================= MUSIC

# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Some common musical terms", "front matter",
        answers((("What is a swara, and how many are there in Indian music?", "a " + key("note") + " in music; there are " + key("seven") + " — Sa, Ri/Re, Ga, Ma, Pa, Dha, Ni"),
                 ("What is a raga and what is a tala?", "a " + key("raga") + " is a group of notes that come together by rules to make a melody; a " + key("tala") + " is a rhythm cycle of a number of beats"),
                 ("What are laya, aroha and avaroha?", key("laya") + " is the tempo or speed; " + key("aroha") + " is the ascending scale of a raga and " + key("avaroha") + " the descending scale"))),
        tip("Nada, the musical sound:", "the Sangita Ratnakara says nada is born of the union of prana (life force) and agni (fire).")))
    s.append(card(2, "Singing together — harmony and canon", "62, 63",
        answers((("What is harmony?", "when multiple voices sing together, creating a " + key("pleasing blend of different notes")),
                 ("What is a canon?", "where different groups sing the " + key("same melody but start at different times")),
                 ("What are the layers in a song?", "all the " + key("different types of sounds") + " you hear — drum beats, instruments and voices — each with its own role"))),
        tip("Music as teamwork:", "in the Vedic Sama-gana, a team of ritvijs led by the Udgata sing the chant in five sections (bhaktis), each with its own role.")))
    s.append(card(3, "Sing, chant and record", "60 to 64",
        own("Exploring the layers of songs you like, measuring your accuracy by recording yourself, singing a canon in groups and chanting shlokas together are your own singing and listening practice.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Music, emotions and devotion", "66, 67",
        answers((("What do we call emotions in the Indian performing arts?", key("rasas") + " — the emotion is experienced by the artist and the audience at the same time, and it connects them"),
                 ("What is a Shabad?", "a " + key("musical prayer in the Sikh religion") + ", sung in the Gurudwara (as Shabad Kirtan)"),
                 ("Name some forms of musical storytelling in India.", key("Powada, Kaavad Katha") + " and " + key("Alha-Udal")))),
        tip("The audience is a wish-tree:", "the Abhinaya Darpana by Nandikeshvara says 'sabha kalpataru bhaati' — the audience is like a tree that fulfils your inner wishes.")))
    s.append(card(2, "Listen, interpret and create", "68 to 71",
        own("Singing a devotional song and noting its emotion, turning a painting into sung lines, making a musical narrative from a history topic, and acting out the emotions in a piece of music are all your own creative responses.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The seven notes and their origin", "73",
        answers((("Name the seven notes (sapta swara) as given in the Natyashastra.", key("Sadaj, Rishabh, Gandhar, Madhyam, Pancham, Dhaivat") + " and " + key("Nishad")),
                 ("From where did the notes of Indian classical music evolve?", "from the ritual chanting of the " + key("Samaveda") + " — first three notes, " + key("Udatta, Anudatta") + " and " + key("Svarita") + ", which grew into the seven notes"),
                 ("What are the two styles of Indian classical music?", key("Carnatic") + " and " + key("Hindustani")))),
        tip("A living treasure:", "classical music is a dharohar, passed from one generation to the next; a raga expresses emotions and creates moods.")))
    s.append(card(2, "Carnatic talas and their parts", "74, 75",
        answers((("Name the seven main talas of Carnatic music.", key("Dhruva, Matya, Rupaka, Jhampa, Triputa, Ata") + " and " + key("Eka")),
                 ("What are the three parts (angas) of a tala?", key("Laghu") + " (a clap and finger counts, I), " + key("Drutam") + " (a clap and a wave, O) and " + key("Anudrutam") + " (a beat, U)"),
                 ("How many beats are in Adi Tala?", key("eight") + " (Adi Tala is a rhythm cycle of 8 beats)"))),
        tip("Jathi:", "the number of beats in a laghu is called jathi; at this level each laghu has four beats.")))
    s.append(card(3, "Hindustani notes, time and Raga Bhairavi", "79, 80",
        answers((("How many notes are in the Hindustani system?", key("twelve") + " — seven shuddha (S R G M P D N), four komal (R G D N) and one teevra (M)"),
                 ("What is the Samay Chakra (time theory)?", "the idea that different ragas are sung at " + key("different times of the day") + " — e.g. Raga Bhairav in the " + key("morning") + ", Raga Yaman in the " + key("evening")),
                 ("Name four basic Hindustani talas and their beats.", key("Jhaptala") + " (10 matras), " + key("Rupak") + " (7), " + key("Ektaal") + " (12) and " + key("Teentaal") + " (16)"))),
        tip("Raga Bhairavi:", "its aroha is S R G M P D N S and it is a sampoorna raga sung in the early morning.")))
    s.append(card(4, "Ustad Zakir Hussain and the exercises", "83, 84",
        answers((("Who was Ustad Zakir Hussain (1951-2024)?", "a renowned " + key("tabla") + " maestro, son of Ustad Alla Rakha and a founding member of the band " + key("Shakti") + "; he won the Padma Vibhushan and three " + key("Grammy") + " awards"),
                 ("How many sections are in teentala and in rupak?", "teentala has " + key("4") + " sections; rupak has " + key("3") + " sections"),
                 ("What are the bols of rupak?", key("Ti Ti Na Dhi Na Dhi Na")))),
        tip("A musical childhood:", "Zakir Hussain began playing at concerts around age seven and started touring at twelve.")))
    s.append(card(5, "Sing and keep tala", "74 to 82",
        own("Singing the sapta tala alankaras, the swarajati 'Ra Ra Venu', the Raga Bhairavi sargam geet and tarana while keeping tala, and making your own sargam patterns are your own singing practice.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Lok sangeet — the music of the people", "86, 87",
        answers((("What is lok sangeet?", key("folk music") + " — the music of and by the people (lok means the people); it tells of festivals, rituals, traditions, occupations and beliefs through its lyrics"),
                 ("What is a 'form' in music?", "the " + key("style of singing or playing") + " musical instruments"),
                 ("What is Bihu?", "an " + key("Assamese") + " folk song form; the song 'Bihu bihu lagise gaat' by " + key("Bhupen Hazarika") + " celebrates the Bohag Bihu festival"))),
        tip("Music of many voices:", "every region of India has its own folk songs, in its own language and style.")))
    s.append(card(2, "Women in music and music for reform", "91, 92, 93",
        answers((("Who was Mirabai?", "a 15th-century " + key("poet and devotee of Krishna") + ", a princess of Rajasthan and a saint of the " + key("Bhakti movement") + ", who composed hundreds of bhajans"),
                 ("Who was Annamacharya?", "a 15th-century " + key("Telugu") + " composer-saint who composed 32,000 sankirtanas in praise of " + key("Lord Venkateshwara") + " and opposed stigma against untouchables (e.g. 'Brahmam Okate')"),
                 ("What is a qawwali?", "a form of " + key("devotional music") + " of the " + key("Sufi") + " Islamic tradition; female singers like Roshanara Begum now perform it too"))),
        tip("Songs that changed society:", "in Bengal, Charankavi Mukunda Das preached the Swadeshi movement through his songs and plays.")))
    s.append(card(3, "Match the instrument to its region", "95",
        match([("\U0001FA95", "Pepa"), ("\U0001F941", "Pung"), ("\U0001FA98", "Madal"), ("\U0001F3B7", "Khanjira")],
              [("", "Assam"), ("", "Manipur"), ("", "Jharkhand"), ("", "Karnataka")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("One land, many instruments:", "different regions have their own instruments, and the same instrument can have different names in different places.")))
    s.append(card(4, "Sing, interview and map", "88 to 96",
        own("Learning a folk song of your region, listening to unconventional singers, learning a lullaby and a qawwali, writing a poem for change, and interviewing a local musician are all your own practice and research.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Planning a performance", "98, 99",
        answers((("What are the three parts of building a performance?", key("Plan") + ", " + key("Prepare") + " and " + key("Perform")),
                 ("Which phase is the most important?", "the " + key("planning") + " phase — think about where, when, how long, the audience, and the theme and title"),
                 ("Who composed 'Swagatham Shubha Swagatham', and where was it sung?", "the sitar maestro " + key("Pandit Ravi Shankar") + "; it was sung at the inauguration of the " + key("1982 Asian Games") + " in New Delhi"))),
        tip("More than singing:", "even off stage there is a lot to do — choosing songs, designing the stage, lights, sound, promotion and welcoming the audience.")))
    s.append(card(2, "Prepare and perform", "100 to 102",
        own("Making your song list, including a folk song from another tradition, rehearsing and taking feedback, promoting the show, and giving the final performance are your own planning and performance work.")))
    return s


# ======================================================================= DANCE

# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Dance and sculpture", "109, 110",
        answers((("What does the Vishnudharmottara Purana say about dance and sculpture?", "the art forms are " + key("interrelated") + " — without the knowledge of dance (nrtya) the principles of sculpture (shilpa) are very difficult to understand"),
                 ("When was the Vishnudharmottara Purana dated, and why is that age special?", "around " + key("400 to 600 CE") + ", the end of the Gupta period — the " + key("golden age") + " of Indian arts"),
                 ("Name the bends of the body (bhangas) of the upper torso.", key("Samabhang, Abhang, Dwibhang, Tribhang") + " and " + key("Atibhang")))),
        tip("Geometry in dance:", "a dancer's postures form triangles, circles and lines; dance and sculpture were worked out with the same understanding of shape and space.")))
    s.append(card(2, "Hastas and the navarasa", "113, 115",
        answers((("What are asamyuta and samyuta hastas?", key("asamyuta hastas") + " are single-hand gestures and " + key("samyuta hastas") + " are double-hand gestures"),
                 ("How many rasas does the Natyashastra shloka name, and which was added later?", "it names " + key("eight") + " rasas; the ninth, " + key("Shanta") + ", was added later by " + key("Abhinava Gupta") + " in the 10th century CE"),
                 ("Name the eight rasas in the shloka.", key("Sringara, Hasya, Karuna, Raudra, Veera, Bhayanaka, Bibhatsa") + " and " + key("Adbhuta")))),
        tip("Gestures that speak:", "hastas in sculpture give the body an artistic beauty and convey emotions without any words.")))
    s.append(card(3, "Shape your body and match the sculptures", "111 to 117",
        own("Making geometrical shapes and postures with your torso and arms, trying the postures seen in temple sculptures, and matching daily activities with emotions and hastas are your own movement practice.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Nritta, Nritya and Natya", "119",
        answers((("What is nritta?", "dance with " + key("only movements") + ", without any emotive content or narrative"),
                 ("What is nritya?", "dance that " + key("narrates stories or situations") + " with rasa and bhava"),
                 ("What is natya?", "a " + key("dance drama") + " where all aspects of performance are integrated to narrate a full story"))),
        tip("From the Abhinaya Darpana:", "these definitions come from the Abhinaya Darpana, a text widely followed by classical dancers.")))
    s.append(card(2, "Beats and hand gestures", "121, 125",
        answers((("How are 5, 6 and 7 beats made up?", "5 = " + key("2 + 3") + ", 6 = " + key("3 + 3") + ", and 7 = " + key("3 + 4") + " (or 3 + 2 + 2)"),
                 ("What does the shloka 'yato hasta...' mean?", "where the " + key("hand") + " moves the " + key("eyes") + " follow; where the eyes go the " + key("mind") + " follows; where the mind is, " + key("bhava") + " is created; where there is bhava, " + key("rasa") + " unfolds"),
                 ("What do the samyuta hastas Anjali and Matsya show?", key("Anjali") + " shows namaskar; " + key("Matsya") + " shows a fish"))),
        tip("The chain of expression:", "a single step is the basic unit of dance; many steps strung together make a dance.")))
    s.append(card(3, "Jumps and pirouettes in dances", "130",
        match([("\U0001F483", "Yakshagana"), ("\U0001F9CD", "Kalbelia"), ("\U0001F941", "Pung Cholom"), ("\U0001F4AB", "Kathak")],
              [("", "Karnataka — pirouettes while standing on knees"),
               ("", "Rajasthan — pirouettes in a circular path"),
               ("", "Manipur — drummers jump and spin holding a drum"),
               ("", "Northern India — known for the dancer's spins")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Utplavana and bhramari:", "jumps (utplavana) and spins (bhramari) are a unit of dance vocabulary, used in pure dance or to enhance a story.")))
    s.append(card(4, "Step, converse and spin", "120 to 131",
        own("Practising the 5-, 6- and 7-beat step combinations, conversing with asamyuta and samyuta hastas, and trying jumps and pirouettes from different dances are your own dance practice.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Movements of the hips (kati)", "133",
        answers((("Which body part is explored in this chapter?", "the " + key("hips") + " (kati), another body part mentioned in the Natyashastra"),
                 ("Name the hip movements and a dance that uses each.", key("twisting") + " (Garba), " + key("side to side") + " (Kalbelia), " + key("back and front") + " (Bihu and Chhau) and " + key("circular") + " (Sapera dance of Rajasthan)"))),
        tip("Grace and rhythm:", "hip movements express the rhythm and emotion of a song, and vary across classical and folk dance forms.")))
    s.append(card(2, "Men in women's roles — two traditions", "135, 136",
        answers((("What is Bhagavata Mela Natakam?", "a " + key("dance-drama") + " of southern India performed at " + key("Melattur, Tamil Nadu") + "; it grew from the Kuchipudi tradition of Andhra Pradesh, and male dancers play the women"),
                 ("What is Ankiya Bhaona?", "a 15th-century " + key("dance-drama of Assam") + " (Ankiya Nat) of the Vaishnavism tradition; monks perform Bhagavata Purana stories with " + key("masks") + ", songs in Brajaboli"),
                 ("Who was Vedantam Satyanarayana Sarma?", "a famous " + key("Kuchipudi") + " dancer who performed in " + key("female costume")))),
        tip("Beyond boundaries:", "in these traditions men have long played female characters; today both traditions also welcome women.")))
    s.append(card(3, "Pioneers of modern Indian dance", "137, 138",
        answers((("What did Rabindranath Tagore do for dance?", "he founded " + key("Vishwabharati University") + " at Shantiniketan in " + key("1921") + ", developed " + key("Rabindra Nritya") + " and pioneered professional dance for women"),
                 ("Who was Uday Shankar?", "the pioneer of " + key("modern Indian dance") + "; he blended classical, folk and tribal styles into the Uday Shankar Style, and made the dance film " + key("Kalpana") + " (1948)"))),
        tip("Dance on screen:", "Indian cinema has long used dance — Mughal-e-Azam (Lacchu Maharaj) and 'kahe ched ched' (Birju Maharaj) are famous examples.")))
    s.append(card(4, "Create your own dance", "134 to 138",
        own("Trying the different hip movements, choosing a character, costume or mask to portray, and composing and choreographing your own creative dance in groups are all your own creative work.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Shambhu Maharaj", "140",
        answers((("To which gharana of Kathak did Shambhu Maharaj belong?", "the " + key("Lucknow Gharana") + " of Kathak; his forefathers danced at the court of Nawab Wajid Ali Shah of Awadh"),
                 ("What was he famous for, and whom did he teach?", "famous for his " + key("abhinaya") + " and bhav batana; he taught his nephew, the famous " + key("Birju Maharaj")),
                 ("Which awards did he receive?", "the " + key("Padma Shri") + " in 1958 and the " + key("Sangeet Natak Akademi Award") + " in 1967"))),
        tip("Carrying a tradition:", "Shambhu Maharaj moved to Delhi in 1955 and established the Lucknow Gharana at the Shriram Bharatiya Kala Kendra.")))
    s.append(card(2, "Kedar Nath Sahu", "141",
        answers((("Which dance was Kedar Nath Sahu an exponent of?", "a leading exponent of " + key("Seraikella Chhau")),
                 ("How was the dance passed on in his family?", "through the " + key("Guru-Sishya Parampara") + ", transmitted orally from generation to generation"),
                 ("Which awards did he receive?", "the " + key("Sangeet Natak Akademi Award") + " in 1981 and the " + key("Padma Shri") + " in 2005"))),
        tip("A teacher to many:", "his students included Shashadhar Acharya, Gopal Prasad Dubey and Sharon Lowen.")))
    s.append(card(3, "Research a dance personality", "141",
        own("Researching and presenting the life and work of a dance personality such as Balasaraswati, Pandit Hazarilal, Keermane Shivaram Hegde or Gulabo Sapera is your own project work.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Natya — storytelling through performance", "143 to 146",
        answers((("What is natya?", key("storytelling through performance") + " — a story brought to life with dance, dialogue, music and songs, instruments, costumes and make up"),
                 ("How does every Indian natya begin and end?", "with a " + key("salutation") + " to seek the blessings of the Almighty, and it ends with a " + key("benediction") + " to thank the audience"),
                 ("In the story of Krishna and Kaliya, which rasas fit the characters?", key("bhayanaka") + " (fear) for the children, " + key("raudra") + " (anger) for Kaliya and " + key("veera") + " (courage) for Krishna"))),
        tip("A salutation to begin:", "a well-known salutation is 'Gajavadana beduve' by Purandara Das, a prayer to Ganesha and Lord Vishnu.")))
    s.append(card(2, "Plan the natya performance", "146, 147",
        own("Choosing the steps, rhythms, rasas, body and hip movements, hastas, jumps and spins, music, costumes and props for the Krishna-Kaliya story (or your own story) and performing it is your own creative work.")))
    return s


# ================================================================= VISUAL ARTS

# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Icons, positive and negative space", "155, 156",
        answers((("What is an icon?", "a " + key("simplified visual representation") + " of an object, place or idea, with few details — used in logos, signages and emojis"),
                 ("What are positive and negative space?", key("positive space") + " depicts the object; " + key("negative space") + " is the blank space around it"),
                 ("Why do icons have a lot of negative space?", "so the main object stays " + key("visible even in very small sizes")))),
        tip("Information at a glance:", "an icon gives you information quickly and directly, like the clock or battery icons on a phone.")))
    s.append(card(2, "Drawing an object in different ways", "158, 160",
        answers((("Name four ways to draw one object.", key("contour") + " (an outline, 2-D), " + key("silhouette") + " (a flat coloured shape, 2-D), " + key("shading") + " (light and shade, 3-D) and " + key("icon") + " (simplified, 2-D)"),
                 ("What are cross-hatching and stippling?", key("cross-hatching") + " shades with criss-cross lines; " + key("stippling") + " shades with dots — closer marks make darker tones"))),
        tip("Flat or solid:", "a contour and a silhouette look two-dimensional; shading with tonal variation makes an object look three-dimensional.")))
    s.append(card(3, "Objects as symbols", "163",
        answers((("How is a symbol different from an icon?", "a symbol has a " + key("deeper meaning") + " and represents ideas or emotions; it need not resemble what it stands for"),
                 ("What is the Dharma Chakra on the national flag?", "a navy-blue wheel with " + key("24 spokes") + ", the 'wheel of the law' from the Lion Capital of " + key("Sarnath") + ", made in the 3rd century BCE by Emperor Ashoka"),
                 ("What do the round spectacles in the Swachhata Abhiyan logo symbolise?", key("Mahatma Gandhi") + " and his vision of a clean India; the bridge is the national tricolour"))),
        tip("Icons can become symbols:", "Indians connect round spectacles with Gandhi; others may simply see a pair of spectacles.")))
    s.append(card(4, "Make icons, stencils and signages", "156 to 164",
        own("Making stencils from magazine objects, drawing your chosen object as a contour, silhouette, shaded form and icon, and designing a signage for a space in your school are all your own artwork.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "The colour wheel and colour tones", "167, 169",
        answers((("What are the three primary colours?", key("yellow, red") + " and " + key("blue") + " — they cannot be made by mixing any other colours"),
                 ("How are secondary colours made?", "by mixing a pair of primaries — " + key("green") + " (yellow + blue), " + key("orange") + " (yellow + red) and " + key("violet") + " (red + blue)"),
                 ("What are a tint, a shade and a tone?", key("tint") + " = colour + white; " + key("shade") + " = colour + black; " + key("tone") + " = colour + grey"))),
        tip("Tertiary colours:", "a tertiary colour is made by mixing a secondary colour with one of its primaries, such as yellow-green or blue-green.")))
    s.append(card(2, "Colours in miniature paintings", "172",
        match([("\U0001F534", "Bright red"), ("\U0001F7E2", "Green"), ("\U0001F535", "Blue"), ("⚫", "Black")],
              [("", "Sindhoor or vermillion"), ("", "Malachite (copper carbonate)"),
               ("", "Lapis lazuli / Indigo"), ("", "Carbon")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("From the earth, with a binder:", "miniature colours came from soil, minerals and plants, mixed with gum from the Babul tree; from the 12th century CE, artists painted them on paper.")))
    s.append(card(3, "Study plants and decode a miniature", "168 to 174",
        own("Making your colour wheel, creating tints, shades and tones, drawing and colouring a plant study, and decoding the palette and mood of a miniature painting are your own colour work and observations.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Proportions of the human head", "178",
        answers((("What makes a baby's face look different from an adult's?", "the " + key("proportion") + " of the features, which changes as a person grows"),
                 ("What are two facts about facial proportion?", "the space " + key("between two eyes is another eye") + "; the ears sit between the level of the " + key("eyebrows and the tip of the nose")))),
        tip("Math in art:", "you can use your finger to measure the length of your nose, then use that length to measure your eyes, ears and forehead.")))
    s.append(card(2, "Sculptures at Mahabalipuram", "180, 181",
        answers((("What is the great rock-cut sculpture at Mahabalipuram called?", "the " + key("Descent of Ganga") + " (also known as " + key("Arjuna's Penance") + "), carved in the 8th century CE in Tamil Nadu"),
                 ("What is a relief?", "a " + key("sculpture that stays connected to its base") + "; its back is usually flat or not sculpted"),
                 ("Name some figures carved in this sculpture.", key("Kinnaras") + " (half-human, half-bird/animal), " + key("Gandharvas") + " (celestial singers and dancers) and " + key("Yakshas") + " (dwarves)"))),
        tip("Joining clay:", "when making a clay relief, parts are joined with 'slip', a smooth clay paste that acts like glue.")))
    s.append(card(3, "Draw faces and challenge stereotypes", "177 to 184",
        own("Acting and guessing navarasa expressions, drawing faces with correct proportions and expressions, making a clay relief, and creating artwork that challenges body stereotypes are all your own creative work.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Textile motifs and their meanings", "186",
        answers((("What is a motif?", "a " + key("decorative image") + " that usually repeats to form a pattern; motifs vary from region to region"),
                 ("What do these motifs mean?", key("parrot") + " — truth, knowledge and love; " + key("mango (paisley)") + " — fertility, life and eternity; " + key("peacock") + " — royalty and immortality; " + key("lines") + " — movement and progress"))),
        tip("Artwork in thread:", "artists use cloth, thread and needle to create artwork, just as you use pencil and paper.")))
    s.append(card(2, "Embroidery traditions of India", "190",
        match([("\U0001F9F5", "Chikankari"), ("\U0001FAA1", "Kasuti"), ("\U0001F4FF", "Kantha"), ("❄️", "Kashida")],
              [("", "Uttar Pradesh"), ("", "Karnataka"), ("", "West Bengal"), ("", "Kashmir")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Stitches with a style:", "embroidery is the art of stitches, patterns and needlework on fabric; some traditions add mirrors, beads and sequins.")))
    s.append(card(3, "Make a fabric journal and artwork", "189 to 192",
        own("Collecting fabric samples with their stories into a journal, learning the basic embroidery stitches, and making your own textile artwork (weaving, knitting, crochet, a fabric toy or tie and dye) are all your own craft work.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "Scripts and calligraphy", "194, 195",
        answers((("Who handwrote the original Constitution of India?", "two calligraphers — " + key("Prem Behari Narain Raizada") + " wrote the English version and " + key("Vasant Krishan Vaidya") + " the Hindi version; it was signed on " + key("26 January 1950")),
                 ("What is the earliest decoded Indian script, and how old is it?", "the " + key("Brahmi") + " script of the Ashokan edicts, almost " + key("2300") + " years old"),
                 ("What is calligraphy?", "much more than writing letters to spell words — artists " + key("pour emotions into each letter") + " to create expressions, using quills, nibs, brushes and inks"))),
        tip("Letters began as pictures:", "the letters we use today were first drawings, which became pictograms and then organised writing systems.")))
    s.append(card(2, "Letters in logos and symbols", "196",
        answers((("From which letter is the Indian Rupee symbol derived?", "the letter " + key("र (ra)") + " from 'Rupiah' in the Devanagari script; its top line (the Shiro-Rekha) and a second line stand for the " + key("tricolour")),
                 ("What letter play is seen in the 'Incredible India' logo?", "an " + key("exclamation mark") + " in place of the letter 'I', which makes it more expressive"))),
        tip("Where calligraphy is used:", "calligraphy skills are used in tattooing, graphic art, illustration and animation.")))
    s.append(card(3, "Play with letters and posters", "196 to 200",
        own("Hunting for letter styles in print, writing one letter in many variations, shaping letters to show emotions, and designing a poster with your calligraphy are all your own lettering work.")))
    return s


# --------------------------------------------------------------- Chapter 20 --
def ch20():
    s = []
    s.append(card(1, "Integrating all the art forms", "204 to 207",
        answers((("What four art forms are brought together in this project?", key("visual art") + ", " + key("movement (dance)") + ", " + key("dialogue (theatre)") + " and " + key("music/songs")),
                 ("What is the starting point for the story?", "ancient " + key("sculptures and stone carvings") + " from the book or from monuments around you — imagining the lives, emotions and actions of the figures"),
                 ("Which storytelling forms can be woven in?", key("Phad") + " storytelling, " + key("Harikathe") + " or any other local form you have studied"))),
        tip("Bringing history to life:", "arranging sculptures in order (like a comic strip) and adding movement, dialogue and music lets a whole story grow from stone.")))
    s.append(card(2, "Make the sculptures come alive", "204 to 208",
        own("Choosing sculptures, creating a story to connect them, adding your own drawings, movement, dialogue and music, rehearsing in your group and performing it for the class are all your own creative project.")))
    return s


CHAPTERS = [
    dict(number=1, file='01 - Understanding Emotions.pdf',
         title='Understanding Emotions', unit="Kriti II &middot; Theatre", build=ch1),
    dict(number=2, file='02 - Say More without Speech — Mime.pdf',
         title='Say More without Speech — Mime', unit="Kriti II &middot; Theatre", build=ch2),
    dict(number=3, file="03 - Let's Design — Stage Technicals 2.pdf",
         title='Let’s Design — Stage Technicals 2', unit="Kriti II &middot; Theatre", build=ch3),
    dict(number=4, file="04 - Story of India's Storytelling Tradition.pdf",
         title='Story of India’s Storytelling Tradition', unit="Kriti II &middot; Theatre", build=ch4),
    dict(number=5, file='05 - Making Music.pdf',
         title='Making Music', unit="Kriti II &middot; Music", build=ch5),
    dict(number=6, file='06 - Music, Emotions and Creativity.pdf',
         title='Music, Emotions and Creativity', unit="Kriti II &middot; Music", build=ch6),
    dict(number=7, file='07 - Ragas and Talas-Taal.pdf',
         title='Ragas and Talas/Taal', unit="Kriti II &middot; Music", build=ch7),
    dict(number=8, file='08 - The Music of the People.pdf',
         title='The Music of the People', unit="Kriti II &middot; Music", build=ch8),
    dict(number=9, file='09 - Performance.pdf',
         title='Performance', unit="Kriti II &middot; Music", build=ch9),
    dict(number=10, file='10 - Dance and Sculpture.pdf',
         title='Dance and Sculpture', unit="Kriti II &middot; Dance", build=ch10),
    dict(number=11, file='11 - Dance Vocabulary and Techniques.pdf',
         title='Dance Vocabulary and Techniques', unit="Kriti II &middot; Dance", build=ch11),
    dict(number=12, file='12 - Dance, You and Creativity.pdf',
         title='Dance, You and Creativity', unit="Kriti II &middot; Dance", build=ch12),
    dict(number=13, file='13 - Personalities.pdf',
         title='Personalities', unit="Kriti II &middot; Dance", build=ch13),
    dict(number=14, file='14 - Natya.pdf',
         title='Natya', unit="Kriti II &middot; Dance", build=ch14),
    dict(number=15, file='15 - Objects in Icons and Symbols.pdf',
         title='Objects in Icons and Symbols', unit="Kriti II &middot; Visual Arts", build=ch15),
    dict(number=16, file="16 - Nature's Palette.pdf",
         title='Nature’s Palette', unit="Kriti II &middot; Visual Arts", build=ch16),
    dict(number=17, file='17 - How You Feel.pdf',
         title='How You Feel', unit="Kriti II &middot; Visual Arts", build=ch17),
    dict(number=18, file='18 - Textiles and Traditions.pdf',
         title='Textiles and Traditions', unit="Kriti II &middot; Visual Arts", build=ch18),
    dict(number=19, file='19 - The Art of Calligraphy.pdf',
         title='The Art of Calligraphy', unit="Kriti II &middot; Visual Arts", build=ch19),
    dict(number=20, file='20 - Integration of All Art Forms — Sculptures Come Alive!.pdf',
         title='Integration of All Art Forms — Sculptures Come Alive!', unit="Kriti II &middot; Visual Arts", build=ch20),
]
