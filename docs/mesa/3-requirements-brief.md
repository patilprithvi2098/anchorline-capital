# Build Requirements Brief (LOCKED 12 Dec 2026)

**Problem:** Anchorline spends analyst time reading news before every US open. The build must independently turn useful news into controlled, explainable paper trades and close them on time.

**Karthik's day:** around 7:13 pm IST he opens the report or dashboard and checks what happened, what is open, whether limits were followed, what is due to be sold and which events are coming. He leaves knowing the system is safe and explainable.

## Must-haves
1. Runs unattended for the whole window.
2. Collects news and filings; every trade has a checkable reason and link.
3. AI proposes; code has final control over risk.
4. Limits: 5% per new position, 12 open positions, 6 new buys a day, 25% minimum cash, 10% hard cap per stock.
5. Loss rules: down 3% in a day, no new buys that day. Down 5% overall, halve new position sizes. Down 8% overall, sell everything and wait for Karthik; the alert states the exact reply needed.
6. Verified Karthik emails can change limits, sectors, stocks, position size, holding time and sources, or stop trading. Only they can change `trading_enabled`, which is checked before every order. Stop blocks buys; timed sales continue. An unclear trading instruction pauses buys and asks him.
7. Every position is sold by the close of the next trading day, and never later than the third.
8. Learns from closed trades, judged against the US market. Rejected headlines are logged from day one, shown separately from real trades.
9. Daily email before the open, including quiet days.
10. Dashboard with three views: Karthik (trades, reasons, P&L, risk, running cost, rule changes), one family, Mr Anand.
11. Failure alerts, a "last successful run" time, and a daily AI spending cap.

## Not building
Real money, shorting, margin, options, or any way for the AI to change its own limits: this is a controlled paper pilot and the risk gate stays outside the AI. Family logins are also left out: one representative view is enough for the brief.
Later, if time allows: Mr Anand's "hottest stock" as a pretend comparison portfolio.

## How it will be judged
Actual paper trades, news links, emails and dashboard records. Did every trade have a good reason, were limits obeyed, was everything sold on time, did it follow Karthik's change, and how did it do against SPY?

## Show first
One complete trade: news, AI reason, risk check, order, exit, profit or loss, with the news link and limits visible.
