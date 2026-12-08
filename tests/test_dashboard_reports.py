"""Regression tests for the publications and market data used by the dashboard."""
from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from app_pages._brackets import bracket_name, winning_bracket
from app_pages._reports import latest_report
from weather_pipeline.windows import standard_day

try:
    from streamlit.testing.v1 import AppTest
except ModuleNotFoundError as exc:
    if exc.name != "streamlit":
        raise
    AppTest = None


class PublicationTests(unittest.TestCase):
    def test_latest_snapshot_ties_blocked_invalid_and_missing(self):
        report = {"schema_version": 1, "generated_at_utc": "2026-12-01T12:00:00Z",
                  "status": "complete", "ranking_status": "available", "groups": [], "excluded_providers": []}
        with TemporaryDirectory() as directory:
            root = Path(directory)
            daily, market = [root / kind / "accuracy.json" for kind in ("daily", "market")]
            for path in (daily, market):
                path.parent.mkdir()
                path.write_text(json.dumps(report))
            self.assertEqual(latest_report("accuracy.json", root), ("daily", report, []))

            blocked = dict(report, generated_at_utc="2026-12-01T08:00:00-05:00", status="partial",
                           ranking_status="blocked_by_unreadable_archive")
            market.write_text(json.dumps(blocked))
            self.assertEqual(latest_report("accuracy.json", root), ("market", blocked, []))

            market.write_text(json.dumps(dict(blocked, groups=[{"status": "scored"}])))
            self.assertEqual(latest_report("accuracy.json", root), ("daily", report, ["market"]))
            daily.unlink()
            self.assertEqual(latest_report("accuracy.json", root), (None, None, ["daily", "market"]))

    def test_latest_finalized_winner_at_any_station_including_zero(self):
        day, zone = date(2026, 12, 2), "America/Chicago"
        contract = {**standard_day(day, zone).metadata(), "station_id": "chicago_midway",
                    "temperature_metric": "high", "market_ticker": "a", "rules_version": "v1",
                    "settlement_source_name": "The Weather Company", "validation_errors": [],
                    "retrieved_at_utc": "2026-12-03T06:01:00Z", "status": "finalized", "result": "yes",
                    "expiration_value": "0", "strike_type": "between", "floor_strike": 0, "cap_strike": 1}
        args = ("chicago_midway", day, "high", zone)
        self.assertEqual(winning_bracket([contract], *args), "0–1°")
        revised = dict(contract, rules_version="v2", retrieved_at_utc="2026-12-03T07:01:00Z", result="no")
        self.assertIsNone(winning_bracket([revised, contract], *args))
        self.assertIsNone(winning_bracket([contract, dict(contract, market_ticker="b")], *args))
        self.assertIsNone(winning_bracket([dict(contract, status="active")], *args))
        self.assertEqual(bracket_name("less", None, 0), "≤-1°")
        self.assertEqual(bracket_name("greater", 0, None), "≥1°")


@unittest.skipIf(AppTest is None, "Streamlit app dependencies are not installed")
class DashboardDataTests(unittest.TestCase):
    def test_ranking_and_heatmap_use_same_comparison(self):
        groups = []
        for cohort, source, miss, cases in [("daily_late", "NOAA", 1.5, 10),
                                           ("daily_late", "Kalshi", 2.5, 5),
                                           ("market_late", "Kalshi", 3.5, 7)]:
            for station in ("all", "nyc_central_park"):
                groups.append({"cohort": cohort, "outcome_source": source, "metric": "high",
                               "station_id": station, "common_cases": cases, "status": "scored",
                               "metrics": [{"provider": "nws", "mae_f": miss, "bias_f": 0, "within_2f": 1}]})
        report = {"groups": groups, "generated_at_utc": "2026-12-01T00:00:00Z",
                  "status": "partial", "excluded_providers": ["open_meteo"], "ranking_status": "available"}
        with patch("app_pages._reports.latest_report", return_value=("market", report, [])):
            page = AppTest.from_file(str(ROOT / "app_pages/accuracy.py")).run()
            self.assertIn("Open-Meteo", page.warning[0].value)
            for pair, miss in [(("daily_late", "NOAA"), 1.5), (("daily_late", "Kalshi"), 2.5),
                               (("market_late", "Kalshi"), 3.5)]:
                page.selectbox(key="acc_comparison").set_value(pair).run()
                self.assertFalse(page.exception)
                body = "".join(item.proto.body for item in page.get("html"))
                self.assertIn(f'aria-label="NWS: {miss:.2f}°F"', body)
                self.assertIn(f'aria-label="New York City, NWS: {miss:.1f}°F"', body)

    def test_health_uses_one_snapshot_for_totals_and_workflow_breakdown(self):
        old = {"schema_version": 1, "generated_at_utc": "2026-12-01T00:00:00Z", "archive_problems": [],
               "runs": [{"status": "completed"}], "snapshots": [{"kind": "daily", "collection_status": "saved"}]}
        new = dict(old, generated_at_utc="2026-12-02T00:00:00Z",
                   runs=old["runs"] + [{"status": "failed"}],
                   snapshots=old["snapshots"] + [{"kind": "market", "collection_status": "missing"}])
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for kind, report in (("daily", old), ("market", new)):
                (root / kind).mkdir()
                (root / kind / "health.json").write_text(json.dumps(report))
            with patch("app_pages._reports.latest_report", side_effect=lambda name: latest_report(name, root)):
                page = AppTest.from_file(str(ROOT / "app_pages/how_it_works.py")).run()
        self.assertFalse(page.exception)
        body = "".join(item.proto.body for item in page.get("html"))
        self.assertIn("50.0%", body)
        self.assertIn("1 of 2 workflow runs failed.", body)
        self.assertIn("1 daily and 1 market", body)

    def test_hit_rates_use_opening_model_and_only_events_with_a_priced_winner(self):
        import pandas as pd
        from app_pages import _model_training as training

        test = pd.DataFrame([{"date": "2026-01-01", "station_id": "s", "mu": 50, "sigma_model3": 1}])
        common = {"date": "2026-01-01", "station_id": "s", "metric": "high", "strike_type": "between"}
        prices = pd.DataFrame([
            dict(common, event_ticker="a", won=1, floor_strike=49, cap_strike=50, market_p=0.9),
            dict(common, event_ticker="a", won=0, floor_strike=59, cap_strike=60, market_p=0.1),
            dict(common, event_ticker="b", won=0, floor_strike=49, cap_strike=50, market_p=1.0),
            dict(common, event_ticker="c", won=1, floor_strike=39, cap_strike=40, market_p=1.0, metric="low"),
        ])
        with patch.object(training, "load_priced_markets", return_value=prices) as load, \
             patch.object(training, "trained", return_value={"test": test, "sigma3": SimpleNamespace(nu=None)}) as fit:
            result = training.hit_rates.__wrapped__("ridge", "open", 1, (), ())
            load.assert_called_once_with(training.HISTORY, "kalshi_prices_open")
            fit.assert_called_once_with("ridge", "open", "high", 1)
            self.assertEqual(result["events"], 1)
            self.assertEqual(result["kalshi"]["top_bracket_hit_rate"], 1)
            self.assertEqual(result["model"]["top_bracket_hit_rate"], 1)
