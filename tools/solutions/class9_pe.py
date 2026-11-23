"""Class 9 Physical Education and Well Being — "Khel Praveen" (English): solution cards.

Khel Praveen is the NEW NEP (NCF-SE 2023) Class 9 textbook. It is largely a
READING-and-ACTIVITY book: it explains physical education, the body, first aid,
the Olympic and Paralympic movements, inclusivity, indigenous and combat sports,
and yoga, and then asks the student to discuss, reflect, survey, design routines
and practise. Where the book states facts, the cards give those facts in the
student's own words; every "discuss", "design", survey, poster, diary or practice
task is marked as an own-answer. No poem, shloka, mantra or quoted passage is
reproduced verbatim.

SOURCE OF TRUTH
---------------
All 23 chapters are written from the REAL official NCERT Class 9 Khel Praveen
chapter PDFs (NCERT code iehp1; chapter files served from the StudySphere books
release). Each PDF was downloaded, validated as %PDF with the exact page count
recorded in book.json (ch1=8 ... ch22=24, ch23=26 pages), and the pages were read
to verify every fact below.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Physical Education and Well-being (iehp1 ch1, real pages)
def ch1():
    s = []
    s.append(card(1, "What physical education means", "3",
        answers((("What is the NCF-SE 2023 name of this subject?",
                  key("Physical Education and Well-being")),
                 ("Is physical education only a games or exercise period?",
                  "no — it is a process of " + key("learning through the body") + ", training body and mind together"),
                 ("Which policy makes it a compulsory core subject?",
                  "the " + key("NEP 2020")))),
        tip("Body and mind together:", "every sprint builds speed, every yoga posture builds balance, and every game teaches teamwork and discipline.")))
    s.append(card(2, "Physical literacy", "6",
        answers((("What is physical literacy?",
                  "the " + key("ability, confidence and motivation") + " to take part in physical activities throughout life"),
                 ("How is it like reading and writing?",
                  "just as those build language literacy, moving confidently builds " + key("physical literacy")),
                 ("Name two benefits of physical literacy.",
                  "it improves health and fitness and " + key("builds confidence") + ", and reduces anxiety while improving focus"))),
        tip("A skill for life:", "physical literacy keeps a person active, confident and healthy for a lifetime, not just at school.")))
    s.append(card(3, "The three movement skills", "8",
        answers((("What are locomotor skills?",
                  "moving the body from place to place — " + key("walking, running, jumping, chasing and dodging")),
                 ("What are non-locomotor skills?",
                  "movement without travelling — " + key("bending, stretching, twisting, turning and balancing") + " (yoga uses these)"),
                 ("What are manipulative skills?",
                  "controlling objects with hands or feet — " + key("throwing, catching, kicking, striking and dribbling")))),
        tip("Building blocks:", "these three movement skills are the building blocks of every game and sport.")))
    s.append(card(4, "The Chapter 1 discuss-and-explore tasks", "9",
        own("The exercises are discussion and self-reflection: talk about how traditional games helped you meet the objectives of "
            "physical education, circle the words you think suit physical literacy and discuss them with peers, and decide which "
            "component a footballer who avoids new sports needs. The 'Let us explore' and library tasks are also yours — write "
            "your own experiences and perform two activities you find. These answers are your own.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# History and Culture of Physical Education in India (iehp1 ch2, real pages)
def ch2():
    s = []
    s.append(card(1, "Ancient roots", "11",
        answers((("Where is evidence of ancient Indian physical culture found?",
                  "in the " + key("Vedas, epics, Ayurveda") + " and archaeological findings"),
                 ("What did the Rigveda and Yajurveda describe?",
                  "the Rigveda describes " + key("chariot races and wrestling") + "; the Yajurveda highlights " + key("archery") + " (Dhanurveda)"),
                 ("What did the Charaka-samhita and Sushruta-samhita teach about exercise?",
                  "Charaka explained the benefits of exercise (vyayama) and balance of activity and rest; Sushruta advised "
                  + key("moderate exercise") + ", only up to half one's capacity"))),
        tip("Holistic from the start:", "ancient Indian education trained the body and mind together through games, martial arts and yoga.")))
    s.append(card(2, "Medieval physical culture", "17",
        answers((("What does the Malla-purana (13th century) describe?",
                  key("sixteen kinds of wrestling exercises") + " for strength and stamina"),
                 ("Which text first mentions Mallakhamb, and who wrote it?",
                  "the " + key("Manasollasa") + " (12th century), written by King Someshvara III"),
                 ("Where was wrestling (malla-yuddha) practised?",
                  "in " + key("akhadas") + " — wrestling schools — with dands (push-ups) and baithaks (squats)"),
                 ("Which martial art developed in South India?",
                  key("Kalaripayattu") + ", in spaces called kalari"))),
        tip("Wrestling and more:", "medieval India valued wrestling, Mallakhamb and martial arts as both sport and character-building.")))
    s.append(card(3, "Modern milestones in India", "20",
        answers((("Which 1854 and 1944 reports shaped Indian schooling?",
                  "Wood's Despatch (1854) focused on literary subjects; the " + key("Sargent Report (1944)") + " made PE compulsory in all schools"),
                 ("What was founded in 1920 in Madras?",
                  "the " + key("YMCA College of Physical Education") + " — India's first professional PE institute (Harry Crowe Buck)"),
                 ("What did the Kothari Commission (1964) decide?",
                  "that PE should be an " + key("essential part of general education"))),),
        tip("A long journey:", "from the HVPM (1914) to the NEP 2020 and NCF-SE 2023, PE became part of every student's education.")))
    s.append(card(4, "Global origins", "18",
        answers((("When did the term 'physical education' first appear in English?",
                  "in " + key("1748") + ", in a translation of a French book"),
                 ("Who is called the 'grandfather of Gymnastics'?",
                  key("J. C. F. GutsMuths") + ", who wrote Gymnastics for Youth (1793)"),
                 ("Where did badminton's modern form begin in India?",
                  "in " + key("Pune (Poona)") + " in the 1860s, when British officers added a net and rules"))),
        tip("East and West:", "India followed its own traditions while modern PE took shape in 18th-19th century Europe.")))
    s.append(card(5, "The Chapter 2 discuss tasks", "20",
        own("The exercises are discussion and project work: choose the words the Charaka-samhita promotes and discuss them, "
            "mark regions on a map of India and name the games played there, and make a list of shlokas from the epics and "
            "Samhitas that mention physical activity. These are your own answers — do them with your book, a map and your peers.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Careers in Physical Education (iehp1 ch3, real pages)
def ch3():
    s = []
    s.append(card(1, "Careers are a team effort", "21",
        answers((("Is physical education only about playing?",
                  "no — it opens careers in " + key("teaching, coaching, science, fitness, media and management")),
                 ("Name two teaching-and-coaching roles.",
                  "the " + key("PE teacher") + " and the " + key("sports coach")))),
        tip("Many paths:", "a sports event needs a whole team — teacher, coach, doctor, announcer and more.")))
    s.append(card(2, "Sports science and therapy careers", "22",
        answers((("What does a physiotherapist do?",
                  "helps with " + key("injury treatment and recovery")),
                 ("What does a sports nutritionist do?",
                  "plans the " + key("diet") + " for performance and recovery"),
                 ("What does a sports psychologist do?",
                  "improves an athlete's " + key("mental strength and focus")),
                 ("What does a sports biomechanist study?",
                  key("movement and technique")))),
        tip("Science behind sport:", "these experts use biology, nutrition and psychology to help athletes do their best safely.")))
    s.append(card(3, "Media, management and emerging careers", "23",
        answers((("Name two sports management or media roles.",
                  "the " + key("sports event manager") + " and the " + key("sports journalist / commentator")),
                 ("Name two newer, emerging sports careers.",
                  "the " + key("esports coach") + " and the " + key("para-sports trainer") + " (also adventure sports guide, sports technologist)"))),
        tip("New doors:", "technology and inclusion are creating fresh careers, like the sports data analyst and sports technologist.")))
    s.append(card(4, "The Chapter 3 discuss tasks", "23",
        own("The exercises ask you to name four professions that help society and describe their roles, discuss career options "
            "with peers and teachers, and say which sports professional you admire most and why. These are your own answers — "
            "choose a role in your own school team based on your interest.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Fitness and its Components (iehp1 ch4, real pages)
def ch4():
    s = []
    s.append(card(1, "What fitness is", "24",
        answers((("What is fitness?",
                  "the ability of the body to " + key("work efficiently, stay healthy and do daily tasks without tiring")),
                 ("What are the two main types of fitness?",
                  key("health-related fitness") + " and " + key("skill-related fitness")))),
        tip("Fit in different ways:", "being fit is not only speed or strength — it also includes balance, flexibility and endurance.")))
    s.append(card(2, "Health-related fitness components", "25",
        answers((("What is cardiovascular endurance?",
                  "the ability of the " + key("heart and lungs") + " to supply oxygen during long activity"),
                 ("What is the difference between muscular strength and muscular endurance?",
                  key("strength") + " overcomes resistance once; " + key("endurance") + " lets muscles work for a long time without tiring"),
                 ("Name the other two health-related components.",
                  key("flexibility") + " (full range of joint motion) and " + key("body composition") + " (proportion of fat, muscle and bone)"))),
        tip("For everyone:", "health-related fitness keeps every student healthy, whether or not they play sports.")))
    s.append(card(3, "Skill-related fitness components", "26",
        answers((("What is the difference between speed and agility?",
                  key("speed") + " is moving quickly from point to point; " + key("agility") + " is changing direction quickly while keeping balance"),
                 ("What do balance and coordination do?",
                  key("balance") + " holds body position; " + key("coordination") + " uses body parts smoothly together, like hand-eye coordination"),
                 ("What is power, and what is reaction time?",
                  key("power") + " is strength combined with speed (explosive movement); " + key("reaction time") + " is how fast you respond to a signal"))),
        tip("For games and life:", "these skills help in sport and in daily life — dodging in Kho-Kho, or stopping quickly on a bicycle.")))
    s.append(card(4, "The Chapter 4 tasks", "27",
        own("The exercises ask you to underline the health-related and circle the skill-related words, build a 15-minute routine "
            "of strength, flexibility and endurance exercises, and calculate your own Body Mass Index (BMI) and WHO category. "
            "Your routine, your BMI and the profession-fitness discussion are your own answers — work them out with your teacher.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Understanding Our Body (iehp1 ch5, real pages)
def ch5():
    s = []
    s.append(card(1, "Anatomy and physiology", "31",
        answers((("What is anatomy?",
                  "the study of the " + key("structure") + " of the body — the 'what' and 'where'"),
                 ("What is physiology?",
                  "the study of how the body's organs and systems " + key("function") + " — the 'how' and 'why'"),
                 ("Who is remembered as the 'Father of Surgery'?",
                  "Maharshi " + key("Sushruta")))),
        tip("What and how:", "anatomy tells us what body parts are; physiology tells us how they work to keep us alive.")))
    s.append(card(2, "Bones, joints and connective tissue", "32",
        answers((("Name the five types of bones with an example each.",
                  key("long") + " (femur), " + key("short") + " (carpals), " + key("flat") + " (scapula), " + key("irregular") + " (vertebrae), " + key("sesamoid") + " (patella)"),
                 ("What do a tendon and a ligament join?",
                  "a " + key("tendon") + " joins muscle to bone (e.g. the Achilles tendon); a " + key("ligament") + " joins bone to bone"),
                 ("What are the three structural types of joints?",
                  key("fibrous") + " (immovable, skull), " + key("cartilaginous") + " (slightly movable, vertebrae) and " + key("synovial") + " (freely movable, knee)"),
                 ("Which synovial joint allows movement in all directions?",
                  "the " + key("ball-and-socket joint") + " (hip, shoulder); the hinge joint (knee, elbow) only bends and straightens"))),
        tip("A living framework:", "bone is a living tissue that repairs itself, and joints let the skeleton move.")))
    s.append(card(3, "Muscles", "37",
        answers((("What are the three types of muscle?",
                  key("skeletal") + " (voluntary, striated), " + key("smooth") + " (involuntary, in organs) and " + key("cardiac") + " (heart only)"),
                 ("How many bones and roughly how many muscles are in the body?",
                  key("206 bones") + " and about " + key("639 muscles")),
                 ("What is the difference between isometric and isotonic muscle action?",
                  "in " + key("isometric") + " action the muscle length does not change (holding a plank); in " + key("isotonic") + " it changes while overcoming resistance"))),
        tip("Pairs and groups:", "muscles work in pairs and groups — one shortens (concentric) while another lengthens (eccentric).")))
    s.append(card(4, "The Chapter 5 feel-and-identify tasks", "43",
        own("The activities ask you to feel your own muscles and joints — grip your thigh, do wrist rotations, heel raises and "
            "arm swings, touch your Achilles tendon, and identify the joints and muscles used while kicking or throwing a ball. "
            "List five mobility activities and observe your own body. These observations are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# Cardiorespiratory System (iehp1 ch6, real pages)
def ch6():
    s = []
    s.append(card(1, "Breathing and respiration", "45",
        answers((("What is the difference between breathing and respiration?",
                  key("breathing") + " is inhaling oxygen and exhaling carbon dioxide; " + key("respiration") + " is the chemical release of energy in the cells"),
                 ("Which muscle does most of the work in quiet breathing?",
                  "the " + key("diaphragm") + " — it contracts and moves down when we breathe in"),
                 ("Where is energy released, and in what form?",
                  "inside the cell's " + key("mitochondria") + ", as " + key("ATP") + ", using oxygen to break down glucose"))),
        tip("Why we pant:", "during hard exercise we breathe faster and deeper to take in more oxygen for the working muscles.")))
    s.append(card(2, "The heart and circulation", "47",
        answers((("How many chambers does the heart have?",
                  key("four") + " — two atria (entryways) and two ventricles (pumps)"),
                 ("What is double circulation?",
                  "blood passes through the heart " + key("twice") + " — pulmonary (to the lungs) and systemic (to the body)"),
                 ("Name the main kinds of blood vessel.",
                  key("arteries") + " (away from heart, high pressure), " + key("capillaries") + " (exchange) and " + key("veins") + " (back to heart)"),
                 ("What makes the 'lub-dub' heart sound?",
                  "the closing of the heart's " + key("valves") + " — 'lub' the mitral and tricuspid, 'dub' the aortic and pulmonary"))),
        tip("Two pumps in one:", "the right side sends blood to the lungs, the left side sends oxygen-rich blood to the body.")))
    s.append(card(3, "Blood pressure and the effects of exercise", "51",
        answers((("What are systolic and diastolic pressure?",
                  key("systolic") + " is the pressure when the heart contracts; " + key("diastolic") + " when it relaxes between beats"),
                 ("What is the immediate effect of exercise on the heart and lungs?",
                  "the heart " + key("beats faster") + " and breathing becomes faster and deeper"),
                 ("What are the long-term effects of regular exercise?",
                  "a " + key("larger, stronger heart") + ", greater lung capacity, and more capillaries for better circulation"))),
        tip("The body adapts:", "a trained athlete's resting heart rate can fall to 40-50 beats a minute because the heart becomes so efficient.")))
    s.append(card(4, "The Chapter 6 measure-and-compare tasks", "53",
        own("The activities ask you to measure your own breathing and pulse rate at rest and after jumping jacks and running, "
            "listen to your 'lub-dub' with a stethoscope, debate whether only vigorous activity is real exercise, and compare your "
            "heart rate while stair-climbing and cycling. These readings and reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Growth, Development, and Maturation (iehp1 ch7, real pages)
def ch7():
    s = []
    s.append(card(1, "Three different processes", "55",
        answers((("What is growth?",
                  key("quantitative") + " change — an increase in size, height, weight and length"),
                 ("What is development?",
                  key("qualitative") + " change — improvement in skills, function and behaviour, shaped by biology and experience"),
                 ("What is maturation?",
                  "the " + key("progression of the body towards adulthood") + " and full functional capacity"))),
        tip("Measure, improve, mature:", "growth you can measure, development you see in skills, and maturation sets the pace for both.")))
    s.append(card(2, "Age groups and growth plates", "58",
        answers((("How does the chapter describe children, youth and young athletes?",
                  key("children") + " are under 12, " + key("youth") + " are under 19, and " + key("young athletes") + " are youth who focus on sport"),
                 ("What are growth plates (physes)?",
                  "areas of " + key("cartilage") + " near the ends of long bones where new bone is added; they harden after puberty"),
                 ("Which method uses an X-ray of the hand to judge skeletal age?",
                  "the " + key("Tanner-Whitehouse 3 (TW3)") + " method, using the left hand and wrist"))),
        tip("Growing bones are tender:", "growth plates are weaker than tendons, so heavy vertical loading is limited before adolescence.")))
    s.append(card(3, "What affects growth", "56",
        answers((("Name four factors that influence growth and maturation.",
                  key("genetics") + ", " + key("nutrition") + ", " + key("hormones") + " and " + key("physical activity") + " (also health, environment and sleep)"),
                 ("Does better sports performance always come from training?",
                  "no — it can also come from a natural " + key("growth spurt") + " as the body grows and matures"))),
        tip("Everyone at their own pace:", "two students of the same age can differ in height because growth and maturation happen at different rates.")))
    s.append(card(4, "The Chapter 7 observe-and-explain tasks", "59",
        own("The exercises ask you to explain, with your own examples, how biological, motor and behavioural development help you, "
            "how heredity and environment shape growth, and why two students of the same age differ in height. Observe your own "
            "peer group for differences in growth, development and maturation. These answers are your own.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# First Aid (iehp1 ch8, real pages)
def ch8():
    s = []
    s.append(card(1, "Treating soft-tissue injuries", "61",
        answers((("What does R.I.C.E. stand for?",
                  key("Rest, Ice, Compression") + " and " + key("Elevation")),
                 ("What does the P in PRICE add?",
                  key("Protection") + " — protect the injured part before applying R.I.C.E."),
                 ("How long should ice be applied, and how?",
                  "for about " + key("10-15 minutes") + " every two hours, always " + key("wrapped in a cloth")))),
        tip("The first few hours:", "R.I.C.E. and PRICE reduce pain and swelling in the first hours after a sprain or bruise.")))
    s.append(card(2, "What first aid is", "64",
        answers((("What is first aid?",
                  "the " + key("immediate care") + " given to an injured or suddenly ill person before medical help arrives"),
                 ("What are the three aims (the 3 Ps) of first aid?",
                  key("Preserve Life, Prevent Worsening") + " and " + key("Promote Recovery")),
                 ("Which number do you dial for emergency help in India?",
                  key("112")))),
        tip("Anyone can help:", "the goal is not to fully treat, but to keep the person safe until professional care arrives.")))
    s.append(card(3, "Basic Life Support, CPR and nosebleeds", "68",
        answers((("What does the BLS action plan DRSABCD stand for?",
                  key("Danger, Response, Send for help, Airway, Breathing, CPR") + " and " + key("Defibrillator")),
                 ("What is the compression-to-breath ratio in CPR?",
                  key("30 chest compressions to 2 breaths")),
                 ("How should you stop a nosebleed?",
                  "pinch the soft part of the nose, " + key("sit and lean slightly forward") + ", and rest for about ten minutes"))),
        tip("Stay calm:", "in an emergency, staying calm, calling for help and starting CPR without delay can save a life.")))
    s.append(card(4, "The Chapter 8 practise-and-decide tasks", "71",
        own("The exercises ask you to act out injury scenarios and apply PRICE, practise CPR on a mannequin, decide the first-aid "
            "steps for a twisted ankle or an unconscious but breathing player, and list what a first-aid kit should contain. These "
            "role-plays and decisions are your own answers — practise them with your teacher.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# Olympic Values (iehp1 ch9, real pages)
def ch9():
    s = []
    s.append(card(1, "What Olympism is", "76",
        answers((("What is Olympism?",
                  "a " + key("philosophy of life") + " that balances the body, mind and willpower"),
                 ("What does Olympism bring together?",
                  key("sport, culture and education") + " to make the world more peaceful and united"),
                 ("What do the five Olympic rings symbolise?",
                  "the " + key("five continents") + " and the coming together of athletes from around the world"))),
        tip("More than medals:", "Olympism teaches joy of effort, fair play and respect — a way to live every day.")))
    s.append(card(2, "The core Olympic values", "78",
        answers((("What are the three core Olympic values?",
                  key("Excellence, Friendship") + " and " + key("Respect")),
                 ("What does excellence mean?",
                  "giving your " + key("best effort") + " and always improving, not just winning"),
                 ("Which Indian athlete is given as an example of excellence?",
                  key("Neeraj Chopra") + ", India's first Olympic gold medallist in athletics"))),
        tip("Values for life:", "these values apply beyond sport — a student shows excellence with honest, full effort.")))
    s.append(card(3, "Educational values and the motto", "80",
        answers((("What are the Olympic educational values?",
                  key("joy of effort, fair play") + " and the balance of body, mind and willpower"),
                 ("What is fair play?",
                  "playing " + key("honestly") + ", following the rules and respecting teammates, opponents and officials"),
                 ("What is the current Olympic motto?",
                  key("Faster, Higher, Stronger - Together") + " (Citius, Altius, Fortius - Communiter)"))),
        tip("Effort over winning:", "the joy of effort means finding happiness in giving your best, whether you win or lose.")))
    s.append(card(4, "The Chapter 9 reflect-and-share tasks", "81",
        own("The exercises and activities ask you to recall times rival countries united through sport, share your favourite "
            "sportstar's act of excellence, friendship or respect, think of a moment you felt one of these values, and build an "
            "Olympic Values Tree with your own leaves. These reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 10 --
# The Ancient Olympic Games (iehp1 ch10, real pages)
def ch10():
    s = []
    s.append(card(1, "Where and why they began", "82",
        answers((("Where and when were the first recorded ancient Games held?",
                  "at " + key("Olympia") + " in Greece, in " + key("776 BCE")),
                 ("Whom did the Games honour?",
                  key("Zeus") + ", the chief Greek god, through physical excellence and fair competition"),
                 ("What does the Greek word arete mean?",
                  key("excellence of character")))),
        tip("A sacred festival:", "the ancient Games were both a religious festival and a celebration of human strength and skill.")))
    s.append(card(2, "How they were organised", "83",
        answers((("Who were the Hellanodikai?",
                  "the " + key("judges of the Games") + ", from Elis, who trained for ten months to keep the events fair"),
                 ("Who was allowed to compete, and how often were the Games held?",
                  "only " + key("free-born Greek men") + "; the Games were held every " + key("four years") + " for five days"),
                 ("What was the first recorded event?",
                  "the " + key("stadion race") + ", a sprint of about 192 metres"),
                 ("Name two other ancient events.",
                  "the " + key("pentathlon") + " and " + key("pankration") + " (also wrestling, boxing and chariot racing)"))),
        tip("An oath of fairness:", "every athlete swore before the statue of Zeus to play fairly and respect the rules.")))
    s.append(card(3, "Rewards, decline and revival", "85",
        answers((("What was the kotinos, and what did it symbolise?",
                  "a " + key("wild-olive wreath") + " given to the winner; it symbolised purity, hard work and peace"),
                 ("What was the Olympic Truce?",
                  "a pause in all " + key("wars") + " so athletes and visitors could travel safely to Olympia"),
                 ("When were the ancient Games banned, and who revived them?",
                  "banned in " + key("393 CE") + " by Emperor Theodosius I; revived in 1896 by " + key("Pierre de Coubertin")))),
        tip("Honour, not gold:", "winners received no money or medals — the real reward was honour, fame and statues in their city.")))
    s.append(card(4, "The Chapter 10 reflect-and-write tasks", "86",
        own("The exercises ask you to name ancient events, explain the kotinos and arete, and say why athletes took an oath. The "
            "'Let us reflect' and activity tasks ask you to compare ancient and modern values and write a letter as if you saw "
            "the first opening ceremony. These are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 11 --
# The Modern Olympic Games (iehp1 ch11, real pages)
def ch11():
    s = []
    s.append(card(1, "The modern revival", "88",
        answers((("When and where was the IOC founded?",
                  "in " + key("1894") + " in Paris, by Pierre de Coubertin and delegates of twelve countries"),
                 ("When and where were the first modern Games held?",
                  "in " + key("1896") + " in " + key("Athens") + ", with athletes from 13 countries"),
                 ("How often are the Games held, with a new host each time?",
                  "every " + key("four years")))),
        tip("A rebirth:", "the 1896 Games revived the Olympic spirit after nearly 1,500 years.")))
    s.append(card(2, "India and new additions", "89",
        answers((("When did India win its first Olympic hockey gold, and under whom?",
                  "in " + key("1928") + " at Amsterdam, with " + key("Dhyan Chand") + " in the team"),
                 ("How many hockey golds did India win between 1928 and 1980?",
                  key("eight")),
                 ("When did the Winter, Paralympic and Youth Olympics begin?",
                  "the " + key("Winter Olympics in 1924") + ", the " + key("Paralympics in 1960") + " and the Youth Olympics in 2010"))),
        tip("Growing and inclusive:", "women first competed in 1900, and the Games now bring together over 200 countries.")))
    s.append(card(3, "The symbols of the Games", "90",
        answers((("What is the Olympic Creed?",
                  "the message that the important thing is to " + key("take part") + ", not to win — to have fought well"),
                 ("What are the five colours of the Olympic rings?",
                  key("blue, yellow, black, green and red") + " on a white background"),
                 ("What is the Olympic Oath?",
                  "a " + key("promise of fair play") + " made by an athlete, coach and judge at the Opening Ceremony (first taken in 1920)"))),
        tip("A shared identity:", "the flag, motto, oath and anthem unite athletes from every nation under one spirit.")))
    s.append(card(4, "The Chapter 11 explore-and-compare tasks", "94",
        own("The exercises ask you to explain the Creed, rings and motto, and the longer questions ask you to compare ancient and "
            "modern Games, list India's Olympic medallists, and design an Olympic emblem for your country. These lists, designs "
            "and comparisons are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 12 --
# Sports and Inclusivity (iehp1 ch12, real pages)
def ch12():
    s = []
    s.append(card(1, "Sports for All", "97",
        answers((("What does 'Sports for All' mean?",
                  "that everyone, whatever their " + key("age, gender or background") + ", deserves access to physical activity and sport"),
                 ("According to the UNESCO Charter, sport is...",
                  "a " + key("fundamental right for all")),
                 ("What is ethnosport?",
                  "traditional and " + key("indigenous games") + " like Kabaddi, Kho-Kho and Mallakhamb"))),
        tip("A right, not a privilege:", "treating sport as a basic right challenges exclusion by class, caste, gender or disability.")))
    s.append(card(2, "The dimensions of inclusiveness", "99",
        answers((("Name four dimensions of inclusiveness in sport.",
                  key("gender, disability, socio-economic") + " and " + key("cultural / ethnic") + " inclusion (also age inclusion)"),
                 ("How does disability inclusion work?",
                  "through " + key("adapted sports") + " — like the Paralympics and Special Olympics"),
                 ("How does cultural inclusion help?",
                  "by including " + key("ethnosports") + " such as Kabaddi and Kho-Kho alongside mainstream sports"))),
        tip("Many kinds of inclusion:", "inclusiveness is not one-size-fits-all — it works across gender, ability, cost, culture and age.")))
    s.append(card(3, "Barriers and measures", "101",
        answers((("Name two barriers to inclusiveness in sport.",
                  key("socio-economic inequality") + " and " + key("lack of accessible infrastructure") + " (also fewer opportunities for women)"),
                 ("Name two measures that promote inclusiveness.",
                  "building " + key("accessible infrastructure") + " (ramps, wheelchair seating) and " + key("anti-discrimination policies")),
                 ("How do scholarships help?",
                  "they remove the " + key("financial barrier") + " for underprivileged athletes through fees, equipment and travel support"))),
        tip("Remove the hurdles:", "ramps, grassroots programmes, inclusive coaching and scholarships make play open to all.")))
    s.append(card(4, "The Chapter 12 speak-and-design tasks", "103",
        own("The activities ask you to prepare speeches on equal rights and accessible infrastructure, design and play your own "
            "inclusive games (blindfolded or one-armed), interview players about their challenges, and give an extempore on sport "
            "for all. These speeches, games and interviews are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 13 --
# Sports and Disability (iehp1 ch13, real pages)
def ch13():
    s = []
    s.append(card(1, "Disability is not inability", "105",
        answers((("What are adapted sports?",
                  "sports made welcoming by changing the " + key("rules, equipment or environment") + " so everyone can take part"),
                 ("How is disability defined?",
                  "a condition that restricts everyday activities; it can be " + key("congenital (at birth)") + " or acquired later"),
                 ("How many types of disability does the RPwD Act, 2016 recognise?",
                  key("twenty-one") + " types"))),
        tip("Willpower matters most:", "with some changes, everyone can play — what matters is willpower, confidence and never giving up.")))
    s.append(card(2, "The Paralympic Games", "108",
        answers((("What does the word 'Paralympic' mean?",
                  "from the Greek " + key("para") + " (beside / alongside) and olympic — held parallel to the Olympics"),
                 ("How many sports are in the Paralympic Games?",
                  key("28 sports") + " — 22 summer and 6 winter"),
                 ("What are the four core Paralympic values?",
                  key("Courage, Determination, Inspiration") + " and " + key("Equality")))),
        tip("The highest level:", "Paralympians train hard, qualify by merit and compete for their personal best and gold.")))
    s.append(card(3, "Categories and barriers", "105",
        answers((("Name the five broad categories of disability (WHO and RPwD Act).",
                  key("physical, sensory, intellectual, learning") + " and " + key("psychosocial") + " (and multiple disabilities)"),
                 ("Name two barriers to adaptive sports participation.",
                  key("lack of accessible playgrounds") + " and the " + key("high cost of equipment") + " (also transport and lack of support)"))),
        tip("Visible and invisible:", "some disabilities cannot be seen, so we must not judge whether a person's disability is real.")))
    s.append(card(4, "The Chapter 13 observe-and-match tasks", "109",
        own("The activities ask you to study pictures of people with different disabilities and list visible and invisible ones, "
            "find the 21 disabilities under the RPwD Act, match barriers to solutions, make a poster on a Paralympic value, and "
            "try a disability-simulation game. These answers are your own — do them with your teacher.")))
    return s


# ---------------------------------------------------------------- Chapter 14 --
# Disability Etiquettes (iehp1 ch14, real pages)
def ch14():
    s = []
    s.append(card(1, "What etiquette means", "112",
        answers((("What is etiquette?",
                  key("good manners") + " — the polite, respectful way of behaving with others"),
                 ("What are disability etiquettes?",
                  "the correct ways of behaving with people who have disabilities, with " + key("respect and kindness, not pity")),
                 ("How do people with disabilities wish to be seen?",
                  "as " + key("individuals first") + ", not just for their disability"))),
        tip("Respect, not pity:", "good disability etiquette makes people feel included, confident and equal.")))
    s.append(card(2, "General principles of etiquette", "113",
        answers((("What should you do before helping someone?",
                  key("ask first") + " — never assume a person needs help"),
                 ("How should you speak to a wheelchair user?",
                  "speak " + key("directly to the person") + ", not to someone with them, and don't push the wheelchair without permission"),
                 ("How should you talk with a person who has a hearing loss?",
                  key("face the person and speak clearly") + " — don't shout; use gestures or writing if needed"))),
        tip("Simple good manners:", "be respectful, be inclusive, ask before helping, use respectful language, and don't stare or point.")))
    s.append(card(3, "The STEP Model", "114",
        answers((("What does the STEP Model stand for?",
                  key("Space, Task, Equipment") + " and " + key("People")),
                 ("How can you adapt Space and Equipment?",
                  "make the play area smaller or flatter (" + key("Space") + ") and use bigger, softer or sound-enabled objects (" + key("Equipment") + ")"),
                 ("How does the 'People' part help?",
                  "by " + key("grouping or pairing") + " students so a stronger one supports one who needs more help"))),
        tip("Adapt any activity:", "the STEP Model changes space, task, equipment and people so everyone can join in.")))
    s.append(card(4, "The Chapter 14 reflect-and-apply tasks", "116",
        own("The exercises ask you to list etiquette principles, explain how the STEP Model promotes inclusion, and reflect on "
            "Rohan's story of helping without making someone uncomfortable. The worksheet asks you to apply STEP to a 'Running "
            "Race' in your own words. These are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 15 --
# Young Athlete (iehp1 ch15, real pages)
def ch15():
    s = []
    s.append(card(1, "Young athletes and health", "117",
        answers((("Why must young athletes' health be monitored carefully?",
                  "because young bodies are " + key("still growing") + ", and conditions like asthma or diabetes may first appear"),
                 ("Name two ways to keep young athletes safe.",
                  "proper " + key("warm-up and rest") + " and " + key("balanced nutrition and hydration")))),
        tip("Grow and play safely:", "with the right care, young athletes can enjoy sport safely and perform at their best.")))
    s.append(card(2, "Growth, maturity and fair play", "118",
        answers((("What is the difference between aerobic and anaerobic capacity?",
                  key("aerobic") + " is the heart and lungs supplying oxygen for long activity; " + key("anaerobic") + " is short bursts of power like sprinting"),
                 ("How does puberty affect strength in boys and girls?",
                  "before puberty strength is similar; after puberty " + key("boys gain more muscle mass") + " and power"),
                 ("Why do some sports group players by weight, not age?",
                  "to make competition " + key("safer and fairer") + " when players of the same age differ in size and strength"))),
        tip("A level field:", "weight categories in sports like rugby and combat sports give everyone a fair chance.")))
    s.append(card(3, "Early specialisation", "120",
        answers((("What is early specialisation?",
                  "when a child " + key("focuses on one sport") + " from a very young age"),
                 ("Name two risks of early specialisation.",
                  key("overuse injuries") + " and " + key("burnout") + " (also social isolation and stunted development)"),
                 ("What do experts recommend instead?",
                  "playing " + key("multiple sports") + ", including free play, and training no more hours per week than one's age"))),
        tip("Enjoy variety first:", "many top athletes played many sports and specialised only in their teens.")))
    s.append(card(4, "The Chapter 15 design-and-discuss tasks", "121",
        own("The exercises and activities ask you to design a healthy training regimen for a chosen sport, suggest rules to make a "
            "game fair for differently-maturing players, and discuss whether focusing on one sport young is helpful or harmful. "
            "These designs and discussions are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 16 --
# Women in Sports (iehp1 ch16, real pages)
def ch16():
    s = []
    s.append(card(1, "Progress and equality", "122",
        answers((("What does the Constitution of India ensure in sport?",
                  key("gender equality") + " and the removal of discrimination"),
                 ("What milestone has India reached in sports leadership?",
                  "both the " + key("Indian Olympic Association") + " and the Indian Paralympic Committee are led by women"),
                 ("What challenges do women in sport still face?",
                  key("unequal pay, less media coverage") + " and limited representation in administration"))),
        tip("Breaking barriers:", "programmes like Khelo India support women athletes, and female participation keeps rising.")))
    s.append(card(2, "Benefits of sport for women", "123",
        answers((("Name two physical benefits of sport for women.",
                  key("stronger bones") + " (preventing osteoporosis) and " + key("weight control") + " with better heart and lung health"),
                 ("Name two psychological benefits.",
                  key("stress management") + " and greater " + key("confidence and self-esteem")),
                 ("Name a social benefit of sport for women.",
                  key("teamwork and cooperation") + " (also better communication and social inclusion)"))),
        tip("Whole-person health:", "sport builds women's bodies, minds and social bonds together.")))
    s.append(card(3, "Menstrual health and the Female Athlete Triad", "126",
        answers((("What is menarche, and around what age does it occur?",
                  "the " + key("first menstrual period") + ", usually between the ages of 8 and 15"),
                 ("Name two menstrual disorders.",
                  key("dysmenorrhea") + " (painful periods) and " + key("amenorrhea") + " (missed periods)"),
                 ("What three conditions make up the Female Athlete Triad?",
                  key("low energy availability, menstrual dysfunction") + " and " + key("low bone mineral density")))),
        tip("Myth-busting:", "light exercise can ease cramps — the idea that girls must not exercise during their period is a myth.")))
    s.append(card(4, "The Chapter 16 awareness tasks", "125",
        own("The activities ask you to plan a talk show on encouraging girls in sport, run a neighbourhood awareness programme, "
            "talk with your family about supporting daughters in sport, and make a poster of sports offering equal prize money. "
            "These are your own answers — carry them out respectfully.")))
    return s


# ---------------------------------------------------------------- Chapter 17 --
# Age is Just a Number (iehp1 ch17, real pages)
def ch17():
    s = []
    s.append(card(1, "Staying active with age", "130",
        answers((("Who was Fauja Singh, the 'Turbaned Tornado'?",
                  "a marathon runner who, at 100, became the " + key("first centenarian to complete a full marathon")),
                 ("Why is exercise called 'the best medicine for ageing'?",
                  "because it " + key("slows age-related decline") + " and helps older adults live longer, healthier, independent lives"),
                 ("Does staying active mean playing competitive sport?",
                  "no — it can be " + key("walking, swimming, yoga, cycling or gardening")))),
        tip("Never too late:", "much of the decline blamed on ageing is really caused by a sedentary lifestyle.")))
    s.append(card(2, "Benefits for older adults", "132",
        answers((("How does exercise help the heart and diabetes control?",
                  "it strengthens the heart and improves circulation, and helps " + key("control blood sugar") + ", preventing type 2 diabetes"),
                 ("How does exercise help bones and prevent falls?",
                  "it keeps joints flexible, strengthens bones against " + key("osteoporosis") + ", and balance training prevents " + key("falls")),
                 ("How does activity help mental health in older adults?",
                  "it boosts mood, reduces stress and lowers the risk of " + key("dementia") + " and cognitive decline"))),
        tip("Body and mind:", "regular exercise strengthens the body, sharpens the mind and lifts the spirit at every age.")))
    s.append(card(3, "Safety for older adults", "133",
        answers((("What should older adults do before starting a new exercise programme?",
                  key("consult a doctor") + ", especially with heart or joint problems"),
                 ("Name two safety tips for older adults.",
                  key("start slowly") + " and increase gradually, with proper " + key("warm-up and cool-down")))),
        tip("Little and often:", "light activity done consistently brings great benefits — avoid heavy, high-impact exercise.")))
    s.append(card(4, "The Chapter 17 interview-and-learn tasks", "133",
        own("The activities ask you to talk to grandparents or older neighbours about the games they played, why they stopped, and "
            "whether they still stay active, and to learn and teach one of their old games to your class. These interviews and "
            "presentations are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 18 --
# Indigenous Martial Arts and Sport (iehp1 ch18, real pages)
def ch18():
    s = []
    s.append(card(1, "Thang-Ta and Gatka", "139",
        answers((("Where is Thang-Ta from, and what do the words mean?",
                  "from " + key("Manipur") + "; " + key("thang") + " means sword and " + key("ta") + " means spear"),
                 ("From which tradition does Gatka come, and what is its stick called?",
                  "from " + key("Sikh") + " martial tradition; the wooden stick is called " + key("Soti")),
                 ("Which Guru began Gatka, and who developed it further?",
                  "the sixth Guru " + key("Hargobind Sahib Ji") + "; Guru Gobind Singh Ji developed it further"))),
        tip("Weapon and discipline:", "these arts combine weapon skill with breathing, balance and self-discipline.")))
    s.append(card(2, "Kalaripayattu", "141",
        answers((("Where is Kalaripayattu from, and what do its names mean?",
                  "from " + key("Kerala") + "; " + key("kalari") + " means a training space and " + key("payattu") + " means practising"),
                 ("What inspired its movements?",
                  "the movements and stances of " + key("animals") + " like the boar, lion and elephant"),
                 ("What is marma-sthanam, taught to advanced students?",
                  "the " + key("vital points") + " of the body"))),
        tip("An ancient art:", "with roots of about 3,000 years, Kalaripayattu builds balance, flexibility, speed and discipline.")))
    s.append(card(3, "Mallakhamb", "142",
        answers((("What does the word Mallakhamb mean?",
                  "from " + key("Malla") + " (wrestler) and " + key("Khamb") + " (pole) — the 'Wrestler's Pole'"),
                 ("Which ancient text mentions Mallakhamb?",
                  "the " + key("Manasollasa") + " (12th century)"),
                 ("What recognition has Mallakhamb received?",
                  "it was declared the " + key("State Sport of Madhya Pradesh") + " (2013) and featured in the Khelo India Games"))),
        tip("Strength and grace:", "Mallakhamb blends strength, flexibility, balance and concentration on a pole, rope or hanging apparatus.")))
    s.append(card(4, "Reading and practising these arts", "142",
        own("This chapter is a reading unit on indigenous martial arts and sport. To go further, practise the basic stance and "
            "footwork of these arts only under a trained teacher, find out which indigenous arts come from your own region, and "
            "watch or attend a demonstration. Your practice and local findings are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 19 --
# Combat Sports (iehp1 ch19, real pages)
def ch19():
    s = []
    s.append(card(1, "Judo", "143",
        answers((("From which art does Judo come, and who founded it?",
                  "from the Japanese art of " + key("Jujutsu") + "; founded by Professor " + key("Jigoro Kano") + " in 1882"),
                 ("How is a Judo player's rank shown?",
                  "by the " + key("colour of the belt")),
                 ("Why are Judo bouts held in weight categories?",
                  "for " + key("equality and safety") + ", because body weight relates to mass and strength"))),
        tip("A step at a time:", "Judo was added to the Olympics in 1964, and its grading always sets a realistic next goal.")))
    s.append(card(2, "Wrestling", "144",
        answers((("What are the two Olympic styles of wrestling?",
                  key("Freestyle") + " and " + key("Greco-Roman")),
                 ("What is the key difference between them?",
                  "in " + key("Greco-Roman") + " a wrestler may not attack the legs; in " + key("Freestyle") + " both arms and legs may be used"),
                 ("What is the Indian style of wrestling called?",
                  key("Pehlwani") + " or Kushti, fought in a clay or mud pit (akhada)"))),
        tip("Old and new:", "Greco-Roman wrestling was in the first modern Olympics (1896); women's freestyle was added in 2004.")))
    s.append(card(3, "Taekwondo and Boxing", "145",
        answers((("What do the three parts of the word Taekwondo mean?",
                  key("Tae") + " (foot / to step on), " + key("Kwon") + " (fist / fight) and " + key("Do") + " (the way / discipline)"),
                 ("Which rules shaped modern boxing, and when?",
                  "the " + key("Marquess of Queensberry Rules") + " of 1867, which introduced gloves and rounds"),
                 ("Name two Indian boxing champions from the chapter.",
                  key("Mary Kom") + " and " + key("Vijender Singh") + " (also Lovlina Borgohain)"))),
        tip("Control and peace:", "Taekwondo teaches that harmony and peace, not violence, are the real aims of martial training.")))
    s.append(card(4, "Reading and exploring combat sports", "146",
        own("This chapter introduces the combat sports and their Olympic weight categories. To go further, find out which weight "
            "category you would fall in, read about an Indian combat-sport medallist you admire, and practise any skill only under "
            "a trained coach. Your findings and practice are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 20 --
# Outdoor Sports (iehp1 ch20, real pages)
def ch20():
    s = []
    s.append(card(1, "Hockey and Basketball", "147",
        answers((("When was the International Hockey Federation founded?",
                  "in " + key("1924") + " in Paris"),
                 ("For how many Olympics did India win hockey gold in a row from 1928?",
                  key("six in a row") + " (1928-1956), then again in 1964 and 1980"),
                 ("Who invented basketball, and when?",
                  "Dr " + key("James Naismith") + " in " + key("1891") + ", at Springfield, USA"),
                 ("How is a basketball match divided?",
                  "into " + key("four quarters")))),
        tip("A century of hockey:", "Indian hockey has brought the country many Olympic and world medals for both men and women.")))
    s.append(card(2, "Cricket and Archery", "149",
        answers((("When was the first Cricket World Cup held?",
                  "in " + key("1975") + " (the first One Day International was played in 1971)"),
                 ("What is India's national first-class cricket championship called?",
                  "the " + key("Ranji Trophy")),
                 ("When did archery first appear in the modern Olympics?",
                  "in " + key("1900")),
                 ("Which body governs world archery?",
                  "the " + key("World Archery Federation") + " (originally FITA)"))),
        tip("Bat, ball and bow:", "archery is one of the oldest sports, and is described in the Ramayana and Mahabharata.")))
    s.append(card(3, "Softball and Tennis", "151",
        answers((("Where and when did softball begin?",
                  "indoors in " + key("Chicago") + " in " + key("1887") + " (George Hancock)"),
                 ("Name the four tennis Grand Slam tournaments.",
                  key("Australian Open, French Open, Wimbledon") + " and the " + key("US Open")),
                 ("Which surface is each played on?",
                  "hard (Australian and US Open), " + key("clay") + " (French Open) and " + key("grass") + " (Wimbledon)"))),
        tip("India in tennis:", "stars like Leander Paes and Sania Mirza have won Grand Slam doubles titles and Olympic medals.")))
    s.append(card(4, "Reading and exploring outdoor sports", "152",
        own("This chapter surveys major outdoor sports and their history. To go further, list the basic skills of your favourite "
            "sport from the chapter, find a famous Indian player in it, and try the sport with your class. Your lists, findings and "
            "play are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 21 --
# Samagra Svasthya - Yoga for Holistic Health (iehp1 ch21, real pages)
def ch21():
    s = []
    s.append(card(1, "What health really means", "155",
        answers((("How does the WHO define health?",
                  "a state of complete " + key("physical, mental and social well-being") + ", not merely the absence of disease"),
                 ("What does the Sanskrit word Svastha mean?",
                  "being " + key("established in one's own") + " natural state of balance ('sva' = self, 'stha' = established)"),
                 ("What is the difference between 'ease' and 'dis-ease'?",
                  key("ease") + " is the body's natural state of balance; " + key("dis-ease") + " is a disturbance of that balance"))),
        tip("More than not being sick:", "true health is a balance of body, mind and social bonds working together.")))
    s.append(card(2, "The Pañchakosha", "159",
        answers((("What is the Pañchakosha?",
                  "the " + key("five sheaths") + " of our being, described in the Taittiriya Upanishad"),
                 ("Name the five koshas.",
                  key("Annamaya") + " (physical), " + key("Pranamaya") + " (life energy), " + key("Manomaya") + " (mental), "
                  + key("Vijñanamaya") + " (intellectual) and " + key("Anandamaya") + " (bliss)"),
                 ("Which kosha is the physical body made of food?",
                  "the " + key("Annamaya-kosha")))),
        tip("A whole view:", "holistic health balances all five sheaths — body, energy, mind, intellect and inner bliss.")))
    s.append(card(3, "The five pranas", "160",
        answers((("How many pranas (life forces) does the Pranamaya-kosha have?",
                  key("five")),
                 ("Match two pranas to their functions.",
                  key("Prana") + " governs respiration and " + key("Apana") + " governs excretion (Samana digestion, Udana circulation, Vyana the nerves)"))),
        tip("Life energy at work:", "the five pranas relate to the body's major systems — breathing, digestion, circulation and more.")))
    s.append(card(4, "The Chapter 21 self-check tasks", "162",
        own("The activities ask you to rate your own 'Ease Meter' for fifteen days, explore the Pañchakosha day by day, draw five "
            "concentric circles for the koshas with a habit for each, and honestly tick whether you are healthy in every dimension. "
            "These self-assessments are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 22 --
# Yogamaya Jivana - Lifestyle for Holistic Health (iehp1 ch22, real pages)
def ch22():
    s = []
    s.append(card(1, "The factors of a healthy lifestyle", "164",
        answers((("Name four lifestyle factors this chapter explains.",
                  key("Ahara") + " (food), " + key("Nidra") + " (sleep), " + key("Brahmacharya") + " (wise use of energy) and "
                  + key("Satsanga") + " (good company)"),
                 ("Why is adolescence an important stage for habits?",
                  "the body and mind change rapidly, and the " + key("habits we build now shape the adults we become")))),
        tip("Small steps daily:", "holistic well-being grows from simple, consistent daily habits, not overnight.")))
    s.append(card(2, "Ahara - food", "165",
        answers((("Which three types of food does the Bhagavad Gita describe?",
                  key("Sattvika") + " (fresh, calming), " + key("Rajasika") + " (spicy, stimulating) and " + key("Tamasika") + " (stale, dulling)"),
                 ("Which type should students mostly eat?",
                  key("Sattvika") + " food, with Rajasika in moderation and little Tamasika"),
                 ("What is Mitahara?",
                  key("moderate eating") + " — nourishing food taken calmly, leaving one-fourth of the stomach empty"))),
        tip("As the food, so the mind:", "mindful, moderate eating keeps the body light and the mind clear.")))
    s.append(card(3, "Nidra, Brahmacharya and the circadian rhythm", "169",
        answers((("Why is sleep (Nidra) important?",
                  "during sleep the body " + key("repairs, restores energy") + " and strengthens immunity, and the mind improves memory and mood"),
                 ("What does Brahmacharya mean in daily life?",
                  "the " + key("wise use of your time and energy") + ", bringing moderation to habits like screen time"),
                 ("What is the circadian rhythm?",
                  "the body's natural " + key("24-hour clock") + " that guides sleep, hunger and activity"))),
        tip("Live in rhythm:", "sleeping, eating and working at regular times keeps body and mind at their best.")))
    s.append(card(4, "The Chapter 22 track-and-reflect tasks", "183",
        own("The activities ask you to visit a local market for seasonal foods, keep a healthy-plate and sleep diary, track your "
            "weekly energy and screen time, and reflect on peer pressure and emotions. The yoga routines for well-being must be "
            "practised under your teacher. These logs, diaries and reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 23 --
# Yoga for Personal Excellence (iehp1 ch23, real pages)
def ch23():
    s = []
    s.append(card(1, "Preyas and Shreyas", "188",
        answers((("What is the difference between Preyas and Shreyas?",
                  key("Preyas") + " is the path of immediate pleasure; " + key("Shreyas") + " is the path of long-term good and lasting happiness"),
                 ("Which boy in the story chose Shreyas over temptation?",
                  key("Nachiketa") + ", who said 'no' to Yama's gifts and asked for the highest knowledge"),
                 ("How does yoga help us choose Shreyas?",
                  "it gives the " + key("mental stability and discipline") + " to make the wise, long-term choice"))),
        tip("The wise choice:", "Preyas looks like a friend today but hurts tomorrow; Shreyas feels hard now but brings strength.")))
    s.append(card(2, "The four pillars of excellence", "189",
        answers((("Name the four pillars of personal excellence.",
                  key("Abhaya") + " (fearlessness), " + key("Satya") + " (truthfulness), " + key("Kartavya") + " (duty) and " + key("Ananda") + " (bliss)"),
                 ("Is excellence an accident?",
                  "no — it is a " + key("habit formed by your choices")),
                 ("How does a higher goal protect you?",
                  "it acts like a " + key("shield") + " — small insults bounce off when your eyes are fixed on a big goal (like Chanakya)"))),
        tip("Aim high:", "when your goal is bigger than yourself, challenges make you shine brighter instead of breaking you.")))
    s.append(card(3, "The toolkit for excellence", "197",
        answers((("How does yoga turn the mind from a lightbulb into a laser?",
                  "practices like " + key("Trataka and Pranayama") + " gather scattered energy into focus (Ekagrata)"),
                 ("Name three of the five steps to excellence.",
                  key("Tapas") + " (hard work), " + key("Seva") + " (selfless service) and " + key("Svadhyaya") + " (self-study)"),
                 ("What is Karma-Yoga?",
                  key("selfless action") + " — working for the right reason, not for reward"))),
        tip("A diamond under pressure:", "like coal becoming a diamond, the mind is sharpened into genius through steady sadhana.")))
    s.append(card(4, "The Chapter 23 practise-and-reflect tasks", "201",
        own("The activities ask you to recall a time you chose Preyas over Shreyas, practise the ten-minute yoga routine and note "
            "changes, keep an Excellence Tracker with a Sunday reflection, and follow the daily yoga module under your teacher. "
            "Never copy the Sanskrit prayers — understand them in your own words. These practices and reflections are your own.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Physical Education and Well-being.pdf",
         title="Physical Education and Well-being",
         unit="Khel Praveen &middot; Physical Education and Well-being", build=ch1),
    dict(number=2, file="02 - History and Culture of Physical Education in India.pdf",
         title="History and Culture of Physical Education in India",
         unit="Khel Praveen &middot; History and Culture of Physical Education", build=ch2),
    dict(number=3, file="03 - Careers in Physical Education.pdf",
         title="Careers in Physical Education",
         unit="Khel Praveen &middot; Careers in Physical Education", build=ch3),
    dict(number=4, file="04 - Fitness and its Components.pdf",
         title="Fitness and its Components",
         unit="Khel Praveen &middot; Fitness and its Components", build=ch4),
    dict(number=5, file="05 - Understanding Our Body.pdf",
         title="Understanding Our Body",
         unit="Khel Praveen &middot; Understanding Our Body", build=ch5),
    dict(number=6, file="06 - Cardiorespiratory System.pdf",
         title="Cardiorespiratory System",
         unit="Khel Praveen &middot; Cardiorespiratory System", build=ch6),
    dict(number=7, file="07 - Growth, Development, and Maturation.pdf",
         title="Growth, Development, and Maturation",
         unit="Khel Praveen &middot; Growth, Development, and Maturation", build=ch7),
    dict(number=8, file="08 - First Aid.pdf",
         title="First Aid",
         unit="Khel Praveen &middot; First Aid", build=ch8),
    dict(number=9, file="09 - Olympic Values.pdf",
         title="Olympic Values",
         unit="Khel Praveen &middot; Olympic Values", build=ch9),
    dict(number=10, file="10 - The Ancient Olympic Games.pdf",
         title="The Ancient Olympic Games",
         unit="Khel Praveen &middot; The Ancient Olympic Games", build=ch10),
    dict(number=11, file="11 - The Modern Olympic Games.pdf",
         title="The Modern Olympic Games",
         unit="Khel Praveen &middot; The Modern Olympic Games", build=ch11),
    dict(number=12, file="12 - Sports and Inclusivity.pdf",
         title="Sports and Inclusivity",
         unit="Khel Praveen &middot; Sports and Inclusivity", build=ch12),
    dict(number=13, file="13 - Sports and Disability.pdf",
         title="Sports and Disability",
         unit="Khel Praveen &middot; Sports and Disability", build=ch13),
    dict(number=14, file="14 - Disability Etiquettes Respecting Everyone with Dignity.pdf",
         title="Disability Etiquettes: Respecting Everyone with Dignity",
         unit="Khel Praveen &middot; Disability Etiquettes", build=ch14),
    dict(number=15, file="15 - Young Athlete.pdf",
         title="Young Athlete",
         unit="Khel Praveen &middot; Young Athlete", build=ch15),
    dict(number=16, file="16 - Women in Sports.pdf",
         title="Women in Sports",
         unit="Khel Praveen &middot; Women in Sports", build=ch16),
    dict(number=17, file="17 - Age is Just a Number.pdf",
         title="Age is Just a Number",
         unit="Khel Praveen &middot; Age is Just a Number", build=ch17),
    dict(number=18, file="18 - Indigenous Martial Arts and Sport.pdf",
         title="Indigenous Martial Arts and Sport",
         unit="Khel Praveen &middot; Indigenous Martial Arts and Sport", build=ch18),
    dict(number=19, file="19 - Combat Sports.pdf",
         title="Combat Sports",
         unit="Khel Praveen &middot; Combat Sports", build=ch19),
    dict(number=20, file="20 - Outdoor Sports.pdf",
         title="Outdoor Sports",
         unit="Khel Praveen &middot; Outdoor Sports", build=ch20),
    dict(number=21, file="21 - Samagra Svasthya (Yoga for Holistic Health).pdf",
         title="Samagra Svasthya (Yoga for Holistic Health)",
         unit="Khel Praveen &middot; Samagra Svasthya", build=ch21),
    dict(number=22, file="22 - Yogamaya Jivana (Lifestyle for Holistic Health).pdf",
         title="Yogamaya Jivana (Lifestyle for Holistic Health)",
         unit="Khel Praveen &middot; Yogamaya Jivana", build=ch22),
    dict(number=23, file="23 - Yoga for Personal Excellence.pdf",
         title="Yoga for Personal Excellence",
         unit="Khel Praveen &middot; Yoga for Personal Excellence", build=ch23),
]

SOLUTIONS = CHAPTERS
