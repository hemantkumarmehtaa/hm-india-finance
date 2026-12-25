# TallyPrime basics for Indian accounting work

> **Tax rules and rates change.** These notes date from December 2026. Check the current law on official sites before relying on them. Drafts only; professional review needed.

Independent practical notes, arranged by task. Menus and keys can differ by release and licence: if a key does not work, look at the button bar on the right or press Ctrl+F1 for TallyHelp (help.tallysolutions.com). The shortcut table was checked against TallyHelp on 25-Dec-2026. The rest is general working knowledge, so confirm a menu path on screen before telling a user it is certain.

## B1. Keys worth learning first
| Need | Key | Need | Key |
|---|---|---|---|
| Open any report or voucher | Alt+G | Switch to another report | Ctrl+G |
| Company menu | Alt+K | Company features | F11 |
| Change date or report period | F2 | Change company period | Alt+F2 |
| Switch open company | F3 | Open another company | Alt+F3 |
| Screen options | F12 | Find | Alt+F |
| Save the screen | Ctrl+A | Go back / exit | Esc / Ctrl+Q |
| Import / export | Alt+O / Alt+E | Print / share | Alt+P / Alt+M |
| Data (backup, split and so on) | Alt+Y | Exchange with portals | Alt+Z |

| Voucher | Key | Voucher | Key |
|---|---|---|---|
| Contra | F4 | Payment | F5 |
| Receipt | F6 | Journal | F7 |
| Sales | F8 | Purchase | F9 |
| Credit note | Alt+F6 | Debit note | Alt+F5 |
| Sales order / delivery note | Ctrl+F8 / Alt+F8 | Purchase order / receipt note | Ctrl+F9 / Alt+F9 |
| Stock journal | Alt+F7 | Physical stock | Ctrl+F7 |
| Payroll | Ctrl+F4 | All voucher types | F10 |

Inside a voucher: Ctrl+H changes the entry mode, Ctrl+F autofills statutory and payroll vouchers, **Alt+J** opens Stat Adjustment, Ctrl+T marks it post-dated, Alt+D deletes. Ctrl+A saves at once, so read the whole screen first.

## B2. Setting up a client
1. Create the company with the right state, financial year start and books start date. The books date cannot sit later than the first entry you need.
2. In F11, turn on only what the client uses: bill-wise details, GST, TDS, cost centres, inventory, payroll.
3. Companies need accounting software with an audit trail that cannot be switched off. Use the Edit Log release for them.
4. Bring in opening balances from the last signed Balance Sheet. The opening Trial Balance difference must be nil before any entry.
5. Give each user their own login. Do not share the administrator login.

## B3. Which group for which ledger
The group decides where the ledger lands in the statements, so most reporting errors start here.

| Ledger | Group |
|---|---|
| Customers / suppliers | Sundry Debtors / Sundry Creditors |
| Current account / overdraft or cash credit | Bank Accounts / Bank OD A/c |
| Output and input GST, TDS payable | Duties & Taxes |
| Term loan from a bank / loan from a relative | Secured Loans / Unsecured Loans |
| Expenses tied to buying or producing goods | Direct Expenses |
| Rent, salary, audit fee, telephone | Indirect Expenses |
| Rent or electricity deposit given | Deposits (Asset) |
| Advance to staff, prepaid expenses | Loans & Advances (Asset) |
| Outstanding salary, audit fee payable | Provisions or Current Liabilities; choose one and stay consistent |
| Proprietor or partner capital and drawings | Capital Account |

Before creating a ledger, search for an existing one with a similar name or the same GSTIN.

## B4. Which voucher for which event
| Event | Voucher | Watch for |
|---|---|---|
| Cash deposited or withdrawn, own bank to own bank | Contra | Do not book it as income or expense |
| Supplier paid | Payment | Adjust against the bill, not "on account" |
| Customer paid | Receipt | TDS deducted by the customer goes to TDS receivable |
| Goods returned by a customer / to a supplier | Credit note / debit note | Refer to the original invoice |
| Expense due but not paid, provision, depreciation, correction | Journal | Reverse provisions in the next period |
| Goods moved between godowns or used in production | Stock journal | Quantities out and in must agree |
| Shortage found on counting | Physical stock | Find the reason before adjusting the value |

**Bill-wise references:** *New* for a fresh invoice, *Against* when settling it, *Advance* for money before the invoice, *On account* only when the bill is not known. Clear "on account" balances before the ageing report is used.

## B5. GST in Tally
1. Enter the GSTIN and registration type for the company and each party. The party's state decides IGST or CGST + SGST.
2. Set HSN/SAC and rate once at the highest sensible level (company, stock group or ledger). Override only for exceptions.
3. After entry, open GSTR-1 and GSTR-3B under the GST reports and clear the **uncertain transactions** first. A return with uncertain items is not ready.
4. Compare purchases with GSTR-2B before claiming credit. See T2 in `GST_TDS_Notes.md` for what can be claimed.
5. Record reversals, set-off and reverse charge through a journal with Stat Adjustment. Record the challan through a payment with autofill.
6. After filing, do not edit that month's vouchers. Correct through a credit or debit note, or in a later return.

## B6. TDS in Tally
1. Turn on TDS in F11 and enter the TAN and deductor details.
2. Each party needs a deductee type and PAN. Each expense needs a nature of payment.
3. Book the bill, and check that TDS is on the value without GST when GST is shown separately.
4. Pay the government through a payment voucher with autofill, and enter the challan details.
5. Check the TDS outstanding and Form 26Q reports for missing PAN and unlinked challans before exporting.

Rates and thresholds are in T3 of `GST_TDS_Notes.md`.

## B7. Bank reconciliation
1. Open Bank Reconciliation from the banking menu, choose the bank and the period.
2. Enter the bank date only for items actually on the statement. Never use the voucher date as a shortcut.
3. What stays without a bank date is either not yet cleared or wrong. List cheques older than three months separately.
4. Book charges, interest and direct credits found on the statement.
5. Finish when: balance as per books, adjusted for uncleared items = balance on the statement.

## B8. Stock
- Create units first, then stock groups, then items. Changing a unit after entries exist is hard.
- Accounts-only clients: the closing stock value is typed in for each date. If it is missing, profit is wrong.
- Negative stock usually means a purchase was entered late or under another item name. Fix the entry, do not adjust the quantity.

## B9. Payroll
Order of work: employee groups and employees, attendance types, pay heads with their calculation, salary details with an effective date, attendance voucher, then payroll voucher with autofill. Check one payslip by hand before processing everyone. PF, ESI and professional tax rates change: verify them.

## B10. Reports to look at before closing a month
- [ ] Trial Balance: no suspense balance, no ledger on an unexpected side.
- [ ] Cash book: no negative cash on any day.
- [ ] Debtors and creditors ageing: old items and "on account" balances explained.
- [ ] GST and TDS ledgers agree with returns and challans.
- [ ] Bank reconciliation done for every account.
- [ ] Day Book: no unexpected optional, post-dated or cancelled vouchers.
- [ ] Profit compared with the previous month: large changes explained.

## B11. Year end
- Balances carry forward when the company period is extended (Alt+F2). A new company is not required.
- Pass closing entries: depreciation, provisions, prepaid, closing stock, tax. Export the Trial Balance **before** profit is transferred to capital or reserves.
- After audit, enter the audit adjustments in Tally and match next year's opening balances with the signed accounts.
- Split company data only after a tested backup.

## B12. Backup, import and safety
- Back up to a dated folder on the local disk before any import, split, repair or release upgrade. Restore it into a **separate** folder to test it; restoring over live data replaces it.
- On an import screen, check the file path, the data type and what happens to existing entries, before accepting.
- Import masters first, then vouchers. Try one voucher, check it, then import the rest.
- After an import, read the created / altered / error counts and compare the ledger totals.
- An unlicensed (educational) copy accepts only a few dates in a month, so do not use it for real books.

## B13. Common problems
| What the user sees | Usual cause |
|---|---|
| Balance Sheet shows "difference in opening balances" | Opening balances entered on one side only |
| Report is empty | Wrong period (F2) or wrong company (F3) |
| GST not calculated | Party state, GSTIN, or item tax rate missing |
| CGST + SGST instead of IGST | Place of supply or party state wrong |
| Ledger missing from the list | Wrong group for that voucher type |
| Profit too high or too low | Closing stock not entered, or an expense under an asset group |
| Voucher missing from reports | It is optional, post-dated or cancelled |
