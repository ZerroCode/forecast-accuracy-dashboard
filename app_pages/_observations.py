"""Completed daily station observations from the Regional Climate Centers."""

from datetime import date
from math import isfinite

import requests
import streamlit as st


@st.cache_data(ttl=900, max_entries=64, show_spinner=False)
def recent_observation(station_id: str, start: date, end: date) -> dict | None:
    query = {
        "sid": station_id, "sdate": start.isoformat(), "edate": end.isoformat(),
        "meta": "sids", "elems": [{"name": name, "add": "f"} for name in ("maxt", "mint")],
    }
    try:
        response = requests.post("https://data.rcc-acis.org/StnData", json=query, timeout=5)
        response.raise_for_status()
        payload = response.json()
        if station_id not in {sid.split()[0] for sid in payload["meta"]["sids"]}:
            return None
        latest = None
        for day, high, low in payload["data"]:
            if not start.isoformat() <= day <= end.isoformat() or high[1].strip() or low[1].strip():
                continue
            try:
                maximum, minimum = float(high[0]), float(low[0])
            except (TypeError, ValueError):
                continue
            if isfinite(minimum) and isfinite(maximum) and minimum <= maximum:
                if latest is None or day > latest["target_date_local"]:
                    latest = {"target_date_local": day, "actual_high_f": maximum,
                              "actual_low_f": minimum, "source": "RCC ACIS observation"}
        return latest
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError, AttributeError):
        return None
