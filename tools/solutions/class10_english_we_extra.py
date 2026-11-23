"""Class 10 'Words and Expressions 2' (English workbook): notes for the Quick
Summary and Question Bank sheets.

Grounded in the official NCERT workbook pages (jewe2) and the First Flight /
Footprints texts they pair with. The Quick Summary opens with a short "what this
chapter teaches" explanation, then the key points and words. The Question Bank
uses pick / blanks / ask (questions with answers). Nothing from the prose or
poems is reproduced. Chapters follow the book: 1, 2, 3, 5, 6, 7, 8 (no Unit 4).
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # A Letter to God (pairs with the Lencho story)
        teach="This workbook unit pairs with ‘A Letter to God’. A poor farmer, Lencho, loses his whole corn "
              "crop to a sudden hailstorm. With complete, childlike faith he writes a letter to God asking for "
              "a hundred pesos. The kind postmaster, moved by such faith, quietly collects seventy pesos from "
              "his colleagues and posts them. Lencho, certain God sent the full amount, angrily blames the "
              "post-office staff for the missing thirty. The exercises practise rearranging the story, relative "
              "clauses, the ‘light-’ words and editing.",
        points=[("\U0001F33D", "Lencho's corn field is ruined by a sudden, violent hailstorm."),
                ("\U0001F64F", "With complete faith he writes a letter to God asking for a hundred pesos."),
                ("\U0001F4EE", "The postmaster, moved by his faith, quietly sends him seventy pesos."),
                ("✉️", "Sure God sent the money, Lencho blames the staff for the missing thirty.")],
        words=[("\U0001F60F", "beguiling"), ("\U0001F91D", "cordiality"), ("\U0001F6A7", "hamper"),
               ("✂️", "snipping"), ("\U0001F3B2", "wagered"), ("\U0001FA9D", "filching"),
               ("\U0001F9F5", "swatch"), ("\U0001F635", "unhinged")],
        remember="Faith can stay unshakeable, even when the world seems unfair.",
        pick=[("Lencho asked God for a hundred / a thousand pesos.", "a hundred"),
              ("He received only seventy / thirty pesos.", "seventy"),
              ("Lencho blamed the post-office staff / the storm for the missing money.", "the post-office staff"),
              ("Lencho was a farmer / a tailor.", "farmer")],
        blanks=[("\U0001F327️", "A sudden %s destroyed Lencho's corn field.", "hailstorm"),
                ("\U0001F64F", "Lencho had complete faith in %s.", "God"),
                ("\U0001F4B0", "The postmaster collected %s pesos for him.", "seventy"),
                ("✉️", "He addressed the envelope simply ‘%s’.", "To God")],
        ask=[("Why did Lencho write a letter to God?", "A hailstorm destroyed his crop, so he needed <b>a hundred pesos</b> to start again."),
             ("Who really sent the money?", "The <b>postmaster and his colleagues</b>, moved by Lencho's faith."),
             ("Why did Lencho call the post-office people crooks?", "He was sure <b>God had sent the full amount</b>, so he thought they stole thirty pesos.")]),
    2: dict(  # Nelson Mandela: Long Walk to Freedom (workbook uses a Sardar Patel speech)
        teach="This unit pairs with ‘Nelson Mandela: Long Walk to Freedom’. The reading is a convocation speech "
              "by Sardar Vallabhbhai Patel, urging young people to build character and discipline. He reminds "
              "them that freedom was won through sacrifice, truth and non-violence, and must now be guarded with "
              "responsibility. He stresses that the nation's strength depends on unity and pure, dutiful hearts, "
              "and warns that India's real danger lies in disunity. The exercises practise articles, editing and "
              "the idea that freedom and responsibility go together.",
        points=[("\U0001F54A️", "Freedom is won through sacrifice and must be guarded with responsibility."),
                ("\U0001F3DB️", "Sardar Patel urges the youth to build character and discipline."),
                ("\U0001F91D", "The nation's strength, he says, rests on unity and dutiful hearts."),
                ("⚠️", "India's real danger, he warns, lies in disunity.")],
        words=[("\U0001F393", "conferring"), ("\U0001F4AA", "endeavour"), ("\U0001F4DC", "obligation"),
               ("\U0001F3EB", "precincts"), ("\U0001F6E1️", "unassailable"), ("\U0001F310", "comity"),
               ("⚔️", "communalism"), ("\U0001F305", "resurgence")],
        remember="Freedom and responsibility go hand in hand.",
        pick=[("Sardar Patel's speech was a convocation address / a parliament speech.", "a convocation address"),
              ("Patel said the first duty is to make the country strong and united / rich.", "strong and united"),
              ("He believed the greatest danger for India was disunity / poverty.", "disunity"),
              ("He stressed that university education must build character / wealth.", "character")],
        blanks=[("\U0001F54A️", "Patel said freedom comes to us through %s.", "sacrifice"),
                ("\U0001F91D", "He urged young people to work with single-minded %s.", "devotion"),
                ("\U0001F3DB️", "The essential requisite, he said, is %s.", "character"),
                ("⚠️", "The real danger of India, he warned, lies in our %s.", "disunity")],
        ask=[("What did Sardar Patel ask the youth to build?", "<b>Character and discipline</b>, to shoulder the nation's responsibilities."),
             ("How, according to Patel, was freedom won?", "Through <b>sacrifice, truth and non-violence</b>."),
             ("What did he call India's real danger?", "Our <b>disunity</b> and communalism.")]),
    3: dict(  # Two Stories about Flying (His First Flight + Black Aeroplane; workbook adds 'All about a Dog')
        teach="This unit pairs with ‘Two Stories about Flying’. A young seagull is too afraid to make his first "
              "flight; hunger and his mother's clever trick finally make him dive off the ledge and fly. The "
              "workbook reading, A.G. Gardiner's ‘All about a Dog’, shows a bus conductor who enforces a rule "
              "harshly and joylessly, teaching that rules are meant to be kept in spirit, not just in letter. "
              "The exercises practise the passive voice, phrasal verbs, antonym prefixes and punctuation.",
        points=[("\U0001F54A️", "A young seagull is too afraid to make his first flight."),
                ("\U0001F41F", "Hunger and his mother's trick finally make him dive and fly."),
                ("\U0001F68C", "In ‘All about a Dog’, a conductor enforces a rule harshly and joylessly."),
                ("⚖️", "The lesson: rules are to be kept in spirit, not just in letter.")],
        words=[("\U0001F976", "bitterly"), ("\U0001F620", "malice"), ("\U0001F3D4️", "avalanche"),
               ("\U0001F610", "imperturbably"), ("\U0001F624", "indignant"), ("\U0001F4A2", "embittered"),
               ("\U0001F5FF", "immovable"), ("\U0001F451", "imperiously")],
        remember="Good rules are best used with a little goodwill and good temper.",
        pick=[("The young seagull first flew because he was hungry / pushed.", "hungry"),
              ("In ‘All about a Dog’, the conductor ordered the lady to remove her dog / pay extra.", "remove her dog"),
              ("The narrator said rules should be kept in spirit / letter only.", "spirit"),
              ("Amelia Earhart was an aviator / a sailor.", "aviator")],
        blanks=[("\U0001F41F", "The seagull dived when his mother showed him a %s.", "fish"),
                ("\U0001F415", "The lady refused to take her %s off the bus.", "dog"),
                ("⚖️", "Good rules, said the narrator, leave room for %s.", "goodwill"),
                ("✈️", "Amelia Earhart disappeared over the %s Ocean.", "Pacific")],
        ask=[("Why would the young seagull not fly?", "He was <b>afraid his wings would not support him</b>."),
             ("How did he finally take off?", "His mother offered him <b>fish and flew away</b>, so hunger made him dive and fly."),
             ("What is the point of ‘All about a Dog’?", "Rules should be applied with <b>common sense and goodwill</b>, not rigidly.")]),
    5: dict(  # Glimpses of India (workbook adds a Parsi-food memoir and the Araku coffee valley)
        teach="This unit pairs with ‘Glimpses of India’. One reading is a fond memoir of the rich food and warm "
              "community life of old Delhi's Parsis — malido, dar ni pori, bhakra and shared festive cooking. "
              "The other follows Araku valley in Andhra Pradesh, whose farmer-owned, bio-dynamic coffee grew from "
              "an Adivasi livelihood project into a world-class brand, celebrated at the Araku Balloon Festival. "
              "Together they celebrate India's diversity of food, places and culture. The exercises practise "
              "inference, ‑ing/‑ed adjectives, sound words and spelling.",
        points=[("\U0001F372", "A memoir recalls the rich food and warm community life of Delhi's Parsis."),
                ("☕", "Araku valley in Andhra Pradesh grows world-class bio-dynamic coffee."),
                ("\U0001F388", "Its Araku Balloon Festival offers sightseeing like nothing else."),
                ("\U0001F1EE\U0001F1F3", "Together the texts celebrate India's diversity of food and culture.")],
        words=[("\U0001F5E3️", "cajole"), ("\U0001F380", "dainty"), ("\U0001F645", "overruled"),
               ("✋", "vouch"), ("\U0001F4C8", "trajectory"), ("\U0001F517", "intrinsically"),
               ("\U0001F331", "terroirs"), ("\U0001F9ED", "traverses")],
        remember="Each region of India is rich in its own food, art and traditions.",
        pick=[("The Parsi memoir is set in old Delhi / Mumbai.", "Delhi"),
              ("Making malido needs strong biceps / sharp knives.", "strong biceps"),
              ("Araku valley is famous for its coffee / tea.", "coffee"),
              ("Coffee reached Araku through N.S. Brodie / the Naandi Foundation.", "N.S. Brodie")],
        blanks=[("\U0001F687", "Nowrosji welcomed Parsi travellers off the %s Mail.", "Frontier"),
                ("\U0001F4AA", "Making %s is an exhausting exercise.", "malido"),
                ("☕", "Araku coffee follows the best practices of %s farming.", "bio-dynamic"),
                ("\U0001F388", "Visitors enjoy the Araku %s Festival every January.", "Balloon")],
        ask=[("What does the Parsi memoir fondly recall?", "The <b>rich food and close community life</b> of old Delhi's Parsis."),
             ("Why is Araku coffee of such high quality?", "It follows <b>bio-dynamic farming</b> in a healthy, interconnected ecosystem."),
             ("Who first brought coffee to the Araku hills?", "British civil servant <b>N.S. Brodie</b>, in 1898.")]),
    6: dict(  # Mijbil the Otter (workbook adds Baby Bhakat, human-wildlife conflict, animal rights)
        teach="This unit pairs with ‘Mijbil the Otter’, Maxwell's playful, water-loving otter. The workbook adds "
              "Baby Bhakat, a rescued civet cat lovingly raised by a family in Assam; a passage on human-wildlife "
              "conflict, which grows as towns expand and can be eased by creative fixes like a chilli-crop "
              "barrier; and a passage on animal rights, arguing that every animal has inherent worth and a right "
              "not to suffer. The exercises practise adjective phrases, ‑ing/‑ed forms, ‘would/used to’, odd-one-"
              "out and rearranging sentences.",
        points=[("\U0001F9A6", "Maxwell's playful otter Mijbil loves water and endless mischief."),
                ("\U0001F408", "A rescued baby civet cat, Bhakat, is raised lovingly by a family in Assam."),
                ("\U0001F418", "As towns grow, people and wildlife clash over land and food."),
                ("⚖️", "Animal-rights texts argue every animal has worth and a right not to suffer.")],
        words=[("\U0001F333", "arboreal"), ("\U0001F319", "nocturnal"), ("\U0001F37D️", "omnivorous"),
               ("\U0001F3E5", "rehabilitates"), ("\U0001F91D", "coexistence"), ("\U0001F4A5", "retaliation"),
               ("✨", "inherent"), ("\U0001F497", "compassion")],
        remember="Humans and animals can live together without harming each other.",
        pick=[("Civet cats are also called toddy / night cats.", "toddy"),
              ("Baby Bhakat hates being in water / up a tree.", "water"),
              ("Human-wildlife conflict will worsen with climate change / more zoos.", "climate change"),
              ("A chilli-crop barrier repels elephants / attracts them.", "repels elephants")],
        blanks=[("\U0001F9A6", "Mijbil goes wild with %s whenever he reaches water.", "joy"),
                ("\U0001F319", "Being %s, the civet cat sleeps by day and wakes at night.", "nocturnal"),
                ("\U0001F336️", "Farmers plant %s as a barrier that elephants dislike.", "chilli"),
                ("\U0001F497", "Animal rights ask us to treat every creature with %s.", "compassion")],
        ask=[("Why does the civet cat have such large eyes?", "Because it is <b>nocturnal</b>, and big eyes help it see in the dark."),
             ("How can human-wildlife conflict be reduced?", "With simple fixes like a <b>chilli-crop barrier</b> that also earns income."),
             ("What do animal-rights supporters believe?", "That every animal has <b>inherent worth</b> and a right to live free from suffering.")]),
    7: dict(  # Madam Rides the Bus (workbook adds a cycling couple and a downhill-cycling poem)
        teach="This unit pairs with ‘Madam Rides the Bus’. Curious little Valli saves every coin, resisting "
              "sweets and toys, to take the town-bus ride she has watched for months. The workbook adds a retired "
              "Dehradun couple who find a new passion — cycling across Uttarakhand's scenic mountain trails "
              "— and a poem that captures the bird-like thrill of racing downhill on a bicycle. Together they "
              "celebrate the joy of journeys. The exercises practise vocabulary matching, phrasal verbs, listening "
              "and editing.",
        points=[("\U0001F68C", "Curious Valli saves up and takes her long-dreamed-of bus ride."),
                ("\U0001F6B2", "A retired couple discovers a new passion — cycling across Uttarakhand."),
                ("\U0001F54A️", "A poem captures the bird-like thrill of racing downhill on a bicycle."),
                ("\U0001F304", "All three celebrate the joy of journeys and seeing the world.")],
        words=[("\U0001F9D7", "acclimatised"), ("\U0001F975", "strenuous"), ("\U0001F9ED", "venture"),
               ("\U0001F3DE️", "picturesque"), ("\U0001F62C", "daunting"), ("\U0001F914", "inexplicable"),
               ("\U0001F938", "poised"), ("\U0001F442", "heedful")],
        remember="A journey, however small, can open up a whole new world.",
        pick=[("Valli saved money for a bus / train ride.", "bus"),
              ("The cycling couple lived in Dehradun / Mumbai.", "Dehradun"),
              ("The poem compares the downhill ride to a bird's flight / a boat race.", "bird's flight"),
              ("Their special trail ended at George Everest point / Mussoorie.", "George Everest point")],
        blanks=[("\U0001F68C", "Valli resisted sweets to save for her %s fare.", "bus"),
                ("\U0001F6B2", "The retired couple's new passion was %s.", "cycling"),
                ("\U0001F54A️", "Racing downhill, the boy feels he can %s like a bird.", "fly"),
                ("\U0001F4CF", "The couple's favourite ride stretched about %s kilometres.", "100")],
        ask=[("What did Valli long to do?", "To take a <b>ride on the town bus</b> she had watched for months."),
             ("What gave the retired couple confidence to cycle the hills?", "They had <b>lived in Dehradun all their lives</b> and knew the trails."),
             ("What does the downhill rider feel like?", "A <b>bird in flight</b>, for one golden moment.")]),
    8: dict(  # The Sermon at Benaras (workbook adds the Dalai Lama and Yeats's 'Ballad of Father Gilligan')
        teach="This unit pairs with ‘The Sermon at Benaras’, where the Buddha teaches the grieving Kisa Gotami "
              "that death visits every home, so grief is universal and must be accepted. The workbook adds a "
              "passage by the Dalai Lama, who says a good and compassionate heart brings inner strength and "
              "happiness, and W.B. Yeats's ‘Ballad of Father Gilligan’, in which God sends an angel to comfort a "
              "dying man while an exhausted priest sleeps. The exercises practise antonyms and synonyms, reported "
              "speech, editing and a Sanchi-stupa listening task.",
        points=[("\U0001F56F️", "The Buddha teaches Kisa Gotami that death comes to every home."),
                ("\U0001F497", "The Dalai Lama says a compassionate heart brings inner strength."),
                ("⛪", "In Yeats's ballad, God sends an angel to comfort a dying man."),
                ("\U0001F64F", "All three texts reflect on loss, compassion and acceptance.")],
        words=[("\U0001F90F", "negligible"), ("\U0001F614", "solemnity"), ("\U0001F30D", "humanity"),
               ("\U0001F3AF", "motivation"), ("\U0001F497", "compassionate"), ("⛪", "parishioners"),
               ("\U0001F622", "grieve"), ("⏰", "roused")],
        remember="Grief comes to every home; compassion helps us bear it.",
        pick=[("Kisa Gotami searched for a mustard seed from a house untouched by death / illness.", "death"),
              ("The Dalai Lama says real strength comes from a compassionate / a fearless heart.", "compassionate"),
              ("In the ballad, God sent an angel / a doctor to the dying man.", "an angel"),
              ("Father Gilligan was a priest / a farmer.", "priest")],
        blanks=[("\U0001F56F️", "The Buddha showed Kisa Gotami that %s is common to all.", "death"),
                ("\U0001F497", "A %s heart, says the Dalai Lama, brings less fear and doubt.", "compassionate"),
                ("⛪", "God had pity on the %s priest asleep on his chair.", "tired"),
                ("\U0001F622", "Father Gilligan was weary because his %s kept dying.", "flock")],
        ask=[("What did the Buddha teach Kisa Gotami?", "That <b>death comes to every family</b>, so grief must be accepted."),
             ("What, for the Dalai Lama, is true spiritual development?", "Simply having a <b>good and compassionate heart</b>."),
             ("How did God help Father Gilligan?", "He sent <b>an angel</b> to comfort the dying man while the priest slept.")]),
}

SUMMARY, QBANK = sheets("class10_english_we", DATA, "en")
