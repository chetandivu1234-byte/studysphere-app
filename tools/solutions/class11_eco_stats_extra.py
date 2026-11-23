"""Class 11 Economics "Statistics for Economics" (NCERT, code kest1): notes for
the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (kest101-kest108, Reprint 2026-27).
Each chapter gives a short "what this chapter teaches" line, four key points,
eight words, a remember line, and the Question Bank items (pick / blanks / ask).
Percent signs in the fill-in-the-blank text would be taken as string formatting,
so none are used there (they are spelt "per cent" instead).
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Introduction
        teach="This opening chapter explains why a student of economics needs statistics. Economics studies how "
              "people use scarce resources that have alternative uses, through consumption, production and "
              "distribution. Statistics supplies the economic data, helps analyse the causes of a problem, and "
              "helps judge whether a policy is working.",
        points=[("📉", "Economics studies how people use scarce resources that have alternative uses."),
                ("🧩", "Its three branches are consumption, production and distribution."),
                ("🔢", "Economic facts stated in numbers are called economic data."),
                ("🛠️", "Statistics gathers, summarises and analyses that data to help form policy.")],
        words=[("🛒", "consumer"), ("🏭", "producer"), ("⚖️", "scarcity"), ("🍽️", "consumption"),
               ("🔧", "production"), ("💰", "distribution"), ("🔢", "quantitative data"), ("🏷️", "qualitative data")],
        remember="Statistics is a tool: it helps analyse economic problems, it does not solve them by itself.",
        pick=[("Statistics can deal with quantitative data only / both quantitative and qualitative data.", "both quantitative and qualitative data"),
              ("The root of every economic problem is scarcity / surplus.", "scarcity"),
              ("Data stated in numbers are qualitative / quantitative data.", "quantitative"),
              ("Economics has three / five main branches.", "three")],
        blanks=[("🛒", "One who buys goods to satisfy wants is a %s.", "consumer"),
                ("🏭", "How a producer decides what and how to produce is the study of %s.", "production"),
                ("🔢", "Economic facts stated in numbers are called %s.", "economic data"),
                ("⚖️", "The basic economic problem arises from unlimited wants and limited %s.", "resources")],
        ask=[("Name the three branches of economics.", "<b>Consumption, production and distribution</b>."),
             ("Can statistics solve an economic problem by itself?", "<b>No</b> — it helps analyse the problem; people and policy solve it."),
             ("Give one difference between quantitative and qualitative data.", "Quantitative data are <b>stated in numbers</b> (income, price); qualitative data describe a <b>quality</b> (gender, literacy).")]),
    2: dict(  # Collection of Data
        teach="This chapter is about where economic data come from. The student learns the difference between "
              "primary data (collected first-hand) and secondary data (already collected by someone else), between "
              "a census and a sample, and between the sampling error and the non-sampling error.",
        points=[("📋", "Primary data are collected first-hand; secondary data are already collected by others."),
                ("👥", "A census covers every unit; a sample studies a representative part."),
                ("🎲", "In random sampling every unit has an equal chance of selection."),
                ("⚠️", "Sampling error shrinks with a larger sample; non-sampling error does not.")],
        words=[("📋", "primary data"), ("📰", "secondary data"), ("👥", "census"), ("🔬", "sample"),
               ("🔁", "variable"), ("🎲", "random sampling"), ("📉", "sampling error"), ("⚠️", "non-sampling error")],
        remember="A larger sample reduces the sampling error, but not the non-sampling error.",
        pick=[("Data collected by the investigator first-hand are primary / secondary data.", "primary"),
              ("A survey covering every unit of the population is a census / sample.", "census"),
              ("Non-sampling errors can / cannot be reduced by taking a larger sample.", "cannot"),
              ("In random sampling every unit has an equal / unequal chance of selection.", "equal")],
        blanks=[("📰", "Data already collected and processed by someone else are %s data.", "secondary"),
                ("🔬", "A smaller group chosen to represent the population is a %s.", "sample"),
                ("🎯", "Out of a village of 200 farms, if 50 are surveyed the sample size is %s.", "50"),
                ("⚠️", "The error that a larger sample does NOT reduce is the %s error.", "non-sampling")],
        ask=[("What is the difference between primary and secondary data?", "<b>Primary data</b> are collected first-hand by the investigator; <b>secondary data</b> are taken from an existing source."),
             ("Why is a sample often preferred to a census?", "A sample gives reliable results at far lower <b>cost and time</b>."),
             ("Which error is more serious and why?", "The <b>non-sampling error</b> — it is not reduced by a larger sample and can occur even in a census.")]),
    3: dict(  # Organisation of Data
        teach="This chapter organises raw, unordered data into groups. The student learns qualitative, "
              "quantitative, temporal and spatial classification, the idea of a frequency distribution, the class "
              "mark, class limits, and the difference between discrete and continuous variables.",
        points=[("🗂️", "Classification arranges raw data into groups by a common characteristic."),
                ("📏", "Class mark = (upper limit + lower limit) ÷ 2."),
                ("🔢", "A discrete variable takes only whole values; a continuous one takes any value."),
                ("📊", "A frequency distribution shows how often each value or class occurs.")],
        words=[("🗂️", "classification"), ("📦", "raw data"), ("📊", "frequency"), ("📏", "class mark"),
               ("📐", "class interval"), ("🔢", "discrete variable"), ("📈", "continuous variable"), ("✔️", "tally marks")],
        remember="Class mark = (upper limit + lower limit) ÷ 2; it stands for the whole class.",
        pick=[("Unorganised data are called raw / cooked data.", "raw"),
              ("Height is a discrete / continuous variable.", "continuous"),
              ("The class midpoint is the average of the class limits / frequencies.", "limits"),
              ("Range is the difference / sum of the largest and smallest values.", "difference")],
        blanks=[("📏", "The class mark of the class 50-60 is %s.", "55"),
                ("🔢", "'Number of students in a class' is a %s variable.", "discrete"),
                ("📊", "The number of times a value occurs is its %s.", "frequency"),
                ("🗂️", "The number of classes is usually kept between six and %s.", "fifteen")],
        ask=[("What is the class mark and how is it found?", "It is the <b>mid-value of a class</b>, found as (upper limit + lower limit) ÷ 2."),
             ("Give one discrete and one continuous variable.", "Discrete: <b>number of children</b>; continuous: <b>height</b>."),
             ("What is the range of a data set?", "The <b>difference between its largest and smallest</b> observations.")]),
    4: dict(  # Presentation of Data
        teach="This chapter shows how organised data are presented so they can be grasped quickly: textual, "
              "tabular and diagrammatic forms. The student learns the parts of a table and the frequency diagrams "
              "— histogram, frequency polygon and ogive — and when to use each.",
        points=[("📝", "Data can be presented textually, in tables, or through diagrams."),
                ("📑", "A good table has a number, title, captions, stubs, body, unit, source and note."),
                ("📊", "A histogram's bar AREAS are proportional to the class frequencies."),
                ("📈", "An ogive locates the median; a histogram locates the mode.")],
        words=[("📝", "textual"), ("📑", "tabular"), ("🖼️", "diagram"), ("📊", "histogram"),
               ("📐", "frequency polygon"), ("📈", "ogive"), ("📊", "bar diagram"), ("🥧", "pie diagram")],
        remember="Histogram shows the mode; ogive shows the median; a line graph shows the long-term trend.",
        pick=[("A bar diagram is a one-dimensional / two-dimensional diagram.", "one-dimensional"),
              ("A histogram helps find the mode / mean graphically.", "mode"),
              ("An ogive helps locate the median / mode graphically.", "median"),
              ("A histogram can be drawn only for continuous / discrete classification.", "continuous")],
        blanks=[("📝", "Describing data within the running text is %s presentation.", "textual"),
                ("📊", "Joining the mid-tops of a histogram gives a frequency %s.", "polygon"),
                ("📈", "An arithmetic line graph helps us understand the long-term %s.", "trend"),
                ("📑", "The heading at the top of each column of a table is the %s.", "caption")],
        ask=[("Name the three forms of presenting data.", "<b>Textual, tabular and diagrammatic</b>."),
             ("Which graph gives the median and which gives the mode?", "The <b>ogive</b> gives the median; the <b>histogram</b> gives the mode."),
             ("What does the area of a histogram bar represent?", "Its <b>class frequency</b>.")]),
    5: dict(  # Measures of Central Tendency
        teach="This chapter summarises a whole data set in one representative value. The student learns the "
              "arithmetic mean (direct, assumed-mean and step-deviation methods), the median and quartiles, and "
              "the mode, for ungrouped, discrete and continuous data.",
        points=[("➗", "Arithmetic mean = sum of observations ÷ number of observations."),
                ("↔️", "Median is the middle value and is not affected by extreme items."),
                ("🔝", "Mode is the most frequently occurring value."),
                ("⚖️", "The median always lies between the mean and the mode.")],
        words=[("➗", "arithmetic mean"), ("↔️", "median"), ("🔝", "mode"), ("🎯", "assumed mean"),
               ("🪜", "step deviation"), ("📐", "quartile"), ("📏", "class mark"), ("🏆", "modal class")],
        remember="Sum of deviations from the mean = 0; the median always lies between the mean and the mode.",
        pick=[("The average most affected by extreme values is the mean / median.", "mean"),
              ("The best average for the most frequent size of shoe is the mode / mean.", "mode"),
              ("The median divides an ordered series into two / four equal parts.", "two"),
              ("Quartiles divide the data into three / four equal parts.", "four")],
        blanks=[("➗", "The mean of 40, 50, 55, 78 and 58 is %s.", "56.2"),
                ("↔️", "The median of 1, 3, 4, 5, 6, 7, 8, 10, 12 is %s.", "6"),
                ("🏆", "The class with the highest frequency is the %s class.", "modal"),
                ("📐", "The lower quartile Q1 is the size of the (N+1)/%s th item.", "4")],
        ask=[("Which average uses every observation and is pulled by extremes?", "The <b>arithmetic mean</b>."),
             ("State the empirical position of the three averages.", "The <b>median always lies between the mean and the mode</b>."),
             ("How do you find the median of a continuous series?", "Median = L + [(N/2 − cf)/f] × h, using the <b>median class</b>.")]),
    6: dict(  # Correlation
        teach="This chapter measures the relationship between two variables. The student learns positive and "
              "negative correlation, the scatter diagram, Karl Pearson's coefficient of correlation and Spearman's "
              "rank correlation, and the warning that correlation is covariation, not causation.",
        points=[("↗️", "Positive correlation: variables move together; negative: they move opposite."),
                ("📏", "Karl Pearson's r lies between −1 and +1 and has no unit."),
                ("🔗", "Correlation measures covariation, not causation."),
                ("🪜", "Spearman's rank correlation is used when items can only be ranked.")],
        words=[("🔗", "correlation"), ("↗️", "positive"), ("↘️", "negative"), ("✴️", "scatter diagram"),
               ("👤", "Karl Pearson"), ("📏", "coefficient r"), ("🪜", "rank correlation"), ("🔄", "covariation")],
        remember="r lies between −1 and +1; correlation does not prove causation.",
        pick=[("The range of the correlation coefficient is 0 to 1 / minus one to plus one.", "minus one to plus one"),
              ("The unit of r is percentage / non-existent.", "non-existent"),
              ("Income and consumption are positively / negatively correlated.", "positively"),
              ("The tool that fits any type of relationship is the scatter diagram / Pearson's r.", "scatter diagram")],
        blanks=[("↗️", "When two variables move in the same direction the correlation is %s.", "positive"),
                ("📏", "Karl Pearson's coefficient r always lies between −1 and %s.", "+1"),
                ("🪜", "The rank-correlation method was developed by %s.", "Spearman"),
                ("🔗", "If r = 0 the two variables are not %s related.", "linearly")],
        ask=[("Does correlation imply causation?", "<b>No</b> — it only shows covariation, not that one causes the other."),
             ("When is rank correlation used instead of Pearson's r?", "When items can be <b>ranked but not measured precisely</b> (beauty, honesty)."),
             ("What does a value of r near +1 mean?", "A <b>strong positive linear</b> relationship.")]),
    7: dict(  # Index Numbers
        teach="This chapter builds index numbers — a device for measuring the change in a group of variables "
              "against a base period set at 100. The student learns the aggregative method (simple, Laspeyres and "
              "Paasche), the averaging-relatives method, and the main indices: CPI, WPI, IIP and the Sensex.",
        points=[("💯", "The base period is given the index 100; other periods are compared to it."),
                ("🛒", "A weighted index gives each item importance by its quantity or spending share."),
                ("📈", "Laspeyres uses base-period quantities; Paasche uses current-period quantities."),
                ("🧾", "CPI tracks retail prices; WPI tracks wholesale prices; IIP tracks output.")],
        words=[("🔢", "index number"), ("💯", "base period"), ("🏷️", "price index"), ("🛒", "weighted index"),
               ("📈", "Laspeyres"), ("📉", "Paasche"), ("🧾", "Consumer Price Index"), ("🏭", "Wholesale Price Index")],
        remember="Base period = 100; a weighted index reflects the relative importance of the items.",
        pick=[("The base period is given the index number 100 / 1.", "100"),
              ("A Consumer Price Index measures retail / wholesale prices.", "retail"),
              ("Inflation is generally measured by the wholesale / producers' price index.", "wholesale"),
              ("The item with the highest weight in the CPI for industrial workers is food / housing.", "food")],
        blanks=[("📈", "A weighted index using base-period quantities is %s price index.", "Laspeyres'"),
                ("📉", "A weighted index using current-period quantities is %s price index.", "Paasche's"),
                ("💯", "An index number of 250 means the value is two and a half times the %s period.", "base"),
                ("🧾", "The index that tracks the physical volume of production is the %s.", "IIP")],
        ask=[("What does the base period index of 100 mean?", "It is the <b>reference value</b> against which every other period's index is compared."),
             ("Give the difference between a price index and a quantity index.", "A <b>price index</b> measures change in prices; a <b>quantity index</b> measures change in physical volume."),
             ("If the CPI is 400, what must a Rs 4,000 base salary become to keep the same standard?", "<b>Rs 16,000</b> (4000 × 400 ÷ 100).")]),
    8: dict(  # Use of Statistical Tools
        teach="This closing chapter puts every tool to work in a real project. The student learns the steps of a "
              "statistical project — identifying a problem, choosing a target group, collecting and organising "
              "data, analysing it with the mean, standard deviation and correlation, and drawing conclusions.",
        points=[("🧭", "A project moves from problem → target group → data → presentation → analysis → conclusion."),
                ("📋", "Data are collected with a questionnaire or an interview schedule."),
                ("🛠️", "Mean, standard deviation and correlation analyse the collected data."),
                ("📚", "Secondary sources used must be listed in the bibliography.")],
        words=[("🧭", "project"), ("🎯", "target group"), ("📋", "questionnaire"), ("📝", "primary data"),
               ("📰", "secondary data"), ("📊", "tabulation"), ("🔍", "analysis"), ("📚", "bibliography")],
        remember="A project: problem → target group → collect → present → analyse → conclude → bibliography.",
        pick=[("The group a study focuses on is the target group / control group.", "target group"),
              ("Primary data are collected with a questionnaire / textbook.", "questionnaire"),
              ("The spread of data is measured by the standard deviation / mean.", "standard deviation"),
              ("Sources used are listed in the bibliography / title.", "bibliography")],
        blanks=[("🧭", "The first step of a project is identifying a %s.", "problem"),
                ("📋", "A postal questionnaire must carry a covering %s explaining its purpose.", "letter"),
                ("🛠️", "The relationship between two variables is analysed using %s.", "correlation"),
                ("📊", "After collection, data are organised and presented with tables and %s.", "diagrams")],
        ask=[("List the steps of a statistical project in order.", "Problem → target group → <b>collect data → present → analyse → conclude</b> → bibliography."),
             ("What tool measures the typical value, and what measures the spread?", "The <b>mean</b> measures the typical value; the <b>standard deviation</b> measures the spread."),
             ("Why is a target group chosen before framing the questionnaire?", "So the questions fit the <b>people the study is about</b>.")]),
}

SUMMARY, QBANK = sheets("class11_eco_stats", DATA, "en")
