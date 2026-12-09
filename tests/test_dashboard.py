from pathlib import Path
import sys
import unittest
from datetime import date
from unittest.mock import patch

try:
    from streamlit.testing.v1 import AppTest
except ModuleNotFoundError as exc:
    if exc.name != "streamlit":
        raise
    AppTest = None

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(AppTest is None, "Streamlit app dependencies are not installed")
class NavigationTests(unittest.TestCase):
    def test_open_both_pages(self):
        page = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=120).run()
        self.assertFalse(page.exception)
        self.assertFalse(page.error)
        page.switch_page("app_pages/accuracy.py").run()
        self.assertFalse(page.exception)
        self.assertFalse(page.error)

    def test_sky_preview_persists_between_pages(self):
        page = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=120).run()
        page.switch_page("app_pages/accuracy.py").run()
        page.button(key="pick_sky_rain").click().run()
        for path in ("model_vs_market", "how_it_works", "today"):
            page.switch_page(f"app_pages/{path}.py").run()
            self.assertFalse(page.exception)
            self.assertEqual(page.session_state["atm_sky_preview"], "rain")
            self.assertEqual(page.button(key="pick_sky_live").label, "Live")

    def test_latest_completed_station_reading(self):
        from app_pages._observations import recent_observation

        with patch("app_pages._observations.requests.post") as post:
            post.return_value.json.return_value = {
                "meta": {"sids": ["USW00094728 6"]},
                "data": [["2026-12-07", ["67", " "], ["41", " "]],
                         ["2026-12-09", ["50", " "], ["35", " "]],
                         ["2026-12-08", ["50", "E"], ["M", " "]],
                         ["2026-12-06", ["53", " "], ["41", " "]]],
            }
            args = (date(2026, 12, 5), date(2026, 12, 8))
            result = recent_observation.__wrapped__("USW00094728", *args)
            self.assertEqual((result["target_date_local"], result["actual_high_f"], result["actual_low_f"]),
                             ("2026-12-07", 67, 41))
            self.assertIsNone(recent_observation.__wrapped__("USW00023174", *args))

    def test_pages_link_without_reloading_the_app(self):
        # An internal <a href> starts a new session and resets city, theme and sky.
        for path in (ROOT / "app_pages").glob("[!_]*.py"):
            self.assertNotIn('href="/', path.read_text(encoding="utf-8"), path.name)

    def test_deploy_replaces_helpers_still_in_memory(self):
        script = str(ROOT / "streamlit_app.py")
        self.assertFalse(AppTest.from_file(script, default_timeout=120).run().exception)
        # Put the app where a deploy leaves it: an old helper loaded, newer files on disk.
        del sys.modules["app_pages._sky"].landing_css
        sys._forecast_dashboard["files"] = {}
        self.assertFalse(AppTest.from_file(script, default_timeout=120).run().exception)

    def test_past_day_lookup(self):
        page = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=300).run()
        page.switch_page("app_pages/model_vs_market.py").run()
        self.assertFalse(page.exception)
        picker = page.date_input(key="mvm_date")
        self.assertEqual(picker.value, picker.max)
        picker.set_value(picker.min).run()
        self.assertFalse(page.exception)
        # A city with a different date range must not crash on the remembered date.
        for city in page.selectbox(key="mvm_city_nyc_central_park").options:
            page.selectbox(key="mvm_city_nyc_central_park").select(city).run()
            self.assertFalse(page.exception)


@unittest.skipIf(AppTest is None, "Streamlit app dependencies are not installed")
class SkyTests(unittest.TestCase):
    def test_thunderstorm_codes_get_lightning(self):
        from app_pages import _sky

        self.assertEqual(_sky.resolve_scene({"weather_code": 95}), "storm")
        self.assertEqual(_sky.resolve_scene({"weather_code": 63}), "rain")
        self.assertIn("lightning", _sky.render_sky("storm"))
        self.assertNotIn("lightning", _sky.render_sky("rain"))

    def test_only_rain_and_snow_land_on_cards(self):
        from app_pages import _sky

        landing = {scene for scene in _sky.SCENE_IDS if _sky.landing_css(scene)}
        self.assertEqual(landing, {"rain", "storm", "snow"})
