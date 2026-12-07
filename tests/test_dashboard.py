from pathlib import Path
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
