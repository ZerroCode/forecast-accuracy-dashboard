"""How It Works — pipeline timeline + collection health strip.

Reads ``data/verification/{daily,market}/health.json`` (both workflows) and
surfaces headline health numbers plus a 5-step narrative of how a captured
forecast turns into a published score.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import streamlit as st

from app_pages import _atmosphere as atm

ROOT = Path(__file__).resolve().parents[1]
REPORTS_ROOT = ROOT / "data/verification"


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


def _mtime(path: Path) -> int:
    return path.stat().st_mtime_ns if path.exists() else 0


@st.cache_data(show_spinner=False)
def _load(kind: str, mtime: int) -> dict | None:
    path = REPORTS_ROOT / kind / "health.json"
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    if data.get("schema_version") != 1:
        return None
    return data


def _combine(*reports: dict | None) -> dict:
    snapshots: list[dict] = []
    runs: list[dict] = []
    archive_problems: list[dict] = []
    latest_generated = ""
    for report in reports:
        if not report:
            continue
        snapshots.extend(report.get("snapshots") or [])
        runs.extend(report.get("runs") or [])
        archive_problems.extend(report.get("archive_problems") or [])
        iso = report.get("generated_at_utc") or ""
        if iso > latest_generated:
            latest_generated = iso
    return {
        "snapshots": snapshots,
        "runs": runs,
        "archive_problems": archive_problems,
        "generated_at_utc": latest_generated,
    }


def _utc_date(iso: str | None) -> str:
    if not iso:
        return "—"
    try:
        return datetime.fromisoformat(iso.replace("Z", "+00:00")).strftime("%b %d, %Y")
    except ValueError:
        return "—"


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------


atm.init_atmosphere_state()
daily = _load("daily", _mtime(REPORTS_ROOT / "daily" / "health.json"))
market = _load("market", _mtime(REPORTS_ROOT / "market" / "health.json"))
combined = _combine(daily, market)

snapshots = combined["snapshots"]
runs = combined["runs"]
total_captures = len(snapshots)
saved = sum(1 for s in snapshots if s.get("collection_status") == "saved")
saved_pct = (saved / total_captures * 100) if total_captures else 0.0
total_runs = len(runs)
failed_runs = sum(
    1
    for r in runs
    if int(r.get("failure_count") or 0) > 0 or r.get("status") not in ("completed", None)
)

generated_label = _utc_date(combined["generated_at_utc"])
if daily and market:
    workflow_note = (
        f"Daily workflow: {len(daily.get('snapshots') or [])} expected captures. "
        f"Market workflow: {len(market.get('snapshots') or [])} expected captures."
    )
elif daily:
    workflow_note = (
        f"Daily workflow only: {len(daily.get('snapshots') or [])} expected captures. "
        "Market workflow report is unavailable."
    )
elif market:
    workflow_note = (
        f"Market workflow only: {len(market.get('snapshots') or [])} expected captures. "
        "Daily workflow report is unavailable."
    )
else:
    workflow_note = "No published health report available."


# --- Title --------------------------------------------------------------------

st.html(
    """
<header class="page-title deck-width enter">
  <p class="eyebrow">04 / Methods and collection</p>
  <h1>How it's built</h1>
  <p class="subhead">From a forecast that would otherwise disappear to a record anyone can check.</p>
</header>
"""
)


# --- Timeline -----------------------------------------------------------------

steps = [
    ("Sources", "Forecasts from eight providers, Kalshi market brackets, and NOAA station observations."),
    ("GitHub Actions", "Scheduled jobs save forecasts and market openings on fixed cadences while they're still available."),
    ("Archive", "Capture timestamps preserve what each provider said and when, so later analysis is reproducible."),
    ("Scoring", "Match forecasts to observations on shared dates and evaluate the historical model on the test split."),
    ("Dashboard", "Publish comparable scores and explain what they mean. All numbers link back to raw files."),
]
step_items: list[str] = []
for i, (title, desc) in enumerate(steps, start=1):
    step_items.append(
        f"<li><span class=\"dot\"></span>"
        f"<p class=\"index\">0{i}</p>"
        f"<h3>{title}</h3>"
        f"<p class=\"desc\">{desc}</p></li>"
    )
st.html(
    f"""
<figure class="deck-width enter" style="--delay:80ms;padding-top:16px">
  <h2 style="font-size:28px;font-weight:600">From capture to score</h2>
  <figcaption style="margin-top:8px;font-size:14px;color:var(--muted)">
    The archive feeds both verification and the historical model.
  </figcaption>
  <ol class="pipeline-steps">
    {''.join(step_items)}
  </ol>
</figure>
"""
)


# --- Collection health strip --------------------------------------------------

st.html(
    f"""
<section class="deck-width pipeline-health enter" style="--delay:160ms">
  <div>
    <h2 style="font-size:28px;font-weight:600">Collection health</h2>
    <p style="margin-top:8px;font-size:14px;color:var(--muted)">Latest report · {generated_label}</p>
  </div>
  <div>
    <dl>
      <div><dt>Expected captures</dt><dd class="display">{atm.render_readout(f"{total_captures:,}")}</dd></div>
      <div><dt>Captures saved</dt><dd class="display">{atm.render_readout(f"{saved_pct:.1f}%")}</dd></div>
      <div><dt>Automated runs</dt><dd class="display">{atm.render_readout(f"{total_runs:,}")}</dd></div>
    </dl>
    <details class="deck-card" style="margin-top:16px;padding:16px 20px">
      <summary style="min-height:44px;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;font-weight:600;list-style:none">
        Workflow details <span aria-hidden="true">+</span>
      </summary>
      <p style="margin-top:12px;font-size:14px;color:var(--muted);line-height:1.55">
        {failed_runs} of {total_runs} workflow runs failed. {workflow_note}
      </p>
    </details>
  </div>
</section>
"""
)


# --- Archive problems disclosure ---------------------------------------------

if combined["archive_problems"]:
    count = len(combined["archive_problems"])
    rows_html = "".join(
        f'<tr><td>{p.get("date", "")}</td><td>{p.get("provider", "")}</td>'
        f'<td>{p.get("station_id", "")}</td><td>{p.get("message", "")}</td></tr>'
        for p in combined["archive_problems"][:25]
    )
    st.html(
        f"""
<details class="deck-card deck-width enter" style="--delay:240ms;margin-top:32px;padding:16px 20px">
  <summary style="min-height:44px;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;font-weight:600;list-style:none">
    Archive problems ({count}) <span aria-hidden="true">+</span>
  </summary>
  <table class="heatmap" style="margin-top:16px;border-spacing:0;width:100%;font-size:14px">
    <thead><tr><th style="text-align:left">Date</th><th style="text-align:left">Provider</th><th style="text-align:left">Station</th><th style="text-align:left">Problem</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table>
</details>
"""
    )
