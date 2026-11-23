"""Class 6 Khel Yatra (Physical Education and Well Being, English): notes for the
Quick Summary and Question Bank sheets.

Grounded in the official NCERT Yoga PDF (feky105, Reprint 2026-27) for Unit 5, and
in that same book's Assessment (Units 1–4) and Annexure (fitness tests) pages for
Units 1–4 (the four chapter PDFs would not download from NCERT during authoring —
see class6_pe.py). Khel Yatra is an activity book, so the points and questions
cover the facts the book states (fitness tests, sport skills, yoga limbs and
asanas), not the child's own do-it answers.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Importance of Physical Education and Well-being
        teach="Unit 1 is about why physical education matters and how to feel good in body and mind. We learn to "
              "stay calm, play safely, care for our teammates, and identify and speak up against bullying and "
              "harassment.",
        points=[("🏃", "Physical education looks after both our body and our mind."),
                ("😌", "The best response in a tough moment is to stay calm and help others calm down."),
                ("🛟", "Games should be safe — if a game is not safe, we change it."),
                ("🙋", "We identify bullying and harassment, and speak up or report it.")],
        words=[("💪", "fitness"), ("❤️", "health"), ("😌", "calm"), ("🛟", "safety"),
               ("🤝", "teamwork"), ("🫂", "caring"), ("🚫", "bullying"), ("🙏", "respect")],
        remember="Physical education keeps us fit, calm, safe and caring.",
        pick=[("Physical education looks after our body only / body and mind.", "body and mind"),
              ("The best way to handle anger in a game is to stay calm / shout.", "stay calm"),
              ("If a game is not safe we change it / ignore it.", "change it"),
              ("When we see bullying we should speak up / stay quiet.", "speak up")],
        blanks=[("😌", "The best response in a game is to stay %s.", "calm"),
                ("🛟", "If a game is not safe, we %s it to make it safe.", "change"),
                ("🤝", "We enjoy games more when we play in a %s.", "group"),
                ("🙋", "When harassment happens, we should %s it.", "report")],
        ask=[("Why does physical education matter?",
              "It keeps our <b>body and mind</b> healthy and helps us play well with others."),
             ("What should you do if you see bullying?", "<b>Identify</b> it and <b>speak up</b> when it happens."),
             ("How should the games on the ground be?", "<b>Safe</b> — and if a game is not safe, we change it.")]),
    2: dict(  # Motor Fitness
        teach="Unit 2 is about motor fitness. We test and improve agility, cardiovascular endurance, strength and "
              "muscular endurance, flexibility and speed, and we set goals and retest to see our progress.",
        points=[("⚡", "Agility is tested with the T-Test."),
                ("❤️", "Cardiovascular endurance is tested with the 600 m Run/Walk or the step test."),
                ("💪", "Strength is tested with push-ups, squats and the plank hold."),
                ("🏃", "Speed is tested with the 50 metre sprint.")],
        words=[("⚡", "agility"), ("❤️", "endurance"), ("💪", "strength"), ("🤸", "flexibility"),
               ("🏃", "speed"), ("🥇", "sprint"), ("🧘", "plank"), ("🎯", "goal")],
        remember="The five fitness parts are agility, endurance, strength, flexibility and speed.",
        pick=[("Agility is tested with the T-Test / sit-and-reach.", "T-Test"),
              ("Push-ups test upper body / lower body strength.", "upper body"),
              ("In the step test, a lower / higher heart rate is better.", "lower"),
              ("The sit-and-reach test measures flexibility / speed.", "flexibility")],
        blanks=[("⚡", "Agility is measured with the %s-Test.", "T"),
                ("🏃", "Speed is measured with the 50 metre %s.", "sprint"),
                ("💪", "The plank hold tests the %s muscles.", "core"),
                ("🎯", "We record a baseline, set a %s and retest.", "goal")],
        ask=[("Name the five parts of motor fitness.",
              "<b>Agility, cardiovascular endurance, strength and muscular endurance, flexibility and speed.</b>"),
             ("What does the T-Test measure?", "<b>Agility</b>, speed and body control."),
             ("How do you know your fitness has improved?", "By comparing your <b>retest</b> result with your baseline.")]),
    3: dict(  # Fundamental Skills of Kho-Kho
        teach="Unit 3 teaches the fundamental skills of Kho-Kho, a fast team game of chase. We learn sitting, "
              "giving Kho, chasing, dodging, zig-zag running and pole turns, building speed and agility.",
        points=[("🏃", "Kho-Kho is a fast team game of chase."),
                ("👏", "A chaser gives 'Kho' by touching a seated teammate and shouting 'Kho'."),
                ("↔️", "Dodging and zig-zag running help a runner escape."),
                ("🎯", "A pole turn is a sharp turn taken at the pole.")],
        words=[("🤸", "kho-kho"), ("🏃", "chaser"), ("🏃‍♀️", "runner"), ("↩️", "dodge"),
               ("🎯", "pole"), ("🧎", "sit"), ("⚡", "agility"), ("💨", "speed")],
        remember="In Kho-Kho you shout 'Kho' to pass on the chase.",
        pick=[("A chaser passes the chase by shouting Kho / Goal.", "Kho"),
              ("Dodging means changing direction quickly / standing still.", "changing direction quickly"),
              ("A pole turn is taken at the pole / net.", "pole"),
              ("Kho-Kho builds agility / sleep.", "agility")],
        blanks=[("👏", "A chaser gives '%s' to pass on the chase.", "Kho"),
                ("↔️", "Running in a zig-zag path helps the runner to %s the chaser.", "escape"),
                ("🎯", "A sharp turn taken at the pole is a pole %s.", "turn"),
                ("⚡", "Kho-Kho builds speed and %s.", "agility")],
        ask=[("How does a chaser give Kho?", "By touching a seated teammate from behind and shouting <b>'Kho'</b>."),
             ("What is dodging?", "Changing direction <b>quickly</b> to escape the chaser."),
             ("Name two Kho-Kho skills.", "Any two of <b>sitting, giving Kho, dodging, zig-zag running, pole turn</b>.")]),
    4: dict(  # Fundamental Skills of Handball
        teach="Unit 4 teaches the fundamental skills of handball, a fast team game where you shoot the ball into "
              "the goal. We learn passing, catching, dribbling, shooting, blocking and goalkeeping.",
        points=[("🤾", "Handball is a fast team game; the aim is to shoot the ball into the goal."),
                ("🙌", "You pass by throwing and catch with both hands."),
                ("⛹️", "Dribbling means bouncing the ball while you move."),
                ("🥅", "The goalkeeper defends the goal and blocking stops a pass or shot.")],
        words=[("🤾", "handball"), ("🙌", "pass"), ("🧤", "catch"), ("⛹️", "dribble"),
               ("🎯", "shoot"), ("🛑", "block"), ("🥅", "goal"), ("🧍", "goalkeeper")],
        remember="In handball you pass, dribble and shoot the ball into the goal.",
        pick=[("You catch the ball with one hand / both hands.", "both hands"),
              ("Dribbling means bouncing / kicking the ball.", "bouncing"),
              ("You score by shooting into the goal / out of bounds.", "goal"),
              ("The goalkeeper defends the goal / attacks.", "defends the goal")],
        blanks=[("🙌", "You pass the ball by %sing it to a teammate.", "throw"),
                ("⛹️", "Dribbling means %s the ball while moving.", "bouncing"),
                ("🎯", "You score a goal by %sing the ball at the goal.", "shoot"),
                ("🥅", "The %s defends the goal.", "goalkeeper")],
        ask=[("How do you catch the ball in handball?", "With <b>both hands</b>, bringing it in softly."),
             ("What is dribbling?", "Moving with the ball by <b>bouncing</b> it with one hand."),
             ("What is the goalkeeper's job?", "To <b>defend the goal</b> and stop the ball going in.")]),
    5: dict(  # Yoga
        teach="Unit 5 is about Yoga. We learn what Yoga is and its history, the eight limbs of Ashtanga Yoga, the "
              "Yamas and Niyamas, asanas, pranayama, and focusing the mind through Dharana, Dhyana and playful "
              "Krida Yoga.",
        points=[("🧘", "Yoga is the science of healthy and happy living."),
                ("8️⃣", "Ashtanga Yoga has eight limbs, beginning with Yama and Niyama."),
                ("🤸", "We practise asanas like Padmasana and Bhujangasana on an empty stomach."),
                ("🌬️", "Pranayama is breath control; Dhyana is meditation.")],
        words=[("🧘", "yoga"), ("🤸", "asana"), ("🌬️", "pranayama"), ("💨", "breath"),
               ("🤝", "yama"), ("✨", "niyama"), ("🪷", "meditation"), ("⚖️", "balance")],
        remember="The word Yoga means 'to unite' body, mind and inner self.",
        pick=[("The word 'yuj' means to unite / to run.", "to unite"),
              ("Ashtanga Yoga has eight / five limbs.", "eight"),
              ("Asteya means non-stealing / stealing.", "non-stealing"),
              ("Pranayama means breath control / meals.", "breath control")],
        blanks=[("🧘", "Yoga is the science of healthy and %s living.", "happy"),
                ("8️⃣", "Ashtanga Yoga has %s limbs.", "eight"),
                ("🤸", "Asanas should be done on an %s stomach.", "empty"),
                ("🌬️", "%s is the control of our breath.", "Pranayama")],
        ask=[("What does the word Yoga mean?",
              "It comes from <b>'yuj'</b>, meaning <b>to unite</b> body, mind and inner self."),
             ("Name the eight limbs of Ashtanga Yoga.",
              "<b>Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi.</b>"),
             ("Name two asanas you learn in this grade.",
              "Any two of <b>Ardhakaticakrasana, Padmasana, Bhujangasana, Shalabhasana, Uttanapadasana</b>.")]),
}

SUMMARY, QBANK = sheets("class6_pe", DATA, "en")
