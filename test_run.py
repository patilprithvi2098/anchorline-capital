"""A failed email check must not block sells or allow buys; a failed report is retried."""
import unittest
from datetime import datetime
from unittest import mock

import run


class Reliability(unittest.TestCase):
    def one_pass(self, mail=None, report=None):
        saved = {}
        state = {"start_equity": 100000, "start_date": "2026-12-16", "spy_start": 600}

        def api(method, url, **kw):
            if url.endswith("/clock"):
                return {"is_open": True, "next_open": "2030-01-01T09:30:00-05:00", "next_close": "2030-01-01T16:00:00-05:00"}
            if url.endswith("/account"):
                return {"equity": "100000", "cash": "100000", "last_equity": "100000"}
            return []

        class Now(datetime):
            @classmethod
            def now(cls, tz=None):
                return datetime(2026, 12, 17, 11, 0, tzinfo=run.ET).astimezone(tz or run.ET)

        with mock.patch.multiple(run, api=api, datetime=Now, spy_price=lambda: 600, refresh_fills=mock.DEFAULT,
                                 build_data=mock.DEFAULT, send_mail=mock.DEFAULT, check_email=mock.DEFAULT,
                                 manage_positions=mock.DEFAULT, news_and_buys=mock.DEFAULT, daily_report=mock.DEFAULT,
                                 load=lambda name, default: state if name == "state.json" else default,
                                 save=lambda name, data, *a: saved.update({name: data})) as m, \
                mock.patch.dict("os.environ", {"GMAIL_ADDRESS": "bot@example.com"}):
            m["check_email"].side_effect = mail
            m["daily_report"].side_effect = report
            run.run()
        return saved["state.json"], m

    def test_normal(self):
        st, m = self.one_pass()
        self.assertTrue(m["news_and_buys"].called)
        self.assertEqual(st["last_report_date"], "2026-12-17")
        self.assertEqual(st["last_error"], "")

    def test_email_failure(self):
        st, m = self.one_pass(mail=OSError("imap down"))
        self.assertTrue(m["manage_positions"].called)
        self.assertFalse(m["news_and_buys"].called)
        self.assertTrue(m["daily_report"].called)
        self.assertIn("imap down", st["last_error"])

    def test_report_failure_is_retried(self):
        st, _ = self.one_pass(report=OSError("smtp down"))
        self.assertNotIn("last_report_date", st)


if __name__ == "__main__":
    unittest.main()
