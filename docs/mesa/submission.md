# Submission checklist (due Wed 16 Dec 2026, 11:59 pm IST)

## What to submit
| Item | Value | Checked |
|---|---|---|
| Live link | https://anchorline-capital-patilprithvi2098-2548s-projects.vercel.app/ | Opens logged out, all three views |
| Backup link | https://patilprithvi2098.github.io/anchorline-capital/ | Same page and records |
| GitHub repo | https://github.com/patilprithvi2098/anchorline-capital | Public (200) |
| System email | anchorline.pilot1998@gmail.com | Sends and receives |
| Paper key pair | Through the school's form only, never by email or chat | See step 1 below |

## Before you submit
1. **Make a new paper key pair.** Part of the old secret was printed in a local log.
   - In Alpaca, go to Paper Trading, then API Keys, and click Regenerate.
   - In Terminal, in the project folder, run these two commands. Each one asks for its value:
     `gh secret set ALPACA_KEY_ID` and `gh secret set ALPACA_SECRET_KEY`
   - Put the same new values in `.env`.
   - Submit the new pair through the school's form.
2. Open the live link in a private window and click Karthik, Family and Mr Anand.
3. After 8:00 pm IST, check that a trade appears in Alpaca and on the dashboard.
4. Ask the school to confirm the test window dates: 14–18 or 17–21 Dec.

## For the viva: one line each
- **Every buy has a reason a reviewer can check.** Each trade shows its reason and a link to the news story on the dashboard.
- **Code enforces the limits, not the AI.** The limits are in `rules.py`, tested by `test_rules.py`.
- **Every result is judged against the S&P 500.** The same S&P comparison is used for source trust, the dashboard and the daily report.
- **Selling the same day was decided before the first trade.** Selling the next day allowed at most 12 completed trades by Friday. The confidence bar was not lowered.
- **Only Karthik's verified email can change a rule.** It must come from his address and pass Gmail's check for pg27.mesaschool.co. Every change gets a confirmation reply.
