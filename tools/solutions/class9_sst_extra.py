# -*- coding: utf-8 -*-
"""Class 9 Social Science — "Understanding Society: India and Beyond" (English,
Part I): notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (iest101-iest109) that were downloaded
and read. The Quick Summary opens with a short "what this chapter teaches"
explanation, then the key points and words. The Question Bank uses pick / blanks /
ask (questions with answers). Any literal percent sign is written %% because the
blank sentences are built with %s formatting.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Understanding Social Science
        teach="This chapter explains what Social Science really means — the systematic study of human society — "
              "and introduces its four core disciplines (Geography, History, Political Science and Economics), the "
              "sources historians use, and why studying society helps us become thoughtful, responsible citizens.",
        points=[("\U0001F30D", "Social Science is the systematic study of human society."),
                ("\U0001F4DA", "Its four core disciplines are Geography, History, Political Science and Economics."),
                ("\U0001F4DC", "History uses literary, archaeological, epigraphic and numismatic sources."),
                ("\U0001F9ED", "It connects the past, present and future to guide wise choices.")],
        words=[("\U0001F30D", "Social Science"), ("\U0001F5FA️", "Geography"), ("\U0001F4DC", "History"), ("\U0001F3DB️", "Political Science"),
               ("\U0001F4B0", "Economics"), ("\U0001FAA8", "archaeology"), ("\U0001FA99", "numismatics"), ("\U0001F465", "society")],
        remember="Social Science is not about memorising dates; it is about understanding people, places, society, culture and power.",
        pick=[("Social Science studies the natural world / human society.", "human society"),
              ("History is the study of the human past / the Earth.", "the human past"),
              ("Coins and medals are numismatic / epigraphic sources.", "numismatic"),
              ("In Grades 9-10 Social Science draws mainly from four / six core disciplines.", "four")],
        blanks=[("\U0001F5FA️", "The discipline that studies the Earth and its environments is %s.", "Geography"),
                ("\U0001F4DC", "Inscriptions on stone or metal are called %s sources.", "epigraphic"),
                ("\U0001F30F", "The idea vasudhaiva kuṭumbakam means 'the world is one %s'.", "family"),
                ("\U0001F4B0", "The study of how societies use limited resources is %s.", "Economics")],
        ask=[("What is Social Science?", "The <b>systematic study of human society</b> — what happens, why it happens, and how it is all connected."),
             ("Name the four core disciplines of Social Science.", "<b>Geography, History, Political Science and Economics.</b>"),
             ("What kinds of sources does History use?", "<b>Literary, archaeological, epigraphic and numismatic</b> sources.")]),
    2: dict(  # Shaping of the Earth's Surface
        teach="This chapter explains how the Earth's surface is shaped — its three layers and the tectonic plates, "
              "the internal forces (earthquakes, volcanoes) and external forces (weathering and erosion), and the "
              "landforms the agents of gradation like rivers, glaciers and wind carve and build.",
        points=[("\U0001F30D", "The Earth has three layers — crust, mantle and core."),
                ("\U0001F30B", "Tectonic plates move on the mantle, raising mountains and causing earthquakes."),
                ("⛰️", "Internal forces build land up; weathering and erosion wear it down."),
                ("\U0001F30A", "Rivers, glaciers, wind and groundwater carve smaller landforms.")],
        words=[("\U0001F30D", "crust"), ("\U0001F525", "mantle"), ("\U0001F7E0", "core"), ("\U0001F9E9", "tectonic plate"),
               ("\U0001F30B", "volcano"), ("\U0001F4A5", "earthquake"), ("\U0001F30A", "delta"), ("♻️", "erosion")],
        remember="Internal forces raise the land and external forces wear it down — together they shape the Earth's surface.",
        pick=[("The outermost layer of the Earth is the crust / core.", "crust"),
              ("Fold mountains form where plates collide / move apart.", "collide"),
              ("Earthquakes occur mainly along plate boundaries / river valleys.", "plate boundaries"),
              ("A winding bend in a river's course is a meander / delta.", "meander")],
        blanks=[("\U0001F9E9", "The crust and upper mantle together form the %s.", "lithosphere"),
                ("\U0001F525", "Plates move because of convection currents in the %s.", "mantle"),
                ("\U0001F30A", "A fan-shaped landform at a river's mouth is a %s.", "delta"),
                ("\U0001F333", "Cutting forests speeds up the wearing away of soil, called %s.", "erosion")],
        ask=[("What are the three layers of the Earth?", "The <b>crust, the mantle and the core.</b>"),
             ("Why and where do earthquakes occur?", "Mostly along <b>plate boundaries</b>; their exact time <b>cannot yet be reliably predicted</b>."),
             ("What energy drives the Earth's internal forces?", "The Earth's own <b>internal heat</b>, which sets up convection currents in the mantle.")]),
    3: dict(  # Atmosphere and Climate
        teach="This chapter explains the atmosphere — its gases and five layers — the difference between weather and "
              "climate, India's tropical monsoon climate and its four seasons, how the south-west and north-east "
              "monsoons form, and what climate change is and how we can slow it.",
        points=[("\U0001F324️", "The atmosphere is mostly nitrogen and oxygen in five layers."),
                ("\U0001F321️", "Weather is day-to-day; climate is the average over a long time."),
                ("\U0001F327️", "India has a tropical monsoon climate with four seasons."),
                ("\U0001F30D", "Climate change comes mainly from burning fuels and cutting trees.")],
        words=[("\U0001F324️", "atmosphere"), ("\U0001F4A8", "troposphere"), ("\U0001F6E1️", "stratosphere"), ("\U0001F32B️", "weather"),
               ("\U0001F321️", "climate"), ("\U0001F327️", "monsoon"), ("\U0001F30A", "ozone"), ("\U0001F525", "global warming")],
        remember="Weather is what happens today; climate is the average pattern of weather over many years.",
        pick=[("The most abundant gas in the air is nitrogen / oxygen.", "nitrogen"),
              ("Aeroplanes fly in the troposphere / stratosphere.", "stratosphere"),
              ("Weather describes short-term / long-term conditions of the air.", "short-term"),
              ("The south-west monsoon blows from sea to land / land to sea.", "sea to land")],
        blanks=[("\U0001F324️", "The air is about 78%% nitrogen and about 21%% %s.", "oxygen"),
                ("\U0001F6E1️", "The ozone layer that filters the Sun's harmful rays lies in the %s.", "stratosphere"),
                ("\U0001F327️", "India's climate is best described as tropical %s.", "monsoon"),
                ("\U0001F525", "Burning fuels and cutting trees cause global %s.", "warming")],
        ask=[("What is the difference between weather and climate?", "<b>Weather</b> is the day-to-day condition of the air; <b>climate</b> is its average over a long period."),
             ("Which four seasons does the IMD use for India?", "<b>Winter, Summer, Monsoon and Post-monsoon.</b>"),
             ("Why do we not feel the atmosphere's pressure?", "Because air presses from all sides and our bodies push back with an <b>equal counter-pressure</b>.")]),
    4: dict(  # Early Humans and Beginning of Civilisation
        teach="This chapter traces early human history — how humans evolved in Africa and spread, the Stone Age "
              "stages (Palaeolithic, Mesolithic, Neolithic) and the shift to farming, and the first Bronze Age "
              "river-valley civilisations (Sindhu-Sarasvatī, Mesopotamia, Egypt and China).",
        points=[("\U0001F9B4", "Humans evolved in Africa and migrated across the world."),
                ("\U0001FAA8", "The Stone Age had Palaeolithic, Mesolithic and Neolithic stages."),
                ("\U0001F33E", "The Neolithic Revolution brought farming and village life."),
                ("\U0001F3DB️", "Four river-valley civilisations rose about 5,000 years ago.")],
        words=[("\U0001F9B4", "Homo sapiens"), ("\U0001FAA8", "Palaeolithic"), ("\U0001F3F9", "Mesolithic"), ("\U0001F33E", "Neolithic"),
               ("⛏️", "Chalcolithic"), ("\U0001F4DC", "cuneiform"), ("\U0001F3DB️", "ziggurat"), ("\U0001F9F1", "Harappan")],
        remember="More than 99%% of human history is the long age before writing; the last 5,000 years are the historical period.",
        pick=[("Early humans first evolved in Africa / Asia.", "Africa"),
              ("Farming began in the Palaeolithic / Neolithic period.", "Neolithic"),
              ("The Sumerians wrote in cuneiform / hieroglyphs.", "cuneiform"),
              ("The Harappan script has / has not yet been deciphered.", "has not")],
        blanks=[("\U0001FAA8", "The Old Stone Age is also called the %s period.", "Palaeolithic"),
                ("\U0001F33E", "The shift to farming is called the %s Revolution.", "Neolithic"),
                ("\U0001F3DB️", "Each Sumerian city built a temple-tower called a %s.", "ziggurat"),
                ("\U0001F4A7", "The Harappans showed great skill in %s management.", "water")],
        ask=[("Into which three stages is the Stone Age divided?", "<b>Palaeolithic, Mesolithic and Neolithic.</b>"),
             ("Which four civilisations grew in river valleys?", "The <b>Sindhu-Sarasvatī, Mesopotamian, Egyptian and Chinese.</b>"),
             ("Why do historians divide early history into ages?", "Because each age is marked by a change in <b>tools and materials</b>, showing human progress.")]),
    5: dict(  # State and Society up to 1000 CE
        teach="This chapter follows state and society in India up to 1000 CE — Vedic clans and their assemblies, the "
              "ideas of varṇa, jāti, the āśhramas and puruṣhārthas, and the growth from janapadas to great empires "
              "(Mauryas, Guptas and Cholas) with their administration, trade and guilds.",
        points=[("\U0001F4DC", "Early people lived in janas (clans) guided by assemblies."),
                ("⚖️", "Varṇa was a four-fold order; jātis grew far more numerous."),
                ("\U0001F451", "States grew from janapadas to empires — Mauryas, Guptas, Cholas."),
                ("\U0001F6A2", "Agriculture, trade routes and guilds built the economy.")],
        words=[("\U0001F451", "rājā"), ("\U0001F5E3️", "sabhā"), ("\U0001F4DC", "Ṛigveda"), ("⚖️", "varṇa"),
               ("\U0001F465", "jāti"), ("\U0001F3DB️", "Maurya"), ("\U0001F4BC", "guild"), ("\U0001F9D8", "Aśhoka")],
        remember="Indian civilisation shows remarkable continuity, growing from Vedic clans to great empires up to 1000 CE.",
        pick=[("Early Vedic people were organised into janas / jatis.", "janas"),
              ("The four social categories are called varṇa / janapada.", "varṇa"),
              ("The Mauryan Empire was founded by Chandragupta Maurya / Aśhoka.", "Chandragupta Maurya"),
              ("Guilds were trusted to hold money deposits / build temples.", "hold money deposits")],
        blanks=[("\U0001F5E3️", "The three Vedic assemblies were the sabhā, samiti and %s.", "vidhata"),
                ("⚖️", "The four varṇas first appear in the %s, a hymn of the Ṛigveda.", "Puruṣhasūkta"),
                ("\U0001F3DB️", "The Mauryan Empire was founded in 321 %s.", "BCE"),
                ("\U0001F9D8", "The emperor %s is remembered for his philosophy of Dhamma.", "Aśhoka")],
        ask=[("How did assemblies like the sabhā and samiti affect the rājā?", "They made the rājā <b>rule by consultation</b>, not alone — like a legislature today."),
             ("How did varṇa differ from jāti?", "<b>Varṇa</b> was a fixed four-fold order; <b>jātis</b> were many, formed by intermarriage, endogamy and region."),
             ("What was the base of the early Indian economy?", "Mainly <b>agriculture</b>, supported by trade routes, ports and guilds.")]),
    6: dict(  # Democracy
        teach="This chapter explains democracy — a system of self-governance that is more than elections — its "
              "deep roots in India's ancient assemblies, the principles it rests on, the Constitution that anchors "
              "Indian democracy, and why India is called the world's largest democracy.",
        points=[("\U0001F5F3️", "Democracy is self-governance in which power rests with the people."),
                ("\U0001F3DB️", "Its roots include the Vedic Sabhā, Samiti and the Bauddha Saṁgha."),
                ("\U0001F4DC", "The Constitution anchors India's democracy and rights."),
                ("\U0001F1EE\U0001F1F3", "India is the world's largest democracy.")],
        words=[("\U0001F5F3️", "democracy"), ("\U0001F465", "citizens"), ("\U0001F4DC", "Constitution"), ("⚖️", "rule of law"),
               ("\U0001F91D", "equality"), ("\U0001F3DB️", "Sabhā"), ("\U0001F5FD", "sovereignty"), ("⚖️", "justice")],
        remember="Democracy is a way of life built on equality, rights and the rule of law — not voting alone.",
        pick=[("In a democracy, power lies with the rulers / the citizens.", "the citizens"),
              ("The Constitution of India came into force on 26 January 1950 / 1947.", "1950"),
              ("Democracy is / is not limited to holding elections.", "is not"),
              ("India is the world's largest / oldest democracy.", "largest")],
        blanks=[("\U0001F4DC", "India's democracy is based on its %s.", "Constitution"),
                ("\U0001F5F3️", "The Vedic assemblies Sabhā and %s practised collective decision-making.", "Samiti"),
                ("⚖️", "When the law applies equally to all, we have the rule of %s.", "law"),
                ("\U0001F465", "Rule by the people choosing their own representatives is called popular %s.", "sovereignty")],
        ask=[("What is democracy?", "A system of <b>self-governance</b> in which power rests with the <b>citizens</b>; it is more than elections."),
             ("When was the Constitution adopted and enforced?", "<b>Adopted on 26 November 1949</b> and <b>came into force on 26 January 1950</b>."),
             ("Is voting alone enough to make a country democratic?", "No — it also needs the <b>rule of law, rights and active citizens.</b>")]),
    7: dict(  # Elections
        teach="This chapter explains elections — the Election Commission of India that conducts them, its functions "
              "and its efforts to make voting inclusive for every citizen, and the political parties that organise "
              "public opinion, how they are recognised as national or state parties, and the Anti-Defection Law.",
        points=[("\U0001F5F3️", "The ECI is an independent body that runs India's elections."),
                ("\U0001F9FE", "It prepares rolls, schedules polls and registers parties."),
                ("♿", "It makes voting inclusive with home voting, Braille and apps."),
                ("\U0001F3DB️", "Parties are recognised as national, state or unrecognised.")],
        words=[("\U0001F5F3️", "ECI"), ("\U0001F4CB", "electoral roll"), ("\U0001F4F1", "EVM"), ("♿", "home voting"),
               ("\U0001F3DB️", "political party"), ("\U0001F6AB", "defection"), ("\U0001F4DC", "manifesto"), ("\U0001F5F3️", "franchise")],
        remember="The Election Commission of India works so that elections stay free, fair, inclusive and trusted.",
        pick=[("The ECI was established on 25 January 1950 / 1947.", "1950"),
              ("Home voting is offered to senior citizens above 85 / 60 years.", "85"),
              ("A national party is recognised in one / several states.", "several"),
              ("Leaving the party you were elected on is called defection / delimitation.", "defection")],
        blanks=[("\U0001F5F3️", "Elections in India are conducted by the %s.", "ECI"),
                ("\U0001F4CB", "Updating and correcting the electoral rolls is called Special Intensive %s.", "Revision"),
                ("♿", "In 2024, voting from %s was extended for citizens above 85 years.", "home"),
                ("\U0001F6AB", "The Anti-%s Law of 1985 checks members who switch parties.", "Defection")],
        ask=[("What is the Election Commission of India?", "An <b>independent constitutional body</b> (set up 25 January 1950) that conducts free and fair elections."),
             ("How does the ECI make voting more inclusive?", "With <b>home voting, wheelchairs, Braille EVMs, apps</b> and postal ballots for service voters."),
             ("What is the difference between a national and a state party?", "A <b>national party</b> is recognised across many states; a <b>state party</b> within one state.")]),
    8: dict(  # Building Blocks in Economics: The Problem of Choice
        teach="This chapter introduces the building blocks of economics — how limited resources and unlimited wants "
              "force us to make choices, the idea of opportunity cost, the three central questions every economy "
              "must answer, and the three kinds of economy (market, planned and mixed).",
        points=[("\U0001F9EE", "Economics is about choosing how to use limited resources."),
                ("\U0001F504", "Every choice has an opportunity cost — the next-best option given up."),
                ("❓", "Every economy must decide what, how and for whom to produce."),
                ("\U0001F3E6", "Economies may be market, planned or mixed.")],
        words=[("\U0001F9EE", "economics"), ("\U0001F6D2", "needs"), ("✨", "wants"), ("⚖️", "scarcity"),
               ("\U0001F504", "opportunity cost"), ("\U0001F4C8", "PPC"), ("\U0001F3EA", "market economy"), ("\U0001F3DB️", "mixed economy")],
        remember="Because resources are scarce and wants unlimited, every choice means giving something up.",
        pick=[("Food, water and shelter are needs / wants.", "needs"),
              ("The value of the next-best option given up is the opportunity cost / price.", "opportunity cost"),
              ("A market economy is run by private decisions / the government.", "private decisions"),
              ("Most real economies are pure / mixed.", "mixed")],
        blanks=[("✨", "Human wants are %s and keep changing.", "unlimited"),
                ("\U0001F504", "Choosing one option and giving up another has an %s cost.", "opportunity"),
                ("❓", "Every economy must decide what, how and for %s to produce.", "whom"),
                ("\U0001F3E6", "An economy mixing private enterprise and government is a %s economy.", "mixed")],
        ask=[("What does Economics study?", "How societies make <b>choices</b> to use <b>limited resources</b> to satisfy <b>unlimited wants</b>."),
             ("What is opportunity cost?", "The <b>value of the next-best option</b> that is given up when a choice is made."),
             ("What three questions must every economy answer?", "<b>What to produce, how to produce, and for whom to produce.</b>")]),
    9: dict(  # The Price Puzzle: What Drives the Market
        teach="This chapter explains what drives market prices — demand and the Law of Demand, supply and the Law "
              "of Supply, how the two meet at market equilibrium, why prices keep changing, and when and why the "
              "government steps in to correct the market.",
        points=[("\U0001F6D2", "Demand is what buyers will buy at a price; it rises as price falls."),
                ("\U0001F3ED", "Supply is what sellers will offer; it rises as price rises."),
                ("⚖️", "Price settles at equilibrium, where demand equals supply."),
                ("\U0001F3DB️", "Government steps in when markets fail or turn unfair.")],
        words=[("\U0001F6D2", "demand"), ("\U0001F3ED", "supply"), ("\U0001F4C9", "Law of Demand"), ("\U0001F4C8", "Law of Supply"),
               ("⚖️", "equilibrium"), ("\U0001F4B0", "price"), ("\U0001F501", "substitutes"), ("\U0001F6D1", "price ceiling")],
        remember="Prices are set where demand and supply meet, and they shift whenever either force changes.",
        pick=[("The Law of Demand says that as price falls, quantity demanded rises / falls.", "rises"),
              ("The Law of Supply says that as price rises, quantity supplied rises / falls.", "rises"),
              ("Market equilibrium is where demand equals / exceeds supply.", "equals"),
              ("A price ceiling below the market price causes a shortage / surplus.", "shortage")],
        blanks=[("\U0001F4C9", "The Law of Demand shows an %s relationship between price and quantity demanded.", "inverse"),
                ("\U0001F4C8", "The Law of Supply shows a %s relationship between price and quantity supplied.", "direct"),
                ("⚖️", "The price where demand equals supply is the %s price.", "equilibrium"),
                ("\U0001F6D1", "If the price of an essential is capped too low, a %s results.", "shortage")],
        ask=[("What is the Law of Demand?", "An <b>inverse relationship</b>: as price falls, quantity demanded rises, and the other way round."),
             ("What is the Law of Supply?", "A <b>direct relationship</b>: as price rises, quantity supplied rises."),
             ("What is market equilibrium?", "The point where <b>quantity demanded equals quantity supplied.</b>")]),
}

SUMMARY, QBANK = sheets("class9_sst", DATA, "en")
