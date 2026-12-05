"""Shared helpers for the atmosphere redesign.

Exposes:

* Session-state defaults and widgets (theme, sky preview, city)
* A cached Open-Meteo fetcher for the current weather at a station
* Ports of the Figma Make `getWeather` / phase / horizon logic
* HTML renderers for the fixed sky stage, the sticky masthead, and the
  "Readout" rolling-digit numerals used throughout the design
* A small root-level CSS variable injector so Streamlit chrome follows the
  current theme

Nothing here touches collection, scoring, or data files beyond reading
``config/stations.csv``.
"""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
from zoneinfo import ZoneInfo

import requests
import streamlit as st

# ---------------------------------------------------------------------------
# Stations
# ---------------------------------------------------------------------------

STATIONS_PATH = Path("config/stations.csv")
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


@dataclass(frozen=True)
class Station:
    id: str
    city: str
    state: str
    name: str
    latitude: float
    longitude: float
    timezone: str
    nws_code: str
    ncei_id: str

    @property
    def label(self) -> str:
        return f"{self.city} ({self.nws_code})"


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
                    state=row["state"],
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


@st.cache_data(ttl=600, show_spinner=False)
def fetch_station_weather(latitude: float, longitude: float, tz: str) -> dict | None:
    """Return a trimmed view of the latest Open-Meteo forecast, or None on error.

    Cached for ten minutes per (lat, lon, tz). Open-Meteo's free tier requires no
    API key and allows attribution-light use for small sites.
    """
    try:
        response = requests.get(
            OPEN_METEO_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,weather_code,is_day",
                "daily": "temperature_2m_max,temperature_2m_min,sunrise,sunset",
                "forecast_days": 1,
                "timezone": tz,
                "temperature_unit": "fahrenheit",
            },
            timeout=4,
        )
        response.raise_for_status()
        payload = response.json()
    except (requests.RequestException, ValueError):
        return None

    current = payload.get("current") or {}
    daily = payload.get("daily") or {}
    temp = current.get("temperature_2m")
    code = current.get("weather_code")
    if not isinstance(temp, (int, float)) or not isinstance(code, (int, float)):
        return None
    return {
        "temperature_f": float(temp),
        "weather_code": int(code),
        "is_day": bool(current.get("is_day", 1)),
        "high_f": _first(daily.get("temperature_2m_max")),
        "low_f": _first(daily.get("temperature_2m_min")),
        "sunrise": _first(daily.get("sunrise")),
        "sunset": _first(daily.get("sunset")),
    }


def _first(values):
    if isinstance(values, list) and values:
        return values[0]
    return None


# ---------------------------------------------------------------------------
# Scene + phase logic (port of Sky.tsx)
# ---------------------------------------------------------------------------

SCENES: tuple[tuple[str, str], ...] = (
    ("rain", "Rain"),
    ("snow", "Snow"),
    ("day", "Clear day"),
    ("night", "Clear night"),
    ("cloud", "Cloudy"),
    ("fog", "Fog"),
    ("sunrise", "Sunrise"),
    ("sunset", "Sunset"),
)


def get_weather_scene(code: int, is_day: bool, phase: str, horizon: str | None) -> tuple[str, str]:
    """Port of Figma Make `getWeather` — returns (scene_id, condition_label)."""
    if code in (71, 73, 75, 77, 85, 86):
        return "snow", "Light snow" if code == 71 else "Snow"
    if code in (45, 48):
        return "fog", "Fog"
    if code >= 51:
        if code >= 95:
            return "rain", "Thunderstorms"
        if code in (51, 53, 55, 61, 80):
            return "rain", "Light rain"
        return "rain", "Rain"
    if code >= 2:
        return "cloud", "Partly cloudy" if code == 2 else "Cloudy"
    # Clear / mostly clear
    scene = horizon or ("day" if is_day and phase != "night" else "night")
    label = "Mostly clear" if code == 1 else ("Sunny" if is_day else "Clear")
    return scene, label


def compute_phase(local_minutes: int, sunrise_minutes: int, sunset_minutes: int) -> str:
    if local_minutes < sunrise_minutes or local_minutes >= sunset_minutes:
        return "night"
    if local_minutes < 12 * 60:
        return "morning"
    if local_minutes < 16 * 60:
        return "afternoon"
    return "evening"


def compute_horizon(local_minutes: int, sunrise_minutes: int, sunset_minutes: int) -> str | None:
    if abs(local_minutes - sunrise_minutes) <= 40:
        return "sunrise"
    if abs(local_minutes - sunset_minutes) <= 45:
        return "sunset"
    return None


def _iso_to_minutes(iso: str | None, fallback: int) -> int:
    if not iso:
        return fallback
    try:
        parts = iso.split("T")[-1]
        hh, mm = parts[:5].split(":")
        return int(hh) * 60 + int(mm)
    except (ValueError, IndexError):
        return fallback


def resolve_scene(preview: str, weather: dict | None, station_tz: str) -> dict:
    """Pick scene + phase + condition for the sky and the station chip.

    Returns ``{scene, phase, condition, is_dark_tone, is_preview}``.
    """
    try:
        now_local = datetime.now(ZoneInfo(station_tz))
    except Exception:
        now_local = datetime.now(timezone.utc)
    local_minutes = now_local.hour * 60 + now_local.minute

    sunrise_min = _iso_to_minutes((weather or {}).get("sunrise"), 6 * 60)
    sunset_min = _iso_to_minutes((weather or {}).get("sunset"), 18 * 60)
    phase = compute_phase(local_minutes, sunrise_min, sunset_min)
    horizon = compute_horizon(local_minutes, sunrise_min, sunset_min)

    if weather:
        live_scene, condition = get_weather_scene(
            int(weather["weather_code"]),
            bool(weather["is_day"]),
            phase,
            horizon,
        )
    else:
        live_scene, condition = (
            ("day" if phase != "night" else "night"),
            "Current reading unavailable",
        )

    is_preview = preview != "live"
    if is_preview:
        scene = preview
        if preview == "night":
            appearance_phase = "night"
        elif preview == "sunrise":
            appearance_phase = "morning"
        elif preview == "sunset":
            appearance_phase = "evening"
        elif preview == "day":
            appearance_phase = "afternoon"
        else:
            appearance_phase = phase
    else:
        scene = live_scene
        appearance_phase = phase

    return {
        "scene": scene,
        "phase": appearance_phase,
        "condition": condition,
        "is_preview": is_preview,
    }


# ---------------------------------------------------------------------------
# Deterministic scatter (port of Sky.tsx `scatter`)
# ---------------------------------------------------------------------------


def scatter(i: int, salt: int) -> float:
    value = math.sin((i + 1) * 12.9898 + salt * 78.233) * 43758.5453
    return value - math.floor(value)


# ---------------------------------------------------------------------------
# HTML renderers
# ---------------------------------------------------------------------------


def _var_block(theme: str, scene: str) -> str:
    """Build a `:root { --var: val; ... }` payload for the current theme+scene."""
    if theme == "dark":
        base = {
            "--bg": "#0d1828",
            "--paper": "#131f32b8",
            "--ink": "#f7faff",
            "--muted": "#c0d0e4",
            "--blue": "#b6ddff",
            "--line": "#ffffff38",
            "--wash": "#31465d",
            "--orange": "#ffd3ac",
            "--glass-hover": "#26384cce",
            "--chart-fill": "#f7fbff",
        }
    else:
        base = {
            "--bg": "#94afc7",
            "--paper": "#f5fbffe0",
            "--ink": "#10243a",
            "--muted": "#324c65",
            "--blue": "#244d79",
            "--line": "#234b7044",
            "--wash": "#d7e8f4",
            "--orange": "#843f36",
            "--glass-hover": "#f8fcfff2",
            "--chart-fill": "#315f84",
        }
    scene_vars = {
        "rain": {"--nav-cloud": "#778da3", "--nav-glow": "#b4d8f8"},
        "fog": {"--nav-cloud": "#778da3", "--nav-glow": "#b4d8f8"},
        "snow": {"--nav-cloud": "#b3c4dd", "--nav-glow": "#eff7ff"},
        "day": {"--nav-cloud": "#d7eaff", "--nav-glow": "#fff1c5"},
        "night": {"--nav-cloud": "#66748f", "--nav-glow": "#bfcfff"},
        "sunrise": {"--nav-cloud": "#c59aab", "--nav-glow": "#ffd4a8"},
        "sunset": {"--nav-cloud": "#c59aab", "--nav-glow": "#ffd4a8"},
    }.get(scene, {})
    vars_all = {**base, **scene_vars}
    return ";".join(f"{k}:{v}" for k, v in vars_all.items())


def inject_root_theme(theme: str, scene: str) -> None:
    """Make Streamlit chrome follow the current atmosphere palette.

    Writes a tiny ``<style>:root{...}</style>`` plus a script that mirrors the
    theme/scene onto ``document.documentElement`` + ``document.body`` so
    attribute selectors in the stylesheet match.
    """
    vars_block = _var_block(theme, scene)
    st.html(
        f"""
<style>:root{{{vars_block}}}</style>
<script>
(function(){{
  const html = document.documentElement;
  const body = document.body;
  if (!body) return;
  body.classList.add('deck', 'atmosphere');
  body.setAttribute('data-theme', '{theme}');
  body.setAttribute('data-scene', '{scene}');
  html.setAttribute('data-theme', '{theme}');
}})();
</script>
"""
    )


def render_sky_stage_html(scene: str, phase: str, dark: bool) -> str:
    tonal = "dark" if dark else "light"
    scene_class = f"scene-{scene}"
    phase_class = f"phase-{phase}"

    particles = _render_precipitation(scene)
    ripples = _render_ripples() if scene == "rain" else ""
    naturals = []
    if scene == "day":
        naturals.append('<div class="natural-sun"></div>')
    if scene == "night":
        naturals.append('<div class="natural-moon"><span></span></div>')
    if scene in ("sunrise", "sunset"):
        naturals.append('<div class="natural-horizon"></div>')
    if scene == "fog":
        naturals.append('<div class="fog-lines"><span></span><span></span><span></span></div>')
    naturals_html = "".join(naturals)

    return f"""
<div class="sky-stage" aria-hidden="true">
  <div class="sky-stack sky-in">
    <div class="live-sky {scene_class} {phase_class}" data-tonal="{tonal}">
      <div class="sky-cloud-plate"></div>
      <div class="sky-cloud-veil"></div>
      <div class="sky-horizon"></div>
      {naturals_html}
      {particles}
      {ripples}
    </div>
  </div>
  <div class="sky-scrim"></div>
</div>
"""


def _render_precipitation(scene: str) -> str:
    if scene == "rain":
        count = 144
    elif scene == "snow":
        count = 84
    elif scene == "night":
        count = 110
    else:
        return ""
    items = []
    for i in range(count):
        near = i % 3 == 0
        x = scatter(i, 1) * 115 - 4
        y = scatter(i, 2) * 115 - 22
        if scene == "rain":
            time = (0.66 if near else 1.05) + scatter(i, 3) * 0.64
        elif scene == "snow":
            time = (7 if near else 12) + scatter(i, 3) * 8
        else:
            time = 3 + scatter(i, 3) * 6
        lag = -scatter(i, 4) * 22
        size = 0.6 + scatter(i, 5) * (3.5 if near else 1.65)
        streak = (40 if near else 17) + scatter(i, 6) * (42 if near else 26)
        cls = "near" if near else "far"
        items.append(
            f'<i class="{cls}" style="--x:{x:.3f}%;--y:{y:.3f}%;--time:{time:.3f}s;'
            f'--lag:{lag:.3f}s;--size:{size:.3f}px;--streak:{streak:.2f}px"></i>'
        )
    return f'<div class="precipitation">{"".join(items)}</div>'


def _render_ripples() -> str:
    xs = [(15, 0), (37, 1), (64, 2), (83, 3)]
    items = []
    for x, i in xs:
        items.append(
            f'<i style="left:{x}%;bottom:{4 + (i % 2) * 4}%;animation-delay:{-i * 1.7}s"></i>'
        )
    return f'<div class="rain-ripples">{"".join(items)}</div>'


# --- Readout (rolling-digit) ---------------------------------------------------


def render_readout(value: str) -> str:
    """Return a ``<span class='readout'>`` HTML fragment for ``value``.

    Numeric digits become animated flipping strips; everything else renders as
    literal text. Mirrors the Figma Make `Readout` React component.
    """
    chunks: list[str] = ['<span class="readout" aria-label="', _escape(value), '">']
    for ch in value:
        if ch.isdigit():
            n = int(ch)
            strip = "".join(f"<span>{d}</span>" for d in range(n + 1))
            chunks.append(
                f'<span aria-hidden="true" class="digit-window">'
                f'<span class="digit-strip" style="--digit:{n}">{strip}</span>'
                f"</span>"
            )
        else:
            chunks.append(f'<span aria-hidden="true">{_escape(ch)}</span>')
    chunks.append("</span>")
    return "".join(chunks)


def _escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# --- Masthead ------------------------------------------------------------------


def render_masthead_html(
    *,
    pages: list[tuple[str, str]],
    current_slug: str,
    station_chip: str | None,
    condition_tooltip: str | None,
    theme: str,
) -> str:
    """Return the sticky masthead HTML.

    ``pages`` is a list of (slug, label) in display order.
    """
    nav_items: list[str] = []
    for slug, label in pages:
        current_attr = ' aria-current="page"' if slug == current_slug else ""
        # Streamlit multipage URLs: default page is "/", others are "/<slug>"
        href = "/" if slug == pages[0][0] else f"/{slug}"
        nav_items.append(
            f'<a href="{href}" target="_self"{current_attr}><span>{_escape(label)}</span></a>'
        )
    nav_html = (
        '<span class="sky-tab-cloud" aria-hidden="true"><svg viewBox="1 7 40 22">'
        '<path d="M8 28a7 7 0 0 1 0-14c1-6 9-9 14-4 5-2 9 2 10 5 9 0 11 13 2 13Z"'
        ' fill="currentColor"/></svg></span>'
        + "".join(nav_items)
    )

    chip_html = ""
    if station_chip:
        title = f' title="{_escape(condition_tooltip)}"' if condition_tooltip else ""
        chip_html = f'<span class="station-chip"{title}>{station_chip}</span>'

    # The theme toggle targets a Streamlit button rendered separately; we leave a
    # placeholder slot here that the toggle can slot into.
    return f"""
<header class="masthead" data-scrolled="false">
  <div class="masthead-inner deck-width">
    <a class="wordmark" href="/">Forecast Ledger</a>
    <nav aria-label="Main navigation" class="deck-nav">
      {nav_html}
    </nav>
    <div class="station-controls">
      {chip_html}
    </div>
  </div>
</header>
"""


# --- Footer --------------------------------------------------------------------


def render_footer_html() -> str:
    return """
<footer class="atmosphere-footer deck-width">
  <span>Forecast Ledger · 8 U.S. stations</span>
  <a href="https://open-meteo.com/" target="_blank" rel="noopener">Current temperature by Open-Meteo</a>
</footer>
"""
