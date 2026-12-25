# TallyPrime: features beyond daily entry

> **Tax rules and rates change.** These notes date from December 2026. Check the current law on official sites before relying on them. Drafts only; professional review needed.

Independent practical notes: what each feature is for, how to set it up, and what goes wrong. Items marked **(H)** were checked against TallyHelp on 25-Dec-2026. Confirm the rest on screen, since menus differ by release. Most switches are in F11; if one is not visible, turn on *Show more features* and *Show all features* **(H)**. Everyday topics are in `Tally_Basics.md`.

## A1. Pick the right feature
| The client asks | Use | Section |
|---|---|---|
| Which branch, project or salesperson makes money? | Cost centres | A2 |
| Are we spending more than planned? | Budgets | A3 |
| Show profit with provisions, without changing the books | Scenario with optional or memo vouchers | A3 |
| What went into each finished product? | Bill of materials, manufacturing journal | A4 |
| Our goods are with a job worker | Job work orders, material out / in | A5 |
| Stock by location, batch, expiry or price | Godowns, batches, price levels | A6 |
| We bill in dollars | Multi-currency | A7 |
| Charge interest on late payment | Interest calculation | A8 |
| E-invoice or e-way bill | Exchange menu | A9 |
| Who changed this entry? | Users, edit log | A10 |
| Work from another place / read data in Excel | Remote access, export, XML | A11 |

## A2. Cost centres
- **Idea:** the ledger says *what* was spent; the cost centre says *for whom or where*.
- **Set up:** enable cost centres in F11, then Create Master > Cost Centre. A centre can sit under another to form a tree **(H)**.
- **Two views at once** (branch and salesperson): make a cost category for each, so one amount is split in both without double counting **(H)**.
- **Fixed sharing** such as rent 60:40: make a cost centre class with percentages and select it in the voucher **(H)**.
- **Watch for:** ledgers with cost centres turned off, old vouchers without allocation, and receipt notes, which do not take cost centres **(H)**. Total of all centres plus unallocated must equal the ledger.

## A3. Budgets and scenarios
- **Budget:** Create Master > Budgets. It can be set on ledgers, groups or cost centres, and on either net transactions or closing balance **(H)**. Use net transactions for income and expenses, closing balance for debtors, stock or loans.
- **Compare:** add budget and variance columns to a report. Read the variance with its reason: price, volume, timing or a wrong ledger.
- **Several versions:** keep the original budget and make a revised one. Do not overwrite.
- **Scenario:** record what-if entries as optional, memorandum or reversing journals, then create a scenario that includes them. The real books stay as they are. Delete or convert the entries when the question is settled.

## A4. Manufacturing
1. Create the raw materials, finished goods, by-products and scrap as stock items.
2. Give the finished item a **bill of materials** for a stated quantity: components, plus expected by-product or scrap **(H)**.
3. Make a voucher type for manufacturing, based on the stock journal, and record production there. Components are filled from the bill **(H)**; change them to the actual quantity used.
4. Add wages, power and other direct cost as additional cost so that the finished rate is realistic.
5. Review: standard against actual use, yield, scrap value, and items produced with a zero rate.

A bill of materials is a plan, not proof of use. Large gaps mean theft, wastage or a wrong bill.

## A5. Job work
| Step | Principal (sends material) | Job worker (receives material) |
|---|---|---|
| Order | Job work **out** order | Job work **in** order |
| Material leaves | Material **out** | Material **out**, when goods go back |
| Goods come | Material **in** | Material **in**, when material arrives |
| Money | Purchase of the job work service | Sales invoice for the job charge |

- Turn on job order processing in F11, then set the material voucher types for the role you play **(H)**.
- Ownership does not change. The principal's stock includes goods lying with the worker; the worker never values them as own stock.
- GST: goods move on a delivery challan. The law sets time limits for return, and a periodic statement may be due. Check the current rule and form for the client's turnover.
- Review stock with the job worker every quarter and get a signed confirmation at year end.

## A6. Godowns, batches, prices and orders
- **Godowns:** one per place where stock is counted separately. Move stock by stock journal, never by a sale and a purchase.
- **Batches:** turn on per item, with manufacturing and expiry dates if needed **(H)**. Sell the earliest expiry first and review items close to expiry monthly.
- **Price levels:** wholesale, retail, dealer and so on, with a date from which each list applies. Add a new dated list instead of editing the old one.
- **Reorder level:** set a level and minimum order quantity, then buy from the shortage report **(H)**.
- **Order flow:** order > delivery or receipt note > invoice. Link each to the one before it, or stock and pending orders will both be wrong. Close orders that will not be completed.
- **Bill not received / not raised:** goods on a receipt or delivery note without an invoice need a provision at period end.

## A7. Foreign currency
1. Create the currency and set its ISO code, which e-invoices for exports need **(H)**.
2. Enter the rate in each voucher. For customs and GST value, use the rate the law requires, which may differ from the bank's rate.
3. On settlement, the difference between the invoice rate and the payment rate is an exchange gain or loss.
4. At period end, restate open receivables, payables and foreign currency bank balances at the closing rate (AS 11 / Ind AS 21), and post the difference by journal.
5. Keep advances for goods separate: whether they are restated depends on their nature.

## A8. Interest and ageing
- Turn on interest for the party ledger and set the rate, basis (365 days or month) and the date from which it runs.
- The report only calculates. Post interest through a debit or credit note, or a journal, after the client agrees to charge it.
- Dues to micro and small suppliers carry statutory interest on delay, and late payment also affects the income-tax deduction. Compute these apart from contract interest.
- Interest received from customers for late payment is generally part of the value of supply for GST. Check before booking it without tax.

## A9. E-invoice and e-way bill
1. Check whether they apply: turnover limit, type of customer and value of goods. Limits change.
2. Register on the portal and create an API user with Tally as the GST Suvidha Provider. Someone who already uses e-way bills in Tally does not need a second API user **(H)**.
3. Enable e-invoicing in Tally, then fill HSN, quantity unit, PIN code, party GSTIN and place of supply in the masters.
4. Generate while saving the invoice, or in bulk from Exchange (Alt+Z) > Send for e-Invoicing **(H)**. An e-way bill can go with it if that option is on in F12 **(H)**.
5. When bill-to and ship-to differ, the ship-to GSTIN is needed in e-way bill transactions from 1 August 2026, and Tally asks for it from release 7.1 **(H)**.
6. **Mistake found:** the reference number can be cancelled only within 24 hours. After that, use a credit note. Do not simply delete the voucher.
7. Each day, open the e-invoice report and clear missing details, pending and rejected items. The user logs in and sends; Claude does not.

## A10. Users, vault and edit log
- **Order:** set the owner login first, then create users and roles **(H)**. Owner and data entry are the ready-made levels **(H)**; copy and restrict for others.
- **Useful limits:** no back-dated entries after a cut-off date, no change to rates, no access to profit or payroll reports **(H)**. After the audit, lock the year through the cut-off date.
- **Vault password** encrypts the whole company. There is no recovery if it is forgotten, so the client keeps it in two safe places.
- **Edit log** keeps each version of a voucher with user and time **(H)**. For audit, look at entries altered after the period closed, deletions, and changes made late at night or by the owner's login.

## A11. Remote use and moving data
- **Remote access** needs a valid licence, remote users with their own logins, and the client's computer switched on with the company open.
- **Reports in a browser or phone** are for viewing. Treat them as sensitive: limit users and remove those who leave.
- **Export:** choose Excel for working, PDF for sending, XML for another system. Set the period and level of detail before exporting.
- **Import:** use the sample Excel layout for the voucher type, map the columns once, test with five rows, then load the rest. See B12 in `Tally_Basics.md`.
- **Reading from a running Tally:** see T4 in `GST_TDS_Notes.md`.

## A12. Payroll beyond the basics
- Keep a new salary detail with an effective date for each revision, so old payslips do not change.
- Pay head types matter: earnings, deductions, employer contributions and loans land in different places in the accounts.
- Compare every month: head count, gross, PF and ESI wages, net pay against the bank transfer, and dues against the challans.
- Labour codes, PF, ESI, professional tax and TDS on salary change often. Verify limits before processing.

## A13. Shops and point of sale
- A POS voucher type suits counter sales with cash, card and gift voucher split in one bill. Each payment mode needs its own ledger.
- At day end: cash counted, card settlement and UPI must match the Tally ledgers. Book bank charges when the settlement arrives, not as a sales reduction.

## A14. Before switching any feature on
- [ ] Backup taken.
- [ ] The question it answers is clear, and someone will read the report.
- [ ] Tried in a copy of the company with five entries.
- [ ] Start date fixed, ideally the first day of a month or year.
- [ ] Users told which extra field to fill.
