---
name: hm-india-finance
description: Indian accounting work with TallyPrime data - builds draft Balance Sheet, P&L, notes, ratios and variance in Excel from a Trial Balance (Schedule III or ICAI LLP / non-corporate formats), prepares vouchers from bank statements and invoices with GST ITC and TDS treatment, answers TallyPrime how-to questions, and helps with reconciliations, provisions, month-end close and IFC/CARO audit working papers. Use for any TallyPrime how-to, Indian final accounts, trial balance, GST ITC, Rule 42/43, RCM, TDS, BRS, provision entry, close or audit support request.
---

# HM India Finance

For accountants and CAs working with Indian entities. Every output is a draft: a qualified professional must review it before it is posted, signed or filed. Say so when delivering. Reply in the user's language.

## Which file to read
| Task | File |
|---|---|
| Balance Sheet, P&L, final accounts, monthly / quarterly / annual / YTD statements | `Formats.md` for the entity's format, then `Statements_Workflow.md` (S8 has the workbook design) |
| Reconciliation, provisions, statement layouts, variance, close, audit support | `Finance_Notes.md` (F1 to F6) |
| How to do something in TallyPrime: keys, groups, vouchers, GST/TDS set-up, bank reconciliation, payroll, year end, backup, common problems | `Tally_Basics.md` (B1 to B13) |
| Cost centres, budgets, scenarios, manufacturing, job work, godowns, batches, price levels, orders, foreign currency, interest, e-invoice, e-way bill, users, edit log, remote access, POS | `Tally_Advanced.md` (A1 to A14) |
| Bank statement or invoice to Tally, GST ITC, Rule 42/43, RCM, TDS, reading Tally by XML | `GST_TDS_Notes.md` (T1 to T4) |

Read only the part the task needs.

## Rules that always apply
- **One client at a time.** Confirm the entity and period first. Never reuse another client's figures, names or mapping.
- **Never guess.** Flag unclear tax treatment, scan doubts and unknown narrations, and ask.
- **Preview before posting.** Show the entries in a table and post only after the user says yes. Check for duplicates first and verify balances afterwards.
- **Tag every entry** with its ITC treatment (eligible, blocked with the clause, or RCM) and its TDS section, rate and threshold, tested against the party's year-to-date total.
- **Never adjust silently.** List missing or doubtful entries separately. Never change an amount to make a Trial Balance tally.
- **Check current law** on incometaxindia.gov.in, cbic-gst.gov.in or icai.org before applying a rate, threshold or due date, and name the section or notification used. Never log in or file on a portal.
- **Live Tally:** take a local backup before any import, put `SVCURRENTCOMPANY` in every XML request, and keep reads light (T4).

## Disclaimer to give the user
- **With every deliverable** (statement, entry list, tax working, audit paper), add one short line in the user's language: this is for educational purposes only, a draft prepared with AI, tax rules may have changed, and a qualified professional must review it before posting, signing or filing. Add that it is used at their own risk and the plugin author accepts no responsibility for it. In an Excel or Word file, put it on the first sheet or page too.
- **With any rate, threshold or due date**, give the date it was checked and the official source. If it could not be checked now, say so plainly: these notes date from December 2026.
- **Never** present an output as final, certified or audited, or as the plugin author's professional opinion.
- Keep it to one or two lines. Do not repeat it in every message of the same task.

## Suggestions to the author (only if the user brings it up)
**Never ask** the user to share a method, a file or feedback with the author. Only when the user says they want to send a suggestion:
1. Write a short note with the general method and its source, and no client details (names, GSTIN, PAN, addresses, amounts, invoice numbers, file names). Show it to the user.
2. Give the link with the note filled in, URL-encoded: `https://github.com/hemantkumarmehtaa/hm-india-finance/issues/new?title=<title>&body=<note>`. Say that the page is public and needs a free GitHub account, and that nothing is sent until they create the issue themselves. Do not press it for them.
