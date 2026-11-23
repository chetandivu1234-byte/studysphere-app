# -*- coding: utf-8 -*-
"""Class 11 Accountancy — "Financial Accounting Part I" (NCERT code keac1):
notes for the Quick Summary and Question Bank sheets.

Grounded in the official NCERT chapter PDFs (keac101-keac107, Reprint 2026-27)
that were downloaded and read. Each chapter gives a short "what this chapter
teaches" line, four key points, eight words to know, a remember line, and the
Question Bank items (pick / blanks / ask). Percent is written out as the word
"per cent" so the sheet builder's %s-substitution in blanks is never disturbed.
"""
from sheet_extra import sheets

R = "₹"  # rupee sign

DATA = {
    1: dict(  # Introduction to Accounting
        teach="This chapter introduces accounting as an information system. The student learns the "
              "process of identifying, measuring, recording and communicating financial information, who "
              "the internal and external users are, the qualitative characteristics that make information "
              "decision-useful, the objectives and roles of accounting, and the basic terms of the subject.",
        points=[("📒", "Accounting identifies, measures, records and communicates an organisation's financial information."),
                ("👥", "Users are internal (owners, management) and external (investors, lenders, tax and regulatory bodies)."),
                ("✅", "Useful information is reliable, relevant, understandable and comparable."),
                ("🎯", "Its objectives: keep records, find profit or loss, show financial position, and inform users.")],
        words=[("📒", "accounting"), ("💱", "transaction"), ("🏷️", "assets"), ("📮", "liabilities"),
               ("💰", "capital"), ("🧾", "voucher"), ("🙋", "debtors"), ("🏭", "creditors")],
        remember="Accounting = identify, measure, record and communicate financial information to users.",
        pick=[("An amount owed BY the firm to outsiders is a liability / an asset.", "a liability"),
              ("Credit customers who owe the firm are debtors / creditors.", "debtors"),
              ("Money the owner withdraws for personal use is drawings / capital.", "drawings"),
              ("The end product of financial accounting is the financial statements / the journal.", "the financial statements")],
        blanks=[("💰", "The owner's investment in the business is called %s.", "capital"),
                ("📉", "If revenue is ₹6,00,000 and expenses ₹5,40,000, the profit is ₹%s.", "60,000"),
                ("🧾", "The documentary evidence of a transaction is a %s.", "voucher"),
                ("🏷️", "Economic resources the business owns are its %s.", "assets")],
        ask=[("Define accounting.", "The process of <b>identifying, measuring, recording and communicating</b> financial information to interested users."),
             ("Name the four qualitative characteristics of accounting information.", "<b>Reliability, relevance, understandability and comparability</b>."),
             ("Distinguish between an expense and expenditure.", "An <b>expense</b>'s benefit is used up within the year; an <b>expenditure</b> whose benefit lasts longer is a capital expenditure (an asset).")]),
    2: dict(  # Theory Base of Accounting
        teach="This chapter sets out the theory base that keeps accounting uniform and comparable. The "
              "student learns what GAAP means, the basic accounting concepts (business entity, money "
              "measurement, going concern, cost, dual aspect, matching, conservatism and the rest), the "
              "double-entry and accrual systems, Accounting Standards issued by ICAI, and the idea of GST.",
        points=[("📏", "GAAP are the agreed rules that bring uniformity and consistency to financial statements."),
                ("🏢", "The business entity concept treats the firm as separate from its owner."),
                ("⚖️", "The dual aspect concept gives the equation Assets = Liabilities + Capital."),
                ("🛡️", "Conservatism: do not anticipate profits, but provide for all possible losses.")],
        words=[("📏", "GAAP"), ("🏢", "business entity"), ("♾️", "going concern"), ("💲", "cost concept"),
               ("⚖️", "dual aspect"), ("🤝", "matching"), ("🛡️", "conservatism"), ("📐", "accrual basis")],
        remember="Dual aspect: every transaction keeps Assets = Liabilities + Capital in balance.",
        pick=[("Treating the business as separate from its owner is the business entity / money measurement concept.", "business entity"),
              ("Recording an asset at its purchase price follows the cost / realisation concept.", "cost"),
              ("Providing for all losses but no unrealised gains is conservatism / consistency.", "conservatism"),
              ("Under accrual basis, revenue is recorded when it is earned / when cash is received.", "when it is earned")],
        blanks=[("⚖️", "The accounting equation is Assets = Liabilities + %s.", "Capital"),
                ("🤝", "Matching the expenses of a period with its revenues is the %s concept.", "matching"),
                ("🏛️", "Accounting Standards in India are issued by the %s.", "ICAI"),
                ("🌐", "A supply of goods from one state to another attracts %s.", "IGST")],
        ask=[("When should revenue be recognised?", "When a <b>legal right to receive it arises</b> — when goods are sold or the service is rendered, not when cash is received."),
             ("State the dual aspect concept and its equation.", "Every transaction has a two-fold effect, giving <b>Assets = Liabilities + Capital</b>."),
             ("Why must a business be assumed a going concern?", "So the cost of a long-life asset can be <b>spread over its useful life</b> instead of charged in one year.")]),
    3: dict(  # Recording of Transactions - I
        teach="This chapter begins the recording process. The student learns about source documents and "
              "vouchers, the accounting equation A = L + C, the rules of debit and credit for the five kinds "
              "of account, how to pass journal entries (the book of original entry), and how to post them to "
              "ledger accounts (the principal book).",
        points=[("🧾", "A source document (voucher) is the written evidence of every transaction."),
                ("➕", "Assets and expenses increase on the debit side; liabilities, capital and income on the credit side."),
                ("📓", "The journal is the book of original entry; entries are later posted to the ledger."),
                ("⚖️", "In every entry, total debits must equal total credits.")],
        words=[("🧾", "voucher"), ("➗", "accounting equation"), ("⬅️", "debit"), ("➡️", "credit"),
               ("📓", "journal"), ("📚", "ledger"), ("✍️", "journalising"), ("📌", "posting")],
        remember="Debit what comes in and expenses; credit what goes out, income, liabilities and capital.",
        pick=[("An increase in an asset is debited / credited.", "debited"),
              ("An increase in a liability is credited / debited.", "credited"),
              ("The book of original entry is the journal / ledger.", "journal"),
              ("Transferring entries from journal to ledger is called posting / journalising.", "posting")],
        blanks=[("➗", "The accounting equation reads A = L + %s.", "C"),
                ("💵", "Business started with cash ₹5,00,000: debit Cash and credit %s.", "Capital"),
                ("🎁", "Goods given as charity are debited to the %s account.", "Charity"),
                ("📚", "The principal book of accounts is the %s.", "ledger")],
        ask=[("State the rules of debit and credit for an asset account.", "An <b>increase is debited</b> and a decrease is credited."),
             ("Pass the entry for 'Business started with cash ₹5,00,000'.", "<b>Cash A/c Dr. 5,00,000; To Capital A/c 5,00,000</b>."),
             ("What is posting?", "Transferring the entries from the <b>journal to the ledger</b> accounts.")]),
    4: dict(  # Recording of Transactions - II
        teach="This chapter sub-divides the journal into special purpose books. The student learns the cash "
              "book (which is both journal and ledger), contra entries, the petty cash book and the imprest "
              "system, and the subsidiary books for credit purchases, credit sales and returns, together "
              "with balancing of accounts.",
        points=[("💰", "The cash book is both a journal and a ledger; it needs no separate cash account."),
                ("🔁", "A contra entry affects both the cash and bank columns and is marked 'C'."),
                ("🪙", "The petty cash book records small payments, often under the imprest system."),
                ("📘", "Purchases, sales and returns books record only credit dealings in goods.")],
        words=[("💰", "cash book"), ("🔁", "contra entry"), ("🪙", "petty cash"), ("💳", "imprest"),
               ("📘", "purchases book"), ("📗", "sales book"), ("↩️", "return inwards"), ("↪️", "return outwards")],
        remember="The cash book serves as journal AND ledger; a contra entry moves money between cash and bank.",
        pick=[("The cash book is only a journal / both a journal and a ledger.", "both a journal and a ledger"),
              ("Cash paid into the bank is recorded as a contra / purchase entry.", "contra"),
              ("Sales return is also called return inwards / return outwards.", "return inwards"),
              ("Trade discount is / is not recorded in the books.", "is not")],
        blanks=[("🔁", "An entry affecting both cash and bank columns is a %s entry.", "contra"),
                ("🪙", "Small routine payments are recorded in the %s book.", "petty cash"),
                ("📘", "Only credit purchases of goods are entered in the %s book.", "purchases"),
                ("💳", "Under the imprest system the petty cashier starts with a fixed %s.", "float")],
        ask=[("Why is the cash book both a journal and a ledger?", "Transactions are first recorded there (journal) and it also acts as the <b>cash and bank account</b> (ledger)."),
             ("What is a contra entry?", "An entry that affects <b>both the cash and bank columns</b>, such as cash paid into the bank, marked 'C'."),
             ("Distinguish between return inwards and return outwards.", "<b>Return inwards</b> is a sales return by a customer; <b>return outwards</b> is a purchases return to a supplier.")]),
    5: dict(  # Bank Reconciliation Statement
        teach="This chapter explains the bank reconciliation statement. The student learns why the cash book "
              "balance and the passbook balance differ — through timing lags and errors — and how to prepare "
              "the statement that reconciles the two, both for a favourable balance and for a bank overdraft.",
        points=[("🔗", "A BRS reconciles the cash book balance with the passbook balance."),
                ("⏳", "Most differences are timing lags: cheques issued but not presented, or deposited but not collected."),
                ("🏦", "Bank charges and interest appear in the passbook before the cash book."),
                ("➖", "An overdraft is a negative bank balance, and it reverses the usual add/deduct signs.")],
        words=[("🔗", "reconciliation"), ("📖", "passbook"), ("💰", "cash book"), ("⏳", "time lag"),
               ("✂️", "uncleared cheque"), ("🏦", "bank charges"), ("➖", "overdraft"), ("❌", "dishonour")],
        remember="A BRS explains the gap between cash book and passbook caused by time lags and errors.",
        pick=[("A cheque issued but not yet presented is added / deducted when starting from the cash book.", "added"),
              ("A cheque deposited but not yet collected is added / deducted from the cash book balance.", "deducted"),
              ("Bank charges debited only by the bank are added / deducted from the cash book balance.", "deducted"),
              ("A negative bank balance is called an overdraft / a surplus.", "an overdraft")],
        blanks=[("⏳", "A cheque issued but not yet presented for payment causes a %s difference.", "time lag"),
                ("🏦", "Interest allowed by the bank is recorded first in the %s.", "passbook"),
                ("❌", "A customer's cheque that bounces is called a %s cheque.", "dishonoured"),
                ("➖", "A credit balance in the bank column of the cash book is an %s.", "overdraft")],
        ask=[("Why is a bank reconciliation statement prepared?", "To <b>reconcile the cash book balance with the passbook balance</b> by listing the items of difference."),
             ("Name two timing differences between the two books.", "Cheques <b>issued but not presented</b>, and cheques <b>deposited but not collected</b>."),
             ("What is a bank overdraft?", "A <b>credit (negative) balance</b> in the bank column — more has been drawn than the account held.")]),
    6: dict(  # Trial Balance and Rectification of Errors
        teach="This chapter covers the trial balance and the correction of errors. The student learns what a "
              "trial balance is and why it is prepared, the four kinds of error (commission, omission, "
              "principle and compensating), which errors a trial balance cannot catch, and how to rectify "
              "errors using journal entries and a suspense account.",
        points=[("⚖️", "A trial balance lists the debit and credit balances of all ledger accounts."),
                ("🔍", "It checks arithmetical accuracy and helps locate errors and prepare final accounts."),
                ("🚫", "Errors of principle, omission and compensating errors do not upset its agreement."),
                ("🧮", "The suspense account temporarily holds the trial-balance difference until errors are found.")],
        words=[("⚖️", "trial balance"), ("➕", "debit balance"), ("➖", "credit balance"), ("🔧", "rectification"),
               ("🧮", "suspense account"), ("❓", "error of omission"), ("🔀", "error of principle"), ("⚖️", "compensating error")],
        remember="A trial balance checks arithmetic only; principle, omission and compensating errors slip through.",
        pick=[("A trial balance checks the arithmetical accuracy / honesty of the ledger.", "arithmetical accuracy"),
              ("Treating a machine purchase as an expense is an error of principle / commission.", "principle"),
              ("Two errors that cancel each other are compensating / omission errors.", "compensating"),
              ("The trial-balance difference is parked in a suspense / capital account.", "suspense")],
        blanks=[("⚖️", "A trial balance shows the debit and %s balances of all accounts.", "credit"),
                ("🔀", "Classifying a capital item as revenue is an error of %s.", "principle"),
                ("🧮", "The difference in a trial balance is placed in the %s account.", "suspense"),
                ("🔧", "A two-sided error is corrected by passing a rectifying %s entry.", "journal")],
        ask=[("State two objectives of preparing a trial balance.", "To check the <b>arithmetical accuracy</b> of the ledger and to help <b>prepare the final accounts</b>."),
             ("Give one error that a trial balance cannot detect.", "An <b>error of principle</b> (or omission, or a compensating error) keeps the totals equal."),
             ("What is a suspense account?", "A temporary account that holds the <b>trial-balance difference</b> until the errors are located and rectified.")]),
    7: dict(  # Depreciation, Provisions and Reserves
        teach="This chapter deals with depreciation, provisions and reserves. The student learns what "
              "depreciation is and why it is charged, the straight line and written down value methods, the "
              "factors fixing its amount, and the difference between a provision (a charge against profit) "
              "and a reserve (an appropriation of profit).",
        points=[("📉", "Depreciation is the fall in value of a tangible fixed asset, spread over its useful life."),
                ("📏", "The two methods are straight line (on original cost) and written down value (on reducing balance)."),
                ("🔢", "Its amount depends on original cost, salvage value and useful life."),
                ("🏦", "A provision is a charge against profit; a reserve is an appropriation of profit.")],
        words=[("📉", "depreciation"), ("⛏️", "depletion"), ("📑", "amortisation"), ("📏", "straight line"),
               ("📐", "written down value"), ("♻️", "salvage value"), ("🛡️", "provision"), ("🏦", "reserve")],
        remember="SLM depreciation = (cost − salvage value) ÷ useful life, the same amount every year.",
        pick=[("Depreciation applies to tangible fixed / current assets.", "fixed"),
              ("A fixed amount each year on original cost is the straight line / written down value method.", "straight line"),
              ("A provision is a charge against / appropriation of profit.", "charge against"),
              ("Amortisation is the term used for intangible / tangible assets.", "intangible")],
        blanks=[("📏", "Under SLM, yearly depreciation = (cost − salvage value) ÷ useful %s.", "life"),
                ("♻️", "The scrap value expected at the end of an asset's life is its %s value.", "salvage"),
                ("🛡️", "A charge against profit for a known liability of uncertain amount is a %s.", "provision"),
                ("🏦", "An appropriation of profit to strengthen the business is a %s.", "reserve")],
        ask=[("What is depreciation?", "The <b>decline in the value of a tangible fixed asset</b>, allocated as cost over its useful life."),
             ("Name the two methods of charging depreciation.", "The <b>straight line method</b> and the <b>written down value method</b>."),
             ("Distinguish between a provision and a reserve.", "A <b>provision is a charge against profit</b> for a known liability; a <b>reserve is an appropriation of profit</b>.")]),
}

SUMMARY, QBANK = sheets("class11_acc1", DATA, "en")
