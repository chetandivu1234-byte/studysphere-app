"""Class 10 Social Science — "India and the Contemporary World II" (History):
illustrated solution cards.

Same house style as class8_sst.py. Every answer is checked against the official
NCERT chapter PDFs (jess3 series, Reprint 2026-27) that were downloaded and read.
The "Write in brief", "Discuss" and "Project" exercises are the source of truth;
questions that depend on the student's own writing, newspaper reports, imagined
accounts, project or source-based research are marked own(...) instead of
inventing an answer. Literary lines and sources are never reproduced verbatim.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "The French Revolution and the nation", "5 to 12",
        do("\U0001F5FD", "Answer about how the idea of the nation was born in France."),
        answers((("What was the first clear expression of nationalism?", "the " + key("French Revolution of 1789") + ", which transferred sovereignty from the monarchy to a body of " + key("French citizens")),
                 ("What steps did the revolutionaries take to create a sense of collective identity?", "the ideas of " + key("la patrie and le citoyen") + ", a new " + key("tricolour flag") + ", the National Assembly, new hymns and oaths, a " + key("centralised administration") + ", uniform laws, and French as a common language"),
                 ("What was the Civil Code of 1804 (the Napoleonic Code)?", "it did away with privileges based on birth, established " + key("equality before the law") + " and secured the " + key("right to property") + "; Napoleon also abolished the feudal system and freed peasants from serfdom"),
                 ("How did people react to French rule in conquered areas?", "mixed — first welcomed as " + key("harbingers of liberty") + ", but increased taxation, censorship and " + key("forced conscription") + " soon turned enthusiasm to hostility"))),
        tip("A nation 'forged':", "a nation-state is one where most citizens, not just rulers, share a sense of common identity — built through struggle, not from time immemorial.")))
    s.append(card(2, "Liberalism, conservatism and the revolutionaries", "8 to 18",
        do("\U0001F4DC", "Answer about the ideas that shaped nineteenth-century Europe."),
        answers((("What did liberalism stand for?", "for the middle classes it meant " + key("freedom of the individual") + " and equality before the law, government by consent, a constitution and parliament; in economics, " + key("freedom of markets") + " and the removal of state restrictions on goods and capital"),
                 ("What was the zollverein?", "a " + key("customs union") + " formed in " + key("1834") + " at Prussia's initiative; it abolished tariff barriers and reduced the currencies from over thirty to " + key("two")),
                 ("What happened at the Congress of Vienna, 1815?", "the European powers (Britain, Russia, Prussia, Austria), hosted by " + key("Metternich") + ", drew up the Treaty of Vienna to undo Napoleon's changes, restore the " + key("Bourbon dynasty") + " and create a conservative order"),
                 ("Who was Giuseppe Mazzini?", "an Italian revolutionary, born in Genoa in " + key("1805") + ", who founded the secret societies " + key("Young Italy") + " and Young Europe and wanted Italy forged into a single unified republic"))),
        tip("A dangerous enemy:", "Metternich called Mazzini 'the most dangerous enemy of our social order', so frightening was his vision of democratic republics.")))
    s.append(card(3, "The making of Germany, Italy and Britain", "13 to 26",
        do("\U0001F91D", "Answer about how nation-states were actually made."),
        answers((("What was the Greek war of independence?", "a struggle begun in " + key("1821") + " against the Ottoman Empire; it won sympathy across Europe, and the " + key("Treaty of Constantinople (1832)") + " recognised Greece as an independent nation"),
                 ("How was Germany unified?", "Prussia led the process under its chief minister " + key("Otto von Bismarck") + "; three wars (with Austria, Denmark and France) ended in victory, and in " + key("January 1871") + " the Prussian king William I was proclaimed German Emperor at Versailles"),
                 ("How was Italy unified?", key("Cavour") + " of Sardinia-Piedmont allied with France and defeated Austria (1859); " + key("Garibaldi") + " and his Red Shirts won the south, and in " + key("1861") + " Victor Emmanuel II was proclaimed king of a united Italy"),
                 ("How was the British nation different?", "it was formed not by revolution but by a long process — the " + key("Act of Union (1707)") + " joined England and Scotland, Ireland was absorbed in 1801, and a dominant English culture shaped a 'British nation'"),
                 ("Who were Marianne and Germania?", "female " + key("allegories of the nation") + " — Marianne for France (red cap, tricolour) and Germania for Germany, who wore a " + key("crown of oak leaves") + " standing for heroism"))),
        tip("Why the Balkans exploded:", "after 1871 the Balkan peoples broke from a declining Ottoman Empire; their rivalries and big-power ambitions led to wars and finally the First World War.")))
    s.append(card(4, "Write in brief and Discuss", "28",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("What steps did the French revolutionaries take to foster collective identity? (Q2)", "the tricolour flag, the National Assembly, new hymns and oaths, a " + key("centralised administration") + ", uniform laws and weights, and making " + key("French") + " the common language"),
                 ("Who were Marianne and Germania, and why did their portrayal matter? (Q3)", "female allegories of France and Germany; by giving the nation a " + key("concrete human form") + ", people could identify with it and feel united"),
                 ("Briefly trace German unification. (Q4)", "led by Prussia and " + key("Bismarck") + " through three wars with Austria, Denmark and France, completed when William I was proclaimed Emperor at Versailles in " + key("1871")),
                 ("What is meant by the 1848 revolution of the liberals? (Discuss Q1)", "a revolution led by the educated " + key("middle classes") + " demanding constitutionalism and nation-states — a constitution, freedom of the press and of association, and an end to autocracy"),
                 ("Why did nationalist tensions emerge in the Balkans? (Discuss Q5)", "the decline of the " + key("Ottoman Empire") + ", rival Slavic claims to territory and independence, and intense " + key("big-power rivalry") + " among Russia, Germany, England and Austria-Hungary"))),
        own("Write in brief Q1 (notes on Mazzini, Cavour, the Greek war, the Frankfurt parliament, the role of women) and Q5 (Napoleon's administrative changes) are short descriptive notes best written in your own words; Discuss Q2 and Q3 and the Project (nationalist symbols and culture) are for your own research and writing.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The War, Khilafat and Non-Cooperation", "30 to 33",
        do("\U0001FA9E", "Answer about the start of the mass movement."),
        answers((("What is the idea of satyagraha?", "a method of mass agitation that stressed the " + key("power of truth") + " and non-violence; if the cause was true, one could win by " + key("appealing to the conscience") + " of the oppressor, without physical force"),
                 ("Why were Indians outraged by the Rowlatt Act (1919)?", "it was rushed through despite Indian opposition and gave the government power to " + key("repress political activities") + " and detain prisoners " + key("without trial") + " for two years"),
                 ("What happened at Jallianwalla Bagh?", "on " + key("13 April 1919") + ", General " + key("Dyer") + " blocked the exits of an enclosed ground at Amritsar and opened fire on a peaceful Baisakhi crowd, killing hundreds"),
                 ("Why did Gandhiji take up the Khilafat issue?", "to bring " + key("Hindus and Muslims") + " together in one movement; a Khilafat Committee was formed in Bombay in March 1919 with leaders like " + key("Muhammad Ali and Shaukat Ali")))),
        tip("When it was adopted:", "the Non-Cooperation programme was adopted at the Congress session at Nagpur in December 1920, and the movement began in January 1921.")))
    s.append(card(2, "Differing strands within the movement", "34 to 41",
        do("\U0001F33E", "Answer about who joined and why."),
        answers((("How did non-cooperation affect the towns?", "students and teachers left government schools, lawyers gave up practice, councils were boycotted and " + key("foreign cloth was burnt") + " — imports of foreign cloth halved between 1921 and 1922"),
                 ("How did the movement spread in the countryside?", "in Awadh " + key("Baba Ramchandra") + " led peasants against talukdars (demanding lower rents and an end to begar); in the Gudem Hills " + key("Alluri Sitaram Raju") + " led a militant tribal revolt"),
                 ("Why did Gandhiji call off Non-Cooperation in February 1922?", "because the movement turned violent at " + key("Chauri Chaura") + ", where a crowd clashed with police and set fire to a police station"),
                 ("What was the Salt March?", "Gandhiji's march with " + key("78 volunteers") + " over " + key("240 miles") + " from Sabarmati to " + key("Dandi") + ", where on 6 April 1930 he broke the salt law — beginning the Civil Disobedience Movement"))),
        tip("A symbol for all:", "salt was chosen because it was used by rich and poor alike, so the demand to abolish the salt tax could unite every class against British rule.")))
    s.append(card(3, "Civil Disobedience and collective belonging", "41 to 49",
        do("\U0001F1EE\U0001F1F3", "Answer about the later movement and national feeling."),
        answers((("How was Civil Disobedience different from Non-Cooperation?", "people now not only refused cooperation but actively " + key("broke colonial laws") + " — making salt, refusing taxes and chaukidari dues, and picketing liquor shops"),
                 ("How did different groups see the movement?", "rich peasants (Patidars, Jats) fought high revenue; poor peasants wanted rent remitted; " + key("business classes") + " (FICCI, G.D. Birla) wanted protection; and large numbers of " + key("women") + " took part"),
                 ("What was the Poona Pact (September 1932)?", "an agreement between " + key("Ambedkar") + " and Gandhiji giving the Depressed Classes " + key("reserved seats") + " in legislative councils, voted in by the general electorate, instead of separate electorates"),
                 ("How did Bharat Mata become a symbol of the nation?", key("Bankim Chandra Chattopadhyay") + " wrote 'Vande Mataram'; " + key("Abanindranath Tagore") + " painted Bharat Mata (1905) as a calm, divine figure, and devotion to her became a mark of nationalism"))),
        tip("Flags and folklore:", "by 1921 Gandhiji had designed the tricolour Swaraj flag with a spinning wheel, and nationalists revived folk tales and reinterpreted history to build a sense of unity.")))
    s.append(card(4, "Write in brief and Discuss", "50",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why is the growth of nationalism in colonies linked to anti-colonialism? (Q1a)", "people discovered their " + key("unity") + " in the shared struggle against colonialism; the sense of being oppressed tied many different groups together"),
                 ("How did the First World War help the National Movement? (Q1b)", "it raised " + key("taxes and prices") + " (prices doubled), brought forced recruitment, and was followed by crop failures and an influenza epidemic — causing widespread hardship and anger"),
                 ("Why did Gandhiji withdraw Non-Cooperation? (Q1d)", "after the " + key("Chauri Chaura") + " violence (February 1922); he felt the movement was turning violent and that satyagrahis needed better training"),
                 ("What is meant by satyagraha? (Q2)", "mass agitation based on the " + key("power of truth and non-violence") + ", winning over the oppressor by appealing to conscience rather than by force"),
                 ("Why did the Salt March become an effective symbol of resistance? (Discuss Q2)", "salt was used by " + key("rich and poor alike") + ", so breaking the unjust salt law let people of every class join, and it exposed the oppressive face of British rule"))),
        own("Write in brief Q3 (newspaper reports on Jallianwala Bagh and the Simon Commission) and Q4 (comparing Bharat Mata with Germania), Discuss Q1 and Q3 (listing social groups and imagining a woman's experience), and the Project on Indo-China are for your own writing and research.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "The pre-modern world", "53 to 56",
        do("\U0001F9ED", "Answer about early global connections."),
        answers((("How was the world linked in pre-modern times?", "by travellers, traders, priests and pilgrims who carried goods, money, skills, ideas and even germs; as early as " + key("3000 BCE") + " coastal trade linked the Indus valley with West Asia"),
                 ("What were the silk routes?", "overland and sea routes that knitted Asia to Europe and North Africa, carrying " + key("Chinese silk") + ", pottery, Indian textiles and spices, and precious metals — and along which Buddhism and other faiths spread"),
                 ("How did food show long-distance exchange?", "foods like " + key("potatoes, maize, tomatoes, chillies and groundnuts") + " reached Europe and Asia only after Columbus reached the " + key("Americas") + "; the potato even helped Europe's poor live longer"),
                 ("How did disease aid European conquest of America?", "America's people had no immunity to " + key("smallpox") + "; the germs the Spanish carried spread ahead of them and decimated communities, paving the way for conquest"))),
        tip("A deadly weapon:", "the most powerful weapon of the Spanish conquerors was not a gun but the germ of smallpox, against which the Americans had no defence.")))
    s.append(card(2, "The nineteenth-century world economy", "57 to 67",
        do("\U0001F310", "Answer about trade, labour and capital flows."),
        answers((("What are the three flows of the world economy?", "the flow of " + key("trade") + " (in goods), the flow of " + key("labour") + " (people migrating for work), and the movement of " + key("capital") + " for investment over long distances"),
                 ("What happened when Britain abolished the Corn Laws?", "food could be " + key("imported more cheaply") + " than grown at home; British farming could not compete, land lay uncultivated, and people lost work and migrated to cities or overseas"),
                 ("What was the impact of rinderpest in Africa?", "the cattle plague, arriving in the late 1880s, killed " + key("90 per cent") + " of the cattle; the loss of livelihoods forced Africans into the labour market and helped Europeans conquer the continent"),
                 ("What was indentured labour migration from India?", "bonded workers under five-year contracts went to plantations abroad (the Caribbean, " + key("Mauritius, Fiji") + "); described as a " + key("'new system of slavery'") + ", it was abolished in 1921"))),
        tip("A role in world trade:", "Britain had a trade surplus with India, which it used to balance its deficits with other countries — so India helped keep the whole system of multilateral settlement working.")))
    s.append(card(3, "Wars, Depression and rebuilding", "68 to 77",
        do("\U0001F4C9", "Answer about the twentieth-century economy."),
        answers((("Why was the First World War a new kind of war?", "it was the first " + key("modern industrial war") + ", using machine guns, tanks and aircraft on a huge scale; " + key("9 million died") + " and 20 million were injured, mostly men of working age"),
                 ("Who pioneered mass production, and how?", key("Henry Ford") + ", who adapted the " + key("assembly line") + " to his Detroit car plant; the T-Model Ford was the world's first mass-produced car"),
                 ("What caused the Great Depression?", "chiefly " + key("agricultural overproduction") + " with falling prices, and the sudden " + key("withdrawal of US loans") + " from around 1929, which collapsed banks, incomes and trade worldwide"),
                 ("What were the Bretton Woods institutions?", "the " + key("IMF") + " and the " + key("World Bank") + ", set up at the 1944 Bretton Woods conference to preserve economic stability and finance post-war reconstruction, based on " + key("fixed exchange rates")))),
        tip("How India felt the Depression:", "between 1928 and 1934 India's exports halved and wheat prices fell by half; peasants fell into debt, and India became an exporter of gold.")))
    s.append(card(4, "Write in brief and Discuss", "78",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Give one Asian and one American example of pre-seventeenth-century exchange. (Q1)", "Asia: " + key("Chinese silk and pottery") + " travelling the silk routes; the Americas: foods like " + key("potatoes and maize") + " passing to Europe and Asia after Columbus"),
                 ("How did disease help colonise the Americas? (Q2)", "Americans had no immunity to " + key("smallpox") + "; it spread ahead of the Europeans, decimated whole communities and cleared the way for conquest"),
                 ("Effect of abolishing the Corn Laws? (Q3a)", "cheap food imports flooded Britain, home farming collapsed, and displaced workers " + key("migrated") + " to cities and overseas"),
                 ("Effect of the Great Depression on India? (Q3d)", "exports and imports halved, " + key("prices crashed") + ", peasants fell into debt, and India exported gold while the government refused to lower revenue demands"),
                 ("What is meant by the Bretton Woods Agreement? (Q5)", "the 1944 agreement that set up the " + key("IMF and World Bank") + " and a system of fixed exchange rates pegged to the US dollar, to keep the post-war world economy stable"))),
        own("Q3 (b, c, e), Q4 (technology and food), Q7 (the three flows with Indian examples), Q8 (causes of the Depression) and Q9 (the G-77) can be answered from the chapter in your own words; Q6 (a letter as an indentured labourer) and the Project on mining are for your own writing and research.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Before and after the factory", "81 to 88",
        do("\U0001F9F5", "Answer about early industry in Britain."),
        answers((("What is proto-industrialisation?", "large-scale industrial production " + key("for an international market") + " that existed " + key("before factories") + " — merchants supplied money to peasants and artisans who produced goods in the countryside"),
                 ("How did the factory change production?", key("Richard Arkwright") + " created the cotton mill, bringing all the costly machines and processes " + key("under one roof") + " for closer supervision, quality control and regulation of labour"),
                 ("Was industrialisation rapid?", "no — cotton and metals led, but " + key("traditional industries") + " did not quickly disappear; even at the end of the century less than " + key("20 per cent") + " of workers were in advanced sectors, and new technology spread slowly"),
                 ("Why did British industrialists prefer hand labour?", "there was " + key("no shortage of labour") + ", so wages were low; demand was often " + key("seasonal") + ", and the market wanted goods with intricate designs that machines could not make"))),
        tip("A slow machine:", "James Watt patented his steam engine in 1781, yet by the early nineteenth century there were no more than 321 steam engines in all of England.")))
    s.append(card(2, "Industrialisation in colonial India", "89 to 96",
        do("\U0001F9F5", "Answer about weavers and the East India Company."),
        answers((("How did the Company control weavers?", "after gaining power it appointed the " + key("gomastha") + " to supervise weavers, and used a " + key("system of advances") + " (loans) that tied weavers to the Company and stopped them selling to other buyers"),
                 ("What was 'Manchester coming to India'?", "cheap machine-made " + key("British cloth") + " flooded India; cotton piece-goods fell from 33 per cent of India's exports (1811-12) to " + key("3 per cent") + " by 1850-51, while imports rose to over half the value of Indian imports by the 1870s"),
                 ("When did factories come up in India?", "the first cotton mill opened in " + key("Bombay in 1854") + "; jute mills came up in Bengal (1855), and J.N. Tata set up the first iron and steel works at " + key("Jamshedpur in 1912")),
                 ("Where did the factory workers come from?", "mostly from the " + key("districts around") + " — over half of Bombay's cotton workers (1911) came from Ratnagiri — recruited through a " + key("jobber") + " who held much power over them"))),
        tip("The fly shuttle:", "handloom weavers survived by adopting small innovations; by 1941 over 35 per cent of Indian handlooms had a fly shuttle, which raised output and let them compete with the mills.")))
    s.append(card(3, "Industrial growth and the market", "97 to 101",
        do("\U0001F4E2", "Answer about small industry, war and advertising."),
        answers((("Why did small-scale production survive?", "large industries were a small segment — only " + key("5 per cent") + " of workers were in registered factories in 1911; most worked in small workshops, and handloom cloth production actually " + key("trebled") + " between 1900 and 1940"),
                 ("Why did Indian industry grow during the First World War?", "British mills were busy with war production, so " + key("Manchester imports declined") + "; Indian mills won a vast home market and were called on to " + key("supply war needs") + " like jute bags and uniforms"),
                 ("How did manufacturers create new consumers?", "through " + key("advertisements") + " — labels marked 'MADE IN MANCHESTER', images of Indian gods, and " + key("calendars") + " hung even in poor homes, which shaped a new consumer culture"),
                 ("How did advertisements carry the swadeshi message?", "Indian manufacturers urged that if you " + key("care for the nation") + ", you should buy goods that Indians produce — making the advertisement a vehicle of swadeshi"))),
        tip("The China trade root:", "many early Indian industrialists — like Dwarkanath Tagore and the Tatas — first made their fortunes in the export trade with China before turning to factories.")))
    s.append(card(4, "Write in brief and Discuss", "102",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why did women workers in Britain attack the Spinning Jenny? (Q1a)", "the Jenny " + key("reduced the demand for labour") + "; women who survived on hand spinning feared losing their work, so they attacked the new machines"),
                 ("Why did merchants move to the villages in the seventeenth century? (Q1b)", "in the towns the powerful " + key("trade guilds") + " controlled production and blocked new producers, so merchants turned to the " + key("countryside") + ", where poor peasants gladly took the work"),
                 ("Why did the East India Company appoint gomasthas? (Q1d)", "to gain " + key("direct control") + " over weavers — supervising them, collecting supplies, checking quality and eliminating the earlier traders and brokers"),
                 ("True or False: India dominated the fine-textile market till the eighteenth century. (Q2b)", key("True") + " — before machine industry, India's fine cottons and silks dominated the international textile market"),
                 ("What is meant by proto-industrialisation? (Q3)", "the phase of large-scale industrial production " + key("for the market") + " that came before factories, carried on by peasants and artisans in the countryside for town merchants"))),
        own("Q1c (the decline of Surat), the rest of Q2 (True/False), Discuss Q2 (how the Company procured supplies) and Q4 (industry in the First World War) can be answered from the chapter; Q3 of Discuss (an encyclopaedia article) and the Project on a local industry are for your own writing and research.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "The first printed books and print in Europe", "106 to 110",
        do("\U0001F4D6", "Answer about the earliest print and its arrival in Europe."),
        answers((("Where did print technology begin?", "in " + key("China, Japan and Korea") + " as hand printing; from " + key("AD 594") + " books in China were printed by rubbing paper against inked woodblocks, and the imperial state was the major producer"),
                 ("How did print come to Europe?", "Chinese paper reached Europe by the silk route, and " + key("Marco Polo") + " brought knowledge of woodblock printing back to Italy in " + key("1295") + "; from there it spread across Europe"),
                 ("What was Gutenberg's printing press?", "the first-known press, developed at Strasbourg in the " + key("1430s") + ", using movable " + key("metal type") + "; the first book Gutenberg printed was the " + key("Bible")),
                 ("What was the print revolution?", "the shift from hand printing to " + key("mechanical printing") + " — in the sixteenth century about " + key("200 million") + " books flooded Europe, transforming people's relationship to knowledge and authority"))),
        tip("Fast for its time:", "the Gutenberg press could print 250 sheets on one side per hour — far quicker than copying a book by hand or carving each woodblock.")))
    s.append(card(2, "The print revolution and reading mania", "111 to 118",
        do("\U0001F4DA", "Answer about print, religion and new readers."),
        answers((("How did print create a new reading public?", "it " + key("lowered the cost") + " of books so they reached more people; printers published illustrated ballads and folk tales, so even the " + key("hearing public") + " and reading public mingled"),
                 ("How did print affect the Reformation?", "in 1517 " + key("Martin Luther") + "'s Ninety Five Theses were printed and read widely, splitting the Church and beginning the " + key("Protestant Reformation") + "; Luther called printing the ultimate gift of God"),
                 ("Why did the Roman Church fear print?", "it feared the spread of " + key("rebellious and irreligious ideas") + "; after readers like the miller Menocchio questioned the faith, the Church kept an " + key("Index of Prohibited Books") + " from 1558"),
                 ("How did print prepare the ground for the French Revolution?", "it spread " + key("Enlightenment ideas") + " (Voltaire, Rousseau), created a culture of debate, and produced literature mocking the monarchy — opening up the possibility of " + key("thinking differently")))),
        tip("Tremble, tyrants:", "the novelist Mercier believed books could sweep away despotism — in his stories heroes are transformed into enlightened thinkers by the act of reading.")))
    s.append(card(3, "Print comes to India", "119 to 128",
        do("\U0001F1EE\U0001F1F3", "Answer about print, reform and freedom in India."),
        answers((("How did print come to India?", "the printing press first came to " + key("Goa") + " with Portuguese missionaries in the mid-sixteenth century; the first Tamil book was printed in 1579, and from " + key("1780") + " Hickey's " + key("Bengal Gazette") + " began English printing"),
                 ("How did print serve religious reform and debate?", "reformers and the orthodoxy argued in print — " + key("Rammohun Roy") + " published the Sambad Kaumudi (1821), the orthodoxy replied with the Samachar Chandrika, and newspapers created " + key("pan-Indian identities")),
                 ("What did print culture mean for women?", "their lives and feelings were written about, and reading grew in middle-class homes; some, like " + key("Rashsundari Debi") + ", learnt to read in secret — her " + key("Amar Jiban (1876)") + " was the first full-length autobiography in Bengali"),
                 ("What did print mean for the poor and for reformers?", "cheap books and public libraries spread access; " + key("Jyotiba Phule") + " (Gulamgiri, 1871), Ambedkar and " + key("Periyar") + " wrote powerfully against caste injustice"))),
        tip("Print and censorship:", "as the vernacular press turned nationalist, the government passed the Vernacular Press Act in 1878 (modelled on the Irish Press Laws) to censor it.")))
    s.append(card(4, "Write in brief and Discuss", "128",
        do("\U0001F4DD", "Answer the chapter questions."),
        answers((("Why did woodblock print come to Europe only after 1295? (Q1a)", "because " + key("Marco Polo") + ", returning from China in 1295, brought back the knowledge of " + key("woodblock printing") + ", which Europe had not had before"),
                 ("Why did Martin Luther praise print? (Q1b)", "print spread his ideas quickly and widely (his New Testament sold 5,000 copies in weeks); he felt it was the " + key("greatest gift of God") + " for the Reformation"),
                 ("Why did the Church keep an Index of Prohibited Books? (Q1c)", "it was troubled by " + key("popular readings") + " that questioned the faith, so it controlled publishers and listed banned books to repress heretical ideas"),
                 ("Write a short note on the Vernacular Press Act. (Q2c)", "passed in " + key("1878") + ", modelled on the Irish Press Laws, it gave the government wide powers to " + key("censor") + " the vernacular press and seize presses that printed 'seditious' matter"),
                 ("What did the spread of print mean for reformers? (Q3c)", "it let them carry debates on " + key("widow remarriage, caste and religion") + " to a wide public in the everyday language of ordinary people, shaping public opinion"))),
        own("Q1d (Gandhi on liberty of the press), Q2 (a, b on the Gutenberg Press and Erasmus), Q3 (a, b on women and the poor), and Discuss Q1-Q4 can be answered from the chapter in your own words; the Project on changes in print technology is for your own research.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Rise of Nationalism in Europe.pdf",
         title="The Rise of Nationalism in Europe", unit="India and the Contemporary World II &middot; Events and Processes", build=ch1),
    dict(number=2, file="02 - Nationalism in India.pdf",
         title="Nationalism in India", unit="India and the Contemporary World II &middot; Events and Processes", build=ch2),
    dict(number=3, file="03 - The Making of a Global World.pdf",
         title="The Making of a Global World", unit="India and the Contemporary World II &middot; Livelihoods, Economies and Societies", build=ch3),
    dict(number=4, file="04 - The Age of Industrialisation.pdf",
         title="The Age of Industrialisation", unit="India and the Contemporary World II &middot; Livelihoods, Economies and Societies", build=ch4),
    dict(number=5, file="05 - Print Culture and the Modern World.pdf",
         title="Print Culture and the Modern World", unit="India and the Contemporary World II &middot; Everyday Life, Culture and Politics", build=ch5),
]

SOLUTIONS = CHAPTERS
