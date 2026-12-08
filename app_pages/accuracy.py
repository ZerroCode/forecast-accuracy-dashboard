"""Accuracy — atmosphere-skinned provider ranking + by-city heatmap.

Reads the aggregate ``data/verification/{daily,market}/accuracy.json`` files
that the collection pipeline already writes. It never touches the raw forecast
archives, so no individual predictions or errors are exposed.

The collection-health view lives on the How It Works page.
"""

from __future__ import annotations

from datetime import datetime
from html import escape
from math import ceil
from zoneinfo import ZoneInfo

import streamlit as st

from app_pages import _atmosphere as atm
from app_pages._accuracy_charts import quality_color, quality_legend, ranking_bars, value_label
from app_pages._reports import REPORT_LABELS, latest_report
from weather_pipeline.live_report import CAPTURE_WINDOWS, PROVIDER_NAMES
from weather_pipeline.verification import COMPARISON_TOLERANCE, MIN_SCORE_DATES


MEASURES = {
    "miss": ("Mean absolute error", "mae_f", "Which providers miss by the fewest degrees?",
             "Mean absolute error counts every miss in degrees. Shorter bars are better."),
    "rate": ("Within 2°F", "within_2f", "Who gets within 2°F most often?",
             "The hit rate is the share of forecasts within 2°F of the verified temperature. Longer bars are better."),
    "bias": ("Signed bias", "bias_f", "Which providers run warm or cool?",
             "Negative values run cool and positive values run warm. Providers closest to zero rank first. "
             "Warm and cool misses can cancel each other out."),
}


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
  <p class="subhead">Compare forecasts of daily highs and lows against the same verified outcomes within each ranking.</p>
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
        options=list(MEASURES),
        format_func=lambda key: MEASURES[key][0],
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

measure_name, field, question, explanation = MEASURES[measure]
all_groups = accuracy["groups"]
if not all_groups:
    st.info("Waiting for comparable forecasts with verified outcomes.")
    st.stop()

# Include comparisons with only lows or pending observations. Prefer the
# largest published all-station sample when choosing the initial view.
sample_sizes = {}
for group in all_groups:
    pair = (group["cohort"], group["outcome_source"])
    cases = group["common_cases"] if group["station_id"] == "all" and group["status"] == "scored" else 0
    sample_sizes[pair] = max(cases, sample_sizes.get(pair, 0))
comparison = st.selectbox(
    "Capture window and outcome source",
    sorted(sample_sizes, key=lambda pair: (-sample_sizes[pair], pair)),
    format_func=_comparison_label,
    key="acc_comparison",
)
groups = {(g["metric"], g["station_id"]): g for g in all_groups
          if (g["cohort"], g["outcome_source"]) == comparison}
temperatures = {"high": "Daily highs", "low": "Daily lows"}


def sample_label(group: dict) -> str:
    cases = group["common_cases"]
    label = f"{cases:,} shared station-day{'s' if cases != 1 else ''}"
    dates = group.get("distinct_dates")
    if dates is not None:
        label += f" · {dates:,} target date{'s' if dates != 1 else ''}"
    return label


def provider(row: dict) -> str:
    return PROVIDER_NAMES.get(row["provider"], row["provider"])


station_groups = {metric: groups.get((metric, station_choice)) for metric in temperatures}
values = [abs(row[field]) for group in station_groups.values() if group and group["status"] == "scored"
          for row in group["metrics"]]
axis_limit = 1 if measure == "rate" else max(1, ceil(max(values, default=0)))
st.html(f'<header class="accuracy-section"><h2>{question}</h2><p>{explanation}</p></header>')
panels = []
for metric, title in temperatures.items():
    group = station_groups[metric]
    if group and group["status"] == "scored":
        entries = [(provider(row), row[field]) for row in group["metrics"]]
        entries.sort(key=lambda item: (-item[1] if measure == "rate" else abs(item[1]), item[0]))
        contents = f'<p class="sample-count">{sample_label(group)}</p>' + ranking_bars(entries, measure, axis_limit)
    elif group:
        contents = f'<p>Waiting for more comparable dates.</p><p class="sample-count">{sample_label(group)}</p>'
    else:
        contents = "<p>No verified sample for this selection.</p>"
    panels.append(f'<section class="deck-card ranking-panel" data-temperature="{metric}"><h3>{title}</h3>{contents}</section>')
st.html(f'<div class="ranking-pair">{"".join(panels)}</div>{quality_legend(measure)}')

# The scorecards expose all published statistics, independent of the chart measure.
with st.expander("Provider scorecards"):
    for metric, title in temperatures.items():
        group = station_groups[metric]
        if not group or group["status"] != "scored":
            st.caption(f"{title} · No published scores for this selection.")
            continue
        table = []
        for row in sorted(group["metrics"], key=lambda r: (r["mae_f"], provider(r))):
            within_one = row.get("within_1f")
            cases = row["n"] if row.get("n") is not None else group["common_cases"]
            table.append(
                f'<tr><th scope="row">{escape(provider(row))}</th><td>{value_label("miss", row["mae_f"])}</td>'
                f'<td>{value_label("bias", row["bias_f"])}</td>'
                f'<td>{value_label("rate", within_one) if within_one is not None else "—"}</td>'
                f'<td>{value_label("rate", row["within_2f"])}</td><td>{cases:,}</td></tr>'
            )
        st.html(f'<div class="accuracy-table-scroll"><table class="accuracy-table"><caption>{title}</caption>'
                '<thead><tr><th>Provider</th><th>Mean absolute error</th><th>Signed bias</th>'
                '<th>Within 1°F</th><th>Within 2°F</th><th>Cases</th></tr></thead>'
                f'<tbody>{"".join(table)}</tbody></table></div>')

# The city matrix holds the capture window, outcome source, and measure fixed.
st.html('<header class="accuracy-section"><h2>How does accuracy vary by city?</h2></header>')
map_metric = st.radio("City breakdown", list(temperatures), format_func=temperatures.get,
                      horizontal=True, key="acc_map_metric")
city_rows = {s.id: {provider(row): row[field] for row in group["metrics"]} for s in _stations
             if (group := groups.get((map_metric, s.id))) and group["status"] == "scored"}
if not city_rows:
    st.info("No city has enough shared dates for this temperature and comparison.")
else:
    providers = sorted({name for row in city_rows.values() for name in row})
    headers = "".join(f'<th scope="col">{escape(name)}</th>' for name in providers)
    body = []
    for station in _stations:
        values = city_rows.get(station.id, {})
        cells = []
        for name in providers:
            value = values.get(name)
            if value is None:
                cells.append('<td aria-label="No published score">—</td>')
            else:
                label = value_label(measure, value)
                cells.append(f'<td aria-label="{escape(station.city)}, {escape(name)}: {label}">'
                             f'<span class="heat-value" style="background:{quality_color(measure, value)}">{label}</span></td>')
        body.append(f'<tr><th scope="row">{escape(station.city)}</th>{"".join(cells)}</tr>')
    st.html(f'<figure class="deck-card report-glass city-matrix"><div class="accuracy-table-scroll">'
            f'<table class="accuracy-table"><caption>{temperatures[map_metric]} · {measure_name} by city</caption>'
            f'<thead><tr><th scope="col">Station</th>{headers}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'
            f'{quality_legend(measure)}<figcaption>Each city uses its own shared station-days. A dash means no published score.</figcaption></figure>')

minimum_dates = accuracy.get("minimum_distinct_dates", MIN_SCORE_DATES)
tolerance_minutes = accuracy.get("comparison_tolerance_seconds", COMPARISON_TOLERANCE) / 60
st.caption("Each ranking uses the same station-days, outcome source and capture window for every provider. "
           f"Scores require at least {minimum_dates} shared target dates and captures within {tolerance_minutes:g} minutes of each other.")
