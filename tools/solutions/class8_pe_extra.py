"""Class 8 Khel Yatra (Physical Education and Well Being, English): notes for the
Quick Summary and Question Bank sheets.

Grounded entirely in the official NCERT Class 8 Khel Yatra chapter PDFs
(heky101-heky106, Reprint 2026-27), which were downloaded in byte-range windows,
validated as %PDF with the right page counts, and read page by page (see
class8_pe.py). Khel Yatra is an activity book, so the points and questions cover
the facts the book states (fitness and BMI, athletics / table tennis / volleyball
skills, and the yoga limbs, asanas and pranayama), not the child's own do-it
answers. No poem, shloka or mantra line is reproduced.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Foundations of Physical Education and Well-being
        teach="Unit 1 links physical activity with personal growth. Through games we feel ideas from physics and "
              "biology — balance, force, motion, gravity, and how muscles, bones, breathing and the blood support "
              "movement. We also learn to spot and stop bullying and harassment, becoming upstanders, not bystanders.",
        points=[("\U0001F9E0", "Physical education connects our body with science — physics and biology."),
                ("\U0001F3C3", "Three kinds of motion: linear (running), rotational (spinning), projectile (throwing)."),
                ("\U0001F6DF", "An upstander is a bystander who takes action to stop bullying."),
                ("\U0001F4A8", "Breathing and pulse rise in hard exercise to supply oxygen for energy.")],
        words=[("\U0001F3C3", "motion"), ("\U0001F525", "conduction"), ("\U0001F4CF", "SI units"), ("\U0001F4AA", "muscles"),
               ("\U0001F9B4", "bones"), ("\U0001FAC1", "lungs"), ("\U0001F6DF", "upstander"), ("\U0001F91D", "teamwork")],
        remember="Physical education builds a fit body, a calm mind and the courage to stand up for others.",
        pick=[("Spinning around a cone shows linear / rotational motion.", "rotational"),
              ("Heat passing by direct contact is called conduction / radiation.", "conduction"),
              ("An upstander takes action / stays quiet about bullying.", "takes action"),
              ("The pulse can be felt at the radial artery / the knee.", "radial artery")],
        blanks=[("\U0001F3C3", "Running in a straight line is %s motion.", "linear"),
                ("\U0001F3AF", "Throwing a ball at a target shows %s motion.", "projectile"),
                ("\U0001F6DF", "A bystander who acts to stop bullying is an %s.", "upstander"),
                ("\U0001F4CF", "Metres and seconds are %s units.", "SI")],
        ask=[("Name the three kinds of motion.",
              "<b>Linear</b> (running), <b>rotational</b> (spinning) and <b>projectile</b> (throwing)."),
             ("Who is an upstander?", "A bystander who <b>takes action</b> to stop bullying."),
             ("Why do breathing and pulse rise during exercise?",
              "The body needs more <b>oxygen</b> to make energy for the muscles.")]),
    2: dict(  # Physical and Motor Fitness
        teach="Unit 2 is about physical and motor fitness. We play fitness games and learn to measure our own body "
              "with the Body Mass Index (BMI) and the classification of obesity. We test parts of fitness — agility, "
              "endurance, strength, flexibility, speed and balance — set a goal, and retest to track our progress.",
        points=[("⚖️", "BMI = weight (kg) divided by height (m) times height (m)."),
                ("\U0001F3C3", "Fitness parts tested: agility, endurance, strength, flexibility, speed, balance."),
                ("\U0001F501", "Record a baseline, set a goal to improve, then retest."),
                ("\U0001F91D", "Social loafing is slacking in a group; social facilitation is doing better with others.")],
        words=[("⚖️", "BMI"), ("⚡", "agility"), ("❤️", "endurance"), ("\U0001F4AA", "strength"),
               ("\U0001F938", "flexibility"), ("\U0001F3C3", "speed"), ("\U0001F9CD", "balance"), ("\U0001F957", "nutrition")],
        remember="Measure your fitness, set a goal, and retest to see yourself improve.",
        pick=[("BMI uses your weight and height / your age.", "height"),
              ("The T-Test measures agility / flexibility.", "agility"),
              ("The sit-and-reach test measures flexibility / speed.", "flexibility"),
              ("Working harder when others watch is social facilitation / social loafing.", "social facilitation")],
        blanks=[("⚖️", "The %s uses weight and height to show a healthy-weight range.", "BMI"),
                ("⚡", "Quickly changing direction under control is %s.", "agility"),
                ("\U0001F3C3", "A 50-metre sprint tests your %s.", "speed"),
                ("\U0001F501", "Before a goal you first record a %s.", "baseline")],
        ask=[("What does BMI stand for, and what does it use?",
              "<b>Body Mass Index</b>; it uses your <b>weight and height</b>."),
             ("Name three parts of fitness you test.",
              "Any three of <b>agility, endurance, strength, flexibility, speed, balance</b>."),
             ("What is social loafing?", "Putting in <b>less effort in a group</b> than when working alone.")]),
    3: dict(  # Fundamental Skills of Sports — Athletics
        teach="Unit 3 teaches athletics, also known as Track and Field. Its fundamental skills are running, jumping "
              "and throwing. We learn the crouch (sitting) start, the long jump and high jump, and the shot put, "
              "through fun activities and lead-up games.",
        points=[("\U0001F3C3", "Athletics (Track and Field) skills are running, jumping and throwing."),
                ("\U0001F3C1", "This grade learns the crouch (sitting) start for sprints up to 400 m."),
                ("\U0001F938", "A jump has four phases: approach, take-off, flight and landing."),
                ("\U0001F94C", "The shot put is 'put' (pushed) from near the neck, not thrown.")],
        words=[("\U0001F3C3", "running"), ("\U0001F938", "jumping"), ("\U0001F94C", "throwing"), ("\U0001F3C1", "start"),
               ("\U0001F4CF", "long jump"), ("⬆️", "high jump"), ("\U0001F3AF", "shot put"), ("\U0001F3C5", "athletics")],
        remember="Athletics trains running, jumping and throwing — the base of every sport.",
        pick=[("Athletics is also called Track and Field / Court Games.", "Track and Field"),
              ("This grade learns the crouch / standing start.", "crouch"),
              ("The long-jump flight techniques learnt are sail and hang / flop and straddle.", "sail and hang"),
              ("The shot is put from near the neck / over the head.", "near the neck")],
        blanks=[("\U0001F3C1", "The sprint commands are On your marks, Set and %s.", "Go"),
                ("\U0001F938", "The four phases of a jump are approach, take-off, flight and %s.", "landing"),
                ("⬆️", "In the high jump this grade learns the %s technique.", "straddle"),
                ("\U0001F3AF", "The throwing event in this unit is the shot %s.", "put")],
        ask=[("What are the fundamental skills of athletics?",
              "<b>Running, jumping and throwing.</b>"),
             ("Which start do you learn this grade, and for what races?",
              "The <b>crouch (sitting) start</b>, for races up to <b>400 m</b>."),
             ("Name the four phases of a jump.", "<b>Approach, take-off, flight and landing.</b>")]),
    4: dict(  # Fundamental Skills of Sports — Table Tennis
        teach="Unit 4 teaches table tennis, one of the fastest racquet games, once called Ping-Pong and Gossima. We "
              "learn the shakehand and penhold grips, footwork, the forehand and backhand push and drive, the basic, "
              "topspin and backspin services, the topspin, and the smash.",
        points=[("\U0001F3D3", "Table tennis is played on a netted table with a 40+ mm ball and a small racquet."),
                ("✋", "The two grips are the shakehand grip and the penhold grip."),
                ("\U0001F6E1️", "The push is defensive (backspin); the drive, topspin and smash attack."),
                ("\U0001F3AF", "A legal serve starts on an open palm and tosses the ball at least 16 cm.")],
        words=[("\U0001F3D3", "table tennis"), ("✋", "grip"), ("\U0001F45F", "footwork"), ("\U0001F6E1️", "push"),
               ("\U0001F4A5", "drive"), ("\U0001F504", "topspin"), ("\U0001F3AF", "service"), ("⚡", "smash")],
        remember="Table-tennis skills start with the correct grip and quick footwork.",
        pick=[("Table tennis was earlier called Ping-Pong / Pickleball.", "Ping-Pong"),
              ("The more common grip worldwide is the shakehand / penhold grip.", "shakehand"),
              ("A push is a defensive / attacking stroke.", "defensive"),
              ("To serve, the ball is tossed at least 16 cm / 50 cm.", "16 cm")],
        blanks=[("✋", "The two grips are the shakehand and the %s grip.", "penhold"),
                ("\U0001F6E1️", "A push returns a low ball with %s.", "backspin"),
                ("⚡", "The most powerful stroke, used on a high ball, is the %s.", "smash"),
                ("\U0001F3AF", "A legal serve begins with the ball on an open %s.", "palm")],
        ask=[("Name the two grips in table tennis.", "The <b>shakehand</b> grip and the <b>penhold</b> grip."),
             ("What is the difference between a push and a drive?",
              "A <b>push</b> is a defensive stroke with backspin; a <b>drive</b> is an attacking stroke."),
             ("When is the smash used?", "To score with a powerful hit when the opponent returns a <b>high ball</b>.")]),
    5: dict(  # Fundamental Skills of Sports — Volleyball
        teach="Unit 5 teaches volleyball, a six-a-side team game played across a net. A team has up to three touches "
              "to return the ball. We learn the underhand and overhead pass, the underhand and overhand serve, "
              "setting, spiking, blocking and digging.",
        points=[("\U0001F3D0", "Each team has six players; up to three touches to return the ball."),
                ("✋", "Underhand pass uses the forearms; overhead pass uses the fingertips."),
                ("\U0001F4A5", "A set feeds the spiker, who spikes the ball down into the court."),
                ("\U0001F6E1️", "Block and dig are the defence against an opponent's spike.")],
        words=[("\U0001F3D0", "volleyball"), ("\U0001F91B", "pass"), ("\U0001F3AF", "serve"), ("\U0001F446", "set"),
               ("\U0001F4A5", "spike"), ("\U0001F9F1", "block"), ("⛏️", "dig"), ("\U0001F91D", "libero")],
        remember="Pass, set and spike to attack; block and dig to defend.",
        pick=[("Each volleyball team has six / eleven players on court.", "six"),
              ("The underhand pass uses the forearms / the fingertips.", "forearms"),
              ("The overhead pass contacts the ball with the fingertips / the palms.", "fingertips"),
              ("Setting is also known as boosting / blocking.", "boosting")],
        blanks=[("\U0001F3D0", "Each team may take up to three %s to return the ball.", "touches"),
                ("✋", "The underhand pass is also called the %s pass.", "bump"),
                ("\U0001F4A5", "Striking the ball down into the court is a %s.", "spike"),
                ("⛏️", "Using the forearms to stop a spike hitting the floor is a %s.", "dig")],
        ask=[("How many players are in a volleyball team on court, and how many touches may they take?",
              "<b>Six</b> players, with up to <b>three touches</b>."),
             ("What is the difference between the underhand and overhead pass?",
              "The <b>underhand</b> pass uses the forearms; the <b>overhead</b> pass uses the fingertips."),
             ("What are the two main defensive skills?", "The <b>block</b> and the <b>dig</b>.")]),
    6: dict(  # Yoga
        teach="Unit 6 is about Yoga. We learn yoga for daily life and its texts, the five Yamas and Niyamas, the "
              "warm-ups and Surya Namaskara, new asanas, the cleansing kriyas and new pranayamas, and how to focus "
              "the mind through Pratyahara, Dharana and Dhyana, with playful Krida Yoga games.",
        points=[("\U0001F9D8", "The Bhagavad Gita calls yoga a state of balance of body, mind and inner self."),
                ("\U0001F91D", "Five Yamas guide how we treat others; five Niyamas guide how we care for ourselves."),
                ("☀️", "Surya Namaskara is a flow of twelve asanas greeting the Sun."),
                ("\U0001F32C️", "Pranayama is gentle breath control; Dhyana is meditation.")],
        words=[("\U0001F9D8", "yoga"), ("\U0001F938", "asana"), ("\U0001F32C️", "pranayama"), ("\U0001F91D", "yama"),
               ("✨", "niyama"), ("☀️", "surya namaskara"), ("\U0001FAB7", "meditation"), ("⚖️", "balance")],
        remember="Yoga is a state of balance of body, mind and inner self.",
        pick=[("Ashtanga Yoga has eight / five limbs.", "eight"),
              ("Asteya means non-stealing / stealing.", "non-stealing"),
              ("Surya Namaskara is a flow of twelve / six asanas.", "twelve"),
              ("Asanas should be done on an empty / full stomach.", "empty")],
        blanks=[("\U0001F9D8", "The Bhagavad Gita calls yoga a state of %s.", "balance"),
                ("\U0001F91D", "The five rules for treating others are the %s.", "Yamas"),
                ("☀️", "Surya Namaskara is a flow of %s asanas.", "twelve"),
                ("\U0001F32C️", "Gentle control of the breath is called %s.", "pranayama")],
        ask=[("How does the Bhagavad Gita describe yoga?",
              "As a <b>state of balance</b> of body, mind and inner self."),
             ("What is the difference between the Yamas and the Niyamas?",
              "The <b>Yamas</b> guide how we treat others; the <b>Niyamas</b> guide how we care for ourselves."),
             ("Name two asanas you learn in this grade.",
              "Any two of <b>Virabhadrasana, Garudasana, Pashchimottanasana, Dhanurasana, Pavanamuktasana</b>.")]),
}

SUMMARY, QBANK = sheets("class8_pe", DATA, "en")
