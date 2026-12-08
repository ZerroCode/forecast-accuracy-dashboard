"""Kalshi temperature bracket labels and live settlement lookups."""
from __future__ import annotations

from datetime import date

from weather_pipeline.verification import Outcomes
from weather_pipeline.windows import standard_day


def bracket_name(kind: str, floor: float | None, cap: float | None) -> str | None:
    if kind == "less" and cap is not None:
        return f"≤{cap - 1:.0f}°"
    if kind == "greater" and floor is not None:
        return f"≥{floor + 1:.0f}°"
    if kind == "between" and floor is not None and cap is not None:
        return f"{floor:.0f}–{cap:.0f}°"
    return None


def winning_bracket(rows: list[dict], station: str, day: date, metric: str, zone: str) -> str | None:
    key = (station, day.isoformat(), metric)
    # A contract can have several archived rule revisions. Use the same latest
    # version and settlement-window checks as the verification pipeline.
    contracts = Outcomes(rows, []).by_day.get(key, [])
    status, _, _ = Outcomes.settlement(contracts, *key, standard_day(day, zone))
    if status != "ready":
        return None
    winners = [r for r in contracts if r["result"] == "yes"]
    if len(winners) != 1:
        return None
    winner = winners[0]
    return bracket_name(winner["strike_type"], winner.get("floor_strike"), winner.get("cap_strike"))
