"""Class 9 Kaveri (English): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (iebe1 / Kaveri). The Quick Summary
opens with a short "what this chapter teaches" explanation, then the key points
and words. The Question Bank uses pick / blanks / ask (questions with answers).
Nothing from the prose or poems is reproduced.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # How I Taught My Grandmother to Read (prose, Sudha Murty)
        teach="In this story by Sudha Murty, a twelve-year-old girl reads a serialised Kannada novel, Kashi "
              "Yatre, to her grandmother Krishtakka every week. The grandmother, who never went to school and "
              "cannot read, is moved to tears when she cannot follow the story on her own while the girl is away. "
              "With great determination she learns the Kannada alphabet at the age of sixty-two, and on Saraswati "
              "Puja she reads by herself and touches her young teacher's feet in respect.",
        points=[("\U0001F4F0", "A girl reads the serial Kashi Yatre to her grandmother each week."),
                ("\U0001F622", "While the girl is away, the grandmother cannot read it and weeps."),
                ("✍️", "At sixty-two the grandmother decides to learn the Kannada alphabet."),
                ("\U0001F64F", "She learns to read and respectfully touches her young teacher's feet.")],
        words=[("\U0001F4D6", "protagonist"), ("\U0001F50D", "ardent"), ("\U0001F60A", "savouring"),
               ("\U0001F917", "immensely"), ("\U0001F633", "embarrassed"), ("\U0001F4AA", "determination"),
               ("\U0001F54A️", "independent"), ("\U0001F9F1", "obstacle")],
        remember="For learning there is no age bar.",
        pick=[("The grandmother spoke Kannada / Tamil.", "Kannada"),
              ("The serial novel was called Kashi Yatre / Kashi Vishwanath.", "Kashi Yatre"),
              ("The grandmother was sixty-two / twenty-six years old.", "sixty-two"),
              ("Triveni was a famous writer / painter.", "writer")],
        blanks=[("\U0001F4D6", "The grandmother longed to read the novel %s.", "Kashi Yatre"),
                ("\U0001F64F", "She set %s Puja day as her deadline.", "Saraswati"),
                ("\U0001F475", "The narrator called her grandmother %s.", "Avva"),
                ("✍️", "In the end the grandmother could %s on her own.", "read")],
        ask=[("Who taught the grandmother to read?", "The narrator, her <b>twelve-year-old granddaughter</b>."),
             ("Why did the grandmother cry?", "She could not read the new episode of <b>Kashi Yatre</b> herself."),
             ("How did she thank her teacher?", "She <b>touched her granddaughter's feet</b> in respect.")]),
    2: dict(  # The Pot Maker (prose, Temsula Ao)
        teach="In this story by Temsula Ao, Sentila dreams of becoming a pot maker like her mother Arenla, who "
              "secretly wants her to weave instead because pot making is tiring and poorly paid. Sentila learns "
              "by watching expert potters, and the kind widow Onula shows her that her nervousness is spoiling "
              "her work. When her mother suddenly falls ill and dies, Sentila makes a batch of pots as fine as "
              "her mother's — and a new pot maker is born.",
        points=[("\U0001FAD5", "Sentila dreams of becoming a pot maker like her mother."),
                ("\U0001F442", "She overhears that her mother finds pot making tiring and ill-paid."),
                ("\U0001F9D1‍\U0001F3EB", "The kind widow Onula shows her that nervousness spoils her pots."),
                ("✨", "Sentila finally makes pots as fine as her mother's.")],
        words=[("\U0001F62B", "tedious"), ("\U0001FA99", "pittance"), ("\U0001F450", "deftly"),
               ("\U0001FAE7", "malleable"), ("\U0001F3AF", "dexterity"), ("\U0001F31F", "phenomenon"),
               ("\U0001F4A1", "revelation"), ("⚖️", "momentous")],
        remember="A traditional craft belongs to the whole community, not to one person.",
        pick=[("Sentila wanted to be a pot maker / weaver.", "pot maker"),
              ("Her mother Arenla wanted her to weave / farm.", "weave"),
              ("Onula was a widow / a potter by birth.", "widow"),
              ("The clay for pots was found at the riverbank / forest.", "riverbank")],
        blanks=[("\U0001FAD5", "Sentila shaped pots from grey and red %s.", "clay"),
                ("\U0001F9D3", "The kind widow %s helped Sentila.", "Onula"),
                ("\U0001F628", "At first Sentila failed because she was too %s.", "tense"),
                ("✨", "At the end, a new %s maker was born.", "pot")],
        ask=[("What did Sentila want to become?", "A <b>pot maker</b>, like her mother and grandmother."),
             ("How did Onula help Sentila?", "She showed her that being <b>too tense</b> spoiled her pots."),
             ("What does 'A new pot maker was born' mean?", "Sentila had <b>mastered the craft</b> — her pots matched her mother's.")]),
    3: dict(  # Winds of Change (informational, on pankhas)
        teach="This informational text traces the story of the pankha (hand fan) in India — from a feathered fan "
              "used to fan deities and kings to the many regional varieties made of fabric, brass, beads, leather, "
              "sola, bamboo and more. Each region's pankha reflects its culture. With the arrival of electric "
              "fans the handmade craft risks fading, but celebrating it and holding workshops can revive it and "
              "give artisans a sustainable livelihood.",
        points=[("\U0001FAAD", "The pankha (hand fan) has been used in India since ancient times."),
                ("\U0001F3A8", "Each region makes its own kind — fabric, brass, beads, leather, sola, bamboo."),
                ("⚡", "With electric fans, the handmade craft risks fading away."),
                ("\U0001F91D", "Celebrating pankhas and holding workshops can revive the craft.")],
        words=[("\U0001F3E1", "indigenous"), ("\U0001F578️", "intricate"), ("\U0001F48E", "encrusted"),
               ("\U0001F504", "perpetually"), ("\U0001F570️", "antiquity"), ("\U0001F6AA", "advent"),
               ("\U0001F331", "sustainable"), ("\U0001F33A", "exotic")],
        remember="A craft carries the culture and identity of its region.",
        pick=[("The word 'pankha' comes from 'pankh', meaning feather / flower.", "feather"),
              ("Appliqué and zardozi fans are from Rajasthan / Kerala.", "Rajasthan"),
              ("Sola hand fans are made in West Bengal / Gujarat.", "West Bengal"),
              ("Today pankhas are used mostly for decoration / cooling.", "decoration")],
        blanks=[("\U0001FAAD", "The word pankha comes from %s, meaning feather.", "pankh"),
                ("\U0001F48E", "Gujarat is famous for its %s hand fans.", "beads"),
                ("\U0001F33F", "Bengal's delicate fans are made from %s.", "sola"),
                ("\U0001F3ED", "Over time the craft became a %s business.", "commercial")],
        ask=[("What is the chapter about?", "The <b>pankha</b> (hand fan) and its many regional varieties in India."),
             ("Why is the pankha craft at risk?", "<b>Electric fans</b> have replaced handmade fans, so the craft is fading."),
             ("How can the craft be revived?", "By <b>celebrating pankhas</b> and holding workshops to spread awareness.")]),
    4: dict(  # Vitamin-M (prose, Asha Nehemiah)
        teach="In this humorous story by Asha Nehemiah, Ravi is left to look after his sharp but forgetful "
              "grandfather, who slips out to buy a newspaper. Ravi secretly follows him through the park, tea "
              "stall and barber shop, getting into comic trouble. Grandpa returns home safely on his own, and "
              "his gift of a detective book hints that he knew he was being followed all along — and that it is "
              "Ravi's mother, who forgot his birthday, who really needs 'Vitamin-M' for her memory.",
        points=[("\U0001F474", "Ravi is left to look after his forgetful but clever grandfather."),
                ("\U0001F575️", "Grandpa slips out, and Ravi secretly follows him around town."),
                ("\U0001F3E0", "Grandpa returns home safely on his own."),
                ("\U0001F4D6", "His gift of a detective book hints he knew he was being followed.")],
        words=[("\U0001F9B4", "frail"), ("\U0001F3D9️", "bustle"), ("\U0001F60C", "jauntily"),
               ("\U0001F9CE", "crouch"), ("\U0001F914", "dilemma"), ("\U0001F43E", "trailing"),
               ("\U0001F628", "frantic"), ("\U0001F610", "solemnly")],
        remember="Growing old does not always mean a failing memory.",
        pick=[("Grandpa went out to buy a newspaper / medicine.", "newspaper"),
              ("Ravi followed Grandpa secretly / openly.", "secretly"),
              ("Grandpa gave Ravi a detective book / a chess set.", "detective book"),
              ("'Vitamin-M' stands for memory / medicine.", "memory")],
        blanks=[("\U0001F474", "Grandpa went out wearing a bright-yellow %s.", "cap"),
                ("\U0001F68C", "A stranger on the %s was wearing Grandpa's cap.", "bus"),
                ("\U0001F4D6", "Grandpa gifted Ravi a book of %s stories.", "detective"),
                ("\U0001F9E0", "Ravi's mother really needed %s-M for her memory.", "Vitamin")],
        ask=[("Who did Ravi have to look after?", "His elderly <b>grandfather</b>."),
             ("What did Ravi do when Grandpa went out?", "He <b>secretly followed him</b> to keep him safe."),
             ("Who really needs 'Vitamin-M'?", "Ravi's <b>mother</b>, who forgot Grandpa's birthday.")]),
    5: dict(  # The World of Limitless Possibilities (interview, Dr. Deepa Malik)
        teach="This chapter is an interview with Dr. Deepa Malik, India's first female Paralympic medallist. "
              "Paralysed waist-down after a spinal tumour at the age of 29, she chose to transform her life, took "
              "up para-athletics, and won a silver medal in shot-put at the 2016 Rio Paralympics. She shares how "
              "she overcame society's low expectations and now champions 'ability beyond disability', inclusivity "
              "and support for para-athletes.",
        points=[("\U0001F9BD", "A spinal tumour at 29 left Dr. Deepa Malik paralysed waist-down."),
                ("\U0001F3C5", "She took up para-athletics and won silver in shot-put at Rio 2016."),
                ("\U0001F4AA", "She overcame society's low expectations of disabled people."),
                ("\U0001F4E3", "She now champions 'ability beyond disability' and inclusivity.")],
        words=[("\U0001F504", "resilience"), ("\U0001F58B️", "indelible"), ("\U0001F9ED", "trailblazer"),
               ("\U0001F3C6", "accolades"), ("\U0001F6E1️", "fortitude"), ("\U0001F91D", "inclusivity"),
               ("\U0001F4E2", "advocating"), ("\U0001F680", "unleashed")],
        remember="Disability is not a limitation but a strength waiting to be unleashed.",
        pick=[("Dr. Deepa Malik is a Paralympian / Olympian.", "Paralympian"),
              ("She won her Rio medal in shot-put / swimming.", "shot-put"),
              ("She was paralysed after a spinal tumour / a fall.", "spinal tumour"),
              ("Her guiding thought is 'ability beyond disability' / 'no pain no gain'.", "ability beyond disability")],
        blanks=[("\U0001F3C5", "She won a %s medal at the 2016 Rio Paralympics.", "silver"),
                ("\U0001F9BD", "A spinal %s left her paralysed waist-down.", "tumour"),
                ("\U0001F9D7", "She turned obstacles into %s stones.", "stepping"),
                ("\U0001F4E3", "She advocates 'ability beyond %s'.", "disability")],
        ask=[("Who is Dr. Deepa Malik?", "India's <b>first female Paralympic medallist</b>."),
             ("What does 'ability beyond disability' mean?", "That <b>physical limits do not decide</b> one's potential."),
             ("How does she view setbacks?", "As <b>opportunities to prove</b> one's strength.")]),
    6: dict(  # Twin Melodies (play, Mitra Phukan)
        teach="In this play by Mitra Phukan, Shruti, a talented young violinist, secretly joins an Indo-Western "
              "fusion group, fearing that her strict father Nabin — a classical musician — will disapprove. When "
              "she finally tells him, he refuses angrily. But after her mother reminds him that he too once "
              "defied his own vocalist family to take up the violin, Nabin watches the group perform, is moved "
              "by their skill, and gives Shruti his full support.",
        points=[("\U0001F3BB", "Shruti secretly joins an Indo-Western fusion music group."),
                ("\U0001F61F", "She fears her strict, classical-musician father will disapprove."),
                ("\U0001F3B6", "Her mother reminds Nabin that he too once defied his family."),
                ("\U0001F44F", "Won over, Nabin watches the group and supports Shruti.")],
        words=[("\U0001F6AB", "desecration"), ("\U0001F620", "contempt"), ("\U0001F50A", "hubbub"),
               ("\U0001F501", "iterated"), ("\U0001F6E0️", "painstakingly"), ("\U0001F91D", "reconciliation"),
               ("\U0001F3BC", "crescendo"), ("\U0001F615", "cacophony")],
        remember="Tradition and modern art can live together in harmony.",
        pick=[("Shruti plays the violin / flute.", "violin"),
              ("Her father preferred classical / fusion music.", "classical"),
              ("Nabin's own family were vocalists / dancers.", "vocalists"),
              ("'Twin Melodies' blends tradition and modernity / past and future.", "tradition and modernity")],
        blanks=[("\U0001F3BB", "Shruti joined an Indo-Western %s group.", "fusion"),
                ("\U0001F468", "Her strict classical-musician father was named %s.", "Nabin"),
                ("\U0001F469", "It was her mother %s who changed his mind.", "Leela"),
                ("\U0001F44F", "In the end Nabin %s for Shruti's group.", "clapped")],
        ask=[("What kind of music did Shruti want to play?", "<b>Indo-Western fusion</b> music."),
             ("Why did Shruti fear telling her father?", "He was strict and valued only <b>classical music</b>."),
             ("What changed Nabin's mind?", "Leela reminded him he too once <b>defied family tradition</b>, and then he saw them perform.")]),
    7: dict(  # Carrier of Words (narrative non-fiction, on Khetaram)
        teach="This text honours Khetaram, a Gramin Dak Sewak (rural postman) who, for over fifteen years, has "
              "walked across the harsh Thar desert to deliver mail to remote hamlets near the Indo-Pakistan "
              "border. Trusted by the villagers, he reads out letters, writes replies and carries the money "
              "orders on which families depend. The chapter pays tribute to the quiet, invaluable service of "
              "postmen like him.",
        points=[("\U0001F3DC️", "Khetaram walks across the Thar desert to deliver mail to remote hamlets."),
                ("\U0001F4EC", "He is the sole, trusted link between villagers and their faraway families."),
                ("✍️", "He reads out letters and writes replies for the villagers."),
                ("\U0001F64F", "The chapter pays tribute to postmen like him.")],
        words=[("\U0001F3D8️", "hamlets"), ("\U0001F4CB", "stipulate"), ("\U0001F6A7", "inaccessible"),
               ("\U0001F4B8", "remitted"), ("\U0001F3DC️", "desolate"), ("\U0001F6AA", "threshold"),
               ("\U0001F3DC️", "arid"), ("\U0001F628", "dreads")],
        remember="Even the humblest service can hold a community together.",
        pick=[("Khetaram is a postman / a farmer.", "postman"),
              ("He delivers mail in the Thar desert / the Himalayas.", "Thar desert"),
              ("He travels to the hamlets on foot / by bus.", "on foot"),
              ("A torn corner of an envelope signalled news of death / a wedding.", "death")],
        blanks=[("\U0001F4EC", "Khetaram is a Gramin Dak %s.", "Sewak"),
                ("\U0001F3DC️", "He delivers mail across the %s desert.", "Thar"),
                ("\U0001F4B0", "Families depend on the %s orders he brings.", "money"),
                ("\U0001F4D6", "He reads out %s and writes replies for villagers.", "letters")],
        ask=[("Who is Khetaram?", "A <b>Gramin Dak Sewak</b> (rural postman) in the Thar desert."),
             ("Why do the villagers trust him?", "He faithfully delivers mail and money orders and <b>reads and writes letters</b> for them."),
             ("How does he treat news of death?", "He reads it <b>outside, twice, then tears</b> the letter to bits.")]),
    8: dict(  # Follow That Dream (a mother's letter, Irene Chua)
        teach="In this letter from Irene Chua's collection 'My Daughter, My Friend', a mother writes to her "
              "teenage daughter Ming about following one's dreams. She explains that reaching world-class skill "
              "takes about ten years of focused effort, sacrifice and burning conviction, and that the road is "
              "mostly uphill. She warns that many people let their dreams stay mere wishes, and that although "
              "dreams may change over a lifetime, they are always worth pursuing.",
        points=[("✉️", "A mother writes to her daughter Ming: 'By all means follow that dream.'"),
                ("⏳", "Reaching world-class skill takes about ten years of focused effort."),
                ("⛰️", "The road to a dream is uphill, needing effort, sacrifice and conviction."),
                ("\U0001F504", "Dreams may change over a lifetime, but are still worth pursuing.")],
        words=[("❗", "imperative"), ("\U0001F4AA", "conviction"), ("\U0001F3CA", "plunge"),
               ("\U0001F388", "buoyed up"), ("\U0001F97A", "wistfully"), ("\U0001F31F", "aspirations"),
               ("\U0001F4AD", "dreamscape"), ("\U0001F3AF", "singularly")],
        remember="A dream pursued with effort and conviction can come true.",
        pick=[("The letter is written by a mother / a teacher.", "mother"),
              ("Reaching world-class skill takes about ten / two years.", "ten"),
              ("The road to a dream is mostly uphill / easy.", "uphill"),
              ("For many people, dreams stay just wishes / goals.", "wishes")],
        blanks=[("✉️", "The mother writes the letter to her daughter %s.", "Ming"),
                ("⏳", "World-class skill needs about %s years of effort.", "ten"),
                ("⛰️", "The road to a dream is mostly %s.", "uphill"),
                ("\U0001F504", "Over the years, a person's %s may change.", "dreams")],
        ask=[("Who wrote the letter, and to whom?", "A <b>mother</b>, to her teenage daughter <b>Ming</b>."),
             ("How long does world-class skill take?", "About <b>ten years</b> of focused, intense effort."),
             ("Why do many dreams stay just dreams?", "People never move beyond <b>wishful thinking</b>.")]),
}

SUMMARY, QBANK = sheets("class9_english", DATA, "en")
