"""Class 3 Physical Education and Well Being — "Khel Yoga" (English): notes for
the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (ceky101-ceky107). The Quick Summary
opens with a short "what this chapter teaches" explanation, then the key points
and words. The Question bank uses pick / blanks / ask (questions with answers).
Khel Yoga is an activity book, so the facts here are the ones the book states —
how to perform a skill, the games and their rules, the yoga poses and the limbs
of Ashtanga Yoga — not answers to do-it tasks.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Throwing and Catching
        teach="This chapter teaches the first two basic motor movements — throwing and catching — "
              "using the arms, shoulders and hands. Through games like Hit the Target and Relay "
              "Catching, the child learns a good grip, stance, throw and catch, and builds hand-eye "
              "coordination.",
        points=[("\U0001F3D0", "Throwing uses the arms, shoulders and torso; the hands release the ball."),
                ("\U0001F450", "To catch, cup your palms, keep your eyes on the ball and catch at eye level."),
                ("\U0001F3AF", "A good throw has four parts: grip, stance, throw and follow through."),
                ("\U0001F91D", "We use soft balls and play in teams to stay safe and have fun.")],
        words=[("\U0001F3D0", "throw"), ("\U0001F450", "catch"), ("\U0001F3AF", "target"), ("\U0001F9F6", "grip"),
               ("\U0001F9CD", "stance"), ("\U0001F440", "eyes"), ("\U0001F4CD", "aim"), ("\U0001F91D", "partner")],
        remember="Eyes on the ball, cup your hands, and catch softly.",
        pick=[("We throw mainly with our arms / feet.", "arms"),
              ("To catch, we make a cup / fist with our palms.", "cup"),
              ("We should use soft / hard balls to practise.", "soft"),
              ("A good throw ends with a follow through / jump.", "follow through")],
        blanks=[("\U0001F450", "To catch a ball we join our palms to make a %s.", "cup"),
                ("\U0001F440", "While throwing and catching we keep our eyes on the %s.", "ball"),
                ("\U0001F3D0", "We practise with %s balls to stay safe.", "soft"),
                ("\U0001F3AF", "In Hit the Target we throw the ball into a %s.", "circle")],
        ask=[("Which body parts do we use to throw a ball?", "The <b>arms, shoulders</b> and hands."),
             ("How should we hold our hands to catch?", "Join the palms to make a <b>cup</b>."),
             ("Why do we use soft balls?", "To play <b>safely</b> without getting hurt.")]),
    2: dict(  # Kicking and Receiving
        teach="This chapter teaches kicking and receiving a ball with the feet, as in football. The "
              "child learns to place the non-kicking foot beside the ball, kick and follow through, "
              "and to receive the ball softly on the instep through games like Monkey in the Middle.",
        points=[("\U0001F9B6", "Kicking sends the ball where we want, using our feet."),
                ("\U000026BD", "To kick, put the other leg beside the ball and swing the kicking leg."),
                ("\U0001F6D1", "To receive, meet the ball on the instep and take the foot slightly back."),
                ("\U0001F91D", "Games like Pass the Ball and Flick the Ball build foot control.")],
        words=[("\U000026BD", "kick"), ("\U0001F9B6", "foot"), ("\U0001F6D1", "receive"), ("\U0001F501", "pass"),
               ("\U0001F3AF", "flick"), ("\U0001F9CD", "balance"), ("\U0001F440", "eyes"), ("\U0001F435", "monkey")],
        remember="Kick with the foot, receive softly, keep your balance.",
        pick=[("We kick a ball with our feet / hands.", "feet"),
              ("The non-kicking leg is placed beside / behind the ball.", "beside"),
              ("We receive the ball on the instep of the foot / knee.", "instep"),
              ("On receiving, we take the foot slightly back / forward.", "back")],
        blanks=[("\U000026BD", "We kick the ball with our %s.", "feet"),
                ("\U0001F9B6", "The non-kicking leg is kept %s the ball.", "beside"),
                ("\U0001F6D1", "We receive the ball on the %s of the foot.", "instep"),
                ("\U0001F435", "In Monkey in the %s, the middle player tries to catch the ball.", "Middle")],
        ask=[("What do we use to kick and receive a ball?", "Our <b>feet</b>."),
             ("Where do we place the non-kicking leg?", "Beside the ball."),
             ("How do we make a received ball easy to control?", "Take the foot <b>slightly back</b> to soften it.")]),
    3: dict(  # Strike the Ball
        teach="This chapter teaches striking a ball with a bat and receiving it with a stick, as in "
              "cricket and hockey. The child learns the sideways stance, the grip with the dominant "
              "hand on top, and to receive with soft hands, through games like Body and Balloon.",
        points=[("\U0001F3CF", "We strike a ball with a bat and receive it with a stick."),
                ("\U0001F9CD", "Stand sideways, knees bent, with your eyes on the ball to hit."),
                ("\U0000270B", "The dominant hand goes on top of the bat handle."),
                ("\U0001F3D1", "To receive with a stick, keep low and use soft hands.")],
        words=[("\U0001F3CF", "strike"), ("\U0001F3D1", "stick"), ("\U0001F388", "balloon"), ("\U0001F6A7", "cone"),
               ("\U0001F3AF", "aim"), ("\U0001F9CD", "stance"), ("\U0001F91A", "grip"), ("\U0001F440", "focus")],
        remember="Stand sideways, eyes on the ball, swing and follow through.",
        pick=[("We strike a ball with a bat / rope.", "bat"),
              ("To strike, we stand sideways / backwards.", "sideways"),
              ("The dominant hand is at the top / bottom of the bat.", "top"),
              ("We receive with a stick using soft / stiff hands.", "soft")],
        blanks=[("\U0001F3CF", "We strike the ball with a %s.", "bat"),
                ("\U0001F9CD", "To strike well we stand %s to the ball.", "sideways"),
                ("\U0001F440", "While hitting we keep our eyes on the %s.", "ball"),
                ("\U0001F3D1", "We receive the ball with soft hands on a %s.", "stick")],
        ask=[("What do we strike the ball with?", "A <b>bat</b> (or a stick)."),
             ("How do we stand when striking with a bat?", "<b>Sideways</b>, with knees slightly bent."),
             ("In Body and Balloon, which body parts keep the balloon up?", "The <b>head, shoulder, chest, hand or thigh</b>.")]),
    4: dict(  # Little Steps
        teach="This chapter is about setting and reaching our own little goals for balance and "
              "strength — holding a plank, balancing on one leg or skipping. Through games like "
              "Chor-Police and Planks, the child grows stronger, steadier and more agile.",
        points=[("\U0001F3AF", "We set our own small goals and try to improve each time."),
                ("\U0001F9CD", "Balance means staying steady, like holding a plank or standing on one leg."),
                ("\U0001F4AA", "Planks make our core muscles and will power strong."),
                ("\U0001F3C3", "Dodging and chasing games build agility and quick reactions.")],
        words=[("\U0001F3AF", "goal"), ("\U0001F9CD", "balance"), ("\U0001F4AA", "strength"), ("\U0001F6F9", "plank"),
               ("\U000023F1", "time"), ("\U0001FA9D", "hoop"), ("\U0001F3C3", "dodge"), ("\U0001F94D", "agility")],
        remember="Set a target, keep a record, and beat it next time.",
        pick=[("This chapter is about reaching our own goals / prizes.", "goals"),
              ("A plank makes our muscles strong / weak.", "strong"),
              ("In Find the House there are fewer hoops / players than players.", "hoops"),
              ("In Chor-Police, when the guard turns we must freeze / run.", "freeze")],
        blanks=[("\U0001F6F9", "In a plank we lift our body on our elbows and %s.", "toes"),
                ("\U000023F1", "We keep a record of our %s and try to improve it.", "time"),
                ("\U0001F9CD", "Standing on one leg helps us practise our %s.", "balance"),
                ("\U0001F3C3", "In Chor-Police we freeze like a %s when the guard turns.", "statue")],
        ask=[("Name one balance goal from the chapter.", "Hold a <b>plank</b> for 10 seconds (or balance on one leg)."),
             ("How do we do a plank?", "Lift the body on the <b>elbows and toes</b>, kept straight."),
             ("What should we do with our goal time?", "Keep a record and try to <b>improve</b> it.")]),
    5: dict(  # Local and Traditional Games
        teach="This chapter is a treasury of local and traditional games played all over India — "
              "Seven Stones, Hopscotch, Tug of War and more. The child learns their rules and "
              "regional names, and plays them together with kindness and team spirit.",
        points=[("\U0001FAA8", "Seven Stones (Satolia, Pitthu, Lagori) uses seven flat stones and a ball."),
                ("\U0001F30D", "The same game has many names in different regions of India."),
                ("\U0001FAA2", "Games like Hopscotch and Cockfighting build balance and leg strength."),
                ("\U0001F91D", "Tug of War and Three-legged Race need team work and coordination.")],
        words=[("\U0001FAA8", "stone"), ("\U0001FAA2", "hopscotch"), ("\U0001F3C3", "chase"), ("\U0001F9F5", "rope"),
               ("\U0001F40A", "crocodile"), ("\U0001F9CD", "balance"), ("\U0001F465", "team"), ("\U0001F600", "fun")],
        remember="Play fairly and kindly — the fun is in playing together.",
        pick=[("Seven Stones is also called Lagori / Langdi.", "Lagori"),
              ("In Tug of War each team pulls a rope / ball.", "rope"),
              ("In Hopscotch we hop / crawl through the squares.", "hop"),
              ("In Kumir Denga the crocodile catches runners in the water / sky.", "water")],
        blanks=[("\U0001FAA8", "Seven Stones needs seven flat stones and a sponge %s.", "ball"),
                ("\U0001F9F5", "In Tug of War the team pulls the rope past the %s line.", "centre"),
                ("\U0001FAA2", "In Hopscotch we throw a marker and %s through the squares.", "hop"),
                ("\U0001F465", "A Three-legged Race is run by a %s of two players.", "team")],
        ask=[("Give two other names for Seven Stones.", "<b>Satolia, Pitthu</b> or Lagori."),
             ("How does a team win Tug of War?", "By pulling the other team <b>beyond the centre line</b>."),
             ("What do all these games teach us besides fun?", "Strength, balance and <b>team spirit</b>.")]),
    6: dict(  # Yoga for Daily Life
        teach="This chapter begins the yoga unit by showing how to be happy, healthy and kind, and "
              "introduces Ashtanga Yoga — its eight limbs. The child learns the first two steps, "
              "Yama and Niyama, through Ahimsa (non-hurting) and Shaucha (cleanliness).",
        points=[("\U0001F600", "We stay happy by playing, and healthy by eating well and exercising."),
                ("\U0001F91D", "We are kind by helping elders, sharing, and caring for animals."),
                ("\U0001F9D8", "Yoga has eight aspects, so it is called Ashtanga Yoga."),
                ("\U00002764", "Ahimsa means not hurting; Shaucha means keeping clean.")],
        words=[("\U0001F600", "happy"), ("\U0001F4AA", "healthy"), ("\U00002764", "kind"), ("\U0001F9D8", "yoga"),
               ("\U0000262E", "ahimsa"), ("\U0001F9FC", "shaucha"), ("\U0001F91D", "share"), ("\U0001F9F9", "clean")],
        remember="Ashtanga Yoga has eight limbs; Class 3 learns Ahimsa and Shaucha.",
        pick=[("Yoga has eight / five aspects, so it is called Ashtanga.", "eight"),
              ("Ahimsa means not hurting / not sharing.", "not hurting"),
              ("Shaucha means keeping clean / eating sweets.", "keeping clean"),
              ("Yama and Niyama are the first / last steps of yoga.", "first")],
        blanks=[("\U0001F9D8", "Yoga has eight aspects, so it is called %s Yoga.", "Ashtanga"),
                ("\U0000262E", "%s means not hurting others in deed, word or thought.", "Ahimsa"),
                ("\U0001F9FC", "%s means keeping our body, mind and surroundings clean.", "Shaucha"),
                ("\U0001F91D", "Prince Siddhartha showed Ahimsa by saving a hurt %s.", "swan")],
        ask=[("Why is yoga called Ashtanga Yoga?", "Because it has <b>eight</b> aspects."),
             ("What does Ahimsa mean?", "<b>Not hurting</b> others in what we do, say or think."),
             ("What did the Laddoos in the Fair story teach?", "To <b>wash our hands</b> before eating.")]),
    7: dict(  # Yogic Practices (Yoga Sadhana)
        teach="This chapter is yoga practice (Sadhana) — Asana, the third step of Ashtanga Yoga. The "
              "child learns four types of asana, the five poses for Class 3, breath awareness, Om "
              "chanting, eye exercises, and fun Krida Yoga games.",
        points=[("\U0001F9D8", "Asana (postures) is the third step of Ashtanga Yoga."),
                ("\U0001F333", "The five Class 3 asanas: Vriksha, Sukha, Vajra, Bhujanga, Pavanamukta."),
                ("\U0001F32C", "We chant 'Om' as three sounds — A, U, M — and watch our breath."),
                ("\U0001F440", "Eye exercises like palming rest and strengthen our eyes.")],
        words=[("\U0001F9D8", "asana"), ("\U0001F333", "vriksha"), ("\U0001F40D", "bhujanga"), ("\U0001F647", "vajra"),
               ("\U0001F32C", "breath"), ("\U0001F549", "om"), ("\U0001F440", "palming"), ("\U0001F3AE", "krida")],
        remember="Asana is the third step; keep the spine straight and breathe calmly.",
        pick=[("Asana is the third / first step of Ashtanga Yoga.", "third"),
              ("Vrikshasana is the tree / cobra pose.", "tree"),
              ("'Om' is made of three sounds — A, U, M / X, Y, Z.", "A, U, M"),
              ("Palming is an exercise for our eyes / feet.", "eyes")],
        blanks=[("\U0001F9D8", "Asana is the %s step of Ashtanga Yoga.", "third"),
                ("\U0001F333", "%s is the tree pose, done standing on one leg.", "Vrikshasana"),
                ("\U0001F549", "We chant Om as the three sounds A, U and %s.", "M"),
                ("\U0001F440", "We rest our eyes by cupping warm palms over them, called %s.", "palming")],
        ask=[("Which step of Ashtanga Yoga is Asana?", "The <b>third</b> step."),
             ("Name the five asanas learnt in Class 3.", "<b>Vrikshasana, Sukhasana, Vajrasana, Bhujangasana, Pavanamuktasana</b>."),
             ("Which three sounds make up 'Om'?", "<b>A, U and M</b>.")]),
}

SUMMARY, QBANK = sheets("class3_pe", DATA, "en")
