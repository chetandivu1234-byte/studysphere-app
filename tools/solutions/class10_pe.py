"""Class 10 Health and Physical Education (English): solution cards.

A THEORY book. Its chapters explain physical education, the body's response to
exercise, adolescence, individual and team sports, nutrition, safety, community
health and social health. The cards give the facts the book states — definitions,
classifications, rules, measurements and first-aid/health guidance — and mark
every activity, project, discussion, case study or reflection item as an
own-answer ("Your own answer."). No literary line, case study or poem is copied.

SOURCE OF TRUTH
---------------
All ten chapters are written from the REAL official NCERT pages (Reprint
2026-27), NCERT code jehp1: jehp101 (Ch 1), jehp102 (Ch 2), jehp103 (Ch 3),
jehp104 (Ch 4), jehp105 (Ch 5), jehp107 (Ch 7), jehp109 (Ch 9), jehp110 (Ch 10),
jehp111 (Ch 11) and jehp112 (Ch 12). Each PDF was downloaded with the bundled
certificate, validated as %PDF with the exact page count, and the pages were read
to verify every fact below.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# Physical Education: Relationship with other Subjects (jehp101, real pages)
def ch1():
    s = []
    s.append(card(1, "What is physical education?", "1",
        answers((("What does physical education aim at?",
                  "the " + key("optimum development") + " of a person — physical, mental and social — through guided physical activities"),
                 ("Is physical education a separate thing from education?",
                  "no — it is an " + key("integral part of total education")),
                 ("Name a few activities used in physical education.",
                  key("sports, trekking, hiking, camping, gymnastics, dance and aquatics")))),
        tip("A whole-person subject:", "PE builds a fit body, a sound mind and good social skills, all together.")))
    s.append(card(2, "The four objectives of physical education", "2",
        answers((("How many objectives does physical education have?",
                  key("four")),
                 ("Name them.",
                  key("physical fitness, social efficiency, sports culture") + " and " + key("mental efficiency")),
                 ("What does 'physical fitness' mean here?",
                  "being physically fit with good " + key("endurance, speed and strength")),
                 ("What does 'social efficiency' build?",
                  "life skills like " + key("cooperation, respect for others, loyalty and self-confidence")))),
        tip("More than exercise:", "the four objectives together develop the body, the mind and the responsible citizen.")))
    s.append(card(3, "Play, games and sport", "5",
        answers((("What is play?",
                  "a " + key("spontaneous, voluntary") + " activity done for fun — free, creative and governed by self rules"),
                 ("What is a game?",
                  "an activity with " + key("more players, a goal and set rules") + "; a person who plays is a player"),
                 ("What is sport?",
                  "a physical activity under an " + key("agreed set of rules") + ", for competition or enjoyment; a person in it is an " + key("athlete") + " or sportsperson"))),
        tip("Not the same words:", "play is free and spontaneous; games and sport add goals and agreed rules.")))
    s.append(card(4, "Links with other subjects, and a myth", "6",
        answers((("How does physical education connect with science?",
                  "both study the " + key("human body") + " — anatomy and physiology — for a healthy body"),
                 ("How is mathematics used in physical education?",
                  "for " + key("scoring events") + " and calculating percentage improvement in fitness results"),
                 ("How is geography used?",
                  "for " + key("reading and interpreting maps") + " in outdoor activities like trekking and mountaineering"),
                 ("Is it true that sport reduces study and marks?",
                  "no — this is a " + key("myth") + "; research shows a positive link between sport and academic achievement"))),
        tip("A multi-disciplinary subject:", "PE draws on biology, physics, psychology, history, geography, economics and maths.")))
    s.append(card(5, "The Chapter 1 activities", "10",
        own("Activities 1.1-1.6 ask you to measure your own pulse and respiration, collect data from people, list your "
            "responsibilities in a team, plan an aerobic dance or drama, investigate health needs in your community and "
            "gather myths about physical education. The assessment also asks you to justify and argue in your own "
            "words. Do these with your class — your measurements, projects and arguments are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# Effects of Physical Activities on Human Body (jehp102, real pages)
def ch2():
    s = []
    s.append(card(1, "Organ systems and movement", "12",
        answers((("Which organs are called 'vital organs'?",
                  "the " + key("heart, lungs, liver and kidney")),
                 ("How are muscles and bones joined?",
                  "muscles join to bones by " + key("tendons") + ", and bones join to each other by " + key("ligaments")),
                 ("What are the three kinds of muscle?",
                  key("voluntary (skeletal), involuntary (smooth)") + " and " + key("cardiac (heart)") + " muscle"))),
        tip("Teamwork inside us:", "bones, muscles, nerves and the heart all work together to let the body move.")))
    s.append(card(2, "Making energy, and breathing", "13",
        answers((("What is the word equation for releasing energy?",
                  key("Glucose + Oxygen &rarr; Carbon dioxide + Water + ATP")),
                 ("What is ATP?",
                  key("Adenosine Tri Phosphate") + " — the chemical that releases energy (biological energy)"),
                 ("What two steps make up breathing?",
                  key("inspiration (inhalation)") + " and " + key("expiration (exhalation)")),
                 ("What is the vital capacity of a normal adult?",
                  "about " + key("3500 to 4500 cc") + " (it can rise to 5500 cc with regular exercise)"))),
        tip("Oxygen for energy:", "the lungs take in oxygen so cells can oxidise glucose and release energy as ATP.")))
    s.append(card(3, "The heart and circulation", "15",
        answers((("How many chambers does the heart have?",
                  key("four") + " — two atria and two ventricles"),
                 ("What is double circulation?",
                  "in one circuit the blood passes through the " + key("heart twice")),
                 ("What is the normal resting heart rate?",
                  "about " + key("72 beats per minute") + " (an athlete's rate at rest is lower)"),
                 ("What is stroke volume?",
                  "the amount of blood pumped out by the aorta in " + key("one stroke")))),
        tip("A stronger pump:", "regular exercise makes the heart bigger and more efficient, so it beats slower at rest.")))
    s.append(card(4, "What regular exercise does to the body", "17",
        answers((("How does regular activity change muscle size?",
                  "muscle fibres enlarge, so muscle size can increase by about " + key("60 per cent")),
                 ("What happens to resting heart rate and stroke volume?",
                  "resting heart rate " + key("decreases") + " and stroke volume " + key("increases")),
                 ("How does exercise affect cholesterol?",
                  "it raises " + key("HDL (good cholesterol)") + " and lowers " + key("LDL (bad cholesterol)")),
                 ("How does weight-bearing exercise help bones?",
                  "it preserves bone mass and protects against " + key("osteoporosis")))),
        tip("Lasting benefits:", "beyond the moment, regular activity brings permanent, healthy changes to muscles, heart and bones.")))
    s.append(card(5, "The Chapter 2 activities", "12",
        own("Activities 2.1-2.5 ask you to label vital organs in a figure, fill a blood-flow diagram, name asanas that "
            "help each system, complete an effects table and solve a word-search puzzle. The assessment asks for your "
            "own examples and a health profile of active friends. Do these from your book and class — your diagrams, "
            "tables and profiles are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Growth and Development during Adolescence (jehp103, real pages)
def ch3():
    s = []
    s.append(card(1, "The stages of life and adolescence", "23",
        answers((("Into how many stages is the human life cycle divided?",
                  key("seven") + " — prenatal, neonatal, infancy, childhood, adolescence, adulthood and old age"),
                 ("When does adolescence occur?",
                  "from about " + key("10 to 19 years") + ", beginning with puberty"),
                 ("Which sex hormones become active at puberty?",
                  key("testosterone") + " in boys, and " + key("estrogen and progesterone") + " in girls"))),
        tip("A crucial period:", "adolescence is a time of rapid physical, mental, emotional and social change.")))
    s.append(card(2, "Growing-up changes", "25",
        answers((("By what age is adult height usually reached?",
                  "about " + key("14 to 18 years")),
                 ("What is menarche, and its usual age in India?",
                  "the " + key("first menstruation") + ", usually at " + key("12 to 13 years")),
                 ("What is menopause?",
                  "when menstruation stops, generally between " + key("45 and 55 years")),
                 ("What is a 'growth spurt'?",
                  "a " + key("sudden, rapid increase") + " in body size and shape during adolescence"))),
        tip("Everyone is unique:", "these changes come at different times for different people — there is nothing to worry about.")))
    s.append(card(3, "Clearing up a myth", "28",
        answers((("Does a wet dream cause weakness?",
                  "no — it is a " + key("normal, natural process") + "; the semen lost is replaced very soon"),
                 ("Where should a worried adolescent go for advice?",
                  "to a " + key("doctor, health centre or trusted adult") + " — never to a quack"),
                 ("Why should you not compare your changes with others?",
                  "because the " + key("pace of change differs") + " from person to person"))),
        tip("Talk, don't worry:", "the body's changes are natural; a trusted adult or counsellor can answer any doubts.")))
    s.append(card(4, "Measuring the body", "31",
        answers((("What is the formula for BMI?",
                  key("BMI = weight (kg) &divide; height (m) &times; height (m)") + "; the normal range is 18 to 25"),
                 ("What is the normal blood pressure of a young adult?",
                  "about " + key("110/75 mm Hg") + " (systolic over diastolic)"),
                 ("Which instrument measures blood pressure, and what is high BP called?",
                  "the " + key("sphygmomanometer") + "; abnormally high BP is called " + key("hypertension")),
                 ("What is pharmacology?",
                  "the study of the " + key("biological effects of drugs")))),
        tip("Know your numbers:", "BMI and blood pressure are simple checks that show whether the body is healthy.")))
    s.append(card(5, "The Chapter 3 activities", "25",
        own("Activities 3.1-3.6 ask you to tick the secondary sexual characteristics, write about your own "
            "psychological changes, discuss the case studies, and measure your own mid-arm circumference, height, "
            "weight and BMI. The assessment also asks you to answer and reflect in your own words. Do these honestly "
            "with your class — your tables, measurements and reflections are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Individual Games and Sports I — Track and Field (jehp104, real pages)
def ch4():
    s = []
    s.append(card(1, "Track and field events", "35",
        answers((("Track and field is an example of which kind of sport?",
                  "an " + key("individual sport") + " (also called athletics)"),
                 ("What are the two broad groups of events?",
                  key("track (running) events") + " and " + key("field (throwing and jumping) events")),
                 ("What are the combined events?",
                  "the " + key("Decathlon") + " (10 events, men) and the " + key("Heptathlon") + " (7 events, women)"))),
        tip("The oldest sport:", "running, jumping and throwing have been human activities since the earliest times.")))
    s.append(card(2, "The running events", "38",
        answers((("Name the groups of running events.",
                  key("sprints") + " (100/200/400 m), " + key("middle distance") + " (800/1500 m), " + key("long distance") + " (3000/5000/10000 m) and " + key("relays")),
                 ("How long is a marathon?",
                  key("42.195 km")),
                 ("Which body makes the rules of track events?",
                  "the " + key("IAAF") + " (International Association of Athletics Federation)"),
                 ("How long is the relay baton exchange zone?",
                  key("20 metres")))),
        tip("Start, run, finish:", "the rules of track events cover three phases — starting, running and finishing.")))
    s.append(card(3, "Jumping events", "43",
        answers((("Name the four jumping events.",
                  key("long jump, triple jump, high jump") + " and " + key("pole vault")),
                 ("What is the triple jump also called?",
                  "the " + key("hop-step-jump")),
                 ("What is the modern high-jump technique called?",
                  "the " + key("Fosbury Flop")))),
        tip("Speed plus technique:", "a good jump combines a fast approach with the right take-off and landing.")))
    s.append(card(4, "Throwing events", "45",
        answers((("Name the four throwing events.",
                  key("shot put, discus, javelin") + " and " + key("hammer throw")),
                 ("What does the shot put ball weigh?",
                  key("7.26 kg") + " for men and " + key("4 kg") + " for women"),
                 ("How is the shot 'put'?",
                  "pushed from the " + key("shoulder with one arm") + ", never brought behind the shoulder"),
                 ("From where must a throw be made?",
                  "from inside a " + key("circle or behind an arc") + "; crossing the line is a foul"))),
        tip("A push, not a throw:", "the shot is 'put' from the neck/shoulder, using the whole body for power.")))
    s.append(card(5, "The Chapter 4 activities", "35",
        own("Activities 4.1-4.13 ask you to list the Decathlon and Heptathlon events, find why a marathon is 42.195 km, "
            "name the person who revived the modern Olympics, identify event categories and practise relay and jumping "
            "skills. Do these from your book and with your teacher — your lists, practice and answers are your own.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Individual Games and Sports II — Badminton, Gymnastics, Table Tennis, Tennis, Swimming (jehp105)
def ch5():
    s = []
    s.append(card(1, "Badminton", "52",
        answers((("How is badminton played?",
                  "as " + key("singles or doubles") + ", on a rectangular court divided by a net"),
                 ("Where did the name come from?",
                  "from " + key("Badminton House") + " in Gloucestershire; British officers played it at " + key("Poonah (Pune)")),
                 ("Which body governs badminton?",
                  "the " + key("Badminton World Federation") + " (earlier the International Badminton Federation, 1934)"),
                 ("What are the two basic grips?",
                  "the " + key("forehand grip") + " and the " + key("backhand grip")))),
        tip("A game for all:", "badminton is one of the few sports where men and women can play together.")))
    s.append(card(2, "Gymnastics", "57",
        answers((("What does gymnastics need?",
                  key("strength, balance, coordination, endurance, flexibility") + " and body control"),
                 ("How many events do men and women compete in?",
                  key("men in six") + " events and " + key("women in four")),
                 ("Name the men's apparatus.",
                  key("floor, pommel horse, still rings, vault, parallel bars") + " and " + key("horizontal bar")),
                 ("Name the women's events.",
                  key("floor, vault, uneven bars") + " and " + key("balance beam")))),
        tip("Grace and control:", "forms include artistic, rhythmic, trampolining, tumbling and acrobatic gymnastics.")))
    s.append(card(3, "Table tennis", "61",
        answers((("Table tennis is also called...",
                  key("Ping-Pong")),
                 ("Which body governs it, and to how many points is a game?",
                  "the " + key("ITTF") + "; a game is played to " + key("11 points")),
                 ("What are the two grips?",
                  "the " + key("penhold grip") + " and the " + key("shakehand grip")))),
        tip("A fast game:", "the table is 9 ft long with a 6-inch net; quick reflexes and the right grip matter most.")))
    s.append(card(4, "Tennis", "67",
        answers((("Where does the name 'tennis' come from?",
                  "from the French word " + key("“tenez”") + "; it was refined in England as lawn tennis"),
                 ("Which is the oldest tennis tournament?",
                  key("Wimbledon") + " (first played in 1877)"),
                 ("How is a game scored?",
                  key("love, 15, 30, 40") + "; a 40-40 tie is called " + key("deuce")),
                 ("Name the four Grand Slam tournaments.",
                  key("Wimbledon, the US Open, the Australian Open") + " and the " + key("French Open")))),
        tip("Serve to start:", "women play the best of 3 sets and men the best of 5.")))
    s.append(card(5, "Swimming", "71",
        answers((("What are the four competitive strokes?",
                  key("front crawl, back crawl, breaststroke") + " and " + key("butterfly")),
                 ("Name the three techniques in swimming.",
                  key("strokes, starts") + " and " + key("turns")),
                 ("How many swimmers are in a relay team?",
                  key("four")))),
        tip("Good for the whole body:", "swimming builds the heart and lungs while putting little stress on the joints.")))
    s.append(card(6, "The Chapter 5 activities", "52",
        own("Each sport's assessment asks which motor skill you enjoy most and to explain a technique you like, plus "
            "fill-in-the-blank facts from your book. Do these from your book and your own play — your choices and "
            "explanations are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# Team Games and Sports II — Kabaddi, Kho-Kho, Judo, Wrestling (jehp107, real pages)
def ch7():
    s = []
    s.append(card(1, "Kabaddi", "111",
        answers((("What kind of game is kabaddi?",
                  "an " + key("indigenous Indian game") + " of attack and defence, needing no equipment"),
                 ("What must the raider do during a raid?",
                  "hold the breath and chant " + key("“Kabaddi, Kabaddi”") + " in one breath — this is called the " + key("cant")),
                 ("How big is a team, and how many play at once?",
                  "minimum " + key("10, maximum 12") + " players, with " + key("7") + " on the ground at a time"),
                 ("What is a 'Lona'?",
                  key("2 bonus points") + " for putting out the whole opposing team"))),
        tip("Attack and defence:", "the raider attacks alone while the whole defending team works together to catch him.")))
    s.append(card(2, "Kabaddi skills", "115",
        answers((("What are the raider's offensive skills?",
                  key("touches") + " (hand touch, toe touch, foot touch) and " + key("kicks") + " (back, side and curve/mule kick)"),
                 ("What are the defenders' (antis') skills?",
                  key("ankle hold, thigh hold, waist (trunk) hold, wrist hold") + " and " + key("blocking")),
                 ("What is a successful 'retreat'?",
                  "the raider returning safely to the home court " + key("through the midline")))),
        tip("Two kinds of skill:", "the raider uses offensive skills; the antis use defensive holds and blocks.")))
    s.append(card(3, "Kho-Kho", "118",
        answers((("What are the two sides in kho-kho?",
                  "the " + key("chasers") + " and the " + key("runners")),
                 ("How big is the playfield?",
                  key("27 metres long and 16 metres wide") + ", with two poles"),
                 ("How big is a team, and how many play?",
                  key("12 players") + ", of whom " + key("9") + " take the field; an innings is " + key("9 minutes")),
                 ("How does a chaser pass on the chasing?",
                  "by touching a seated team-mate and shouting " + key("“Kho”")))),
        tip("Chase, don't just run:", "the main skill is to chase by pursuit and tag the runners in the shortest time.")))
    s.append(card(4, "Judo", "122",
        answers((("What do the words 'ju' and 'do' mean?",
                  key("‘ju’ = gentle") + " and " + key("‘do’ = the way or path")),
                 ("Who developed judo, and where?",
                  key("Jigoro Kano") + ", in Japan in the late 19th century, from jujutsu"),
                 ("What score wins a judo contest?",
                  "an " + key("Ippon") + ", a score equal to 10 points"),
                 ("What is the judo uniform called, and how long do bouts last?",
                  "the " + key("judogi") + "; contestants (judokas) fight " + key("5 minutes (men), 4 minutes (women)")))),
        tip("The gentle way:", "judo throws or pins the opponent using balance and leverage, not brute strikes.")))
    s.append(card(5, "Wrestling", "125",
        answers((("What are the two Olympic styles of wrestling?",
                  key("Freestyle") + " and " + key("Greco-Roman")),
                 ("How do the two styles differ?",
                  "in " + key("Greco-Roman") + " you may not attack the legs or use your legs; in " + key("freestyle") + " both arms and legs are allowed"),
                 ("What is a 'fall'?",
                  "bringing " + key("both of the opponent's shoulders") + " to the ground"),
                 ("What was wrestling traditionally called in India?",
                  key("Malla Yuddha") + " (also known as Kushti)"))),
        tip("An ancient sport:", "wrestling is one of the oldest sports, long popular in India as kushti in the mud pit.")))
    s.append(card(6, "The Chapter 7 activities", "124",
        own("Activity 7.1 asks you to list the proficiency belts given in India (for example yellow belt or black belt). "
            "The assessments also include discussion questions. Do these from your book and with your teacher — your "
            "list and discussions are your own answers.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# Dietary Considerations and Food Quality (jehp109, real pages)
def ch9():
    s = []
    s.append(card(1, "Planning a healthy diet", "165",
        answers((("What is dietary planning?",
                  "making " + key("meal plans for adequate nutrition") + " within the resources you have"),
                 ("Name some factors that affect meal planning.",
                  key("age, gender, physical activity, economy, culture") + " and food preferences"),
                 ("Why do females need more iron?",
                  "because of " + key("blood loss during menstruation") + ", which can cause anaemia"))),
        tip("Plan with care:", "good planning saves time, energy and money, and keeps meals varied and nourishing.")))
    s.append(card(2, "A sportsperson's diet", "169",
        answers((("Which nutrient is the main source of energy for sportspersons?",
                  key("carbohydrates")),
                 ("What is protein mainly used for?",
                  key("building and repairing muscles") + " and tissues — not for energy"),
                 ("Why is fat better for long events like a marathon?",
                  "it is " + key("metabolised slowly") + ", so it releases energy over a long time"),
                 ("Why are water and fluids so important in sport?",
                  "they keep the body " + key("hydrated") + " and balance electrolytes, preventing dehydration"))),
        tip("Right food, right time:", "a sportsperson needs plenty of carbohydrate for energy, protein for repair, and water to stay hydrated.")))
    s.append(card(3, "Food quality and adulteration", "171",
        answers((("Which authority ensures safe, quality food in India?",
                  "the " + key("Food Safety and Standards Authority of India (FSSAI)") + ", under the 2006 Act"),
                 ("Name the quality marks to look for on food.",
                  key("FSSAI, AGMARK") + " and " + key("ISI")),
                 ("What is food adulteration?",
                  "intentionally " + key("adding a low-grade ingredient") + " or removing a vital component of food"),
                 ("How can you tell if milk has water added?",
                  "a drop of pure milk flows " + key("slowly, leaving a white trail") + "; watered milk flows fast with no mark"))),
        tip("Check before you buy:", "read the label and look for the FSSAI, AGMARK or ISI mark to be sure of quality.")))
    s.append(card(4, "Food spoilage and preservation", "172",
        answers((("What are the three kinds of food by shelf life?",
                  key("perishable") + " (milk, meat), " + key("semi-perishable") + " (some fruits/vegetables) and " + key("non-perishable") + " (grains, sugar, oil)"),
                 ("Name the main food preservation methods.",
                  key("heat treatment, refrigeration/freezing, drying, preservatives") + " and " + key("radiation")),
                 ("What is used to preserve jams and pickles?",
                  key("sugar") + " preserves jams and jellies; " + key("salt, spices and oil") + " preserve pickles"))),
        tip("Keep food safe:", "preservation slows spoilage by cutting moisture, stopping microbes and controlling enzymes; FSSAI also sets safe pesticide-residue limits.")))
    s.append(card(5, "The Chapter 9 activities", "165",
        own("Activities 9.1-9.8 ask you to plan and record your own meals, compare meals, make a team diet plan, visit "
            "the market to judge food quality, test preserved foods, and survey people on food safety. The assessment "
            "also has a nutrition puzzle and your own notes. Do these with your class — your meal plans, surveys and "
            "notes are your own answers.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
# Safety Measures for Healthy Living (jehp110, real pages)
def ch10():
    s = []
    s.append(card(1, "Staying safe", "181",
        answers((("Name some safety gadgets used at work.",
                  key("helmets, gloves, aprons, face masks, insulating boots") + " and spectacles"),
                 ("Which mark should electrical gadgets carry?",
                  "the " + key("ISI mark") + " (government approved)"),
                 ("Should you touch an electric switch with wet hands?",
                  "no — " + key("never with moist hands") + ", and wear shoes or rubber slippers"))),
        tip("Prevent accidents:", "most injuries come from carelessness; the right gear and simple rules keep you safe.")))
    s.append(card(2, "First aid", "184",
        answers((("What is first aid?",
                  "the immediate, " + key("temporary care") + " given to an injured or sick person before professional help"),
                 ("What does the 'ABC' of first aid stand for?",
                  key("Airway, Breathing and Circulation")),
                 ("What is the first priority before giving first aid?",
                  "to " + key("maintain ABC") + " — clear the airway, check breathing and keep circulation going"))),
        tip("Help before the hospital:", "first aid reduces suffering and prevents an injury from getting worse.")))
    s.append(card(3, "CPR", "185",
        answers((("What is CPR, and when is it used?",
                  key("Cardio Pulmonary Resuscitation") + " — a life-saving measure when the heart and breathing have stopped"),
                 ("How soon must CPR be started?",
                  "within " + key("three minutes") + " of the heart stopping, or the brain is damaged"),
                 ("What is the ratio of chest compressions to breaths?",
                  key("30:2") + " (30 compressions to 2 breaths), about 100 per minute"))),
        tip("Act fast:", "quick chest compressions keep blood moving to the brain until medical help arrives.")))
    s.append(card(4, "Substance abuse", "188",
        answers((("What is substance abuse?",
                  "the " + key("non-medical use of a substance") + " that changes one's mental and physical state and harms health"),
                 ("What is addiction?",
                  "an " + key("extreme dependency") + " that forces a person to keep increasing the intake"),
                 ("Name some commonly abused substances.",
                  key("tobacco, alcohol, marijuana, opium") + " and solvents"),
                 ("How can you resist peer pressure to try them?",
                  "say " + key("‘No’ assertively") + ", make an excuse, or give reasons"))),
        tip("Choose health:", "life skills, correct information and good friends help young people stay away from substance abuse.")))
    s.append(card(5, "The Chapter 10 activities", "184",
        own("Activities 10.1-10.6 ask you to collect pictures of sports safety gear, list a first-aid box's items, "
            "practise CPR under your teacher, learn about common medicines, and discuss the case study and how a "
            "substance abuser's life is affected. Do these with your teacher — your lists, practice and discussions are "
            "your own answers.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
# Healthy Community Living (jehp111, real pages)
def ch11():
    s = []
    s.append(card(1, "Healthy community living", "193",
        answers((("What is a community?",
                  "a group of people living in a " + key("local area") + " who share common facilities"),
                 ("When is a community 'healthy'?",
                  "when its members " + key("work together") + " to maintain and improve resources and keep surroundings clean"),
                 ("Which village is Asia's cleanest?",
                  key("Mawlynnong") + " in Meghalaya (declared in 2003)"))),
        tip("Money is not everything:", "Mawlynnong shows that cooperation and good values, not high income alone, make healthy living.")))
    s.append(card(2, "Amenities and cleanliness", "196",
        answers((("Name some basic amenities a community needs.",
                  key("clean water, sanitation, garbage disposal, health care, electricity") + " and transport"),
                 ("What do stagnant water and open drains cause?",
                  "they " + key("breed mosquitoes") + " that spread malaria, dengue and chikungunya"),
                 ("What is the Swachh Bharat Abhiyan?",
                  "the " + key("Clean India campaign") + " for a clean, hygienic India"))),
        tip("Clean together:", "keeping homes and surroundings clean is everyone's shared responsibility.")))
    s.append(card(3, "Staying safe in an epidemic", "197",
        answers((("What is social distancing?",
                  "deliberately keeping " + key("physical space") + " (at least one metre) to avoid spreading illness"),
                 ("What is stigma?",
                  "treating a sick person as an " + key("outcaste") + " or blaming them, which causes stress"),
                 ("Why does stigma grow around a new disease?",
                  "because it is " + key("new and unknown") + ", causing fear made worse by rumours and fake news"))),
        tip("Support, don't blame:", "a sick person needs care and support, not blame, to recover and stay calm.")))
    s.append(card(4, "Camping and adventure", "200",
        answers((("What is camping?",
                  "an " + key("outdoor activity") + " where you leave familiar surroundings to spend nights at an outdoor site"),
                 ("What does camping develop?",
                  key("self-reliance, teamwork, co-existence") + " and organisational skills"),
                 ("Name some adventure sports.",
                  key("trekking, river rafting, mountaineering") + " and rock climbing"))),
        tip("Learn from nature:", "camping bonds us with nature and teaches the importance of living in a community.")))
    s.append(card(5, "The Chapter 11 activities", "193",
        own("Activities 11.1-11.3 ask you to discuss the three community pictures, survey your neighbourhood's "
            "amenities, and list the qualities built by camping activities. The assessment also asks for your vision of "
            "a healthy community and your own suggestions. Do these with your class — your surveys, suggestions and "
            "discussions are your own answers.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
# Social Health (jehp112, real pages)
def ch12():
    s = []
    s.append(card(1, "What is social health?", "205",
        answers((("What four parts make up health?",
                  key("physical, mental, emotional") + " and " + key("social") + " well-being"),
                 ("What is social health?",
                  "the ability to form " + key("satisfying interpersonal relationships") + " and adapt to social situations"),
                 ("Which four constitutional values relate to social health?",
                  key("Justice, Liberty, Equality") + " and " + key("Fraternity")))),
        tip("We are social beings:", "humans live in groups, so being socially healthy helps us live happily with others.")))
    s.append(card(2, "Life skills", "212",
        answers((("What are life skills?",
                  "abilities that help us relate to others and " + key("live happily in society")),
                 ("Name some life skills.",
                  key("empathy, self-awareness, effective communication, problem solving, decision making, critical thinking") + " and coping with stress"),
                 ("What is empathy?",
                  "the ability to " + key("understand another person's feelings")))),
        tip("Skills for life:", "life skills build self-esteem and confidence and help us live in harmony with others.")))
    s.append(card(3, "Who builds social health", "209",
        answers((("How do schools help social health?",
                  "they teach " + key("social skills, team spirit") + ", sports and healthy habits"),
                 ("How does the family help?",
                  "parents are " + key("role models") + " and a 'safety network' who guide children"),
                 ("How should technology and media be used?",
                  key("wisely") + " — avoid long hours on the mobile or TV, and check for fake news"))),
        tip("Example is best:", "children learn to be socially healthy when teachers and parents set the example themselves.")))
    s.append(card(4, "Myths about coronavirus", "205",
        answers((("Can you catch COVID-19 from a mosquito bite?",
                  "no — it spreads through " + key("droplets") + " from coughs and sneezes, not mosquitoes"),
                 ("Does eating raw garlic protect against the virus?",
                  "no — garlic is healthy but " + key("does not protect") + " against coronavirus"),
                 ("Do most people recover from COVID-19?",
                  "yes — about " + key("80 per cent") + " recover without special treatment"))),
        tip("Facts, not rumours:", "believe correct, scientific information, not myths and fake news about disease.")))
    s.append(card(5, "The Chapter 12 activities", "206",
        own("Activities 12.1-12.2 ask you to read the grandfather conversation and the justice/fraternity/equality "
            "situations and answer them, and the assessment asks you to define health terms, list life skills and write "
            "a short story. Do these in your own words with your class — your answers and story are your own.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Physical Education - Relation with other Subjects.pdf",
         title="Physical Education: Relationship with other Subjects",
         unit="Health and Physical Education &middot; Physical Education: Relationship with other Subjects", build=ch1),
    dict(number=2, file="02 - Effects of Physical Activities on Human Body.pdf",
         title="Effects of Physical Activities on Human Body",
         unit="Health and Physical Education &middot; Effects of Physical Activities on Human Body", build=ch2),
    dict(number=3, file="03 - Growth and Development during Adolescence.pdf",
         title="Growth and Development during Adolescence",
         unit="Health and Physical Education &middot; Growth and Development during Adolescence", build=ch3),
    dict(number=4, file="04 - Individual Games and Sports I.pdf",
         title="Individual Games and Sports I",
         unit="Health and Physical Education &middot; Individual Games and Sports I", build=ch4),
    dict(number=5, file="05 - Individual Games and Sports II.pdf",
         title="Individual Games and Sports II",
         unit="Health and Physical Education &middot; Individual Games and Sports II", build=ch5),
    dict(number=7, file="07 - Team Games and Sports II.pdf",
         title="Team Games and Sports II",
         unit="Health and Physical Education &middot; Team Games and Sports II", build=ch7),
    dict(number=9, file="09 - Dietary Considerations and Food Quality.pdf",
         title="Dietary Considerations and Food Quality",
         unit="Health and Physical Education &middot; Dietary Considerations and Food Quality", build=ch9),
    dict(number=10, file="10 - Safety Measures for Healthy Living.pdf",
         title="Safety Measures for Healthy Living",
         unit="Health and Physical Education &middot; Safety Measures for Healthy Living", build=ch10),
    dict(number=11, file="11 - Healthy Community Living.pdf",
         title="Healthy Community Living",
         unit="Health and Physical Education &middot; Healthy Community Living", build=ch11),
    dict(number=12, file="12 - Social Health.pdf",
         title="Social Health",
         unit="Health and Physical Education &middot; Social Health", build=ch12),
]

SOLUTIONS = CHAPTERS
