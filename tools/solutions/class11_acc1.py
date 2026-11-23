"""Class 11 Accountancy — "Financial Accounting Part I" (NCERT code keac1):
worked solution cards.

Every answer here was grounded in the official NCERT chapter PDFs
(keac101-keac107, Reprint 2026-27) that were downloaded and read. The chapter
text, the solved Illustrations, the end-of-chapter Numerical Questions (with the
answer figures NCERT prints) and the "Checklist to Test Your Understanding" are
the source of truth. Numerical answers (journal figures, accounting-equation
totals, reconciled bank balances, trial-balance differences, depreciation and
asset-disposal figures) are shown worked and verified against those pages.
Open / project / "prepare in your notebook" items are marked own(...) rather
than inventing a single figure.

The rupee sign is the HTML entity &#8377; and a literal percent sign is written
as &#37; so the card DSL's string formatting is never disturbed (the shared
builder inserts each card as an argument, so &#37; renders as one '%' while a
raw '%%' would survive as two — hence the entity, matching class10_maths).
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"     # rupee sign
PC = "&#37;"      # percent sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Meaning and process of accounting", "2 to 9",
        answers((("How does the chapter define accounting?", "the process of " + key("identifying, measuring, recording and communicating") + " the financial information of an organisation to its interested users"),
                 ("What is an economic event, and its two kinds?", "a happening of consequence measurable in money; an " + key("external event") + " is between the firm and an outsider, an " + key("internal event") + " is within the firm"),
                 ("Name the four activities in the process of accounting.", key("identification, measurement, recording and communication")),
                 ("What are the three branches of accounting?", key("financial accounting") + " (records and reports past transactions), " + key("cost accounting") + " (ascertains and controls cost) and " + key("management accounting") + " (information for decisions)"),
                 ("Why is accounting called the 'language of business'?", "it communicates the financial performance and position of a firm to all its users, just as a language carries " + key("information")))),
        tip("An information system:", "accounting has moved from being mere book-keeping to an information system that collects data and communicates economic information to the people who make decisions.")))
    s.append(card(2, "Users and qualitative characteristics", "6 to 12",
        answers((("Who are the internal and external users?", key("internal") + ": owners/management, officers and managers; " + key("external") + ": investors, lenders/creditors, tax and regulatory authorities, employees, customers"),
                 ("What are the four qualitative characteristics of accounting information?", key("reliability, relevance, understandability and comparability")),
                 ("What does reliability require?", "the information must be free from error and bias, " + key("verifiable, neutral and faithful")),
                 ("What makes information relevant?", "it must be " + key("timely") + " and help in " + key("prediction and feedback") + ", influencing the user's decision"),
                 ("What is needed for comparability?", "a " + key("common period, common unit of measurement and common format") + " of reporting"))),
        tip("Decision-useful:", "to be useful for decisions, information must be reliable AND relevant, presented so the user understands it and can compare it across years and firms.")))
    s.append(card(3, "Objectives and role of accounting", "12 to 16",
        answers((("State the primary objectives of accounting.", key("maintain records") + " of transactions, " + key("calculate profit or loss") + ", " + key("show the financial position") + ", and " + key("provide information") + " to users"),
                 ("How is profit calculated, with the book's example?", "revenue minus expenses; if revenue is " + key(R + "6,00,000") + " and expenses " + key(R + "5,40,000") + ", profit is " + key(R + "60,000")),
                 ("Where is the financial position shown?", "in the " + key("Balance Sheet") + ", a statement of assets and liabilities at the period end"),
                 ("Name the different roles accounting plays.", "a " + key("language of business") + ", a " + key("historical record") + ", " + key("current economic reality") + ", an " + key("information system") + " and a " + key("service to users")))),
        tip("A means to an end:", "accounting is not an end in itself; its generated information is a means that helps the users reach a decision.")))
    s.append(card(4, "Basic terms in accounting", "16 to 21",
        answers((("Assets, Liabilities and Capital.", key("Assets") + " = economic resources the firm owns; " + key("Liabilities") + " = debts owed to outsiders; " + key("Capital") + " = amount the owner invests, a claim of the owner on the business"),
                 ("Expense vs Expenditure.", "an " + key("expense") + " is cost whose benefit is used up within the year; " + key("expenditure") + " whose benefit lasts beyond a year is a capital expenditure (an asset)"),
                 ("Profit, Gain and Loss.", key("profit") + " = revenue over expenses; " + key("gain") + " = profit from an incidental event (e.g. sale of a fixed asset); " + key("loss") + " = expenses over revenue, or money lost without benefit"),
                 ("Trade discount vs cash discount.", key("trade discount") + " is a deduction on list price at the time of sale; " + key("cash discount") + " is allowed on the amount due to encourage prompt payment"),
                 ("Debtors, Creditors and Drawings.", key("debtors") + " owe the firm for credit sales; " + key("creditors") + " are to be paid by the firm; " + key("drawings") + " is cash or goods the owner takes for personal use"))),
        tip("Goods are special:", "'goods' are what the firm trades in; the same chairs are 'goods' for a furniture dealer but a 'furniture' asset for everyone else.")))
    s.append(card(5, "Test Your Understanding (worked)", "15 and 21",
        answers((("TYU-IV MCQs 1 to 5 (not a transaction / relevant data / last step / clear presentation / common format).", key("1 (c), 2 (a), 3 (c), 4 (a), 5 (a)")),
                 ("Mr Sunrise: capital he started with, and his fixed asset.", "capital " + key(R + "5,00,000") + "; fixed asset = furniture " + key(R + "1,00,000")),
                 ("Mr Sunrise: value of goods purchased, and the creditor.", "goods " + key(R + "3,50,000") + " (" + R + "2,00,000 + " + R + "1,50,000); creditor " + key("Mr Peace, " + R + "1,50,000")),
                 ("Mr Sunrise: his debtor, his gain and his loss.", "debtor " + key("Mr Ravi, " + R + "1,00,000") + "; gain " + key(R + "5,000") + " (machine costing 40,000 sold for 45,000); loss " + key(R + "30,000") + " (fire)"),
                 ("Mr Sunrise: total of expenses and losses.", key(R + "35,000") + " (salaries " + R + "5,000 + fire loss " + R + "30,000)"))),
        tip("Reading the story:", "classify each item before computing — an owner's fresh money is capital, a one-off machine gain is a 'gain', and goods lost in a fire are a 'loss', not an expense.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "GAAP and the need for a theory base", "25 to 27",
        answers((("What are Generally Accepted Accounting Principles (GAAP)?", "the " + key("rules and guidelines") + " adopted for recording and reporting transactions, to bring " + key("uniformity and consistency") + " to financial statements"),
                 ("Why is a theory base needed?", "so information is " + key("reliable and comparable") + " — both inter-firm and inter-period comparisons become possible"),
                 ("What do 'concept' and 'convention' mean?", "a " + key("concept") + " is a fundamental assumption of accounting; a " + key("convention") + " is a custom or tradition guiding the statements"),
                 ("Which body issues Accounting Standards in India?", "the " + key("Institute of Chartered Accountants of India (ICAI)")))),
        tip("One rule, many names:", "the same idea is variously called a principle, postulate, convention or assumption; the book treats them together as 'basic accounting concepts'.")))
    s.append(card(2, "Basic concepts (part 1)", "27 to 31",
        answers((("Business entity concept.", "the business is a " + key("separate entity from its owner") + "; the owner's capital is a liability of the business to the owner"),
                 ("Money measurement concept.", "only transactions " + key("expressible in money") + " are recorded, and in monetary units, not physical units"),
                 ("Going concern concept.", "the firm will " + key("continue indefinitely") + ", so an asset's cost is spread over its useful life rather than charged at once"),
                 ("Accounting period concept.", "statements are prepared for a fixed span, " + key("normally one year")),
                 ("Cost (historical cost) concept.", "assets are recorded at " + key("purchase price") + " (cost + transport + installation), which stays unchanged though market value may vary"),
                 ("Dual aspect concept and its equation.", "every transaction has a " + key("two-fold effect") + "; it gives the equation " + key("Assets = Liabilities + Capital")))),
        tip("The foundation:", "dual aspect is the core of the double entry system — every debit has an equal and opposite credit, keeping the accounting equation balanced.")))
    s.append(card(3, "Basic concepts (part 2)", "31 to 35",
        answers((("Revenue recognition (realisation) concept.", "revenue is recorded when " + key("a legal right to receive it arises") + " (when goods are sold or service rendered), not when cash is received"),
                 ("Matching concept.", key("expenses are matched with the revenues") + " of the same period, whether or not cash was paid or received"),
                 ("Full disclosure concept.", "all " + key("material and relevant facts") + " must be fully disclosed in the statements and their notes"),
                 ("Consistency concept.", "the same accounting policies should be " + key("followed from period to period") + " so results stay comparable"),
                 ("Conservatism (prudence) concept.", key("do not anticipate profits but provide for all losses") + " — e.g. stock at cost or market value, whichever is lower"),
                 ("Materiality and objectivity.", key("materiality") + ": focus on facts that influence decisions; " + key("objectivity") + ": record on verifiable, bias-free evidence"))),
        tip("Prudence in action:", "valuing closing stock at the lower of cost or market value, and creating a provision for doubtful debts, are everyday applications of conservatism.")))
    s.append(card(4, "Systems, basis, standards and GST", "36 to 40",
        answers((("Double entry vs single entry system.", key("double entry") + " records both aspects of every transaction (complete, reliable); " + key("single entry") + " is incomplete and unsystematic"),
                 ("Cash basis vs accrual basis.", key("cash basis") + " records only on receipt/payment of cash; " + key("accrual basis") + " records revenues and costs in the period they occur"),
                 ("What are Accounting Standards, and can they override the law?", "written policy documents on recognition, measurement and disclosure issued by ICAI; they " + key("cannot override the statute")),
                 ("The three components of GST.", key("CGST") + " (to the Centre) and " + key("SGST") + " (to the State) on intra-state supply; " + key("IGST") + " on inter-state supply"),
                 ("On " + R + "10,000 at 18" + PC + " GST within a state, who gets what?", key(R + "900 CGST to the Centre and " + R + "900 SGST to the State")))),
        tip("Destination tax:", "GST is a destination-based tax on consumption, levied at every stage with credit for tax paid at earlier stages, so only value addition is taxed.")))
    s.append(card(5, "Test Your Understanding (worked)", "29 and 44",
        answers((("TYU-I MCQs 1 to 4 (financial statements during life / similar presentation / not liquidated / primary qualities).", key("1 (c), 2 (d), 3 (a), 4 (b)")),
                 ("TYU-II fill-ins 1 to 5.", key("matching, conservatism, revenue realisation, consistency, objectivity")),
                 ("Worksheet: recording all possible losses on doubtful debtors.", key("conservatism") + " concept"),
                 ("Worksheet: business separate from its owner; and 'everything a firm owns it owes to somebody'.", key("business entity") + " concept; and the " + key("dual aspect") + " concept"),
                 ("Worksheet: same depreciation method each year; and ignoring a rise in stock's market value.", key("consistency") + " concept; and the " + key("conservatism") + " (prudence) concept"))),
        tip("Match the clue to the concept:", "'do not anticipate profit' points to conservatism, 'separate from owner' to business entity, and 'same method each year' to consistency.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Source documents and the accounting equation", "46 to 52",
        answers((("What is a source document (voucher)?", "the " + key("documentary evidence") + " of a transaction — cash memo, invoice, cheque, receipt, pay-in-slip, etc."),
                 ("Name the three kinds of accounting voucher.", key("transaction voucher") + " (one debit, one credit), " + key("compound voucher") + " (debit or credit voucher) and " + key("complex / journal voucher")),
                 ("State the accounting equation and its two derivatives.", key("A = L + C") + "; also " + key("A &minus; L = C") + " and " + key("A &minus; C = L")),
                 ("Why is it also called the balance-sheet equation?", "because assets always equal the claims of " + key("owners (capital) plus outsiders (liabilities)") + " shown on the balance sheet"))),
        tip("Every transaction keeps the balance:", "each transaction changes at least two items, yet the two sides of A = L + C always stay equal.")))
    s.append(card(2, "Rules of debit and credit", "53 to 56",
        answers((("Into which five categories are all accounts divided?", key("assets, liabilities, capital, expenses/losses and revenues/gains")),
                 ("Rule for an asset account.", "increase is " + key("debited") + ", decrease is " + key("credited")),
                 ("Rule for expenses and losses.", "increase is " + key("debited") + ", decrease is credited"),
                 ("Rule for a liability account.", "increase is " + key("credited") + ", decrease is debited"),
                 ("Rule for capital and for revenue/gains.", "increase is " + key("credited") + ", decrease is debited"),
                 ("Business started with cash " + R + "5,00,000 — the entry.", key("Cash A/c Dr. 5,00,000; To Capital A/c 5,00,000")))),
        tip("Two ways to the same rule:", "assets and expenses rise on the debit side; liabilities, capital and income rise on the credit side — every entry keeps total debits equal to total credits.")))
    s.append(card(3, "Journalising (Saroj Mart illustration)", "64 to 66",
        answers((("Goods purchased from Manisha " + R + "36,000 on credit.", key("Purchases A/c Dr. 36,000; To Manisha A/c 36,000")),
                 ("Opened a bank account with SBI for " + R + "35,000.", key("Bank A/c Dr. 35,000; To Cash A/c 35,000")),
                 ("Goods sold to Priya for " + R + "16,000 on credit.", key("Priya A/c Dr. 16,000; To Sales A/c 16,000")),
                 ("Goods costing " + R + "1,500 given as charity.", key("Charity A/c Dr. 1,500; To Purchases A/c 1,500")),
                 ("Cash withdrawn for household purposes " + R + "5,000.", key("Drawings A/c Dr. 5,000; To Cash A/c 5,000")),
                 ("Commission " + R + "3,000 paid by cheque.", key("Commission A/c Dr. 3,000; To Bank A/c 3,000")))),
        tip("Debit the receiver of value:", "name the account that gains (purchases, an asset, an expense) on the debit side and the account that gives (cash, bank, a creditor, sales) on the credit side.")))
    s.append(card(4, "Accounting equation — Numerical Questions", "88 to 91",
        answers((("Q1 (Harsha): final totals.", "Assets = Cash " + R + "1,60,000 + Goods " + R + "30,000 + Debtors " + R + "12,000 + Furniture " + R + "7,000 = " + key(R + "2,09,000") + " = Creditors " + R + "7,000 + Capital " + R + "2,02,000"),
                 ("Q2 (Kunal): totals.", "Assets = Cash " + R + "2,39,000 + Furniture " + R + "35,000 + Goods " + R + "20,000 = " + key(R + "2,94,000") + " = Creditors " + R + "40,000 + Capital " + R + "2,54,000"),
                 ("Q4 (Rohit): totals.", "Assets = Cash " + R + "17,500 + Machine " + R + "40,000 + Goods " + R + "15,000 = " + key(R + "72,500") + " = Commission (advance) " + R + "2,000 + Capital " + R + "70,500"),
                 ("Q5 (Royal Traders): capital figure.", "Capital = " + key(R + "1,25,200") + " (Assets " + R + "1,26,700 &minus; Outstanding salary " + R + "2,000)"),
                 ("Q6 (Udit): total of each side.", key(R + "6,15,000") + " on both sides (Capital " + R + "5,75,000)"))),
        tip("Owner's items hit capital:", "a sale at a profit, rent received or a fresh investment raises capital; drawings, a loss by fire and depreciation lower it — outsiders' dues go to liabilities.")))
    s.append(card(5, "Ledger, posting and GST entries", "69 to 75",
        answers((("What is posting, and journal vs ledger?", key("posting") + " transfers entries from the journal to the ledger; the journal is the book of " + key("original entry") + ", the ledger the " + key("principal book")),
                 ("TYU-III MCQs 1 to 7.", key("1 (d), 2 (d), 3 (b), 4 (b), 5 (d), 6 (c), 7 (a)")),
                 ("Illustration 4: goods bought " + R + "1,00,000 within Delhi, CGST 5" + PC + " + SGST 5" + PC + ".", key("Purchases Dr. 1,00,000, Input CGST Dr. 5,000, Input SGST Dr. 5,000; To Creditors 1,10,000")),
                 ("Same illustration: goods sold for " + R + "1,35,000 locally on credit.", key("Debtors Dr. 1,48,500; To Sales 1,35,000, Output CGST 6,750, Output SGST 6,750")),
                 ("Net CGST and SGST payable after set-off.", key(R + "750 each") + " (output 6,750 &minus; input 6,000)"))),
        tip("Input vs output GST:", "GST paid on purchases is 'input' (an asset/credit available), GST charged on sales is 'output' (a liability); you pay only the difference to the government.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "The cash book", "99 to 120",
        answers((("Why is the cash book both a journal and a ledger?", "transactions are first recorded in it (journal) and it also serves as the " + key("cash and bank account") + " (ledger), so no separate cash account is opened"),
                 ("What is a contra entry?", "an entry affecting " + key("both cash and bank columns") + " (e.g. cash paid into bank), marked with the letter " + key("'C'")),
                 ("Name the kinds of cash book.", key("single column") + ", " + key("double (cash and bank) column") + " and the " + key("petty cash book")),
                 ("What is the petty cash book and the imprest system?", "a book for " + key("small routine payments") + "; under the " + key("imprest system") + " the petty cashier starts each period with a fixed float, reimbursed by what was spent"))),
        tip("One book, two jobs:", "the cash book records receipts on the debit side and payments on the credit side, and its closing balance is the cash (or bank) in hand straight away.")))
    s.append(card(2, "Special purpose (subsidiary) books", "120 to 135",
        answers((("What are special purpose books (day books)?", "subsidiary journals for frequent transactions, so the main journal is " + key("sub-divided")),
                 ("Which book records credit purchases, and credit sales?", key("purchases (journal) book") + "; and the " + key("sales (journal) book")),
                 ("Return inwards vs return outwards.", key("return inwards") + " = sales return (goods a customer returns); " + key("return outwards") + " = purchases return (goods returned to a supplier)"),
                 ("What goes in the journal proper?", "entries with " + key("no special book") + " — opening, closing, adjustment, rectification and transfer entries"),
                 ("Trade discount vs cash discount in the books.", key("trade discount") + " is simply deducted on the invoice and never recorded; " + key("cash discount") + " is recorded as it is allowed/received on payment"))),
        tip("Credit only:", "the purchases and sales books record credit dealings in goods only — cash purchases and sales go through the cash book, and asset purchases through the journal.")))
    s.append(card(3, "Cash book — Numerical Questions", "152 to 157",
        answers((("Q1: simple cash book closing balance.", "Cash in hand " + key(R + "13,200")),
                 ("Q2 and Q3: simple cash book closing balances.", key(R + "12,170") + " and " + key(R + "6,765")),
                 ("Q4: bank-column cash book closing balances.", "Cash " + key(R + "5,000") + ", Bank " + key(R + "37,000")),
                 ("Q5: double column closing balances.", "Cash " + key(R + "64,500") + ", Bank " + key(R + "70,000")),
                 ("Q6: double column closing balances.", "Cash " + key(R + "11,000") + ", Bank " + key(R + "35,500")),
                 ("Q7: double column with an overdraft.", "Cash " + key(R + "8,800") + ", Bank overdraft " + key(R + "1,900")))),
        tip("Balance each column:", "foot both sides of each column; the cash column can never be negative, but the bank column can show a credit balance — that is an overdraft.")))
    s.append(card(4, "Balancing, posting and open work", "135 to 153",
        answers((("How is a ledger account balanced?", "total both sides, write the difference as " + key("balance c/d") + " on the smaller side, then bring it down as " + key("balance b/d")),
                 ("From which side are the subsidiary books posted?", "the personal accounts are posted individually and the " + key("periodic total") + " is posted to the relevant goods account (purchases, sales, returns)"),
                 ("What is ledger folio (L.F.)?", "the column recording the " + key("page number") + " of the ledger account, filled in at the time of posting"))),
        own("Numerical Questions 8 to many ask you to write up full cash books, petty cash books and subsidiary books and post them to the ledger. Prepare these in your notebook from the dates and amounts given, foot every column, and carry the closing balance down — the solution is the completed book, not a single figure.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Why a bank reconciliation statement", "159 to 166",
        answers((("What is a bank reconciliation statement (BRS)?", "a statement that reconciles the " + key("cash book balance with the passbook balance") + " by listing the items of difference"),
                 ("What are the two broad causes of difference?", key("timing (time lag)") + " in recording a transaction, and " + key("errors") + " made by the firm or the bank"),
                 ("Give two timing differences.", key("cheques issued but not yet presented") + " for payment, and " + key("cheques deposited but not yet collected")),
                 ("What is a bank overdraft?", "a " + key("credit (negative) balance") + " in the bank column — the firm has drawn more than it has in the account"))),
        tip("Two records, one truth:", "the cash book and the passbook record the same account from opposite sides, so a time lag or an error makes them differ until a BRS ties them together.")))
    s.append(card(2, "The adjustment rules", "166 to 170",
        answers((("Starting from the cash book balance, a cheque issued but not presented is...", key("added")),
                 ("A cheque deposited but not yet collected is...", key("deducted")),
                 ("Bank charges / interest on overdraft debited only by the bank are...", key("deducted")),
                 ("Interest allowed, or an amount directly collected, by the bank is...", key("added")),
                 ("A customer's cheque dishonoured (entered only by the bank) is...", key("deducted")),
                 ("Going the other way (passbook to cash book), each rule...", key("reverses")))),
        tip("Think from one book:", "pick the balance you are given, then ask for each item 'does the OTHER book show more or less here?' and add or deduct accordingly.")))
    s.append(card(3, "Favourable balance — Numerical Questions", "174 to 177",
        answers((("Q1: balance per passbook.", key(R + "2,850")),
                 ("Q2 and Q3: balance per passbook.", key(R + "3,680") + " and " + key(R + "8,600")),
                 ("Q4: balance per passbook.", key(R + "40,275")),
                 ("Q5: balance per passbook.", key(R + "50,870")),
                 ("Q6: balance per cash book (passbook " + R + "7,000 given).", key(R + "3,300")),
                 ("Q7: balance per cash book (passbook " + R + "50,000 given).", key(R + "47,800")))),
        tip("Direction matters:", "a figure 'not yet collected' lowers the passbook relative to the cash book, so when you start from the cash book you deduct it to reach the passbook balance.")))
    s.append(card(4, "Overdraft — Numerical Questions", "177 to 179",
        answers((("Q10: overdraft as per passbook.", key(R + "9,360")),
                 ("Q11: overdraft as per passbook.", key(R + "8,830")),
                 ("Q13: overdraft as per passbook.", key(R + "9,170")),
                 ("Q14: overdraft as per cash book.", key(R + "21,350")),
                 ("Q16: overdraft as per cash book.", key(R + "23,639")),
                 ("Q18: overdraft as per cash book.", key(R + "43,170")))),
        tip("Overdraft flips the signs:", "with an overdraft (a minus balance) an un-presented cheque that normally 'adds' now reduces the overdraft; work carefully and a sign error shows up as a wrong balance.")))
    s.append(card(5, "Test Your Understanding (worked)", "162 to 170",
        answers((("TYU-I part I: cause of each difference (1 to 5).", key("time gap, error, time gap, time gap, time gap")),
                 ("TYU-II MCQs 1 to 6.", key("1 (b), 2 (c), 3 (a), 4 (a), 5 (c), 6 (b)")),
                 ("TYU-III true/false 1 to 9.", key("T, T, F, T, F, T, T, T, F")))),
        tip("Most gaps are timing:", "the great majority of reconciling items are simple time lags that vanish in a few days; only a handful are genuine errors needing correction in the books.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "The trial balance", "181 to 190",
        answers((("What is a trial balance?", "a statement showing the " + key("debit and credit balances") + " of all ledger accounts on a date"),
                 ("State its three objectives.", key("check the arithmetical accuracy") + " of the ledger, " + key("help locate errors") + ", and " + key("help prepare the final accounts")),
                 ("Name the methods of preparing it.", "the " + key("totals method") + ", the " + key("balances method") + " (most common) and the totals-cum-balances method"),
                 ("Does a tallied trial balance prove there are no errors?", key("No") + " — errors of principle, omission, compensating and wrong-account errors do not affect its agreement"))),
        tip("A check, not a proof:", "an agreed trial balance only shows the debits equal the credits; several kinds of error can hide while it still tallies.")))
    s.append(card(2, "Types of errors", "190 to 196",
        answers((("Error of commission.", "a wrong " + key("recording, totalling, casting or balancing") + " — e.g. a wrong amount or posting to the wrong side"),
                 ("Error of omission.", "a transaction " + key("not recorded") + ", wholly or partly, in the books"),
                 ("Error of principle.", "a wrong classification between " + key("capital and revenue") + " items — e.g. treating a machine purchase as an expense"),
                 ("Compensating errors.", "two or more errors that " + key("cancel each other") + " out on the debit and credit sides"),
                 ("Which of these do NOT upset the trial balance?", key("omission (complete), principle, compensating") + " and wrong-account errors — the totals still agree"))),
        tip("One-sided vs two-sided:", "an error affecting only one account unbalances the trial balance; an error affecting two accounts equally (omission, principle, wrong account) keeps it in balance.")))
    s.append(card(3, "Rectification and the suspense account", "196 to 205",
        answers((("How is a one-sided error rectified?", "by a " + key("note or a single-sided correction") + " in the affected account (or through the suspense account)"),
                 ("How is a two-sided error rectified?", "by passing a " + key("rectifying journal entry")),
                 ("What is a suspense account?", "a temporary account in which the " + key("trial-balance difference") + " is placed until the errors are found"),
                 ("When is the suspense account closed?", "when " + key("all the errors are located and rectified") + ", it is disposed off and stands at nil"))),
        tip("Correct, don't erase:", "you never rub out the wrong figure — you pass an entry that both removes the wrong effect and records the right one in the same step.")))
    s.append(card(4, "Rectification — Numerical Questions", "217 to 223",
        answers((("Q8: difference in trial balance.", key(R + "2,000 excess credit")),
                 ("Q9: difference in trial balance.", key(R + "5,800 excess debit")),
                 ("Q11: difference in trial balance.", key(R + "3,000 excess debit")),
                 ("Q12: difference in trial balance.", key(R + "14,800 excess debit")),
                 ("Q24: difference in trial balance.", key(R + "15,000 excess debit")),
                 ("Q25: difference in trial balance.", key(R + "13,850 excess credit")))),
        tip("The suspense tells the tale:", "the balance left in the suspense account after the one-sided errors are fixed is exactly the original difference in the trial balance.")))
    s.append(card(5, "Test Your Understanding (worked)", "186 to 207",
        answers((("TYU-I: the trial balance total.", key(R + "5,17,000")),
                 ("Error: a credit purchase of a pendrive for " + R + "3,500 debited to Office Equipment AND debited to Creditors.", "Office Equipment is " + key("overstated") + "; Creditors is " + key("overstated")),
                 ("Same error: is the debit column total of the trial balance right?", key("overstated") + " (a credit was shown as a debit)"),
                 ("If the debit total was " + R + "2,40,000 before correction, the correct credit total.", key(R + "2,33,000") + " (2,40,000 &minus; 2 &times; 3,500)"))),
        tip("Trace both legs:", "when a single posting goes wrong, follow its effect on each account AND on the column totals before deciding how much the trial balance is out by.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Meaning and causes of depreciation", "229 to 237",
        answers((("What is depreciation?", "the " + key("decline in the value of a tangible fixed asset") + "; in accounting, allocating its depreciable cost over its useful life"),
                 ("Depreciation, depletion and amortisation.", key("depreciation") + " = tangible assets; " + key("depletion") + " = natural/extractive resources; " + key("amortisation") + " = intangible assets"),
                 ("State the causes (factors) of depreciation.", key("wear and tear") + " from use or passage of time, " + key("expiry of legal rights") + ", and " + key("obsolescence")),
                 ("Why must depreciation be charged?", "to show a " + key("true and fair profit") + " and a correct asset value; it is a " + key("non-cash operating expense")))),
        tip("Spreading the cost:", "an asset serves several years, so its cost is spread as depreciation across those years rather than charged entirely in the year of purchase.")))
    s.append(card(2, "Methods and determinants", "237 to 245",
        answers((("Name the two main methods of charging depreciation.", key("straight line method (SLM)") + " and the " + key("written down value (WDV) method")),
                 ("How does SLM work?", "a " + key("fixed equal amount") + " each year on the " + key("original cost") + " (also called the fixed instalment method)"),
                 ("How does WDV work?", "a fixed " + key("percentage on the reducing book value") + ", so the charge falls year after year"),
                 ("What three factors fix the amount of depreciation?", key("original cost") + ", " + key("salvage (scrap) value") + " and the " + key("useful life")),
                 ("Give the SLM formula.", key("(cost &minus; salvage value) / useful life") + " per year"))),
        tip("Which method when:", "WDV suits assets whose repairs rise with age, since the falling depreciation plus rising repairs keeps the yearly burden on profit fairly even.")))
    s.append(card(3, "Provisions and reserves", "245 to 250",
        answers((("Provision vs reserve.", "a " + key("provision is a charge against profit") + " for a known liability of uncertain amount; a " + key("reserve is an appropriation of profit") + " to strengthen the business"),
                 ("Give examples of each.", "provisions: for " + key("depreciation, doubtful debts, tax") + "; reserves: " + key("general reserve, dividend equalisation, capital reserve")),
                 ("Revenue reserve vs capital reserve.", key("revenue reserve") + " is from normal trading profit (distributable); " + key("capital reserve") + " is from capital profits, not freely distributable"),
                 ("General reserve vs specific reserve.", key("general reserve") + " is for no particular purpose; a " + key("specific reserve") + " is set aside for a named purpose"),
                 ("What is a secret reserve?", "a reserve " + key("not disclosed in the balance sheet") + ", created when depreciation charged exceeds the depreciable cost"))),
        tip("Charge or appropriation:", "a provision must be made even if there is no profit (it is a cost); a reserve can be created only when there is a profit to appropriate.")))
    s.append(card(4, "Depreciation — Numerical Questions", "271 to 275",
        answers((("Q1 (Bajrang Marbles): yearly SLM depreciation, and the balances.", "dep. = (2,00,000 &minus; 20,000)/10 = " + key(R + "18,000 a year") + "; machine A/c on 1.4.2014 " + key(R + "1,28,000") + ", provision " + key(R + "72,000")),
                 ("Q2 (Ashok Ltd): machine balance on 1.1.2013.", key(R + "97,500")),
                 ("Q3 (Reliance Ltd): provision for depreciation on 31.3.15.", key(R + "18,200")),
                 ("Q7 (Lokesh Fabrics): loss on sale of machine.", key(R + "58,333")),
                 ("Q9: profit on sale of truck.", key(R + "58,237")),
                 ("Provision for doubtful debts worked items.", "new provision " + key(R + "3,840") + " (one case) and " + key(R + "1,600") + " (another)"))),
        tip("Cost includes getting it ready:", "carriage and installation are added to the asset's cost before depreciating — so Bajrang's base is " + R + "2,00,000 (1,80,000 + 10,000 + 10,000), not " + R + "1,80,000.")))
    s.append(card(5, "Test Your Understanding (worked)", "233 to 276",
        answers((("TYU-I true/false 1 to 10.", key("T, F, F, T, T, F, T, F, F, F")),
                 ("TYU-II: SLM depreciation " + R + "7,500 for 9 months, then WDV at 10" + PC + ".", "year 2 = " + key(R + "9,250") + " on " + R + "92,500; year 3 = " + key(R + "8,305") + " on " + R + "83,050"),
                 ("TYU-III part 2: depreciation relates to ___; recorded at ___ cost; it is a ___; a named profit-retention fund.", key("assets, acquisition cost, charge, dividend equalisation fund")))),
        own("Numerical Questions 4 to 15 ask you to prepare full machinery, provision-for-depreciation and asset-disposal accounts over several years. Work them in your notebook using the cost, salvage and rate given — apply SLM or WDV consistently and the printed answer figure is your check.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Introduction to Accounting.pdf",
         title="Introduction to Accounting",
         unit="Financial Accounting I &middot; Introduction to Accounting", build=ch1),
    dict(number=2, file="02 - Theory Base of Accounting.pdf",
         title="Theory Base of Accounting",
         unit="Financial Accounting I &middot; Theory Base of Accounting", build=ch2),
    dict(number=3, file="03 - Recording of Transactions - I.pdf",
         title="Recording of Transactions - I",
         unit="Financial Accounting I &middot; Recording of Transactions I", build=ch3),
    dict(number=4, file="04 - Recording of Transactions - II.pdf",
         title="Recording of Transactions - II",
         unit="Financial Accounting I &middot; Recording of Transactions II", build=ch4),
    dict(number=5, file="05 - Bank Reconciliation Statement.pdf",
         title="Bank Reconciliation Statement",
         unit="Financial Accounting I &middot; Bank Reconciliation Statement", build=ch5),
    dict(number=6, file="06 - Trial Balance and Rectification of Errors.pdf",
         title="Trial Balance and Rectification of Errors",
         unit="Financial Accounting I &middot; Trial Balance and Rectification", build=ch6),
    dict(number=7, file="07 - Depreciation, Provisions and Reserves.pdf",
         title="Depreciation, Provisions and Reserves",
         unit="Financial Accounting I &middot; Depreciation, Provisions and Reserves", build=ch7),
]

SOLUTIONS = CHAPTERS
