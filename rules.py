"""Anchorline's hard rules. Plain code, no AI, no network: every buy, sell and
email-driven rule change passes through here, so these limits are the ones that hold."""
import math
import re
from datetime import time

DEFAULTS = {
    "trading_enabled": True,
    "halt_reason": "",
    "buys_paused_reason": "",
    "position_pct": 5.0,       # size of each new buy, % of portfolio
    "max_position_pct": 10.0,  # hard cap on any one stock
    "min_cash_pct": 25.0,      # never invest below this much cash
    "max_positions": 12,
    "max_new_buys": 7,         # per trading day
    "hold_days": 0,            # sell on this trading day after the buy (0 = same day)
    "min_confidence": 60,
    "blocked_sectors": [],
    "blocked_symbols": [],
    "blocked_sources": [],
    "only_symbols": [],        # empty = any stock
    "daily_ai_cap_usd": 3.0,
}

# Bounds an email may move a setting within. Brief: every stock sold within 3 trading days,
# the account never runs out of cash, no stock over 10% unless Karthik raises it himself.
BOUNDS = {
    "position_pct": (0.5, 20.0),
    "max_position_pct": (1.0, 20.0),
    "min_cash_pct": (5.0, 95.0),
    "max_positions": (1, 20),
    "max_new_buys": (0, 20),
    "hold_days": (0, 3),
}

SELL_AT = time(15, 15)  # ET; leaves 45 minutes for a late scheduler run before the close
SAME_DAY_LAST_BUY = time(13, 30)  # ET; a same-day trade is held at least ~1h45m before the 3:15 pm sell


def buy_window(now_et, open_et, close_et, hold_days=1):
    """Buy from 5 minutes after the open to 45 minutes before the close;
    with same-day exits, stop at 1:30 pm New York time."""
    if hold_days == 0 and now_et.time() > SAME_DAY_LAST_BUY:
        return False
    return (now_et - open_et).total_seconds() >= 300 and (close_et - now_et).total_seconds() >= 2700


def loss_state(equity, last_equity, start_equity):
    """Return (day_change, total_change) as fractions."""
    return equity / last_equity - 1, equity / start_equity - 1


def gate(c, cfg, acct, held, bought_today, buys_today, trust, day_chg, total_chg):
    """Decide one buy. c: candidate dict with symbol, price, confidence, sector, source.
    Returns (ok, reason, qty). Each 'no' names the rule that said no."""
    sym = c["symbol"]
    if not cfg["trading_enabled"]:
        return False, "trading stopped: " + (cfg["halt_reason"] or "by Karthik"), 0
    if cfg["buys_paused_reason"]:
        return False, "buys paused: " + cfg["buys_paused_reason"], 0
    if day_chg <= -0.03:
        return False, "portfolio down 3% or more today: no new buys", 0
    if total_chg <= -0.08:
        return False, "portfolio down 8% overall: stopped", 0
    if cfg["only_symbols"] and sym not in cfg["only_symbols"]:
        return False, "Karthik limited trading to " + ", ".join(cfg["only_symbols"]), 0
    if sym in cfg["blocked_symbols"]:
        return False, f"{sym} blocked by Karthik", 0
    if c.get("sector", "").lower() in [s.lower() for s in cfg["blocked_sectors"]]:
        return False, f"{c['sector']} sector blocked by Karthik", 0
    if c.get("source", "").lower() in [s.lower() for s in cfg["blocked_sources"]]:
        return False, f"source {c['source']} blocked by Karthik", 0
    if sym in held:
        return False, f"already hold {sym}", 0
    if sym in bought_today:
        return False, f"already bought {sym} today", 0
    if buys_today >= cfg["max_new_buys"]:
        return False, f"daily limit of {cfg['max_new_buys']} new buys reached", 0
    if len(held) >= cfg["max_positions"]:
        return False, f"limit of {cfg['max_positions']} open positions reached", 0
    if c["price"] < 5:
        return False, "price under $5", 0
    need = needed_confidence(cfg["min_confidence"], trust)
    if c["confidence"] < need:
        return False, f"confidence {c['confidence']} below {need} needed for this source", 0
    equity, cash = acct["equity"], acct["cash"]
    pct = cfg["position_pct"] / (2 if total_chg <= -0.05 else 1)
    dollars = min(equity * pct / 100, equity * cfg["max_position_pct"] * 0.9 / 100)  # headroom so normal moves don't force trims
    dollars = min(dollars, cash - equity * cfg["min_cash_pct"] / 100)
    qty = math.floor(dollars / c["price"])
    if qty < 1:
        return False, f"would take cash below the {cfg['min_cash_pct']:.0f}% floor", 0
    return True, f"passed all limits; {qty} shares ≈ {qty * c['price'] / equity:.1%} of portfolio", qty


def needed_confidence(base, trust):
    """A source with trust below 50 needs more confidence; above 50, a little less (floor 50)."""
    return max(50, round(base + (50 - trust) / 2))


def trust_update(trust, beat_spy):
    """Trust learns from results: +5 when the trade beat the S&P 500 (SPY) over the same dates, -5 when not."""
    return max(10, min(90, trust + (5 if beat_spy else -5)))


def days_held(entry_date, today, trading_days):
    """Trading days passed since the buy date (0 on the buy day)."""
    return sum(1 for d in trading_days if entry_date < d <= today)


def sell_due(held_days, hold_days, now_et):
    """Sell at 15:15 ET on the target day, or at once if overdue. Never later than day 3."""
    target = min(hold_days, 3)
    if held_days > target:
        return "overdue: selling now"
    if held_days == target and now_et.time() >= SELL_AT:
        return "planned exit time reached"
    return ""


def trim_qty(market_value, price, equity, max_pct):
    """Shares to sell so one stock is back under the cap."""
    excess = market_value - equity * max_pct / 100
    return math.ceil(excess / price) if excess > 0.01 * equity / 100 and price > 0 else 0


def auth_ok(from_header, auth_results, allowed, domain):
    """Accept an instruction only if From is an allowed address AND Gmail's own check
    (the top Authentication-Results header) says the school's domain signed or sent it."""
    m = re.search(r"[\w.+-]+@[\w.-]+", from_header or "")
    if not m or m.group(0).lower() not in [a.lower() for a in allowed]:
        return False
    if not auth_results:
        return False
    top = auth_results[0]
    if not top.strip().lower().startswith("mx.google.com"):
        return False
    d = re.escape(domain.lower())
    t = re.sub(r"\s+", " ", top.lower())
    return bool(re.search(r"dkim=pass header\.i=@" + d + r"\b", t) or
                re.search(r"spf=pass .*?smtp\.mailfrom=[\w.+-]*@" + d + r"\b", t))


def apply_changes(cfg, ch):
    """Apply a parsed email change within BOUNDS. Returns (new_cfg, notes about what changed)."""
    new, notes = dict(cfg), []
    for k, (lo, hi) in BOUNDS.items():
        v = ch.get(k)
        if v is None:
            continue
        v2 = max(lo, min(hi, v))
        if isinstance(cfg[k], int):
            v2 = int(round(v2))
        new[k] = v2
        notes.append(f"{k} {cfg[k]} → {v2}" + (f" (asked {v}; allowed range {lo}–{hi})" if v2 != v else ""))
    if new["position_pct"] > new["max_position_pct"]:
        new["position_pct"] = new["max_position_pct"]
        notes.append(f"position_pct capped at max_position_pct {new['max_position_pct']}")
    for key, add, rem in (("blocked_sectors", "block_sectors", "unblock_sectors"),
                          ("blocked_symbols", "block_symbols", "unblock_symbols"),
                          ("blocked_sources", "block_sources", "unblock_sources")):
        cur = list(new[key])
        for x in ch.get(add) or []:
            if x.lower() not in [y.lower() for y in cur]:
                cur.append(x.upper() if key == "blocked_symbols" else x)
        for x in ch.get(rem) or []:
            cur = [y for y in cur if y.lower() != x.lower()]
        if cur != new[key]:
            notes.append(f"{key}: {', '.join(cur) or 'none'}")
            new[key] = cur
    if ch.get("only_symbols") is not None:
        new["only_symbols"] = [s.upper() for s in ch["only_symbols"]]
        notes.append("only trade: " + (", ".join(new["only_symbols"]) or "any stock"))
    if ch.get("trading_enabled") is not None and ch["trading_enabled"] != cfg["trading_enabled"]:
        new["trading_enabled"] = bool(ch["trading_enabled"])
        new["halt_reason"] = "" if new["trading_enabled"] else "stopped by Karthik's email"
        notes.append("trading " + ("restarted" if new["trading_enabled"] else "stopped"))
    if notes:
        new["buys_paused_reason"] = ""
    return new, notes
