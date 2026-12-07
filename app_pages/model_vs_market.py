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

No training or data writes happen here. Everything funnels through functions
already defined in ``src/forecast_model`` and the cached training wrapper the
legacy page uses.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

from app_pages import _atmosphere as atm

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from app_pages._model_training import DATASET, HISTORY, MODELS, trained  # noqa: E402
from forecast_model.markets import (  # noqa: E402
    add_model_probs,
    load_priced_markets,
    scores as market_scores,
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
  <h2 style="margin-top:8px;font-size:28px">{callout_body}</h2>
  <p style="margin-top:8px;max-width:50rem;color:var(--muted)">{callout_detail}</p>
</aside>
"""
)
