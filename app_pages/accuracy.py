"""Accuracy — atmosphere-skinned provider ranking + by-city heatmap.

Reads the aggregate ``data/verification/{daily,market}/accuracy.json`` files
that the collection pipeline already writes. It never touches the raw forecast
archives, so no individual predictions or errors are exposed.

The deeper collection-health view lives on the How It Works page. The
original 3-tab provider_accuracy.py is kept in the file tree as a reference
build and is covered by its own unit tests.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import streamlit as st

from app_pages import _atmosphere as atm

ROOT = Path(__file__).resolve().parents[1]
REPORTS_ROOT = ROOT / "data/verification"
REPORT_LABELS = {"daily": "Daily report", "market": "Market-open report"}
PROVIDER_NAMES = {
    "nws": "NWS",
    "open_meteo": "Open-Meteo",
    "openweathermap": "OpenWeather",
    "pirate_weather": "Pirate Weather",
    "visual_crossing": "Visual Crossing",
    "tomorrow_io": "Tomorrow.io",
    "weatherbit": "Weatherbit",
    "meteosource": "Meteosource",
}


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------


def _mtimes(kind: str) -> tuple[int, int]:
    folder = REPORTS_ROOT / kind
    files = (folder / "accuracy.json", folder / "health.json")
    return tuple(p.stat().st_mtime_ns if p.exists() else 0 for p in files)


@st.cache_data(show_spinner=False)
def _load(kind: str, mtimes: tuple[int, int]) -> dict | None:
    folder = REPORTS_ROOT / kind
    acc_path = folder / "accuracy.json"
    if not acc_path.exists():
        return None
    try:
        acc = json.loads(acc_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    if acc.get("schema_version") != 1:
        return None
    return acc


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


def _group_rows(accuracy: dict, station_id: str, metric: str) -> list[dict]:
    """Return every scored provider row for a station + metric, one per provider."""
    rows: list[dict] = []
    for group in accuracy.get("groups", []):
        if group.get("status") != "scored":
            continue
        if group.get("station_id") != station_id:
            continue
        if group.get("metric") != metric:
            continue
        for m in group.get("metrics", []):
            rows.append(
                {
                    "cohort": group.get("cohort"),
                    "outcome_source": group.get("outcome_source"),
                    "provider": PROVIDER_NAMES.get(m["provider"], m["provider"]),
                    "mae": float(m["mae_f"]),
                    "bias": float(m["bias_f"]),
                    "within_2": float(m.get("within_2f") or 0),
                    "n": int(m.get("n") or 0),
                }
            )
    return rows


def _heatmap_data(accuracy: dict, stations: list[atm.Station], metric: str) -> dict:
    """Return {station_id: {provider_name: mae_f}} + the set of providers seen."""
    cells: dict[str, dict[str, float]] = {}
    providers: set[str] = set()
    for group in accuracy.get("groups", []):
        if group.get("status") != "scored":
            continue
        if group.get("metric") != metric:
            continue
        sid = group.get("station_id")
        if sid == "all":
            continue
        row = cells.setdefault(sid, {})
        for m in group.get("metrics", []):
            name = PROVIDER_NAMES.get(m["provider"], m["provider"])
            providers.add(name)
            row[name] = float(m["mae_f"])
    return {"cells": cells, "providers": sorted(providers)}


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------


atm.init_atmosphere_state()
_stations = atm.load_stations()

daily = _load("daily", _mtimes("daily"))
market = _load("market", _mtimes("market"))

if daily is None and market is None:
    st.error("No readable published report is available.")
    st.stop()

if daily is None:
    st.warning("Daily weather workflow report unavailable.")
if market is None:
    st.warning("Market openings workflow report unavailable.")

accuracy = daily or market
report_kind = "daily" if accuracy is daily else "market"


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

rows = _group_rows(accuracy, station_choice, "high")
if not rows:
    st.info("No scored providers for this station yet.")
else:
    # Pick the best cohort/source for display (prefer the one with most cases)
    best_cohort = max({(r["cohort"], r["outcome_source"]) for r in rows}, key=lambda k: sum(r["n"] for r in rows if (r["cohort"], r["outcome_source"]) == k))
    rows = [r for r in rows if (r["cohort"], r["outcome_source"]) == best_cohort]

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

heat = _heatmap_data(accuracy, _stations, "high")
if heat["cells"]:
    stations_order = [s for s in _stations if s.id in heat["cells"]]
    max_val = 0.0
    for row in heat["cells"].values():
        for v in row.values():
            max_val = max(max_val, v)
    max_val = max_val or 1.0

    head_cells = "".join(f"<th scope=\"col\">{p}</th>" for p in heat["providers"])
    body_rows: list[str] = []
    for s in stations_order:
        row = heat["cells"][s.id]
        cells = []
        for p in heat["providers"]:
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
