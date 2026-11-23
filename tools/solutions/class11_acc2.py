"""Class 11 Accountancy, Part II (NCERT "Accountancy Part II", code keac2):
worked solution cards.

Every figure here was taken from the official NCERT chapter PDFs (keac201 and
keac202, Reprint 2026-27) - the worked Illustrations inside each chapter and the
"Ans." lines printed with every Numerical Question at the end of the chapter.
The book has two chapters (Financial Statements - I and II); the Front Matter is
not given a card. Numerical answers (gross profit, net profit, balance-sheet
totals, etc.) are reproduced from the book's own solutions. Short-answer theory
and "do it yourself" items are marked as own-answer work. The rupee sign is the
HTML entity &#8377; and every literal percent sign is the entity &#37; so the
card DSL's string formatting is never disturbed.
"""
from solution_kit import *  # noqa: F401,F403

R = "&#8377;"      # rupee sign
PC = "&#37;"       # percent sign


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Stakeholders, capital and revenue", "277 to 282",
        answers((("A person associated with the business, inside or outside, is a", key("stakeholder") + " (user)"),
                 ("The two financial statements a firm prepares", key("Trading &amp; Profit and Loss Account and Balance Sheet")),
                 ("Benefit lasts one year only, incurred day-to-day", key("revenue expenditure") + " (rent, salaries)"),
                 ("Benefit lasts more than one year, e.g. buying furniture", key("capital expenditure")),
                 ("A receipt that creates an obligation to repay (loan, fresh capital)", key("capital receipt")),
                 ("Sales and interest earned are examples of", key("revenue receipts")))),
        tip("Why the split matters:", "revenue items go into the Trading and Profit &amp; Loss Account, capital items into the Balance Sheet; mis-classing one wrongly states the profit and the assets.")))
    s.append(card(2, "Trading account and gross profit", "283 to 296",
        answers((("Gross Profit equals", key("Sales &minus; (Purchases + Direct Expenses)")),
                 ("Cost of Goods Sold =", key("Opening Stock + Purchases + Direct Expenses &minus; Closing Stock")),
                 ("Illustration 1: opening 37,500, purchases 1,05,000, wages 30,000, sales 2,70,000", key("Gross Profit " + R + "97,500")),
                 ("Illustration 2 (Prime Products): gross profit", key(R + "72,000")),
                 ("Illustration 3 (Anjali): gross profit", key(R + "2,83,500")),
                 ("Illustration 5: COGS from the given figures", key(R + "16,00,000") + "; gross profit " + key(R + "4,00,000")))),
        tip("Direct expenses:", "wages, carriage/freight inwards, factory rent, coal/gas/water and dock charges sit in the Trading Account; they are the costs of getting goods ready to sell.")))
    s.append(card(3, "Profit &amp; loss account, net and operating profit", "290 to 299",
        answers((("Net Profit =", key("Gross Profit + Other Incomes &minus; Indirect Expenses")),
                 ("Illustration 4: gross profit 60,000 and the listed items give net profit", key(R + "18,000")),
                 ("Illustration 6 (H. Balaram): gross profit 14,000, net profit", key(R + "4,200")),
                 ("Operating Profit =", key("Net Profit + Non-operating Expenses &minus; Non-operating Incomes")),
                 ("Illustration 7: gross profit 39,800, operating profit 31,200, net profit", key(R + "33,900")),
                 ("Ankit (with closing stock 15,000): gross profit 57,000, net profit", key(R + "19,500")))),
        tip("Operating profit (EBIT):", "it leaves out purely financial items (interest) and abnormal ones (loss by fire); for Ankit it is net profit 19,000 + interest 500 = " + R + "19,500.")))
    s.append(card(4, "Balance sheet, marshalling, opening entry", "299 to 308",
        answers((("The balance sheet shows the", key("financial position") + " &mdash; assets, liabilities and capital on a date"),
                 ("Capital in the balance sheet =", key("opening capital + net profit &minus; drawings")),
                 ("Arranging items by liquidity or by permanence is called", key("marshalling")),
                 ("Illustration 8: net profit 2,55,400, balance-sheet total", key(R + "4,14,400")),
                 ("Illustration 9: gross profit 98,690, net profit 76,860, balance-sheet total", key(R + "3,17,860")),
                 ("The next year's books begin with an", key("opening entry") + " (assets Dr., capital &amp; liabilities Cr.)"))),
        tip("Totals must agree:", "in a balance sheet the two sides are always equal &mdash; it is a statement of the accounting equation, Assets = Capital + Liabilities.")))
    s.append(card(5, "Numerical Questions 1&ndash;5 (official answers)", "310 to 311",
        answers((("Q1 (Simmi &amp; Vimmi): gross profit", key(R + "11,70,000")),
                 ("Q2 (Ahuja &amp; Nanda): goods available 11,65,000, COGS 11,35,000, gross profit", key(R + "4,15,000")),
                 ("Q3 (Rajiv &amp; Sons): gross profit 4,60,000, operating profit", key(R + "3,50,000")),
                 ("Q4 (Arora &amp; Sachdeva): operating 17,00,000, +1,50,000 income, &minus;3,75,000 exp, net profit", key(R + "14,75,000")),
                 ("Q5 (Bhola &amp; Sons): closing stock 3,00,000 is shown by a journal entry crediting", key("Trading A/c, and as a current asset")))),
        tip("Q1 worked:", "COGS = 15,00,000 + 15,00,000 + 80,000 &minus; 2,50,000 = 28,30,000; gross profit = 40,00,000 &minus; 28,30,000 = " + R + "11,70,000.")))
    s.append(card(6, "Numerical Questions 6&ndash;10 (official answers)", "312 to 315",
        answers((("Q6: gross profit 15,950, net profit 14,000, balance-sheet total", key(R + "75,500")),
                 ("Q7 (M/s Ram): gross profit 12,000, net profit 500, balance-sheet total", key(R + "43,400")),
                 ("Q8 (Manju Chawla): gross profit 18,400, net profit 18,700, balance-sheet total", key(R + "64,700")),
                 ("Q9 (Deepak): gross profit 1,83,000, net profit 85,000, balance-sheet total", key(R + "3,52,600")),
                 ("Q10: gross profit 1,22,200, net profit 92,850, balance-sheet total", key(R + "5,13,200")))),
        tip("Reading the answer line:", "each book answer gives three checks &mdash; gross profit, net profit and the balance-sheet total; if your final total matches, both sides balanced.")))
    s.append(card(7, "Numerical Questions 11&ndash;15 (official answers)", "315 to 317",
        answers((("Q11 (A. Lal): gross profit 40,600, net profit 27,200, balance-sheet total", key(R + "1,03,200")),
                 ("Q12 (Royal Traders): gross loss 13,500, net loss 20,000, balance-sheet total", key(R + "1,85,000")),
                 ("Q13 (Neema Traders): gross profit 17,850, net profit 10,590, balance-sheet total", key(R + "2,69,830")),
                 ("Q14 (Nilu Sarees): gross profit 1,56,500, net profit 1,10,300, balance-sheet total", key(R + "2,14,000")),
                 ("Q15 (Sports Equipments): gross loss 1,500, net loss 41,500, balance-sheet total", key(R + "3,62,500")))),
        tip("A loss, not a profit:", "in Q12 and Q15 purchases plus direct expenses exceed sales, so the Trading Account shows a gross loss which is carried to the debit of the Profit &amp; Loss Account.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "Why adjust, closing stock, outstanding &amp; prepaid", "318 to 324",
        answers((("Adjustments are needed because profit is found on the", key("accrual basis") + " (earned/incurred, not received/paid)"),
                 ("Closing stock is credited to the Trading A/c and shown as a", key("current asset")),
                 ("An unpaid expense of the year is an", key("outstanding expense") + " &mdash; added to the expense, shown as a liability"),
                 ("Ankit's wages 8,000 + 500 outstanding makes the expense", key(R + "8,500") + ", net profit falls to " + R + "19,000"),
                 ("An expense paid for next year is a", key("prepaid expense") + " &mdash; deducted from the expense, shown as an asset"),
                 ("Ankit's salary 25,000 &minus; 5,000 prepaid gives expense 20,000 and net profit", key(R + "24,000")))),
        tip("Every adjustment, two places:", "to complete the double entry each adjustment appears twice &mdash; once in the Trading/P&amp;L Account and once in the Balance Sheet.")))
    s.append(card(2, "Accrued income, income in advance, depreciation", "325 to 329",
        answers((("Income earned but not yet received is", key("accrued income") + " &mdash; added to income, shown as an asset"),
                 ("Ankit's commission 5,000 + 1,500 accrued raises net profit to", key(R + "25,500")),
                 ("Income received for next year is", key("income received in advance") + " &mdash; a liability"),
                 ("Ankit sublets at 1,000/month, 3 months taken in advance = liability of", key(R + "3,000")),
                 ("Depreciation on furniture 15,000 @ 10" + PC + " is", key(R + "1,500") + ", debited to P&amp;L"),
                 ("In the balance sheet the asset is shown at", key("cost minus depreciation") + " (furniture " + R + "13,500)"))),
        tip("Accrued vs advance:", "accrued income is still owed to us (an asset); income in advance is owed by us to next year (a liability) &mdash; opposite sides of the balance sheet.")))
    s.append(card(3, "Bad debts and the two provisions", "329 to 335",
        answers((("Further (new) bad debts are", key("deducted from debtors") + " and added to bad debts in the P&amp;L"),
                 ("Ankit's debtors 15,500 &minus; 2,500 further bad debts =", key(R + "13,000")),
                 ("Provision for doubtful debts on Ankit's debtors @ 5" + PC + " of 13,000 =", key(R + "650")),
                 ("P&amp;L charge = bad debts + further bad debts + new provision &minus;", key("old provision")),
                 ("Worked example: debtors 32,000, bad debts 2,000, further 1,000, old provision 3,500, 5" + PC + " new", key("P&amp;L charge " + R + "1,050; debtors shown at " + R + "29,450")),
                 ("Provision for discount on debtors is made only on", key("good debtors") + " (after doubtful debts)"))),
        tip("The order on debtors:", "take off further bad debts first, then the provision for doubtful debts, then the provision for discount &mdash; each works on the figure left after the one before.")))
    s.append(card(4, "Manager's commission, interest on capital", "335 to 339",
        answers((("Commission 'before charging' at rate r is", key("Net Profit (before) &times; r/100")),
                 ("Commission 'after charging' at rate r is", key("Net Profit (before) &times; r/(100 + r)")),
                 ("Ankit, profit 20,623 before commission @ 10" + PC + " before charging", key(R + "2,062") + ", net profit " + R + "18,561"),
                 ("Same @ 10" + PC + " after charging = 20,623 &times; 10/110", key(R + "1,875") + ", net profit " + R + "18,748"),
                 ("Interest on capital is an expense debited to P&amp;L and", key("added to capital") + " in the balance sheet"),
                 ("Test Your Understanding answers (Q1 to Q5)", key("(c), (d), (b), (a), (d)")))),
        tip("Interest-on-capital check (Q4):", "50,000 @ 10" + PC + " for a year = 5,000, plus 10,000 for 3 months = 250, so the P&amp;L shows " + R + "5,250.")))
    s.append(card(5, "Illustrations 1&ndash;5 (official figures)", "341 to 352",
        answers((("Illustration 1: gross profit 86,610, net profit 61,176, balance-sheet total", key(R + "2,39,596")),
                 ("Illustration 2 (Yogita): gross profit 43,715, net profit 25,586, balance-sheet total", key(R + "90,141")),
                 ("Illustration 3 (R. Lal): gross profit 53,190, net profit 16,060, balance-sheet total", key(R + "1,22,950")),
                 ("Illustration 4 (Mohit Traders): gross profit 1,74,000, net profit 1,23,700, balance-sheet total", key(R + "3,57,700")),
                 ("Illustration 5 (Randhir): gross profit 59,900, net profit 10,217, balance-sheet total", key(R + "5,24,797")))),
        tip("Interest due on a loan:", "in Illus 1 the 6" + PC + " on the 15,000 loan = 900 is an outstanding expense &mdash; added to the loan on the liabilities side as well as charged to the P&amp;L.")))
    s.append(card(6, "Illustrations 6&ndash;10 (official figures)", "352 to 362",
        answers((("Illustration 6 (Keshav Bros): gross profit 57,350, net profit 34,275, balance-sheet total", key(R + "5,80,275")),
                 ("Illustration 7 (Fair Brothers): gross profit 54,200, net profit 14,280, balance-sheet total", key(R + "1,93,890")),
                 ("Illustration 8 (Hariharan Bros): gross profit 1,01,400, net profit 63,750, balance-sheet total", key(R + "2,03,050")),
                 ("Illustration 9 (Kolkata Ltd): gross profit 19,200, net profit 5,058, balance-sheet total", key(R + "37,390")),
                 ("Illustration 10 (Roni's Plastic): gross profit 68,384, net profit 20,194, balance-sheet total", key(R + "1,16,084")))),
        tip("Wages for erecting a machine:", "in Illus 7 the 4,000 wages spent fixing new machinery is capital, not revenue &mdash; it is removed from wages and added to the machinery's cost before depreciation.")))
    s.append(card(7, "Numerical Questions 1&ndash;8 (official answers)", "369 to 375",
        answers((("Q1 (Rahul Sons): gross loss 17,000, net loss 43,189, balance-sheet total", key(R + "2,83,611")),
                 ("Q2 (Green Club Ltd): gross profit 79,000, net profit 52,565, balance-sheet total", key(R + "1,57,565")),
                 ("Q3 (Runway Shine Ltd): gross profit 78,000, net profit 66,010, balance-sheet total", key(R + "2,97,350")),
                 ("Q4: gross profit 1,09,000, net loss 4,600, balance-sheet total", key(R + "2,98,900")),
                 ("Q5 (Indian Sports House): net profit 68,909, manager's commission 6,891, balance-sheet total", key(R + "3,43,200")),
                 ("Q6 (Shine Ltd): gross loss 17,050, net loss 27,482, balance-sheet total", key(R + "3,18,894")),
                 ("Q7 (Keshav Electronics): net profit 25,381, commission 1,269, balance-sheet total", key(R + "4,15,350")),
                 ("Q8 (Raga Ltd): net profit 12,664, commission 633, balance-sheet total", key(R + "2,23,377")))),
        tip("Private purchases:", "in Q4 the " + R + "5,000 of private purchases wrongly put in the Purchases Account is drawings &mdash; take it out of purchases and deduct it from capital.")))
    s.append(card(8, "Numerical Questions 9&ndash;15 (official answers)", "377 to 382",
        answers((("Q9 (Jyoti Exports): gross profit 23,250, net profit 15,895, balance-sheet total", key(R + "76,945")),
                 ("Q10 (Green House): gross profit 83,750, net profit 52,750, balance-sheet total", key(R + "3,27,700")),
                 ("Q11 (Manju Chawla): gross profit 21,900, net profit 25,185, balance-sheet total", key(R + "71,185")),
                 ("Q12 (Panchsheel Garments): gross profit 39,200, net profit 22,780, balance-sheet total", key(R + "1,03,280")),
                 ("Q13 (Control Device India): gross profit 29,760, net loss 8,973, balance-sheet total", key(R + "1,28,000")),
                 ("Q14 (Kapil Traders): amount debited to the Profit and Loss Account", key(R + "1,820")),
                 ("Q15: provision falls, so the amount credited to the Profit and Loss Account", key(R + "115")))),
        tip("Net profit above gross profit (Q11):", "Manju Chawla's net profit 25,185 beats her gross profit 21,900 because of large other incomes &mdash; misc. income, rent and interest on investment added in the P&amp;L.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - Financial Statements - I.pdf",
         title="Financial Statements - I",
         unit="Accountancy Part II &middot; Financial Statements - I", build=ch1),
    dict(number=2, file="02 - Financial Statements - II.pdf",
         title="Financial Statements - II",
         unit="Accountancy Part II &middot; Financial Statements - II", build=ch2),
]

SOLUTIONS = CHAPTERS
