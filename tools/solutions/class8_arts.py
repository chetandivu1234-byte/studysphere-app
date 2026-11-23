"""Class 8 Arts — "Kriti III" (English): illustrated solution cards.

Kriti III is the Grade 8 arts/activity book, with four sections — Theatre
(Ch 1-4), Music (Ch 5-9), Dance (Ch 10-14) and Visual Arts (Ch 15-19). It is an
activity book: most tasks are the child's own creative work (play reading,
script writing, singing, dancing, drawing, stitching), so those are marked
own(...). Factual answers are given only where the book states facts — theatre
terms, script and genre types, music terms, ragas and talas, instruments,
dance vocabulary, art/craft forms and their regions, artists, monuments and
traditions. Every fact is checked against the official NCERT pages (hekr1
series, Reprint 2026-27) that were downloaded and read; no "correct" answer is
invented for an open or creative task.
"""
from solution_kit import *  # noqa: F401,F403


# ===================================================================== THEATRE

# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Play reading and the voice", "4, 6",
        answers((("What is rehearsed reading (play reading)?", "a form of theatre performed " + key("without set, props, costumes or make-up") + " — the actors, in regular clothes, sit on chairs on stage and read their character's lines aloud"),
                 ("How are play reading and mime different?", key("Play reading") + " is a performance with only voice and no action; " + key("mime") + " is a performance with no voice, only action"),
                 ("What is Vachika abhinaya?", "in the Natyashastra, any performance that uses " + key("speech or language") + " (even songs in dance); vachika means 'speech or language'"))),
        tip("The power of the voice:", "play reading sharpens the imagination and connects the text to the audience with no set or costume — all the effort goes into the voice.")))
    s.append(card(2, "The three voice subsystems", "6",
        match([("\U0001FAC1", "Air pressure system"), ("\U0001F5E3️", "Vibratory system"), ("\U0001F443", "Resonating system")],
              [("", "Diaphragm, ribs and lungs — provide and regulate air pressure"),
               ("", "Voice box (larynx) and vocal folds — vibrate to make sound waves"),
               ("", "Vocal tract: throat, oral and nasal cavities — shape the recognisable voice")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("More than the cords:", "many people think voice comes only from the vocal cords, but three subsystems work together to make your sound.")))
    s.append(card(3, "Volume and pitch in animal sounds", "9, 10",
        answers((("What are volume and pitch?", key("Volume") + " is how loud or soft a sound is; " + key("pitch") + " is how high or low a sound is"),
                 ("A lion's roar — what volume, pitch and emotion?", "very loud, " + key("low") + " pitch — showing " + key("power and dominance")),
                 ("A mouse's squeak — what volume, pitch and emotion?", "soft, " + key("high") + " pitch — showing " + key("fear or excitement")),
                 ("A bear's growl — what volume, pitch and emotion?", "loud, " + key("low") + " pitch — showing " + key("aggression or threat")))),
        tip("Voice carries feeling:", "loud volume can show anger or joy, soft volume sadness or kindness; a high pitch shows excitement or fear, a low pitch seriousness or calm.")))
    s.append(card(4, "Speak, guess and emote", "7 to 13",
        own("Practising tongue twisters for clarity, playing with word stress and speed for diction, the 'Guess the Animal Emotion' game, filling in your own volume and pitch for the actor's lines, and speaking in gibberish with emotion are all your own voice practice — there is no single correct answer.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Why we write, and scripts of old", "17, 18",
        answers((("Why is writing down ideas important?", "it brings " + key("clarity") + ", builds on ideas with creativity, lets you " + key("share for collaboration") + ", helps you remember and refer back, and acts as a " + key("record for the future")),
                 ("What did ancient Indians call drama?", key("rupa or rupaka") + "; the writings were also called " + key("drushya kavya") + " (visible poetry), and the Sanskrit playwrights were also poets"),
                 ("What is the Dasha Rupaka?", "the " + key("ten types of drama") + " described in the Natyashastra — such as Nataka (5-10 acts, kings or divine beings), Prakarana, Bhana, Prahasana, Dima, Vyayoga, Samavakara, Anka, Ihamrga and Veethi"))),
        tip("The first script:", "according to the Natyashastra, the first written script was a Samavakara by Brahma, based on the Amrita Manthana (the churning of the ocean).")))
    s.append(card(2, "What is a genre?", "21, 22",
        answers((("What is a genre?", "a particular " + key("type or style") + " of art, music, literature or film, grouped by shared features of style and content"),
                 ("Name some common genres of drama.", key("Tragedy, Comedy, Historical Drama, Musical, Melodrama, Mystery") + ", Experimental, Fantasy and Docudrama"),
                 ("What is a tragicomedy?", "a " + key("blend of tragedy and comedy") + " — serious themes mixed with moments of humour and relief"),
                 ("Why is genre necessary?", "it gives a " + key("framework for understanding") + " a text and helps " + key("organise works") + " (as in a library or bookstore)"))),
        tip("Genres everywhere:", "music and dance have genres too — classical, folk, semi-classical, contemporary; visual arts has portrait, landscape and still life.")))
    s.append(card(3, "Playwrights and the Genre Genius quiz", "23, 24",
        answers((("What is the writer of a play called?", "a " + key("playwright")),
                 ("Who was Bharatendu Harishchandra?", "born in Varanasi in 1850, the " + key("father of modern Hindi literature") + " (pen name 'Rasa'); his famous play is " + key("Andher Nagri")),
                 ("Match the Genre Genius paragraphs to their genres.", "1 Vanishing Vada Pav = " + key("Mystery + Comedy") + "; 2 Lunchbox Rhapsody = " + key("Musical") + "; 3 The Last Paper Boat = " + key("Tragedy") + "; 4 Time-Travelling Tabla = " + key("Fantasy + Historical")))),
        tip("Our playwrights:", "T. P. Kailasam (born Karnataka, 1884) wrote plays mixing Kannada and English and was called 'Prahasana Prapitamaha' for his satire.")))
    s.append(card(4, "Script your style", "20, 24, 25",
        own("Writing one page as a dialogue, narrative, mime or musical script, and creating your own stories in your favourite genres are your own creative writing. Remember the 'Beginning - Middle - End' and an interesting conflict.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The five stages of theatre-making", "28 to 37",
        answers((("What are the five stages of making a play, as shown in the script?", key("Brainstorming") + ", Work Begins (writing), " + key("Rehearsals and Preparation") + ", the " + key("First Run-through") + ", and " + key("Showtime")),
                 ("Which backstage teams are formed for the show?", key("Script, Set and props, Make up and costume, Puppetry, Music, Dance") + " and " + key("Documentation")),
                 ("What is the golden rule when something goes wrong on stage?", "'" + key("The show must go on") + "' — actors don't stop; they stay calm, improvise and keep the story alive"))),
        tip("Backstage is a must:", "the teacher reminds the class that everyone has to be part of at least one backstage team — it is the foundation of a good performance.")))
    s.append(card(2, "Reading a script — Quiz Time", "42",
        answers((("Not every line is a dialogue. What are the non-dialogue lines called?", "they are called " + key("stage instructions") + " (stage directions); they tell the actions and the visual look of the scene"),
                 ("How can a reader tell dialogue from non-dialogue lines?", "the non-dialogue lines are written in " + key("italics and within brackets")),
                 ("How does the writer show the emotion a line should be said in?", "the emotion is given in " + key("italics within brackets, right after the character's name")))),
        tip("A true story:", "in 1995 in Dharwad, Karnataka, two crew members held a snapped backdrop up by hand for a full hour so a school show could go on.")))
    s.append(card(3, "Make your own drama", "38 to 43",
        own("Writing down your 'Thought Splash', analysing each scene of the script, and listing your own and your class's strengths and weaknesses for your performance are all your own reflection and creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Being a good audience", "46, 47",
        answers((("What is the duty of a good audience?", "to " + key("watch and listen respectfully") + " with full attention, " + key("not talk, fidget or use phones") + ", and " + key("applaud at the right time")),
                 ("How can success be expressed to the performers, per the Natyashastra?", "two ways — " + key("vocally") + " (words, exclamations, writing) and through the " + key("physical body") + " (clapping, standing up, giving gifts)"))),
        tip("From Chapter 27:", "the 27th chapter of the Natyashastra talks about the success of a performance; human success has ten features and divine success has two.")))
    s.append(card(2, "What is a review?", "47, 49",
        answers((("What is a review?", "the process of thoughtfully " + key("observing, reflecting and giving feedback") + " on a performance — not just finding faults but appreciating strengths and offering suggestions"),
                 ("What are the three types of reviews?", key("Self-review") + " (creators check their own work), " + key("Peer review") + " (contemporaries suggest) and " + key("Critical review") + " (a detailed analysis by everyone after the show)"),
                 ("Name some rules for writing a good review.", "don't be " + key("mean or personal") + ", give " + key("no spoilers") + ", justify your opinions, " + key("balance positives and negatives") + ", and keep it around 300 words"))),
        tip("View it again:", "a review should be so well written that the reader feels the show is being viewed again; reviews are also written for books, products, art and sports.")))
    s.append(card(3, "Watch, review and reflect", "48 to 51",
        own("Researching and watching a play, keeping a journal, writing your own review of a performance, and reflecting on how it feels to give and receive reviews are all your own observation and writing.")))
    return s


# ======================================================================= MUSIC

# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The elements of music", "57",
        answers((("What are the main elements of music?", key("melody (raga)") + ", " + key("rhythm (tala)") + " and " + key("lyrics (sahitya)")),
                 ("What is harmony?", "when different notes are " + key("sung at the same time") + " to produce a pleasant effect"),
                 ("What are the mandra saptak and the tara saptak?", "the " + key("lower register") + " (mandra saptak) and the " + key("higher register") + " (tara saptak) of your voice"))),
        tip("A raga, defined:", "Matanga's Brihaddeshi says the sound that is pleasant to the ears and aesthetically structured with swara and varna is called a raga.")))
    s.append(card(2, "Rhythm, konnakkol and tala", "59, 60, 62",
        answers((("What is konnakkol?", "the " + key("rhythm language") + " of Carnatic music, recited as spoken syllables"),
                 ("How many beats are in Adi tala, and how is it kept?", key("eight") + " beats — clap, little finger, ring finger, middle finger, clap, wave, clap, wave"),
                 ("What is chhandas?", "the " + key("metre or pattern") + " of a Sanskrit verse; the Anushtup Chhand follows a pattern of " + key("four")),
                 ("What do Ek gun, Dugun, Tigun and Chaugun mean?", key("1, 2, 3 and 4 bols per beat"))),
            ),
        tip("Many tabla patterns:", "stalwarts have created beautiful tala patterns such as Paran, Chakradhaar, Uthaan, Fard and Palta.")))
    s.append(card(3, "Sing, recite and lead", "57 to 64",
        own("The voice-range exercises, the sargam and harmony warmups, reciting the Sanskrit shlokas in rhythm, singing konnakkol and swaras in Adi tala, and leading or playing a role in a group ensemble are all your own singing practice.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The science of sound", "66",
        answers((("How is sound produced?", "by " + key("vibration") + " — a vibrating object makes sound waves that travel through a medium (air, water) to our ears"),
                 ("What is resonance?", "through resonance, sound is " + key("amplified or made louder") + " — for example, the hollow body of a percussion instrument"),
                 ("What is frequency, and how does it affect pitch?", "the " + key("number of vibrations per second") + "; a faster vibration gives a higher frequency and so a " + key("higher pitch")),
                 ("What is timbre?", "the " + key("tone or colour") + " of a sound; it varies with the material, construction and playing technique of the instrument"))),
        tip("Science in art:", "scientific principles are used to make musical instruments; tightening a sitar's tuning peg raises its tension and pitch.")))
    s.append(card(2, "Musicians and their instruments", "68, 69",
        match([("\U0001FA95", "Annapurna Devi"), ("\U0001FA88", "Pannalal Ghosh"), ("\U0001FA95", "Mysore Doraiswamy Iyengar")],
              [("", "Surbahar — the deep-toned 'bass sitar' (Maihar Gharana)"),
               ("", "Flute (bansuri) — first to introduce the seven-hole flute"),
               ("", "Veena — developed the distinctive 'Mysore Bani' style")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("A musical family:", "Annapurna Devi (born Roshanara Khan) was the daughter of Baba Allauddin Khan, who also founded the Maihar Band and taught Pannalal Ghosh.")))
    s.append(card(3, "Name the instrument (crossword clues)", "73",
        answers((("A string instrument played by Ustad Zakir Hussain, and one played by Pandit Ravi Shankar.", "the " + key("tabla") + " (Zakir Hussain) and the " + key("sitar") + " (Ravi Shankar)"),
                 ("A wind instrument played by Ustad Bismillah Khan; a keyboard wind instrument with reeds.", "the " + key("shehnai") + " (Bismillah Khan) and the " + key("harmonium")),
                 ("A clay pot percussion instrument; a set of water-filled bowls.", "the " + key("ghatam") + " and the " + key("jaltarang")))),
        tip("A bow for the folk:", "the sarangi is a bow instrument popular in the folk music of Rajasthan and Sindh; a violin is a four-stringed instrument also played with a bow.")))
    s.append(card(4, "Search, map and solve", "71 to 73",
        own("Finding the instruments in the word search, printing a map of India to mark where each percussion instrument is played, and completing the crossword are your own puzzle and project work.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Carnatic talas and the kriti", "75, 78",
        answers((("Name the seven main talas of Carnatic music.", key("Dhruva, Mattya, Rupaka, Jhampa, Triputa, Ata") + " and " + key("Eka")),
                 ("What are the three parts (angas) of a tala?", key("Laghu") + " (clap and finger counts, I), " + key("Drutam") + " (clap and wave, O) and " + key("Anudrutam") + " (a beat, U)"),
                 ("What are the three main parts of a kriti?", key("pallavi, anupallavi") + " and " + key("charanam") + "; you return to the pallavi after each"))),
        tip("Jathi and tala:", "the number of beats in a laghu is called jathi; Rupaka tala, used in 'Sri Gananatham Bhajare' by Muthuswami Dikshitar, is a cycle of 6 beats.")))
    s.append(card(2, "Raag Asavari", "81",
        answers((("Which notes are komal in Raag Asavari?", key("gandhar, dhaivat and nishad") + " are komal; the remaining notes are shuddh"),
                 ("What are its vaadi and samvaadi notes?", "the vaadi (most important) note is " + key("dhaivat") + " and the samvaadi is " + key("gandhar")),
                 ("When is Raag Asavari sung?", "in the " + key("second quarter of the day") + " (about 11 a.m. to 1 p.m.); a similar raga is Jaunpuri"))),
        tip("Audav-sampoorna:", "gandhar and nishad are left out in the ascent, so the raga's jathi is audav-sampoorna (five notes up, seven down).")))
    s.append(card(3, "Bhakti Sangeet and Sufi Qawwali", "85",
        answers((("When did the Bhakti movement take place, and what did it create?", "it swept across India from the " + key("6th century CE") + ", peaking in the 15th-17th centuries, and created new forms like " + key("kirtanas and bhajans")),
                 ("Name some Bhakti poets.", key("Mirabai and Tulsidas") + " in the north, and the Haridasa saints " + key("Purandara Dasa and Kanakadasa") + " in the south"),
                 ("What is Qawwali, and where did it arise?", "a music genre of " + key("Sufism") + ", the mystical side of Islam; it is widely performed in " + key("Punjab") + " and western India"))),
        tip("Sufi saints:", "Khwaja Moinuddin Chishti and Baba Farid focused on inner devotion; the Qawwali grew from this philosophy.")))
    s.append(card(4, "Sing and keep tala", "75 to 84",
        own("Singing the sapta-tala alankaras and the kriti 'Sri Gananatham Bhajare' while keeping tala, making your own swara patterns in Adi tala, and singing the Raag Asavari geets, a bhajan and a qawwali are your own singing practice.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Artists who overcame challenges", "88",
        answers((("Who was Ravindra Jain (1944-2015)?", "a much-loved " + key("music composer and songwriter") + " for Hindi films who was " + key("blind") + "; he composed music for over 200 films and for the TV series Ramayan"),
                 ("Which award did Ravindra Jain win?", "the " + key("Filmfare Award for Best Music Director") + " for Ram Teri Ganga Maili (1985)"))),
        tip("Barriers broken:", "many musicians overcame a disability or difficult circumstance to succeed; the book also asks you to learn about Ghatam Suresh Vaidyanathan and Puttaraj Gawai.")))
    s.append(card(2, "Musical monuments and pillars", "89, 90",
        answers((("Name some monuments connected to music.", "the " + key("Chennakeshava Temple") + " (Belur, Karnataka), " + key("Gwalior Fort") + " (Madhya Pradesh) and the " + key("Konark Sun Temple") + " (Odisha)"),
                 ("What are musical pillars?", "temple pillars that " + key("produce musical notes when struck") + " — such as the 56 pillars of the Vijaya Vittala Temple, Hampi"),
                 ("How do the musical pillars work?", "they are made of " + key("resonant stone") + " that vibrates at audible frequencies; being hollow with varying densities, they produce different notes"))),
        tip("Music, science and stone:", "the Airavateshwara temple (Tamil Nadu) has a stone staircase that gives different notes, and the Padmanabha Swamy temple (Kerala) has musical pillars too.")))
    s.append(card(3, "Imagine your future in music", "92, 93",
        own("Researching an artist who broke barriers, exploring a music institution, writing a newspaper article about your future self, and making your own musical autobiography are all your own research and creative work.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Traditional music in popular culture", "95, 96",
        answers((("What is 'Nimbooda Nimbooda', and who performs it?", "a traditional " + key("Rajasthani folk song") + ", performed by the " + key("Langa and Manganiar") + " musicians, that became popular through films"),
                 ("What does the Kashmiri song 'Rind posh maal' describe?", "the beautiful " + key("landscape of Kashmir") + " — its lakes, forests, trees, flowers and mountains"),
                 ("What is a jingle?", "a short, " + key("catchy song about a product") + " in an advertisement, meant to help people remember the brand"))),
        tip("Music for a cause:", "sporting events like Khelo India and the Olympics have signature theme tunes, and 'Namami Gange' is the theme song of the Clean Ganga movement.")))
    s.append(card(2, "Careers in music", "99 to 101",
        answers((("Name some careers in music besides singer or player.", key("sound engineer, music producer, event manager, music therapist") + " and " + key("music educator")),
                 ("What does a sound engineer do?", "an audio engineer who handles the " + key("recording, mixing and reproducing of sound") + " for live shows and recordings"),
                 ("What does a music therapist do?", "uses music as a tool to " + key("relieve pain, manage stress") + " and support mental health and rehabilitation"))),
        tip("At the intersection:", "music therapy lies where music, science and medicine meet; a music producer brings an artist's vision to life.")))
    s.append(card(3, "Make music a part of your life", "96 to 101",
        own("Singing the folk songs, creating your own jingle and advertisement poster, writing an anthem for a national cause, and researching or volunteering with a music professional are all your own creative and research work.")))
    return s


# ======================================================================= DANCE

# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "Breath and the elements of dance", "107, 109",
        answers((("What is prana, and why does it matter in dance?", "in yogic philosophy, prana is the " + key("vital breath of life") + "; dance is fuelled by it, and breathing relaxes the spine so the body can move with agility"),
                 ("How does breath work with movement?", "the body expands and bends with an " + key("inhale") + " and contracts with an " + key("exhale")),
                 ("What are the two elements that make up dance?", key("stillness") + " (static postures) and " + key("motion") + " (movement); every movement starts and ends in stillness"))),
        tip("Prana and pranayama:", "the flow of breath during inhalation and exhalation is called pranayama; it links two seamless dance movements.")))
    s.append(card(2, "The great dance texts", "110",
        match([("\U0001F4D6", "Natyashastra"), ("\U0001F30A", "Sangita Ratnakara"), ("\U0001FA9E", "Abhinaya Darpanam")],
              [("", "Bharata Muni, 5th c BCE — oldest text; on UNESCO's Memory of the World Register (2025)"),
               ("", "Sharangadeva, ~12th c CE — one of the first with an independent chapter on dance"),
               ("", "Nandikeshwara — the first book exclusively on dance")],
              [(0, 0), (1, 1), (2, 2)]),
        tip("Margi and deshi:", "the Natyashastra calls postures sthana and ways of moving chari, gati and mandala; texts follow its style (margi) but also note regional forms (deshi).")))
    s.append(card(3, "Postures, charis, gatis and karanas", "111, 116, 119",
        answers((("What are the three types of sthanas (postures) in the Natyashastra?", key("standing, sitting") + " and " + key("reclining") + " postures"),
                 ("What are the two types of charis?", key("bhaumi charis") + " (earthly — feet stay on the ground) and " + key("akashi charis") + " (aerial — feet leave the ground); a combination of charis makes a mandala"),
                 ("What is a karana, and how many are there?", "the " + key("coordinated movement of the hands and feet") + "; the Natyashastra describes " + key("108") + " karanas"))),
        tip("Gati and the Nataraja:", "gati is a walk suited to a character (deer, monkey, tiger, bird steps); the dancing Shiva (Nataraja) captures the Bhujangatrasita karana, no. 24.")))
    s.append(card(4, "Move from head to toe", "108 to 120",
        own("The breathing exercises, posing everyday actions as sthanas, striking character poses, creating human-and-animal movement scenes, and building a sequence of a posture, a chari or gati and hastas are all your own movement practice.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "The eight major dance forms", "122",
        answers((("Name the eight major (classical) dance forms of India.", key("Bharatanatyam, Kathak, Kathakali, Kuchipudi, Manipuri, Mohiniyattam, Odissi") + " and " + key("Sattriya")),
                 ("What does the word Kathak mean, and where is it from?", "it means " + key("storytelling") + "; it is from " + key("northern India") + " (Uttar Pradesh and Rajasthan), known for swift spins and rhythmic footwork"),
                 ("What is the tribhanga pose of Odissi?", "a pose where the body " + key("bends in three places") + " — the head, torso and hip"))),
        tip("A diamond stance:", "Bharatanatyam's half-sitting stance is called aramandi (ayatamandala), shaped like a diamond; Odissi's square half-sitting pose is the chauka.")))
    s.append(card(2, "Match the dance form to its home state", "122 to 127",
        match([("\U0001F483", "Bharatanatyam"), ("\U0001F3AD", "Kathakali"), ("\U0001FA98", "Manipuri"), ("\U0001F54C", "Sattriya")],
              [("", "Tamil Nadu"), ("", "Kerala"), ("", "Manipur"), ("", "Assam")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("Born in temples and monasteries:", "Kuchipudi comes from a village in Andhra Pradesh and Telangana, Odissi from Odisha, and Sattriya grew in the sattras (monasteries) of Assam.")))
    s.append(card(3, "Special features of the forms", "124, 125, 126",
        answers((("In Kathakali make-up, what do green and red faces mean?", key("green") + " is for heroes and " + key("red") + " for villains; every part of the face conveys emotion"),
                 ("What is pung cholom?", "a special " + key("Manipuri") + " dance in which the dancer " + key("plays a drum while dancing")),
                 ("What are the mati-akhora of Sattriya?", "the " + key("sixty-four basic exercises") + " that a Sattriya dancer trains in; its two postures are purusha (male) and prakriti (female)"))),
        tip("Folk dances too:", "the Ao tribe of Nagaland dances at the Moatsu Mong festival, and Chhattisgarh has the panthi, gaud maria, karma and gedi (bamboo-stilt) dances.")))
    s.append(card(4, "Compare and learn the dances", "129, 132",
        own("Making a comparative Dance Matrix chart of the eight forms, and learning about dance personalities and a dancer from your own region are your own research and project work.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Speaking with the hands (hastas)", "134, 135",
        answers((("What are asamyuta and samyuta hastas?", key("asamyuta hastas") + " are single-hand gestures and " + key("samyuta hastas") + " are gestures of both hands"),
                 ("How many hastas does the Abhinaya Darpanam describe?", "the Asamyuta Hasta shloka names " + key("28") + " single-hand gestures (with 4 more added), and the Samyuta Hasta shloka names " + key("23") + " combined gestures"),
                 ("Who composed the Abhinaya Darpanam?", key("Nandikeshvara")))),
        tip("A silent language:", "before any language, people communicated with gestures; hastas let a dancer tell a story and even make a sign language, with no words.")))
    s.append(card(2, "The nine bhavas and their rasas", "140, 141",
        answers((("What is a bhava and what is a rasa?", "a " + key("bhava") + " is the first, instant feeling you get; the " + key("rasa") + " is the emotion that is experienced as a result"),
                 ("Match the eight bhavas to their rasas.", key("rati") + "-shringara (love), " + key("hasa") + "-hasya (laughter), " + key("shoka") + "-karuna (sorrow), " + key("krodha") + "-raudra (anger), " + key("utsaha") + "-veera (courage), " + key("bhaya") + "-bhayanaka (fear), " + key("jugupsa") + "-bibhatsa (disgust), " + key("vismaya") + "-adbhuta (wonder)"),
                 ("Which ninth bhava and rasa complete the set?", key("nirveda") + " bhava leading to " + key("shanta") + " rasa (peace) — felt sitting calmly in the chin mudra"))),
        tip("Breath carries emotion:", "fear makes the breath rapid and shallow, causing trembling and loss of facial colour — it is breath that helps express emotions clearly.")))
    s.append(card(3, "Dance for well-being", "141, 142",
        answers((("How does dance heal the body?", "head and neck movements help relieve " + key("spondylitis") + ", and eye movements help " + key("increase eye power") + " — dancers practise these daily"),
                 ("What is dance movement therapy?", "healing through dance; " + key("psychologists and physiotherapists") + " use movement as a form of therapy for emotional well-being"),
                 ("What is empathy in watching a dance?", "when you watch and " + key("relate to an emotion") + " being shown, you experience empathy — releasing feelings gives emotional healing"))),
        tip("Joy to show:", "kolatam (Tamil Nadu) and dandiya (Gujarat) express joy with a smiling face; Kathakali scenes like Poothana Moksham please people of varied tastes.")))
    s.append(card(4, "Speak and heal through dance", "136 to 142",
        own("Reciting the hasta shlokas with the gestures, making a sign-language chart, expressing the eight emotions with your body and breath, and choreographing a dance from the heart are all your own movement and expression practice — there is no single correct answer.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Martial arts in dance", "144, 145",
        answers((("Which martial art of Kerala is used in dance?", key("Kalaripayattu") + " — one of the oldest martial arts, linked to the Sangam period (600-300 BCE) and based on the " + key("marma") + " knowledge of Ayurveda"),
                 ("What is Thang-Ta?", "a martial art of " + key("Manipur") + " meaning the 'Art of Sword and Spear', practised by the " + key("Meitei") + " people with rhythmic breath control"),
                 ("Which dance already grew with a martial art?", key("Chhau") + ", which developed with the " + key("phari khanda") + " martial tradition"))),
        tip("Blending forms:", "the dancer Chandralekha was a pioneer in amalgamating kalaripayattu and yoga with bharatanatyam in her choreographies.")))
    s.append(card(2, "Pioneers of creative choreography", "146, 147",
        match([("\U0001F483", "Chandralekha"), ("\U0001F31F", "Narendra Sharma"), ("\U0001F4AB", "Kumudini Lakhia"), ("\U0001F4D6", "A. Parvatikumar")],
              [("", "Dance + yoga + kalaripayattu"),
               ("", "Uday Shankar's student; free dance"),
               ("", "Group choreography in Kathak"),
               ("", "Choreographed Abhinaya Darpanam")],
              [(0, 0), (1, 1), (2, 2), (3, 3)]),
        tip("One shared honour:", "each of these artists was honoured with the Sangeet Natak Akademi Award for creative choreography.")))
    s.append(card(3, "Inclusivity and inspiring change", "149, 150",
        answers((("What record was set on Republic Day 2025?", "on 26 January 2025 (India's 76th Republic Day), over " + key("5,000 folk and tribal artists") + " performed on the Kartavya Path — a " + key("Guinness World Record") + " for the largest such ensemble"),
                 ("What does inclusivity in dance mean?", "making dance accessible to " + key("all, including the differently-abled") + ", and open to all genders — most folk traditions have men and women dancing together"),
                 ("What is Keibul Lamjao?", "a 1985 " + key("Manipuri") + " choreography by JNMDA, based on M. K. Binodini Devi's script, about conserving the " + key("Sangai deer")))),
        tip("Dance that empowers:", "from the freedom movement to climate change, dance has conveyed complex topics and sparked thought-provoking conversations.")))
    s.append(card(4, "Create and include through dance", "148, 150",
        own("Practising a martial-arts movement, choreographing a dance on a socially relevant issue, finding ways to make dance enjoyable for the differently-abled, and researching a transgender artist are all your own creative and research work.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "The birth of dance (Abhinaya Darpanam)", "152, 153, 154",
        answers((("Who created the Natya Veda, and what is it called?", key("Brahma Deva") + " created it from all four Vedas; it is called the " + key("fifth Veda")),
                 ("Who received it and mastered nrtta, nritya and natya?", "the sage " + key("Bharata Muni")),
                 ("What are tandava and lasya?", key("tandava") + " is the vigorous dance of Shiva (taught through his gana Tandu); " + key("lasya") + " is the graceful dance of Devi Parvati, taught to Usha and then the gopis of Dwarka"))),
        tip("Stories for dance:", "legends from the Puranas, Jataka Tales and Panchatantra are a rich source of stories for Indian dance, with a deep moral message.")))
    s.append(card(2, "Planning a dance production", "155, 156, 157",
        answers((("What are the three phases of a dance production?", key("Planning and Pre-Production") + ", " + key("Choreography and Rehearsals") + ", and the " + key("Performance")),
                 ("Name some roles in a production.", key("choreographer") + ", performers, director/coordinator, " + key("script writer") + ", music director, set and prop designer, lighting/tech crew, costume and make-up designer and " + key("marketing team")),
                 ("Which other subjects help the production?", key("Theatre") + " (script and acting), " + key("Visual Arts") + " (set, costume, props), " + key("Music") + " (songs), and Maths and Computing (budgets, timing, lighting cues)"))),
        tip("Plan first, always:", "like a construction site, you dig a deep foundation first — planning and pre-production are crucial before any creation begins.")))
    s.append(card(3, "Stage your own story", "155 to 158",
        own("Choosing a myth, legend or historical tale and giving it a present-day twist, breaking it into scenes, choreographing with sthanas, charis and hastas, rehearsing and performing it are all your own creative production work.")))
    return s


# ================================================================= VISUAL ARTS

# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "The elements of visual art", "165, 166",
        answers((("What are the elements of visual art and design?", key("point, line, shape and form, colour, value (tone), texture") + " and " + key("space") + " — like the ingredients of a recipe"),
                 ("What is the difference between a shape and a form?", "a " + key("shape") + " is a flat, two-dimensional area enclosed by a line; a " + key("form") + " is a three-dimensional shape that has depth"),
                 ("What are value, tint and shade?", key("value") + " is the lightness or darkness of a colour; adding white makes a " + key("tint") + " and adding black makes a " + key("shade")))),
        tip("A famous form:", "the Lion Capital of the Mauryan period (circa 250 BCE) is used in the book as an example of three-dimensional form.")))
    s.append(card(2, "Shadanga — the six limbs of art", "171, 172",
        answers((("Where is Shadanga codified, and what is it?", "in the ancient " + key("Vishnudharmottara Purana") + "; it is the " + key("six limbs (angas)") + " of art — how to combine the visual elements in a tasteful way"),
                 ("Name the six limbs of art.", key("Roopabheda") + " (difference of forms), " + key("Pramana") + " (measurement and structure), " + key("Bhava") + " (expression), " + key("Lavanya Yojanam") + " (aesthetic grace), " + key("Sadrishyam") + " (resemblance) and " + key("Varnikabhanga") + " (use of tools and colours)"))),
        tip("A tasteful recipe:", "just as food tastes good when the ingredients are in the right proportion, Shadanga guides how to combine the elements beautifully.")))
    s.append(card(3, "The principles of visual design", "173",
        answers((("Name the principles of art and design.", key("unity and harmony") + ", " + key("balance") + ", " + key("rhythm and movement") + ", " + key("emphasis") + ", " + key("proportion") + " and " + key("hierarchy")),
                 ("What is balance?", "visual stability — created " + key("symmetrically") + " (a similar large image) or " + key("asymmetrically") + " (many small images)"),
                 ("What are rhythm/movement and hierarchy?", key("rhythm and movement") + " guide the eye through pattern and repetition; " + key("hierarchy") + " is the order of importance in a visual"))),
        tip("Modern inspirations:", "the chapter studies three modern Indian artists inspired by tradition — Jamini Roy, Meera Mukherjee and S. H. Raza.")))
    s.append(card(4, "Observe and design", "170, 174, 175",
        own("Keeping a week-long journal of the visual elements around you, and creating a simple symbol or motif that represents you using the principles of balance, pattern, proportion, emphasis and harmony, are all your own observation and design work.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "What is still life?", "177",
        answers((("What is a still life?", "an artwork in which " + key("still (non-moving) objects") + " are the main subject, painted to look " + key("three-dimensional") + ", as if life were added to them"),
                 ("When did objects become the main subject?", "around the " + key("16th century") + "; before that, objects (like the Dharma Chakra, weapons and instruments) only carried " + key("symbolic meaning")),
                 ("Where else are still life compositions used?", "as " + key("photographs and sculptures") + ", and in " + key("product advertisements") + " for magazines, hoardings and television"))),
        tip("Life in stillness:", "the skill of a still life is to make unmoving objects appear three-dimensional and full of life on a flat surface.")))
    s.append(card(2, "Arranging and drawing a still life", "178, 182, 183",
        answers((("How do you choose objects for a still life?", "pick " + key("three to four") + " everyday objects of varying materials, colours, textures and sizes, with a " + key("plain, single-coloured backdrop")),
                 ("How is light used in a still life?", "place the objects so that light falls from " + key("one side") + ", creating tonalities and shadows"),
                 ("How do you shade with colour, and measure?", "use " + key("cross-hatching and stippling") + " (dots); measure proportion with your " + key("pencil") + " — the ratio of the smallest to the tallest object"))),
        tip("Look up often:", "keep lifting your head every few seconds to observe the still life — this improves your observation and the resemblance in your drawing.")))
    s.append(card(3, "Artists known for still life", "184",
        answers((("Who was Paul Cezanne?", "a " + key("19th-century French") + " artist known for new painting techniques; he painted 'Still life with Apples and a Pot of Primroses' (1890)"),
                 ("Who was K. H. Ara?", key("Krishna Howlaji Ara") + ", a 20th-century Indian artist of the " + key("Progressive Artists Group") + ", Mumbai, known for his still life paintings"))),
        tip("No boundaries:", "art has no boundaries — artists take inspiration from their own culture and from other cultures around the world.")))
    s.append(card(4, "Make your own still life", "178 to 183",
        own("Choosing and arranging your objects with a backdrop and light, drawing the contour in correct proportion, and colouring it with your own shading techniques are all your own still life artwork.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Perspective", "186, 187",
        answers((("What is perspective?", "the technique of showing " + key("three-dimensional space on a two-dimensional surface") + ", creating an illusion of distance and depth — closer things look bigger and more detailed"),
                 ("What happens to parallel lines in perspective?", "they appear to " + key("converge at a vanishing point") + " on the horizon line, which is at the viewer's " + key("eye level") + " (as on a road or railway track)"),
                 ("What three things matter when drawing in perspective?", "the " + key("horizon line") + " at eye level, the " + key("vanishing point") + ", and the " + key("angle of the lines") + " that converge at it"))),
        tip("Perspective on a note:", "the Rani ki Vav stepwell of Patan, Gujarat — printed on the 100-rupee note — shows storeys whose lines converge at a vanishing point.")))
    s.append(card(2, "Proportions of the human body", "191, 192",
        answers((("What is anatomy, and how is it measured?", key("anatomy") + " is the structure of the body; the parts are measured as " + key("ratios of the head") + " (1:1, 1:2, 1:3) — the basic standing figure is about " + key("8 heads") + " tall"),
                 ("What is the Talamana Paddhati?", "the Indian system of body proportion from the " + key("Shilpa Shastra") + "; one " + key("tala") + " equals the length of an adult hand from the wrist to the tip of the middle finger"),
                 ("Is there one 'correct' proportion for everyone?", "no — every person has " + key("small variations") + "; there are no stereotypical proportions that all must fit"))),
        tip("Maths in art:", "use your pencil to measure the size of the head, then count how many times it repeats along the body to find the ratio.")))
    s.append(card(3, "Draw people in places", "189 to 196",
        own("Making a viewing grid to observe lines, drawing your friends in standing and other postures using head proportions, and creating a composition with people in a setting using perspective are all your own drawing work.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "Art from everyday materials", "198, 199",
        answers((("Which everyday materials do these art practices use?", key("thread, paper") + " and " + key("cloth")),
                 ("Name some techniques used across India.", key("twisting, knotting, crocheting, knitting") + " and " + key("weaving") + " — used to make baskets, handloom fabric, fans and charpoys"),
                 ("What are the Living Root Bridges of Meghalaya?", "bridges made by training the strong secondary roots of the " + key("Indian rubber tree") + " across streams; they grow " + key("stronger over time")))),
        tip("Everyday and for everyone:", "these are objects created for daily use by the people, for the people — art is a part of our everyday life.")))
    s.append(card(2, "Patchwork and papier-mache", "202, 204",
        answers((("What is patchwork?", "joining and sewing " + key("small pieces of fabric") + " into one large piece — made into blankets, cushion covers and dhurries, like symbols of shared memories"),
                 ("What is papier-mache?", "a technique where soft paper (newspaper, tissue) mixed with " + key("water and glue") + " is moulded into a " + key("three-dimensional form") + ", then painted"),
                 ("Give an example of a papier-mache craft.", "the " + key("Kashmiri") + " papier-mache box with the " + key("Chinar tree") + " motif"))),
        tip("Society as a quilt:", "imagine society as a patchwork quilt — each person plays an equally important role in creating the overall picture.")))
    s.append(card(3, "Craft with thread, cloth and paper", "200 to 205",
        own("Learning the basic knots to make a friendship band or rakhi, sewing a patchwork quilt from old fabric, and moulding and painting a papier-mache object are all your own craft work.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "What is an awareness campaign?", "207, 210",
        answers((("What is an awareness campaign?", "it " + key("communicates a message") + " and brings focus to an issue (health, hygiene, environment, justice) — the arts are often used in it"),
                 ("What formats carry a campaign's message?", key("posters, fliers, banners, hoardings, handouts") + " and " + key("brochures") + " — crafted with words and visuals to grab attention"),
                 ("What should a campaign title be like?", "catchy and short — " + key("not more than 5 to 7 words") + " — and reflect the message clearly"))),
        tip("The steps:", "creating a campaign means collecting material, researching, choosing a format, writing your main message and making the visuals.")))
    s.append(card(2, "Making a brochure, and The Inner Eye", "209, 210",
        answers((("How do you make a simple brochure?", "fold an A4 sheet into " + key("three equal parts") + " (six sides) and assign them to the " + key("Cover Page, Introduction, Process/Timeline, Gallery") + " and " + key("Sources")),
                 ("What is 'The Inner Eye'?", "a documentary film by " + key("Satyajit Ray") + " about the visually impaired artist " + key("Benode Behari Mukherjee") + ", who made murals, paintings and collages"))),
        tip("Try new techniques:", "experiment with techniques like collage and printmaking, taking inspiration from the material used by the artist you chose.")))
    s.append(card(3, "Campaign for the arts", "208 to 211",
        own("Choosing an artist or art practice as your subject, collecting information and visuals about it, writing a catchy title and main message, and designing your own poster, flyer or brochure are all your own research and design work.")))
    return s


CHAPTERS = [
    dict(number=1, file='01 - Bringing Words Alive — Play Reading.pdf',
         title='Bringing Words Alive — Play Reading', unit="Kriti III &middot; Theatre", build=ch1),
    dict(number=2, file='02 - One Stage, Many Scripts.pdf',
         title='One Stage, Many Scripts', unit="Kriti III &middot; Theatre", build=ch2),
    dict(number=3, file='03 - From Page to Stage.pdf',
         title='From Page to Stage', unit="Kriti III &middot; Theatre", build=ch3),
    dict(number=4, file='04 - Applause and Advice.pdf',
         title='Applause and Advice', unit="Kriti III &middot; Theatre", build=ch4),
    dict(number=5, file='05 - Discovering the Elements of Music.pdf',
         title='Discovering the Elements of Music', unit="Kriti III &middot; Music", build=ch5),
    dict(number=6, file='06 - Musical Instruments.pdf',
         title='Musical Instruments', unit="Kriti III &middot; Music", build=ch6),
    dict(number=7, file='07 - Indian Classical Music.pdf',
         title='Indian Classical Music', unit="Kriti III &middot; Music", build=ch7),
    dict(number=8, file='08 - Inspiration and Imagination.pdf',
         title='Inspiration and Imagination', unit="Kriti III &middot; Music", build=ch8),
    dict(number=9, file='09 - My World of Music.pdf',
         title='My World of Music', unit="Kriti III &middot; Music", build=ch9),
    dict(number=10, file='10 - Inner Dynamics of Dance.pdf',
         title='Inner Dynamics of Dance', unit="Kriti III &middot; Dance", build=ch10),
    dict(number=11, file='11 - Pan Indian Dance Forms.pdf',
         title='Pan Indian Dance Forms', unit="Kriti III &middot; Dance", build=ch11),
    dict(number=12, file='12 - Dance for Well-being.pdf',
         title='Dance for Well-being', unit="Kriti III &middot; Dance", build=ch12),
    dict(number=13, file='13 - Innovation, Inclusivity and Inspiring Change.pdf',
         title='Innovation, Inclusivity and Inspiring Change', unit="Kriti III &middot; Dance", build=ch13),
    dict(number=14, file='14 - A Presentation of Dance and Choreography.pdf',
         title='A Presentation of Dance and Choreography', unit="Kriti III &middot; Dance", build=ch14),
    dict(number=15, file='15 - Elements and Principles of Visual Art and Design.pdf',
         title='Elements and Principles of Visual Art and Design', unit="Kriti III &middot; Visual Arts", build=ch15),
    dict(number=16, file='16 - Still Life in Colour.pdf',
         title='Still Life in Colour', unit="Kriti III &middot; Visual Arts", build=ch16),
    dict(number=17, file='17 - People in Places.pdf',
         title='People in Places', unit="Kriti III &middot; Visual Arts", build=ch17),
    dict(number=18, file='18 - Arts of the People, With the People, For the People.pdf',
         title='Arts of the People, With the People, For the People', unit="Kriti III &middot; Visual Arts", build=ch18),
    dict(number=19, file='19 - Campaign for Art Awareness.pdf',
         title='Campaign for Art Awareness', unit="Kriti III &middot; Visual Arts", build=ch19),
]

SOLUTIONS = CHAPTERS
