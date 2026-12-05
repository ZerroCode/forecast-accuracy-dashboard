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

# 6 — Sticky masthead HTML. Plain <a> tags; Streamlit's path-based routing
#     handles the clicks via a full navigation.
_nav_items = "".join(
    f'<a href="{"/" if slug == PAGES[0][0] else f"/{slug}"}" target="_self"'
    f'{" aria-current=\"page\"" if slug == current_slug else ""}>'
    f'<span>{label}</span></a>'
    for slug, label, _ in PAGES
)
if weather is not None:
    _chip_temp = f"{round(weather['temperature_f'])}°F"
else:
    _chip_temp = "—°"
_station_chip = f'<span class="station-chip">{active_station.nws_code} · {_chip_temp}</span>'

st.markdown(
    f"""
<header class="masthead" data-scrolled="false">
  <div class="masthead-inner deck-width">
    <a class="wordmark" href="/" target="_self">Forecast Ledger</a>
    <nav aria-label="Main navigation" class="deck-nav">{_nav_items}</nav>
    <div class="station-controls">{_station_chip}</div>
  </div>
</header>
""",
    unsafe_allow_html=True,
)

# 7 — Sidebar widgets (collapsed by default; still accessible via the drawer).
with st.sidebar:
    st.caption("View options")
    st.toggle(
        "Dark mode",
        value=st.session_state["atm_theme"] == "dark",
        key="atm_dark_toggle",
        on_change=lambda: st.session_state.update(
            atm_theme="dark" if st.session_state["atm_dark_toggle"] else "light"
        ),
    )
    station_labels = {s.id: s.label for s in stations}
    st.selectbox(
        "Station",
        options=[s.id for s in stations],
        format_func=lambda sid: station_labels[sid],
        key="atm_station",
    )

# 8 — Dispatch to the selected page.
current.run()
