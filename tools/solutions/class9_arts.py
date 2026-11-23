"""Class 9 Arts — "Madhurima" (English): illustrated solution cards.

Madhurima is the Grade 9 (NEP) arts/activity book, with four sections — an
integrated History of Arts (Ch 1), Theatre (Ch 2-5), Music (Ch 6-9), Dance
(Ch 10-14) and Visual Arts (Ch 15-17). It is an activity book: most tasks are
the child's own creative work (team-building, script writing, singing, dancing,
drawing, designing, journalling), so those are marked own(...). Factual answers
are given only where the book states facts — art-history periods, texts and
treatises, theatre terms, lighting and sound equipment, music elements, ragas,
talas and instruments, dance vocabulary and personalities, art elements and
principles, crafts and regions, artists, monuments and traditions. Every fact is
checked against the official NCERT pages (iemr1 series) that were downloaded and
read; no "correct" answer is invented for an open or creative task.
"""
from solution_kit import *  # noqa: F401,F403


# ============================================================ HISTORY OF ARTS

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Our cultural heritage and the 64 kalās", "3, 4, 5",
        answers((("What are the 64 kalās mentioned in ancient Indian scriptures?", "the " + key("64 arts and skills") + " meant for the holistic development of a person — painting, music, crafts, drama, dance and literature, and even sciences like herbal medicine, carpentry and cuisine"),
                 ("What are the two kinds of cultural heritage, per UNESCO?", key("tangible") + " (physical objects — artefacts, monuments, manuscripts, instruments, jewellery, masks) and " + key("intangible") + " (living expressions — oral traditions, performing arts, rituals, crafts skills)"),
                 ("What is a living tradition?", "an art form practised for generations whose exact origin is not known, so it " + key("cannot be placed on a timeline") + " — such as pottery, textiles and Ḍhokrā metal craft"))),
        tip("Śhruti and smṛiti:", "the Vedas were passed on by careful listening (śhruti, 'that which is heard'), while the Rāmāyaṇa and Mahābhārata were carried on by memory (smṛiti).")))
    s.append(card(2, "The timeline — four major periods", "6",
        answers((("50,000-4000 BCE — what survives?", key("cave paintings") + " at Bhimbetka (Madhya Pradesh) and Lakhudiyar (Uttarakhand), made with earth pigments; globally, caves at Altamira, Lascaux and Sulawesi and bone flutes"),
                 ("4000-500 BCE — the Sindhu-Sarasvatī civilisation.", "painted pottery, seals and the " + key("bronze figurine from Mohenjo-Daro") + ", made by the " + key("lost-wax technique")),
                 ("500 BCE-600 CE — key works.", "the " + key("Sarnath lion capital") + ", stūpas and chaityas, Ajanta murals, and the texts " + key("Nāṭyaśhāstra") + ", Chitra-sūtra and Silappadigāram"),
                 ("600-1200 CE — key works.", key("Chola bronzes") + " (the Naṭarāja), rock-cut temples like Kailāśha at Ellora, and the spread of Indian art to Southeast Asia"))),
        tip("Three great treatises:", "the Nāṭyaśhāstra by Bharata Muni, the Viṣhṇu-dharmottara Purāṇa (containing the Chitra-sūtra) and the Silappadigāram by Iḻaṅgo Aḍigaḻ.")))
    s.append(card(3, "The Naṭarāja and famous landmarks", "17, 29, 26",
        answers((("Why is the Nāṭyaśhāstra important?", "it is one of the " + key("earliest treatises on Indian arts") + ", gives structured techniques of drama, dance, music and visual art, and sets out the " + key("rasa theory") + " (eight bhāvas for eight rasas)"),
                 ("What does the ring of fire around the Chola Naṭarāja mean?", "the " + key("cyclical nature of the universe") + "; the ḍamaru stands for the birth of sound and the abhaya hasta for protection"),
                 ("What is iconography?", "the use of " + key("symbolic images to identify") + " a character or theme — Śhiva by the trishula and damaru, Sarasvatī by the veena and swan"),
                 ("What is special about the Kailāśha Temple at Ellora?", "it is the " + key("largest monolithic free-standing") + " structure in the world, carved from a single basalt rock from the top downwards"))),
        tip("Exercise answers:", "Q2 — treatises stay relevant because they give historical knowledge, technical guidance and philosophical foundations (option ii). Q3 — the Ajanta murals survived because the caves gave a stable, sheltered environment (option iii).")))
    s.append(card(4, "Explore living traditions (your own work)", "34 to 37",
        own("Making a line drawing of an animal, watching and journalling two performances, finding the Buddha-symbols in the reliefs, mimicking the Varāha postures, researching a living tradition of your region, and writing a note on an artwork you like are all your own observation, research and creative work.")))
    return s


# ===================================================================== THEATRE

# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The theatre artist and the navarasa", "43, 44",
        answers((("What different roles can a theatre artist play?", "an " + key("actor, a storyteller, a creator") + " and a " + key("team player") + " — theatre is a collaborative process where all these come together"),
                 ("Name the navarasa — the nine emotions.", key("Śhṛiṅgāra, vīra, karuṇa, raudra, bhayānaka, bībhatsa, hāsya, adbhuta") + " and " + key("Śhānta")),
                 ("What skills did you revise with Vidūṣhaka?", key("body language, expression and voice, improvisation") + " and story building (beginning-middle-end)"))),
        tip("Theatre with a purpose:", "'Before you decide the story, tell me — who are you telling it to?' Theatre can build empathy, raise awareness and start meaningful conversations.")))
    s.append(card(2, "Genre, forms and framing questions", "46, 47, 48",
        answers((("What is a genre of theatre?", "a " + key("category based on form and style") + " — tragedy, comedy, fantasy and musical theatre are well-known genres; teams can even mix them (a comic tragedy!)"),
                 ("Name some forms of theatre you can take inspiration from.", key("puppetry") + " (string, shadow, rod, glove) and " + key("mime") + " (telling a story with no words, only movement, gesture and expression)"),
                 ("What are open-ended and close-ended questions?", key("open-ended") + " questions let people speak freely in their own words; " + key("close-ended") + " questions give fixed options (Yes/No) for clear, countable information"))),
        tip("Six steps to purposeful theatre:", "define your focus, frame questions, meet people and gather information, turn information into stories, build the story, and put up the team production.")))
    s.append(card(3, "The qualities of symbols (Exercise)", "50",
        answers((("Q5 — which qualities would you associate with a window?", key("openness, new perspectives and curiosity") + " (option i) — a window lets light and the outside world in"),
                 ("Q4 — how are the nine rasas performed?", "each of the " + key("nine rasas") + " is shown with either an action or a suitable line of speech"))),
        tip("Collect many views:", "using both open- and close-ended questions, and methods like questionnaires, interviews and observation, gives you a holistic picture of the people you meet.")))
    s.append(card(4, "Form your theatre team (your own work)", "44 to 50",
        own("Naming your team, designing its logo, choosing your genre and story, making a puppet and performing with it, miming a team goal, writing a theme story with a beginning-middle-end, and preparing a questionnaire for a local workshop are all your own creative team work.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Symbolism and metaphor on stage", "52",
        answers((("What is symbolism in theatre?", "when an " + key("object, action, colour, sound or movement represents something deeper") + " than its literal meaning — a single lamp may symbolise hope, a closed door may symbolise fear"),
                 ("What is a metaphor in theatre?", "a device that " + key("compares two dissimilar things") + " — a character walking in circles can be a metaphor for confusion or being trapped"),
                 ("Why are symbolism and metaphors used on stage?", "they give " + key("deeper meaning") + ", emotional connection, creativity with limited props, cultural expression and lasting " + key("visual impact")))),
        tip("A language of images:", "symbolism and metaphors turn theatre into a language of images, feelings and ideas, making a performance meaningful and unforgettable.")))
    s.append(card(2, "Colours of the rasas (Nāṭyaśhāstra)", "54",
        match([("", "Śhṛiṅgāra (beauty)"), ("", "Hāsya (humour)"), ("", "Vīra (bravery)"), ("", "Raudra (anger)")],
              [("", "Sky blue"), ("", "White"), ("", "Yellowish white"), ("", "Red")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("More rasa colours:", "the Nāṭyaśhāstra also gives grey for karuṇa (compassion), blue for bībhatsa (disgust), black for bhayānaka (fear) and yellow for adbhuta (wonder).")))
    s.append(card(3, "Symbolism with music, light and props", "55, 58, 59",
        answers((("Which svaras evoke which rasas, per the Nāṭyaśhāstra?", key("M and P") + " for hāsya and śhṛiṅgāra; " + key("S and R") + " for vīra, raudra, bhayānaka and adbhuta; " + key("G and N") + " for karuṇa; and " + key("D") + " for bībhatsa"),
                 ("How does the brightness of light carry meaning?", key("bright light") + " shows clarity, revelation and happiness; " + key("dim light") + " shows fear, secrecy and suspense; a sudden blackout shows shock or a dramatic ending"),
                 ("How can a prop become a symbol?", "a " + key("broken mirror") + " may symbolise inner conflict, a " + key("key") + " may represent freedom or secrets, and an empty chair can stand for loss"))),
        tip("Levels matter:", "higher platforms symbolise authority or dominance, while lower levels show vulnerability or submission.")))
    s.append(card(4, "Design the symbols (your own work)", "54 to 61",
        own("Choosing the mood, music, colours, costumes, make-up, props, levels and lighting for the two scenes, showing a person growing wiser over ten years with no words, and matching a friend to each colour are all your own creative interpretation — there is no single right answer.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Why lighting matters on stage", "63",
        answers((("Why is lighting important in theatre?", "light is what lets us " + key("see") + " — we see an object when light falls on it and reflects to our eyes; most theatres use a " + key("black box") + " (a dark space) so stray reflections are minimised"),
                 ("What are the objectives of stage lighting?", key("visibility") + ", information about the scene (day/night, indoor/outdoor), creating mood, visual composition, drawing attention, and conveying " + key("symbolism and special effects")),
                 ("Why is lighting design called 'painting with light'?", "a lighting designer starts with a " + key("dark space") + " and uses lights of different colours to bring a vision to life, just as a painter uses pigments on a canvas"))),
        tip("Exercise Q1:", "the purpose of lights is visibility, mood, information and symbolism; the common stage lights are the floodlight, PAR, Fresnel/PC and profile (spotlight).")))
    s.append(card(2, "Stage lighting equipment", "64, 65",
        answers((("What is a floodlight?", "one of the simplest fixtures — it " + key("floods an area with light") + " using a source and reflector, with no lens and little control over the beam's size or shape"),
                 ("What is a PAR, and what is a Fresnel?", "a " + key("PAR") + " (Parabolic Aluminised Reflector) gives an intense, slightly oval beam for general cover; a " + key("Fresnel") + " (and the PC) gives some control over the beam's size and shape"),
                 ("Which light gives the most control?", "the " + key("profile (spotlight)") + " — it can make a hard or soft edge, control the beam's size and shape, and project a pattern using a " + key("gobo")))),
        tip("Light positions:", "cross lights shape the actor from the sides, backlights add depth and silhouette, top lights give an overhead effect, and footlights light from below for special effects.")))
    s.append(card(3, "Sound design and the mic (Exercise)", "68, 71",
        answers((("What are the three categories of a theatre sound system?", key("input") + " (microphones that capture sound), signal " + key("routing/processing") + " through a mixer (sound console), and " + key("output") + " (speakers that turn the signal back into sound)"),
                 ("Q3 — match each mic to its purpose.", "the " + key("lapel mic") + " (free movement) suits a play performance; the " + key("foot mic") + " (on the floor near the front) catches minute sounds; the " + key("dynamic mic") + " (cuts outside noise) suits a seminar or a talk by a chief guest"))),
        tip("Exercise Q2:", "if the soldiers already wear red costumes, a red light would wash them out and flatten the scene — the costumes and lighting colours must harmonise.")))
    s.append(card(4, "Make a spotlight and a soundscape (your own)", "65, 69",
        own("Making your own spotlight and gobo from a torch and black paper, and the 'design the moment' exercise where you pick the light colour, direction and sound for a dramatic situation, are your own hands-on experiments — the choices are yours.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The director and the nine stage divisions", "73, 74, 75",
        answers((("What does the director do?", "the director is the " + key("guiding vision") + " — like the captain of the ship, they plan the actors, dialogues, movements, entries and exits, the props, costumes, light, sound and sets"),
                 ("What is blocking?", "deciding the " + key("positions of sets, props and actors") + " and their entries and exits, using the universal vocabulary of stage division"),
                 ("What are the nine stage divisions?", key("upstage left, centre, right") + "; " + key("stage left, centre stage, stage right") + "; and " + key("downstage left, centre, right") + " — downstage (near the audience) is the strongest area"))),
        tip("Big picture and detail:", "the director must know the minutest detail of each scene and also hold the 'larger vision' of the whole play's impact on the audience.")))
    s.append(card(2, "Chaturvidha Abhinaya and styles of direction", "76, 78",
        answers((("What are the five styles of direction?", key("realistic") + ", abstract or symbolic, " + key("devised") + " (created by the group in rehearsal), " + key("script-based") + " and collaborative"),
                 ("What is the Chaturvidha Abhinaya of the Nāṭyaśhāstra?", "the four pillars of performance — " + key("āṅgika") + " (body), " + key("vāchika") + " (voice), " + key("āhārya") + " (accessories, costume) and " + key("sāttvika") + " (inner experience)"))),
        tip("Indian folk traditions:", "Gaura-līlā (Manipur), Bhūta-kola (Karnataka), Rammāṇ (Uttarakhand, a UNESCO heritage) and Teyyam (Kerala, over 400 variants) all blend acting with ritual.")))
    s.append(card(3, "Global schools of acting (Exercise)", "79, 80",
        answers((("Name the global schools of acting and their founders.", "the " + key("System / Method") + " (Stanislavsky and Lee Strasberg), " + key("Epic Theatre / Alienation") + " (Bertolt Brecht), " + key("Poor Theatre") + " (Jerzy Grotowsky) and " + key("Stella Adler's Technique")),
                 ("Q6 — match the Indian name to its description.", key("āṅgika") + " = body language; " + key("Bhūta-kola") + " = a divine folk tradition of Karnataka; " + key("Gaura-līlā") + " = performance in Manipur; " + key("āhārya") + " = costume, jewellery, set and props"))),
        tip("Method vs Epic:", "Method acting draws on the actor's own true emotions ('magic if'), while Brecht's Epic Theatre keeps a distance from the character so the audience keeps thinking.")))
    s.append(card(4, "Direct and act it out (your own work)", "77, 80, 83",
        own("Re-designing a scene using movement, voice, stage positions or no emotion, bringing a painting or sculpture to life as a 'living painting', the solo-to-ensemble exercise, and planning and running a workshop for younger students are all your own direction and acting work.")))
    return s


# ======================================================================= MUSIC

# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Genres and the three broad types of music", "92, 94",
        answers((("What is a genre (vidhā) in music, and what is śhailī?", "a " + key("genre") + " is a category of music with characteristic features — its instruments, singing style, rhythm and origin; " + key("śhailī") + " is the style of presentation within that category"),
                 ("Into which three broad areas is most Indian music grouped?", key("Classical / Semi-classical") + " (rāga-based, with improvisation), " + key("Folk / Indigenous / Regional") + " (community-based, passed on orally), and " + key("Popular / Film") + " music (hybrid, contemporary)"),
                 ("What is the structure of a devotional song?", "a " + key("chorus (pallavī or sthāyī)") + " followed by two or more verses (" + key("charaṇas or antarās") + ")"))),
        tip("Genres overlap:", "music genres are not watertight compartments — folk tunes become rāgas, rāgas become film songs, and folk music enters cinema.")))
    s.append(card(2, "Music, emotion and patriotism", "96",
        answers((("How does music connect to the navarasa?", "music can " + key("awaken the nine rasas") + " within us — a calm piece leads to Śhānta rasa, a powerful rhythm inspires vīra rasa"),
                 ("Which patriotic song is described, and who wrote it?", key("Vande Mātaram") + ", written by " + key("Bankim Chandra Chatterjee") + "; 2025 marked its 150th anniversary"),
                 ("What is music therapy?", "the use of " + key("music — rhythms, melodies and sounds — to improve mental health") + " and well-being, reducing stress, anxiety and physical tension"))),
        tip("Folk songs hold knowledge:", "folk music is intimately tied to community traditions; a seed-sowing song from Nagaland, for example, records the whole cycle of preparing jhum land and sowing.")))
    s.append(card(3, "Match the music terms (Exercise)", "102",
        match([("", "Folk Music"), ("", "Classical Music"), ("", "Genre / Vidhā"), ("", "Navarasa")],
              [("", "Belongs to a particular region"), ("", "Structured, with rules for composition"), ("", "A style of music"), ("", "Is connected to emotions")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Both are traditional:", "classical and folk are both ancient, living, orally-handed-down traditions; classical is rāga-based and rule-bound, while folk is rooted in a region's everyday life and language.")))
    s.append(card(4, "My world of music (your own work)", "93 to 101",
        own("Naming and keeping a music journal, listening to and identifying genres, making a playlist that mirrors your mood, mapping regional folk forms, and writing a song about your family tradition are all your own listening and creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "The science of sound in instruments", "104, 105",
        answers((("How can the sound of a plucked string be varied?", "by " + key("tightening or loosening") + " it (to raise or lower the pitch), using a " + key("hollow box") + " (to increase loudness), and changing the " + key("thickness or material") + " (to vary the quality)"),
                 ("What did C.V. Raman discover about the mṛidaṅgam?", "that its membranes " + key("vibrate in complex patterns") + " giving a rich, sustained, tunable sound — especially because of the " + key("karaṇai / syāhī") + ", the black central patch"),
                 ("What are the four categories of instruments?", key("tata-vādya") + " (string), " + key("suṣhira-vādya") + " (wind), " + key("avanaddha-vādya") + " (percussion) and " + key("ghana-vādya") + " (solid)"))),
        tip("Exercise Q1:", "when a string is tightened the pitch increases; the diaphragm and lungs form the air-pressure subsystem; the hollow body amplifies the sound through resonance.")))
    s.append(card(2, "The three subsystems of the human voice", "106",
        match([("\U0001FAC1", "Air pressure system"), ("\U0001F5E3️", "Vibratory system"), ("\U0001F443", "Resonating system")],
              [("", "Diaphragm, lungs and surrounding muscles"),
               ("", "Voice box (larynx) and vocal folds"),
               ("", "Throat, mouth and nasal cavities")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("Care for your voice:", "drink enough water to keep the vocal cords hydrated, eat a healthy diet, and speak at a moderate volume rather than shouting.")))
    s.append(card(3, "Maths in tāla, and true or false (Exercise)", "109, 110",
        answers((("How does the LCM help in rhythm?", "the " + key("Lowest Common Multiple") + " tells us when two rhythmic cycles meet — a 3-beat and a 4-beat phrase clap together after " + key("12") + " beats (the LCM of 3 and 4)"),
                 ("Q5 — Jhaptāla has 10 beats and Keherwā has 8. When do they meet?", "after " + key("40 beats") + " — the LCM of 10 and 8"),
                 ("Q2 — true or false?", key("True") + ": the thickness of a string affects the quality of sound. " + key("False") + ": drinking water is bad for the voice. " + key("False") + ": C.V. Raman experimented on the veena (he studied the mṛidaṅgam and tabla)"))),
        tip("Teen Tāla and Ektāla:", "Teen Tāla has 16 beats and Ektāla has 12, so both complete full cycles together after 48 beats (the LCM of 12 and 16).")))
    s.append(card(4, "Experiment with sound (your own work)", "104 to 110",
        own("Making a stringed-instrument model from rubber bands and a box, feeling the three vocal subsystems with your own breath, building rhythmic phrases for 7, 8 and 9 akṣharas, and designing your own string instrument are all your own experiments and designs.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Svaras, rāga and the rāga-jāti", "112, 113",
        answers((("How many notes and note positions are there?", "there are " + key("7 notes (svaras)") + " — S R G M P D N — and " + key("12 note positions") + "; S and P are invariant (achala/prakṛiti-svara) and R G M D N have higher and lower variants (chala/vikṛiti-svara)"),
                 ("What is a rāga?", "a " + key("melodic framework") + " made of a set of notes — one of the reasons Indian Classical Music is so sophisticated and scientific"),
                 ("What is the rāga-jāti classification?", "grouping by the " + key("number of notes") + " in the scale — " + key("Saṁpūrṇa (7)") + ", " + key("Ṣhāḍava (6)") + " and " + key("Auḍava (5)")))),
        tip("Exercise Q10:", "5 up and 6 down is Auḍava-Ṣhāḍava; 6 up and 5 down is Ṣhāḍava-Auḍava; 5 both ways is Auḍava-Auḍava; 7 both ways is Saṁpūrṇa-Saṁpūrṇa.")))
    s.append(card(2, "Melakartā and Thāṭ systems", "115, 116",
        answers((("What is the Carnatic 72 Meḻakartā system, and who devised it?", "the " + key("72 parent (janaka) scales") + " that use all seven svaras in ascent and descent, derived by " + key("Venkatamakhi") + " in the Chaturdaṇḍī-Prakāśhikā (18th century)"),
                 ("What is the Hindustani Thāṭ system, and who devised it?", "a grouping of all rāgas into " + key("10 thāṭs") + " (scales of 7 svaras), developed by " + key("Pandit Vishnu Narayan Bhatkhande") + " in the early 20th century"),
                 ("What are janaka and janya rāgas?", "a " + key("janaka") + " is a parent meḻakartā; a " + key("janya") + " rāga is derived from it by dropping or reordering notes — e.g. Haṁsadhvani comes from Śhaṅkarābharaṇam"))),
        tip("Exercise Q5:", "a 5-note rāga is Auḍava; the Meḻakartā system was devised by Venkatamakhi; Bhatkhande grouped Hindustani rāgas in the Thāṭ system.")))
    s.append(card(3, "Tāla — the rhythmic cycle", "122, 123",
        answers((("What do mātrā, vibhāg, tālī, khālī and sam mean?", key("mātrā") + " is one beat, " + key("vibhāg") + " a group of beats, " + key("tālī") + " a stressed (clapped) beat, " + key("khālī") + " an empty (waved) beat, and " + key("sam") + " the first and most important beat"),
                 ("Describe Teen Tāla and Jhaptāla.", key("Teen Tāla") + " has 16 mātrās in 4 vibhāgs (tālī on 1, 5, 13; khālī on 9); " + key("Jhaptāla") + " has 10 mātrās in 2-3-2-3 (tālī on 1, 3, 8; khālī on 6)"),
                 ("Name two popular Carnatic tālas.", key("Ādi Tāla") + " (8 beats) and " + key("Rūpaka Tāla") + " (6 beats)"))),
        tip("Exercise Q2:", "a rāga with 6 notes in ascent and 6 in descent is Ṣhāḍava — for example Gurjarī Todī or Śhrīrañjanī.")))
    s.append(card(4, "Sing and keep tāla (your own work)", "114 to 125",
        own("Writing your own Auḍava, Ṣhāḍava and Auḍava-Ṣhāḍava scales, fitting lyrics in any language to Teen Tāla and Rūpaka Tāla, and modifying your family song to fit a tāla are all your own singing and rhythm practice.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Music, migration and hybrid genres", "128, 129",
        answers((("What is migration, and what is a diaspora?", key("migration") + " is the movement of people to settle in a new place; a " + key("diaspora") + " is a community from the same origin that settles in a new country, carrying its music with it"),
                 ("What is Chutney music?", "a lively hybrid genre from Indians of " + key("Bihar and Uttar Pradesh who migrated to the Caribbean") + " — Bhojpuri folk songs and the dholak blended with soca and calypso"),
                 ("What is UK Bhangra?", "the Punjabi " + key("Bhangra") + " of migrants to the UK, " + key("blended with reggae, hip-hop and electronic sounds") + " into fast beats and heavy bass"))),
        tip("Music crosses both ways:", "the Siddi community brought African traditions into the Gujarati Siddi Dhamāl, and flamenco of southern Spain traces to Roma migrations from Rajasthan.")))
    s.append(card(2, "Families of instruments", "129 to 133",
        answers((("What is the lute family?", key("plucked string instruments") + " with a wide resonating body and narrow neck — the West Asian oud, European banjo, Japanese shamisen, Puerto Rican cuatro and Indian sarod"),
                 ("Name some flutes from around the world.", "the " + key("ocarina") + " (vessel flute, clay), the " + key("recorder") + " (duct flute, Europe), the " + key("bansuri") + " (transverse, India, bamboo) and the " + key("shakuhachi") + " (end-blown, Japan)"),
                 ("What is the veena made of, and what are its parts?", "a single block of " + key("jackwood") + "; it has a resonator called the " + key("kuḍam") + " and a long hollow neck called the " + key("daṇḍi") + ", with a carving of the mythical yazhi"))),
        tip("Exercise Q4:", "the cuatro is from Puerto Rico, the sarod from India, the shamisen from Japan and the oud from West Asia.")))
    s.append(card(3, "Why music travels (Exercise)", "134",
        answers((("Q7 — what purpose does music serve when people migrate?", "it gives a " + key("link to home") + ", helps migrants bond with each other, " + key("preserves cultural practices") + ", and lets them express their feelings and hardships"),
                 ("Q10 — how do a violin and a guitar sound different?", "the " + key("violin is bowed") + ", giving a smooth, sustained sound; the " + key("guitar is plucked") + ", giving a shorter, decaying sound"))),
        tip("One classification, everywhere:", "the Nāṭyaśhāstra's four categories — tata, suṣhira, avanaddha and ghana — fit musical instruments found anywhere in the world.")))
    s.append(card(4, "Discover and compare (your own work)", "128 to 134",
        own("Writing a song about your home for a journey away, finding instruments of the zither or bowed-string family and comparing them, and listening to two instruments to describe how they differ are all your own research and listening work.")))
    return s


# ======================================================================= DANCE

# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Body alignment and the elements of a movement", "141, 142",
        answers((("What is sauṣhṭhava?", "the " + key("poised, well-aligned stance") + " of a dancer — body erect yet relaxed, with the ears, shoulders and waist in one vertical line"),
                 ("What are rekhā and rūpa?", key("rekhā") + " is the linear or curved forms (lines and arcs) made with the body; " + key("rūpa") + " is the dancer's disposition — a bright face and expressive eyes reflecting the emotion"),
                 ("What is the difference between nṛitta and nṛitya?", key("nṛitta") + " is pure, non-narrative dance (movement for joy, no meaning); " + key("nṛitya") + " is dance that narrates or expresses a story, blending nṛitta with abhinaya"))),
        tip("Rhythm and tempo:", "Indian dances use rhythmic cycles of 3, 4, 5, 7 and 9 beats, and three basic tempos (laya) — slow, medium and fast.")))
    s.append(card(2, "Chaturvidha Abhinaya — four ways to express", "145, 147, 148",
        match([("\U0001F57A", "Āṅgika abhinaya"), ("\U0001F5E3️", "Vāchika abhinaya"), ("\U0001F451", "Āhārya abhinaya"), ("❤️", "Sāttvika abhinaya")],
              [("", "Using the body — gesture and movement"),
               ("", "Using verbal elements — song and recited syllables"),
               ("", "Using appearance — costume, make-up and props"),
               ("", "Using inner emotion — deep, genuine feeling")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Chhau masks:", "Seraikela and Purulia Chhau use impressive masks, while Mayurbhanj Chhau uses no mask and relies on stylised body movements to express meaning.")))
    s.append(card(3, "Abhinaya and dance in cinema", "145, 151",
        answers((("Which Chaturvidha Abhinaya is 'not' for body alignment?", "of the four, body alignment needs sauṣhṭhava, rekhā and rūpa — " + key("vāchika") + " (the voice) is the one not about alignment (Exercise Q1)"),
                 ("Give examples of Indian dance in cinema.", "Bhangra in " + key("Jab We Met") + ", Kathak in " + key("Devdas") + ", Ghoomar in Padmaavat and Lāvaṇī in Natarang; the first dance film, " + key("Kalpana") + ", was made by Uday Shankar in 1948"))),
        tip("Dance maestros:", "the chapter shows legends conveying each rasa — Kelucharan Mohapatra (Odissi), Kanak Rele (Mohiniyattam), Saroja Vaidyanathan (Bharatanatyam) and Jatin Goswami (Sattriya).")))
    s.append(card(4, "Explore movement (your own work)", "141 to 153",
        own("Exploring geometry and shapes with your body, holding the sauṣhṭhava pose, connecting five shapes into a flowing movement with a chosen mood and tempo, and journalling a live or cinema dance you watch are all your own movement and reflection work.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "Dance as visual poetry (dṛiśhya-kāvya)", "154, 155",
        answers((("Why is Indian dance called dṛiśhya-kāvya?", "it is " + key("visual poetry") + " — it uses movement, gesture and facial expression to tell stories clearly and powerfully, from Śhākuntalam to Romeo and Juliet"),
                 ("What is Āṅgika Abhinaya in dance?", "using the " + key("body as the tool") + " of communication — stylised movements like sthāna, chārī, gati, utplavana, bhramarī and hastas"),
                 ("What are Vāchika and Āhārya Abhinaya in dance?", key("vāchika") + " uses verbal elements — speech, poetry, lyrics, narration and recited rhythmic syllables; " + key("āhārya") + " uses costumes, make-up and props"))),
        tip("Props add rhythm:", "the Lezim's metal cymbals (Maharashtra) and the chikkā wooden clapper of Bhangra (Punjab) add both a visual and a rhythmic layer to the dance.")))
    s.append(card(2, "The Dancing Śhiva of Badami", "155",
        answers((("How many hands does the Badami Dancing Śhiva have, and how many poses?", "the sixth-century CE sculpture has " + key("18 hands") + ", whose permutations can create " + key("81 different dance poses")),
                 ("Name some dances with only instrumental music.", "the " + key("Tārpā dance (Maharashtra)") + ", Diṁsā (Andhra Pradesh), Kaikoṭṭikaḻi (Kerala) and Rāut Nāchā (Chhattisgarh)"),
                 ("Name some dances with lyrical songs.", key("Bihu (Assam)") + ", Ghoomar (Rajasthan), Dhamāl (Haryana) and Rāuf (Kashmir)"))),
        tip("Costume tells the form:", "a dance form can often be identified simply by its costume and make-up, as these reflect the region's textile and jewellery traditions.")))
    s.append(card(3, "Singing while dancing (Exercise)", "158, 159",
        answers((("Q3 — in which forms do dancers sing and dance at the same time?", "in the " + key("Bauls of West Bengal") + " (who sing, narrate and dance with Bhakti songs), and temple and folk traditions where singing and dancing go together"),
                 ("Q5 — does costume enhance the āṅgika of a dance?", key("yes") + " — appropriate costume supports and enhances the movement, and often lets you identify the dance form at a glance"))),
        tip("Three abhinayas together:", "the integrated use of āṅgika, vāchika and āhārya lets the emotion and intent of a story be transmitted clearly to the audience.")))
    s.append(card(4, "Tell a story with movement (your own work)", "155 to 159",
        own("Striking sculpturesque poses of the Dancing Śhiva and building a movement sequence, dancing to instrumental and lyrical music and to your own singing, and identifying dance forms from their costumes are all your own movement and expression practice.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "A dance for every occasion", "161, 162",
        answers((("Which dances mark birth and weddings?", key("Badhāī (Madhya Pradesh)") + " and Sohar (Bihar) celebrate a birth; " + key("Khoriyā (Haryana)") + " and Chholiyā Nṛitya (Kumaon, Uttarakhand) are danced at weddings and processions"),
                 ("Which dance is part of funeral rituals?", key("Naṭa-Saṅkīrtana of Manipur") + ", in the Vaishnavite communities; Bārḍo Chham (Arunachal Pradesh) symbolises the journey between death and rebirth"),
                 ("Name some harvest-festival dances.", key("Bihu (Assam)") + ", Hojāgirī (Tripura) and Ummattāṭ (Karnataka), which begins with an invocation to the river Kaveri"))),
        tip("Dance crosses borders:", "Dandiya and Bhangra have travelled with the Indian diaspora — Bhangra now appears in flashmobs in Birmingham and at NBA half-time shows.")))
    s.append(card(2, "The Rāmāyaṇa across Southeast Asia", "166",
        match([("", "Thailand"), ("", "Java (Indonesia)"), ("", "Bali (Indonesia)"), ("", "Cambodia")],
              [("", "Ramakien — Khon masked dance-drama"),
               ("", "Sendratari Rāmāyaṇa — open-air dance-drama"),
               ("", "Kecak — chanting ensemble dance"),
               ("", "Reamker — Royal Khmer Ballet")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("One story, many renditions:", "the Rāmāyaṇa is also danced as Yama Zatdaw (Myanmar), Singkil (Philippines) and Phra Lak Phra Rām (Laos) — one story connecting many dance traditions.")))
    s.append(card(3, "Match the dances (Exercise)", "168",
        answers((("Q2 — match the purpose to the dance.", key("funeral rites") + " = Naṭa-Saṅkīrtana; " + key("good harvest") + " = Bihu; " + key("martial art as dance") + " = Mayurbhanj Chhau; " + key("community joy") + " = Garba"),
                 ("Q4 — match the country to its Rāmāyaṇa tradition.", key("Thailand") + " = Ramakien; " + key("Java") + " = Sendratari; " + key("Bali") + " = Kecak; " + key("Laos") + " = Phra Lak Phra Rām; " + key("Cambodia") + " = Reamker"))),
        tip("Bāli-jātrā:", "in Odisha, the Bāli-jātrā festival on Kārtika-Pūrṇimā still celebrates the ancient maritime trade voyages to Southeast Asia with songs and dances.")))
    s.append(card(4, "Connect through dance (your own work)", "163 to 167",
        own("Journalling the dances of your own and another region, learning and presenting two dance forms, respectfully fusing two dances, running a dance podcast interview, and presenting a Rāmāyaṇa episode through dance are all your own research, performance and creative work.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "What is choreography?", "170",
        answers((("What is choreography?", "the art of " + key("creating and arranging dance movements") + " into a visual pattern — the choreographer decides the placement of dancers, their directions, pauses and movements"),
                 ("Who first wrote about choreography in India?", key("Sage Bharata") + ", author of the Nāṭyaśhāstra, who over 2000 years ago described " + key("Piṇḍībandhas") + " — group formations of clustering, weaving, linking and moving in coordinated shapes"),
                 ("What is choreography called in Indian dance?", key("nṛitya-saṁrachanā") + " (dance creation) — it uses imagination, planning, teamwork and all the elements of dance learnt so far"))),
        tip("Guidance plus imagination:", "the Nāṭyaśhāstra says that once we understand the form, movement and meaning, we must think creatively and shape it in our own way.")))
    s.append(card(2, "What a choreography includes", "170, 171",
        answers((("What are the main parts of a choreography?", "a " + key("concept") + " (theme), a " + key("movement vocabulary") + " (the dance style), use of " + key("space") + ", practice and refinement, style, " + key("time") + " (rhythm, tempo, pauses) and choreographic tools"),
                 ("What are some choreographic tools?", key("repetition, contrast, canon, unison") + ", variation, formation changes, " + key("mirroring") + " and the use of props"),
                 ("How can movement patterns be created?", "by " + key("linking movements into sequences") + ", designing shapes with the body, arranging dancers into " + key("formations") + ", and creating symmetry or asymmetry"))),
        tip("Formations in folk dance:", "human formations like pyramids appear in Mallakhamba (Maharashtra), Karagāṭṭam (Tamil Nadu) and Bhangra (Punjab); the Bagurumba of Assam is inspired by the butterfly.")))
    s.append(card(3, "Space, and the three reviews", "173, 175",
        answers((("Why must a choreographer understand the dancing space?", "mapping the dance floor into lines and shapes lets the choreographer " + key("visualise the formations") + " and movement patterns before the dancers take their places"),
                 ("What are the three kinds of review of a choreography?", key("self-review") + " (did I communicate my concept clearly?), " + key("peer review") + " (feedback from classmates) and " + key("expert review") + " (constructive feedback from a teacher or invited expert)"))),
        tip("Nava Nritya:", "Manjushree Chaki Sarkar created Nava Nritya, a new contemporary vocabulary rooted in Indian aesthetics, and received the Sangeet Natak Akademi Award in 1994.")))
    s.append(card(4, "Create your choreography (your own work)", "173 to 177",
        own("Plotting dancers on a stage map, creating a solo movement on a concept of your choice and adapting it into a group choreography with formations and all four abhinayas, and reflecting through self, peer and expert review are all your own creative choreography work.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "The seven elements of visual art", "188",
        answers((("What are the seven elements of visual art?", key("point, line, shape and form, texture, colour, value") + " and " + key("space") + " — the basic components used to create any artwork"),
                 ("What are the four types of paintings in the Chitra-sūtra?", key("Satya") + " (realistic), " + key("Vaiṇika") + " (classical/lyrical), " + key("Nāgara") + " (urban/refined) and " + key("Miśhra") + " (mixed), as described in the Viṣhṇu-dharmottara Purāṇa"),
                 ("What is an art journal, and why keep one?", "a " + key("record of everyday experiences") + " — drawings, pictures, notes — that captures a moment, promotes keen observation and shows your growth over time"))),
        tip("Exercise Q1:", "of form, balance, point and texture, the one that is NOT an element of art is balance — balance is a principle of design, not an element.")))
    s.append(card(2, "The six principles of visual design", "190",
        answers((("Name the six principles of visual design.", key("unity and harmony") + ", " + key("balance") + ", " + key("rhythm and movement") + ", " + key("emphasis") + ", " + key("proportion") + " and " + key("hierarchy") + " (order of importance)"),
                 ("What are the different ways of visual journalling?", key("photography, videography, collage") + " and " + key("drawing or sketching")),
                 ("Why is sketching important, and how is it done?", "it is a warm-up for " + key("spontaneous observation") + "; visualise the basic shapes first, draw lightly and quickly, and darken the lines only once you are happy with the form"))),
        tip("Famous journals:", "Leonardo da Vinci's notebooks, Frida Kahlo's diary, Rabindranath Tagore's doodles and Ustad Mansur's bird paintings are inspiring examples of visual journalling from history.")))
    s.append(card(3, "Read the artwork (Exercise)", "192",
        answers((("Q2 — name two forms of visual journalling.", key("photography and videography") + " (collage and drawing/sketching are also correct)"),
                 ("How do you write a journal entry well?", "be " + key("authentic") + ", write the " + key("date, time and place") + ", include your notes and thoughts with each drawing, and set weekly goals to track your progress"))),
        tip("Observe, don't copy:", "the Visual Arts classroom encourages keen observation of everyday life and discourages copying images from other pictures and photographs.")))
    s.append(card(4, "Journal and sketch daily (your own work)", "188 to 192",
        own("Dedicating a journal page to each of the seven elements, keeping a daily sketching schedule of objects, plants, animals and buildings, collecting and analysing designs for the six principles, and reflecting on your own sketches are all your own observation and practice work.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Mediums and materials", "194 to 197",
        answers((("What does the word 'medium' mean in visual art?", "the " + key("materials, tools and processes") + " used to make an artwork — pencils, charcoal, pastels, inks, paints, clay, fibres and even digital devices"),
                 ("What is pencil 'lead' really made of?", key("graphite") + ", not the metal lead (Pb); under very high temperature and pressure, graphite can turn into diamond"),
                 ("How are oil pastels and dry pastels different?", key("oil pastels") + " are like wax crayons but more vibrant and blendable; " + key("dry pastels") + " are powdery and similar to charcoal"))),
        tip("Care for materials:", "clean brushes right after use and dry them bristles-up, close tubes and bottles tightly, and store sharp tools and paper safely — this keeps materials shareable and artworks long-lasting.")))
    s.append(card(2, "Colour theory and the colour wheel", "202",
        answers((("What basic colours does the Chitra-sūtra list?", key("white, yellow, red, blue and black") + " — mixing these produces innumerable other colours"),
                 ("What are complementary and analogous colours?", key("complementary") + " colours sit directly opposite on the colour wheel; " + key("analogous") + " colours lie next to each other"),
                 ("What are tints, shades and tones?", "adding " + key("white") + " to a colour makes a tint, adding " + key("black") + " makes a shade, and mixing grey makes a tone"))),
        tip("Indian sculptural crafts:", "Sumok Thyāktuk bamboo hats are woven by the Lepchas of Sikkim, and Śholāpith (and Neṭṭī in Tamil Nadu) carves the spongy white pith of the śholā plant into decorative objects.")))
    s.append(card(3, "Perspective techniques", "203, 204",
        answers((("What is linear perspective?", "parallel lines are drawn to " + key("converge at a vanishing point") + " on the horizon — like the lines of a corridor meeting in the distance — to create the illusion of depth"),
                 ("What is aerial (atmospheric) perspective?", "using " + key("colour tonalities") + " to show distance — far mountains look hazy and pale, while near objects are richer and more detailed"),
                 ("Exercise Q1 (Fig. 15.11) — what perspective is used?", "the Deccan miniature shows " + key("both") + " linear and aerial perspective — a confluence of techniques"))),
        tip("Perspective, two meanings:", "in art, perspective shows 3-D depth on a flat surface; the word also means a person's own opinions and attitudes, shaped by their experiences.")))
    s.append(card(4, "Craft and paint it (your own work)", "201 to 206",
        own("Listing the mediums you want to try, researching and reporting on two Indian sculptural crafts, handcrafting a three-dimensional object, making a mixed-media colour wheel, and creating an artwork of dancers using linear and aerial perspective are all your own craft and drawing work.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "What makes a visual composition?", "208, 209",
        answers((("What is a visual composition?", "it is created when the " + key("elements of art are arranged") + " by applying the principles of visual design; it can be two-dimensional (painting, textile) or three-dimensional (sculpture, relief)"),
                 ("What is the difference between realistic and abstract art?", key("realistic") + " (or naturalistic) artworks resemble objects and people as they appear in reality; " + key("abstract") + " artworks are imaginative and may not resemble real things"),
                 ("What is a compositional layout?", "the " + key("arrangement of all the visual components") + " — their size, position, alignment, colour and proportion — so they correlate into one harmonious picture"))),
        tip("Realistic and abstract together:", "some compositions combine both — 'There comes Papa' by Raja Ravi Varma is realistic, while Akbar Padamsee's 'Metascape' is abstract.")))
    s.append(card(2, "Iteration, balloons, title and colour", "210, 214, 215",
        answers((("What is an iteration?", "each " + key("version created in the process") + " of designing a layout — you experiment with different images and arrangements before finalising one"),
                 ("What are speech balloons?", "the " + key("graphic symbols") + " that hold the text in a comic strip — different shapes show speaking, thinking, shouting or whispering"),
                 ("What is the difference between a title and a topic?", "the " + key("topic") + " is the subject matter of the artwork; the " + key("title") + " is the name you assign to it"))),
        tip("Using black:", "black is a very strong colour — use it in small quantities while mixing, and apply plain black only after all the other colours are in place.")))
    s.append(card(3, "Choosing balloons and terms (Exercise)", "215",
        answers((("Q1 — which speech balloons suit an excited child and a hushing parent?", "the child's line is drawn in a " + key("shouting / excited balloon") + " and the parent's reply in a " + key("whispering balloon")),
                 ("Q2 — which term fits a realistic painting and an abstract one?", key("realistic") + " is used when the image resembles reality; " + key("abstract") + " is used for an imaginative image that does not"))),
        tip("Why layout matters:", "a layout has many possible arrangements, each conveying a different visual impact, meaning and emotion — so it is worth making several iterations before finalising one.")))
    s.append(card(4, "Compose your own artwork (your own work)", "209 to 216",
        own("Creating a four-part comic strip with your own characters, a thematic painting on a theme and shape of your choice, or a group collage — planning iterations, colouring in sequence and choosing a title — are all your own composition work.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "The branches of visual arts", "218 to 220",
        answers((("Name the major branches of the Visual Arts.", key("drawing and painting, sculpture, printmaking, photography") + ", applied arts and design, " + key("heritage crafts") + ", and arts research and management"),
                 ("What is printmaking?", "techniques that let an artist make " + key("multiples of the same artwork") + " in editions, by inking a carved surface (woodblock, metal plate, lino) and pressing paper onto it — woodcut, lithography, etching and screen printing"),
                 ("How is fine-art photography different from photo journalism?", key("photo journalism") + " documents events, people and places for reportage; " + key("fine-art photography") + " extends to image-making, visual effects and photo-montage"))),
        tip("Applied arts:", "the applied arts include graphic design, product and industrial design, animation, film and video, and textile and fashion design — finding creative solutions for everyday needs.")))
    s.append(card(2, "Research, management and related fields", "221, 222",
        answers((("What is Art History, and what is Museology?", key("Art History") + " studies how art developed across regions and time and the factors that shaped it; " + key("Museology") + " is museum management, education and preservation (restoration and conservation)"),
                 ("Which disciplines are closely related to the Visual Arts?", key("architecture") + " (structural engineering plus design, to make buildings) and " + key("archaeology") + " (science and history, to study artefacts of the past)"),
                 ("Name some famous Indian painters.", key("Nandalal Bose, Abanindranath Tagore, Jamini Roy") + ", Amrita Sher-gil and Raja Ravi Varma"))),
        tip("Exercise Q2:", "any four branches may be listed — for example drawing and painting, sculpture, printmaking and photography.")))
    s.append(card(3, "Match the professional to the job (Exercise)", "222",
        answers((("Q1 — match each professional to their festival assignment.", "the " + key("graphic designer") + " makes a template for posters; the " + key("sculptor") + " makes a mascot for the entrance; the " + key("printmaker") + " creates invitations with wood-block prints; the " + key("photographer") + " documents the event"),
                 ("Did Visual Arts help enrich Dance, Music and Theatre?", key("yes") + " — set, costume, props, lighting and design from Visual Arts enrich every performing art"))),
        tip("Crafts revival:", "Kamaladevi Chattopadhyay and Pupul Jayakar (both Padma Vibhushan) are remembered for reviving India's heritage crafts.")))
    s.append(card(4, "Explore a branch (your own work)", "218 to 223",
        own("Documenting the work of two artists or craftspersons, interacting with a visual-arts professional from your region, making a personal motif inspired by Indian traditional designs, and making a collaborative collage from your journal sketches are all your own research and creative work.")))
    return s


CHAPTERS = [
    dict(number=1, file='01 - Introduction to the History of Arts.pdf',
         title='Introduction to the History of Arts', unit="Madhurima &middot; History of Arts", build=ch1),
    dict(number=2, file='02 - The Stage Is Yours.pdf',
         title='The Stage Is Yours', unit="Madhurima &middot; Theatre", build=ch2),
    dict(number=3, file='03 - Symbols and Metaphors on Stage.pdf',
         title='Symbols and Metaphors on Stage', unit="Madhurima &middot; Theatre", build=ch3),
    dict(number=4, file='04 - Creativity in Light and Sound.pdf',
         title='Creativity in Light and Sound', unit="Madhurima &middot; Theatre", build=ch4),
    dict(number=5, file='05 - From Vision to Performance - Direction and Acting.pdf',
         title='From Vision to Performance: Direction and Acting', unit="Madhurima &middot; Theatre", build=ch5),
    dict(number=6, file='06 - Music and Us.pdf',
         title='Music and Us', unit="Madhurima &middot; Music", build=ch6),
    dict(number=7, file='07 - The Science of Music.pdf',
         title='The Science of Music', unit="Madhurima &middot; Music", build=ch7),
    dict(number=8, file='08 - Rāga and Tāla.pdf',
         title='Rāga and Tāla', unit="Madhurima &middot; Music", build=ch8),
    dict(number=9, file='09 - Music Travels Around the World.pdf',
         title='Music Travels Around the World', unit="Madhurima &middot; Music", build=ch9),
    dict(number=10, file='10 - Components of Dance.pdf',
         title='Components of Dance', unit="Madhurima &middot; Dance", build=ch10),
    dict(number=11, file='11 - Dance as Visual Storytelling.pdf',
         title='Dance as Visual Storytelling', unit="Madhurima &middot; Dance", build=ch11),
    dict(number=12, file='12 - Cultural Connections Through Dance.pdf',
         title='Cultural Connections Through Dance', unit="Madhurima &middot; Dance", build=ch12),
    dict(number=13, file='13 - Dance Choreography.pdf',
         title='Dance Choreography', unit="Madhurima &middot; Dance", build=ch13),
    dict(number=14, file='14 - Exploring the Fundamentals of Visual Arts.pdf',
         title='Exploring the Fundamentals of Visual Arts', unit="Madhurima &middot; Visual Arts", build=ch14),
    dict(number=15, file='15 - Mediums and Techniques in Visual Art.pdf',
         title='Mediums and Techniques in Visual Art', unit="Madhurima &middot; Visual Arts", build=ch15),
    dict(number=16, file='16 - Visual Composition.pdf',
         title='Visual Composition', unit="Madhurima &middot; Visual Arts", build=ch16),
    dict(number=17, file='17 - Branches of Visual Arts.pdf',
         title='Branches of Visual Arts', unit="Madhurima &middot; Visual Arts", build=ch17),
]

SOLUTIONS = CHAPTERS
