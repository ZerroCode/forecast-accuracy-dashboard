"""Streamlit dashboard — atmosphere redesign shell.

Loads the atmosphere stylesheet, resolves the live weather scene for the
currently-selected station, injects root CSS variables, paints the fixed
sky stage, and renders the sticky masthead before dispatching to the
individual page files via ``st.navigation(position='hidden')``.
"""

from pathlib import Path

import streamlit as st

from app_pages import _atmosphere as atm

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Forecast Ledger",
    page_icon=":material/air:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Initial state
# ---------------------------------------------------------------------------

atm.init_atmosphere_state()
stations = atm.load_stations()
try:
    active_station = atm.station_by_id(stations, st.session_state["atm_station"])
except KeyError:
    active_station = stations[0]
    st.session_state["atm_station"] = active_station.id

weather = atm.fetch_station_weather(
    active_station.latitude, active_station.longitude, active_station.timezone
)
resolved = atm.resolve_scene(
    st.session_state["atm_sky_preview"], weather, active_station.timezone
)
scene = resolved["scene"]
phase = resolved["phase"]
condition = resolved["condition"]
dark = st.session_state["atm_theme"] == "dark"

# ---------------------------------------------------------------------------
# Stylesheets + root theme variables + sky stage
# ---------------------------------------------------------------------------

st.markdown(
    f"<style>{(ROOT / '.streamlit/dashboard.css').read_text()}</style>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<style>{(ROOT / '.streamlit/atmosphere.css').read_text()}</style>",
    unsafe_allow_html=True,
)
atm.inject_root_theme(st.session_state["atm_theme"], scene)
st.html(atm.render_sky_stage_html(scene, phase, dark))

# ---------------------------------------------------------------------------
# Masthead
# ---------------------------------------------------------------------------

PAGES: list[tuple[str, str, str]] = [
    # (slug, label, file)
    ("", "Today", "app_pages/today.py"),
    ("accuracy", "Accuracy", "app_pages/accuracy.py"),
    ("model_vs_market", "Model vs Market", "app_pages/model_vs_market.py"),
    ("how_it_works", "How It Works", "app_pages/how_it_works.py"),
]

nav_pairs = [(slug, label) for slug, label, _ in PAGES]

st_pages = [
    st.Page(file, url_path=slug or None, title=label, default=(i == 0))
    for i, (slug, label, file) in enumerate(PAGES)
]
current = st.navigation(st_pages, position="hidden")
current_slug = current.url_path or ""

station_chip = None
condition_tooltip = None
if weather is not None:
    temp = round(weather["temperature_f"])
    station_chip = f"{active_station.nws_code} · {atm.render_readout(f'{temp}°F')}"
    condition_tooltip = f"{condition} · Open-Meteo"
else:
    station_chip = f"{active_station.nws_code} · —°"
    condition_tooltip = "Current temperature unavailable"

st.html(
    atm.render_masthead_html(
        pages=nav_pairs,
        current_slug=current_slug,
        station_chip=station_chip,
        condition_tooltip=condition_tooltip,
        theme=st.session_state["atm_theme"],
    )
)

# ---------------------------------------------------------------------------
# Theme toggle (lightweight widget; polished look lands in a later commit)
# ---------------------------------------------------------------------------

with st.sidebar:
    st.caption("View options")
    st.toggle(
        "Dark mode",
        value=dark,
        key="atm_dark_toggle",
        on_change=lambda: st.session_state.update(
            atm_theme="dark" if st.session_state["atm_dark_toggle"] else "light"
        ),
    )
    station_labels = {s.id: s.label for s in stations}
    st.selectbox(
        "Station (used for the sky + Today page)",
        options=[s.id for s in stations],
        format_func=lambda sid: station_labels[sid],
        key="atm_station",
    )

# ---------------------------------------------------------------------------
# Page body
# ---------------------------------------------------------------------------

current.run()

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------

st.html(atm.render_footer_html())
