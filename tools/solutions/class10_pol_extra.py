# -*- coding: utf-8 -*-
"""Class 10 Social Science — "Democratic Politics II" (Civics, English): notes
for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (jess401-jess405, Reprint 2026-27).
The Quick Summary opens with a short "what this chapter teaches" explanation,
then the key points and words. The Question Bank uses pick / blanks / ask
(questions with answers). Percentages are spelled out as "per cent" so no
literal percent sign appears; each blank carries exactly one %s placeholder.
"""
from sheet_extra import sheets

DATA = {
    1: dict(  # Power-sharing
        teach="This chapter resumes the tour of democracy by asking why power should be shared. Through the "
              "contrasting stories of Belgium (which accommodated its communities) and Sri Lanka (which followed "
              "majoritarianism), it gives prudential and moral reasons for power sharing and sets out its forms.",
        points=[("\U0001F30D", "Belgium accommodated its communities; Sri Lanka's majoritarianism led to civil war."),
                ("⚖️", "Prudential reasons (less conflict, stability) and moral reasons (spirit of democracy)."),
                ("\U0001F3DB️", "Horizontal sharing is among the legislature, executive and judiciary."),
                ("\U0001F5FA️", "Vertical sharing is among central, state and local governments.")],
        words=[("\U0001F30D", "power sharing"), ("⚖️", "majoritarianism"), ("\U0001F1E7\U0001F1EA", "Belgium"),
               ("\U0001F1F1\U0001F1F0", "Sri Lanka"), ("\U0001F5E3️", "ethnic"), ("\U0001F4CA", "prudential"),
               ("\U0001F91D", "coalition"), ("\U0001F9E9", "community government")],
        remember="Power sharing is the very spirit of democracy; it reduces conflict and keeps the country united.",
        pick=[("In Belgium, most people in the Flemish region speak Dutch / French.", "Dutch"),
              ("In Sri Lanka the majority community is the Sinhala / Tamil speakers.", "Sinhala"),
              ("Sharing power among the legislature, executive and judiciary is horizontal / vertical sharing.", "horizontal"),
              ("A government formed by two or more parties is called a coalition / single-party government.", "coalition")],
        blanks=[("\U0001F1F1\U0001F1F0", "In 1956 Sri Lanka made Sinhala the only official %s.", "language"),
                ("\U0001F1E7\U0001F1EA", "Belgium amended its constitution %s times to accommodate its communities.", "four"),
                ("⚖️", "A reason based on careful calculation of gains and losses is a %s reason.", "prudential"),
                ("\U0001F3DB️", "Sharing power among organs at the same level is called the %s of powers.", "separation")],
        ask=[("What are the two kinds of reasons for power sharing?", "<b>Prudential</b> (it reduces conflict and ensures stability) and <b>moral</b> (power sharing is the spirit of democracy)."),
             ("How did Belgium and Sri Lanka differ?", "Belgium <b>accommodated</b> its communities and stayed united; Sri Lanka followed <b>majoritarianism</b> and faced a civil war."),
             ("What is horizontal power sharing?", "Power shared among the <b>legislature, executive and judiciary</b>, with checks and balances.")]),
    2: dict(  # Federalism
        teach="This chapter focuses on federalism, the vertical sharing of power between a central authority and the "
              "states. It explains the features of federalism, the three Lists of the Constitution, and how India "
              "strengthened federalism through linguistic states, a flexible language policy and decentralisation.",
        points=[("\U0001F3DB️", "Federalism divides power between a central authority and the states."),
                ("\U0001F4DC", "The Constitution has three Lists: Union, State and Concurrent."),
                ("\U0001F5E3️", "Linguistic states and a flexible language policy strengthened India's unity."),
                ("\U0001F3D8️", "The 1992 amendment gave real power to local government, the third tier.")],
        words=[("\U0001F3DB️", "federalism"), ("\U0001F4DC", "Union List"), ("\U0001F5FA️", "State List"),
               ("\U0001F91D", "Concurrent List"), ("\U0001F1EE\U0001F1F3", "jurisdiction"), ("\U0001F3D8️", "decentralisation"),
               ("\U0001F9D1‍\U0001F33E", "panchayati raj"), ("\U0001F5F3️", "local government")],
        remember="Federalism safeguards the unity of the country while accommodating its regional diversity.",
        pick=[("Defence and foreign affairs are in the Union / State List.", "Union"),
              ("The USA is a 'coming together' / 'holding together' federation.", "coming together"),
              ("If Union and State laws clash on a Concurrent subject, the Union / State law prevails.", "Union"),
              ("Local government was made powerful by the amendment of 1992 / 1947.", "1992")],
        blanks=[("\U0001F4DC", "Subjects that fall in none of the three lists are called %s subjects.", "residuary"),
                ("\U0001F5E3️", "After Independence, states were reorganised on the basis of %s.", "language"),
                ("\U0001F3D8️", "Giving power from the centre and states to local bodies is called %s.", "decentralisation"),
                ("\U0001F9D1‍\U0001F33E", "At least one-%s of local-body seats are reserved for women.", "third")],
        ask=[("What is federalism?", "A system where power is <b>divided between a central authority and the states</b>, each with its own powers."),
             ("Name the three Lists of the Constitution.", "The <b>Union List, the State List and the Concurrent List.</b>"),
             ("What did the 1992 amendment do for local government?", "Made elections <b>regular</b> and reserved seats for SC, ST, OBC and <b>one-third for women</b>.")]),
    3: dict(  # Gender, Religion and Caste
        teach="This chapter looks at three social differences that take the form of divisions in India: gender, "
              "religion and caste. It studies patriarchy and women in politics, communalism and the secular state, "
              "and the caste system, asking whether each division is expressed in politics in a healthy way.",
        points=[("♀️", "Gender division is based on social stereotypes, not biology."),
                ("\U0001F54A️", "Communalism uses religion in politics; India chose to be a secular state."),
                ("\U0001FA9C", "The caste system is special to India and still shapes politics."),
                ("\U0001F5F3️", "Raising a social division in politics can help disadvantaged groups.")],
        words=[("♀️", "patriarchy"), ("\U0001F4BC", "division of labour"), ("\U0001F54A️", "communalism"),
               ("⚖️", "secular state"), ("\U0001FA9C", "caste"), ("\U0001F5F3️", "franchise"),
               ("\U0001F64B", "feminist"), ("\U0001F3DB️", "reservation")],
        remember="Social diversity is healthy in a democracy as long as no group is treated as superior or permanently dominant.",
        pick=[("Gender division is based on biology / social expectations.", "social expectations"),
              ("A state with no official religion is a secular / communal state.", "secular"),
              ("The caste system is special to India / every country.", "India"),
              ("One-third of seats are reserved for women in panchayats / the Lok Sabha.", "panchayats")],
        blanks=[("♀️", "A system that values men more and gives them power over women is called %s.", "patriarchy"),
                ("\U0001F54A️", "Using religion in politics in a partisan, divisive way is called %s.", "communalism"),
                ("⚖️", "India gives no special status to any religion because it is a %s state.", "secular"),
                ("\U0001F3DB️", "The Women's Reservation Act was passed in the year %s.", "2023")],
        ask=[("Is gender division natural?", "No, it is based on <b>social expectations and stereotypes</b>, not on biology."),
             ("What is communalism?", "Using religion in politics in <b>exclusive, partisan terms</b>, treating one religion as superior."),
             ("Give two provisions that make India secular.", "There is <b>no official religion</b>, and everyone has <b>freedom to profess, practise and propagate</b> any religion.")]),
    4: dict(  # Political Parties
        teach="This chapter takes a close look at political parties: what they are, the functions they perform and why "
              "democracies cannot work without them. It compares one-party, two-party and multiparty systems, "
              "describes national and state parties, and explains the challenges parties face and how to reform them.",
        points=[("\U0001F5F3️", "A political party is a group that contests elections to hold power."),
                ("\U0001F4CB", "Parties contest elections, make laws, form governments and shape opinion."),
                ("\U0001F522", "India has a multiparty system with coalition governments."),
                ("⚠️", "Parties face four challenges, starting with a lack of internal democracy.")],
        words=[("\U0001F5F3️", "political party"), ("\U0001F91D", "coalition"), ("\U0001F522", "multiparty"),
               ("\U0001F3F4", "ruling party"), ("\U0001F9ED", "opposition"), ("⚠️", "defection"),
               ("\U0001F46A", "dynasty"), ("\U0001F4B0", "money power")],
        remember="Parties are a necessary condition for democracy, but they must reform to serve people well.",
        pick=[("India has a one-party / multiparty system.", "multiparty"),
              ("The USA and the UK have a two-party / one-party system.", "two-party"),
              ("An elected member who changes parties loses the seat under the anti-defection / reservation law.", "anti-defection"),
              ("The founder of the Bahujan Samaj Party was Kanshi Ram / B.R. Ambedkar.", "Kanshi Ram")],
        blanks=[("\U0001F5F3️", "A group that contests elections to hold power is a political %s.", "party"),
                ("⚠️", "Changing one's party after being elected is called %s.", "defection"),
                ("\U0001F4B0", "The growing role of %s and muscle power is a challenge for parties.", "money"),
                ("\U0001F46A", "When one family controls a party's top posts, it is called %s succession.", "dynastic")],
        ask=[("What is a political party?", "A group of people who come together to <b>contest elections and hold power</b> for the collective good."),
             ("Name the four challenges political parties face.", "Lack of <b>internal democracy</b>, <b>dynastic succession</b>, <b>money and muscle power</b>, and no <b>meaningful choice</b>."),
             ("What is the anti-defection law?", "An elected member who <b>changes parties loses the seat</b> in the legislature.")]),
    5: dict(  # Outcomes of Democracy
        teach="This chapter winds up the tour by asking what democracy delivers. It judges democracy on producing an "
              "accountable, responsive and legitimate government, on economic growth and inequality, and on "
              "accommodating social diversity and upholding the dignity and freedom of citizens.",
        points=[("\U0001F50D", "Democracy produces an accountable, responsive and legitimate government."),
                ("\U0001F4B0", "Democracy does not guarantee economic growth or reduce inequality."),
                ("\U0001F91D", "Democracy is best at accommodating social diversity and conflict."),
                ("\U0001F642", "Democracy promotes the dignity and freedom of the individual.")],
        words=[("\U0001F50D", "accountable"), ("\U0001F4C2", "transparency"), ("\U0001F3DB️", "legitimate"),
               ("\U0001F4B0", "inequality"), ("\U0001F91D", "accommodation"), ("\U0001F642", "dignity"),
               ("\U0001F54A️", "freedom"), ("\U0001F5F3️", "citizen")],
        remember="Democracy only creates the conditions for good outcomes; citizens must use them to reach their goals.",
        pick=[("Democratic decisions are slower but more / less acceptable to people.", "more"),
              ("Between 1950 and 2000, dictatorships had slightly higher / lower growth.", "higher"),
              ("Democracy is based on political / economic equality.", "political"),
              ("Democracy is not simply rule by the majority / minority.", "majority")],
        blanks=[("\U0001F50D", "A citizen's right to examine how a decision was taken is called %s.", "transparency"),
                ("\U0001F3DB️", "A democratic government is the most %s because it is the people's own.", "legitimate"),
                ("\U0001F642", "Democracy stands superior in promoting the dignity and %s of the individual.", "freedom"),
                ("\U0001F5F3️", "Public dissatisfaction with democracy turns a subject into a %s.", "citizen")],
        ask=[("How does democracy produce a legitimate government?", "Through <b>free and fair elections</b>, transparency and the <b>right to information</b>; it is the people's own government."),
             ("Does democracy guarantee economic growth?", "<b>No</b>, but among poor countries the difference from dictatorships is <b>negligible</b>."),
             ("Under what conditions does democracy accommodate diversity?", "The <b>majority must work with the minority</b>, and must not become one community's permanent rule.")]),
}

SUMMARY, QBANK = sheets("class10_pol", DATA, "en")
