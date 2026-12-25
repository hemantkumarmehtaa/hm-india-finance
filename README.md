# HM India Finance (for Tally users)

> For educational purposes only. Not professional advice. See the disclaimer below.

Helps accountants and Chartered Accountants in India turn Tally data into draft accounts and working papers.

## What it does
- Builds an Excel workbook from a Trial Balance: Balance Sheet, P&L, notes, ratios, variance flags, cash flow draft and a list of possible missing entries. Line order for companies (Schedule III), LLPs, firms, proprietors and not-for-profits.
- Prepares vouchers from bank statements and invoices, with GST input tax credit and TDS treatment marked, for you to approve.
- Answers everyday TallyPrime questions: shortcuts, ledger groups, voucher choice, GST and TDS set-up, bank reconciliation, year end and backup.
- Explains advanced TallyPrime features: cost centres, budgets, manufacturing, job work, foreign currency, e-invoice, user control and more.
- Guides reconciliations, provisions, month-end close, and IFC / CARO audit working papers.

## Try it
- "Is trial balance se FY 2025-26 ki Balance Sheet aur P&L bana do"
- "Check ITC and TDS on these purchase invoices"
- "Prepare a month-end close checklist for a trading firm"

## What it runs and where data goes
The plugin contains only written instructions. It has no scripts, no server and no hooks, and sends no data on its own. Claude builds the Excel file in your own session, using the spreadsheet tools available there. If you ask Claude to work with a running TallyPrime, Claude may use Tally's local XML port on your own computer, and imports only after you approve.

**Sharing a suggestion (optional).** If you teach Claude a method that could help others, it may ask you once, Yes or No, whether to share it with the author. On Yes it gives you a link to this repository's public issue page on github.com, with a short note filled in and client details removed. You check it and submit it yourself. Nothing is sent without that. Suggestions are reviewed before anything changes in the plugin.

See the [Privacy policy](PRIVACY.md).

## Disclaimer
**For educational purposes only.** This plugin is meant for learning and practice. It is not meant to be relied on for actual filings, audits, client work or decisions without independent checking by a qualified professional.

**No responsibility.** You use this plugin entirely at your own risk. To the fullest extent the law allows, the author and contributors accept no responsibility or liability for any error, omission, outdated rule, wrong entry, tax, interest, penalty, notice, loss or claim arising from its use.

**केवल शैक्षिक उद्देश्य के लिए।** यह plugin सीखने और अभ्यास के लिए है। असली filing, audit, client के काम या किसी निर्णय के लिए, योग्य professional की स्वतंत्र जाँच के बिना, इस पर निर्भर न रहें।

**कोई ज़िम्मेदारी नहीं।** इस plugin का उपयोग पूरी तरह आपके अपने जोखिम पर है। कानून जहाँ तक अनुमति देता है, किसी भी गलती, पुराने नियम, गलत entry, tax, ब्याज, penalty, notice, नुकसान या दावे के लिए लेखक की कोई ज़िम्मेदारी नहीं होगी।

- **Tax rules change often.** The tax notes were written in December 2026 and may be out of date. Check current rates, thresholds and due dates on official sites before acting.
- **Drafts, not advice.** Outputs are not tax, legal, accounting or audit advice. A qualified professional must review them before posting, signing or filing.
- **AI can make mistakes.** Check every figure against your records. You are responsible for your books and filings.
- **No warranty.** Free and "as is".
- **Independent.** Not affiliated with or endorsed by ICAI, any government department, Tally Solutions or Anthropic. Tally and TallyPrime are trademarks of their owner.

Read the full [Disclaimer](DISCLAIMER.md).

## Support
Open an issue on this GitHub repository. Do not post client data in issues.

## Credits
`Finance_Notes.md` is adapted from Anthropic's finance plugin, licensed under Apache-2.0, and changed for Indian practice. This plugin is released under Apache-2.0.
