"""Compare the public Streamlit app with the reports checked out from main."""
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from playwright.sync_api import expect, sync_playwright

# Set DASHBOARD_URL to run this against a local app, e.g. http://localhost:8501/
URL = os.getenv("DASHBOARD_URL", "https://forecastaccuracydashboard.streamlit.app/")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from app_pages._reports import REPORT_LABELS, latest_report  # noqa: E402


def app_frame(page, heading):
    # Community Cloud can place the running app in an iframe.
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        for frame in page.frames:
            if frame.get_by_role("heading", name=heading, exact=True).first.is_visible():
                return frame
        page.wait_for_timeout(500)
    raise TimeoutError(f"Hosted page did not display {heading!r}")


def check_ranking(browser):
    """The Accuracy page shows the latest readable publication and its top provider."""
    workflow, report, _ = latest_report("accuracy.json")
    if report is None:
        raise AssertionError("No readable accuracy publication in the checkout")
    page = browser.new_page()
    page.goto(URL + "accuracy", wait_until="domcontentloaded")
    app = app_frame(page, "Provider accuracy")
    when = datetime.fromisoformat(report["generated_at_utc"]).astimezone(ZoneInfo("America/New_York"))
    updated = f"Updated {when:%b} {when.day}, {when.year} at {when.hour % 12 or 12}:{when:%M %p} ET"
    expect(app.get_by_text(updated, exact=True)).to_be_visible(timeout=15000)

    # The page ranks the scored capture window that has the most cases.
    scored = [g for g in report["groups"] if g["station_id"] == "all" and g["metric"] == "high"
              and g["status"] == "scored"]
    if report["ranking_status"] == "blocked_by_unreadable_archive":
        expect(app.get_by_text("An unreadable archive prevents comparison.")).to_be_visible(timeout=15000)
        message = "rankings blocked"
    elif scored:
        group = min(scored, key=lambda g: (-g["common_cases"], g["cohort"], g["outcome_source"]))
        best = min(group["metrics"], key=lambda m: m["mae_f"])
        top_row = app.locator(".bar-row").first
        # Provider names are styled per page ("nws" is "NWS"), so compare letters only.
        label = top_row.get_attribute("aria-label", timeout=15000)
        provider, miss = label.split(": ")
        shown = "".join(ch for ch in provider.lower() if ch.isalnum())
        expected = best["provider"].replace("_", "").removesuffix("map")  # openweathermap is "OpenWeather"
        if (shown, miss) != (expected, f"{best['mae_f']:.2f}°F"):
            raise AssertionError(f"Top provider is {label!r}, but the report has {best['provider']} at {best['mae_f']:.2f}°F")
        message = f"{provider} ranks first with an average miss of {miss}"
    else:
        expect(app.get_by_text("No scored providers for this station yet.")).to_be_visible(timeout=15000)
        message = "no scored providers yet"
    page.close()
    return f"Accuracy page matches {REPORT_LABELS[workflow]} ({updated}): {message}."


def check_model(browser):
    """The model trains and the past-day lookup shows a prediction with its 80% range."""
    page = browser.new_page()  # Fresh visitor session, including navigation time.
    start = time.monotonic()
    page.goto(URL + "model_vs_market", wait_until="domcontentloaded")
    app = app_frame(page, "Look back at a day")
    expect(app.get_by_text("Predicted high", exact=True)).to_be_visible(timeout=30000)
    expect(app.locator(".range-chart .range-band")).to_be_visible(timeout=30000)
    expect(app.get_by_test_id("stException")).to_have_count(0)
    elapsed = time.monotonic() - start
    page.close()
    return f"Model prediction and 80% range loaded for the default city and date in {elapsed:.1f}s."


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        results = [check_ranking(browser), check_model(browser)]
        browser.close()
    print("\n".join(results))
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a") as output:
            output.write("\n\n".join(results) + "\n")
