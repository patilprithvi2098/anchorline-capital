> Superseded in part by 3-requirements-brief.md: 12 positions, next-day selling, and the 3% / 5% / 8% loss rules.

# Stage 2: Five Pre-Build Decisions (draft, 12 Dec 2026)

## 1. Outcome
**End goal:** the committee can decide, on evidence, whether to continue, change or stop AI-assisted trading.
**Primary metric:** portfolio return minus the US market's return (SPY) over the same window. Start 0; target above 0. Not promised.
**Counts:** the submitted paper account, from the first session of the window to the last. **Does not count:** rehearsal trades.

## 2. Baseline
Analyst reads for two hours before each open, then decides. Past returns, trade count and written reasons are not in the brief, so there is no claim of beating the analyst on returns. Comparison is with the market.

## 3. Workflow change
News arrives -> AI scores it and proposes -> code checks limits -> order -> reason saved -> timed sale -> source trust updated -> email and dashboard.
Humans: Karthik changes rules or stops trading by verified email.

## 4. Measurement
Leading (after night 1): every order has a reason and a working link. Primary: return vs SPY at the end. Guardrails: zero limit breaches, every sale on time, daily running cost, every evening email sent.

## 5. Kill criterion
Down 3% in a day: no new buys that day. Down 5% from the start: sell everything, stop, tell Karthik. Only Karthik restarts it. Fallback: the analyst's manual process.

## Starting limits (recommendations, not from the brief)
5% per new position; at most 15 positions; at most 6 new buys a day; at least 25% cash. Brief's hard cap stays 10% per stock.
Capacity: 6 buys a day over the first four days = 24 possible completed trades, with everything sold by the final close.
