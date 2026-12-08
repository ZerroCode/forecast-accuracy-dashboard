from pathlib import Path
import sys
import unittest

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
