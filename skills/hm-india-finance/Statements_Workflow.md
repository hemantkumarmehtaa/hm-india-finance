# Financial statements workflow (Indian entities, from Tally)

> **Tax rules and rates change.** These notes date from December 2026. Check the current law on official sites before relying on them. Drafts only; professional review needed.

Use this to prepare statements for a client and period. The line-item layouts are in F3 of `Finance_Notes.md` and the variance method is in F4. This file gives the steps, the format to choose, and the output. S8 describes the workbook to build.

## S1. Settle the request first
- **Entity:** legal name and type (company, LLP, partnership, proprietorship, trust/society). The type decides the format (S2).
- **Period and comparison:**

| Period type | Example | Compare with |
|---|---|---|
| Monthly | Nov 2026 | Previous month, and same month last year |
| Quarterly | Q3 FY 2026-27 (Oct-Dec) | Previous quarter, and same quarter last year |
| Annual | FY 2025-26 | Previous FY |
| YTD | Apr-Nov 2026 | Apr-Nov 2025 |

- Quarters follow the Indian FY: Q1 Apr-Jun, Q2 Jul-Sep, Q3 Oct-Dec, Q4 Jan-Mar.
- Add a budget column only if the client has a budget.
- **Data:** ledger-wise Trial Balance with groups, for both periods. A balance sheet comparison needs closing balances at both dates; a cash flow needs both balance sheets.
- If the entity, period or TB is missing, ask once for all of it.

## S2. Choose the format

Line order, captions and note contents for each entity are in `Formats.md`. Read its section for the entity before mapping.

| Entity | Format |
|---|---|
| Company following AS | Schedule III, Division I |
| Company following Ind AS | Schedule III, Division II (`Formats.md`, section 8; the line list below does not cover it) |
| NBFC following Ind AS | Schedule III, Division III (layout not in these notes; take it from the Schedule) |
| LLP | ICAI Guidance Note on Financial Statements of LLPs (Aug 2023) |
| Partnership, proprietorship, HUF, AOP | ICAI Guidance Note on Financial Statements of Non-Corporate Entities (Aug 2023), unless a law prescribes the entity's own format |
| Society, trust, other not-for-profit | ICAI Technical Guide on NPO accounting (`Formats.md`, section 7), unless a law prescribes the form |

**When the two ICAI Guidance Notes apply** (ICAI announcement of 31 March 2026; checked 25-Dec-2026 through published reports of it):

| Accounting period | Applies to |
|---|---|
| FY 2024-25 | Voluntary (ICAI relaxation, Sept 2025) |
| Beginning on or after 1-Apr-2025 (FY 2025-26) | Entities with turnover above ₹5 crore |
| Beginning on or after 1-Apr-2026 (FY 2026-27) | All entities covered, whatever the turnover |

Accounting Standards apply separately from these notes, so the relaxation did not switch them off. Check icai.org for any later announcement, and take the exact specimen format from the Guidance Note itself.

**Firm and LLP points:**
- Show partners' capital (fixed/current) partner by partner: opening, introduced, interest, remuneration, share of profit, drawings, closing.
- Partners' remuneration is a separate line after the expenses. Interest on partners' capital goes in finance costs, on its own line in the note.
- Cost of goods sold is one line on the face, broken up in the note.
- Check both against the deed. The income-tax limit on them is a tax computation matter, not a presentation one.

**Rounding for companies (Schedule III, based on total income):**
- Below ₹100 crore: nearest hundreds, thousands, lakhs or millions, or decimals of these.
- ₹100 crore or more: nearest lakhs, millions or crores, or decimals of these.
- Use one unit throughout. Work in full rupees and round only for presentation.

## S3. Get the figures from Tally
1. Confirm the company and period (see SKILL.md: one client at a time, light reads).
2. Take the ledger-wise Trial Balance for each period from Tally (Display More Reports, then Trial Balance). If reading from a running Tally, follow `GST_TDS_Notes.md` T4 (negative = Dr).
3. Check total Dr = total Cr. Do not continue on a TB that does not tally.
4. Check stock: a Tally TB often shows *opening* stock. Ask for the closing stock at both period ends and enter it on the Inputs sheet. Treat the TB figure as closing only when that is confirmed.
5. Use the TB **before** the year-end transfer of profit, with income and expense ledgers still open.
6. Never change an amount so that the TB tallies.
7. Check that the opening balances match last year's signed closing balances. List any difference.

## S4. Map and build
1. Prepare a mapping sheet: from ledger to Tally group, statement line and note number. Every ledger must be mapped; show an "Unmapped" total, which must be nil.
2. Watch for ledgers in the wrong group, debtors with credit balances, creditors with debit balances, suspense balances and negative cash. Regroup for presentation only and list each regrouping.
3. Build the P&L, then the Balance Sheet, with formulas linked to the mapped TB.
4. Regroup last year's figures where this year's classification changed, and say so.
5. **Cash flow (indirect):** only with both balance sheets. First check whether it is required (F3). Closing cash must equal the balance sheet.

Show changes on the Variance sheet. With a budget, add budget and budget variance columns.

## S5. Look for missing entries: list, never adjust silently
Check whether the period has: depreciation, salary/PF/ESI and other expense provisions, interest accrued, prepaid, doubtful debts, stock write-down, forex restatement, current and deferred tax, current maturities of loans, and GST/TDS balances that do not match returns.

Give a table with these columns: item, why it looks missing, estimated amount (if it can be worked out), proposed entry. Prepare entries as in F2 and post only after the user approves. For monthly or YTD statements, say which year-end entries are not included.

## S6. Variance and key metrics
- Change % = (current less previous) divided by the previous figure (ignoring its sign), times 100. If the previous figure is nil, write "New"; do not show a %.
- Default flag: more than 10% **and** more than ₹1 lakh. Change the limit to suit the client's size and state the limit used.
- Mark each change favourable or adverse by its effect on profit: higher income is favourable, higher expense is adverse.
- In the write-up, show margin changes in percentage points. The Ratios sheet shows the relative change, because the Schedule III 25% test is on the ratio itself.
- Identify the driver as in F4: volume, price, mix, new/discontinued, one-time, timing, forex. If the books don't show the reason, write "reason to be confirmed" and ask. Never invent one.

| Metric | Formula |
|---|---|
| Revenue growth | Change in revenue / previous revenue |
| Gross margin | Gross profit / revenue from operations |
| Operating margin | Operating profit (before finance cost, other income and tax) / revenue from operations |
| Net margin | Profit after tax / revenue from operations |
| Expenses to revenue | Operating expenses / revenue from operations |
| Effective tax rate | Total tax expense / profit before tax |

For companies, also give the Schedule III ratios, explaining any that moved more than 25% from last year.

**Variance table columns:** line, change in ₹, change in %, favourable or adverse, driver, action.

## S7. Final checks and output
- [ ] Balance Sheet tallies in both years.
- [ ] Profit in the P&L = profit carried to reserves / partners' capital.
- [ ] Each note total = its line on the face of the statement.
- [ ] Unmapped ledgers nil; TB total agrees with Tally.
- [ ] Cash flow closing balance = cash and cash equivalents.
- [ ] Rounding differences only, and one unit throughout.

**Excel workbook sheets:** Balance Sheet, P&L, Cash Flow (if asked), Notes, Ratios, Variance, Pending Entries, Regrouping, Checks, Inputs, TB & Mapping. Statements in ₹ lakhs by default.

**Still to be done by hand:** accounting policies, EPS, ageing schedules, related parties, other disclosures, partner-wise capital, signature block, and the exact Schedule III / ICAI wording.

**In the reply:** profit and the main reason it moved, flagged variances, pending entries, and questions for the client. Mark the file "Draft - subject to CA review".

## S8. Build the workbook
Build it in Excel with live formulas, so that a changed ledger or stock figure flows through. Use whatever spreadsheet tools the session has.

**1. TB & Mapping sheet:** columns for ledger, Tally reserved group, mapped by, line (current), line (previous), current Dr, current Cr, previous Dr, previous Cr.
- Full rupees. A ledger present in only one period gets 0 in the other.
- Trace a user-made sub-group to Tally's reserved group, and tell the user where you could not.
- The line is held per period, because a balance can change side between periods.
- If one ledger covers two lines, split it into two rows and tell the user.

**2. Inputs sheet:** presentation divisor (1,00,000 for lakhs), variance limits, and closing stock at both dates.

**3. Statements:** each line is a SUMIFS on its line name in the TB sheet, divided by the divisor. Liabilities and income are Cr - Dr; assets and expenses are Dr - Cr.
- **Stock:** when the TB shows opening stock, change in inventories = opening - closing, and the Balance Sheet shows the closing figure from Inputs.
- **Profit:** add the P&L profit to reserves (company), partners' current account (LLP) or capital (others) by formula. For firms and LLPs, split it partner by partner in the capital note.

**4. Notes, Ratios, Variance:** Notes list the ledgers behind each line and total to it. Ratios and Variance are formulas on the statements (S6). If ratios use closing balances, say so; the Schedule III note needs averages.

**5. Cash Flow:** only when the previous column is the balance sheet at the **start** of the current period (normally annual). Never for YTD against last year's YTD. Built from balance movements it is a working draft: separate interest income, asset sales and capital creditors before use.

**6. Checks sheet:** TB difference, Balance Sheet difference, unmapped ledgers, notes against statements, cash flow closing balance. Recalculate and confirm every row is nil before delivering. If one is not, say so.

**Trust, society or other not-for-profit:** use the same steps with the NPO layout, lines and fund rules in `Formats.md`, section 7. Add a Fund column (U or R) to the TB sheet and include it in the SUMIFS, so that Income and Expenditure has unrestricted, restricted and total columns for each year. Add a fund movement sheet: opening, received, utilised, transfers, closing. Ask for the fund tags; never guess. Add two checks: surplus fully carried to funds, and fund closing against the Balance Sheet.

### Statement lines
Use the line names themselves as the mapping labels, spelled the same way on every sheet.

- **Equity and liabilities:** share capital (or contribution, or owners' capital); partners' current account (LLP); share application money (company); reserves and surplus; long-term borrowings; deferred tax liability; other long-term liabilities; long-term provisions; short-term borrowings; trade payables to micro and small enterprises; trade payables to others; other current liabilities; short-term provisions.
- **Assets:** property, plant and equipment; intangible assets; capital work-in-progress; intangible assets under development; non-current investments; deferred tax asset; long-term loans and advances; other non-current assets; current investments; inventories; trade receivables; cash and cash equivalents (with other bank balances); short-term loans and advances; other current assets.
- **Profit and loss:** revenue from operations; other income; cost of materials consumed; purchases of stock-in-trade; changes in inventories; employee benefits; finance costs; depreciation and amortisation; other expenses; partners' remuneration (LLP and firm); exceptional items; extraordinary items; current tax; tax of earlier years; deferred tax.

### Mapping rules
| Tally group | Statement line |
|---|---|
| Capital Account | Share or owners' capital; an LLP partner's current account goes to its own line |
| Reserves & Surplus, Profit & Loss A/c | Reserves and surplus |
| Secured Loans, Unsecured Loans | Long-term borrowings; the part due within 12 months goes to short-term borrowings |
| Bank overdraft and cash credit | Short-term borrowings |
| Sundry Creditors | Trade payables to others; micro and small enterprises on their own line |
| Current Liabilities, Duties & Taxes | Other current liabilities |
| Provisions | Short-term provisions |
| Fixed Assets | Property, plant and equipment; intangibles and work-in-progress on their own lines |
| Investments | Non-current investments; current ones on their own line |
| Stock-in-Hand | Inventories |
| Sundry Debtors | Trade receivables |
| Bank Accounts, Cash-in-Hand | Cash and cash equivalents |
| Deposits (Asset) | Other non-current assets; bank fixed deposits go to cash and bank, or by maturity |
| Loans & Advances (Asset) | Short-term loans and advances |
| Current Assets | Other current assets |
| Sales Accounts, Direct Incomes | Revenue from operations |
| Indirect Incomes | Other income |
| Purchase Accounts | Purchases of stock-in-trade; raw materials go to cost of materials consumed |
| Direct and Indirect Expenses | Other expenses, except the ledgers below |

- **By ledger name (review each):** salary, wages, bonus, PF and ESI are employee benefits; depreciation has its own line; loan interest and interest on partners' capital are finance costs; partners' remuneration, income tax and deferred tax have their own lines. Interest on late GST, TDS or income tax stays in other expenses.
- **Opposite-side balances, for presentation only:** debtors in credit go to other current liabilities; creditors in debit and GST or TDS in debit go to short-term loans and advances; overdrawn banks go to short-term borrowings. List each one on the Regrouping sheet.
- Anything else is "Unmapped" until the user confirms it.
