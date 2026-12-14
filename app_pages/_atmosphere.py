"""Station settings, live weather, and shared readouts for the dashboard."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Iterable

import requests
import streamlit as st

# ---------------------------------------------------------------------------
# Stations
# ---------------------------------------------------------------------------

STATIONS_PATH = Path(__file__).resolve().parents[1] / "config/stations.csv"
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


@dataclass(frozen=True)
class Station:
    id: str
    city: str
    name: str
    latitude: float
    longitude: float
    timezone: str
    nws_code: str
    ncei_id: str


@st.cache_data(show_spinner=False)
def load_stations() -> list[Station]:
    rows: list[Station] = []
    with STATIONS_PATH.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row.get("active", "true").lower() != "true":
                continue
            rows.append(
                Station(
                    id=row["station_id"],
                    city=row["city"],
                    name=row["station_name"],
                    latitude=float(row["latitude"]),
                    longitude=float(row["longitude"]),
                    timezone=row["timezone"],
                    nws_code=row["nws_station_id"],
                    ncei_id=row["ncei_station_id"],
                )
            )
    return rows


def station_by_id(stations: Iterable[Station], station_id: str) -> Station:
    for station in stations:
        if station.id == station_id:
            return station
    raise KeyError(station_id)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------

DEFAULT_STATION_ID = "nyc_central_park"
DEFAULT_THEME = "dark"
DEFAULT_SKY_PREVIEW = "live"


def init_atmosphere_state() -> None:
    """Populate first-visit defaults. Safe to call on every rerun."""
    st.session_state.setdefault("atm_theme", DEFAULT_THEME)
    st.session_state.setdefault("atm_sky_preview", DEFAULT_SKY_PREVIEW)
    st.session_state.setdefault("atm_station", DEFAULT_STATION_ID)


# ---------------------------------------------------------------------------
# Open-Meteo fetch (cached)
# ---------------------------------------------------------------------------


class _WeatherUnavailable(Exception):
    """Raised inside the cached fetch so a failure is never cached."""


def fetch_station_weather(latitude: float, longitude: float, tz: str) -> dict | None:
    """Return a trimmed view of the latest Open-Meteo forecast, or None on error.

    Successes are cached for ten minutes per (lat, lon, tz); failures are not, so
    one slow or rate-limited request doesn't blank the reading for ten minutes.
    """
    try:
        return _fetch_station_weather_cached(latitude, longitude, tz)
    except _WeatherUnavailable:
        return None


@st.cache_data(ttl=600, show_spinner=False)
def _fetch_station_weather_cached(latitude: float, longitude: float, tz: str) -> dict:
    # Open-Meteo's free tier needs no API key. st.cache_data doesn't store a call
    # that raises, so every failure path raises _WeatherUnavailable.
    try:
        response = requests.get(
            OPEN_METEO_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,weather_code,is_day",
                "daily": "temperature_2m_max,temperature_2m_min",
                "forecast_days": 1,
                "timezone": tz,
                "temperature_unit": "fahrenheit",
            },
            timeout=6,
        )
        response.raise_for_status()
        payload = response.json()
    except (requests.RequestException, ValueError) as exc:
        raise _WeatherUnavailable from exc

    current = payload.get("current") or {}
    daily = payload.get("daily") or {}
    temp = current.get("temperature_2m")
    code = current.get("weather_code")
    if not isinstance(temp, (int, float)) or not isinstance(code, (int, float)):
        raise _WeatherUnavailable
    return {
        "temperature_f": float(temp),
        "weather_code": int(code),
        "is_day": bool(current.get("is_day", 1)),
        "high_f": _first(daily.get("temperature_2m_max")),
        "low_f": _first(daily.get("temperature_2m_min")),
    }


def _first(values):
    if isinstance(values, list) and values:
        return values[0]
    return None


def render_readout(value: str) -> str:
    return f'<span class="readout">{escape(value, quote=False)}</span>'
