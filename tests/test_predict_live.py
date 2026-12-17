import sys
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path
from unittest.mock import patch

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import predict_live
from forecast_model.data import CUTOFFS
from predict_live import days_to_predict


class PredictionDayTests(unittest.TestCase):
    def test_tomorrow_waits_until_its_forecasts_are_published(self):
        cases = {
            (2026, 12, 16, 21, 59): [16],      # 4:59 PM EST
            (2026, 12, 16, 22, 0): [16, 17],   # 5 PM EST
            (2026, 12, 17, 4, 59): [16, 17],   # 11:59 PM EST
            (2026, 12, 17, 5, 59): [17],       # 12:59 AM EST: a delayed run must not predict the 18th
            (2026, 7, 16, 21, 0): [16, 17],    # 5 PM EDT
        }
        for moment, expected in cases.items():
            with self.subTest(moment):
                days = days_to_predict(datetime(*moment, tzinfo=timezone.utc))
                self.assertEqual([d.day for d in days], expected)

    def test_saved_prediction_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(predict_live, "LIVE", Path(directory)), patch("builtins.print"), \
                patch.object(predict_live, "live_dataset", side_effect=AssertionError("predicted again")):
            path = Path(directory) / "predictions.csv"
            pd.DataFrame([{"station_id": "x", "date": "2026-12-17", "made_before_day": True}]).to_csv(path, index=False)
            before = path.read_bytes()
            predict_live.save_prediction([], [], None, date(2026, 12, 17))
            self.assertEqual(path.read_bytes(), before)

    def test_every_cutoff_has_a_market_weight(self):
        self.assertEqual(set(predict_live.MARKET_WEIGHTS), set(CUTOFFS))


if __name__ == "__main__":
    unittest.main()
