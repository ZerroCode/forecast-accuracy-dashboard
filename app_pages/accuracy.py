"""Accuracy — atmosphere-skinned provider ranking + by-city heatmap.

Reads the aggregate ``data/verification/{daily,market}/accuracy.json`` files
that the collection pipeline already writes. It never touches the raw forecast
archives, so no individual predictions or errors are exposed.

The collection-health view lives on the How It Works page.
"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from app_pages import _atmosphere as atm
from app_pages._reports import REPORT_LABELS, latest_report
from weather_pipeline.live_report import CAPTURE_WINDOWS, PROVIDER_NAMES


def _updated_label(iso: str | None) -> str:
    if not iso:
        return "unknown"
    try:
        when = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except ValueError:
        return "unknown"
    when = when.astimezone(ZoneInfo("America/New_York"))
    # .day and the manual hour avoid "%-d" / "%-I", which fail on Windows.
    return f"{when:%b} {when.day}, {when.year} at {when.hour % 12 or 12}:{when:%M %p} ET"


# ---------------------------------------------------------------------------
# Row shaping
# ---------------------------------------------------------------------------


def _station_label(sid: str, stations: list[atm.Station]) -> str:
    if sid == "all":
        return "All stations"
    for s in stations:
        if s.id == sid:
            return s.city
    return sid


def _comparison_label(pair: tuple[str, str]) -> str:
    cohort, source = pair
    source = source.replace("kalshi_settlement:", "Kalshi settlement from ")
    if source == "noaa_ncei_daily_summaries":
        source = "NOAA NCEI Daily Summaries"
    return f"{CAPTURE_WINDOWS.get(cohort, cohort)} · {source}"


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------


atm.init_atmosphere_state()
_stations = atm.load_stations()

report_kind, accuracy, unavailable = latest_report("accuracy.json")
if accuracy is None:
    st.error("No readable published report is available.")
    st.stop()

for workflow in unavailable:
    st.warning(f"{REPORT_LABELS[workflow]} unavailable.")


# --- Title --------------------------------------------------------------------

st.html(
    """
<header class="page-title deck-width enter">
  <p class="eyebrow">02 / Verification report</p>
  <h1>Provider accuracy</h1>
  <p class="subhead">How far off was each forecast, on average? Lower is better.</p>
</header>
"""
)


# --- Filters ------------------------------------------------------------------

filt_cols = st.columns([2, 2, 3], vertical_alignment="bottom")
with filt_cols[0]:
    station_choice = st.selectbox(
        "Station",
        options=["all"] + [s.id for s in _stations],
        format_func=lambda sid: _station_label(sid, _stations),
        key="acc_station",
    )
with filt_cols[1]:
    measure = st.selectbox(
        "Measure",
        options=["miss", "rate", "bias"],
        format_func=lambda v: {
            "miss": "Average miss",
            "rate": "Within 2°F",
            "bias": "Too hot / too cold",
        }[v],
        key="acc_measure",
    )
with filt_cols[2]:
    st.html(
        f"""
<div class="report-stamp">
  <strong>{REPORT_LABELS[report_kind]}</strong>
  <span>Updated {_updated_label(accuracy.get('generated_at_utc'))}</span>
</div>
"""
    )


# --- Provider ranking bars ---------------------------------------------------

if accuracy["status"] == "partial":
    excluded = ", ".join(PROVIDER_NAMES.get(p, p) for p in accuracy["excluded_providers"])
    st.warning(f"Partial report. Excluded providers: {excluded}." if excluded else "Partial report.")
if accuracy["ranking_status"] == "blocked_by_unreadable_archive":
    st.warning("An unreadable archive prevents comparison.")
    st.stop()

high_groups = [g for g in accuracy["groups"] if g["metric"] == "high" and g["status"] == "scored"]
if not high_groups:
    st.info("No scored providers for this station yet.")
    st.stop()

# Default to the largest all-station sample, then keep the chosen comparison
# fixed when the visitor switches stations. Resolve equal sample sizes by name.
sample_sizes = {}
for group in high_groups:
    pair = (group["cohort"], group["outcome_source"])
    cases = group["common_cases"] if group["station_id"] == "all" else 0
    sample_sizes[pair] = max(cases, sample_sizes.get(pair, 0))
comparison = st.selectbox(
    "Capture window and outcome source",
    sorted(sample_sizes, key=lambda pair: (-sample_sizes[pair], pair)),
    format_func=_comparison_label,
    key="acc_comparison",
)
groups = {g["station_id"]: g["metrics"] for g in high_groups
          if (g["cohort"], g["outcome_source"]) == comparison}
rows = [
    {"provider": PROVIDER_NAMES.get(row["provider"], row["provider"]), "mae": row["mae_f"],
     "bias": row["bias_f"], "within_2": row["within_2f"]}
    for row in groups.get(station_choice, [])
]
if not rows:
    st.info("No scored providers for this station yet.")
else:
    if measure == "rate":
        rows.sort(key=lambda r: r["within_2"], reverse=True)
        max_val = 1.0
    elif measure == "bias":
        rows.sort(key=lambda r: abs(r["bias"]))
        max_val = max((abs(r["bias"]) for r in rows), default=1.0) or 1.0
    else:
        rows.sort(key=lambda r: r["mae"])
        max_val = max((r["mae"] for r in rows), default=1.0) or 1.0

    caption = {
        "miss": "Shorter bars mean smaller misses.",
        "rate": "Longer bars mean more forecasts within 2°F of the actual high.",
        "bias": "Left of zero = too cold. Right of zero = too hot.",
    }[measure]

    bars_html: list[str] = []
    for i, r in enumerate(rows):
        if measure == "rate":
            value = r["within_2"] * 100
            label_val = f"{value:.0f}%"
            left_pct = 0
            width_pct = min(100, value)
            signed = False
            negative = False
        elif measure == "bias":
            value = r["bias"]
            label_val = f"{'+' if value > 0 else ''}{value:.2f}°F"
            width_pct = min(50, abs(value) / max_val * 50) if max_val else 0
            if value < 0:
                left_pct = 50 - width_pct
            else:
                left_pct = 50
            signed = True
            negative = value < 0
        else:
            value = r["mae"]
            label_val = f"{value:.2f}°F"
            left_pct = 0
            width_pct = min(100, value / max_val * 100)
            signed = False
            negative = False
        delay = i * 60
        filled = " filled" if (i == 0 and measure != "bias") or signed else ""
        neg_cls = " negative" if negative else ""
        zero_rule = (
            '<span style="position:absolute;top:-3px;bottom:-3px;left:50%;border-left:1px solid var(--line)"></span>'
            if signed
            else ""
        )
        bars_html.append(
            f'<div class="bar-row with-rate" tabindex="0" '
            f'aria-label="{r["provider"]}: {label_val}">'
            f'<span>{r["provider"]}</span>'
            f'<span class="bar-track" aria-hidden="true">{zero_rule}'
            f'<span class="bar-fill{filled}{neg_cls}" style="left:{left_pct:.2f}%;width:{width_pct:.2f}%;--delay:{delay}ms"></span>'
            f"</span>"
            f'<span class="bar-value">{atm.render_readout(label_val)}</span>'
            f'<span style="text-align:right;font-family:var(--font-mono)">{r["within_2"] * 100:.0f}%</span>'
            f"</div>"
        )

    section_title = {
        "miss": "Provider ranking",
        "rate": "Within 2°F",
        "bias": "Temperature bias",
    }[measure]
    st.html(
        f"""
<figure class="deck-card report-glass enter" style="--delay:80ms;margin-top:24px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:28px">{section_title}</h2>
  </div>
  <figcaption style="margin:4px 0 16px;font-size:14px;color:var(--muted)">{caption}</figcaption>
  <div style="margin-bottom:4px;text-align:right;font-family:var(--font-mono);font-size:12px;text-transform:uppercase">Within 2°F</div>
  <div class="bar-list">{''.join(bars_html)}</div>
</figure>
"""
    )


# --- Heatmap ------------------------------------------------------------------

heat = {
    sid: {PROVIDER_NAMES.get(m["provider"], m["provider"]): m["mae_f"] for m in metrics}
    for sid, metrics in groups.items() if sid != "all"
}
if heat:
    providers = sorted({provider for row in heat.values() for provider in row})
    stations_order = [s for s in _stations if s.id in heat]
    max_val = max(max(row.values()) for row in heat.values()) or 1.0

    head_cells = "".join(f"<th scope=\"col\">{p}</th>" for p in providers)
    body_rows: list[str] = []
    for s in stations_order:
        row = heat[s.id]
        cells = []
        for p in providers:
            v = row.get(p)
            if v is None:
                cells.append('<td><span style="color:var(--muted)">—</span></td>')
            else:
                shade = min(100, v / max_val * 100)
                cells.append(
                    f'<td><button aria-label="{s.city}, {p}: {v:.1f}°F" '
                    f'style="background:color-mix(in srgb, var(--blue) {shade * 0.6:.0f}%, var(--wash))">'
                    f'{v:.1f}</button></td>'
                )
        body_rows.append(
            f'<tr><th scope="row">{s.city}</th>{"".join(cells)}</tr>'
        )

    st.html(
        f"""
<figure class="deck-card report-glass enter" style="--delay:160ms;margin-top:24px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:28px">By-city heatmap</h2>
  </div>
  <figcaption style="margin:4px 0 16px;font-size:14px;color:var(--muted)">
    Higher numbers mean the forecast missed by more degrees.
  </figcaption>
  <div style="overflow-x:auto">
    <table class="heatmap" style="min-width:560px">
      <thead><tr><th scope="col" style="text-align:left">Station</th>{head_cells}</tr></thead>
      <tbody>{''.join(body_rows)}</tbody>
    </table>
  </div>
</figure>
"""
    )


# --- Fair comparison aside ---------------------------------------------------

st.html(
    """
<aside class="deck-width enter" style="--delay:240ms;margin-top:32px;border-top:1px solid var(--line);padding-top:24px">
  <h2 style="font-size:22px">What makes it a fair comparison?</h2>
  <p style="margin-top:8px;color:var(--muted);max-width:52rem">
    Same station, same dates, same outcome source, forecasts captured within 10 minutes of
    each other, and at least five shared dates before we publish a score.
  </p>
</aside>
"""
)
