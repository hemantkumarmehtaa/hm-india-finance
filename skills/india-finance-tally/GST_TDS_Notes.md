# Documents to Tally, GST ITC, TDS and Tally XML

> **Tax rules and rates change.** These notes date from December 2026. Check the current law on official sites before relying on them. Drafts only; professional review needed.

The law here was read on the dates shown. Recheck rates and thresholds before relying on them.

## T1 Workflow: bank statement / invoice copy → Tally
1. **Confirm the company** loaded in Tally (`SVCURRENTCOMPANY`). Licensed mode is needed, because Educational mode only allows the 1st, 2nd and 31st of a month.
2. **Read the source document.**
   - Text PDF: read it directly.
   - Scanned PDF or photo: use Windows OCR (PowerShell WinRT Windows.Media.Ocr; no install needed).
   - Excel: read it directly.
   - Mark any amount or GSTIN the OCR is unsure of.
3. **Extract the data.**
   - **Bank statement:** date, narration, cheque/UTR, debit, credit, balance. Check that the running balance ties line by line.
   - **Invoice:** party name, GSTIN (and its state code), invoice no/date, place of supply, items, HSN/SAC, qty, rate, taxable value, CGST/SGST or IGST, cess, round-off, total.
4. **Map ledgers.**
   - Build a table of narration pattern → ledger (UPI/NEFT/IMPS names, bank charges, interest, GST/TDS challans, salary, contra/self transfers).
   - Ask the user about every unknown pattern once, then reuse the answer.
   - Use the company's existing ledger names exactly.
5. **Classify each line.**
   - Bank lines: Receipt / Payment / Contra (bank↔cash, bank↔bank).
   - Invoices: Sales / Purchase / Credit Note / Debit Note / Journal.
   - Add the GST ITC treatment and TDS decision (T2, T3).
6. **Show a preview table and get the user's "yes".** Nothing is posted before that.
7. **Check for duplicates.** Look up each voucher in Tally (invoice no + party, or date + amount + UTR) before importing.
8. **Create masters, then vouchers, via XML Import.**
   - Masters: party ledgers with GSTIN, registration type, state; expense ledgers; stock items with HSN and rate.
   - Read Tally's import response: created / altered / errors.
9. **Verify after posting.**
   - Tally bank ledger closing balance = statement closing balance.
   - Sales/purchase and GST totals = the invoices.
   - TDS deducted shows in the TDS reports.
   - Report every difference.
- **Bank reconciliation** can also use Tally's own route: Bank ledger > Alt+B Reconciliation > Alt+O Import Bank Statement (auto-recon).

## T2 GST input tax credit (ITC): claim or not
*(Sec 16 and sec 17 checked against the bare CGST Act on CBIC's Tax Information Portal, taxinformation.cbic.gov.in, linked from gst.gov.in, on 2026-12-12. That copy includes amendments up to the Finance Act 2025.)*

**Conditions to claim (CGST sec 16)**
- **Business use (16(1)):** the goods or services are used, or meant to be used, in the course or furtherance of business.
- **Document (16(2)(a)):** you hold a **tax invoice or debit note** from a registered supplier (or another prescribed tax-paying document).
- **(aa) Supplier has reported it:** the supplier has furnished the invoice in GSTR-1/IFF and it has been communicated to you. In practice: **it shows in GSTR-2B**. Without the 2B data, mark the line "ITC subject to 2B" and ask for the 2B file.
- **(b) Goods/services received.** This includes delivery to another person on your direction ("bill-to/ship-to"). For goods received in lots, ITC comes only on the **last lot**.
- **(ba) Not restricted:** the ITC communicated under sec 38 has not been restricted.
- **(c) Tax actually paid** to the Government by the supplier.
- **(d) You have filed your own return** under sec 39 (GSTR-3B).
- **180-day rule:**
  - If the supplier isn't paid the value plus tax within **180 days of the invoice**, pay back an amount equal to the ITC **with interest u/s 50**.
  - Re-avail it once you pay.
  - This doesn't apply to RCM supplies.
- **16(3):** if depreciation is claimed on the tax component of capital goods or plant & machinery, there is **no ITC** on that tax.
- **16(4) time limit:** **30 November** following the end of the FY of the invoice or debit note, or the date the annual return is filed, **whichever is earlier**.

**Blocked credits (sec 17(5)): book GST into the expense or asset cost**
- **(a) Motor vehicles** for carrying persons with **≤13 seats (incl. driver)** are blocked, except when used for:
  - further supply of such vehicles;
  - transport of passengers;
  - driving training.

  Goods vehicles are not caught by (a).
- **(aa) Vessels and aircraft:** blocked except for further supply, passenger transport, navigation/flying training, or **goods transport**.
- **(ab) General insurance, servicing, repair & maintenance** of the above are blocked. ITC is allowed if the vehicle is used for the permitted purposes, or if the recipient manufactures such vehicles or is their general insurer.
- **(b)(i) Blocked category:** food & beverages, outdoor catering, beauty treatment, health services, cosmetic & plastic surgery, leasing/renting/hiring of such vehicles (rent-a-cab), life insurance, health insurance.
  - Allowed if used for an outward taxable supply of the **same category**, or as part of a taxable composite or mixed supply.
- **(b)(ii) Club and health & fitness centre membership:** blocked.
- **(b)(iii) Travel benefits to employees on vacation** (leave or home travel concession): blocked.
- **Proviso to (b):** ITC is allowed where it is **obligatory for the employer** to provide the item to employees under any law.
- **(c) Works contract** for construction of immovable property (other than **plant and machinery**): blocked, except when it is an input service for a further works contract.
- **(d) Goods or services for construction of immovable property on own account**: blocked, even when used in business (except plant and machinery).
  - **"Construction"** includes reconstruction, renovation, additions, alterations or repairs, **to the extent capitalised**.
  - **Explanation 2** (Finance Act 2025, w.e.f. 1-10-2025, deemed from 1-7-2017): "plant or machinery" means **"plant and machinery"**. This overrides the Safari Retreats reading.
- **"Plant and machinery"** = apparatus, equipment and machinery fixed to earth by foundation or structural support, used for outward supplies, including those foundations. It **excludes** land, buildings and other civil structures, telecom towers, and pipelines outside the factory premises.
- **(e)** Supplies on which tax was paid under **composition (sec 10)**.
- **(f)** Goods or services received by a **non-resident taxable person** (except goods imported by them).
- **(fa)** Goods or services used for **CSR obligations** (sec 135, Companies Act). Inserted w.e.f. 1-10-2023.
- **(g)** Goods or services for **personal consumption**.
- **(h)** Goods **lost, stolen, destroyed, written off, or disposed of as gift or free samples**.
- **(i)** Tax paid under **sec 74** (fraud cases) **for periods up to FY 2023-24**.
  - Tax paid on detention or seizure (sec 129/130) is **no longer** in this list.

**Apportionment (sec 17(1)–(4))**
- **Business + non-business use:** take credit only for the business portion.
- **Taxable + exempt supplies:** take credit only for the taxable portion (incl. zero-rated). Use **Rule 42/43** for the calculation.
  - "Exempt supply" here includes RCM supplies, transactions in securities, sale of land and (sometimes) sale of building.
  - Schedule III items are excluded from it, except para 5 and the prescribed para 8(a) items.
- **Banks and NBFCs** (deposits, loans, advances) may instead take **50% of eligible ITC** every month. The rest lapses. The option can't be withdrawn during the FY, and the 50% limit doesn't apply to supplies between registrations with the same PAN.

**Rule 42 calculation: inputs and input services (CGST Rules, read on taxinformation.cbic.gov.in 2026-12-12)**

Do this for every tax period (month), **separately for CGST, SGST/UTGST and IGST**.

| Step | Symbol | What it is |
|---|---|---|
| a | **T** | Total input tax on inputs and input services in the period |
| b | **T1** | ITC on items used **exclusively for non-business** purposes |
| c | **T2** | ITC on items used **exclusively for exempt supplies** |
| d | **T3** | ITC **blocked u/s 17(5)** |
| e | **C1 = T − (T1+T2+T3)** | Credited to the electronic credit ledger |
| f | **T4** | ITC on items used **exclusively for taxable supplies** (incl. zero-rated) |
| h | **C2 = C1 − T4** | **Common credit** |
| i | **D1 = (E ÷ F) × C2** | Common credit attributable to exempt supplies |
| j | **D2 = 5% × C2** | Non-business share. Applies **only if common items are also used for non-business purposes** |
| k | **C3 = C2 − (D1+D2)** | Eligible common credit |
| m | **Reverse D1 + D2** | In **GSTR-3B** (or DRC-03) |

**Definitions and filing**
- **E** = aggregate value of **exempt supplies** in the period. **F** = **total turnover in the State** in the period. Both exclude central excise on petroleum/tobacco, and State VAT or excise on liquor or petroleum.
- **No turnover this period:** use E and F of the last period that had turnover.
- **T1, T2, T3 and T4** are declared at summary level in GSTR-3B. If the non-business or exempt part of a common invoice can be identified **at invoice level**, put it in T1 or T2, and the rest in T4.

**Annual true-up (Rule 42(2))**
- Recompute D1 and D2 for the **whole FY** before the due date of the **September return** of the next FY.
- **Final figure higher than the monthly total:** reverse the excess by September, **with interest u/s 50 from 1 April** of the next FY.
- **Final figure lower:** re-claim the difference by the September return.

**What counts as exempt supply (E) – CGST sec 17(3) + Rule 43 Explanation 1**
- **Includes:** RCM supplies on which the recipient pays tax, transactions in securities, sale of land, and sale of building (subject to Sch II para 5(b)).
- **Excludes:**
  - Schedule III items, except para 5 (land/building) and the prescribed para 8(a) items (duty-free arrival shops);
  - **interest or discount** on deposits, loans and advances (except for banks and NBFCs);
  - sale of Duty Credit Scrips.
- **Real estate (Sch II para 5(b)) projects:** separate carpet-area E/F rules apply (Rule 42(3)–(6)). Not covered here.

**Worked example (one month, IGST only)**
- Inputs: T = ₹1,00,000; T1 (personal) = ₹5,000; T2 (exempt-only) = ₹10,000; T3 (blocked, e.g. car repair) = ₹8,000.
- C1 = 1,00,000 − 23,000 = **₹77,000**. T4 (taxable-only) = ₹40,000, so C2 = **₹37,000**.
- Turnover: exempt E = ₹20 lakh, total F = ₹1 crore, so E/F = 0.20 and D1 = **₹7,400**.
- Common items are partly used personally, so D2 = 5% × 37,000 = **₹1,850**.
- C3 = 37,000 − 9,250 = **₹27,750**. **Reverse ₹9,250** in GSTR-3B (Table 4(B)(1)).

**Rule 43 calculation: capital goods**
- **(a) Exclusively non-business or exempt:** declare in GSTR-3B; **no credit**.
- **(b) Exclusively taxable** (incl. zero-rated): full credit.
- **(c) Common capital goods:** the invoice tax **A** is credited in full upfront. Useful life = **5 years from the invoice date**.
  - If a capital good moves from (a) to (c) later, credit A, but add the ineligible portion **Tie = 5 percentage points per quarter (or part) of A** to output tax in that period.
- **(d) Tc** = sum of A for all common capital goods still within their 5-year life.
- **(e) Tm = Tc ÷ 60** = the common credit for the month.
- **(g) Te = (E ÷ F) × Tm** = the exempt share.
  - The notified text says "× Tr", but clause (f), which defined Tr, has been omitted. In practice Tm is used.
  - E and F are as in Rule 42.
- **(h) Te is added to output tax liability every month** of the useful life, **with interest** (as the rule's text says). Compute it separately for CGST, SGST and IGST and declare it in GSTR-3B.
- **Example:** common machine with ITC ₹1,80,000 → Tm = ₹3,000 per month; with E/F = 0.20, Te = **₹600 per month** added to liability, for 60 months.

**In Tally**
- **Booking reversals:** record the Rule 42/43 reversals with a Journal using *Stat Adjustment* (Ctrl+J): Nature = **Reversal of Input Tax Credit** / ITC under Rule 42 or 43, debiting the expense and crediting the GST ledgers.
- **Inputs for the formula:** take E and F from the GSTR-3B / GSTR-1 turnover figures in Tally (exempt, nil-rated, non-GST and taxable outward).

**Other reversals and cases**
- **Common credit:** when the business also makes **exempt / nil-rated / non-business** supplies, reverse the proportionate common ITC (Rule 42 for inputs and services, Rule 43 for capital goods).
- **Purchases from unregistered or composition suppliers:** the invoice carries no GST, so there is no ITC (unless RCM applies).
- **Wrong GST type:** a supplier charged IGST instead of CGST+SGST (or the other way round). This depends on place of supply: flag it, don't claim blindly.

**Reverse charge (RCM): recipient pays the GST in cash, then takes ITC (if not blocked)**
*(The RCM list for services is Notification 13/2017-Central Tax (Rate) as amended. **09/2024** (in force 10-Oct-2024) and **07/2025** (16-Jan-2025, 55th Council) were downloaded from CBIC and read on 2026-12-12. 09/2024 says the amendment before it was 14/2023; 07/2025 says the one before it was 09/2024. No amendment after 07/2025 was found, but the full list on the portal could not be pulled, so check for newer ones before relying on this.)*
- **Legal services** by an advocate or firm of advocates, to a business entity.
- **GTA freight**, when the GTA hasn't opted for forward charge at 12%/18%.
- **Security services** by a non-body-corporate, to a registered person (some exclusions).
- **Sponsorship** services to a body corporate or partnership firm, **only when the sponsor (supplier) is not a body corporate**. This is Sr. 4, as amended by 07/2025. If a company provides the sponsorship, it charges GST itself (forward charge).
- **Director's services** (sitting fees, commission) to the company.
- **Renting of a residential dwelling** to a registered person.
- **Renting of any property other than a residential dwelling** (commercial property) by an **unregistered** person to a **registered** person. This is Sr. 5AB: inserted by 09/2024 **w.e.f. 10-Oct-2024**. From 07/2025, a recipient under the **composition levy** is excluded.
- **Insurance-agent and recovery-agent services**, and **import of services**.
- In Tally, set the party/ledger to *Is reverse charge applicable = Yes*, then use Stat Payment (Ctrl+F) and the RCM liability/ITC journals.

## T3 TDS: deduct or not, and how much
**⚠️ New law:** the **Income-tax Act, 2025 applies from 1-Apr-2026** (FY 2026-27 onwards).
- TDS on salary → **sec 392**; all other TDS → **sec 393** (table entries); TCS → **sec 394**.
- Old 1961 section numbers (194C, 194J …) are still used colloquially. Payments credited or paid **before 1-Apr-2026** stay under the 1961 Act.
- Rates and thresholds were **largely carried over**. Verify the specific item in the sec 393 table / CBDT notification, and check that the Tally release maps the new section codes, before filing.

- **Verified on the official site (2026-12-12):** the table below was checked against the bare text of sec 393 on incometaxindia.gov.in (/w/section-393-6, page updated 26-Oct-2026). Item numbers are those of the new Act.

**Sec 393(1): payments to residents (the common ones)**

| Payment | New Act item | Old sec | Payer | Rate | Threshold |
|---|---|---|---|---|---|
| Contract work (incl. supply of labour) | 393(1) Sl 6(i) | 194C | Designated person | 1% individual/HUF contractor, 2% others | ₹30,000 single sum, or ₹1,00,000 aggregate in the tax year |
| Professional fees, director fees/commission (non-salary), royalty | 393(1) Sl 6(iii) | 194J | Specified person | 10% | ₹50,000 (director fees: Nil) |
| Technical services (not professional), call-centre payee, film royalty | 393(1) Sl 6(iii) | 194J | Specified person | 2% | ₹50,000 |
| Rent: land, building (incl. factory), furniture, fittings | 393(1) Sl 2(ii)(b) | 194-I | Specified person | 10% | ₹50,000 per month or part month |
| Rent: plant, machinery, equipment | 393(1) Sl 2(ii)(a) | 194-I | Specified person | 2% | ₹50,000 per month or part month |
| Rent paid by others (non-specified individual/HUF) | 393(1) Sl 2(i) | 194-IB | Person other than specified person | 2% | ₹50,000 per month. Deduct in the last month of the year or tenancy. |
| Commission / brokerage (not insurance) | 393(1) Sl 1(ii) | 194H | Specified person | 2% | ₹20,000 |
| Insurance commission | 393(1) Sl 1(i) | 194D | Any person | Rates in force | ₹20,000 |
| Interest (not on securities), non-bank payer | 393(1) Sl 5(iii) | 194A | Specified person | Rates in force (10%) | ₹10,000 |
| Interest by bank / co-op bank / post office | 393(1) Sl 5(ii) | 194A | Bank | Rates in force | ₹50,000 (₹1,00,000 senior citizen) |
| Contract, professional or commission paid by individual/HUF not covered above | 393(1) Sl 6(ii) | 194M | Individual/HUF | 2% | ₹50 lakh |
| Purchase of goods | 393(1) Sl 8(ii) | 194Q | Buyer (as defined) | 0.1% on the amount **above ₹50 lakh** | Not applicable if another TDS/TCS provision applies |
| Business perquisite / benefit | 393(1) Sl 8(iv) | 194R | Specified person | 10% | ₹20,000 |
| Immovable property (not agricultural land) | 393(1) Sl 3(i) | 194-IA | Any buyer | 1% of consideration or stamp-duty value, **whichever is higher** | ≥ ₹50 lakh |
| Dividend | 393(1) Sl 7 | 194 | Domestic company | 10% | Nil (individual by non-cash ≤ ₹10,000 exempt) |
| Partner's salary, remuneration, commission, bonus, interest | 393(3) Sl 7 | 194T | Firm | 10% | ₹20,000 |
| Cash withdrawal from bank | 393(3) Sl 5 | 194N | Bank | 2% | above ₹1 cr (co-op society ₹3 cr) |

**Rules from the same section**
- **Contract work for a product made to order** (work in sec 402(47)(e)): TDS is on the **invoice value excluding material**, if the material is shown separately. Otherwise it is on the whole invoice.
- **No TDS on transporters:** payments to a transporter (plying, hiring or leasing goods carriages) who owns **≤10 goods carriages** and gives a declaration with PAN carry no contract TDS. The payer must report it.
- **Personal payments:** an individual/HUF paying contract or professional fees **exclusively for personal purposes** deducts no TDS.
- **No TDS to** the Government, RBI, tax-exempt central corporations, or mutual funds (393(5)).
- **Nil-tax declarations (15G/15H-type), sec 393(6):** apply to interest, rent (Sl 2(ii)), dividend, insurance commission and units. They do **not** apply to contract or professional payments.
- **Credit to a "suspense" or any other account** counts as credit to the payee (393(11)).
- **Net-of-tax agreements** (payer bears the tax): gross up the income (393(10)).
- **Definitions (sec 402, Income-tax Act 2025, read on incometaxindia.gov.in /w/section-402-6 on 2026-12-12):**
  - **"Specified person" (402(37))** is the payer for commission (Sl 1(ii)), rent (Sl 2(ii)), interest (Sl 5(iii)), professional/technical (Sl 6(iii)) and business perquisite (Sl 8(iv)). It means:
    - (a) **any person other than an individual/HUF**: company, firm, LLP, AOP/BOI, trust, society, co-op and so on, **always**; or
    - (b) an **individual/HUF** whose **turnover / gross receipts in the preceding tax year exceeded ₹1 crore (business) or ₹50 lakh (profession)**.
  - **"Designated person" (402(11))** is the payer for contract work (Sl 6(i)). It covers:
    - Central/State Government, local authority, statutory corporation, **company**, **co-operative society**, housing/development authority, **registered society**, **trust**, university, foreign government or enterprise, **firm**;
    - and an **individual/HUF/AOP/BOI** not covered above whose preceding-year turnover exceeded **₹1 crore (business) / ₹50 lakh (profession)**.
  - **⚠️ Change from the 1961 Act.** The test is now **turnover-based (₹1 cr / ₹50 lakh)**. The old "accounts audited u/s 44AB" wording is gone.
    - Example: a trader with ₹3 cr turnover is not liable to tax audit (₹10 cr digital limit), but **must deduct TDS** in FY 2026-27.
  - **"Buyer" for 194Q-type TDS (Sl 8(ii)):** a person whose **business turnover exceeded ₹10 crore in the preceding tax year**, except persons the Government notifies.
  - **"Work" (402(47)) for contract TDS** includes:
    - advertising; broadcasting/telecasting (incl. programme production); carriage of goods or passengers other than by railways; catering;
    - manufacturing or supplying a product to the customer's specification **using material bought from that customer or its associate**. It **excludes** the case where the material is bought from someone else (that is a plain sale, so no contract TDS) and professional/technical fees;
    - **supply of manpower** to work under the payer's supervision, control or direction.
  - **"Contract"** includes sub-contract.

**General rules**
- **Who must deduct (FY 2026-27 onwards):** companies, firms, LLPs, trusts, societies, co-ops and AOPs always. **Individuals/HUFs** only when their **preceding-year turnover was above ₹1 crore (business) / ₹50 lakh (profession)**; see the definitions above (402(37), 402(11)). Below that, only property (Sl 3(i)), rent (Sl 2(i)), and contract/professional fees above ₹50 lakh (Sl 6(ii)) apply to them.
  - For payments **up to 31-Mar-2026** the 1961 Act applies, where the test was "accounts audited u/s 44AB in the preceding FY".
  - **In Tally:** read the client's previous-year turnover from its P&L before deciding.
- **No PAN:** the higher of **20%** or the normal rate (old sec 206AA). Sec 206AB (non-filers) was **omitted from 1-Apr-2025**.
- **Lower or nil deduction:**
  - The payee gives a certificate from the AO (old sec 197): apply that rate up to the certificate's limit and period.
  - Form 15G/15H (old 197A) is for interest and similar income, not for contractor or professional payments.
- **GST shown separately on the invoice:** TDS is on the **value excluding GST** (CBDT Circular 23/2017).
- **When to deduct:** at **credit or payment, whichever is earlier**. A provision at year end also counts as credit.
- **Deposit dates:**
  - By the **7th of the next month**.
  - For March deductions, by **30 April**.
  - Government deductors: same day (through a book entry).
- **Interest on default:** 1% per month for not deducting, 1.5% per month for deducting but not depositing.
- **Returns:** Form 26Q (resident non-salary), 24Q (salary), 27Q (non-resident) are quarterly. Then issue Form 16A / 16 certificates. (Form numbers may be renamed under the 2025 Act; check.)
- **TDS in Tally:**
  - Set the party's **Deductee type** and **PAN**.
  - Set up the expense ledger with **TDS applicable + Nature of Payment**.
  - In the purchase/journal voucher, the TDS ledger is calculated automatically. Ctrl+I shows the TDS tax analysis.
  - Pay with Stat Payment (Ctrl+F); reconcile challans; export 26Q.
- **Threshold tracking:** before deciding "no TDS", check the **party's year-to-date total** in Tally (ledger vouchers / TDS outstanding), not just the current bill.

**Ask the user when unclear**
- Is the car or vehicle used in the business, or personal?
- Is the payment a contract (194C) or a professional/technical service (194J)?
- Has the payee given a lower-deduction certificate?
- For an individual/HUF deductor: was last year's turnover above ₹1 cr (business) / ₹50 lakh (profession)?
- Is the rent for land/building or for machinery?
- Is the expense for the business or personal (ITC + disallowance)?

## T4 Pulling data from Tally by XML (keep requests light)
Used for any report or return working (e.g. the GSTR-9/9C working).

- **What hangs Tally.** All of these can hang it for 10+ minutes on a company with many years of data:
  - a Ledger collection with `ClosingBalance` / `OpeningBalance`;
  - a `$_PrimaryGroup` fetch;
  - one all-year Voucher collection with a formula FILTER.
- **If Tally stops responding:** don't keep firing requests, because each timed-out call stays queued. Ask the user to restart Tally (don't kill a Tally the user opened).
- **Vouchers:** pull them **month by month** with a Voucher collection.
  - Put `<SVFROMDATE TYPE="Date">20250401</SVFROMDATE><SVTODATE TYPE="Date">20250430</SVTODATE>` in STATICVARIABLES. Without `TYPE="Date"`, Tally ignores the dates and returns the current period.
  - Fetch only the fields you need: Date, VoucherTypeName, VoucherNumber, Reference, PartyLedgerName, PartyGSTIN, Narration, IsCancelled, IsOptional, AllLedgerEntries.LedgerName/Amount, AllInventoryEntries.StockItemName/Amount/GSTHSNName.
  - Each month takes under a second.
- **Day Book export** (`REPORTNAME Day Book`) ignored the date variables and returned only the current date's vouchers. Don't use it for a whole year.
- **Ledger masters:** use a light fetch (Name, Parent, GSTDutyHead, LedStateName).
  - **The GSTIN is often only in `LedGSTRegDetails`** (`LEDGSTREGDETAILS.LIST/GSTIN`), not in `PartyGSTIN`.
  - Groups: fetch Name and Parent, then walk up the tree yourself to find the top group under Primary.
- **Parsing:**
  - Strip namespace prefixes (`<UDF:...>`) and invalid control characters (`&#4;` etc.) before parsing the XML.
  - In Tally XML, **a negative amount = Debit, a positive amount = Credit**.

**Tooling notes**
- **Excel COM from PowerShell:** variable names are case-insensitive, so `$S` (data) and `$s` (sheet) are the *same* variable. Use distinct names.
- **Writing values:** write each block as one `object[,]` through `Range.Value2`. Pass dates as `ToOADate()`, then set `NumberFormat`.

> T2 and T3 summarise the law as understood in Dec 2026. Rates, thresholds and the Income-tax Act 2025 numbering must be rechecked (CBDT/CBIC notifications) before filing returns. The user makes the final call.
