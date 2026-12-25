# Finance bundle: accounting, close, reconciliation, audit (India + Tally)

> **Tax rules and rates change.** These notes date from December 2026. Check the current law on official sites before relying on them. Drafts only; professional review needed.

These notes are adapted from Anthropic's finance plugin (Apache-2.0) and re-written for **Indian practice**:
- **Accounting:** AS / Ind AS, Schedule III.
- **Audit:** Standards on Auditing (SA), IFC/ICFR, CARO 2020.
- **Tax effects:** GST and TDS.
- **Tally:** the TallyPrime paths for each task.

Process only, no client data. Every output is a draft for a qualified professional (CA) to review before it is posted, filed or signed.

---

## F1. Reconciliation

### Types
| Reconciliation | Compare | Tally source |
|---|---|---|
| **Bank (BRS)** | Bank ledger vs bank statement | Banking > Bank Reconciliation (set bank dates, F5 for unreconciled) |
| **Debtors / creditors** | Control group vs party ledgers; party ledger vs party's confirmation | Display More Reports > Statements of Accounts > Outstandings (Ageing via F6/Alt+F6 on bill-wise) |
| **Fixed assets** | Asset ledgers vs fixed asset register (Companies Act Sch II and IT Act block-wise) | Group summary of Fixed Assets |
| **Stock** | Stock-in-hand vs physical count / valuation report | Stock Summary; Physical Stock voucher |
| **Prepaid / provisions** | Ledger vs amortisation or provision schedule | Ledger vouchers |
| **Statutory** | GST ledgers vs GSTR-1/3B/2B; TDS payable vs 26Q/challans; TDS receivable vs 26AS/AIS | GST reports; TDS outstandings |
| **Inter-company / branch** | A's receivable from B vs B's payable to A | Ledger of each company |

### Bank reconciliation format
```
Balance as per bank statement            XX,XXX
Add:  Cheques deposited, not yet credited  X,XXX
Less: Cheques issued, not yet presented   (X,XXX)
+/-   Bank errors                          X,XXX
Adjusted bank balance                    XX,XXX

Balance as per books (bank ledger)       XX,XXX
Add:  Interest / credits not booked        X,XXX
Less: Bank charges / debits not booked    (X,XXX)
+/-   Book errors                          X,XXX
Adjusted book balance                    XX,XXX
Difference                                 0.00   (must be nil)
```
Book the entries for bank charges and interest. Bank charges carry GST at 18% with ITC available if the bank's GSTIN is on its statement or invoice. Interest earned is shown gross, and TDS on it goes to TDS receivable.

### Classifying reconciling items
1. **Timing:** cheques not presented, deposits in transit, items posted in one system but not yet in the other. These clear by themselves, so no entry is needed.
2. **Entry required:** unbooked charges or interest, wrong amount or ledger, duplicates, missing entries, misclassification. Pass a rectification or adjustment entry.
3. **Investigate:** unexplained differences, disputed amounts, old items, the same difference recurring every month. Find the root cause, document it, and escalate.

### Ageing of open items
| Age | Status | Action |
|---|---|---|
| 0–30 days | Current | Monitor |
| 31–60 | Ageing | Follow up |
| 61–90 | Overdue | Escalate to the partner/manager and document |
| 90+ | Stale | Management decision: write-off, adjustment or legal follow-up. For a stale cheque issued, reverse it and show it as a liability |

Also watch the trend. Flag it when the total of open items rises month after month, or the same item keeps recurring.

**India-specific checks:**
- **MSME suppliers:** dues unpaid beyond 45 days attract sec 43B(h). The expense is disallowed until paid, and the dues must be disclosed under the MSMED Act and in Schedule III.
- **GST credits on old payables:** ITC must be reversed if a supplier is not paid within 180 days.
- **TDS on parties:** compare the TDS deducted on party ledgers with 26Q.

### Best practice
- Reconcile every balance sheet ledger: monthly for material ones, at least quarterly for the rest.
- Each reconciliation records who prepared it, who reviewed it and the date, and explains every item.
- The person who reconciles should not be the one who posts the transactions.
- Clear open items. Don't carry them forward year after year.

---

## F2. Journal entries (accruals, depreciation, prepaid, payroll, revenue)

### Standard entries
| Type | Dr | Cr | India / Tally notes |
|---|---|---|---|
| **Expense provision** (goods or services received, bill not received) | Expense | Provision for expenses / Outstanding liabilities | Use a **Reversing Journal** or reverse on 1 April. **TDS applies even on a year-end provision** (194C/194J etc., credited to a suspense/provision account); otherwise sec 40(a)(ia) disallows 30%. No GST ITC until the invoice is received. |
| **Depreciation** | Depreciation | Accumulated depreciation (or the asset, under WDV) | **Companies Act Sch II** (useful life, SLM/WDV) in the books, and **IT Act block-wise WDV** for tax. Track both, because the difference feeds deferred tax (AS 22 / Ind AS 12). Assets used for less than 180 days get half-rate depreciation under the IT Act. |
| **Prepaid** | Expense | Prepaid expense | Insurance, AMC, software subscriptions, rent advance. Keep a schedule of start/end dates and the monthly amount. |
| **Salary payable** | Salary, bonus, employer PF/ESI | Salary payable, PF/ESI payable, TDS (192) payable | PF 12% + 12% (EPS/EPF split, admin charges); ESI 0.75% + 3.25% (wage limit applies); bonus 8.33–20% (Payment of Bonus Act); gratuity and leave encashment provisions (AS 15 / Ind AS 19, actuarial). **Employee PF/ESI is allowed only if deposited by the due date** (sec 36(1)(va)). |
| **Revenue / deferred revenue** | Debtor / Advance from customer | Revenue / Income received in advance | AS 9 / **Ind AS 115** (5 steps: contract, performance obligations, price, allocation, recognise). For GST, the time of supply can differ from revenue recognition (advances on services are taxable), so reconcile the two. |
| **Interest accrued on FD** | Interest accrued | Interest income | The 194A TDS shows in 26AS/AIS. Exempt for GST. |
| **Income tax provision** | Tax expense (current + deferred) | Provision for tax / DTL (or DTA Dr) | Net off advance tax and TDS on presentation (Sch III). |

### Every entry carries
- A clear narration: what and why.
- The calculation or schedule reference.
- The document reference: bill number, agreement, payroll sheet.
- The period, the preparer and the approver.
- Whether it reverses, and on which date.

### Review checklist
- [ ] Dr = Cr. Correct date and period; the books are not already finalised or locked.
- [ ] Correct ledgers under the correct groups (Schedule III mapping).
- [ ] Amounts recomputed from the support. Not a suspicious round estimate.
- [ ] Consistent with last year's treatment and the accounting policy.
- [ ] GST effect (ITC / RCM / output) and TDS effect considered.
- [ ] Reversal set for provisions. No duplicate entry.
- [ ] Capital vs revenue decided correctly (cost above the policy limit → asset).
- [ ] Cut-off: the entry is in the period of supply/service, not the payment date.

### Common errors
Unbalanced entry, wrong period, Dr/Cr swapped, duplicate, wrong ledger, no reversal (the expense is booked twice), stale provision not updated, round estimates, wrong forex rate, capital/revenue mix-up, cut-off errors, GST/TDS missed on a provision.

**Tally:**
- Use Journal (F7); Reversing Journal (needs a Scenario) for provisions; Optional vouchers for proposed entries.
- Show the entries as a preview table first. Post only after the user approves (see SKILL.md).

---

## F3. Financial statements (Schedule III)

### Format
- **Companies:** **Schedule III, Division I** (AS) or **Division II** (Ind AS; layout in `Formats.md`, section 8).
- **Non-corporates** (firm, LLP, proprietor): use the ICAI Guidance Note formats: FY 2025-26 for turnover above ₹5 crore, all entities from FY 2026-27 (details in `Statements_Workflow.md`, S2; line order and notes for every entity type in `Formats.md`).

**Balance Sheet (Div I):**
- **Equity and liabilities:**
  - Shareholders' funds: share capital, reserves and surplus;
  - non-current liabilities: long-term borrowings, deferred tax liability (net), other long-term liabilities, long-term provisions;
  - current liabilities: short-term borrowings (including current maturities of long-term loans), trade payables (**MSME and others shown separately, with ageing**), other current liabilities, short-term provisions.
- **Assets:**
  - Non-current assets: PPE and intangible assets (with CWIP ageing), non-current investments, deferred tax asset (net), long-term loans and advances, other non-current assets (including security deposits);
  - current assets: current investments, inventories, trade receivables (**ageing schedule**), cash and cash equivalents, short-term loans and advances.

**Statement of Profit and Loss:**
- Revenue from operations, then other income, giving total income.
- Expenses: cost of materials consumed, purchases of stock-in-trade, changes in inventories, employee benefits, finance costs, depreciation and amortisation, other expenses.
- Then: profit before exceptional items and tax, exceptional items, profit before tax, tax expense (current and deferred), profit for the period, and EPS.

**Cash flow (AS 3 / Ind AS 7):**
- Indirect method: start from PBT, adjust for depreciation, interest and gains/losses, then working capital changes; then investing and financing activities.
- Required for companies, except a one person company, a small company and a dormant company.
- **Small company** (sec 2(85)): a private company with paid-up capital up to **₹10 crore and** turnover up to **₹100 crore**, from 1-Dec-2025 (G.S.R. 880(E); earlier ₹4 crore and ₹40 crore). A holding or subsidiary company, a section 8 company and a company governed by a special Act cannot be one. Taken in December 2026 from published reports, not the gazette; confirm on mca.gov.in.

**Additional Schedule III disclosures:**
- shareholding of promoters;
- title deeds not in the company's name; whether a revaluation is based on a registered valuer;
- loans to promoters, directors, KMP or related parties that are repayable on demand or have no terms;
- ageing of receivables, payables, CWIP and intangibles under development (unbilled dues separately), and a completion schedule for overdue or over-cost projects;
- bank borrowings against current assets: whether the quarterly statements given to the bank agree with the books, with a reconciliation if not;
- borrowings not used for their stated purpose; funds passed on through intermediaries, or received to pass on;
- charges or satisfactions not registered with the ROC in time; layers of companies beyond the limit; effect of an approved scheme of arrangement;
- eleven ratios (current, debt-equity, DSCR, ROE, inventory / receivable / payable turnover, **net capital turnover**, net profit, ROCE, ROI), stating what the numerator and denominator include, with reasons for any change above 25%;
- undisclosed income, crypto, benami property, wilful defaulter, struck-off companies, CSR;
- any income or expense above 1% of revenue from operations or ₹1,00,000, whichever is higher, shown separately (Division II: ₹10,00,000).

### Comparison and variance
- Show the current year, the previous year, and the change in ₹ and %.
- Flag a line when the change exceeds the materiality limit. Example: more than 10% and more than ₹1 lakh, or 0.5–1% of revenue. Set the limit for each client.
- Key ratios: gross margin, operating margin, net margin, expenses as % of revenue, effective tax rate.

### Year-end adjustments
Provisions (expenses, gratuity, leave, bonus), prepaid and income received in advance, depreciation, provision for doubtful debts (ageing-based; ECL under Ind AS 109), stock write-down to NRV (AS 2), forex restatement of monetary items (AS 11 / Ind AS 21), current and deferred tax, current/non-current regrouping (the part of a loan due within 12 months becomes current), contra netting, inter-company elimination.

**From Tally:** take the Trial Balance (Display More Reports > Trial Balance, with F12 configuration for closing balances) and the group-wise P&L/BS. Map each ledger group to a Schedule III line in Excel, keeping the mapping as a separate sheet so it can be reused next year.

---

## F4. Variance analysis (budget vs actual, this year vs last year)

### Decomposition
- **Price/volume:**
  - Volume effect = (actual qty − budget qty) × budget price.
  - Price effect = (actual price − budget price) × actual qty.
  - The two together equal the total variance. A mix effect can be shown separately.
- **Mix:** when products or segments carry different margins, a change in the share of each changes the blended margin.
- **Staff cost:** headcount effect, rate (average salary) effect, timing of hiring, attrition.
- **Expenses by nature:**
  - headcount-driven;
  - volume-driven (freight, commission);
  - discretionary (travel, marketing, professional fees);
  - fixed/contractual (rent, AMC, insurance);
  - one-time (settlement, write-off);
  - timing.

### Narrative for each material variance
```
[Line]: Favourable/Adverse ₹X (Y%) vs [budget/last year] for [period]
Driver: specific reason with numbers (2–3 lines)
Outlook: one-time / will continue / improving / worsening
Action: none / monitor / investigate / revise the forecast
```
Avoid empty explanations like "higher than expected", "timing" without dates, or "various small items" for a material line.

### Waterfall (bridge)
Start value, then 5–8 drivers (+/−), ending at the end value. Check that start + drivers = end. A text format works when no chart is possible.

**Tally:**
- Budgets & Scenarios: create a Budget, then show the variance with Alt+B in the P&L/BS.
- Cost centres give department-wise variance.
- For this year vs last year, use Alt+C (add column) in the reports.

---

## F5. Month-end / year-end close

### Checklist (company with monthly MIS; for small clients do it at quarter or year end)
- **Before month end:** fix the cut-off with the purchase, sales and payroll teams; book bank entries up to date; collect pending bills.
- **Day 1–2 after month end:**
  - all receipts, payments, sales and purchases booked;
  - salary and PF/ESI entries;
  - provisions;
  - depreciation (or quarterly or yearly) and prepaid amortisation;
  - BRS completed.
- **Day 3–5:**
  - debtor/creditor reconciliation;
  - GST: GSTR-1 by the 11th, books vs 2B reconciliation, 3B by the 20th;
  - TDS deposit by the 7th;
  - adjustments;
  - trial balance;
  - variance check against last month or last year;
  - MIS / draft statements.
- **After review:** final adjustments, then **lock the period**. In Tally, restrict editing of past dates through user security / password control, and keep the Edit Log on (Companies Act audit trail, Rule 3(1)). Then the MIS goes to management.

### Order of tasks (dependencies)
1. **No dependency:** cash and bank entries, salary, depreciation, prepaid, provisions.
2. **After step 1:** BRS, revenue entries, debtor/creditor reconciliation, forex restatement.
3. **After step 2:** all balance sheet reconciliations, adjustments, trial balance.
4. **After step 3:** tax provision, draft statements, variance analysis.
5. **After step 4:** management review, final entries, lock, report.

### Statutory calendar inside the close (check the current due dates)
- **GST:** GSTR-1 by the 11th (IFF/QRMP by the 13th); GSTR-3B by the 20th (QRMP 22nd/24th).
- **TDS:** deposit by the 7th (March: 30 April); returns 24Q/26Q quarterly.
- **PF / ESI:** by the 15th.
- **Professional tax:** state due dates.
- **Advance tax:** 15 Jun / Sep / Dec / Mar.

**Tracking:** keep a table of task, owner, deadline, status (Not started / In progress / Done / Blocked), blocker and notes. Measure the close duration, the number of entries posted after review, and the number of late tasks.

---

## F6. Audit support, internal controls (IFC/ICFR) and test sampling

### Indian framework
- **Companies Act sec 143(3)(i):** the auditor reports on the adequacy and operating effectiveness of **internal financial controls over financial reporting (IFC)**. Follow ICAI's Guidance Note on Audit of IFC.
  - Exempt: one person companies, small companies, and private companies with turnover below ₹50 crore and borrowings below ₹25 crore.
- **Sec 134(5)(e):** the directors' responsibility statement covers IFC for listed companies.
- **CARO 2020** (where applicable): fixed asset records, physical verification, inventory, loans, deposits, statutory dues, defaults, fraud, related parties, internal audit, cash losses and so on.
- **Standards on Auditing:**
  - SA 230 documentation; SA 315 risk; SA 320 materiality; SA 330 responses; SA 500 evidence;
  - SA 505 confirmations; SA 520 analytics; **SA 530 audit sampling**; SA 265 communicating control deficiencies; SA 580 representations.
- **Audit trail:** Rule 3(1) of the Companies (Accounts) Rules. The Tally **Edit Log** must stay enabled.

### Scoping
- **Significant accounts:** balance above materiality (typically 1–5% of a benchmark such as revenue, PBT or total assets), high volume, estimates or judgement, fraud risk (cash, revenue, related parties), past errors, new processes.
- **Assertions:**
  - **CEAVOP:** completeness, existence/occurrence, accuracy, valuation, obligations/rights, presentation;
  - plus **cut-off** for revenue and expenses.

| Area | Key assertions |
|---|---|
| Revenue | Occurrence, completeness, accuracy, cut-off |
| Receivables | Existence, valuation (provision/ECL), rights |
| Inventory | Existence, valuation (AS 2: lower of cost and NRV), completeness |
| Fixed assets | Existence, valuation, completeness, rights (title deeds) |
| Payables / provisions | Completeness, accuracy, valuation |
| Close / reporting | Presentation (Sch III), accuracy, completeness |

### Design vs operating effectiveness
- **Design:** a walkthrough, tracing one transaction end to end. Does the control address the risk at the right point?
- **Operating:** inspection, observation, re-performance and inquiry over the whole period. Inquiry alone is never enough.

### Sample selection (SA 530)
- **Random:** the default for large, uniform populations. Number the items and draw random numbers.
- **Systematic:** interval = population / sample size, with a random start. Covers the whole year evenly.
- **Targeted (judgemental):** high-value items, unusual or manual entries, period-end items, related parties, new parties. Write down the reason for each pick. It is not statistical, so use it alongside random selection.
- **Haphazard:** only when random selection is not practical, and avoid bias.

| Control frequency | Population | Low risk | Moderate | High |
|---|---|---|---|---|
| Annual | 1 | 1 | 1 | 1 |
| Quarterly | 4 | 2 | 2 | 3 |
| Monthly | 12 | 2 | 3 | 4 |
| Weekly | 52 | 5 | 8 | 15 |
| Daily | ~250 | 20 | 30 | 40 |
| Per transaction | 250+ | 25 | 40 | 60 |

Increase the sample for higher risk, a sole key control, a deficiency last year, a new control, or reliance by the statutory auditor. An automated control (in Tally or an ERP) can be tested once if IT change management is effective.

### Working paper (one per control or area)
- **Control:** ID, description (who / what / how often), type (manual / automated / IT-dependent manual), frequency, risk and assertion.
- **Test:** objective, step-by-step procedures, expected evidence, sampling method and reason.
- **Results:** population and size, the sample list (date, voucher number, amount, basis), pass/fail per item with the evidence seen, exceptions.
- **Conclusion:** effective / deficiency / significant deficiency / material weakness, the basis, and any compensating control.
- **Sign-off:** prepared by / date, reviewed by / date.

**Good evidence:** signed or initialled approvals, emails with name and date, system logs (Tally Edit Log), re-performed calculations, dated observation notes.

**Weak evidence:** verbal statements alone, undated papers, reports without date or user.

### Deficiency levels (SA 265 / IFC Guidance Note)
- **Deficiency:** a control fails to prevent or detect a misstatement in time. Judge it by likelihood and amount, and consider compensating controls.
- **Significant deficiency:** important enough for those charged with governance (the board or audit committee). Communicate it in writing.
- **Material weakness:** a reasonable possibility of a material misstatement not being prevented or detected. It leads to a qualified opinion on IFC.
  - Signs: fraud by senior management, restatement of past figures, a material misstatement the auditor found that the controls missed, weak board or audit-committee oversight, a failure in IT general controls or entity-level controls.
- **Remediation:** root cause, an action plan, an owner, a deadline, and a re-test.

### Common controls to test
- **Purchase to pay:**
  - PO approval;
  - 3-way match (PO, GRN, invoice);
  - vendor master changes (GSTIN, bank account) approved;
  - payment approval and segregation of duties;
  - duplicate bill check;
  - TDS deducted at the correct rate;
  - GST ITC eligibility (sec 17(5), 2B match).
- **Order to cash:**
  - sales order and credit-limit approval;
  - delivery evidence;
  - price as per the price list or contract;
  - e-invoice/IRN and e-way bill;
  - credit notes approved;
  - cut-off.
- **Payroll:**
  - joiners and leavers approved;
  - attendance;
  - salary changes approved;
  - PF/ESI/PT/TDS deposited on time.
- **Close:**
  - reconciliations reviewed;
  - journal approval and segregation;
  - management review of the statements;
  - Schedule III and disclosure checklist.
- **IT general controls (Tally/ERP):**
  - user creation and removal, admin rights limited (Tally Security Control and user levels);
  - periodic access review;
  - Edit Log on;
  - backups and restore tested;
  - TSS licence and version change control.
- **Entity level:**
  - board and audit-committee oversight;
  - code of conduct;
  - whistle-blower (vigil) mechanism, sec 177;
  - internal audit (sec 138);
  - fraud risk assessment;
  - competence of the accounts team.

---

## Using the bundle
- **Pick the notes that match the task:**
  - a "BRS" or "party reconciliation" request → F1;
  - "provision / depreciation / salary entry" → F2 (entries are posted in Tally only after the user approves);
  - "P&L / Balance Sheet / Schedule III" → F3, with the steps in `Statements_Workflow.md`;
  - "budget vs actual / why did expenses rise" → F4;
  - "month-end close / MIS" → F5;
  - "IFC / CARO / audit sampling / working paper" → F6.
- **Give amounts in ₹ using lakh/crore grouping.** Use the client's own ledger names.
- **Add the GST and TDS effect** to every accounting entry (`GST_TDS_Notes.md`, T2 and T3).
- **Check the current law.** Rates, limits and due dates change, so confirm them on the official sites (see SKILL.md) before relying on a figure.
