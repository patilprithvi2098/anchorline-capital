# DESIGN.md: Anchorline dashboard (LOCKED 12 Dec 2026)

Direction: round 5, charcoal, sand and blue. Reference: `mesa-previews/index.html?v=karthik&p=sand`. If this file and the preview differ, the preview wins for look and this file wins for rules.
Feel: a premium finance app. Each block is one short description and one picture that helps its reader decide.

## Colour tokens
```css
--grad:  linear-gradient(155deg,#2b2b28,#1e1e1c 50%,#171716); /* page */
--base:  #1e1e1c;
--ink:   #f6f0e4;  --muted: #c9beac;
--accent:#6d95ff;  --on: #10131c;      /* blue: gains, progress, selected */
--gain:  #9db9ff;                       /* blue as text */
--neg:   #e8a04c;  --loss: #f2b36b;     /* amber: losses and danger; second is text */
--card:  #d9cbb3;  --card-ink: #1e1e1c; /* sand: the one result card */
--us:    #1e1e1c;  --us-ink: #f6f0e4;  --mbar: #c2b194;
--panel: 7% of ink;  --raise: 11% of ink;  --line: 20% of ink;
```
- Define tokens and the values mixed from them on the same element, or the mixes come out empty.
- Sand appears once per screen, on the result. Amber only means loss, limit or failure.
- Contrast on the lightest panel (#383834): ink 10.4, muted 6.4, gain 6.1, loss 6.4. Ink on sand 10.5. Text on blue 6.5. Plain accent is 4.2 there, so use it for shapes only; blue text uses `--gain`.

## Type
Urbanist 500, 600, 700, with tabular figures. Sizes: 15, 17 (body), 20, 22 (headings), 40 (portfolio), 72 (result; 64 on phones). Bar labels 16, 13 on phones.

## Layout and shape
12 columns, 12px gaps (8 on phones). Panels: radius 24, padding 24 (16 sides on phones). Result card radius 20. Pill bars radius 28. No shadows, no borders on panels.
Left rail 104px; a top bar on phones. One column at 1100px and below. Phone below 640px. Outline icons, 1.8 stroke.

## Every view
Top line: status, "Practice money", "Last successful run". All figures come from Alpaca's records; our files add only reasons, sources, checks and costs.

| Status | When | Look |
|---|---|---|
| Running normally | Last run on time, buying on | Blue tick |
| Buying is paused | Loss limit, unclear email or Karthik's stop | Amber pause icon, with the reason |
| Not running | No successful run when one was due | Amber warning icon, with the time of the last one |

## Screens
**Karthik** decides: leave it running, change a rule, or stop it.
1. Portfolio value and one bar per trade, grouped Sold and Selling tonight. Scrolls sideways after about 9.
2. Result since Monday, difference from the US market, invested against cash. Change a rule and Stop trading open a ready-written email.
3. The tapped trade: news headline and link, price picture, then "Why did we buy it?" with reason, source and trust, size, exit.
4. Us against the US market (SPY, same dates).
5. How close are we to a stop: total loss (-5%, -8%), last night's loss (-3%), biggest stock against 10%.
6. Trades done out of 20.
7. What your last email changed: what he asked, what we understood, what it did. Paraphrase his email; never publish its text.
8. Running cost each day against the daily limit.
9. One tap away: skipped news with reasons, and source trust.

**Family** decides: is our money all right? Share of 14 (labelled as an example), result, cash and stocks, us against the market.

**Mr Anand** decides: is the pilot on track? Portfolio total, result, us against the market with the cash note, the loss gauge, our worst trade at real size against all the money. No trade count.

## States to design in the build
- No trades yet: "No trades yet. Buying starts when the market opens at 8 pm."
- Quiet day: "Nothing bought last night", with the reason.
- Behind the market: "$X less than the US market". The result keeps its sign and the chart its colours.
- All trades losing, or none losing: the zero line moves; "Our worst trade" shows only once a trade has lost money.
- Limit reached: the gauge marker sits in the amber zone and the status line says what stopped.
- Data cannot load: say so and show when it last worked. Never show old figures as current.

## Motion
None.

## Do and don't
- Do keep a plus or minus sign with every gain or loss; colour is never the only signal.
- Do say "since Monday" or name the night beside any result.
- Don't add a panel without a decision it helps and a stored record behind it.
- Don't add glow, gradient text, emoji icons, side stripes or a second accent.
- Don't use invented figures on the live site.
