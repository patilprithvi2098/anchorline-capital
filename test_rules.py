"""Checks for the hard rules. Run: python test_rules.py"""
import unittest
from datetime import date, datetime
from zoneinfo import ZoneInfo

import rules as r

ET = ZoneInfo("America/New_York")
CFG = dict(r.DEFAULTS)
ACCT = {"equity": 100_000.0, "cash": 100_000.0}
C = {"symbol": "ABC", "price": 50.0, "confidence": 75, "sector": "Healthcare", "source": "benzinga"}


def g(c=None, cfg=None, acct=None, held=(), bought=(), buys=0, trust=50, day=0.0, total=0.0):
    return r.gate(dict(C, **(c or {})), dict(CFG, **(cfg or {})), acct or ACCT, list(held), list(bought), buys, trust, day, total)


class Gate(unittest.TestCase):
    def test_normal_buy_is_5pct(self):
        ok, _, qty = g()
        self.assertTrue(ok)
        self.assertEqual(qty, 100)  # $5,000 / $50

    def test_cash_floor(self):
        ok, why, _ = g(acct={"equity": 100_000.0, "cash": 26_000.0})
        self.assertTrue(ok)
        self.assertEqual(g(acct={"equity": 100_000.0, "cash": 26_000.0})[2], 20)  # only $1,000 above 25%
        ok, why, _ = g(acct={"equity": 100_000.0, "cash": 25_000.0})
        self.assertFalse(ok)
        self.assertIn("cash", why)

    def test_never_over_cap_even_if_size_raised(self):
        _, _, qty = g(cfg={"position_pct": 15.0, "max_position_pct": 10.0})
        self.assertEqual(qty, 180)  # $9,000: 90% of the 10% cap

    def test_loss_limits(self):
        self.assertFalse(g(day=-0.031)[0])
        self.assertEqual(g(total=-0.05)[2], 50)  # half size
        self.assertFalse(g(total=-0.08)[0])

    def test_stop_and_pause(self):
        self.assertFalse(g(cfg={"trading_enabled": False})[0])
        self.assertFalse(g(cfg={"buys_paused_reason": "asked Karthik"})[0])

    def test_counts_and_duplicates(self):
        self.assertFalse(g(buys=7)[0])
        self.assertTrue(g(buys=6)[0])
        self.assertFalse(g(held=[f"S{i}" for i in range(12)])[0])
        self.assertFalse(g(held=["ABC"])[0])
        self.assertFalse(g(bought=["ABC"])[0])

    def test_blocks(self):
        self.assertFalse(g(cfg={"blocked_sectors": ["healthcare"]})[0])
        self.assertFalse(g(cfg={"blocked_symbols": ["ABC"]})[0])
        self.assertFalse(g(cfg={"only_symbols": ["XYZ"]})[0])
        self.assertFalse(g(c={"price": 3.0})[0])

    def test_trust_moves_threshold(self):
        self.assertFalse(g(c={"confidence": 65}, trust=30)[0])  # needs 70
        self.assertTrue(g(c={"confidence": 65}, trust=50)[0])
        self.assertEqual(r.trust_update(88, True), 90)
        self.assertEqual(r.trust_update(12, False), 10)


class Timing(unittest.TestCase):
    def test_window(self):
        o, c = datetime(2026, 12, 16, 9, 30, tzinfo=ET), datetime(2026, 12, 16, 16, 0, tzinfo=ET)
        self.assertFalse(r.buy_window(datetime(2026, 12, 16, 9, 33, tzinfo=ET), o, c))
        self.assertTrue(r.buy_window(datetime(2026, 12, 16, 9, 35, tzinfo=ET), o, c))
        self.assertFalse(r.buy_window(datetime(2026, 12, 16, 15, 20, tzinfo=ET), o, c))
        self.assertTrue(r.buy_window(datetime(2026, 12, 16, 13, 30, tzinfo=ET), o, c, 0))
        self.assertFalse(r.buy_window(datetime(2026, 12, 16, 13, 31, tzinfo=ET), o, c, 0))
        self.assertTrue(r.buy_window(datetime(2026, 12, 16, 13, 31, tzinfo=ET), o, c, 1))

    def test_sell(self):
        days = [date(2026, 12, d) for d in (16, 17, 18, 21)]
        held = r.days_held(date(2026, 12, 16), date(2026, 12, 17), days)
        self.assertEqual(held, 1)
        self.assertEqual(r.sell_due(held, 1, datetime(2026, 12, 17, 14, 0, tzinfo=ET)), "")
        self.assertTrue(r.sell_due(held, 1, datetime(2026, 12, 17, 15, 15, tzinfo=ET)))
        self.assertTrue(r.sell_due(2, 1, datetime(2026, 12, 18, 9, 31, tzinfo=ET)))
        self.assertTrue(r.sell_due(3, 9, datetime(2026, 12, 21, 15, 20, tzinfo=ET)))  # never past day 3
        self.assertTrue(r.sell_due(0, 0, datetime(2026, 12, 16, 15, 16, tzinfo=ET)))

    def test_trim(self):
        self.assertEqual(r.trim_qty(8_000, 50, 100_000, 5), 60)
        self.assertEqual(r.trim_qty(4_000, 50, 100_000, 5), 0)


class Email(unittest.TestCase):
    K = ["squad_1@pg27.mesaschool.co"]
    GOOD = ["mx.google.com; dkim=pass header.i=@pg27.mesaschool.co header.s=google; spf=pass (google.com: domain of squad_1@pg27.mesaschool.co designates 1.2.3.4) smtp.mailfrom=squad_1@pg27.mesaschool.co"]

    def test_real_karthik(self):
        self.assertTrue(r.auth_ok("Karthik <squad_1@pg27.mesaschool.co>", self.GOOD, self.K, "pg27.mesaschool.co"))

    def test_spoofed_or_other(self):
        bad = ["mx.google.com; dkim=none; spf=softfail smtp.mailfrom=evil@x.com"]
        self.assertFalse(r.auth_ok("Karthik <squad_1@pg27.mesaschool.co>", bad, self.K, "pg27.mesaschool.co"))
        self.assertFalse(r.auth_ok("Someone <prithvi_patil@pg27.mesaschool.co>", self.GOOD, self.K, "pg27.mesaschool.co"))
        self.assertFalse(r.auth_ok("Karthik <squad_1@pg27.mesaschool.co>", ["evil.com; dkim=pass header.i=@pg27.mesaschool.co"], self.K, "pg27.mesaschool.co"))
        self.assertFalse(r.auth_ok("Karthik <squad_1@pg27.mesaschool.co>", [], self.K, "pg27.mesaschool.co"))

    def test_changes_are_bounded(self):
        new, notes = r.apply_changes(CFG, {"max_position_pct": 15, "hold_days": 9, "min_cash_pct": 0, "block_sectors": ["Energy"]})
        self.assertEqual(new["max_position_pct"], 15)
        self.assertEqual(new["hold_days"], 3)
        self.assertEqual(new["min_cash_pct"], 5)
        self.assertEqual(new["blocked_sectors"], ["Energy"])
        new, _ = r.apply_changes(CFG, {"trading_enabled": False})
        self.assertFalse(new["trading_enabled"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
