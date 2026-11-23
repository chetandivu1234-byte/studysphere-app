"""Class 11 Economics "Statistics for Economics" (NCERT, code kest1): solution cards.

Every answer here was worked out from the official NCERT chapter PDFs
(kest101-kest108, Reprint 2026-27) and cross-checked against the textbook's own
worked examples and exercise data. Graph-drawing, table-construction and
"design it yourself" items are marked as own / "look at your book" rather than
inventing a figure-only answer. Percent signs are written as the HTML entity
&#37; so the card DSL's string formatting is never disturbed.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"      # rupee sign
PC = "&#37;"       # percent sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Why Economics? The economic agents", "1 and 2",
        answers((("One who buys goods to satisfy wants is a", key("consumer")),
                 ("One who sells goods to make a profit is a", key("seller")),
                 ("One who makes goods or provides services is a", key("producer")),
                 ("One who works for another for wages/salary is an", key("employee")),
                 ("One who hires others and pays wages is an", key("employer")),
                 ("The root of every economic problem is", key("scarcity")))),
        tip("Unlimited wants, limited means:", "our wants are endless but resources are scarce and have alternative uses, so we are forced to choose &mdash; that act of choosing is the heart of economics.")))
    s.append(card(2, "The three divisions of economics", "3 and 4",
        answers((("How a consumer spends a given income on goods is the study of", key("consumption")),
                 ("How a producer chooses what and how to produce is the study of", key("production")),
                 ("How national income is shared as wages, profits and interest is", key("distribution")),
                 ("Economics studies how people employ scarce resources that have", key("alternative uses")),
                 ("Alfred Marshall called economics the study of man in the", key("ordinary business of life")))),
        tip("Why these three:", "every economy must answer what is consumed, what is produced and how the income from it is divided &mdash; consumption, production and distribution name those three questions.")))
    s.append(card(3, "Statistics in economics", "4 to 6",
        answers((("Economic facts stated in numbers are called", key("economic data")),
                 ("Explaining an economic problem by its causes is to", key("analyse") + " it"),
                 ("Measures that help solve an economic problem are called", key("policies")),
                 ("Data expressed in numbers (prices, income, output) are", key("quantitative data")),
                 ("Data describing a quality (gender, literacy, beauty) are", key("qualitative data")),
                 ("Statistics is the study of numbers relating to facts in a", key("systematic form")))),
        tip("From facts to policy:", "statistics first supplies the data, then helps analyse the causes of a problem, and finally helps judge whether a policy is working.")))
    s.append(card(4, "What statistics does (Exercise Q1)", "6 to 8",
        answers((("Statistics can ONLY deal with quantitative data", key("False") + " &mdash; it also handles qualitative data"),
                 ("Statistics solves economic problems", key("False") + " &mdash; it helps analyse them, people solve them"),
                 ("Statistics is of no use to economics without data", key("True")),
                 ("Statistics condenses mass data into a few", key("numerical measures (like the mean)")),
                 ("Precise figures (e.g. 310 died) are more convincing than", key("vague statements")))),
        tip("A tool, not a cure:", "statistics gathers, summarises and tests economic facts; the economist and the government then use those findings to form policy.")))
    s.append(card(5, "Think-and-discuss questions (Exercise Q2-Q7)", "8",
        own("Questions 2-7 ask you to list activities in a bus stand or market, give examples of government use of data, explain 'unlimited wants and limited resources', say how you choose which wants to satisfy, and comment on 'statistics is no substitute for common sense'. These need your own examples from daily life &mdash; there is no single fixed answer, so write them in your notebook.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Sources of data: primary and secondary", "9 and 10",
        answers((("Data a researcher collects first-hand are", key("primary data")),
                 ("Data already collected and processed by someone else are", key("secondary data")),
                 ("Each value of a variable is called an", key("observation")),
                 ("A quantity that varies from item to item is a", key("variable")),
                 ("Using secondary data saves", key("time and cost")),
                 ("The same data are primary to the first collector and ___ to a later user", key("secondary")))),
        tip("Who collected it decides:", "data are primary to the agency that collects and processes them first, and become secondary for everyone who uses them afterwards.")))
    s.append(card(2, "Census and sample", "15 to 17",
        answers((("A survey that covers every unit of the population is a", key("census")),
                 ("A smaller group selected to represent the population is a", key("sample")),
                 ("Most surveys in statistics are", key("sample surveys")),
                 ("A sample gives reliable information at a lower", key("cost and time")),
                 ("In random sampling every unit has an equal", key("chance of being selected")),
                 ("The complete list of all sampling units is the", key("sampling frame")))),
        tip("Why sample:", "a census is thorough but costly; a well-chosen random sample gives nearly as good a picture far more cheaply and quickly.")))
    s.append(card(3, "Sampling and non-sampling errors", "17 and 18",
        answers((("The gap between a sample estimate and the true population value is", key("sampling error")),
                 ("Sampling error can be reduced by taking a", key("larger sample")),
                 ("Incomes 500, 550, 600, 650, 700: the true mean is", key("600")),
                 ("Sample 500 and 600: its mean is 550, so sampling error is", key("50")),
                 ("Errors from bias, non-response and wrong recording are", key("non-sampling errors")),
                 ("Which is more serious and hard to reduce by a large sample?", key("non-sampling errors")))),
        tip("Two different errors:", "a bigger sample shrinks the sampling error, but non-sampling errors (bias, non-response, recording mistakes) can stay large even in a census, so they are more serious.")))
    s.append(card(4, "Exercise: True or False, and simple sums", "20 and 21",
        answers((("There are many sources of data", key("True")),
                 ("Telephone survey suits a literate population spread over a large area", key("True")),
                 ("Data collected by the investigator is called secondary data", key("False") + " &mdash; it is primary"),
                 ("There is a certain bias in non-random selection of samples", key("True")),
                 ("Non-sampling errors can be minimised by taking large samples", key("False") + " &mdash; only sampling error shrinks"),
                 ("200 farms, 50 surveyed: population and sample size", key("population 200, sample 50")))),
        tip("Read the error carefully:", "Q3(v) is a trap &mdash; a large sample reduces the SAMPLING error, but it does not fix NON-sampling errors like bias or wrong recording.")))
    s.append(card(5, "More exercise answers", "21",
        answers((("Select 3 students out of 10: number of possible samples", key("120") + " (10C3)"),
                 ("Which gives more reliable, accurate results: census or sample?", key("census") + " &mdash; it covers every unit"),
                 ("Which error is more serious: sampling or non-sampling?", key("non-sampling error")),
                 ("Census of India and the NSSO are two national agencies that", key("collect, process and tabulate data")))),
        own("Exercise Q1, Q2, Q5, Q7, Q11-Q14 ask you to frame multiple-choice or yes/no questions, design a questionnaire, give your own examples of population/sample/variable, and explain the lottery and random-number-table methods. Work these in your notebook &mdash; the answers are your own wording, not a fixed value.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Classification and raw data", "22 to 25",
        answers((("Arranging data into groups or classes by some criterion is", key("classification")),
                 ("Unorganised, unclassified data are called", key("raw data")),
                 ("Grouping data by a quality such as gender or literacy is", key("qualitative classification")),
                 ("Grouping data by a measurable value such as marks or age is", key("quantitative classification")),
                 ("Classifying by time (years, months) is", key("chronological / temporal classification")),
                 ("Classifying by place (state, district) is", key("spatial / geographical classification")))),
        tip("Order out of chaos:", "like a kabadiwallah sorting his junk, classification brings order to raw data so it can be analysed; without it the numbers are hard to use.")))
    s.append(card(2, "Variables: continuous and discrete", "27",
        answers((("A variable that can take any value, even fractions, is", key("continuous")),
                 ("A variable that jumps and takes only whole values is", key("discrete")),
                 ("Height and weight are examples of a ___ variable", key("continuous")),
                 ("'Number of students in a class' is a ___ variable", key("discrete")),
                 ("In Example 4, the class with the most data (23) is", key("50-60")),
                 ("The class with the least data (1) is", key("0-10")))),
        tip("Can it be halved?:", "if half a unit makes sense (1.5 cm of height) the variable is continuous; if 'half a student' is absurd, it is discrete.")))
    s.append(card(3, "Frequency distribution and class limits", "28 to 33",
        answers((("The number of times a value occurs is its", key("frequency")),
                 ("Class Mark = (Upper Class Limit + Lower Class Limit) /", key("2")),
                 ("Class mark of the class 50-60 is", key("55")),
                 ("A method where both class limits are included is the", key("inclusive method")),
                 ("A method where one class limit is excluded is the", key("exclusive method")),
                 ("Adjusting an inclusive class: subtract and add ___ to the limits", key("0.5")))),
        tip("The class mark represents the class:", "once data are grouped, individual values are dropped and every item is treated as the class mark, so classes are formed to keep that mid-value close to the real data.")))
    s.append(card(4, "Exercise Q1 (multiple choice)", "37",
        answers((("The class midpoint is equal to", key("the average of the upper and lower class limits")),
                 ("The frequency distribution of two variables is a", key("bivariate distribution")),
                 ("Statistical calculations in classified data are based on", key("the class midpoints")),
                 ("Range is the", key("difference between the largest and smallest observations")),
                 ("The number of classes is usually between", key("six and fifteen")))),
        tip("Range sets the classes:", "range = largest &minus; smallest value; dividing the range by the class size tells you how many equal classes you need.")))
    s.append(card(5, "Building frequency arrays (Exercise Q6, Q11)", "38",
        answers((("45 families, cell phones &mdash; frequency of 0, 1, 2, 3", key("1, 7, 15, 12")),
                 ("... frequency of 4, 5, 6, 7", key("5, 2, 2, 1")),
                 ("Letters per word in 'The quick brown fox jumps over the lazy dog'", key("3,5,5,3,5,4,3,4,3")),
                 ("Its frequency array: 3-letter, 4-letter, 5-letter words", key("4, 2, 3")))),
        own("Exercise Q5 and Q10 ask you to build a frequency distribution from Table 3.2 and from a raw list using an inclusive class interval of 7. These are construction tasks &mdash; follow the tally-marking steps in your notebook; the exact table depends on the class boundaries you choose.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Forms of presentation", "40 and 41",
        answers((("Describing data within the running text is", key("textual presentation")),
                 ("Arranging data in rows and columns is", key("tabular presentation")),
                 ("Showing data through bars, pies and graphs is", key("diagrammatic presentation")),
                 ("Textual presentation suits data that is", key("not too large")),
                 ("The clearest way to show a large mass of data for quick grasp is a", key("diagram")))),
        tip("Pick the form for the size:", "small amounts read well as text, larger sets need a table, and diagrams make the message leap out at a glance.")))
    s.append(card(2, "Parts of a table", "42 to 45",
        answers((("The number that identifies a table is the", key("table number")),
                 ("The clause at the head stating what the table shows is the", key("title")),
                 ("The heading at the top of each column is the", key("caption / column heading")),
                 ("The heading of each row is the", key("stub / row heading")),
                 ("The main part holding the actual data is the", key("body")),
                 ("Classifying data by year (temporal) and by place (spatial) are two", key("bases of classification")))),
        tip("A good table is self-explaining:", "number, title, captions, stubs, body, unit, source and note together let a reader understand the figures without the surrounding text.")))
    s.append(card(3, "A missing-figure table (Example, Table 4.2)", "42",
        answers((("542 respondents; known classes total 402, so class 60-70 has", key("140")),
                 ("Its percentage = 140/542 &times; 100 =", key("25.83" + PC)),
                 ("The 'All' row of respondents must total", key("542")),
                 ("The percentage column must total", key("100.00" + PC)))),
        tip("Fill by the totals:", "a frequency table's parts must add to the given total, so a missing class is the grand total minus the sum of the known classes.")))
    s.append(card(4, "Frequency diagrams", "49 to 53",
        answers((("Rectangles whose areas are proportional to class frequencies form a", key("histogram")),
                 ("Joining the mid-tops of a histogram gives a", key("frequency polygon")),
                 ("A diagram for cumulative frequency is an", key("ogive")),
                 ("A histogram can be drawn only for ___ classification of data", key("continuous")),
                 ("For unequal class widths the height used is the", key("frequency density")),
                 ("A time-series plotted against years is an", key("arithmetic line graph")))),
        tip("Area, not height:", "in a histogram it is the AREA of each bar that stands for the frequency, so with unequal classes you adjust the height to frequency density.")))
    s.append(card(5, "Exercise Q1-Q10 (choose / True-False)", "56 and 57",
        answers((("A bar diagram is a", key("one-dimensional diagram")),
                 ("A histogram helps find graphically the", key("mode")),
                 ("Ogives help locate graphically the", key("median")),
                 ("An arithmetic line graph helps understand the", key("long-term trend")),
                 ("Width of bars in a bar diagram need not be equal", key("False") + " &mdash; bars are of equal width"),
                 ("Median of a distribution cannot be known from the ogives", key("False") + " &mdash; it can")),),
        tip("Histogram &rarr; mode, ogive &rarr; median:", "these two graphical readings are a favourite exam point &mdash; the mode is read from the tallest histogram bar, the median from where the two ogives cross.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Arithmetic mean &mdash; the simple average", "59 to 61",
        answers((("Arithmetic mean = sum of all observations &divide;", key("number of observations")),
                 ("In symbols the mean is", key("&Sigma;X / N")),
                 ("Mean of marks 40, 50, 55, 78, 58", key("56.2")),
                 ("Mean monthly income of six families (1600...1630)", key(R + "1,547")),
                 ("Mean of 10 families' weekly income by assumed-mean method", key(R + "1,116")),
                 ("The sum of deviations of items from the mean is always", key("zero")))),
        tip("Assumed mean saves work:", "mean = A + &Sigma;d/N, where A is any assumed value and d = X &minus; A; it gives the same answer as the direct method but with smaller numbers.")))
    s.append(card(2, "Mean of grouped data", "62 and 63",
        answers((("For a discrete series the mean is", key("&Sigma;fX / &Sigma;f")),
                 ("Mean plot size (100, 200, 300 with 200, 50, 10 plots)", key("126.92 sq. metre")),
                 ("Step-deviation uses d&prime; = (X &minus; A) /", key("c, the common factor")),
                 ("Step-deviation mean formula", key("A + (&Sigma;fd&prime;/&Sigma;f) &times; c")),
                 ("For a continuous series, X in &Sigma;fX is the", key("class mark (mid-value)")))),
        tip("Three methods, one answer:", "direct, assumed-mean and step-deviation all give the same mean; the last two just make the multiplication lighter when the figures are large.")))
    s.append(card(3, "Median &mdash; the middle value", "64 to 67",
        answers((("Median divides an ordered series into", key("two equal halves")),
                 ("Position of the median =", key("(N+1)/2 th item")),
                 ("Median of 1, 3, 4, 5, 6, 7, 8, 10, 12", key("6")),
                 ("Median marks of the 20 students (even N)", key("45.5")),
                 ("Median income (discrete: 10,20,30,40 with 2,4,10,4)", key(R + "30")),
                 ("Median daily wage (continuous, Example 8)", key(R + "35.83")))),
        tip("For a continuous series:", "median = L + [(N/2 &minus; cf)/f] &times; h; locate the class holding the (N/2)th item, then read the exact middle off the formula.")))
    s.append(card(4, "Quartiles and mode", "67 to 69",
        answers((("Quartiles divide the data into", key("four equal parts")),
                 ("Q1 = size of the", key("(N+1)/4 th item")),
                 ("Lower quartile of 22,26,14,30,18,11,35,41,12,32", key("13.5 marks")),
                 ("The mode is the", key("most frequently occurring value")),
                 ("Mode of a discrete series (max frequency 20 at 30)", key("30")),
                 ("Modal worker family's monthly income (Example 11)", key(R + "27.273 thousand")))),
        tip("The modal class:", "mode = L + [D1/(D1+D2)] &times; h, where D1 and D2 are the gaps in frequency to the classes on either side of the tallest class.")))
    s.append(card(5, "Exercise answers (Q2 to Q9)", "71 to 73",
        answers((("Most suitable average for qualitative measurement", key("median") + " (Q2 i = b)"),
                 ("Average most affected by extreme items", key("arithmetic mean") + " (Q2 ii = c)"),
                 ("Algebraic sum of deviations from the A.M. is", key("0") + " (Q2 iii = b)"),
                 ("Q4: missing frequency and median (mean = 28)", key("f = 20, median = " + R + "27.41")),
                 ("Q5 mean daily income; Q6 mean daily income", key(R + "240 and " + R + "116.3")),
                 ("Q7 median land holding; Q9 mean/median/mode yield", key("241.22 acres; 63.82, 63.67, 63.29")))),
        tip("Q3 True/False:", "(i) deviations from the median sum to zero &ndash; False; (ii) an average alone can't compare series &ndash; True; (iii) the mean is a positional value &ndash; False; (iv) the upper quartile is the lowest value of the top 25&#37; &ndash; True; (v) the median is unduly affected by extremes &ndash; False.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "What correlation measures", "74 to 77",
        answers((("Correlation measures the direction and", key("intensity of relationship")),
                 ("Correlation measures covariation, not", key("causation")),
                 ("When two variables move in the same direction it is", key("positive correlation")),
                 ("When they move in opposite directions it is", key("negative correlation")),
                 ("Price of a good and its quantity demanded are usually", key("negatively correlated")),
                 ("Income and consumption are usually", key("positively correlated")))),
        tip("Correlation is not cause:", "a high correlation (ice-cream sales and drownings) can come from a hidden third factor (summer heat) &mdash; correlation never proves one thing causes the other.")))
    s.append(card(2, "The three tools, and Karl Pearson's r", "77 to 80",
        answers((("Three tools: scatter diagram, Karl Pearson's r and", key("Spearman's rank correlation")),
                 ("A scatter diagram shows the relationship", key("without any numerical value")),
                 ("Karl Pearson's coefficient r lies between", key("&minus;1 and +1")),
                 ("The unit of the correlation coefficient r is", key("non-existent &mdash; r is a pure number")),
                 ("r is unaffected by a change of", key("origin and scale")),
                 ("If r = 0 the two variables are", key("not linearly related")))),
        tip("Reading r:", "close to +1 is strong positive, close to &minus;1 is strong negative, and near 0 is a weak (or no) LINEAR relation &mdash; a non-linear link may still exist.")))
    s.append(card(3, "Worked coefficients", "81 to 83",
        answers((("r between years of schooling and yield per acre", key("0.644") + " (positive)"),
                 ("So more schooling is linked with", key("higher yield per acre")),
                 ("r between price index and money supply", key("0.98") + " (strong positive)"),
                 ("Karl Pearson's formula uses the covariance over", key("the product of the two standard deviations")))),
        tip("Covariance sets the sign:", "r = Cov(X,Y)/(&sigma;x &sigma;y); since the standard deviations are always positive, the sign of r is just the sign of the covariance.")))
    s.append(card(4, "Spearman's rank correlation", "83 to 87",
        answers((("Spearman's rank correlation was developed by", key("C. E. Spearman")),
                 ("It is used when items can be ranked but not", key("measured precisely")),
                 ("The formula is r&#8339; = 1 &minus;", key("6&Sigma;D&sup2; / (n&sup3; &minus; n)")),
                 ("D in the formula is the", key("difference between the two ranks")),
                 ("For qualities like honesty or beauty, the better measure is", key("rank correlation")),
                 ("Repeated ranks need a", key("correction factor")))),
        tip("Why ranks:", "when you can only order people (by beauty, honesty, intelligence) and not put a number on them, rank correlation measures the link between the two orderings.")))
    s.append(card(5, "Exercise answers", "88 and 89",
        answers((("Unit of r (Q1); range of r (Q2)", key("non-existent; &minus;1 to +1")),
                 ("If r positive (Q3); if r = 0 (Q4)", key("X rises when Y rises; not linearly related")),
                 ("Measure that fits ANY type of relationship (Q5)", key("the scatter diagram")),
                 ("With precise data, simple r is (Q6)", key("more accurate than rank correlation")),
                 ("Q18 r(fathers &amp; sons heights); Q19 r; Q20 r", key("0.603; 0; 1")))),
        tip("Conceptual answers:", "Q8 r cannot lie outside &minus;1 to +1; Q9 correlation does NOT imply causation; Q11 zero correlation means no LINEAR relation, not full independence; Q12 simple r measures only LINEAR relationships.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "What is an index number", "90 and 91",
        answers((("An index number measures the change in a", key("group of related variables")),
                 ("The period compared against is the", key("base period")),
                 ("The value of the base period is given the index", key("100")),
                 ("An index of 250 means the value is", key("two and a half times the base")),
                 ("An index measuring price changes is a", key("price index number")),
                 ("An index measuring the volume of output is a", key("quantity index number")))),
        tip("A yardstick of change:", "by fixing the base at 100, an index number turns 'how much has it changed?' into a single comparable percentage figure.")))
    s.append(card(2, "The aggregative method", "92 and 93",
        answers((("Simple aggregative price index =", key("(&Sigma;P1 / &Sigma;P0) &times; 100")),
                 ("Example 1 simple aggregative index", key("138.5") + " (price up 38.5" + PC + ")"),
                 ("A weighted index using BASE-period quantities is", key("Laspeyres' price index")),
                 ("A weighted index using CURRENT-period quantities is", key("Paasche's price index")),
                 ("Laspeyres' index in Example 2", key("135.3")),
                 ("Paasche's index in Example 2", key("132.1")))),
        tip("Why weights:", "a simple aggregative index treats every good as equally important; weighting by quantities gives food, which fills more of the basket, its proper pull on the index.")))
    s.append(card(3, "The averaging-relatives method", "94 and 95",
        answers((("A price relative is (P1/P0) &times;", key("100")),
                 ("Simple price-relative index = (1/n) &times;", key("&Sigma;(P1/P0) &times; 100")),
                 ("Example: the simple price-relative index", key("149") + " (prices up 49" + PC + ")"),
                 ("A weighted price-relative index is the", key("weighted mean of the price relatives")),
                 ("The weighted price-relative index in Example 3", key("156") + " (up 56" + PC + ")"),
                 ("CPI in Example 4", key("97.86") + " (cost of living down 2.14" + PC + ")"))),
        tip("Weight = share of spending:", "in the relatives method the weights are the shares of total expenditure, so the item you spend most on moves the index most.")))
    s.append(card(4, "Important index numbers", "95 to 99",
        answers((("The cost-of-living index is the", key("Consumer Price Index (CPI)")),
                 ("CPI for industrial workers (2001=100) was 277 in Dec 2014 &mdash; it needs", key(R + "277 for the 2001 " + R + "100 basket")),
                 ("WPI uses prices at the", key("wholesale level")),
                 ("The 'All Commodities' inflation rate is called", key("headline inflation")),
                 ("The IIP measures changes in the", key("physical volume of production")),
                 ("Sensex is the BSE Sensitive Index with base", key("1978-79, of 30 stocks")))),
        tip("Which index for what:", "CPI tracks retail prices a household pays, WPI tracks wholesale prices, the IIP tracks output, and the Sensex tracks the stock market.")))
    s.append(card(5, "Exercise answers", "101 to 103",
        answers((("Index that reflects relative importance (Q1)", key("the weighted index")),
                 ("In most weighted indices the weight pertains to (Q2)", key("the base year")),
                 ("A consumer price index measures (Q4); highest weight item (Q5)", key("retail prices; food")),
                 ("Inflation is generally measured by (Q6)", key("the wholesale price index")),
                 ("Q14 cost-of-living index (1980 base)", key("&asymp; 184.6")),
                 ("Q17 raise needed (salary " + R + "4000, CPI 400); Q18 food weight", key(R + "10,000 raise; 66.67" + PC)))),
        tip("Q19 and the GST sum:", "the 2004-vs-1995 cost-of-living index works out to about 134.5; Q3 says a price change in a low-weight item has only a SMALL impact on the index.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Steps in making a statistical project", "105 and 106",
        answers((("Step one is identifying a", key("problem or area of study")),
                 ("The group you focus the study on is the", key("target group")),
                 ("Data you collect first-hand is", key("primary data")),
                 ("Data already available from other sources is", key("secondary data")),
                 ("After collecting, you organise and present data with", key("tables and diagrams")),
                 ("The final step is drawing", key("meaningful conclusions")))),
        tip("A project is the whole cycle:", "problem &rarr; target group &rarr; collect data &rarr; organise and present &rarr; analyse &rarr; conclude, then list your sources in the bibliography.")))
    s.append(card(2, "Collecting and organising the data", "106 and 107",
        answers((("Primary data can be collected with a", key("questionnaire or interview schedule")),
                 ("A postal questionnaire must carry a", key("covering letter explaining the purpose")),
                 ("Secondary data are used when there is a paucity of", key("time, money and manpower")),
                 ("The chapters that teach organising and presenting data are", key("Chapters 3 and 4")),
                 ("Data are presented through tables and", key("bar and pie diagrams")))),
        tip("Fit the method to the aim:", "the survey's objective decides whether you need primary data, secondary data, or both, and whether to use a census or a sample.")))
    s.append(card(3, "Analysing with statistical tools", "107",
        answers((("A typical value of the data comes from", key("measures of central tendency (e.g. mean)")),
                 ("The spread or variability comes from", key("measures of dispersion (e.g. standard deviation)")),
                 ("The link between two variables comes from", key("correlation")),
                 ("Central tendency and correlation were taught in", key("Chapters 5 and 6")),
                 ("The conclusion may suggest", key("future prospects and policy")))),
        tip("The toolkit together:", "mean gives the average, standard deviation the variability, and correlation the relationship &mdash; a project uses all three to interpret its data.")))
    s.append(card(4, "The sample toothpaste project", "108 to 112",
        answers((("X, a young entrepreneur, wants to set up a factory to make", key("toothpaste")),
                 ("The data are collected using a", key("questionnaire")),
                 ("The most preferred brands were", key("Pepsodent, Colgate and Close-up")),
                 ("Most families were selected on the basis of", key("standardised marking, quality, price and brand name")),
                 ("Most people preferred toothpaste that was", key("gel and antiseptic-based")),
                 ("Occupation and brand data were shown with", key("tables and a pie diagram")))),
        own("These observations come from the book's sample survey of 100 families. When you run your own survey the numbers will differ &mdash; the point is to tabulate the replies, draw the diagrams, and write the observation under each, exactly as the sample project does.")))
    s.append(card(5, "Do your own project", "107 and 108",
        own("This chapter has no exercise with fixed answers &mdash; it asks you to CARRY OUT a project. Pick one of the suggested topics (transport, a cottage industry, literacy, consumer awareness, savings habits, farming problems and so on), frame a questionnaire, collect the data, present it with tables and diagrams, analyse it with the mean, standard deviation and correlation, and write your own conclusion and bibliography.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Introduction.pdf",
         title="Introduction",
         unit="Statistics for Economics &middot; Introduction", build=ch1),
    dict(number=2, file="02 - Collection of Data.pdf",
         title="Collection of Data",
         unit="Statistics for Economics &middot; Collection of Data", build=ch2),
    dict(number=3, file="03 - Organisation of Data.pdf",
         title="Organisation of Data",
         unit="Statistics for Economics &middot; Organisation of Data", build=ch3),
    dict(number=4, file="04 - Presentation of Data.pdf",
         title="Presentation of Data",
         unit="Statistics for Economics &middot; Presentation of Data", build=ch4),
    dict(number=5, file="05 - Measures of Central Tendency.pdf",
         title="Measures of Central Tendency",
         unit="Statistics for Economics &middot; Measures of Central Tendency", build=ch5),
    dict(number=6, file="06 - Correlation.pdf",
         title="Correlation",
         unit="Statistics for Economics &middot; Correlation", build=ch6),
    dict(number=7, file="07 - Index Numbers.pdf",
         title="Index Numbers",
         unit="Statistics for Economics &middot; Index Numbers", build=ch7),
    dict(number=8, file="08 - Use of Statistical Tools.pdf",
         title="Use of Statistical Tools",
         unit="Statistics for Economics &middot; Use of Statistical Tools", build=ch8),
]

SOLUTIONS = CHAPTERS
