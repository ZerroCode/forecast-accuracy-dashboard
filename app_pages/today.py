"""Today — live weather hero, tomorrow's NWS forecast, thermometer, yesterday scorecard.

Data policy: every number comes from a file that exists today. The model
prediction and Kalshi price markers are hidden because no live artifact
writes them yet; when such a file lands later we will slot them in via
``_nullable_model_prediction`` / ``_nullable_kalshi_price``.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable
from zoneinfo import ZoneInfo

import streamlit as st

from app_pages import _atmosphere as atm
from app_pages import _sky
from app_pages._brackets import winning_bracket
from weather_pipeline.storage import read_jsonl

DATA_ROOT = Path("data")


# ---------------------------------------------------------------------------
# JSONL loaders
# ---------------------------------------------------------------------------


def _jsonl_path(subdir: str, d: date) -> Path:
    return DATA_ROOT / subdir / f"{d.year:04d}/{d.month:02d}/{d:%Y-%m-%d}.jsonl"


@st.cache_data(max_entries=32, show_spinner=False)
def _read_partition(path: Path, mtime_ns: int) -> list[dict]:
    return read_jsonl(path)


def _read_jsonl(path: Path) -> list[dict]:
    try:
        return _read_partition(path, path.stat().st_mtime_ns)
    except (ValueError, OSError):
        return []


def nws_forecasts(station_id: str, through: date) -> dict[str, dict]:
    """Index the most recently captured NWS forecasts by local target date."""
    latest = {}
    for offset in range(4):
        capture_day = through - timedelta(days=offset)
        for row in _read_jsonl(_jsonl_path("forecasts", capture_day)):
            if row.get("provider") != "nws" or row.get("station_id") != station_id:
                continue
            target = row["target_date_local"]
            if target not in latest or row["retrieved_at_utc"] > latest[target]["retrieved_at_utc"]:
                latest[target] = row
    return latest


def latest_observation(station_id: str) -> dict | None:
    """Return the most recent `complete` NOAA observation row for the station."""
    today = date.today()
    for i in range(21):
        d = today - timedelta(days=i)
        for row in _read_jsonl(_jsonl_path("observations", d)):
            if (
                row.get("station_id") == station_id
                and row.get("complete") is True
                and row.get("actual_high_f") is not None
            ):
                return row
    return None


# ---------------------------------------------------------------------------
# Live-data gaps (return None today; slot in when the artifact exists)
# ---------------------------------------------------------------------------


def nullable_model_prediction(station_id: str, target_date: date) -> dict | None:
    """Placeholder — no live model-prediction artifact exists yet."""
    return None


def nullable_kalshi_price(station_id: str, target_date: date, metric: str) -> dict | None:
    """Placeholder — no live Kalshi price file exists in the current pipeline."""
    return None


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------


@dataclass
class ThermoMarker:
    kind: str  # 'nws' | 'model' | 'market'
    label: str
    value: str
    at: float
    bracket_width_pct: float | None = None


def render_thermometer_html(center_f: float, markers: Iterable[ThermoMarker]) -> str:
    """Return the full HTML for the forecast thermometer card.

    The axis spans 16°F (center - 8 → center + 8 roughly). Markers position via
    ``left = (value - start) / 15 * 100%``.
    """
    start = center_f - 8
    end = start + 15

    def pos(v: float) -> float:
        return max(0.0, min(100.0, (v - start) / 15 * 100))

    tick_html = []
    for i in range(16):
        major = " major" if i % 5 == 0 else ""
        left = i / 15 * 100
        delay = i * 15
        label = ""
        if i % 5 == 0 or i == 15:
            label = f"<span>{int(start + i)}°F</span>"
        tick_html.append(
            f'<span class="thermo-tick{major}" style="left:{left:.2f}%;--delay:{delay}ms">{label}</span>'
        )

    marker_html = []
    for idx, m in enumerate(markers):
        left = pos(m.at)
        delay = idx * 80 + 120
        bracket = (
            f";--bracket:{m.bracket_width_pct:.2f}%"
            if m.bracket_width_pct is not None
            else ""
        )
        marker_html.append(
            f'<div class="thermo-marker {m.kind}" style="left:{left:.2f}%;--delay:{delay}ms{bracket}">'
            f'<button type="button" aria-label="{m.label}: {m.value}." class="thermo-target">'
            f'<span class="marker-label"><small>{m.label}</small>{atm.render_readout(m.value)}</span>'
            f"</button>"
            f'<span class="chart-tip" aria-hidden="true">{m.label} · {m.value}</span>'
            f"</div>"
        )

    band_html = ""
    # The 80% range band comes from the model's sigma; hidden until a live
    # prediction file lands.
    return f"""
<figure class="deck-card thermo-card enter" style="--delay:80ms">
  <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px">
    <h2 style="font-size:30px;line-height:1">Forecast thermometer</h2>
  </div>
  <div class="thermometer">
    {band_html}
    <div class="thermo-axis" aria-hidden="true"></div>
    {''.join(tick_html)}
    <div class="thermo-markers">{''.join(marker_html)}</div>
  </div>
  <figcaption style="font-size:14px;color:var(--muted);margin-top:14px">
    Come back tomorrow to see who was right.
  </figcaption>
</figure>
"""


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------


atm.init_atmosphere_state()
_stations = atm.load_stations()
try:
    _station = atm.station_by_id(_stations, st.session_state["atm_station"])
except KeyError:
    _station = _stations[0]
_weather = atm.fetch_station_weather(_station.latitude, _station.longitude, _station.timezone)
_resolved = atm.resolve_scene(
    st.session_state["atm_sky_preview"], _weather, _station.timezone
)
_now_local = datetime.now(ZoneInfo(_station.timezone))
_today_local = _now_local.date()
_tomorrow_local = _today_local + timedelta(days=1)


# --- Sky preview popover (Today only, floating bottom-right) -----------------
# City switcher is handled by the chip-popover in the masthead. Here we just
# expose the Sky preview (Live / Clear / Night / Cloudy / Rain / Snow / Fog /
# Sunrise / Sunset) as a 44px circular floating button bottom-right.

_sky_preview_value = st.session_state.get("atm_sky_preview", "live")
_is_live_sky = _sky_preview_value == "live"

# Inject the CSS mask url for the current sky scene into a CSS variable
# scoped to the sky-popover container. The button ::before pseudo-element
# in styles.css reads --sky-icon-mask to render the inline SVG icon.
_sky_mask = _sky.icon_mask_url(_sky_preview_value)
st.markdown(
    f"<style>.st-key-sky_popover_slot, .st-key-sky_popover_slot_preview "
    f"{{--sky-icon-mask: {_sky_mask};}}</style>",
    unsafe_allow_html=True,
)

with st.container(
    key=f"sky_popover_slot{'' if _is_live_sky else '_preview'}"
):
    with st.popover("", use_container_width=False, help="Sky preview"):
        st.markdown(
            '<p class="popover-heading">Sky preview</p>',
            unsafe_allow_html=True,
        )
        for scene_id, scene_label in [("live", "Live"), *_sky.SCENE_LABELS.items()]:
            is_current_scene = scene_id == _sky_preview_value
            if st.button(
                scene_label,
                key=f"pick_sky_{scene_id}",
                use_container_width=True,
                type="primary" if is_current_scene else "secondary",
            ):
                st.session_state["atm_sky_preview"] = scene_id
                st.rerun()


# --- Hero + tomorrow card -----------------------------------------------------

_forecasts = nws_forecasts(_station.id, datetime.now(timezone.utc).date())
_future_days = [_tomorrow_local + timedelta(days=offset) for offset in range(4)]
_tomorrow_date = next((day for day in _future_days if day.isoformat() in _forecasts), _today_local)
_tomorrow_nws = _forecasts.get(_tomorrow_date.isoformat())
_tomorrow_high_f = _tomorrow_nws.get("forecast_high_f") if _tomorrow_nws else None
_tomorrow_label = {_tomorrow_local: "Tomorrow's high", _today_local: "Today's high"}.get(_tomorrow_date, "Forecast high")

_hero_temp_html = (
    atm.render_readout(f"{round(_weather['temperature_f'])}°")
    if _weather
    else '<span class="readout">—°</span>'
)
_hero_condition = _resolved["condition"]
_hero_range_html = "High and low unavailable"
if _weather and _weather.get("high_f") is not None and _weather.get("low_f") is not None:
    high = atm.render_readout(f"{_weather['high_f']:.0f}°")
    low = atm.render_readout(f"{_weather['low_f']:.0f}°")
    _hero_range_html = f"H: {high}&nbsp;&nbsp;L: {low}"
# Use .day rather than "%-d", which raises ValueError on Windows.
_date_str = f"{_now_local:%a, %b} {_now_local.day}"

_tomorrow_rows: list[str] = []
if _tomorrow_high_f is not None:
    _tomorrow_rows.append(
        '<div class="tomorrow-row">'
        '<span aria-hidden="true" class="tomorrow-icon">'
        '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M5 18h13a4 4 0 0 0 .5-8 6 6 0 0 0-11.5 2A3 3 0 1 0 5 18Z"/></svg>'
        "</span>"
        '<dt>NWS forecast</dt>'
        f'<dd>{atm.render_readout(f"{round(_tomorrow_high_f)}°")}</dd>'
        "</div>"
    )
_tomorrow_card_html = ""
if _tomorrow_rows:
    _tomorrow_card_html = f"""
<section class="deck-card tomorrow-card enter" aria-labelledby="tomorrow-high" style="--delay:80ms">
  <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px">
    <h2 id="tomorrow-high">{_tomorrow_label}</h2>
  </div>
  <p class="tomorrow-date">{_tomorrow_date:%a, %b} {_tomorrow_date.day} · °F</p>
  <dl>
    {''.join(_tomorrow_rows)}
  </dl>
</section>
"""

_hero_html = f"""
<div class="weather-hero deck-width enter">
  <div class="hero-observation">
    <p class="weather-kicker"><span></span> Current conditions</p>
    <h1>{_station.city}</h1>
    <div class="hero-temperature" aria-live="polite">{_hero_temp_html}</div>
    <p class="hero-condition">{_hero_condition}</p>
    <p class="hero-range">{_hero_range_html}</p>
    <p class="hero-station">{_station.name} · {_station.nws_code} · {_date_str}</p>
  </div>
  {_tomorrow_card_html}
</div>
"""
st.html(_hero_html)


# --- Thermometer --------------------------------------------------------------

if _tomorrow_high_f is not None:
    markers = [
        ThermoMarker(
            kind="nws",
            label="NWS forecast",
            value=f"{round(_tomorrow_high_f)}°",
            at=float(_tomorrow_high_f),
        )
    ]
    # Model + Kalshi markers hidden until live artifacts exist.
    _model = nullable_model_prediction(_station.id, _tomorrow_date)
    _market = nullable_kalshi_price(_station.id, _tomorrow_date, "high")
    st.html(render_thermometer_html(float(_tomorrow_high_f), markers))
else:
    st.html(
        """
<section class="deck-card enter" style="--delay:80ms;padding:22px 24px;margin-top:16px">
  <h2 style="font-size:24px">Forecast thermometer</h2>
  <p style="color:var(--muted);margin-top:8px">No upcoming NWS forecast is available for this station yet.</p>
</section>
"""
    )


# --- "How did yesterday go?" -------------------------------------------------

_obs = latest_observation(_station.id)
if _obs is not None:
    _obs_date = date.fromisoformat(_obs["target_date_local"])
    _actual_high = round(_obs["actual_high_f"])
    _obs_nws = _forecasts.get(_obs_date.isoformat())
    if _obs_nws is None:
        _obs_nws = nws_forecasts(_station.id, _obs_date).get(_obs_date.isoformat())
    _obs_nws_high = round(_obs_nws["forecast_high_f"]) if _obs_nws and _obs_nws.get("forecast_high_f") is not None else None
    _obs_kalshi = winning_bracket(
        _read_jsonl(_jsonl_path("markets", _obs_date)), _station.id, _obs_date, "high", _station.timezone
    )

    # All .score-line typography (dt / dd / p) is controlled by styles.css now.
    # No inline font-size / line-height here — those were overriding the
    # stylesheet and fighting the browser's default <dd> left margin.
    scorecard_cols: list[str] = []
    scorecard_cols.append(
        "<div>"
        "<dt>Actual high</dt>"
        f'<dd class="display">{atm.render_readout(f"{_actual_high}°")}</dd>'
        "<p>Observed</p>"
        "</div>"
    )
    if _obs_nws_high is not None:
        _diff = _obs_nws_high - _actual_high
        _note = "Nailed it" if _diff == 0 else f"Missed by {abs(_diff)}°F"
        scorecard_cols.append(
            "<div>"
            "<dt>NWS forecast</dt>"
            f'<dd class="display">{atm.render_readout(f"{_obs_nws_high}°")}</dd>'
            f"<p>{_note}</p>"
            "</div>"
        )
    # Model column hidden until live predictions file exists.
    if _obs_kalshi:
        scorecard_cols.append(
            "<div>"
            "<dt>Kalshi winner</dt>"
            f'<dd class="display">{atm.render_readout(_obs_kalshi)}</dd>'
            "<p>Winning bracket</p>"
            "</div>"
        )

    scorecard_title = "How did yesterday go?" if _obs_date == _today_local - timedelta(days=1) else "Latest observed day"
    st.html(
        f"""
<section class="deck-card enter" style="--delay:160ms;padding:22px 24px;margin-top:20px">
  <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
    <h2 style="font-size:30px;line-height:1">{scorecard_title}</h2>
    <span style="font-family:var(--font-mono);font-size:14px;margin-left:auto;color:var(--muted)">
      {_obs_date:%a, %b} {_obs_date.day} · Observed
    </span>
  </div>
  <dl class="score-line">{''.join(scorecard_cols)}</dl>
</section>
"""
    )


# --- CTA to Model vs Market ---------------------------------------------------
# st.page_link, not an <a href>: a plain link reloads the app and starts a new
# session, which resets the chosen city, theme and sky.

with st.container(key="results_cta", horizontal=True, vertical_alignment="center"):
    st.html(
        """
<h2 style="font-size:28px">This is Kalshi. Can a model beat it?</h2>
<p style="margin-top:8px;font-size:14px">Historical evaluation compares our model against NWS and the Kalshi market on the same dates.</p>
"""
    )
    st.page_link("app_pages/model_vs_market.py", label="See the results", width="content")
