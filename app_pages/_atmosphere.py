"""Station settings, live weather, and shared readouts for the dashboard."""

from __future__ import annotations

import csv
import logging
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
logger = logging.getLogger(__name__)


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


def fetch_station_weather(
    latitude: float, longitude: float, tz: str, nws_code: str | None = None
) -> dict | None:
    """Return a trimmed view of the current weather, or None on error.

    Open-Meteo is tried first. It limits requests per IP, and Streamlit Cloud
    shares IPs between apps, so the hosted site can be refused; the NWS station
    feed is the fallback. Successes are cached for ten minutes; failures are not.
    """
    try:
        return _fetch_station_weather_cached(latitude, longitude, tz)
    except _WeatherUnavailable as exc:
        logger.warning("Open-Meteo reading failed: %r", exc.__cause__ or exc)
    if nws_code:
        try:
            return _fetch_nws_observation_cached(nws_code)
        except _WeatherUnavailable as exc:
            logger.warning("NWS reading failed for %s: %r", nws_code, exc.__cause__ or exc)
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


# NWS icon names (https://api.weather.gov/icons) mapped to the WMO codes the
# sky scenes and condition labels already understand.
_NWS_ICON_CODES = {
    **dict.fromkeys(("skc", "wind_skc", "hot", "cold"), 0),
    **dict.fromkeys(("few", "wind_few"), 1),
    **dict.fromkeys(("sct", "wind_sct"), 2),
    **dict.fromkeys(("bkn", "ovc", "wind_bkn", "wind_ovc"), 3),
    **dict.fromkeys(("fog", "haze", "smoke", "dust"), 45),
    **dict.fromkeys(("rain", "rain_showers", "rain_showers_hi", "fzra", "rain_fzra"), 63),
    **dict.fromkeys(("snow", "blizzard", "rain_snow", "snow_sleet", "sleet",
                     "snow_fzra", "rain_sleet"), 73),
    **dict.fromkeys(("tsra", "tsra_sct", "tsra_hi", "tornado", "hurricane",
                     "tropical_storm"), 95),
}


@st.cache_data(ttl=600, show_spinner=False)
def _fetch_nws_observation_cached(nws_code: str) -> dict:
    try:
        response = requests.get(
            f"https://api.weather.gov/stations/{nws_code}/observations",
            params={"limit": 6},
            headers={"User-Agent": "forecast-accuracy-dashboard", "Accept": "application/geo+json"},
            timeout=6,
        )
        response.raise_for_status()
        observations = [f.get("properties") or {} for f in response.json().get("features") or []]
    except (requests.RequestException, ValueError) as exc:
        raise _WeatherUnavailable from exc

    # The newest observation can lack a temperature or an icon, so take each
    # from the newest observation that has it.
    temp_c = next((o["temperature"]["value"] for o in observations
                   if isinstance((o.get("temperature") or {}).get("value"), (int, float))), None)
    observed = next((o for o in observations if o.get("icon")), None)
    if temp_c is None or observed is None:
        raise _WeatherUnavailable
    # e.g. https://api.weather.gov/icons/land/night/rain,40?size=medium
    parts = observed["icon"].split("?")[0].split("/")
    is_day = "night" not in parts
    token = parts[parts.index("day" if is_day else "night") + 1].split(",")[0] if (
        "day" in parts or "night" in parts) else ""
    code = _NWS_ICON_CODES.get(token, 3)
    if code in (63, 73) and "light" in (observed.get("textDescription") or "").lower():
        code -= 2
    return {
        "temperature_f": temp_c * 9 / 5 + 32,
        "weather_code": code,
        "is_day": is_day,
        "high_f": None,
        "low_f": None,
    }


def _first(values):
    if isinstance(values, list) and values:
        return values[0]
    return None


def render_readout(value: str) -> str:
    return f'<span class="readout">{escape(value, quote=False)}</span>'
