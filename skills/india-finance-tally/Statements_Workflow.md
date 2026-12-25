# Financial statements workflow (Indian entities, from Tally)

Use this to prepare statements for a client and period. The line-item layouts are in F3 of `Finance_Notes.md` and the variance method is in F4. This file gives the steps, the format to choose, and the output. The workbook is built by `scripts/build_statements.py` (S8); do not build it by hand unless the script cannot be run. Indian entities only. Process only, no client data. Every output is a draft for the CA to review.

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

| Entity | Format |
|---|---|
| Company following AS | Schedule III, Division I |
| Company following Ind AS | Schedule III, Division II |
| NBFC following Ind AS | Schedule III, Division III |
| LLP | ICAI Guidance Note on Financial Statements of LLPs (Aug 2023) |
| Partnership, proprietorship, HUF, AOP, society, trust | ICAI Guidance Note on Financial Statements of Non-Corporate Entities (Aug 2023), unless a law prescribes the entity's own format |

**When the two ICAI Guidance Notes apply** (ICAI announcement of 31 March 2026; checked 25-Dec-2026 through published reports of it):

| Accounting period | Applies to |
|---|---|
| FY 2024-25 | Voluntary (ICAI relaxation, Sept 2025) |
| Beginning on or after 1-Apr-2025 (FY 2025-26) | Entities with turnover above ₹5 crore |
| Beginning on or after 1-Apr-2026 (FY 2026-27) | All entities covered, whatever the turnover |

Accounting Standards apply separately from these notes, so the relaxation did not switch them off. Check icai.org for any later announcement, and take the exact specimen format from the Guidance Note itself.

**Firm and LLP points:**
- Show partners' capital (fixed/current) partner by partner: opening, introduced, interest, remuneration, share of profit, drawings, closing.
- Show partners' remuneration and interest on capital separately, not inside employee cost or finance cost.
- Check both against the deed. The income-tax limit on them is a tax computation matter, not a presentation one.

**Rounding for companies (Schedule III, based on total income):**
- Below ₹100 crore: nearest hundreds, thousands, lakhs or millions, or decimals of these.
- ₹100 crore or more: nearest lakhs, millions or crores, or decimals of these.
- Use one unit throughout. Work in full rupees and round only for presentation.

## S3. Get the figures from Tally
1. Confirm the company and period (see SKILL.md: one client at a time, light reads).
2. Export the Trial Balance: Display More Reports > Trial Balance, ledger-wise, for each period. If reading by XML, follow `GST_TDS_Notes.md` T4 (negative = Dr).
3. Check total Dr = total Cr. Do not continue on a TB that does not tally.
4. Check stock: a Tally TB often shows *opening* stock. Ask for the closing stock at both period ends and pass it to the script. Treat the TB figure as closing only when that is confirmed.
5. Use the TB **before** the year-end transfer of profit, with income and expense ledgers still open.
6. Never change an amount to make the TB tally.
7. Check that the opening balances match last year's signed closing balances. List any difference.

## S4. Map and build
1. Make a mapping sheet: ledger > Tally group > statement line > note number. Every ledger must be mapped; show an "Unmapped" total, which must be nil.
2. Watch for ledgers in the wrong group, debtors with credit balances, creditors with debit balances, suspense balances and negative cash. Regroup for presentation only and list each regrouping.
3. Build the P&L, then the Balance Sheet, with formulas linked to the mapped TB.
4. Regroup last year's figures where this year's classification changed, and say so.
5. **Cash flow (indirect):** only with both balance sheets. First check whether it is required (F3). Closing cash must equal the balance sheet.

The script does steps 1 to 3 and 5 from the TB and map file. Changes are on its Variance sheet. It has no budget columns: with a budget, add them by hand or use F4.

## S5. Look for missing entries: list, never adjust silently
Check whether the period has: depreciation, salary/PF/ESI and other expense provisions, interest accrued, prepaid, doubtful debts, stock write-down, forex restatement, current and deferred tax, current maturities of loans, and GST/TDS balances that do not match returns.

Give a table: Item | Why it looks missing | Estimated amount, if it can be worked out | Proposed entry. Prepare entries as in F2 and post only after the user approves. For monthly or YTD statements, say which year-end entries are not included.

## S6. Variance and key metrics
- Change % = (current - previous) / |previous| x 100. If the previous figure is nil, write "New"; do not show a %.
- Default flag: more than 10% **and** more than ₹1 lakh. Change the limit to suit the client's size and state the limit used.
- Mark each change favourable or adverse by its effect on profit: higher income is favourable, higher expense is adverse.
- In the write-up, show margin changes in percentage points. The Ratios sheet shows the relative change, because the Schedule III 25% test is on the ratio itself.
- Find the driver as in F4: volume, price, mix, new/discontinued, one-time, timing, forex. If the books don't show the reason, write "reason to be confirmed" and ask. Never invent one.

| Metric | Formula |
|---|---|
| Revenue growth | Change in revenue / previous revenue |
| Gross margin | Gross profit / revenue from operations |
| Operating margin | Operating profit (before finance cost, other income and tax) / revenue from operations |
| Net margin | Profit after tax / revenue from operations |
| Expenses to revenue | Operating expenses / revenue from operations |
| Effective tax rate | Total tax expense / profit before tax |

For companies, also give the Schedule III ratios, explaining any that moved more than 25% from last year.

**Variance table:** Line | Change (₹) | Change (%) | Favourable/Adverse | Driver | Action.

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

## S8. Run the script
**TB file** (.xlsx or .csv), headers in row 1: `ledger, group, cur_dr, cur_cr, prev_dr, prev_cr`.
- Both periods go in one sheet. A ledger present in only one period gets 0 in the other.
- `group` is Tally's **reserved** group (Sundry Debtors, Indirect Expenses, Duties & Taxes). Trace a user-made sub-group to its reserved group, and tell the user where you could not.

**Map file** (`map.csv`, columns `ledger,line`), for what groups cannot show: loan part due within 12 months (STB), micro and small creditors (TPM), intangibles, CWIP, raw material purchases (MAT), tax, deferred tax, exceptional items.
- A map entry fixes the line for both periods and turns off automatic regrouping for that ledger.
- If one ledger covers two lines, split it into two rows in the working copy of the TB and tell the user.

```
pip install openpyxl   # if missing
python3 scripts/build_statements.py tb.xlsx "Entity FS FY 2025-26.xlsx" \
  --entity "Name" --type company|llp|firm|proprietor|other \
  --current "31 March 2026" --previous "31 March 2025" \
  --closing-stock 750000 600000 --map map.csv --unit lakhs --cashflow
```
- `--unit`: rupees, thousands, lakhs (default) or crores. Check the rounding rule in S2.
- `--closing-stock`: current then previous, in rupees. Omit it only when the TB stock figure is confirmed as closing.
- `--pct`, `--amount`: variance limits (S6).
- `--cashflow`: only when the previous column is the balance sheet at the **start** of the current period (normally annual). Never for YTD against last year's YTD. The result is a working draft from balance movements.

The script stops if the TB does not tally. It prints unmapped ledgers, ledgers mapped by name, and pending items: settle the first two and rerun. Then recalculate the workbook (e.g. LibreOffice headless), confirm every row of the Checks sheet is OK, and fill Driver and Action on the Variance sheet.

### Line codes for map.csv

| Balance Sheet: equity and liabilities | | Balance Sheet: assets | | P&L | |
|---|---|---|---|---|---|
| CAP | Share / partners' / owner's capital | PPE | Property, plant and equipment | REV | Revenue from operations |
| RES | Reserves and surplus | INT | Intangible assets | OI | Other income |
| LTB | Long-term borrowings | CWIP | Capital work-in-progress | MAT | Cost of materials consumed |
| DTL | Deferred tax liability | NCI | Non-current investments | PUR | Purchases of stock-in-trade |
| OLTL | Other long-term liabilities | DTA | Deferred tax asset | CHG | Changes in inventories |
| LTP | Long-term provisions | LTLA | Long-term loans and advances | EMP | Employee benefits |
| STB | Short-term borrowings | ONCA | Other non-current assets | FIN | Finance costs |
| TPM | Trade payables: micro and small | CI | Current investments | DEP | Depreciation and amortisation |
| TPO | Trade payables: others | INV | Inventories | OTH | Other expenses |
| OCL | Other current liabilities | TR | Trade receivables | PREM | Partners' remuneration and interest (llp/firm only) |
| STP | Short-term provisions | CASH | Cash and bank | EXC | Exceptional items |
| | | STLA | Short-term loans and advances | TAXC | Current tax |
| | | OCA | Other current assets | TAXD | Deferred tax |

### What the script does by itself
- Expense ledgers with names like salary, PF, depreciation, interest, income tax or partner remuneration go to their own lines. These are marked "Ledger name (review)" in the mapping sheet.
- Balances on the opposite side are regrouped for presentation: debtors in credit, creditors in debit, GST/TDS in debit, overdrawn banks. Each one is listed on the Regrouping sheet.
- The current period's profit is added to reserves (company) or capital (others) through a formula. For firms and LLPs, split it partner by partner in the capital note.
