"""Class 5 Khel Yoga (Physical Education and Well Being, English): notes for the
Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (eeky101–eeky103, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask.
Khel Yoga is an activity book, so the points and questions cover the facts the
book states (skills, game rules, body facts, yoga paths, limbs and asanas),
not the child's own do-it answers.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Basic Motor Movements
        teach="Unit 1 continues our work on the basic motor movements. We practise the five key skills — "
              "throwing, catching, kicking, receiving and striking — through many fun games, and we learn how "
              "gross and fine motor skills help us in sport and in daily life.",
        points=[("🤾", "There are five key motor movements: throwing, catching, kicking, receiving and striking."),
                ("💪", "Gross motor skills use our large muscles for big movements."),
                ("✍️", "Fine motor skills use the small muscles of the hands and fingers."),
                ("🎯", "We practise each skill through games using balls of many shapes and sizes.")],
        words=[("🤾", "throw"), ("🧤", "catch"), ("🦵", "kick"), ("🤲", "receive"),
               ("🏏", "strike"), ("💪", "muscle"), ("⚖️", "balance"), ("🦴", "bones")],
        remember="The five skills are throw, catch, kick, receive and strike.",
        pick=[("Throwing and catching are done mainly with our feet / hands.", "hands"),
              ("Kicking uses our feet / hands.", "feet"),
              ("The human body has 206 / 106 bones.", "206"),
              ("Gross motor skills use large / small muscles.", "large")],
        blanks=[("🦴", "The human body has %s bones.", "206"),
                ("🧤", "To catch a ball we form a %s with our hands.", "cup"),
                ("🦵", "In football we %s the ball with our feet.", "kick"),
                ("🎯", "We keep our %s on the ball while catching.", "eyes")],
        ask=[("Name the five basic motor movements.", "<b>Throwing, catching, kicking, receiving and striking.</b>"),
             ("How do we catch a ball safely?", "By forming a <b>cup</b> with our hands and bringing them back softly."),
             ("How many bones does the human body have?", "<b>206</b> bones.")]),
    2: dict(  # Our Games (Local and Traditional Games)
        teach="Unit 2 is about the local and traditional games played across our country. We learn to play "
              "games like Nadan Panthu Kali, Kabaddi and Jodi Baki, build strength, agility and teamwork, and "
              "connect with our heritage while being kind to one another.",
        points=[("🪢", "Every region of India has its own traditional games."),
                ("🤝", "These games build strength, agility, teamwork and kindness."),
                ("🏛️", "Traditional games connect us with our heritage."),
                ("🗣️", "In Kabaddi the attacker chants without taking a breath.")],
        words=[("🎮", "game"), ("👥", "team"), ("⭕", "circle"), ("🏃", "chase"),
               ("⚡", "agility"), ("💪", "strength"), ("🤼", "kabaddi"), ("🏛️", "heritage")],
        remember="Traditional games build fitness and connect us with our heritage.",
        pick=[("Traditional games connect us with our heritage / homework.", "heritage"),
              ("Agility means moving in different directions / one direction quickly.", "different directions"),
              ("In Kabaddi you chant without taking a breath / loudly.", "without taking a breath"),
              ("Pushing needs leg strength along with arm / neck strength.", "arm")],
        blanks=[("🏛️", "Traditional games connect us with our %s.", "heritage"),
                ("⚡", "Moving fast in different directions is called %s.", "agility"),
                ("🗣️", "In Kabaddi the attacker must chant without taking a %s.", "breath"),
                ("🔢", "In Jodi Baki, if '3' is called the students make groups of %s.", "three")],
        ask=[("What are the three throws in Nadan Panthu Kali?", "<b>Otta, Petta and Pidiyan.</b>"),
             ("What must a Kabaddi attacker do while raiding?", "Chant <b>'Kabaddi-Kabaddi'</b> without taking a breath."),
             ("What is agility?", "Covering distance in <b>different directions</b> in a given time.")]),
    3: dict(  # Yoga (Yoga for Daily Life, Yoga Sadhana)
        teach="Unit 3 is about yoga. In Yoga for Daily Life we learn the three paths of yoga and the eight limbs "
              "of Ashtanga Yoga, and values like Asteya and Swadhyaya. In Yoga Sadhana we practise warm-ups, "
              "asanas, pranayama, mudras, a cleansing kriya and playful Krida Yoga.",
        points=[("🧘", "Yoga keeps the body healthy and the mind peaceful."),
                ("🛤️", "The three paths are Karma, Jnana and Bhakti Yoga."),
                ("8️⃣", "Ashtanga Yoga has eight limbs, starting with Yama and Niyama."),
                ("🌬️", "Pranayama means regulating our breath to calm the mind.")],
        words=[("🧘", "yoga"), ("🤸", "asana"), ("🌬️", "pranayama"), ("💨", "breath"),
               ("🙏", "mudra"), ("⚖️", "balance"), ("🌀", "flexibility"), ("🪷", "meditation")],
        remember="Every action done with awareness and joy becomes yoga.",
        pick=[("Karma Yoga is the path of action / sleep.", "action"),
              ("Jnana Yoga is the path of knowledge / money.", "knowledge"),
              ("Asteya means non-stealing / stealing.", "non-stealing"),
              ("Pranayama means regulating our breath / meals.", "breath")],
        blanks=[("🧘", "Yoga keeps the body healthy and the mind %s.", "peaceful"),
                ("8️⃣", "Ashtanga Yoga has %s limbs.", "eight"),
                ("🤥", "Asteya means not stealing, not even the %s for another's work.", "credit"),
                ("🌬️", "%s means regulating our breath.", "Pranayama")],
        ask=[("Name the three paths of yoga.", "<b>Karma Yoga, Jnana Yoga and Bhakti Yoga.</b>"),
             ("What are the eight limbs of Ashtanga Yoga?",
              "<b>Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana and Samadhi.</b>"),
             ("What does Asteya teach us?", "<b>Non-stealing</b> — not taking what is not ours, not even the credit.")]),
}

SUMMARY, QBANK = sheets("class5_pe", DATA, "en")
