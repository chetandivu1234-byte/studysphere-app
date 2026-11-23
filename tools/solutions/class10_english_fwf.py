"""Class 10 Footprints without Feet (English supplementary reader): illustrated
solution cards for the nine stories and the play.

Footprints without Feet is the NCERT Class 10 supplementary reader (NCERT code
jefp1). Every answer here is checked against the official NCERT chapter pages
(jefp101 to jefp109) that were downloaded and read. The prose, the play and all
literary lines are NOT reproduced; only the exercise answers (Read and Find Out,
Think about it, Talk about it) are given, in our own words, with at most a short
attributed phrase in quotation marks. Items that are the child's own opinion, a
class discussion, a prediction or an open writing task are marked with own().
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# A Triumph of Surgery (James Herriot)
def ch1():
    s = []
    s.append(card(1, "Read and Find Out", "1 to 5",
        do("\U0001F415", "The questions set within the story."),
        answers((("Why is Mrs Pumphrey worried about Tricki?",
                  "he has grown " + key("hugely fat and listless") + ", with no energy — she fears he is seriously ill"),
                 ("What does she do to help him? Is she wise in this?",
                  "she " + key("overfeeds him") + " with rich extras — malt, cod-liver oil, Horlicks, cream cakes and chocolates; " + key("no") + ", this is the very cause of his trouble"),
                 ("Who does ‘I’ refer to in this story?",
                  "the narrator, " + key("Mr Herriot") + ", the veterinary surgeon"),
                 ("Is the narrator as rich as Tricki’s mistress?",
                  key("No") + " — he is a hard-working vet of modest means, not wealthy like Mrs Pumphrey"),
                 ("How does he treat the dog?",
                  "he keeps Tricki in his surgery, gives " + key("only water for two days") + ", then plenty of exercise and normal food with the other dogs — " + key("no medicine at all")),
                 ("Why is he tempted to keep Tricki as a permanent guest?",
                  "the stream of gifts — " + key("fresh eggs, wine and brandy") + " — turned mealtimes into days of great comfort"),
                 ("Why does Mrs Pumphrey call the recovery ‘a triumph of surgery’?",
                  "she imagines a " + key("difficult operation") + " cured him; she never learns the real cure was simple diet and exercise"))),
        tip("The real cure:", "Tricki’s only illness was overfeeding and no exercise — so Mr Herriot cures him without any surgery at all, and the title is gently ironic.")))
    s.append(card(2, "Think About It", "6",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("What kind of person is the narrator? Is he tactful as well as full of common sense?",
                  key("Yes") + " — he is practical and kind, sees that greed and overfeeding are the real problem, and handles the anxious Mrs Pumphrey firmly yet gently"),
                 ("Do you think Tricki was happy to go home? What will happen now?",
                  "he leapt joyfully to his mistress, so he was glad to see her; the worry is that she may " + key("pamper and overfeed him again")),
                 ("Is this a real-life episode, mere fiction, or a mixture of both?",
                  "most likely " + key("a mixture") + " — Herriot was a real vet, so it draws on real experience but is shaped into a light, humorous story"))),
        tip("Tact and sense:", "the vet never scolds Mrs Pumphrey outright; he quietly removes the dog from the pampering that was harming it, which shows both kindness and common sense.")))
    s.append(card(3, "Talk About It", "7",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own opinion. Think about whether foolishly indulgent people can harm others; "
            "whether some parents, like Mrs Pumphrey, over-pamper their children; and what you would have done "
            "as a member of her staff, as a neighbour, or in the narrator’s place. There is no single right answer — "
            "give reasons for what you think.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# The Thief's Story (Ruskin Bond)
def ch2():
    s = []
    s.append(card(1, "Read and Find Out", "8 to 10",
        do("\U0001F9D1", "The questions set within the story."),
        answers((("Who does ‘I’ refer to in this story?",
                  "the young thief who calls himself " + key("Hari Singh") + " — a false name he changes every month"),
                 ("What is he ‘a fairly successful hand’ at?",
                  key("stealing") + " — he is an experienced young thief, though only fifteen"),
                 ("What does he get from Anil in return for his work?",
                  "food and shelter, and — more valuable — Anil begins to " + key("teach him to read, write and add")),
                 ("How does the thief think Anil will react to the theft?",
                  "he expects Anil’s face to show not anger but " + key("a touch of sadness") + " at the loss of trust"),
                 ("What does he say about people’s different reactions when robbed?",
                  "the " + key("greedy man shows fear") + ", the " + key("rich man shows anger") + ", and the " + key("poor man shows acceptance")),
                 ("Does Anil realise he has been robbed?",
                  key("Yes") + " — the note he gives next morning is still " + key("wet from the rain") + ", yet he says nothing, showing he knew"))),
        tip("A quiet forgiveness:", "Anil never accuses Hari; by paying him and offering to teach him to write, he silently forgives the theft and wins the boy’s loyalty.")))
    s.append(card(2, "Think About It", "13",
        do("\U0001F4DD", "Comprehension questions after the story."),
        answers((("What are Hari Singh’s reactions to the prospect of an education? Do they change?",
                  "at first he values learning as a way to achieve more; later he realises an education can make him a " + key("big, respected man") + ", worth far more than stolen money — this is what makes him " + key("return to Anil")),
                 ("Why does Anil not hand the thief over to the police?",
                  "he chooses to forgive and reform the boy through " + key("trust and education") + " rather than punishment"),
                 ("Would most people have done so? How is Anil different?",
                  "most employers would report a thief; Anil is " + key("unusually trusting and kind-hearted") + ", caring more about changing the boy than about the money"))),
        tip("Trust over punishment:", "Anil’s faith in Hari does what fear never could — the boy comes back not from guilt but because he wants the better life that learning can give.")))
    s.append(card(3, "Talk About It", "13",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own opinion: whether people like Anil and Hari are found only in fiction or also "
            "in real life; whether it matters that Anil is a struggling writer; what circumstances might turn a "
            "boy into a thief; and where the story is set and which language the characters really speak (the names "
            "Hari Singh, Anil and the Jumna/Lucknow setting suggest Hindi or Urdu).")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# The Midnight Visitor (Robert Arthur)
def ch3():
    s = []
    s.append(card(1, "Read and Find Out", "14 to 16",
        do("\U0001F575️", "The questions set within the story."),
        answers((("How is Ausable different from other secret agents?",
                  "he is " + key("fat and unromantic") + ", speaks with an American accent, lives in a dull sixth-floor room, and gets his messages by an ordinary phone call — nothing like the spies of books"),
                 ("Who is Fowler, and what is his first authentic thrill of the day?",
                  "Fowler is a " + key("young writer") + " following Ausable; his first real thrill is seeing " + key("Max standing in the room with a pistol")),
                 ("How has Max got in?",
                  "he used a " + key("passkey") + " to enter the room"),
                 ("How does Ausable say Max got in?",
                  "he invents a story that Max climbed in from a " + key("balcony") + " belonging to the next apartment — a balcony that does not exist"))),
        tip("A trap in a story:", "Ausable’s whole ‘balcony’ tale is invented on the spot so that Max will believe there is a ledge to escape onto when the ‘police’ knock.")))
    s.append(card(2, "Think About It", "18",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("‘Ausable did not fit any description of a secret agent Fowler had ever read.’ Comment.",
                  "spies in books are usually lean, dashing and mysterious; Ausable is fat, plain and ordinary — the story shows that " + key("wit matters more than looks")),
                 ("How does Ausable make Max believe there is a balcony?",
                  "with a " + key("detailed, complaining account") + " — it is the second intruder this month, the balcony belongs to the next flat, the management promised to block it — the detail makes the lie convincing"),
                 ("When did Ausable think up his plan? Was it worked out from the beginning?",
                  "most likely " + key("not planned in advance") + " — he showed great presence of mind and built the trick step by step, using the waiter’s expected knock as it happened"))),
        tip("Presence of mind:", "Ausable survives not by a gun but by thinking fast and calmly under threat — he turns Max’s own fear and a harmless knock at the door into an escape that kills him.")))
    s.append(card(3, "Talk About It", "18 and 19",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask you to discuss ‘presence of mind’ — to give an example from your own experience, and to say "
            "what you would do in sudden situations such as a kitchen fire, a child choking, an appliance giving "
            "out sparks, or a family member not returning on time. Your answers will be your own; the key idea is "
            "that staying calm and thinking ahead helps you act wisely in a crisis.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# A Question of Trust (Victor Canning)
def ch4():
    s = []
    s.append(card(1, "Read and Find Out", "20 to 22",
        do("\U0001F510", "The questions set within the story."),
        answers((("What does Horace Danby like to collect?",
                  "rare and expensive " + key("books")),
                 ("Why does he steal every year?",
                  "to get the money to " + key("secretly buy the rare books") + " he loves, through an agent"),
                 ("Who is speaking to Horace Danby?",
                  "a " + key("young woman in red") + " who pretends to be the lady of the house — she is really " + key("another thief")),
                 ("Who is the real culprit in the story?",
                  "the " + key("clever young woman") + " who tricks Horace into opening the safe and takes the jewels herself"))),
        tip("The thief outwitted:", "Horace thinks he is helping the lady of the house; in fact a smarter thief uses his own skill to rob the safe and leaves him to take the blame.")))
    s.append(card(2, "Think About It", "25",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("Did you suspect, before the end, that the lady was not who Horace thought? If so, when?",
                  key("Your own answer") + " — clues include her ease with the dog, her calm amusement at meeting a burglar, and her getting him to open the safe for her"),
                 ("What subtle ways does the lady use to deceive Horace? Why does he not suspect?",
                  "she " + key("acts as if she owns the house") + " — pets the dog Sherry, straightens the ornaments, and speaks with easy authority; Horace is off guard because he is desperate to avoid prison"),
                 ("Why is ‘good and respectable but not completely honest’ apt for Horace?",
                  "he seems a " + key("decent, mild citizen") + " who steals only once a year and only from the rich, for books — not a typical greedy or violent thief"),
                 ("He was a meticulous planner, yet he faltered. Where did he go wrong?",
                  "trusting the ‘lady’, he " + key("took off his gloves") + " and opened the safe bare-handed, leaving fingerprints all over the room"))),
        tip("Honour among thieves?", "the title is ironic — Horace trusts a fellow thief and is betrayed, which is why he now hates to hear the phrase ‘honour among thieves’.")))
    s.append(card(3, "Talk About It", "25",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own opinion: whether Horace Danby was unfairly punished or got what he deserved, "
            "and whether good intentions can ever justify a wrong action. Give reasons for what you think — there "
            "is no single correct answer.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# Footprints without Feet (H.G. Wells)
def ch5():
    s = []
    s.append(card(1, "Read and Find Out", "26 to 28",
        do("\U0001F463", "The questions set within the story."),
        answers((("How did the invisible man first become visible?",
                  "he " + key("stepped in mud") + ", so his bare feet left footprints that two boys could follow"),
                 ("Why was he wandering the streets?",
                  "he was a " + key("homeless wanderer") + " — invisible, with no clothes and no money, after setting his landlord’s house on fire to escape"),
                 ("Why does Mrs Hall find the scientist eccentric?",
                  "he keeps his face wrapped in " + key("bandages and dark glasses") + ", wants solitude, has a strange appearance and an irritable temper"),
                 ("What curious episode occurs in the study?",
                  "a clergyman and his wife hear money being taken from the desk but find the room " + key("empty") + " — the housekeeping money is gone with no one in sight"),
                 ("What other extraordinary things happen at the inn?",
                  "the scientist’s " + key("furniture seems to come alive") + " — his hat flies at Mrs Hall and a chair charges at her and pushes the couple out of the room"))),
        tip("Footprints without feet:", "Griffin is invisible, so only the muddy prints and the moving objects reveal that someone unseen is there — the title names this eerie idea exactly.")))
    s.append(card(2, "Think About It", "31",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("‘Griffin was rather a lawless person.’ Comment.",
                  key("True") + " — he sets fire to his landlord’s house in revenge, steals from a shop and the clergyman, and attacks the shopkeeper and the constable; he uses his gift only for selfish, criminal ends"),
                 ("How would you assess Griffin as a scientist?",
                  "he is " + key("brilliant but misguided") + " — a gifted scientist who discovers invisibility, yet he wastes his genius on crime instead of using it for good"))),
        tip("Genius misused:", "the story warns that great ability without conscience is dangerous — Griffin’s science makes him powerful but not good.")))
    s.append(card(3, "Talk About It", "31",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own thoughts and some science discussion: whether you would like to be invisible "
            "and its advantages and disadvantages; invisible forces around us such as magnetism; and why glass or "
            "water is transparent. Your opinions are your own; for the science, discuss light passing through "
            "matter and whether a whole human body could ever really be made transparent.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
# The Making of a Scientist (Robert W. Peterson)
def ch6():
    s = []
    s.append(card(1, "Read and Find Out", "32 to 35",
        do("\U0001F98B", "The questions set within the story."),
        answers((("How did a book become a turning point in Richard Ebright’s life?",
                  "the book " + key("‘The Travels of Monarch X’") + " told how monarch butterflies migrate and opened the whole world of science to him"),
                 ("How did his mother help him?",
                  "she " + key("encouraged his curiosity") + " — took him on trips, bought telescopes, microscopes and other equipment, and spent evenings helping him learn"),
                 ("What lesson does Ebright learn when he wins nothing at a science fair?",
                  "that a neat display is not enough — the winners had done " + key("real experiments") + ", so he must do genuine scientific work"),
                 ("What experiments and projects does he then undertake?",
                  "raising monarchs, testing why a viral disease kills caterpillars, the " + key("viceroy–monarch mimicry") + " test, and finding the purpose of the " + key("gold spots on a monarch pupa")),
                 ("What qualities go into the making of a scientist?",
                  "a " + key("first-rate mind, curiosity") + ", and the " + key("will to win for the right reasons")))),
        tip("The right reasons:", "Ebright wanted to win not for a prize but to do the best job he could — the story shows that curiosity and honest effort, not just cleverness, make a scientist.")))
    s.append(card(2, "Think About It", "38",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("How can one become a scientist, an economist, a historian? Does it just involve reading books?",
                  key("No") + " — reading alone is not enough; it needs " + key("observing, thinking, questioning and doing experiments") + ", as Ebright’s career shows"),
                 ("Discuss Richard Ebright’s work in the light of what you have studied about cells and DNA.",
                  key("Your own answer") + " — relate his discovery to how DNA, the ‘blueprint for life’ in a cell’s nucleus, controls the form and function of the cell"),
                 ("Which field would you like to work in, like Ebright, and why?",
                  own("Choose a field of science or study that interests you and explain why — this is your own answer.")))),
        tip("More than books:", "Ebright’s gold-spot experiments led all the way to a new theory of how a cell reads its DNA — proof that hands-on inquiry, not memorising, drives real science.")))
    s.append(card(3, "Talk About It", "38",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These invite you to try answering children’s science questions (What is DNA fingerprinting? How do "
            "honeybees find their hives? Why does rain fall in drops?) and to share your own wonderings with the "
            "class. The book gives Professor Yash Pal and Dr Rahul Pal’s answers on page 68 — compare yours with "
            "theirs. Your questions and answers will be your own.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
# The Necklace (Guy de Maupassant)
def ch7():
    s = []
    s.append(card(1, "Read and Find Out", "39 to 43",
        do("\U0001F48E", "The questions set within the story."),
        answers((("What kind of person is Mme Loisel — why is she always unhappy?",
                  "she is " + key("pretty but discontented") + ", feeling she was born for luxury; she is unhappy because her modest, clerk’s-household life never matches her dreams"),
                 ("What kind of person is her husband?",
                  "a " + key("simple, contented and loving clerk") + " — he is happy with little and gives up his own savings to please her"),
                 ("What fresh problem disturbs Mme Loisel after the dress?",
                  "she has " + key("no jewels") + " to wear to the ball and dreads looking poor among rich women"),
                 ("How is that problem solved?",
                  "she " + key("borrows a diamond necklace") + " from her friend Mme Forestier"),
                 ("What do M. and Mme Loisel do when the necklace is lost?",
                  "they " + key("search everywhere") + " and he retraces their route; then they decide to " + key("replace it secretly")),
                 ("How do they replace the necklace?",
                  "they buy a new diamond necklace for " + key("thirty-six thousand francs") + ", borrowing heavily and sinking into debt"))),
        tip("A costly pride:", "Matilda borrows the necklace to look rich for one night; losing it costs the couple ten years of hard, poor living to repay the debt.")))
    s.append(card(2, "Think About It", "46",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("The course of the Loisels’ life changed due to the necklace. Comment.",
                  "one lost necklace turned a comfortable couple into " + key("ten years of poverty and toil") + " — the whole story turns on that single small accident"),
                 ("What was the cause of Matilda’s ruin? How could she have avoided it?",
                  "her " + key("vanity and discontent") + "; she could have avoided it by being content, by not borrowing, or simply by " + key("telling Mme Forestier the truth") + " at once"),
                 ("What would have happened if she had confessed to her friend that she had lost it?",
                  "she would have learned the necklace was " + key("only an imitation worth five hundred francs") + " and spared herself the ruinous debt and ten lost years"))),
        tip("The bitter irony:", "the diamonds Matilda replaced at such huge cost were false all along — her pride and her silence, not real jewels, destroyed her youth.")))
    s.append(card(3, "Talk About It", "46",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own views: what clues show the characters are really speaking French, not English; "
            "and your thoughts on the sayings ‘Honesty is the best policy’ and ‘We should be content with what "
            "life gives us’, in the light of Matilda’s story. Give reasons for what you think.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
# Bholi (K.A. Abbas)
def ch8():
    s = []
    s.append(card(1, "Read and Find Out", "47 to 51",
        do("\U0001F469‍\U0001F3EB", "The questions set within the story."),
        answers((("Why is Bholi’s father worried about her?",
                  "she has " + key("neither good looks nor intelligence") + " — a childhood fall and small-pox left her slow and pock-marked, and she stammers, so he fears she will never marry"),
                 ("For what unusual reasons is Bholi sent to school?",
                  "her father, a revenue official, must set an example to the village; her mother agrees only because Bholi is " + key("unlikely to marry anyway") + ", so ‘let the teachers worry about her’"),
                 ("Does Bholi enjoy her first day at school?",
                  "she is " + key("frightened at first") + " and cries, but the colourful pictures and the kind teacher fill her with " + key("new hope")),
                 ("Does she find her teacher different from the people at home?",
                  key("Yes") + " — the teacher is " + key("gentle, patient and encouraging") + ", calling her softly and praising her, unlike the family who mocked and neglected her"),
                 ("Why do Bholi’s parents accept Bishamber’s marriage proposal?",
                  "he is a " + key("well-to-do grocer asking no dowry") + ", so they think Bholi is lucky to get him despite his age and limp"),
                 ("Why does the marriage not take place?",
                  "seeing her pock-marks, Bishamber " + key("demands five thousand rupees") + "; Bholi refuses to marry such a greedy man and " + key("throws away the garland")))),
        tip("A teacher’s gift:", "the teacher’s kindness awakens Bholi’s courage and voice — by the end the ‘simpleton’ speaks without a stammer and refuses an unjust marriage.")))
    s.append(card(2, "Think About It", "55",
        do("\U0001F914", "Comprehension questions after the story."),
        answers((("What made Bholi feel she was going to a better place than her home?",
                  "for the first time she got a " + key("clean dress, a bath and oiled hair") + " and was treated with care, so she sensed school might be kinder than home"),
                 ("How did Bholi’s teacher change the course of her life?",
                  "she gave Bholi " + key("confidence, education and self-respect") + ", curing her fear and stammer and inspiring her to become a teacher herself"),
                 ("Why did Bholi first agree to the unequal match, and why did she later reject it?",
                  "she agreed for her " + key("father’s honour") + "; she rejected it when Bishamber’s " + key("greed for dowry") + " showed him to be mean and contemptible — proof she now has courage and self-worth"),
                 ("Why is she called Sulekha again near the end?",
                  "using her real name marks her " + key("transformation") + " — she is no longer ‘Bholi the simpleton’ but a confident, dignified young woman"),
                 ("Are girl children treated at par with boys? (poster task)",
                  own("This is a discussion and a group poster task on the ‘Beti Bachao Beti Padhao’ scheme — read about the scheme and make your poster in a group of four.")))),
        tip("From simpleton to Sulekha:", "the name change is the heart of the story — education turns a neglected, voiceless girl into a person who can stand up for herself.")))
    s.append(card(3, "Talk About It", "55",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own views: how you can help change the social attitudes shown in the story; "
            "whether girls and boys should have the same rights, duties and privileges, and how society sometimes "
            "treats them differently; and which language the characters are really speaking (the names and words "
            "point to Hindi/Punjabi). Give reasons for what you think.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
# The Book That Saved the Earth (Claire Boiko)
def ch9():
    s = []
    s.append(card(1, "Read and Find Out", "56 to 59",
        do("\U0001F4DA", "The questions set within the play."),
        answers((("Why was the twentieth century called the ‘Era of the Book’?",
                  "because there were " + key("books about everything") + " — they taught, illustrated and informed people on every subject"),
                 ("Who tried to invade the earth in the twenty-first century?",
                  "the " + key("Martians") + ", led by the Great and Mighty Think-Tank, planned to invade Earth in 2040"),
                 ("What guesses does Think-Tank make about the books found on Earth?",
                  "he first thinks the library is a " + key("refreshment stand") + " and that the books are " + key("sandwiches") + ", then that they are for ear communication, and finally that they hold a secret code"))),
        tip("A comedy of errors:", "Think-Tank is sure he is never wrong, so he turns a public library into ‘sandwiches’ and a book of nursery rhymes into a dangerous Earthling code.")))
    s.append(card(2, "Think About It", "67",
        do("\U0001F914", "Comprehension questions after the play."),
        answers((("How does Noodle avoid offending Think-Tank yet still correct his mistakes?",
                  "he is " + key("respectful and tactful") + " — he calls his ideas ‘insignificant’ or ‘cloudy’ bits of data and lets Think-Tank take the credit, so the ruler never feels corrected"),
                 ("How does Think-Tank misinterpret innocent nursery rhymes as threats?",
                  "‘Mistress Mary’ becomes " + key("growing crops of silver and explosives") + "; ‘Hey diddle diddle’ becomes animals trained for " + key("space attacks") + "; and Humpty Dumpty’s ‘great fall’ he reads as a plot to capture him"),
                 ("Do you think books are being replaced by electronic media? Can we do away with books?",
                  own("Give your own opinion, with reasons — for example that e-media is convenient but books still have a lasting value.")),
                 ("Why are books called a man’s best companion? Which is your favourite book and why?",
                  own("Write a short paragraph on your favourite book and why books are good companions — this is your own answer.")))),
        tip("Nonsense saves the day:", "because Think-Tank cannot admit a mistake, a harmless Mother Goose book frightens the Martians away — the play pokes fun at pride that will not learn.")))
    s.append(card(3, "Talk About It", "67",
        do("\U0001F5E3️", "Discussion questions — share your own views."),
        own("These ask for your own thoughts: a time when you misinterpreted a word or action and how you cleared "
            "up the misunderstanding; and whether English is really the aliens’ language and what their own "
            "language might be. Your answers will be your own.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - A Triumph of Surgery.pdf",
         title="A Triumph of Surgery", unit="Footprints without Feet &middot; Pets and People", build=ch1),
    dict(number=2, file="02 - The Thief's Story.pdf",
         title="The Thief’s Story", unit="Footprints without Feet &middot; Trust and Change", build=ch2),
    dict(number=3, file="03 - The Midnight Visitor.pdf",
         title="The Midnight Visitor", unit="Footprints without Feet &middot; Wit and Suspense", build=ch3),
    dict(number=4, file="04 - A Question of Trust.pdf",
         title="A Question of Trust", unit="Footprints without Feet &middot; Crime and Cunning", build=ch4),
    dict(number=5, file="05 - Footprints without Feet.pdf",
         title="Footprints without Feet", unit="Footprints without Feet &middot; Science and Conscience", build=ch5),
    dict(number=6, file="06 - The Making of a Scientist.pdf",
         title="The Making of a Scientist", unit="Footprints without Feet &middot; Curiosity and Science", build=ch6),
    dict(number=7, file="07 - The Necklace.pdf",
         title="The Necklace", unit="Footprints without Feet &middot; Pride and Consequence", build=ch7),
    dict(number=8, file="08 - Bholi.pdf",
         title="Bholi", unit="Footprints without Feet &middot; Courage and Dignity", build=ch8),
    dict(number=9, file="09 - The Book That Saved the Earth.pdf",
         title="The Book That Saved the Earth", unit="Footprints without Feet &middot; Books and Imagination", build=ch9),
]

SOLUTIONS = CHAPTERS
