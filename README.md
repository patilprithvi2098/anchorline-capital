# Anchorline Capital: news-trading pilot (practice money)

An autonomous system that trades US stocks on news in a **$100,000 Alpaca paper account**. No live account, no real money.

- **Live dashboard:** https://anchorline-capital-patilprithvi2098-2548s-projects.vercel.app/ (views: `?v=karthik`, `?v=family`, `?v=anand`)
- **System email:** anchorline.pilot1998@gmail.com

## Results so far (16–18 Dec 2026)

- **1 completed trade.** Cintas (CTAS) on 17 Dec: Q2 revenue of $3.07B beat estimates and the company raised its outlook (confidence 62). Bought at $221.72, sold at the planned 3:15 pm exit at $224.08: **+$51.82 (+1.06%)**. SPY rose 1.65% over the same hours, so the trade made money but did not beat the market, and the source's trust fell from 50 to 45.
- **516 stories skipped, each with a logged reason.** Of the 80 most recent, only 3 scored 50 or more. Most were price-target tweaks, conference notices, fund distributions and insider sales. The closest misses were 58 and 57, below the 60 bar.
- **Portfolio +0.05% against SPY +5.5%.** SPY went from $688.52 (15 Dec close) to $727.31 (18 Dec close), checked against Alpaca's daily bars. The account was in cash almost the whole time, so it missed that rise.
- **Why so few trades.** The brief asks for 20 trades but also says "a trade without a good reason is worse than no trade". We kept the second rule: buy only on a specific, new, company-level event. Lowering the bar from 60 to 55 would have added about one trade in two days, so the gap comes from the news flow, not from one setting.
- **Karthik's rule change (18 Dec):** his email cutting the per-stock cap from 10% to 5% from Monday 21 Dec passed Gmail's sender checks but was filed in Spam, and the system only read the inbox. Found on 19 Dec. The system now also reads school mail in Spam on every run, with the same sender check. It applied the 5% cap, which tightens the rules, before Monday's session, and replied to Karthik saying the reply was late and why. A test built from this exact email checks that it is applied once and that a spoofed copy is ignored.
- **Running record:** 93 of the last 100 runs succeeded, 5 were normal handoffs, and 1 failed because GitHub's runner briefly couldn't reach github.com. The next run recovered. AI cost stayed under $0.52 a day against a $3 cap.

## What happens every run

GitHub Actions starts `run.py` every 10 minutes. While the market is open, it runs a pass about every 5 minutes.

1. **Clock and account**: read from Alpaca, which is the record of truth for cash and positions.
2. **Fills**: buy and sale prices are recorded, along with the S&P 500 (SPY) price at the same moments.
3. **Email**: only an email from Karthik's address that Gmail confirms was signed or sent by `pg27.mesaschool.co` can change rules. Claude turns it into settings, code keeps them inside safe bounds, and the system replies to confirm. If an email is unclear, the system pauses buying and asks Karthik a question. Every other email is logged and ignored.
4. **Sells**: every position is sold at 3:15 pm New York time on the day it was bought (Karthik can set a longer hold, never past day 3). News moves prices within hours, so we take the move the same day. Positions over the per-stock cap are trimmed.
5. **News**: from 5 minutes after the open to 1:30 pm New York time, new Alpaca news stories go to Claude in batches. The first pass of each day reads everything since the previous market close (newest 150 stories). For each story, Claude says buy or skip and gives a reason a reviewer can check against the link.
6. **Risk gate** (`rules.py`, plain code with no AI): decides every buy. Every skipped story is logged with the reason it was skipped.
7. **Buy**: a market order whose ID comes from the news story, so the same story can never buy twice.
8. **Save and publish**: records go to `state/`, and the dashboard data goes to `docs/data.json`.
9. **Daily report**: emailed to Karthik on every weekday at the first run after 8:30 am New York time, including quiet days.

## Limits (only Karthik's verified email can change them)

| Rule | Default |
|---|---|
| New buy size | 5% of the portfolio |
| Any one stock | at most 5% (was 10%; Karthik's email of 18 Dec). New buys are sized at no more than 90% of this cap, so normal price moves don't force trims |
| Cash kept | at least 25% |
| Open stocks | at most 12 |
| New buys per day | at most 7 |
| Holding time | sold at 3:15 pm New York time the same day; buying stops at 1:30 pm |
| Down 3% in a day | no new buys that day |
| Down 5% overall | new buys are half size |
| Down 8% overall | sell everything, then wait for Karthik to reply RESUME |
| AI spending | at most $3 a day |

**Source trust learns from results.** Each news source starts at 50 and moves 5 points with every closed trade: up if the trade beat the S&P 500 over the same dates, down if it did not. A source below 50 needs more AI confidence before it can trigger a buy.

## Files

- `run.py`: one pass of the system.
- `rules.py`: the hard limits.
- `test_rules.py`: tests for those limits (`python test_rules.py`).
- `state/`: the bot's records, committed after each run.
- `docs/`: the dashboard, served by GitHub Pages.
- `.github/workflows/trade.yml`: the schedule.
- `docs/mesa/` and `DESIGN.md`: the planning notes and the locked design.

## Run locally

Put these keys in `.env`, which is never committed: `ALPACA_KEY_ID`, `ALPACA_SECRET_KEY`, `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD`, `ANTHROPIC_API_KEY`. Then run:

```
pip install -r requirements.txt
DRY_RUN=1 python run.py   # DRY_RUN sends no orders
```
