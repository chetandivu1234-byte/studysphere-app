"""Class 11 Accountancy, Part II (NCERT "Accountancy Part II", code keac2):
notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (keac201 and keac202, Reprint
2026-27): the chapter text, the worked Illustrations and the printed "Ans."
lines of the Numerical Questions. Each chapter gives a short "what this chapter
teaches" line, four key points, eight words, a remember line, and the Question
Bank items (pick / blanks / ask). The rupee sign is the unicode character and
every literal percent sign is the HTML entity &#37; so the sheet builder's
%s-substitution in blanks is never disturbed.
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Financial Statements - I
        teach="This chapter takes the next step after the trial balance: preparing the financial statements of "
              "a sole proprietor. The student learns to tell capital items from revenue items, to build the "
              "Trading and Profit and Loss Account (gross profit, then net profit, and operating profit or "
              "EBIT), and to draw up the Balance Sheet, grouping and marshalling the assets and liabilities.",
        points=[("📊", "Financial statements are the Trading and Profit and Loss Account and the Balance Sheet."),
                ("🧾", "Gross Profit = Sales − (Purchases + Direct Expenses); Net Profit = Gross Profit + other incomes − indirect expenses."),
                ("⚖️", "Revenue items go to the Trading/P&L Account; capital items go to the Balance Sheet."),
                ("🏦", "The Balance Sheet shows the financial position; its two sides always total the same.")],
        words=[("📊", "financial statements"), ("🧾", "trading account"), ("💹", "gross profit"), ("💰", "net profit"),
               ("⚙️", "operating profit"), ("🏦", "balance sheet"), ("🧱", "capital expenditure"), ("🔁", "marshalling")],
        remember="Gross Profit = Sales − (Purchases + Direct Expenses); Net Profit = Gross Profit + other incomes − indirect expenses.",
        pick=[("Wages is a direct / an indirect expense.", "a direct"),
              ("Buying furniture is capital / revenue expenditure.", "capital"),
              ("Gross profit is found in the trading account / balance sheet.", "trading account"),
              ("Capital in the balance sheet adds net profit and deducts drawings / sales.", "drawings")],
        blanks=[("💹", "In Illustration 1, opening 37,500, purchases 1,05,000, wages 30,000 and sales 2,70,000 give a gross profit of %s.", R + "97,500"),
                ("🧮", "Cost of Goods Sold = Opening Stock + Purchases + Direct Expenses − %s.", "Closing Stock"),
                ("💰", "In Numerical Q1, the gross profit of Simmi and Vimmi works out to %s.", R + "11,70,000"),
                ("⚙️", "For Ankit, net profit 19,000 plus interest 500 gives an operating profit of %s.", R + "19,500")],
        ask=[("How is operating profit calculated?", "<b>Operating Profit = Net Profit + Non-operating Expenses − Non-operating Incomes</b>."),
             ("In Numerical Q4, operating profit is 17,00,000 with income 1,50,000 and expenses 3,75,000. Net profit?", "<b>" + R + "14,75,000</b>."),
             ("What is marshalling of a balance sheet?", "Arranging the assets and liabilities in a set order — by <b>liquidity</b> or by <b>permanence</b>.")]),
    2: dict(  # Financial Statements - II
        teach="This chapter prepares final accounts when adjustments are needed, because profit is measured on "
              "the accrual basis. The student learns to treat closing stock, outstanding and prepaid expenses, "
              "accrued income and income received in advance, depreciation, bad debts, the provisions for "
              "doubtful debts and for discount on debtors, the manager's commission and interest on capital.",
        points=[("📅", "On the accrual basis, income is counted when earned and expense when incurred, not when cash moves."),
                ("🔗", "Every adjustment appears twice — once in the Trading/P&L Account and once in the Balance Sheet."),
                ("📉", "On debtors, deduct further bad debts, then the provision for doubtful debts, then the provision for discount."),
                ("🧑‍💼", "Manager's commission can be a rate of the profit before, or after, charging the commission.")],
        words=[("📅", "accrual basis"), ("⏳", "outstanding expense"), ("💳", "prepaid expense"), ("📥", "accrued income"),
               ("📤", "income in advance"), ("📉", "depreciation"), ("❌", "bad debts"), ("🛡️", "provision for doubtful debts")],
        remember="Commission before charging = profit × r/100; commission after charging = profit × r/(100 + r).",
        pick=[("An unpaid expense of the year is outstanding / prepaid.", "outstanding"),
              ("Income received for next year is a liability / an asset.", "a liability"),
              ("Depreciation is debited to the profit and loss account / credited to capital.", "debited to the profit and loss account"),
              ("Interest on capital is added to / deducted from capital in the balance sheet.", "added to")],
        blanks=[("📉", "Depreciation on Ankit's furniture of 15,000 at 10&#37; per year is %s.", R + "1,500"),
                ("🛡️", "A 5&#37; provision for doubtful debts on Ankit's debtors of 13,000 is %s.", R + "650"),
                ("🧑‍💼", "A 10&#37; manager's commission on a profit of 20,623 before charging it is %s.", R + "2,062"),
                ("💰", "In Numerical Q2, the net profit of Green Club Ltd is %s.", R + "52,565")],
        ask=[("Why are adjusting entries needed?", "Because profit is found on the <b>accrual basis</b>, so earned incomes and incurred expenses must be brought into the accounts."),
             ("A manager gets 10&#37; of a 20,623 profit after charging the commission. How much?", "<b>" + R + "1,875</b> (20,623 × 10/110)."),
             ("In what order are amounts taken off debtors in the balance sheet?", "Further bad debts first, then <b>provision for doubtful debts</b>, then provision for discount.")]),
}

SUMMARY, QBANK = sheets("class11_acc2", DATA, "en")
