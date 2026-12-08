"""How It Works — pipeline timeline + collection health strip.

Reads ``data/verification/{daily,market}/health.json`` (both workflows) and
surfaces headline health numbers plus a 5-step narrative of how a captured
forecast turns into a published score.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from html import escape

import streamlit as st

from app_pages import _atmosphere as atm
from app_pages._reports import REPORT_LABELS, latest_report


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

_, health, unavailable = latest_report("health.json")
if health is None:
    st.warning("No readable collection health report is available.")
    st.stop()
for workflow in unavailable:
    st.warning(f"{REPORT_LABELS[workflow]} unavailable.")

snapshots = health["snapshots"]
runs = health["runs"]
total_captures = len(snapshots)
saved = sum(s.get("collection_status") == "saved" for s in snapshots)
saved_pct = (saved / total_captures * 100) if total_captures else 0.0
total_runs = len(runs)
failed_runs = sum(
    int(r.get("failure_count") or 0) > 0 or r.get("status") not in ("completed", None)
    for r in runs
)
captures_by_kind = Counter(s.get("kind") for s in snapshots)
generated_label = _utc_date(health["generated_at_utc"])
workflow_note = (
    f"Expected captures by workflow: {captures_by_kind['daily']:,} daily and "
    f"{captures_by_kind['market']:,} market."
)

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

if health["archive_problems"]:
    count = len(health["archive_problems"])
    rows_html = "".join(
        "<tr>" + "".join(f"<td>{escape(str(p.get(key) or '—'))}</td>"
                        for key in ("category", "file", "provider", "reason")) + "</tr>"
        for p in health["archive_problems"][:25]
    )
    st.html(
        f"""
<details class="deck-card deck-width enter" style="--delay:240ms;margin-top:32px;padding:16px 20px">
  <summary style="min-height:44px;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;font-weight:600;list-style:none">
    Archive problems ({count}) <span aria-hidden="true">+</span>
  </summary>
  <table class="heatmap" style="margin-top:16px;border-spacing:0;width:100%;font-size:14px">
    <thead><tr><th style="text-align:left">Category</th><th style="text-align:left">File</th><th style="text-align:left">Provider</th><th style="text-align:left">Problem</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table>
</details>
"""
    )
