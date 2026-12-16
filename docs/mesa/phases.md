# Phased plan (DRAFT, awaiting approval)

All times IST. The US market opens at 8 pm and closes at 2:30 am.

| Phase | Delivers (must-have no.) | Done when | Live at | If it breaks | Time box | Status |
|---|---|---|---|---|---|---|
| 0 Skeleton | A public page and a cloud run that reads Alpaca, news, SEC and Gmail (1) | The page opens on a phone without login; one cloud run saves a record; each connection shows pass or fail | GitHub Pages and Actions | Keep the plain page up; fix one connection at a time | Sat 12 night to Sun 13, 1 pm | Not started |
| 1 Trading core | News to reason to limits to order to sale, with every detail saved (2, 3, 4, 5, 7) | Tests pass on replayed news: every limit, no double buys, sales on time; Alpaca accepts then cancels one test order; a plain trade list shows on the page | Same | Buying switched off; sales still run | Sun 13, 1 pm to 10 pm | Not started |
| 2 Karthik's email | Rule changes, stop, unclear emails, strangers' emails, daily report, alerts, AI spending cap (6, 9, 11) | Test emails of each kind do the right thing; the report arrives, including a quiet-day one | Same | Buying pauses; report says why | Mon 14, 9 am to 4 pm | Not started |
| 3 Go live | Real paper trading, watched (all core) | First news-backed trade appears in Alpaca, on the page and in our records, and all three agree | Same | Turn off buying, keep sales | Mon 14, 4 pm to first trades | Not started |
| 4 Dashboard | Three views to DESIGN.md with real records, plus bad-day states (10) | playwright-qa, Impeccable and DESIGN.md checks pass; figures match Alpaca | Same | The plain trade list stays as the fallback | Tue 15 | Not started |
| 5 Learn and submit | Source trust (8), README, security audit, submission (all) | Trust moves after a closed trade; audit findings fixed; links open in a private window; a second person has checked it | Same | Return to the last working version | Wed 16, by 8 pm | Not started |

**Core cut line:** Mon 14 Dec, 4 pm. After it, only fixes to the trading core.
**Freeze:** Wed 16 Dec, 2 pm. After it, only bug fixes. The usual 48-hour freeze does not fit this deadline.
**Cut first if late:** skipped-news list, source-trust picture, Mr Anand's worst-trade picture. Their records are still saved from the first trade.
**Never cut:** limits, sales on time, reasons and links, Karthik's email changes, daily report, a page that opens.

Markets are closed on Sunday, so the first real fills cannot happen before Monday 8 pm. Sunday's proof is replayed news and an order that is accepted and cancelled.

## Log
- 12 Dec: plan drafted.
