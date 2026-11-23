"""Class 11 History — "Themes in World History": illustrated solution cards.

Same house style as class10_hist.py. Every answer is checked against the official
NCERT chapter PDFs (kehs1 series, Reprint 2026-27) that were downloaded and read.
The "Answer in brief" and "Answer in a short essay" exercises printed in the book
are the source of truth; questions that depend on the student's own writing, an
imagined account, a map, a comparison essay, a discussion or source-based research
are marked own(...) instead of inventing an answer. Literary lines and sources are
never reproduced verbatim. This book has no matching exercises, so match() is not
used.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Mesopotamia, its land and its cities", "2 to 13",
        do("\U0001F3DB️", "Answer about the land between the rivers and why cities grew there."),
        answers((("What was Mesopotamia, and where was it?", "the land between the " + key("Euphrates and Tigris") + " rivers, now part of " + key("Iraq") + "; the name comes from the Greek " + key("mesos (middle) and potamos (river)")),
                 ("Why did cities grow there if it was not just rural prosperity?", "an urban economy needs more than food — " + key("trade, manufactures and services") + ", a " + key("division of labour") + ", organised transport and storage, and written records; city people depend on one another"),
                 ("Why was long-distance trade so important to the south?", "the south had rich food resources but " + key("few minerals") + " — no good stone, wood or metal — so Mesopotamians traded textiles and grain for " + key("wood, copper, tin, silver, gold and stone") + " from Turkey, Iran and across the Gulf"),
                 ("Why were mobile animal herders not a threat to town life?", "herders and farmers were " + key("interdependent") + " — herders gave animals, cheese, leather and meat for grain and tools, and their flocks' manure helped farmers; nomads also came as harvest labourers or soldiers and often settled, as at " + key("Mari")))),
        tip("A bronze-age start:", "the earliest Mesopotamian cities date to about 3000 BCE, the bronze age; bronze is an alloy of copper and tin, both of which had to be fetched from far away.")))
    s.append(card(2, "Writing, seals and the first cities", "13 to 20",
        do("\U0001F4DC", "Answer about how writing and city life grew together."),
        answers((("When and why did writing begin?", "the first clay tablets were written around " + key("3200 BCE") + " at " + key("Uruk") + ", with picture-like signs and numbers — lists of oxen, fish and grain; writing began because " + key("city life needed records") + " of transactions"),
                 ("What was cuneiform?", "a script of " + key("wedge-shaped signs") + " pressed into wet clay with a reed; the name is from the Latin " + key("cuneus (wedge) and forma (shape)") + "; by about 2600 BCE the signs were cuneiform and the language was Sumerian"),
                 ("How did the languages change?", "Sumerian was gradually replaced by " + key("Akkadian") + " after about 2400 BCE; cuneiform writing in Akkadian stayed in use until about the " + key("first century CE")),
                 ("What was the cylinder seal, and why did it matter?", "a carved " + key("cylindrical stone") + ", pierced and rolled over wet clay to leave a continuous picture; it sealed packages and, on a letter, was a " + key("mark of authenticity") + " — the sign of a city dweller's role in public life"))),
        tip("Why so few could read:", "there were hundreds of complex signs to learn, so very few Mesopotamians were literate; if a king could read, he had it boasted of in his inscriptions.")))
    s.append(card(3, "Temples, kings, Mari and the legacy", "16 to 28",
        do("\U0001F451", "Answer about rulers, the trading town of Mari, and what Mesopotamia left the world."),
        answers((("Why was the early temple much like a house?", "the temple was the " + key("house of a god") + ", built in brick with rooms round a courtyard like an ordinary dwelling, and the god was treated as a householder and landowner — but its outer walls went " + key("in and out at intervals") + ", which no ordinary house had"),
                 ("How did war leaders become kings?", "successful war chiefs shared out loot and took captives; in time they " + key("beautified temples") + ", organised trade and distribution, and gained the status and authority to " + key("command the community")),
                 ("Why is Mari a good example of a trading town?", "it stood upstream on the Euphrates in a " + key("pastoral zone") + "; its " + key("Amorite") + " kings prospered by taxing boats carrying wood, copper, tin, wine and oil — though the kingdom was not militarily strong"),
                 ("What is Mesopotamia's greatest legacy?", "its scholarly tradition of " + key("time-reckoning and mathematics") + " — the year of " + key("12 months") + ", the month of four weeks, the day of " + key("24 hours") + " and the hour of 60 minutes all come from the Mesopotamians"))),
        tip("An early library:", "the Assyrian king Assurbanipal (668-627 BCE) collected a library at Nineveh of about 1,000 texts — some 30,000 tablets — grouped by subject.")))
    s.append(card(4, "Answer in brief and essay", "28",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why do we say natural fertility and food production were not the causes of early urbanisation? (Q1)", "because a city rests on " + key("more than food") + " — trade, crafts, services, a division of labour, social organisation and writing; the south even lacked rainfall and minerals, so prosperity alone could not make cities"),
                 ("Which were necessary conditions, causes and outcomes of urbanisation? (Q2)", "necessary conditions: " + key("highly productive agriculture and water transport") + "; causes: the " + key("lack of metal and stone") + " and the military power of kings; outcomes: the " + key("division of labour and the use of seals")),
                 ("Which new institutions depended on the king's initiative? (Q5)", "organising " + key("long-distance trade") + " and foreign expeditions, building and maintaining " + key("temples") + ", waging war and sharing out loot, and keeping written records — kingship organised trade and writing"),
                 ("What do ancient stories tell us about Mesopotamia? (Q6)", "the " + key("Gilgamesh Epic") + " shows the pride people took in their city walls, and the epic of " + key("Enmerkar") + " links kingship with the organisation of trade and the invention of writing"))),
        own("Q3 (Roman housewife) does not appear here; the imaginative and open parts — the flood-myth activity, listing specialists for the Warka Head, and tracing the palace route — are for your own writing and research.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The Roman Empire and its government", "38 to 45",
        do("\U0001F3DB️", "Answer about how the Roman Empire was organised."),
        answers((("Which two superpowers ruled this world, and what divided them?", "the empires of " + key("Rome and Iran") + " (the Parthians, then the Sasanians); they lay next to each other, separated by a narrow strip of land along the river " + key("Euphrates")),
                 ("Who were the three main 'players' in Roman political history?", "the " + key("emperor") + ", the " + key("aristocracy (the Senate)") + " and the " + key("army") + "; an emperor's success depended on his control of the army, and when armies were divided the result was usually civil war"),
                 ("What was the Principate?", "the regime founded by " + key("Augustus") + ", the first emperor, in " + key("27 BCE") + "; though he was the sole ruler, the fiction was kept that he was only the 'leading citizen' (Princeps), out of respect for the Senate"),
                 ("How did the emperor govern such a vast territory?", "through the " + key("urbanisation") + " of the empire — cities taxed the countryside around them, and the " + key("local upper classes") + " collaborated in administering their own territories and raising taxes"))),
        tip("A paid army:", "unlike Iran's conscripted army, Rome had a paid professional army (about 600,000 by the fourth century) where soldiers served a minimum of 25 years.")))
    s.append(card(2, "Roman society, economy and late antiquity", "44 to 54",
        do("\U0001FACE", "Answer about Roman society, work, and the empire's last centuries."),
        answers((("How independent were women in the Roman world?", "they had " + key("considerable legal rights") + " — a wife kept full rights in her father's property, became an independent owner on his death, and the married couple was " + key("two financial entities, not one") + "; divorce was relatively easy"),
                 ("How did Rome control its workers?", "much work was done by " + key("slaves") + " and freedmen, but also by " + key("wage labour and debt bondage") + "; writers like Columella recommended close supervision and grouping workers into gangs"),
                 ("Why did the Roman government stop coining in silver, and what did it use instead?", "the " + key("Spanish silver mines were exhausted") + " and the state ran short of silver, so Constantine based a new coinage on " + key("gold") + " — the solidus, a coin of pure gold"),
                 ("What changes came with 'late antiquity'?", "Diocletian (284-305) reorganised the empire into about " + key("100 provinces") + " and separated civil from military power; Constantine made " + key("Christianity") + " official and founded a second capital at " + key("Constantinople")))),
        tip("Fall in the west:", "the western empire fragmented from the fifth century as Goths, Vandals and Lombards set up kingdoms, while the east stayed prosperous until the Arab conquests after 642.")))
    s.append(card(3, "Answer in brief and essay (Roman Empire)", "56 to 57",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why did the Roman government stop coining in silver, and which metal did it use? (Q4)", "because the " + key("silver mines of Spain were exhausted") + " and the state could not support a stable silver coinage; it turned to " + key("gold") + " (Constantine's solidus)"),
                 ("Pick out features that make Roman society and economy look modern. (Q6)", "the common " + key("nuclear family") + ", women's " + key("legal and property rights") + ", widespread " + key("wage labour") + ", banking and the wide use of money, water-powered mills and large-scale mining"))),
        own("Q1 (town or countryside?), Q2 (compile and locate a list of towns, rivers and provinces on the maps), Q3 (a Roman housewife's shopping list) and Q5 (imagine Trajan had conquered India) are for your own writing, mapwork and research.")))
    s.append(card(4, "The Mongols and Genghis Khan", "58 to 67",
        do("\U0001F3C7", "Answer about the nomads of Central Asia and their leader."),
        answers((("Who were the Mongols, and where did they live?", "a people of herders and hunter-gatherers linked by language, who " + key("nomadised the steppes of Central Asia") + " (modern Mongolia); they lived in tents (gers) and moved with their herds — the region had " + key("no cities")),
                 ("Who was Genghis Khan?", "born " + key("Temujin") + " around 1162 near the Onon river, he united the warring Mongol tribes; at an assembly (quriltai) in " + key("1206") + " he was proclaimed " + key("Genghis Khan") + ", the 'Universal Ruler'"),
                 ("How far did his conquests reach?", "he defeated the Hsi Hsia, breached the " + key("Great Wall of China (1213)") + " and sacked Peking (1215); in 1219-21 the great cities of Khwarazm — " + key("Bukhara, Samarqand, Merv, Nishapur, Herat") + " — fell to him"),
                 ("Why was his army so effective?", "Mongol " + key("horse-riding and archery") + " gave speed and mobility, hunts doubled as field manoeuvres, they used frozen rivers as highways in winter, and Genghis Khan quickly learnt " + key("siege engines and naphtha bombardment")))),
        tip("A vision of world rule:", "Genghis Khan believed he had a mandate from God to rule the world; his descendants, like his grandson Batu, carried Mongol campaigns as far as Poland, Hungary and the gates of Vienna.")))
    s.append(card(5, "Ruling a nomadic empire", "68 to 75",
        do("\U0001F4EF", "Answer about how the Mongols governed and remembered their empire."),
        answers((("Why did Genghis Khan fragment the Mongol tribes?", "to " + key("erase old tribal loyalties") + "; he broke up the tribes and spread their members through new military units built on " + key("decimal divisions") + " (10s, 100s, 1,000s and 10,000s, the tuman), giving them a new identity from himself"),
                 ("How did he divide and link his empire?", "he gave each of his " + key("four sons") + " a territory (ulus) — Jochi, Chaghatai, Ogodei and Toluy — and set up a fast " + key("courier system (yam)") + " with relay posts, paid for by the qubcur tax on the nomads' herds"),
                 ("Why was trade so significant to the Mongols?", "the " + key("scarce resources") + " of the steppe drove them to trade with China — giving horses, furs and game for grain and iron tools; later the " + key("Pax Mongolica") + " revived trade along the Silk Route"),
                 ("What was the yasa?", "the " + key("code of law") + " said to have been given by Genghis Khan; it was probably a compilation of Mongol customs, but claiming it as his law let a " + key("ruling minority") + " keep its identity and impose order on subjects"))),
        tip("Changing images:", "to defeated town-dwellers Genghis Khan was a destroyer of cities; to the Mongols he was the greatest of leaders, and today Mongolia venerates him as a national hero.")))
    s.append(card(6, "Answer in brief and essay (Nomadic Empires)", "76",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why was trade so significant to the Mongols? (Q1)", "the steppe's " + key("scarce resources") + " made them trade with settled China — horses, furs and game for grain and iron — and the peace they brought revived the " + key("Silk Route")),
                 ("Why did Genghis Khan fragment the tribes into new groupings? (Q2)", "to destroy the power of the " + key("old clan chieftains") + " and the danger of tribal loyalty, and to bind different peoples into one disciplined army under a new identity derived from him"),
                 ("How do later reflections on the yasa show an uneasy relationship with Genghis Khan's memory? (Q3)", "his successors both " + key("eulogised him and distanced themselves") + " from his great killings; claiming the yasa as his sacred law helped them rule, yet they expressed relief that such times were over"))),
        own("Q4 (do you agree that city-based literati always portray nomads with hostility?), Q5 (compare Mongol and Bedouin experiences) and Q6 (the Pax Mongolica through William of Rubruck's account) are discussion and source-based questions for your own writing.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Feudalism and the Church", "78 to 79",
        do("\U0001F3F0", "Answer about how western Europe was organised after Rome."),
        answers((("What was feudalism?", "a way of life in which " + key("agricultural production centred on castles and manor houses") + "; lords held land cultivated by " + key("peasants (serfs)") + " who gave them loyalty, goods and services, while lords were vassals of greater lords and of kings"),
                 ("What role did the Catholic Church play?", "the Church (centred on the " + key("papacy") + ") supported this order and itself " + key("held land") + "; it taught people how to live, and its monasteries and scholarship linked Europe to Byzantium and the Muslim world"),
                 ("What was Charlemagne's empire?", "the finest example of early medieval order — the empire of " + key("Charlemagne") + " in western and central Europe at the start of the ninth century; even after it collapsed, urban centres and trade survived"))),
        tip("A section opens:", "this short introduction opens the section 'Changing Traditions', tracing how much that we call modern evolved slowly in Europe between the ninth and seventeenth centuries.")))
    s.append(card(2, "The Renaissance and voyages of discovery", "80 to 81",
        do("\U0001F9ED", "Answer about the new outlook and the age of exploration."),
        answers((("What was the Renaissance?", "from the " + key("fourteenth century") + ", especially in north Italian towns, the wealthy became less concerned with life after death and more with the " + key("wonders of life itself") + "; artists and writers grew interested in humanity and the world"),
                 ("What were the voyages of discovery?", "Spaniards and Portuguese sailed down the African coast and round the " + key("Cape of Good Hope to India") + "; " + key("Columbus") + " reached the West Indies in " + key("1492") + ", and Vasco da Gama reached Calicut in 1498"),
                 ("How did Europeans and other peoples meet?", "sometimes with " + key("curiosity and learning") + " (geographers and Jesuits wrote on Africa and Japan), sometimes with " + key("force and a sense of superiority") + "; and the diseases Europeans carried killed over 90 per cent of people in some areas"))),
        own("The timeline activity — choosing events an Australian painter might have recorded or found irrelevant — is for your own thought and discussion.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The three orders and the nobility", "86 to 91",
        do("⚔️", "Answer about medieval French society and the lords."),
        answers((("What were the three orders?", "the three social categories into which people were placed by their work — the " + key("clergy") + " (who pray), the " + key("nobility") + " (who fight) and the " + key("peasantry") + " (who work)"),
                 ("What was feudalism in France built on?", "the control of land through " + key("vassalage") + "; nobles were vassals of the king and peasants of the nobles, bound by a mutual promise — the lord gave " + key("protection") + ", the vassal gave loyalty"),
                 ("What rights did a noble have?", "a privileged status — absolute control of his property in perpetuity, the right to raise " + key("feudal levies") + " (troops), to hold his own courts of justice, and even to " + key("coin his own money")),
                 ("Why did knights become a distinct group?", "from the ninth century there were frequent localised wars, and amateur peasant-soldiers were not enough, so " + key("good cavalry") + " was needed; a lord gave a knight land (a " + key("fief") + ") and protection in return for a fee and service in war"))),
        tip("The manor:", "a lord's manor contained his house, fields and pastures, the homes and fields of his tenant-peasants, a church and a castle; almost everything needed for daily life was made on the estate.")))
    s.append(card(2, "The clergy, monks and the peasants", "91 to 97",
        do("⛪", "Answer about the Church, the monasteries and the third order."),
        answers((("Why was the Church so powerful?", "it had its own laws, owned lands and could levy taxes, so it did " + key("not depend on the king") + "; it was entitled to a " + key("tithe") + " — a tenth of the peasants' yearly produce"),
                 ("What was the function of medieval monasteries?", "they were communities of " + key("monks and nuns") + " who vowed to live there for life in prayer, study and manual labour; they grew into large estates with " + key("schools and hospitals") + " and helped develop the arts"),
                 ("Who were the two kinds of cultivators?", "free peasants and " + key("serfs") + "; free peasants held farms as tenants and owed labour-rent and military service, while serfs worked land that belonged to the lord, received no wages and " + key("could not leave the estate") + " without his permission"))),
        tip("Town air makes free:", "a serf who escaped to a town and stayed a year and a day without being found became a free man — towns offered paid work and freedom from the lord's control.")))
    s.append(card(3, "New technology, towns and the fourteenth-century crisis", "96 to 103",
        do("\U0001F33E", "Answer about farming change, growing towns and the great crisis."),
        answers((("What new agricultural technology came after the eleventh century?", "heavy " + key("iron-tipped ploughs and mould-boards") + ", the shoulder-harness and iron horseshoes, more water and wind mills, and the switch from a two-field to a " + key("three-field system") + " — which roughly doubled food output"),
                 ("How did long-term population changes affect Europe?", "population rose from about 42 million in 1000 to " + key("73 million in 1300") + ", feeding the growth of trade and towns; then the fourteenth-century crisis cut it back, bringing a severe " + key("labour shortage") + " and higher wages"),
                 ("What was the Black Death?", "the " + key("bubonic plague") + " carried by rats on trading ships, which struck Europe between " + key("1347 and 1350") + " and killed about 20 per cent of the people — some places losing as much as 40 per cent"),
                 ("Who were the 'new monarchs'?", "fifteenth- and sixteenth-century kings — " + key("Louis XI, Henry VII, Isabella and Ferdinand") + " — who strengthened their power with " + key("standing armies") + ", a permanent bureaucracy and national taxation"))),
        tip("Peasants fight back:", "after the Black Death, lords tried to revive labour-services, but peasant revolts — Flanders 1323, France 1358, England 1381 — ensured the old feudal privileges could not be reimposed.")))
    s.append(card(4, "Answer in brief and essay", "105",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Describe two features of early feudal society in France. (Q1)", "society was centred on the " + key("control of land") + "; and people were ranked in " + key("three orders") + " — clergy, nobility and peasantry — bound together by vassalage, with the Church a major landholder"),
                 ("How did long-term changes in population affect economy and society? (Q2)", "the rise to 1300 boosted " + key("trade, towns and longer life") + "; the plague's depopulation caused a labour shortage, " + key("raised wages") + " and made it impossible to restore old feudal relations"),
                 ("Why did knights become a distinct group, and when did they decline? (Q3)", "frequent wars from the ninth century needed " + key("skilled cavalry") + "; they declined when the new monarchs replaced feudal levies with " + key("professional armies and firearms")),
                 ("What was the function of medieval monasteries? (Q4)", "to let devout people live in " + key("prayer, study and labour") + "; monasteries also became centres of learning, art, schooling and care for the sick"))),
        own("Q5 (imagine a day in the life of a craftsman in a medieval French town) and Q6 (compare the life of a French serf and a Roman slave) are for your own writing.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Italian cities, universities and humanism", "106 to 112",
        do("\U0001F3DB️", "Answer about the revival of Italian towns and the new learning."),
        answers((("Why did Italian towns revive?", "with the growth of " + key("trade") + " between Byzantium, the Islamic lands and western Europe, Italian ports revived; towns like " + key("Florence and Venice") + " saw themselves as independent city-states, governed by rich merchants and bankers"),
                 ("What was humanism?", "a culture, taught by " + key("Petrarch") + " and others, that stressed subjects not drawn from religion — " + key("grammar, rhetoric, poetry, history and moral philosophy") + " — and skills developed through discussion and debate"),
                 ("What did the Arabs contribute?", "Arab translators had " + key("preserved and translated") + " the works of Greek writers like Plato and Aristotle; scholars such as " + key("Ibn Sina (Avicenna) and Ibn Rushd (Averroes)") + " were honoured in the Italian world"),
                 ("Why were Italian towns the first to feel humanism?", "Italy was " + key("fragmented into city-states") + " without a dominant clergy or feudal lords; trade made merchants powerful, the oldest universities were there, and the ruins of " + key("ancient Rome") + " lay all around to inspire them"))),
        tip("A 'Renaissance Man':", "the phrase describes a person of many parts — like Leonardo da Vinci, who ranged from painting and anatomy to mathematics and the design of a flying machine.")))
    s.append(card(2, "Art, printing and the new view of human beings", "112 to 118",
        do("\U0001F5BC️", "Answer about realist art, printing and the humanist idea of man."),
        answers((("How did artists achieve 'realism'?", "they studied " + key("anatomy and geometry") + " — Vesalius was the first to dissect the human body — used " + key("perspective and oil colour") + ", and modelled their work closely on life and on ancient sculpture"),
                 ("Why was printing so important?", "Gutenberg's " + key("printing press") + " (the Bible was printed in 1455) let ideas and information spread " + key("widely and rapidly") + "; printed books carried humanist culture across the Alps and built the reading habit"),
                 ("What was the new concept of human beings?", "that the individual was " + key("capable of shaping his own life") + " and that human nature was " + key("many-sided") + " — against the three fixed orders of feudal society; Machiavelli, however, saw self-interest as the main motive"),
                 ("What was the Protestant Reformation?", "in " + key("1517") + " the monk " + key("Martin Luther") + " attacked the Catholic Church, arguing a person needed no priests to reach God; churches in Germany and Switzerland broke from the Pope"))),
        tip("The Copernican revolution:", "Copernicus argued that the earth and planets move round the sun; Kepler, Galileo and finally Newton carried this forward into what we call the Scientific Revolution.")))
    s.append(card(3, "Answer in brief and essay", "121 to 122",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Which elements of Greek and Roman culture were revived? (Q1)", "the close study of " + key("ancient Greek and Roman texts") + ", the humanities, " + key("realistic art") + " with perfectly proportioned figures, and 'classical' (imperial Roman) " + key("architecture")),
                 ("Why were Italian towns the first to experience humanism? (Q3)", "they were " + key("independent city-states") + " enriched by trade and governed by merchants, with old universities, a demand for lawyers, and the " + key("recovered culture of ancient Rome") + " all around them"),
                 ("What were the features of humanist thought? (Q5)", "a belief that man as an " + key("individual") + " could make his own decisions and develop his skills, a " + key("slackening of the Church's control") + " over life, a study of the humanities, and a sense that human nature was many-sided"))),
        own("Q2 (compare Italian with Islamic architecture), Q4 (compare the Venetian idea of good government with France) and Q6 (how the world appeared different to seventeenth-century Europeans) are comparison and essay questions for your own writing.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The native peoples of North America", "135 to 139",
        do("\U0001F3DE️", "Answer about the first peoples of America and how they lived."),
        answers((("Who were the native peoples, and how did they reach America?", "they came from " + key("Asia over 30,000 years ago") + " across a land-bridge at the " + key("Bering Straits") + " and moved south; the oldest artefact found, an arrow-point, is 11,000 years old"),
                 ("How did they live?", "in bands and villages along river valleys; they fished, hunted " + key("bison") + " and grew some vegetables and maize, but did " + key("not farm extensively or own land") + " — goods were obtained as gifts, not by buying"),
                 ("How did Europeans and natives see each other?", "Europeans thought the natives " + key("uncivilised") + " because they had no writing, towns or settled farming; to the natives the furs and fish were " + key("gifts of friendship") + ", not commodities to sell for profit"))),
        tip("A different idea of land:", "Chief Seattle's reply to the US President in 1854 asked how one could buy the sky or the water — to his people every part of the earth was sacred, not property.")))
    s.append(card(2, "Losing the land, and the winds of change", "142 to 152",
        do("\U0001F6E4️", "Answer about how the natives lost their land, and Australia."),
        answers((("How did the natives of the USA lose their land?", "they were induced or forced to " + key("sign treaties") + " selling land for very low prices, then pushed west onto " + key("reservations") + "; the Cherokees were driven out along the " + key("'Trail of Tears'") + ", on which over a quarter of 15,000 people died"),
                 ("What did the 'frontier' mean to the Americans?", "the " + key("shifting western boundary") + " of settlement that drew Europeans west with the promise of free land and fortune; as it moved the natives were pushed back, and it was declared 'ended' in 1892"),
                 ("What happened to the aborigines of Australia?", "they had lived there over 40,000 years; after Captain Cook reached Botany Bay in " + key("1770") + " and a penal colony was set up in 1788, nearly " + key("90 per cent") + " died of disease, loss of land and conflict"),
                 ("Why was Australian native history left out of the books?", "because of the " + key("'Great Australian Silence'") + " — history was written as if it began with Cook's 'discovery'; the land was called " + key("terra nullius") + ", belonging to nobody"))),
        tip("Putting it right:", "from 1974 multiculturalism became official Australian policy; in 1992 the Mabo case declared terra nullius invalid, and a National Sorry Day was held in 1999.")))
    s.append(card(3, "Answer in brief and essay", "152",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Points of difference between the native peoples of South and North America. (Q1)", "in Central and South America surplus farming built " + key("kingdoms and empires") + " (Aztecs, Incas); in North America people lived in " + key("bands") + ", hunted bison, farmed little and built no empires, and did not feel the need to own land"),
                 ("What other features of English life appear in nineteenth-century USA? (Q2)", "the " + key("right to property") + " and a market economy, large private farms, a drive to " + key("industry and railways") + ", and democratic rights — though at first only for white men"),
                 ("What did the 'frontier' mean to the Americans? (Q3)", "the moving western edge of settlement, a land of " + key("free opportunity") + " pulling settlers on, whose advance steadily pushed the natives off their lands"),
                 ("Why was the history of the Australian native peoples left out? (Q4)", "the " + key("'Great Australian Silence'") + " — Australian history was written as beginning with Cook, natives were treated as curiosities, and the land was deemed " + key("terra nullius")))),
        own("Q5 (how satisfactory is a museum gallery in explaining a people's culture) and Q6 (imagine a conversation in California about 1880 between a freed slave, a Chinese labourer, a German gold-seeker and a Hopi native) are for your own writing.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Japan before and during the Meiji Restoration", "154 to 160",
        do("⛩️", "Answer about Tokugawa Japan and its rapid modernisation."),
        answers((("How was Japan governed under the Tokugawa?", "from 1603 to 1867 the " + key("Tokugawa shoguns") + " ruled in the emperor's name; the country was divided among 250-odd lords (" + key("daimyo") + "), and the " + key("samurai") + " were the ruling warrior elite, based at the capital Edo (Tokyo)"),
                 ("What made Japan's rapid modernisation possible?", "before Meiji, Japan already had a " + key("commercial economy") + ", great cities like Edo, Osaka and Kyoto, a merchant class, credit systems, " + key("high literacy") + " and a print culture, and land surveys for stable revenue"),
                 ("What was the Meiji Restoration?", "after Commodore " + key("Perry") + " of the USA forced Japan to open in 1853-54, a movement in " + key("1868") + " removed the shogun and restored the emperor to Edo, renamed " + key("Tokyo") + "; the slogan was " + key("'fukoku kyohei'") + " — rich country, strong army"),
                 ("How did the Meiji government modernise the economy?", "it built the first railway (" + key("Tokyo-Yokohama, 1870-72") + "), set up modern banking, helped firms like Mitsubishi, and relied on big family businesses, the " + key("zaibatsu") + "; schooling was made compulsory and near universal by 1910"))),
        tip("Women and industry:", "over half the workers in Japan's modern factories were women, and it was women who organised the first modern strike in 1886.")))
    s.append(card(2, "Modern China, from reform to revolution", "165 to 174",
        do("\U0001F1E8\U0001F1F3", "Answer about China's search for a modern path."),
        answers((("How did the Qing dynasty try to meet the Western challenge?", "reformers like " + key("Kang Youwei and Liang Qichao") + " built a modern administration, a new army and school system and local assemblies for constitutional government, sent students abroad, and " + key("abolished the examination system in 1905")),
                 ("What were Sun Yat-sen's Three Principles?", key("nationalism") + " (overthrowing the Manchu and foreign imperialists), " + key("democracy") + ", and " + key("socialism") + " — regulating capital and equalising landholdings"),
                 ("What was the May Fourth Movement?", "a demonstration in Beijing on " + key("4 May 1919") + " against the post-war peace settlement; it grew into a movement to save China through " + key("science, democracy and nationalism") + " and to attack old traditions"),
                 ("How did the Communists come to power?", key("Mao Zedong") + " based his revolution on the " + key("peasantry") + ", carried out land reform, and after the Long March (1934-35) and the war with Japan defeated the Guomindang; the " + key("People's Republic of China") + " was founded in 1949"))),
        tip("Reforms from 1978:", "after the Cultural Revolution, Deng Xiaoping introduced a socialist market economy and the 'Four Modernisations' — science, industry, agriculture and defence — while keeping tight political control.")))
    s.append(card(3, "Taiwan, Korea and two roads to modernisation", "174 to 181",
        do("\U0001F5FE", "Answer about Taiwan and Korea and the book's conclusion."),
        answers((("What is the story of Taiwan?", key("Chiang Kai-shek") + ", defeated by the Communists, fled there in " + key("1949") + " and set up the Republic of China; land reforms and growth gave Taiwan a high GNP, and after 1987 it was transformed into a " + key("democracy")),
                 ("How did Korea develop after the Korean War?", "under " + key("Park Chung-hee") + " it followed a state-led, " + key("export-oriented policy") + " with five-year plans and the " + key("Saemaul (New Village) Movement") + " of 1970, achieving startling economic growth"),
                 ("How did Korea deal with the 1997 foreign currency crisis?", "through emergency financial support from the " + key("International Monetary Fund (IMF)") + ", economic reform, and the " + key("Gold Collection Movement") + ", in which citizens gave gold to help repay the foreign loans"),
                 ("How did Japan's and China's roads to modernisation differ?", "Japan kept its independence and used tradition in new ways, but its elite modernisation bred " + key("aggressive nationalism") + " and empire; China rejected tradition and, through " + key("revolution") + ", built a centralised state that removed old inequalities"))),
        tip("Different modernities:", "the book's conclusion stresses that industrial societies did not all become alike — Japan, China, Taiwan and Korea each found their own path to becoming modern.")))
    s.append(card(4, "Answer in brief and essay", "181",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What developments before the Meiji restoration made rapid modernisation possible? (Q1)", "a " + key("commercial economy") + ", large cities and a merchant class, credit and financial systems, " + key("high literacy") + " and print culture, and land surveys giving a stable revenue base"),
                 ("How was daily life transformed as Japan developed? (Q2)", "the " + key("nuclear family ('homu')") + " spread with new domestic goods; there were electric trams, public parks, department stores, " + key("radio (1925)") + " and cinema, and the Ginza became a fashionable district"),
                 ("How did the Qing dynasty meet the Western challenge? (Q3)", "by building a " + key("modern administration, army and schools") + ", setting up local assemblies for constitutional government, sending students abroad and abolishing the old " + key("examination system (1905)")),
                 ("What were Sun Yat-sen's Three Principles? (Q4)", key("nationalism, democracy and socialism") + " — regulating capital and equalising landholdings"),
                 ("How did Korea deal with the 1997 foreign currency crisis? (Q5)", "with " + key("IMF") + " emergency support and the citizens' " + key("Gold Collection Movement") + " to repay foreign loans"))),
        own("Q6 (did Japan's rapid industrialisation lead to wars and environmental destruction?), Q7 (did Mao and the CCP liberate China and lay the basis for its success?) and Q8 (did economic growth bring democracy to South Korea?) are essay questions for your own writing.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Early Societies – Writing and City Life.pdf",
         title="Early Societies – Writing and City Life", unit="Themes in World History &middot; Early Societies", build=ch1),
    dict(number=2, file="02 - Empires – An Empire Across Three Continents, Nomadic Empires.pdf",
         title="Empires – An Empire Across Three Continents, Nomadic Empires", unit="Themes in World History &middot; Empires", build=ch2),
    dict(number=3, file="03 - Changing Traditions – Introduction.pdf",
         title="Changing Traditions – Introduction", unit="Themes in World History &middot; Changing Traditions", build=ch3),
    dict(number=4, file="04 - The Three Orders.pdf",
         title="The Three Orders", unit="Themes in World History &middot; Changing Traditions", build=ch4),
    dict(number=5, file="05 - Changing Cultural Traditions.pdf",
         title="Changing Cultural Traditions", unit="Themes in World History &middot; Changing Traditions", build=ch5),
    dict(number=6, file="06 - Towards Modernisation – Displacing Indigenous Peoples.pdf",
         title="Towards Modernisation – Displacing Indigenous Peoples", unit="Themes in World History &middot; Towards Modernisation", build=ch6),
    dict(number=7, file="07 - Paths to Modernisation.pdf",
         title="Paths to Modernisation", unit="Themes in World History &middot; Towards Modernisation", build=ch7),
]

SOLUTIONS = CHAPTERS
