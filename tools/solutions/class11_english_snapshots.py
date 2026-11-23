"""Class 11 Snapshots (English): illustrated solution cards, chapters 1 to 5.

Snapshots is the NCERT Class 11 supplementary reader (NCERT code kesp1). Every
answer here is checked against the official NCERT chapter pages (kesp101 to
kesp105) that were downloaded and read. The prose, the play and the poems are
NOT reproduced; only the exercise answers are given, in our own words (at most a
short attributed phrase in quotes). Items that are the student's own opinion, a
discussion, a reading-aloud, an enactment, a map or an open writing/drawing task
are marked as own / "your own answer".
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
# The Summer of the Beautiful White Horse (William Saroyan)
def ch1():
    s = []
    s.append(card(1, "Understanding the Text", "8",
        do("\U0001F40E", "Two poor, honest Armenian boys and a stolen white horse."),
        answers((("The story has no breathless adventure or exciting action. What makes it interesting?",
                  "the warmth and " + key("gentle humour") + " — the lovable, 'crazy' cousin Mourad, the Garoghlanian pride in " + key("honesty") + ", and the quiet moral tug between the boys' longing to ride and their tribe's refusal to steal"),
                 ("Did the boys return the horse because they were conscience-stricken or because they were afraid?",
                  "out of " + key("conscience") + ", not fear — their family's eleven-centuries-old fame for honesty, and the trust farmer John Byro showed in that honesty instead of accusing them, made them return the horse"),
                 ("The story begins in a mood of nostalgia. Narrate an incident from your own childhood that might make an interesting story.",
                  own("Your own answer — recall a real happening from your early childhood and retell it warmly, as Aram looks back on that summer.")),
                 ("Locate Armenia and Assyria on the atlas and prepare a write-up on the Garoghlanian tribe.",
                  own("Your own project — use an atlas and the story's hints about the tribe's people, names, honesty, and their life of 'comical poverty'.")),
                 ("Try This Out: draw the picture of the horse rearing and bursting into a fury of speed.",
                  own("Your own drawing — picture the white horse on its hind legs, snorting, then racing across the field as the story describes.")))),
        tip("Honesty above all:", "the gentle charm of the tale is that two boys who adore the horse will not keep it, because no member of their tribe — famous for honesty — could ever be called a thief.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
# The Address (Marga Minco)
def ch2():
    s = []
    s.append(card(1, "Understanding the Text", "13",
        do("\U0001F6AA", "A daughter seeks her dead mother's belongings after the War."),
        answers((("'Have you come back? I thought that no one had come back.' Does this statement give a clue about the story?",
                  key("Yes") + " — it hints that the narrator is a Jewish survivor returning after the War, and that most people taken away did " + key("not come back") + "; Mrs Dorling never expected anyone to claim the goods she had taken"),
                 ("The story is divided into pre-War and post-War times. What hardships do you think the girl underwent?",
                  "pre-War: the fear of occupation and giving away belongings for 'safe-keeping'; post-War: the loss of her " + key("mother and home") + ", and a hard, lonely life in a small rented room"),
                 ("Why did the narrator want to forget the address?",
                  "severed from her old life and seen in the Dorlings' cold, tasteless rooms, the objects had " + key("lost all their value") + " and only brought pain, so she resolved to leave the past behind and move on"),
                 ("'The Address' is a story of human predicament that follows war. Comment.",
                  "war robs people of family, home and belongings; the deepest loss is of " + key("relationships and a way of life") + ", not mere things — and the narrator's dignified choice to forget shows quiet resilience (add your own view)"))),
        tip("Things without their life:", "the objects matter only because of the loved life attached to them; once that life is gone, the daughter sees that reclaiming them is pointless, and chooses to forget.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
# Mother's Day (J.B. Priestley)
def ch3():
    s = []
    s.append(card(1, "Understanding the Text", "33",
        do("\U0001F3AD", "A magical body-swap teaches a taken-for-granted mother's family a lesson."),
        answers((("What issues does this humorous, satirical play raise?",
                  "the " + key("servant-like, unappreciated status") + " of the mother/housewife, and the thoughtless, selfish way a husband and grown children take her for granted and give her orders"),
                 ("Does it caricature these issues, or are the problems genuine? How is it resolved? Do you agree?",
                  "the problems are " + key("genuine") + ", though treated with comic exaggeration (the body-swap); it is resolved when Mrs Fitzgerald, in Mrs Pearson's body, firmly makes the family " + key("respect her") + ", and Mrs Pearson vows to keep a firm hand (give your own view on the resolution)"),
                 ("If you were to write about these issues today, what incidents, examples and problems would you think of?",
                  own("Your own answer — think of real households you know and the ways a mother's work is still overlooked today.")),
                 ("Is drama a good medium for conveying a social message? Discuss.",
                  key("Yes") + " — live action, dialogue and humour engage an audience directly and make a message vivid and memorable (discuss and add your own reasons)"),
                 ("Read the play out in parts and enact it; discuss plays or films with a strong message of social reform.",
                  own("Your own classroom activity — assign parts, perform the play, and share films or plays you have seen that carry a reform message.")))),
        tip("A firm hand, not a servant:", "the comedy hides a real point — a mother is not a servant; the family learns to value and respect her only after she, through Mrs Fitzgerald, firmly refuses to be taken for granted.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
# Birth (A.J. Cronin)
def ch4():
    s = []
    s.append(card(1, "Understanding the Text", "38",
        do("\U0001FA7A", "A young doctor fights to bring a stillborn baby to life."),
        answers((("'I have done something; oh, God! I've done something real at last.' Why does Andrew say this? What does it mean?",
                  "after reviving the " + key("stillborn baby") + " by his own desperate effort — the hot-and-cold water and artificial respiration — he feels he has at last done something " + key("truly worthwhile") + " as a doctor; it renews his faith in his vocation after dull, disappointing days"),
                 ("There is a great difference between textbook medicine and the world of a practising physician. Discuss.",
                  "a textbook gives theory; real practice demands quick thinking, " + key("improvisation") + " and nerve under pressure — Andrew recalled a Samaritan case and improvised with basins of water to save a life (discuss with your own examples)"),
                 ("Do you know of any incident when someone was brought back from the brink of death through medical help? Discuss organ transplant and regeneration.",
                  own("Your own discussion — share a real incident you know of, and read up on life-saving procedures like resuscitation, organ transplant and organ regeneration.")))),
        tip("Theory meets the real world:", "Andrew's triumph is not in what he learned from books but in refusing to give up — and that hands-on, stubborn effort is what finally makes him feel like a true doctor.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
# The Tale of Melon City (Vikram Seth)
def ch5():
    s = []
    s.append(card(1, "Understanding the Text", "44",
        do("\U0001F348", "A 'just and placid' king's literal justice ends in absurdity."),
        answers((("Narrate 'The Tale of Melon City' in your own words.",
                  "a 'just' king's new arch knocks off his crown; he orders a chain of people hanged — builder, workmen, masons, architect — each blaming the next, until the blame returns to the " + key("king himself") + "; the noose fits only the tall king, who is hanged by his own decree, and the crowd then crowns a " + key("melon") + " as the next ruler (retell fully in your own words)"),
                 ("What impression would you form of a state where the king was 'just and placid'?",
                  "ironically, his calm 'justice' is " + key("rigid, literal and foolish") + "; such a weak, whimsical ruler makes the state absurd and unstable — 'just and placid' becomes a mockery"),
                 ("How, according to you, can peace and liberty be maintained in a state?",
                  own("Your own view — think of just laws, good and wise governance, and the people's own sense and participation.")),
                 ("Suggest a few instances in the poem that highlight humour and irony.",
                  "the arch built too low knocking off the crown; the " + key("chain of blame") + " that circles back to the king; the wise man too old to walk or see; the idea of hanging the arch; the noose fitting only the king; and an " + key("idiot choosing a melon") + " as king"),
                 ("The tale is narrated in verse. Find similar examples in your own language and share them.",
                  own("Your own answer — collect ballads or verse-tales in your language that tell a story, and share them in class.")))),
        tip("Justice turned to nonsense:", "Vikram Seth's light verse mocks a ruler whose blind, literal idea of 'justice' destroys him — and a people so indifferent that they happily accept a melon as king.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Summer of the Beautiful White Horse.pdf",
         title="The Summer of the Beautiful White Horse",
         unit="Snapshots &middot; Trust and Honesty", build=ch1),
    dict(number=2, file="02 - The Address.pdf",
         title="The Address",
         unit="Snapshots &middot; War and Memory", build=ch2),
    dict(number=3, file="03 - Mother's Day.pdf",
         title="Mother’s Day",
         unit="Snapshots &middot; A Mother's Rights", build=ch3),
    dict(number=4, file="04 - Birth.pdf",
         title="Birth",
         unit="Snapshots &middot; A Doctor's Triumph", build=ch4),
    dict(number=5, file="05 - The Tale of Melon City.pdf",
         title="The Tale of Melon City",
         unit="Snapshots &middot; Justice and Absurdity", build=ch5),
]

SOLUTIONS = CHAPTERS
