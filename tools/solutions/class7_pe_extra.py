"""Class 7 Khel Yatra (Physical Education and Well Being, English): notes for the
Quick Summary and Question Bank sheets.

Grounded in the official NCERT Yoga PDF (geky106, Reprint 2026-27) for Unit 6, and
— because the five other chapter PDFs (geky101–geky105) would NOT download during
authoring (load-shedding 302, see class7_pe.py) — in the Suggestive Session Plan
printed inside that same Yoga PDF (which names every Unit 1–5 activity and sport
skill) plus standard physical/motor-fitness and sport facts for Units 1–5. Khel
Yatra is an activity book, so the points and questions cover the facts the book
states (fitness, sport skills, yoga limbs and asanas), not the child's own do-it
answers. Units 1–5 are FLAGGED for the reviewer (see class7_pe.py).
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Foundational Basis of Physical Education and Well-being
        teach="Unit 1 is about the foundation of physical education and well-being — why moving and playing matter "
              "and how to feel good in body and mind. We learn to play safely and fairly, stay calm, and identify and "
              "speak up against bullying and harassment.",
        points=[("🧠", "Physical education looks after our whole self — body and mind."),
                ("😊", "Well-being means feeling good and healthy in body, mind, emotions and friendships."),
                ("🛟", "Games should be safe and fair for everyone."),
                ("🙋", "We identify bullying and harassment, speak up and report it.")],
        words=[("🏃", "fitness"), ("❤️", "health"), ("😌", "calm"), ("🛟", "safety"),
               ("🤝", "fair play"), ("🫂", "caring"), ("🚫", "bullying"), ("🙏", "respect")],
        remember="Physical education keeps us fit, calm, safe, fair and caring.",
        pick=[("Physical education looks after the body only / body and mind.", "body and mind"),
              ("Games on the ground should be safe / unsafe.", "safe"),
              ("The best way to handle a tough moment is to stay calm / shout.", "stay calm"),
              ("When we see bullying we should speak up / stay quiet.", "speak up")],
        blanks=[("😊", "Well-being means feeling good in body and %s.", "mind"),
                ("🛟", "Games should be safe and %s for everyone.", "fair"),
                ("🙋", "When harassment happens, we should %s it.", "report"),
                ("😌", "The best response in a game is to stay %s.", "calm")],
        ask=[("What does physical education look after?",
              "Our whole self — both the <b>body and the mind</b>."),
             ("What should you do if you see bullying?", "<b>Identify</b> it and <b>speak up</b> — tell a trusted adult."),
             ("How should games on the ground be?", "<b>Safe and fair</b> for everyone.")]),
    2: dict(  # Physical and Motor Fitness
        teach="Unit 2 is about physical and motor fitness. Physical (health-related) fitness keeps the body healthy "
              "— endurance, strength, flexibility and body composition. Motor (skill-related) fitness helps us move "
              "and play well — speed, agility, balance and coordination. Good food keeps us fit too.",
        points=[("❤️", "Physical (health-related) fitness keeps the body healthy."),
                ("⚡", "Motor (skill-related) fitness helps us move and play skilfully."),
                ("💪", "Health-related parts: endurance, strength, flexibility, body composition."),
                ("🤸", "Skill-related parts: speed, agility, balance and coordination.")],
        words=[("❤️", "endurance"), ("💪", "strength"), ("🤸", "flexibility"), ("⚡", "agility"),
               ("🏃", "speed"), ("⚖️", "balance"), ("🤝", "coordination"), ("🥗", "nutrition")],
        remember="Fitness has two sides: health-related and skill-related.",
        pick=[("Cardiovascular endurance is the stamina of the heart and lungs / arms.", "heart and lungs"),
              ("Agility is changing direction quickly / standing still.", "changing direction quickly"),
              ("Flexibility is how far joints and muscles stretch / how fast you run.", "how far joints and muscles stretch"),
              ("Speed is a health-related / skill-related part of fitness.", "skill-related")],
        blanks=[("❤️", "The stamina of the heart and lungs is cardiovascular %s.", "endurance"),
                ("⚡", "Changing direction quickly and under control is %s.", "agility"),
                ("⚖️", "Staying steady, still or moving, is %s.", "balance"),
                ("🥗", "Good food gives the body %s to be fit.", "energy")],
        ask=[("What are the two kinds of fitness?",
              "<b>Physical (health-related)</b> fitness and <b>motor (skill-related)</b> fitness."),
             ("Name two parts of skill-related fitness.", "Any two of <b>speed, agility, balance, coordination</b>."),
             ("Why do we need good food?", "It gives the body <b>energy</b> to move, play and grow.")]),
    3: dict(  # Fundamental Skills of Sports — Badminton
        teach="Unit 3 teaches the fundamental skills of badminton, a racket game where you hit a shuttle over the "
              "net. We learn the forehand and backhand grip, the air toss, footwork, serves, lifts, drives, and the "
              "overhead clear and drop.",
        points=[("🏸", "Badminton is played by hitting a shuttle over the net with a racket."),
                ("✋", "Use the forehand (shake-hands) grip and backhand (thumb-up) grip."),
                ("🎯", "A high serve goes deep; a low serve drops just over the net."),
                ("💥", "The overhead clear goes high to the back; the drop falls gently over the net.")],
        words=[("🏸", "badminton"), ("🪶", "shuttle"), ("✋", "grip"), ("🎯", "serve"),
               ("⬆️", "lift"), ("💨", "drive"), ("🔝", "clear"), ("🦶", "footwork")],
        remember="Badminton skills start with the correct grip.",
        pick=[("A forehand uses the shake-hands / thumb-up grip.", "shake-hands"),
              ("A high serve goes deep / just over the net.", "deep"),
              ("A drive is a flat, fast / high, slow stroke.", "flat, fast"),
              ("The overhead clear sends the shuttle to the back / front.", "back")],
        blanks=[("✋", "A backhand uses the %s-up grip.", "thumb"),
                ("🎯", "A low serve drops just over the %s.", "net"),
                ("🔝", "The overhead %s sends the shuttle high to the back.", "clear"),
                ("🪶", "In badminton we hit a %s over the net.", "shuttle")],
        ask=[("Name the two grips in badminton.", "The <b>forehand (shake-hands)</b> and <b>backhand (thumb-up)</b> grips."),
             ("What is a drive?", "A <b>flat, fast</b> stroke that travels straight over the net."),
             ("What is the difference between a clear and a drop?",
              "The <b>clear</b> goes high to the back; the <b>drop</b> falls gently just over the net.")]),
    4: dict(  # Fundamental Skills of Sports — Football
        teach="Unit 4 teaches the fundamental skills of football, a team game where you score by putting the ball "
              "into the goal. We learn kicking and passing with the inside of the foot, receiving and trapping, "
              "dribbling, feinting, interception, tackling and goalkeeping.",
        points=[("⚽", "In football you score by putting the ball into the goal."),
                ("🦶", "Pass accurately with the inside of the foot."),
                ("🛑", "Trap the ball with the sole (step trapping) to control it."),
                ("🧤", "Interception, tackling and goalkeeping stop the other team.")],
        words=[("⚽", "football"), ("🦶", "pass"), ("🛑", "trap"), ("⛹️", "dribble"),
               ("🎭", "feint"), ("✂️", "interception"), ("🥅", "goal"), ("🧤", "goalkeeper")],
        remember="In football you pass, dribble and shoot the ball into the goal.",
        pick=[("The most accurate short pass uses the inside / outside of the foot.", "inside"),
              ("Step trapping uses the sole / head to stop the ball.", "sole"),
              ("Dribbling means moving with close control / kicking it away.", "moving with close control"),
              ("A feint is a fake move / a real shot.", "fake move")],
        blanks=[("🦶", "An accurate short pass uses the %s of the foot.", "inside"),
                ("⛹️", "Dribbling means moving with the ball under close %s.", "control"),
                ("✂️", "Cutting off the other team's pass is %s.", "interception"),
                ("🥅", "The goalkeeper defends the %s.", "goal")],
        ask=[("How do you make an accurate short pass?", "With the <b>inside of the foot</b>."),
             ("What is feinting?", "A <b>fake move</b> of the body to get past an opponent."),
             ("What is the goalkeeper's job?", "To <b>defend the goal</b> and stop the ball going in.")]),
    5: dict(  # Fundamental Skills of Sports — Kabaddi
        teach="Unit 5 teaches the fundamental skills of kabaddi. A raider enters the other half to touch defenders "
              "and return, using raiding foot work, hand touch, toe touch and kick. Defenders stop the raider with "
              "holds — ankle, thigh, knee, wrist, waist and the team chain-hold.",
        points=[("🤼", "A raider touches a defender and returns to score; defenders try to stop them."),
                ("👣", "Raiding skills: foot work, hand touch, toe touch and kick."),
                ("🤟", "Holds: ankle, thigh, knee, wrist and waist holds."),
                ("🔗", "The chain-hold is defenders linking together as a team.")],
        words=[("🤼", "kabaddi"), ("🏃", "raider"), ("🛡️", "defender"), ("✋", "hand touch"),
               ("🦶", "toe touch"), ("🤟", "hold"), ("🔗", "chain"), ("🤝", "teamwork")],
        remember="A raider touches and returns; defenders hold to stop the raider.",
        pick=[("A raider must touch a defender and return / stay in the other half.", "return"),
              ("A hand touch uses the hand / the head.", "hand"),
              ("Ankle, thigh and knee holds are used by defenders / raiders.", "defenders"),
              ("A chain-hold needs teamwork / one player alone.", "teamwork")],
        blanks=[("👣", "Quick foot movement that lets the raider dart in is raiding foot %s.", "work"),
                ("✋", "Touching a defender with the hand is a hand %s.", "touch"),
                ("🤟", "Grips on the raider's ankle, thigh or knee are called %s.", "holds"),
                ("🔗", "Defenders linking together to trap the raider is a %s-hold.", "chain")],
        ask=[("How does a raider score a point?", "By <b>touching a defender</b> and crossing back over the line."),
             ("Name two raiding skills.", "Any two of <b>raiding foot work, hand touch, toe touch, kick</b>."),
             ("What is a chain-hold?", "Defenders <b>linking together</b> to trap the raider as a team.")]),
    6: dict(  # Yoga
        teach="Unit 6 is about Yoga. We learn Yoga for daily life and the Pancha Kosha (five sheaths), the eight "
              "limbs of Ashtanga Yoga, the Yamas and Niyamas, warm-ups and Surya Namaskara, asanas, pranayama, and "
              "focusing the mind through Pratyahara, Dharana, Dhyana and playful Krida Yoga.",
        points=[("🧘", "The word Yoga means to join or unite body, mind and inner self."),
                ("🧅", "The Pancha Kosha are five sheaths: physical, energy, mind, wisdom and bliss."),
                ("8️⃣", "Ashtanga Yoga has eight limbs, from Yama and Niyama to Samadhi."),
                ("🌬️", "Pranayama is breath control; Dhyana is meditation.")],
        words=[("🧘", "yoga"), ("🤸", "asana"), ("🌬️", "pranayama"), ("🤝", "yama"),
               ("✨", "niyama"), ("☀️", "surya namaskara"), ("🪷", "meditation"), ("⚖️", "balance")],
        remember="The word Yoga means 'to unite' body, mind and inner self.",
        pick=[("The word 'Yuj' means to unite / to run.", "to unite"),
              ("Ashtanga Yoga has eight / five limbs.", "eight"),
              ("Asteya means non-stealing / stealing.", "non-stealing"),
              ("Asanas should be done on an empty / full stomach.", "empty")],
        blanks=[("🧘", "The word Yoga means to join or %s.", "unite"),
                ("8️⃣", "Ashtanga Yoga has %s limbs.", "eight"),
                ("🤸", "Asanas should be done on an %s stomach.", "empty"),
                ("🌬️", "%s is the control of our breath.", "Pranayama")],
        ask=[("What does the word Yoga mean?",
              "It comes from <b>'Yuj'</b>, meaning <b>to join or unite</b> body, mind and inner self."),
             ("Name the eight limbs of Ashtanga Yoga.",
              "<b>Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi.</b>"),
             ("Name two asanas you learn in this grade.",
              "Any two of <b>Utkatasana, Gomukhasana, Sarala Dhanurasana, Sarvangasana, Matsyasana</b>.")]),
}

SUMMARY, QBANK = sheets("class7_pe", DATA, "en")
