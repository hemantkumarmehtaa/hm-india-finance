# HM India Finance (for Tally users)

Helps accountants and Chartered Accountants in India turn Tally data into draft accounts and working papers.

## What it does
- Builds an Excel workbook from a Trial Balance: Balance Sheet, P&L, notes, ratios, variance flags, cash flow draft and a list of possible missing entries. Schedule III and ICAI LLP / non-corporate layouts.
- Prepares vouchers from bank statements and invoices, with GST input tax credit and TDS treatment marked, for you to approve.
- Guides reconciliations, provisions, month-end close, and IFC / CARO audit working papers.

## Try it
- "Is trial balance se FY 2025-26 ki Balance Sheet aur P&L bana do"
- "Check ITC and TDS on these purchase invoices"
- "Prepare a month-end close checklist for a trading firm"

## What it runs and where data goes
It includes one readable Python script, `skills/india-finance-tally/scripts/build_statements.py`. The script reads the Trial Balance file you give it and writes an Excel file. It needs the `openpyxl` package. It makes no network calls. The plugin has no server, no hooks, and collects or sends no data. If you ask Claude to work with a running TallyPrime, Claude may use Tally's local XML port on your own computer, and imports only after you approve.

## Limits
Outputs are drafts, not professional, tax or legal advice. A qualified professional must review them. Rates and rules change: check official sources. Tally and TallyPrime are trademarks of their owner. This project is independent and not affiliated with or endorsed by Tally Solutions, ICAI or Anthropic.

## Support
Open an issue on this GitHub repository. Do not post client data in issues.

## Credits
`Finance_Notes.md` is adapted from Anthropic's finance plugin, licensed under Apache-2.0, and changed for Indian practice. This plugin is released under Apache-2.0.
