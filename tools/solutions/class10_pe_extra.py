"""Class 10 Health and Physical Education (English): notes for the Quick Summary
and Question Bank sheets.

Grounded entirely in the official NCERT Class 10 Health and Physical Education
chapter PDFs (jehp101-jehp112, Reprint 2026-27), which were downloaded with the
bundled certificate, validated as %PDF with the right page counts, and read page
by page (see class10_pe.py). This is a theory book, so the points and questions
cover the facts the book states — definitions, classifications, sport rules,
nutrition, first aid, community and social health — not the child's own activity
answers. No case study or literary line is reproduced.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Physical Education: Relationship with other Subjects
        teach="Physical education aims at the optimum development of a person — physical, mental and social — through "
              "guided physical activities. It is an integral part of total education, with four objectives: physical "
              "fitness, social efficiency, sports culture and mental efficiency. It also links with science, maths, "
              "geography, history and many other subjects.",
        points=[("\U0001F3C3", "Physical education develops a person physically, mentally and socially."),
                ("\U0001F3AF", "Its four objectives: physical fitness, social efficiency, sports culture, mental efficiency."),
                ("\U0001F9E0", "Play is spontaneous; games and sport add goals and agreed rules."),
                ("\U0001F4DA", "PE links with science, maths, geography, history and many subjects.")],
        words=[("\U0001F3C3", "fitness"), ("\U0001F91D", "cooperation"), ("\U0001F3AF", "objectives"), ("\U0001F9E0", "mental"),
               ("\U0001F3B2", "games"), ("\U0001F3C5", "sport"), ("\U0001F4DA", "science"), ("\U0001F30D", "culture")],
        remember="Physical education is an integral part of education — it builds the body, the mind and the good citizen.",
        pick=[("Physical education has four / seven objectives.", "four"),
              ("Play is spontaneous / rule-bound.", "spontaneous"),
              ("A person who takes part in a sport is an athlete / a referee.", "athlete"),
              ("Research shows sport reduces / does not reduce academic performance.", "does not reduce")],
        blanks=[("\U0001F3C3", "Physical education aims at the %s development of a person.", "optimum"),
                ("\U0001F3AF", "Physical fitness, social efficiency, sports culture and mental efficiency are the four %s of PE.", "objectives"),
                ("\U0001F9E0", "Both science and PE study the human %s.", "body"),
                ("\U0001F3B2", "An activity with players, a goal and set rules is a %s.", "game")],
        ask=[("What does physical education aim at?",
              "The <b>optimum development</b> of a person — physical, mental and social."),
             ("Name the four objectives of physical education.",
              "<b>Physical fitness, social efficiency, sports culture</b> and <b>mental efficiency</b>."),
             ("How is play different from sport?",
              "<b>Play</b> is spontaneous and for fun; <b>sport</b> is under agreed rules, for competition.")]),
    2: dict(  # Effects of Physical Activities on Human Body
        teach="This chapter looks at how physical activity affects the body's organ systems. Muscles join bones by "
              "tendons and bones join each other by ligaments, while energy comes from glucose and oxygen making ATP. "
              "Regular exercise enlarges and strengthens muscles, slows the resting heart rate, raises good cholesterol "
              "and protects the bones.",
        points=[("\U0001F9B4", "Muscles join bones by tendons; bones join bones by ligaments."),
                ("⚡", "Glucose and oxygen release energy as ATP."),
                ("❤️", "The four-chambered heart sends blood round twice — double circulation."),
                ("\U0001F4AA", "Regular exercise enlarges muscles and lowers the resting heart rate.")],
        words=[("\U0001F9B4", "bones"), ("\U0001F4AA", "muscles"), ("\U0001FAC1", "lungs"), ("❤️", "heart"),
               ("⚡", "ATP"), ("\U0001FA78", "blood"), ("\U0001F501", "circulation"), ("\U0001FAC0", "cardiac")],
        remember="Regular physical activity brings lasting, healthy changes to the muscles, heart, lungs and bones.",
        pick=[("Muscles are joined to bones by tendons / ligaments.", "tendons"),
              ("The heart has four / two chambers.", "four"),
              ("Regular exercise raises HDL / LDL, the good cholesterol.", "HDL"),
              ("Weight-bearing exercise protects against osteoporosis / anaemia.", "osteoporosis")],
        blanks=[("⚡", "Glucose and oxygen release energy in the form of %s.", "ATP"),
                ("❤️", "Blood passing through the heart twice in one circuit is called %s circulation.", "double"),
                ("\U0001F4AA", "With regular exercise, the resting heart rate %s.", "decreases"),
                ("\U0001FAC1", "The air inhaled and exhaled with maximum effort is the %s capacity.", "vital")],
        ask=[("How are muscles joined to bones?", "By <b>tendons</b> (bones join each other by <b>ligaments</b>)."),
             ("What is double circulation?", "Blood passing through the <b>heart twice</b> in one circuit."),
             ("Give two lasting effects of regular exercise.",
              "Any two: <b>bigger muscles, lower resting heart rate, more HDL, stronger bones</b>.")]),
    3: dict(  # Growth and Development during Adolescence
        teach="Adolescence, from about 10 to 19 years, begins with puberty when sex hormones become active — "
              "testosterone in boys, estrogen and progesterone in girls. The body grows fast, reaching adult height by "
              "about 14 to 18 years. These changes come at different times for different people, and simple checks like "
              "BMI and blood pressure show whether the body is healthy.",
        points=[("\U0001F9D2", "The human life cycle has seven stages; adolescence is 10 to 19 years."),
                ("\U0001F9EA", "Puberty activates sex hormones — testosterone, estrogen and progesterone."),
                ("\U0001F4CF", "Adult height is usually reached by about 14 to 18 years."),
                ("⚖️", "BMI and blood pressure are simple checks of health.")],
        words=[("\U0001F9D2", "adolescence"), ("\U0001F9EA", "hormones"), ("\U0001F4CF", "height"), ("⚖️", "BMI"),
               ("\U0001FA7A", "blood pressure"), ("\U0001F4C8", "growth spurt"), ("\U0001F31F", "puberty"), ("\U0001F60A", "identity")],
        remember="Everyone grows at their own pace during adolescence — there is nothing to worry about.",
        pick=[("Adolescence lasts from about 10 to 19 / 20 to 30 years.", "10 to 19"),
              ("The first menstruation is called menarche / menopause.", "menarche"),
              ("A wet dream causes / does not cause weakness.", "does not cause"),
              ("High blood pressure is called hypertension / hypotension.", "hypertension")],
        blanks=[("\U0001F9D2", "Adolescence begins with %s.", "puberty"),
                ("\U0001F4CF", "Adult height is usually reached by about 14 to 18 %s.", "years"),
                ("⚖️", "BMI uses a person's weight and %s.", "height"),
                ("\U0001FA7A", "The instrument that measures blood pressure is the %s.", "sphygmomanometer")],
        ask=[("When does adolescence occur, and what starts it?",
              "From about <b>10 to 19 years</b>, starting with <b>puberty</b>."),
             ("What is menarche?", "The <b>first menstruation</b>, usually at 12 to 13 years in India."),
             ("Does a wet dream cause weakness?", "<b>No</b> — it is a normal, natural process.")]),
    4: dict(  # Individual Games and Sports I — Track and Field
        teach="This chapter covers track and field (athletics), an individual sport. Track events are running races — "
              "sprints, middle and long distance, relays and hurdles. Field events are jumping (long jump, triple jump, "
              "high jump, pole vault) and throwing (shot put, discus, javelin, hammer). The combined events are the "
              "Decathlon for men and the Heptathlon for women.",
        points=[("\U0001F3C3", "Track events are running races; field events are jumps and throws."),
                ("\U0001F3C5", "Combined events: Decathlon (10 events, men), Heptathlon (7 events, women)."),
                ("\U0001F551", "A marathon is 42.195 km long."),
                ("\U0001F3AF", "The shot put is pushed from the shoulder with one arm.")],
        words=[("\U0001F3C3", "sprint"), ("\U0001F938", "long jump"), ("⬆️", "high jump"), ("\U0001F94F", "discus"),
               ("\U0001F3AF", "javelin"), ("\U0001F3C1", "relay"), ("\U0001F3C5", "athletics"), ("\U0001F551", "marathon")],
        remember="Athletics has track (running) events and field (jumping and throwing) events.",
        pick=[("Track events are running / throwing events.", "running"),
              ("The Decathlon for men has 10 / 7 events.", "10"),
              ("The triple jump is also called the hop-step-jump / sail jump.", "hop-step-jump"),
              ("The shot put is pushed from the shoulder / thrown overarm.", "pushed from the shoulder")],
        blanks=[("\U0001F551", "A marathon is %s km long.", "42.195"),
                ("\U0001F3C5", "The combined event for women is the %s.", "Heptathlon"),
                ("⬆️", "The modern high-jump technique is the Fosbury %s.", "Flop"),
                ("\U0001F3AF", "Shot put, discus, javelin and hammer are %s events.", "throwing")],
        ask=[("What are the two broad groups of athletics events?",
              "<b>Track (running)</b> events and <b>field (jumping and throwing)</b> events."),
             ("Name the four throwing events.", "<b>Shot put, discus, javelin</b> and <b>hammer throw</b>."),
             ("How long is a marathon?", "<b>42.195 km</b>.")]),
    5: dict(  # Individual Games and Sports II
        teach="This chapter covers more individual sports — Badminton, Gymnastics, Table Tennis, Tennis and Swimming. "
              "Each has its own court or apparatus, grips and rules. Badminton is played across a net; gymnastics needs "
              "strength and balance; table tennis is Ping-Pong played to 11 points; tennis uses love-15-30-40 scoring; "
              "and swimming has four competitive strokes.",
        points=[("\U0001F3F8", "Badminton is played as singles or doubles across a net."),
                ("\U0001F938", "Gymnastics needs strength, balance, coordination and flexibility."),
                ("\U0001F3D3", "Table tennis (Ping-Pong) is played to 11 points."),
                ("\U0001F3CA", "Swimming has four strokes: front crawl, back crawl, breaststroke, butterfly.")],
        words=[("\U0001F3F8", "badminton"), ("\U0001F938", "gymnastics"), ("\U0001F3D3", "table tennis"), ("\U0001F3BE", "tennis"),
               ("\U0001F3CA", "swimming"), ("✋", "grip"), ("\U0001F3C5", "balance"), ("\U0001F3C6", "Grand Slam")],
        remember="Each individual sport has its own court or apparatus, grips, strokes and rules.",
        pick=[("Table tennis is also called Ping-Pong / Pickleball.", "Ping-Pong"),
              ("In gymnastics, men compete in six / four events.", "six"),
              ("A tennis 40-40 tie is called deuce / love.", "deuce"),
              ("Swimming has four / three competitive strokes.", "four")],
        blanks=[("\U0001F3D3", "A game of table tennis is played up to %s points.", "11"),
                ("\U0001F3BE", "The oldest tennis tournament is %s.", "Wimbledon"),
                ("\U0001F3CA", "A swimming relay team has %s swimmers.", "four"),
                ("\U0001F938", "In gymnastics, women compete on floor, vault, uneven bars and the balance %s.", "beam")],
        ask=[("How many events do men and women compete in, in gymnastics?",
              "<b>Men in six</b> events, <b>women in four</b>."),
             ("Name the four competitive swimming strokes.",
              "<b>Front crawl, back crawl, breaststroke</b> and <b>butterfly</b>."),
             ("Name two of tennis's Grand Slam tournaments.",
              "Any two: <b>Wimbledon, US Open, Australian Open, French Open</b>.")]),
    7: dict(  # Team Games and Sports II
        teach="This chapter covers Kabaddi, Kho-Kho, Judo and Wrestling. Kabaddi is an Indian game of attack and "
              "defence where the raider chants 'Kabaddi' in one breath; Kho-Kho has chasers and runners; Judo means "
              "'the gentle way' and is won by an Ippon; and wrestling has two Olympic styles, Freestyle and "
              "Greco-Roman.",
        points=[("\U0001F93C", "Kabaddi is an Indian game of attack and defence; the raider chants 'Kabaddi'."),
                ("\U0001F3C3", "Kho-Kho has two sides — chasers and runners — on a 27 m by 16 m field."),
                ("\U0001F94B", "Judo means 'the gentle way'; a contest is won by an Ippon (10 points)."),
                ("\U0001F93C", "Wrestling has two Olympic styles: Freestyle and Greco-Roman.")],
        words=[("\U0001F93C", "kabaddi"), ("\U0001F3C3", "kho-kho"), ("\U0001F94B", "judo"), ("\U0001F93C", "wrestling"),
               ("\U0001F3C5", "Ippon"), ("\U0001F6E1️", "defence"), ("\U0001F3AF", "raid"), ("⚔️", "combat")],
        remember="Kabaddi, Kho-Kho, Judo and Wrestling each have their own skills, rules and playing area.",
        pick=[("In kabaddi the raider chants 'Kabaddi' while holding the breath / shouting loudly.", "holding the breath"),
              ("In kho-kho the two sides are chasers and runners / batters and bowlers.", "chasers and runners"),
              ("A judo contest is won by scoring an Ippon / a goal.", "an Ippon"),
              ("Greco-Roman wrestlers may not attack the legs / arms.", "legs")],
        blanks=[("\U0001F93C", "In kabaddi, a team has minimum 10 and maximum %s players.", "12"),
                ("\U0001F3C3", "A kho-kho team has 12 players, of whom %s take the field.", "9"),
                ("\U0001F94B", "In judo, 'ju' means %s.", "gentle"),
                ("\U0001F93C", "The two Olympic styles of wrestling are freestyle and %s.", "Greco-Roman")],
        ask=[("What does the raider do in kabaddi?",
              "Holds the breath and chants <b>'Kabaddi, Kabaddi'</b> while tagging opponents."),
             ("What are the two sides in kho-kho?", "The <b>chasers</b> and the <b>runners</b>."),
             ("What are the two Olympic styles of wrestling?", "<b>Freestyle</b> and <b>Greco-Roman</b>.")]),
    9: dict(  # Dietary Considerations and Food Quality
        teach="Dietary planning means making meal plans for good nutrition within the resources you have, keeping in "
              "mind age, gender, activity and more. Sportspersons need plenty of carbohydrate for energy, protein to "
              "repair muscles, and water to stay hydrated. Food quality is protected in India by the FSSAI, and "
              "spoilage is slowed by preservation.",
        points=[("\U0001F37D️", "Dietary planning makes healthy meals within available resources."),
                ("\U0001F35A", "Carbohydrates are the main energy source for sportspersons."),
                ("\U0001F6E1️", "FSSAI ensures safe food in India; look for FSSAI, AGMARK, ISI marks."),
                ("❄️", "Preservation (heat, cold, drying, preservatives, radiation) slows spoilage.")],
        words=[("\U0001F37D️", "diet"), ("\U0001F35A", "carbohydrate"), ("\U0001F357", "protein"), ("\U0001F9C8", "fat"),
               ("\U0001F4A7", "water"), ("\U0001F34E", "vitamins"), ("\U0001F6E1️", "FSSAI"), ("❄️", "preservation")],
        remember="Eat a balanced diet, and check the FSSAI, AGMARK or ISI mark for safe, good-quality food.",
        pick=[("The main source of energy for sportspersons is carbohydrate / fat.", "carbohydrate"),
              ("Protein is mainly used to build and repair muscles / store fat.", "build and repair muscles"),
              ("In India, safe food quality is ensured by FSSAI / FIFA.", "FSSAI"),
              ("Milk and meat are perishable / non-perishable foods.", "perishable")],
        blanks=[("\U0001F35A", "The main energy source for sportspersons is %s.", "carbohydrate"),
                ("\U0001F4A7", "To avoid dehydration, a sportsperson must drink enough %s.", "water"),
                ("\U0001F6E1️", "The food safety authority of India is the %s.", "FSSAI"),
                ("❄️", "Jams and jellies are preserved by %s.", "sugar")],
        ask=[("Which nutrient is the main source of energy for sportspersons?", "<b>Carbohydrates.</b>"),
             ("Which authority ensures safe, quality food in India?",
              "The <b>FSSAI</b> (Food Safety and Standards Authority of India)."),
             ("Name the three kinds of food by shelf life.",
              "<b>Perishable, semi-perishable</b> and <b>non-perishable</b>.")]),
    10: dict(  # Safety Measures for Healthy Living
        teach="Most accidents come from carelessness, so safety gear and simple rules matter. First aid is the "
              "immediate care given before professional help, following the ABC — Airway, Breathing, Circulation. CPR "
              "revives a stopped heart with chest compressions in a 30:2 ratio. Substance abuse is the harmful "
              "non-medical use of a substance, best resisted with life skills and a firm 'No'.",
        points=[("⛑️", "First aid is immediate care given before professional medical help."),
                ("\U0001F691", "First aid follows the ABC — Airway, Breathing, Circulation."),
                ("❤️", "CPR uses chest compressions and breaths in a 30 to 2 ratio."),
                ("\U0001F6AB", "Substance abuse harms health; resist peer pressure by saying 'No'.")],
        words=[("⛑️", "first aid"), ("\U0001F691", "ambulance"), ("❤️", "CPR"), ("\U0001F6E1️", "safety"),
               ("⚡", "electricity"), ("\U0001F48A", "medicine"), ("\U0001F6AC", "tobacco"), ("\U0001F6AB", "say no")],
        remember="First aid and CPR save lives; say a firm 'No' to substance abuse.",
        pick=[("First aid is given before / after professional medical help arrives.", "before"),
              ("The ABC of first aid stands for Airway, Breathing, Circulation / Arm, Back, Chest.", "Airway, Breathing, Circulation"),
              ("The CPR compression-to-breath ratio is 30 to 2 / 15 to 1.", "30 to 2"),
              ("Electrical gadgets should carry the ISI / FSSAI mark.", "ISI")],
        blanks=[("⛑️", "First aid is the immediate, %s care given before professional help.", "temporary"),
                ("❤️", "CPR stands for Cardio Pulmonary %s.", "Resuscitation"),
                ("\U0001F6AB", "Extreme dependency on a substance is called %s.", "addiction"),
                ("⚡", "Never touch an electric switch with %s hands.", "wet")],
        ask=[("What is first aid?",
              "The immediate, <b>temporary care</b> given to an injured person before professional help."),
             ("What does the ABC of first aid stand for?", "<b>Airway, Breathing and Circulation.</b>"),
             ("What is substance abuse?",
              "The <b>non-medical use</b> of a substance that harms the mind, body and health.")]),
    11: dict(  # Healthy Community Living
        teach="A community is a group of people in a local area who share facilities. A healthy community works "
              "together to keep its surroundings clean and use resources well. Clean water, sanitation and garbage "
              "disposal prevent disease, while stagnant water breeds mosquitoes. The Swachh Bharat Abhiyan is the Clean "
              "India campaign, and camping helps build values of cooperative living.",
        points=[("\U0001F3D8️", "A community shares common facilities and works together for cleanliness."),
                ("\U0001F6B0", "Clean water, sanitation and garbage disposal prevent disease."),
                ("\U0001F9F9", "Swachh Bharat Abhiyan is the Clean India campaign."),
                ("⛺", "Camping builds self-reliance, teamwork and co-existence.")],
        words=[("\U0001F3D8️", "community"), ("\U0001F6B0", "water"), ("\U0001F9F9", "cleanliness"), ("\U0001F5D1️", "garbage"),
               ("\U0001F99F", "mosquito"), ("⛺", "camping"), ("\U0001F9D7", "adventure"), ("\U0001F91D", "cooperation")],
        remember="A healthy community comes from cooperation, cleanliness and sharing resources well.",
        pick=[("Asia's cleanest village is Mawlynnong / Riwai.", "Mawlynnong"),
              ("Stagnant water breeds mosquitoes / fish.", "mosquitoes"),
              ("Social distancing means keeping at least one metre / ten metres apart.", "one metre"),
              ("Camping is an indoor / outdoor activity.", "outdoor")],
        blanks=[("\U0001F3D8️", "Asia's cleanest village is %s in Meghalaya.", "Mawlynnong"),
                ("\U0001F9F9", "The Clean India campaign is the %s Bharat Abhiyan.", "Swachh"),
                ("\U0001F99F", "Stagnant water and open drains breed %s.", "mosquitoes"),
                ("⛺", "Trekking, rafting and rock climbing are %s sports.", "adventure")],
        ask=[("What is a community?", "A group of people in a <b>local area</b> who share common facilities."),
             ("What do stagnant water and open drains cause?",
              "They <b>breed mosquitoes</b> that spread malaria, dengue and chikungunya."),
             ("What does camping develop?", "<b>Self-reliance, teamwork</b> and co-existence.")]),
    12: dict(  # Social Health
        teach="Health has four parts — physical, mental, emotional and social. Social health is the ability to form "
              "satisfying relationships and adapt to social situations, linked to the constitutional values of Justice, "
              "Liberty, Equality and Fraternity. Life skills like empathy and communication build it, and schools, "
              "family and wise use of media all help.",
        points=[("\U0001F91D", "Social health is the ability to form satisfying relationships."),
                ("⚖️", "It links to Justice, Liberty, Equality and Fraternity."),
                ("\U0001F9E0", "Life skills like empathy and communication build social health."),
                ("\U0001F3EB", "Schools, family and wise media use all help social health.")],
        words=[("\U0001F91D", "social health"), ("❤️", "empathy"), ("\U0001F5E3️", "communication"), ("\U0001F9E0", "self-awareness"),
               ("⚖️", "justice"), ("\U0001F46A", "family"), ("\U0001F3EB", "school"), ("\U0001F917", "fraternity")],
        remember="Social health is the ability to form happy, lasting relationships with others.",
        pick=[("Social health is about relationships / money.", "relationships"),
              ("Empathy means understanding another's feelings / winning an argument.", "understanding another's feelings"),
              ("The four constitutional values include Justice and Fraternity / Victory.", "Fraternity"),
              ("You can / cannot catch COVID-19 from a mosquito bite.", "cannot")],
        blanks=[("\U0001F91D", "Social health is the ability to form satisfying %s relationships.", "interpersonal"),
                ("❤️", "Understanding another person's feelings is called %s.", "empathy"),
                ("⚖️", "Justice, Liberty, Equality and %s are four constitutional values.", "Fraternity"),
                ("\U0001F46A", "Parents are role models and a safety %s for children.", "network")],
        ask=[("What are the four parts of health?", "<b>Physical, mental, emotional</b> and <b>social</b> well-being."),
             ("What is social health?",
              "The ability to form <b>satisfying relationships</b> and adapt to social situations."),
             ("Can you catch COVID-19 from a mosquito bite?",
              "<b>No</b> — it spreads through droplets from coughs and sneezes.")]),
}

SUMMARY, QBANK = sheets("class10_pe", DATA, "en")
