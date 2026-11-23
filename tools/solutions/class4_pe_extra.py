"""Class 4 Physical Education and Well Being — "Khel Yoga" (English): notes for
the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (deky101-deky103, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and PE/yoga words. The Question Bank uses pick / blanks /
ask (questions with answers). Facts only — asana names and meanings, game
origins, movement technique and safety — nothing a child does is invented.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Basic Motor Movements
        teach="This unit builds the five basic motor movements — throwing, catching, kicking, "
              "receiving and striking — through fun games with balls, racquets and shuttlecocks. "
              "The child also learns balance and strength through rolls and circuits, and sets "
              "personal goals to improve.",
        points=[("\U0001F3C3", "We use our big muscles for throwing, catching, kicking, hitting."),
                ("\U0001F3D0", "Throw with fingers spread; catch softly with the palms as a cup."),
                ("⚽", "Kick with the foot and receive the ball with the instep."),
                ("\U0001F3F8", "Hold the racquet in a 'V' grip to strike the shuttlecock.")],
        words=[("\U0001F3D0", "throw"), ("\U0001F90F", "catch"), ("⚽", "kick"), ("\U0001F9E4", "receive"),
               ("\U0001F3F8", "strike"), ("\U0001F938", "balance"), ("\U0001F4AA", "strength"), ("\U0001F3AF", "target")],
        remember="Keep your eyes on the ball and bend your knees a little.",
        pick=[("Throwing uses our big / small muscles.", "big"),
              ("To catch, make a cup with your palms / fists.", "palms"),
              ("We kick a ball with our feet / hands.", "feet"),
              ("Hold the racquet in a V / O grip.", "V")],
        blanks=[("\U0001F3D0", "Hold the ball firmly with your fingers %s.", "spread"),
                ("\U0001F90F", "Join your palms to form a %s to catch.", "cup"),
                ("⚽", "Receive the ball with the %s of your foot.", "instep"),
                ("\U0001F938", "Tuck your chin to your chest to avoid %s when rolling.", "injuries")],
        ask=[("Name the five basic motor movements.", "Throwing, catching, kicking, receiving and striking."),
             ("Why do we bend our knees a little when we catch?", "To catch softly and reduce the impact."),
             ("What does the Leg Circuit build?", "<b>Lower-body strength</b>.")]),
    2: dict(  # Our Games (Local and Traditional Games)
        teach="This unit celebrates local and traditional games played across India, many tied to "
              "a region or festival. By playing them with friends and family, the child learns "
              "teamwork, kindness, alertness and fair play, and discovers the culture each game "
              "carries.",
        points=[("\U0001F30F", "Every region of India has its own special games."),
                ("\U0001F91D", "Games build teamwork, cooperation and fair play."),
                ("\U0001F3EE", "Many games are played on festivals, like Chho Chho on Hornbill."),
                ("❤️", "We play treating each other with kindness and care.")],
        words=[("\U0001F3EE", "festival"), ("\U0001F91D", "teamwork"), ("\U0001F94F", "marble"), ("\U0001F3D1", "game"),
               ("\U0001F440", "alertness"), ("\U0001F30F", "region"), ("\U0001F60A", "kindness"), ("⚖️", "fair play")],
        remember="A good game is played with kindness and fairness.",
        pick=[("Indur means rat / cat.", "rat"),
              ("Beral means cat / rat.", "cat"),
              ("Anti Pil is played with marbles / balls.", "marbles"),
              ("Turai Kar means do your best / run fast.", "do your best")],
        blanks=[("\U0001F94F", "Anti Pil and Gulli Khela are played with %s.", "marbles"),
                ("\U0001F3D1", "Gaind Tora is the Indian version of %s.", "hockey"),
                ("\U0001F642", "In Silent Kabaddi the raider must keep a %s face.", "straight"),
                ("\U0001F333", "In Turai Kar the protectors guard a %s.", "tree")],
        ask=[("Tekeli Bhonga is played on which festival?", "<b>Magh Bihu</b> (in Assam)."),
             ("What does the game Turai Kar teach us?", "To care for and protect nature."),
             ("Why do we play games together?", "They build togetherness, teamwork and fair play.")]),
    3: dict(  # Yoga (Yoga for Daily Life, Yoga Sadhana)
        teach="This unit brings yoga into daily life through Ahara, Vihara, Achara, Vichara and "
              "Nidra, and introduces Ashtanga Yoga, the Yamas and Niyamas, many asanas named after "
              "their shapes, pranayama, mudras and cleansing kriyas — all to keep the body and mind "
              "strong, calm and happy.",
        points=[("\U0001F9D8", "Yoga is an ancient Indian science for a strong, calm body and mind."),
                ("8️⃣", "Ashtanga Yoga means the eight limbs of yoga, given by Patanjali."),
                ("\U0001F309", "Each asana is named for a shape — a camel, a bow, a bridge."),
                ("\U0001F32C️", "Pranayama is breathing practice; a kriya cleans the body within.")],
        words=[("\U0001F9D8", "asana"), ("\U0001F32C️", "pranayama"), ("\U0001F590️", "mudra"), ("\U0001F9F9", "kriya"),
               ("\U0001F30A", "flexible"), ("\U0001F634", "nidra"), ("\U0001F957", "ahara"), ("☮️", "santosha")],
        remember="Practise on an empty stomach, slowly, and only as far as your body allows.",
        pick=[("Ashtanga Yoga means eight / five limbs of yoga.", "eight"),
              ("'Ushtra' means camel / bow.", "camel"),
              ("Satya means being truthful / clean.", "truthful"),
              ("Santosha means contentment / discipline.", "contentment")],
        blanks=[("8️⃣", "Ashtanga Yoga was given by Maharishi %s.", "Patanjali"),
                ("\U0001F309", "'Setu bandha' means a %s.", "bridge"),
                ("\U0001F957", "Ahara is about what we %s.", "eat"),
                ("\U0001F9F9", "A kriya cleans the body from %s.", "within")],
        ask=[("What does the word 'ardha' mean in Ardha Chakrasana?", "<b>Half</b> (the body makes a half-wheel)."),
             ("Name the five aspects of yoga in daily life.", "Ahara, Vihara, Achara, Vichara and Nidra."),
             ("What sound do you make in Brahmari pranayama?", "A humming-bee sound (<b>MMMM</b>).")]),
}

SUMMARY, QBANK = sheets("class4_pe", DATA, "en")
