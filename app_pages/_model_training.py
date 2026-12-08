"""Shared training + evaluation wrapper for the historical forecast model.

Both the legacy `model_dashboard.py` page and the new atmosphere Model vs Market
page call ``trained()`` here. It is a pure data layer — no Streamlit widgets
render from this module, so it is safe to import.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from forecast_model.data import CUTOFFS, load_dataset, split  # noqa: E402
from forecast_model.evaluation import baselines, climatology, score  # noqa: E402
from forecast_model.features import build_features, target_column, uncertainty_features  # noqa: E402
from forecast_model.markets import (  # noqa: E402
    MIN_SIGMA, add_model_probs, complete_events, load_priced_markets, load_settled_markets, scores,
)
from forecast_model.models import candidates, fit_family  # noqa: E402
from forecast_model.uncertainty import fit_sigma, prob_scores  # noqa: E402

HISTORY = ROOT / "data" / "history"
DATASET = HISTORY / "dataset.csv"

MODELS = {
    "ridge": {
        "name": "Ridge regression",
        "method": "ML: Ridge regression",
        "description": (
            "A linear blend of the source forecasts, their trailing biases, ensemble "
            "statistics, persistence and season. Inputs are imputed and standardized, "
            "cities are one-hot encoded, and the L2 strength is chosen on validation."
        ),
        "inputs": "Impute missing values (with indicators), standardize, one-hot city",
    },
    "boost": {
        "name": "Gradient boosting",
        "method": "ML: Gradient boosting",
        "description": (
            "Histogram gradient-boosted trees over the same features, so the blend can "
            "change with season, source spread and city. Learning rate and tree depth "
            "are chosen on validation."
        ),
        "inputs": "Raw values (trees handle missing values), one-hot city",
    },
}
SIGMAS = {"model3": "Daily (Model 3)", "fixed": "Fixed by city"}


@st.cache_data(show_spinner=False)
def dataset(mtime: float) -> pd.DataFrame:
    return load_dataset(DATASET)


@st.cache_data(show_spinner=False)
def settled_brackets(metric: str) -> pd.DataFrame:
    return load_settled_markets(HISTORY, metric)


@st.cache_resource(show_spinner=False, max_entries=8)
def trained(family: str, cutoff_name: str, metric: str, mtime: float) -> dict:
    """Train one model family and its Model 3 uncertainty, then score both on the test period."""
    cutoff = CUTOFFS[cutoff_name]
    df, features = build_features(dataset(mtime), metric, cutoff)
    df, sigma_features = uncertainty_features(df, metric, cutoff)
    target = target_column(metric)
    train, val, test = split(df.dropna(subset=[target]))
    columns = features + ["station_id"]
    models = candidates(features)[family]
    fit = fit_family(models, columns, target, train, val, test)
    sigma3 = fit_sigma(models[fit.name], columns, target, sigma_features, train, val, test)

    methods = {
        MODELS[family]["method"]: fit.test_pred,
        **baselines(test, metric, cutoff, climatology(pd.concat([train, val]), target)),
    }
    table, per_city = score(methods, test[target], test["station_id"])
    fixed = test["station_id"].map(fit.sigma).clip(lower=MIN_SIGMA)
    return {
        "fit": fit,
        "sigma3": sigma3,
        "pipeline": models[fit.name],
        "table": table,
        "per_city": per_city,
        "calibration": {
            "fixed": prob_scores(test[target], fit.test_pred, fixed),
            "model3": prob_scores(test[target], fit.test_pred, sigma3.test_sigma, sigma3.nu),
        },
        "test": test.assign(mu=fit.test_pred, sigma_fixed=fixed, sigma_model3=sigma3.test_sigma),
        "sizes": {"train": len(train), "val": len(val), "test": len(test)},
    }


def market_file_times(directory: Path) -> tuple[tuple[str, int], ...]:
    return tuple((p.name, p.stat().st_mtime_ns) for p in sorted(directory.glob("*.csv")))


@st.cache_data(show_spinner=False, max_entries=8)
def hit_rates(family: str, cutoff_name: str, dataset_mtime: float,
              price_times: tuple, settlement_times: tuple, metric: str = "high") -> dict | None:
    """Compare the model and market at the same cutoff on events with a priced winner."""
    try:
        priced = load_priced_markets(HISTORY, CUTOFFS[cutoff_name].prices_dir)
    except OSError:
        return None
    if priced.empty:
        return None
    priced = complete_events(priced[priced["metric"] == metric])
    if priced.empty:
        return None

    model = trained(family, cutoff_name, metric, dataset_mtime)
    test = model["test"][["station_id", "date", "mu", "sigma_model3"]]
    joined = priced.merge(test, on=["station_id", "date"], validate="many_to_one")
    if joined.empty:
        return None
    joined = add_model_probs(joined, "model_p", joined["mu"], joined["sigma_model3"], nu=model["sigma3"].nu)
    return {
        "kalshi": scores(joined, "market_p"),
        "model": scores(joined, "model_p"),
        "events": joined["event_ticker"].nunique(),
    }
