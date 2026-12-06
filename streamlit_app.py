"""Forecast Ledger — Streamlit entry point.

Foundation only. The route table, sticky masthead, fixed sky layer, and sidebar
toggles live here. Each page's content lives in its own ``app_pages/*.py``
module.
"""

from pathlib import Path

import streamlit as st

from app_pages import _atmosphere as atm
from app_pages import _sky
from app_styles import load_css

ROOT = Path(__file__).resolve().parent

# 1 — Page config must come first.
st.set_page_config(
    page_title="Forecast Ledger",
    page_icon=":material/air:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 2 — Load the design-handoff stylesheet immediately after page config.
load_css()

# 3 — Resolve state + live weather + sky scene.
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
scene = _sky.resolve_scene(weather, st.session_state.get("atm_sky_preview", "live"))

# Theme palette switcher — inject the correct :root variables so CSS variable
# references flip between the dark and light atmosphere on rerun.
_DARK_VARS = {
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
    "--nav-text": "#ffffffa6",
    "--nav-text-current": "#ffffff",
    "--chip-bg": "#182b43a6",
    "--chip-border": "#ffffff46",
    # Theme toggle icon states (dark mode = sun visible, moon hidden)
    "--sun-opacity": "1",
    "--sun-rotate": "0deg",
    "--moon-opacity": "0",
    "--moon-rotate": "-65deg",
}
_LIGHT_VARS = {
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
    "--nav-text": "#263e56",
    "--nav-text-current": "#10243a",
    "--chip-bg": "#f5fbffe0",
    "--chip-border": "#234b7044",
    # Theme toggle icon states (light mode = moon visible, sun hidden)
    "--sun-opacity": "0",
    "--sun-rotate": "-65deg",
    "--moon-opacity": "1",
    "--moon-rotate": "0deg",
}
_theme = st.session_state["atm_theme"]
_palette = _DARK_VARS if _theme == "dark" else _LIGHT_VARS
_scheme = "dark" if _theme == "dark" else "light"
st.markdown(
    "<style>:root{color-scheme:" + _scheme + ";"
    + ";".join(f"{k}:{v}" for k, v in _palette.items())
    + "}</style>",
    unsafe_allow_html=True,
)

# 4 — Fixed sky stage behind every page.
st.markdown(_sky.render_sky(scene), unsafe_allow_html=True)

# 5 — Navigation (hidden Streamlit nav + custom masthead).
PAGES: list[tuple[str, str, str]] = [
    ("", "Today", "app_pages/today.py"),
    ("accuracy", "Accuracy", "app_pages/accuracy.py"),
    ("model_vs_market", "Model vs Market", "app_pages/model_vs_market.py"),
    ("how_it_works", "How It Works", "app_pages/how_it_works.py"),
]
st_pages = [
    st.Page(file, url_path=slug or None, title=label, default=(i == 0))
    for i, (slug, label, file) in enumerate(PAGES)
]
current = st.navigation(st_pages, position="hidden")
current_slug = current.url_path or ""

# Current page index drives the sliding cloud marker under the active tab.
_page_slugs = [slug for slug, _, _ in PAGES]
try:
    _active_index = _page_slugs.index(current_slug)
except ValueError:
    _active_index = 0
st.markdown(
    f"<style>.st-key-deck_nav{{--active-index:{_active_index}}}</style>",
    unsafe_allow_html=True,
)

# 6 — Masthead built from Streamlit containers + st.page_link widgets so
#     clicks route through Streamlit's internal navigation (no full reload,
#     no white flash). CSS in design-handoff/styles.css targets the
#     generated .st-key-* classes to make it look like the Figma deck-nav.
CONDITION_ICONS = {
    "rain": "☂", "snow": "❄", "day": "☀", "night": "☾",
    "cloud": "☁", "fog": "≋", "sunrise": "◒", "sunset": "◒",
}
_condition_icon = CONDITION_ICONS.get(scene, "")

if weather is not None:
    _chip_temp = f"{round(weather['temperature_f'])}°F"
else:
    _chip_temp = "—°"
_station_chip_html = (
    f'<span class="station-chip">'
    f'<span aria-hidden="true" class="station-chip__icon">{_condition_icon}</span>'
    f"{active_station.nws_code} · {_chip_temp}"
    f"</span>"
)

with st.container(key="masthead", horizontal=True, vertical_alignment="center"):
    with st.container(key="masthead_wordmark"):
        st.page_link(st_pages[0], label="Forecast Ledger")
    with st.container(key="deck_nav", horizontal=True, vertical_alignment="center"):
        for page in st_pages:
            page_slug = page.url_path or "today"
            is_current = (page.url_path or "") == current_slug
            key = f"nav_current_{page_slug}" if is_current else f"nav_regular_{page_slug}"
            with st.container(key=key):
                st.page_link(page)
    with st.container(
        key="masthead_station", horizontal=True, vertical_alignment="center"
    ):
        st.markdown(_station_chip_html, unsafe_allow_html=True)
        with st.container(key="theme_toggle_slot"):
            # Empty label — the sun + crescent moon SVGs are drawn as
            # mask-image overlays via :before / :after in the stylesheet.
            if st.button(
                " ",
                key="theme_toggle",
                help="Toggle dark / light theme",
            ):
                st.session_state["atm_theme"] = (
                    "light" if _theme == "dark" else "dark"
                )
                st.rerun()

# 7 — Dispatch to the selected page.
current.run()
