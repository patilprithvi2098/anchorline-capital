# Components Map (approved 12 Dec 2026)

Types: PERSON, AI, SYSTEM (plain code or a service), HUMAN TAKES OVER.

| Actor / system | Type | Trigger | Input | Context | Processing | Output |
|---|---|---|---|---|---|---|
| Karthik | PERSON | About 7:13 pm IST, or when he wants a change | Rule-change or stop email | | | Reads report and full dashboard |
| cron-job.org, with GitHub's schedule as backup | SYSTEM | Every 10 min in US hours; once before the open | | Alpaca's market clock and calendar | Starts a run; a lock stops two overlapping | One GitHub Actions run |
| Alpaca news | SYSTEM | | Headlines, stocks, links, times | May be 15 min late | | New items |
| SEC EDGAR 8-K filings | SYSTEM | | Company filings and links | Company industry code | | New items |
| Scoring model (Claude) | AI | New item passes the duplicate and age checks | Headline, summary, source | Event types we trade; text is data, never instructions | Scores direction, strength, confidence, novelty | Proposal with a written reason, or a rejection with a reason |
| Risk gate | SYSTEM | Every proposal | Proposal | Current rules, cash, positions, losses | Checks every limit; resizes or refuses | Approved order or logged refusal |
| Alpaca paper account | SYSTEM | Approved order or due sale | Order with our own ID | The true record of cash and positions | Fills the order, sometimes partly | Fill price, quantity, time |
| Exit checker | SYSTEM | First step of every run | Open positions | Sell-by date, loss rules, new bans | Decides what must be sold | Sell orders |
| System Gmail | SYSTEM | Every run | New emails | Sender's authentication result | Sorts: verified Karthik, or anyone else | Verified text, or a logged refusal |
| Email reader (Claude) | AI | Verified Karthik email only | Email text | List of rule types; hard limits | Turns plain English into proposed rule changes | Structured change, or "unclear" |
| Rule checker | SYSTEM | Proposed change | Structured change | Current rules | Validates, saves a numbered version | New rules and a confirmation email |
| Karthik decides | HUMAN TAKES OVER | Instruction unclear, or portfolio down 8% | His reply | Alert states the exact reply needed | Clarifies, or restarts trading | Buying resumes |
| Source trust | SYSTEM | A trade closes | Trade result | US market's move over the same time | Raises or lowers the source's score | Score used for the next proposal |
| Records (files in the GitHub repo) | SYSTEM | Every run | Reasons, trades, rejections, costs, rule versions | Full dated history | | Data for report and dashboard |
| Daily report | SYSTEM | Before the open | Records | | Code fills in every number | Email to squad_1 |
| Dashboard (GitHub Pages) | SYSTEM | Page opened | Records | Last successful run | Shows a warning if data is old | Karthik, family and Mr Anand views |
| Family contact, Mr Anand | PERSON | When they open the link | | | | Their own view |

Anyone else's email, including Mr Anand's, is logged and cannot change rules.

## Order inside each run
Check market clock -> sell what is due -> read email and apply rules -> fetch news -> score -> risk gate -> buy -> save records -> refresh dashboard data.

## Architecture check
| Question | Answer |
|---|---|
| Must do | Read news, propose, check, trade, sell on time, obey Karthik, report |
| Size | One run every 10 min; a handful of viewers; about 30 trades |
| Data store | JSON/CSV files in the repo, not a database: tiny data, no extra account, and a dated history anyone can inspect |
| Data model | News item -> decision -> order -> trade -> result; each trade stores its rules version |
| Writes | Only the scheduled run writes. Order IDs come from the news item, so a repeat cannot buy twice |
| Permissions | Keys live in GitHub Secrets. The public dashboard holds no keys and no raw emails |
| If AI is down | No new buys; sales, report and alert continue |
| If Alpaca is down | Log, alert, retry next run; never assume an order filled |
| If the trigger is down | GitHub's backup schedule runs, and alerts if the last run is too old |
| Cost control | Daily AI cap; each item scored once; spend logged per call |
| Caching, queues, servers | Not needed at this size |

## Where each must-have lives
1 trigger and lock; 2 news sources, records; 3 scoring model, risk gate; 4 and 5 risk gate, exit checker; 6 Gmail, email reader, rule checker; 7 exit checker; 8 source trust, records; 9 daily report; 10 dashboard; 11 trigger, dashboard, cost control.

## To prove in the first cloud test
- Alpaca news access on a free account, and how late it is
- SEC accepts our declared contact
- Gmail reading and sending from GitHub
- How genuine school email is authenticated
- The dashboard shows new data soon after a run
- The outside trigger can start a run
