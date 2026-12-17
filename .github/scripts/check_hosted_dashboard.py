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
sys.path.insert(0, str(ROOT / "src"))
from app_pages._reports import REPORT_LABELS, latest_report  # noqa: E402
from weather_pipeline.live_report import PROVIDER_NAMES  # noqa: E402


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
    """Check the leading provider for highs and lows in the latest readable publication."""
    workflow, report, _ = latest_report("accuracy.json")
    if report is None:
        raise AssertionError("No readable accuracy publication in the checkout")
    page = browser.new_page()
    page.goto(URL + "accuracy", wait_until="domcontentloaded")
    app = app_frame(page, "Provider accuracy")
    when = datetime.fromisoformat(report["generated_at_utc"]).astimezone(ZoneInfo("America/New_York"))
    updated = f"Updated {when:%b} {when.day}, {when.year} at {when.hour % 12 or 12}:{when:%M %p} ET"
    expect(app.get_by_text(updated, exact=True)).to_be_visible(timeout=15000)

    if report["ranking_status"] == "blocked_by_unreadable_archive":
        expect(app.get_by_text("An unreadable archive prevents comparison.")).to_be_visible(timeout=15000)
        message = "rankings blocked"
    elif not report["groups"]:
        expect(app.get_by_text("Waiting for comparable forecasts with verified outcomes.")).to_be_visible(timeout=15000)
        message = "waiting for a comparable sample"
    else:
        # Both temperature panels must reflect the same publication and capture window.
        def default_order(g):
            cases = g["common_cases"] if g["station_id"] == "all" and g["status"] == "scored" else 0
            return -cases, g["cohort"], g["outcome_source"]

        chosen = min(report["groups"], key=default_order)
        messages = []
        for metric in ("high", "low"):
            panel = app.locator(f'.ranking-panel[data-temperature="{metric}"]')
            expect(panel).to_be_visible(timeout=15000)
            rows = panel.locator(".bar-row")
            group = next((g for g in report["groups"] if g["station_id"] == "all" and g["metric"] == metric
                          and (g["cohort"], g["outcome_source"]) == (chosen["cohort"], chosen["outcome_source"])), None)
            if not group or group["status"] != "scored":
                expect(rows).to_have_count(0)
                messages.append(f"{metric}s pending")
                continue
            metrics = group["metrics"]
            expect(rows).to_have_count(len(metrics))
            best_mae = min(m["mae_f"] for m in metrics)
            leaders = {PROVIDER_NAMES.get(m["provider"], m["provider"]) for m in metrics if m["mae_f"] == best_mae}
            provider, miss = rows.first.get_attribute("aria-label").split(": ")
            if provider not in leaders or miss != f"{best_mae:.2f}°F":
                raise AssertionError(f"Unexpected top provider for {metric}s: {provider}, {miss}")
            messages.append(f"{metric}s: {provider} at {miss}")
        message = ", ".join(messages)
    page.close()
    return f"Accuracy page matches {REPORT_LABELS[workflow]} ({updated}): {message}."


def check_model(browser):
    """The model trains and the past-day lookup shows a prediction with its 80% range."""
    page = browser.new_page()  # Fresh visitor session, including navigation time.
    start = time.monotonic()
    page.goto(URL + "model_vs_market", wait_until="domcontentloaded")
    app = app_frame(page, "Look back at a day")
    # The live calls above also say "Predicted high"; only the lookup card has a range chart.
    lookup = app.locator("section.deck-card", has=app.locator(".range-chart"))
    expect(lookup.get_by_text("Predicted high", exact=True)).to_be_visible(timeout=30000)
    expect(lookup.locator(".range-chart .range-band")).to_be_visible(timeout=30000)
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
