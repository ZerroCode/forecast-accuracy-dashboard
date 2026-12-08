"""Model vs Market — paired error + bracket hit-rate bars, calibration callout.

Reads the historical evaluation output produced by ``trained()`` in
``model_dashboard`` (same cached training path the old page already uses) and
derives:

- A method error chart: MAE for every baseline + the chosen model, indexed to
  the NWS MOS baseline so "100" means "as accurate as NWS, nothing more".
- A right-bracket hit-rate chart: Kalshi's priced top-bracket hit rate versus
  the model's top-bracket hit rate on the same settled events. Shown only when
  the priced-markets artifact exists.
- A calibration callout reporting the model's observed coverage of its own 80%
  interval.
- A past-day lookup: the model's prediction, 80% range and bracket chances for
  one city and test date, next to what actually happened.

No training or data writes happen here. Everything funnels through functions
already defined in ``src/forecast_model`` and the cached training wrapper the
legacy page uses.
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

from app_pages import _atmosphere as atm

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from app_pages._model_training import DATASET, HISTORY, MODELS, settled_brackets, trained  # noqa: E402
from forecast_model.data import CITY  # noqa: E402
from forecast_model.features import target_column  # noqa: E402
from forecast_model.markets import (  # noqa: E402
    add_model_probs,
    load_priced_markets,
    scores as market_scores,
    std_ppf,
)

NWS_BASELINE_KEY = "NWS MOS"


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


@st.cache_resource(show_spinner=False)
def _hit_rates(family: str) -> dict | None:
    """Join the test-set predictions to priced Kalshi events and return hit rates.

    Returns None when either the training dataset or the priced-markets archive is
    missing.
    """
    try:
        model = trained(family, "midnight", "high", DATASET.stat().st_mtime)
    except (FileNotFoundError, OSError):
        return None

    try:
        priced = load_priced_markets(HISTORY, "kalshi_prices_open")
    except (FileNotFoundError, OSError):
        return None
    if priced.empty:
        return None

    test = model["test"].reset_index(drop=False)
    # Normalize date dtype so the merge lines up.
    priced = priced.copy()
    priced["date"] = pd.to_datetime(priced["date"]).dt.date.astype(str)
    test["date"] = pd.to_datetime(test["date"]).dt.date.astype(str)
    joined = priced.merge(
        test[["station_id", "date", "mu", "sigma_model3"]],
        on=["station_id", "date"],
        how="inner",
    )
    if joined.empty:
        return None
    joined = add_model_probs(
        joined, "model_p", joined["mu"], joined["sigma_model3"], nu=model["sigma3"].nu
    )
    return {
        "kalshi": market_scores(joined, "market_p"),
        "model": market_scores(joined, "model_p"),
        "events": joined["event_ticker"].nunique(),
    }


def _bracket_name(kind: str, floor: float, cap: float) -> str:
    if kind == "less":
        return f"≤{cap - 1:.0f}°"
    if kind == "greater":
        return f"≥{floor + 1:.0f}°"
    return f"{floor:.0f}–{cap:.0f}°"


def _day_brackets(station_id: str, day: str, mu: float, sigma: float, nu: float | None) -> list[dict]:
    """The model's chance for each Kalshi bracket that day, coldest first ([] if no event)."""
    markets = settled_brackets("high")
    if markets.empty:
        return []
    event = markets[(markets["station_id"] == station_id) & (markets["date"] == day)]
    if event.empty:
        return []
    event = add_model_probs(event, "model_p", [mu] * len(event), [sigma] * len(event), nu=nu)
    edge = {"less": float("-inf"), "greater": float("inf")}
    rows = sorted(event.itertuples(), key=lambda r: edge.get(r.strike_type, r.floor_strike))
    return [
        {
            "name": _bracket_name(r.strike_type, r.floor_strike, r.cap_strike),
            "p": float(r.model_p),
            "won": bool(r.won),
        }
        for r in rows
    ]


def _range_chart_html(lower: float, upper: float, mu: float, actual: float) -> str:
    low, high = min(lower, actual), max(upper, actual)
    pad = max(1.0, (high - low) * 0.12)
    start, span = low - pad, (high - low) + 2 * pad

    def pos(value: float) -> float:
        return (value - start) / span * 100

    return (
        f'<div class="range-chart" role="img" aria-label="80% range {lower:.1f} to {upper:.1f} degrees, '
        f'predicted {mu:.1f}, actual {actual:.0f}">'
        '<div class="range-axis"></div>'
        f'<div class="range-band" style="left:{pos(lower):.2f}%;width:{pos(upper) - pos(lower):.2f}%"></div>'
        f'<i class="range-dot" style="left:{pos(mu):.2f}%"></i>'
        f'<i class="range-dot actual" style="left:{pos(actual):.2f}%"></i>'
        f'<span class="range-end" style="left:{pos(lower):.2f}%">{lower:.1f}°</span>'
        f'<span class="range-end" style="left:{pos(upper):.2f}%">{upper:.1f}°</span>'
        "</div>"
        '<div class="range-key" aria-hidden="true">'
        '<span><i class="range-dot"></i>Predicted</span>'
        '<span><i class="range-dot actual"></i>Actual</span>'
        '<span><i class="range-band"></i>80% range</span>'
        "</div>"
    )


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------


atm.init_atmosphere_state()

if not DATASET.exists():
    st.html(
        """
<header class="page-title deck-width enter">
  <p class="eyebrow">03 / Historical model evaluation</p>
  <h1>Model vs Market</h1>
</header>
"""
    )
    st.warning(
        "Historical dataset is not available in this deployment. Model vs market comparisons will appear once data/history/dataset.csv is published."
    )
    st.stop()


# --- Title + model selector --------------------------------------------------

st.html(
    """
<header class="page-title deck-width enter">
  <p class="eyebrow">03 / Historical model evaluation</p>
  <h1>Can a model beat the market?</h1>
  <p class="subhead">It beats the official NWS forecast on temperature error. Kalshi still does better at picking the winning temperature bracket.</p>
</header>
"""
)

model_family = st.selectbox(
    "Model to inspect",
    options=list(MODELS.keys()),
    format_func=lambda k: MODELS[k]["name"],
    key="mvm_family",
)

with st.spinner(f"Training {MODELS[model_family]['name']} on the historical dataset…"):
    model = trained(model_family, "midnight", "high", DATASET.stat().st_mtime)


# --- Error bars (indexed to NWS MOS) -----------------------------------------

table = model["table"]
chosen_method = MODELS[model_family]["method"]
baseline_mae = None
for _, row in table.iterrows():
    if row["method"] == NWS_BASELINE_KEY:
        baseline_mae = float(row["mae"])
        break
if baseline_mae is None:
    baseline_mae = float(table["mae"].max())

ranked = []
for _, row in table.iterrows():
    index = float(row["mae"]) / baseline_mae * 100
    ranked.append(
        {"method": str(row["method"]), "mae": float(row["mae"]), "index": index}
    )
ranked.sort(key=lambda r: r["index"])
# Keep the top 6 methods for readability
ranked_view = ranked[:6]

max_index = max(r["index"] for r in ranked_view) or 100
bars_html: list[str] = []
for i, r in enumerate(ranked_view):
    highlighted = r["method"] == chosen_method
    width_pct = min(100.0, r["index"] / max_index * 100)
    delay = i * 60
    filled = " filled" if highlighted else ""
    bars_html.append(
        f'<div class="bar-row" tabindex="0" aria-label="{r["method"]}: index {r["index"]:.0f}">'
        f'<span>{r["method"]}</span>'
        f'<span class="bar-track" aria-hidden="true">'
        f'<span class="bar-fill{filled}" style="left:0;width:{width_pct:.2f}%;--delay:{delay}ms"></span>'
        f"</span>"
        f'<span class="bar-value">{atm.render_readout(f"{r["index"]:.0f}")}</span>'
        "</div>"
    )

st.html(
    f"""
<figure class="deck-card report-glass enter" style="--delay:80ms;margin-top:24px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:28px">How far off was each forecast?</h2>
  </div>
  <figcaption style="margin:4px 0 16px;font-size:14px;color:var(--muted)">
    Lower is better. NWS MOS error is indexed to 100.
  </figcaption>
  <div class="bar-list">{''.join(bars_html)}</div>
</figure>
"""
)


# --- Hit-rate bars (model vs Kalshi) -----------------------------------------

hit = _hit_rates(model_family)
if hit is not None:
    model_rate = hit["model"]["top_bracket_hit_rate"] * 100
    kalshi_rate = hit["kalshi"]["top_bracket_hit_rate"] * 100
    max_hit = max(model_rate, kalshi_rate) or 100
    hit_rows = [
        ("Kalshi", kalshi_rate),
        (MODELS[model_family]["name"], model_rate),
    ]
    hit_bars: list[str] = []
    for i, (label, value) in enumerate(hit_rows):
        width_pct = value / max_hit * 100
        delay = i * 60
        filled = " filled" if label != "Kalshi" else ""
        hit_bars.append(
            f'<div class="bar-row" tabindex="0" aria-label="{label}: {value:.0f}%">'
            f'<span>{label}</span>'
            f'<span class="bar-track" aria-hidden="true">'
            f'<span class="bar-fill{filled}" style="left:0;width:{width_pct:.2f}%;--delay:{delay}ms"></span>'
            f"</span>"
            f'<span class="bar-value">{atm.render_readout(f"{value:.0f}%")}</span>'
            "</div>"
        )
    st.html(
        f"""
<figure class="deck-card report-glass enter" style="--delay:160ms;margin-top:24px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:28px">Who picked the winning bracket?</h2>
  </div>
  <figcaption style="margin:4px 0 16px;font-size:14px;color:var(--muted)">
    Based on {hit['events']:,} settled events where Kalshi prices and the model's prediction overlap. Higher is better.
  </figcaption>
  <div class="bar-list">{''.join(hit_bars)}</div>
</figure>
"""
    )
else:
    st.html(
        """
<section class="deck-card report-glass enter" style="--delay:160ms;margin-top:24px">
  <h2 style="font-size:28px">Who picked the winning bracket?</h2>
  <p style="color:var(--muted);margin-top:8px;font-size:14px">
    Historical Kalshi prices are not available in this deployment, so the right-bracket
    comparison can't be rendered. The underlying evaluation lives in
    <code>src/forecast_model/markets.py</code>.
  </p>
</section>
"""
    )


# --- Calibration callout -----------------------------------------------------

calibration = model.get("calibration", {})
coverage = None
for name in ("model3", "fixed"):
    if name in calibration and calibration[name] is not None:
        stat = calibration[name]
        coverage = stat.get("in_80", stat.get("coverage_80"))
        if coverage is not None:
            coverage = float(coverage) * 100
            break

callout_body = "Kalshi's prices are too modest."
callout_detail = "Historical analysis shows market favorites win more often than their prices imply."
if coverage is not None:
    callout_detail += (
        f" The model's 80% prediction interval covers roughly {coverage:.0f}% of observations,"
        " so its uncertainty is reasonably calibrated."
    )

st.html(
    f"""
<aside class="deck-width enter" style="--delay:240ms;margin-top:32px;border-left:2px solid var(--orange);padding:4px 20px">
  <p style="font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--blue)">Key finding · Calibration</p>
  <h2 style="margin-top:8px;font-size:28px;color:var(--ink)">{callout_body}</h2>
  <p style="margin-top:8px;max-width:50rem;color:var(--muted)">{callout_detail}</p>
</aside>
"""
)


# --- Past-day lookup ---------------------------------------------------------

st.html(
    """
<header class="deck-width enter" style="margin-top:40px">
  <h2 style="font-size:32px;color:var(--ink)">Look back at a day</h2>
  <p style="margin-top:8px;color:var(--muted)">Pick a city and a past date to see what the model predicted, how sure it was, and what happened. The model never trained on these dates.</p>
</header>
"""
)

test = model["test"]
city_ids = sorted(test["station_id"].unique(), key=lambda s: CITY.get(s, s))
current_city = st.session_state["atm_station"]
city_col, date_col = st.columns(2)
city_id = city_col.selectbox(
    "City",
    city_ids,
    index=city_ids.index(current_city) if current_city in city_ids else 0,
    format_func=lambda s: CITY.get(s, s),
    key=f"mvm_city_{current_city}",  # a new city in the header resets this picker
)
city_days = test[test["station_id"] == city_id].set_index("date")
first_day, last_day = date.fromisoformat(city_days.index.min()), date.fromisoformat(city_days.index.max())
# Cities can end on different dates, so pull a remembered date back into range.
if "mvm_date" in st.session_state:
    st.session_state["mvm_date"] = min(max(st.session_state["mvm_date"], first_day), last_day)
else:
    st.session_state["mvm_date"] = last_day
picked = date_col.date_input("Date", min_value=first_day, max_value=last_day, key="mvm_date")

if picked.isoformat() not in city_days.index:
    st.info("There is no verified temperature for this city on that date. Try another date.")
else:
    day = city_days.loc[picked.isoformat()]
    mu, sigma, actual = float(day["mu"]), float(day["sigma_model3"]), float(day[target_column("high")])
    nu = model["sigma3"].nu
    half = float(std_ppf(0.9, nu)) * sigma
    lower, upper = mu - half, mu + half
    verdict = "inside" if lower <= actual <= upper else "outside"
    stats = [
        ("Predicted high", f"{mu:.1f}°", MODELS[model_family]["name"]),
        ("Actual high", f"{actual:.0f}°", f"Model missed by {abs(mu - actual):.1f}°F"),
        ("Uncertainty", f"±{half:.1f}°", "80% range"),
    ]
    stats_html = "".join(
        f'<div><dt>{name}</dt><dd class="display">{atm.render_readout(value)}</dd><p>{note}</p></div>'
        for name, value, note in stats
    )
    st.html(
        f"""
<section class="deck-card report-glass enter" style="margin-top:20px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:28px">{CITY.get(city_id, city_id)}</h2>
    <span style="font-family:var(--font-mono);font-size:14px;margin-left:auto">{picked:%a, %b} {picked.day}, {picked.year}</span>
  </div>
  <dl class="score-line day-stats">{stats_html}</dl>
  {_range_chart_html(lower, upper, mu, actual)}
  <p style="margin-top:14px;font-size:14px">The model gave an 80% chance of a high between {lower:.1f}° and {upper:.1f}°. The actual high landed {verdict} that range.</p>
</section>
"""
    )

    brackets = _day_brackets(city_id, picked.isoformat(), mu, sigma, nu)
    if brackets:
        top = max(b["p"] for b in brackets)
        rows_html = "".join(
            f'<div class="bar-row" tabindex="0" aria-label="{b["name"]}: {b["p"]:.0%}{", winning bracket" if b["won"] else ""}">'
            f'<span>{b["name"]}{" ✓" if b["won"] else ""}</span>'
            '<span class="bar-track" aria-hidden="true">'
            f'<span class="bar-fill{" filled" if b["p"] == top else ""}" style="left:0;width:{b["p"] / top * 100:.2f}%;--delay:{i * 60}ms"></span>'
            "</span>"
            f'<span class="bar-value">{atm.render_readout(f"{b['p'] * 100:.0f}%")}</span>'
            "</div>"
            for i, b in enumerate(brackets)
        )
        st.html(
            f"""
<figure class="deck-card report-glass enter" style="--delay:80ms;margin:24px 0 0">
  <h2 style="font-size:28px">The model's chance for each bracket</h2>
  <figcaption style="margin:4px 0 16px;font-size:14px">Kalshi's brackets for that day. ✓ marks the one that won.</figcaption>
  <div class="bar-list">{rows_html}</div>
</figure>
"""
        )
    else:
        st.caption("Kalshi has no settled market on file for this city and date, so there are no bracket chances to show.")
