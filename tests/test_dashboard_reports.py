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
from app_pages._accuracy_charts import quality_color, ranking_bars
from app_pages._reports import latest_report
from weather_pipeline.windows import standard_day

try:
    from streamlit.testing.v1 import AppTest
except ModuleNotFoundError as exc:
    if exc.name != "streamlit":
        raise
    AppTest = None


class PublicationTests(unittest.TestCase):
    def test_chart_colors_and_axes_follow_the_selected_measure(self):
        for miss, rate in [(0, 1), (2, 0.5), (4, 0), (8, 0)]:
            self.assertEqual(quality_color("miss", miss), quality_color("rate", rate))
            self.assertEqual(quality_color("bias", -miss), quality_color("bias", miss))
        bars = ranking_bars([("Cool", -1), ("Warm", 1)], "bias", 4)
        self.assertIn("left:37.500%;width:12.500%", bars)
        self.assertIn("left:50.000%;width:12.500%", bars)
        self.assertIn("left:0.000%;width:25.000%", ranking_bars([("Provider", 0.25)], "rate", 1))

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
                self.assertIn(f'aria-label="New York City, NWS: {miss:.2f}°F"', body)

    def test_independent_high_and_low_rankings_and_measure_specific_city_scores(self):
        metrics = [
            ("high", [("nws", 0.7, -0.2, 0.75), ("open_meteo", 1.1, 0.5, 0.50)]),
            ("low", [("nws", 3.1, -1.6, 0.25), ("open_meteo", 0.8, 0.3, 0.90)]),
        ]
        groups = [
            {"cohort": "daily_late", "outcome_source": "NOAA", "station_id": station, "metric": metric,
             "common_cases": 17, "distinct_dates": 12, "status": "scored",
             "metrics": [{"provider": name, "mae_f": mae, "bias_f": bias, "within_2f": rate,
                          "within_1f": rate / 2, "n": 17} for name, mae, bias, rate in rows]}
            for metric, rows in metrics for station in ("all", "nyc_central_park")
        ]
        report = {"status": "complete", "ranking_status": "available", "groups": groups,
                  "generated_at_utc": "2026-12-08T00:00:00Z"}
        with patch("app_pages._reports.latest_report", return_value=("daily", report, [])):
            page = AppTest.from_file(str(ROOT / "app_pages/accuracy.py")).run()
            page.radio(key="acc_map_metric").set_value("low").run()
            scorecards = [e.proto.body for e in page.get("html") if "Within 1°F</th>" in e.proto.body]
            self.assertEqual(len(scorecards), 2)
            self.assertIn("<caption>Daily highs</caption>", scorecards[0])
            self.assertIn("<td>37.5%</td><td>75.0%</td><td>17</td>", scorecards[0])
            self.assertIn("<caption>Daily lows</caption>", scorecards[1])
            self.assertIn("<td>12.5%</td><td>25.0%</td><td>17</td>", scorecards[1])
            for measure, high_label, low_label in [
                ("miss", "0.70°F", "3.10°F"), ("rate", "75.0%", "25.0%"), ("bias", "-0.20°F", "-1.60°F")
            ]:
                page.selectbox(key="acc_measure").set_value(measure).run()
                self.assertFalse(page.exception)
                panels = next(e.proto.body for e in page.get("html") if 'class="ranking-pair"' in e.proto.body)
                high, low = panels.split('data-temperature="low"')
                self.assertIn(f'aria-label="NWS: {high_label}"', high)
                self.assertIn(f'aria-label="NWS: {low_label}"', low)
                self.assertEqual(high.count('class="bar-value"'), 2)
                self.assertLess(low.index('aria-label="Open-Meteo:'), low.index('aria-label="NWS:'))
                self.assertIn("17 shared station-days · 12 target dates", low)
                matrix = next(e.proto.body for e in page.get("html") if "city-matrix" in e.proto.body)
                self.assertIn(f'aria-label="New York City, NWS: {low_label}"', matrix)
            # A low-only report still ranks lows. Pending highs retain their own sample.
            report["groups"] = [g for g in groups if g["metric"] == "low"] + [
                dict(groups[0], status="insufficient_common_history", metrics=[], common_cases=2, distinct_dates=1)
            ]
            page.run()
            panels = next(e.proto.body for e in page.get("html") if 'class="ranking-pair"' in e.proto.body)
            high, low = panels.split('data-temperature="low"')
            self.assertIn("Waiting for more comparable dates", high)
            self.assertNotIn('class="bar-row', high)
            self.assertIn('aria-label="NWS:', low)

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
            dict(common, event_ticker="c", won=0, floor_strike=49, cap_strike=50, market_p=0.0, metric="low"),
        ])
        with patch.object(training, "load_priced_markets", return_value=prices) as load, \
             patch.object(training, "trained", return_value={"test": test, "sigma3": SimpleNamespace(nu=None)}) as fit:
            result = training.hit_rates.__wrapped__("ridge", "open", 1, (), ())
            load.assert_called_once_with(training.HISTORY, "kalshi_prices_open")
            fit.assert_called_once_with("ridge", "open", "high", 1)
            self.assertEqual(result["events"], 1)
            self.assertEqual(result["kalshi"]["top_bracket_hit_rate"], 1)
            self.assertEqual(result["model"]["top_bracket_hit_rate"], 1)
            result = training.hit_rates.__wrapped__("ridge", "open", 1, (), (), metric="low")
            fit.assert_called_with("ridge", "open", "low", 1)
            self.assertEqual(result["events"], 1)
            self.assertEqual(result["kalshi"]["top_bracket_hit_rate"], 1)
            self.assertEqual(result["model"]["top_bracket_hit_rate"], 0)
