# Stage 1: Nine Checks (passed 12 Dec 2026; check 03 still to be resolved)

| # | Check | Answer | Why |
|---|---|---|---|
| 01 | Problem real? | YES | Anchorline's analyst spends two hours before every US open reading announcements, filings and economic news. |
| 02 | Workflow repeated? | YES | Every US trading day, before the open. |
| 03 | Input available? | UNCERTAIN | Alpaca news needs account keys, so untested. SEC filings refused our undeclared test request; the SEC wants a contact address. |
| 04 | Output valuable? | YES | Placed trades, saved reasons and a daily email, not "insights". |
| 05 | Impact measurable? | YES | Return vs the US market over the same dates; rule breaches; completed trades. The analyst's past returns are not given. |
| 08 | ROI worth it? | YES, for a paper pilot | About 10 analyst hours a week against a small AI bill, logged daily. One week does not justify real money. |
| 06 | Failure risk OK? | YES, only with code limits | At a 10% cap, one stock going to zero costs about 10%. Without the cap it could cost everything. |
| 07 | Judgment protected? | NO overnight, by design | The committee requires no human. Human control sits at the rules: Karthik changes them by email. |
| 09 | Owner clear? | YES | Karthik owns the rules; the committee judges the pilot; the project team owns the system. |

**Verdict:** build, once check 03 is resolved.

**Killed idea:** "Put everything into the hottest stock" (Mr Anand) fails check 06.

## Evidence gathered 12 Dec 2026
- SEC filings feed: returned an "Undeclared Automated Tool" page.
- Alpaca news: 401 without keys. Docs: without real-time access, results default to at least 15 minutes old.
- pg27.mesaschool.co: Google mail; DMARC policy is p=none, so forged mail is not necessarily blocked. Our system must check authentication itself.

## Why no human overnight is safe (user's answer)
It is a $100,000 paper account, not the families' real savings, and code puts hard limits on what one wrong decision can cost. Human control remains through Karthik's rules, the position cap, the cash limits, and the ability to change or stop the system.

Requirement this creates: a verified "stop trading" email from Karthik must work.
