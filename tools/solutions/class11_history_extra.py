# -*- coding: utf-8 -*-
"""Class 11 History — "Themes in World History": notes for the Quick Summary and
Question Bank sheets.

Grounded in the official NCERT chapter PDFs (kehs101-kehs107, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation, then
the key points and words. The Question Bank uses pick / blanks / ask (questions
with answers). Every date and figure was checked against the chapter pages. No
literal percent sign is used (written as "per cent").
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Early Societies - Writing and City Life
        teach="This chapter looks at the earliest cities, those of Mesopotamia (modern Iraq), the land between the "
              "Euphrates and Tigris. It explores how city life and writing grew together, how temples and kings "
              "organised trade and labour, and what Mesopotamia's long tradition of writing left to the world.",
        points=[("\U0001F3DB️", "Mesopotamia, between the Euphrates and Tigris (Iraq), had the first cities."),
                ("\U0001F4DC", "Writing began about 3200 BCE as picture-signs on clay tablets at Uruk."),
                ("\U0001F451", "Temples and kings organised trade, labour and city life."),
                ("➗", "Mesopotamia gave the world time-reckoning and mathematics.")],
        words=[("\U0001F3DB️", "Mesopotamia"), ("\U0001F4DC", "cuneiform"), ("\U0001F3D9️", "Uruk"), ("\U0001F9F1", "temple"),
               ("\U0001F50F", "cylinder seal"), ("\U0001F3FA", "Ur"), ("\U0001F6F6", "Mari"), ("\U0001F4DA", "Nineveh")],
        remember="A city needs more than food — trade, crafts, a division of labour, social organisation and writing.",
        pick=[("The first writing in Mesopotamia began around 3200 BCE / 1200 BCE.", "3200 BCE"),
              ("Cuneiform signs were pressed into wet clay / carved on stone.", "wet clay"),
              ("Sumerian was replaced by Akkadian around 2400 BCE / 1100 BCE.", "2400 BCE"),
              ("The trading town of Mari stood on the Euphrates / Tigris.", "Euphrates")],
        blanks=[("\U0001F3DB️", "Mesopotamia lay between the Tigris and the %s rivers.", "Euphrates"),
                ("\U0001F4DC", "The wedge-shaped Mesopotamian script is called %s.", "cuneiform"),
                ("\U0001F3D9️", "The earliest tablets listing goods were found at the city of %s.", "Uruk"),
                ("\U0001F4DA", "King Assurbanipal collected a great library at %s.", "Nineveh")],
        ask=[("Why did cities grow in Mesopotamia?", "Because an urban economy needs <b>trade, crafts, services and a division of labour</b>, not just food."),
             ("Why did writing begin?", "To keep <b>records of transactions</b> in city life, which involved many people and many goods."),
             ("What is Mesopotamia's greatest legacy?", "Its <b>time-reckoning and mathematics</b> — the 12-month year, the 24-hour day and the 60-minute hour.")]),
    2: dict(  # Empires - An Empire Across Three Continents, Nomadic Empires
        teach="This chapter studies two very different empires — the Roman Empire, which spread around the "
              "Mediterranean across three continents, and the nomadic empire the Mongols built under Genghis Khan. It "
              "looks at how each was governed, its society and economy, and how it rose and changed.",
        points=[("\U0001F3DB️", "The Roman Empire ruled around the Mediterranean across three continents."),
                ("⚔️", "Emperor, Senate and army were its three main 'players'."),
                ("\U0001F3C7", "Genghis Khan united the Mongols and built a vast empire from 1206."),
                ("\U0001F4EF", "The Mongols ruled through a disciplined army and a fast courier system.")],
        words=[("\U0001F3DB️", "Rome"), ("\U0001F451", "Augustus"), ("\U0001FA99", "solidus"), ("⛪", "Constantine"),
               ("\U0001F3C7", "Genghis Khan"), ("\U0001F3D9️", "Bukhara"), ("\U0001F4DC", "yasa"), ("\U0001F6E4️", "Silk Route")],
        remember="Empires rose by controlling the resources and trade of whole regions.",
        pick=[("Augustus became the first Roman emperor in 27 BCE / 212 CE.", "27 BCE"),
              ("Constantine based a new coinage on gold / silver.", "gold"),
              ("Temujin was proclaimed Genghis Khan in 1206 / 1162.", "1206"),
              ("The Mongols captured Bukhara in 1220 / 1368.", "1220")],
        blanks=[("\U0001F3DB️", "The heart of the Roman Empire was the %s Sea.", "Mediterranean"),
                ("\U0001FA99", "Constantine's new gold coin was called the %s.", "solidus"),
                ("\U0001F3C7", "Genghis Khan was born with the name %s.", "Temujin"),
                ("\U0001F4EF", "The Mongol relay courier system was called the %s.", "yam")],
        ask=[("Who were the three main players in Roman politics?", "The <b>emperor, the aristocracy (Senate) and the army</b>."),
             ("Why did Genghis Khan fragment the Mongol tribes?", "To <b>erase old tribal loyalties</b> and bind everyone into new military units under his own identity."),
             ("Why was trade significant to the Mongols?", "The steppe's <b>scarce resources</b> drove them to trade with China for grain and iron tools.")]),
    3: dict(  # Changing Traditions - Introduction
        teach="This short introduction opens the section on changing traditions in western Europe. It traces how, after "
              "Rome fell, feudalism and the Church shaped medieval life, how the Renaissance renewed interest in the "
              "world from the fourteenth century, and how voyages of discovery carried Europeans across the oceans.",
        points=[("\U0001F3F0", "After Rome, feudalism centred life on castles, manors, lords and serfs."),
                ("⛪", "The Catholic Church was a great landholder and power."),
                ("\U0001F9ED", "From the 14th century the Renaissance renewed interest in life and the world."),
                ("⛵", "Voyages of discovery carried Europeans to the Americas and to India.")],
        words=[("\U0001F3F0", "feudalism"), ("\U0001F9D1‍\U0001F33E", "serf"), ("⛪", "Church"), ("\U0001F451", "Charlemagne"),
               ("\U0001F9ED", "Renaissance"), ("⛵", "Columbus"), ("\U0001F30D", "Cape"), ("\U0001F336️", "spices")],
        remember="Much that we call modern evolved slowly in Europe between the ninth and seventeenth centuries.",
        pick=[("Feudal land was cultivated by serfs / merchants.", "serfs"),
              ("Columbus reached the West Indies in 1492 / 1498.", "1492"),
              ("Vasco da Gama reached Calicut in 1498 / 1535.", "1498"),
              ("The Renaissance began in the towns of Italy / England.", "Italy")],
        blanks=[("\U0001F3F0", "Under feudalism, land was held by lords and worked by %s.", "serfs"),
                ("\U0001F451", "The finest early medieval empire was that of %s.", "Charlemagne"),
                ("⛵", "In 1492 %s reached the islands called the West Indies.", "Columbus"),
                ("\U0001F30D", "Portuguese ships sailed round the Cape of Good %s to reach India.", "Hope")],
        ask=[("What was feudalism?", "A society where farming <b>centred on castles and manors</b>, with lords, serfs and vassals."),
             ("What was the Renaissance?", "A 14th-century renewal of interest in <b>humanity and the wonders of the world</b>, begun in Italian towns."),
             ("What did the voyages of discovery achieve?", "They carried Europeans to the <b>Americas and round Africa to India</b>.")]),
    4: dict(  # The Three Orders
        teach="This chapter studies the social, economic and political changes in western Europe between the ninth and "
              "sixteenth centuries — the three orders of clergy, nobility and peasantry, the working of feudalism, "
              "the growth of towns, the crisis of the fourteenth century, and the rise of the new monarchs.",
        points=[("⚔️", "Society was divided into three orders: clergy, nobility and peasantry."),
                ("\U0001F3F0", "Vassalage tied lords, knights and peasants together through land."),
                ("\U0001F33E", "New farm technology and the three-field system doubled food output."),
                ("\U0001F480", "The Black Death (1347-50) killed about a fifth of Europe's people.")],
        words=[("⚔️", "three orders"), ("\U0001F91D", "vassalage"), ("\U0001F3F0", "manor"), ("\U0001F40E", "knight"),
               ("⛪", "tithe"), ("\U0001F9D1‍\U0001F33E", "serf"), ("\U0001F480", "Black Death"), ("\U0001F451", "new monarchs")],
        remember="Though the lords crushed the revolts, the old feudal privileges could not be brought back.",
        pick=[("The three orders were the clergy, the nobility and the peasantry / merchants.", "peasantry"),
              ("A knight held land called a fief / tithe.", "fief"),
              ("The Black Death struck Europe between 1347-50 / 1066-70.", "1347-50"),
              ("Feudalism in England developed from the eleventh / fifteenth century.", "eleventh")],
        blanks=[("⚔️", "The three orders were the clergy, the nobility and the %s.", "peasantry"),
                ("⛪", "The Church took a tenth of the peasants' produce, called a %s.", "tithe"),
                ("\U0001F3F0", "A lord's house and estate was called a %s.", "manor"),
                ("\U0001F480", "The bubonic plague that struck Europe was called the Black %s.", "Death")],
        ask=[("What were the three orders?", "The <b>clergy, the nobility and the peasantry</b> — those who pray, fight and work."),
             ("Why did knights become a distinct group?", "Frequent localised wars from the ninth century needed <b>skilled cavalry</b>."),
             ("What was the Black Death?", "The <b>bubonic plague</b> of 1347-50, which killed about a fifth of Europe's people.")]),
    5: dict(  # Changing Cultural Traditions
        teach="This chapter follows the cultural changes of the Renaissance, from the fourteenth to the seventeenth "
              "century — the revival of Italian cities, the rise of humanism, realist art and printing, the "
              "debates within Christianity and Luther's Reformation, and the Copernican revolution in science.",
        points=[("\U0001F3DB️", "Italian city-states like Florence and Venice became centres of art and learning."),
                ("\U0001F4DA", "Humanism stressed the humanities and the individual, not just religion."),
                ("\U0001F5BC️", "Artists achieved realism through anatomy, geometry and perspective."),
                ("⛪", "Luther's Reformation (1517) split the Church.")],
        words=[("\U0001F3DB️", "city-state"), ("\U0001F4DA", "humanism"), ("\U0001F58B️", "Petrarch"), ("\U0001F5BC️", "realism"),
               ("\U0001F5A8️", "Gutenberg"), ("⛪", "Luther"), ("\U0001F52D", "Copernicus"), ("\U0001F3A8", "Leonardo")],
        remember="Print did not shape minds directly, but it let ideas spread and the individual stand out.",
        pick=[("Humanism was taught first in the towns of Italy / Germany.", "Italy"),
              ("Gutenberg printed the Bible around 1455 / 1517.", "1455"),
              ("Martin Luther launched the Reformation in 1517 / 1543.", "1517"),
              ("Copernicus said the earth moves round the sun / the moon.", "the sun")],
        blanks=[("\U0001F4DA", "The scholar %s stressed a close reading of the ancient Greeks and Romans.", "Petrarch"),
                ("\U0001F5A8️", "The first European printing press was made by %s.", "Gutenberg"),
                ("⛪", "In 1517 the monk Martin %s attacked the Catholic Church.", "Luther"),
                ("\U0001F52D", "The astronomer %s argued that the planets move round the sun.", "Copernicus")],
        ask=[("What was humanism?", "A culture stressing the <b>humanities and the individual's own powers</b>, not religion alone."),
             ("How did artists achieve realism?", "Through the study of <b>anatomy, geometry and perspective</b>, and of ancient sculpture."),
             ("What was the Protestant Reformation?", "<b>Martin Luther</b>'s movement from 1517 that split the Church from the Pope.")]),
    6: dict(  # Towards Modernisation - Displacing Indigenous Peoples
        teach="This chapter recounts the histories of the native peoples of America and Australia as European settlers "
              "displaced them — how the natives lived and saw the land, their encounters with Europeans, the loss "
              "of their land and the reservations, and the slow 'winds of change' in the twentieth century.",
        points=[("\U0001F3DE️", "Native Americans came from Asia over 30,000 years ago and lived in bands."),
                ("\U0001F381", "They did not own land; goods were exchanged as gifts."),
                ("\U0001F6E4️", "European settlers took native land and pushed them onto reservations."),
                ("\U0001F1E6\U0001F1FA", "In Australia nearly 90 per cent of aborigines died after 1770.")],
        words=[("\U0001F3DE️", "natives"), ("\U0001F9AC", "bison"), ("\U0001F381", "gift"), ("\U0001F6E4️", "reservation"),
               ("\U0001F622", "Trail of Tears"), ("⛏️", "Gold Rush"), ("\U0001F1E6\U0001F1FA", "aborigines"), ("\U0001F30F", "terra nullius")],
        remember="The natives and the Europeans held competing notions of civilisation and of the land.",
        pick=[("Native Americans reached America across the Bering Straits / the Atlantic.", "Bering Straits"),
              ("The Cherokees were driven out along the Trail of Tears / Silk Route.", "Trail of Tears"),
              ("The California Gold Rush began in the 1840s / 1770s.", "1840s"),
              ("Captain Cook reached Botany Bay in Australia in 1770 / 1492.", "1770")],
        blanks=[("\U0001F3DE️", "The first Americans came from Asia across the %s Straits.", "Bering"),
                ("\U0001F622", "The Cherokees were forced west along the Trail of %s.", "Tears"),
                ("\U0001F9AC", "By 1890 the wild %s had almost been exterminated.", "bison"),
                ("\U0001F30F", "Australia was wrongly called terra %s, belonging to nobody.", "nullius")],
        ask=[("How did the native peoples see the land?", "As <b>sacred and not to be owned</b>, bought or sold."),
             ("What was the 'Trail of Tears'?", "The forced march west of the <b>Cherokees</b>, on which over a quarter of 15,000 people died."),
             ("Why was Australian native history left out of the books?", "Because of the <b>'Great Australian Silence'</b> and the idea of terra nullius.")]),
    7: dict(  # Paths to Modernisation
        teach="This chapter compares how Japan and China — along with Taiwan and Korea — each found their own "
              "path to becoming modern. It follows Japan's Meiji Restoration and rapid industrialisation, China's road "
              "from reform to revolution and the People's Republic, and the stories of Taiwan and Korea.",
        points=[("⛩️", "Japan built a modern nation-state after the Meiji Restoration of 1868."),
                ("\U0001F3ED", "It industrialised fast but turned to aggressive nationalism and empire."),
                ("\U0001F1E8\U0001F1F3", "China rejected tradition and founded the People's Republic in 1949."),
                ("\U0001F30F", "Taiwan and Korea show still other roads to modernisation.")],
        words=[("⛩️", "Meiji"), ("\U0001F682", "Tokyo-Yokohama"), ("\U0001F3EF", "shogun"), ("\U0001F1E8\U0001F1F3", "Sun Yat-sen"),
               ("☭", "Mao Zedong"), ("\U0001F945", "Long March"), ("\U0001F3DD️", "Taiwan"), ("\U0001F1F0\U0001F1F7", "Saemaul")],
        remember="Industrial societies did not become alike — each found its own path to the modern.",
        pick=[("The Meiji Restoration took place in 1868 / 1911.", "1868"),
              ("Japan's first railway ran from Tokyo to Yokohama / Osaka.", "Yokohama"),
              ("The People's Republic of China was founded in 1949 / 1921.", "1949"),
              ("Mao Zedong based his revolution on the peasantry / the merchants.", "the peasantry")],
        blanks=[("⛩️", "The 1868 restoration of the emperor is called the %s Restoration.", "Meiji"),
                ("\U0001F3EF", "From 1603 to 1867 Japan was ruled by the Tokugawa %s.", "shoguns"),
                ("\U0001F1E8\U0001F1F3", "The founder of modern China and the republic of 1911 was Sun %s.", "Yat-sen"),
                ("\U0001F945", "Mao's Communists made their 6,000-mile Long %s in 1934-35.", "March")],
        ask=[("What was the Meiji slogan for modernisation?", "<b>'Fukoku kyohei'</b> — rich country, strong army."),
             ("What were Sun Yat-sen's Three Principles?", "<b>Nationalism, democracy and socialism</b> (regulating capital and equalising land)."),
             ("How did Korea deal with the 1997 currency crisis?", "With <b>IMF support</b> and the citizens' <b>Gold Collection Movement</b>.")]),
}

SUMMARY, QBANK = sheets("class11_history", DATA, "en")
