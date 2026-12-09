"""Streamlit routes, shared navigation and sky for Forecast Accuracy."""

import sys
from pathlib import Path
from threading import Lock

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))


def drop_outdated_helpers() -> None:
    """Make the imports below load new code after a deploy.

    Streamlit re-reads this file on every run but keeps imported modules in memory,
    so a deploy could pair this file with old helpers and crash every page until
    someone rebooted the app. Kept here because only this file is always fresh.
    """
    # On `sys` so it outlives reruns, sessions and cache clears.
    state = sys.__dict__.setdefault("_forecast_dashboard", {"files": None, "lock": Lock()})
    paths = [ROOT / "app_styles.py", *(ROOT / "app_pages").glob("_*.py"), *(ROOT / "src/forecast_model").glob("*.py")]
    files = {str(path): path.stat().st_mtime_ns for path in paths}
    with state["lock"]:
        if state["files"] == files:
            return
        for name in list(sys.modules):
            if name.split(".")[0] in ("app_styles", "app_pages", "forecast_model"):
                sys.modules.pop(name, None)
        # Cached models and data came from the old code.
        st.cache_data.clear()
        st.cache_resource.clear()
        state["files"] = files


drop_outdated_helpers()

from app_pages import _atmosphere as atm  # noqa: E402
from app_pages import _sky  # noqa: E402
from app_styles import load_css  # noqa: E402

# 1 — Page config must come first.
st.set_page_config(
    page_title="Forecast Accuracy",
    page_icon=":material/air:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load the shared stylesheet before rendering widgets.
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

_theme = st.session_state["atm_theme"]

# Set data-theme on <html> via a tiny 1-px components iframe so CSS
# attribute selectors apply to React-portaled elements (popovers, tooltips).
# st.components.v1.html is marked for 2026-06-01 removal but is still the
# supported path for 0-height inline scripts in current Streamlit.
components.html(
    f"""
<script>
(function(){{
  try {{
    window.parent.document.documentElement.setAttribute('data-theme', '{_theme}');
  }} catch (e) {{}}
}})();
</script>
""",
    height=1,
)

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

_active_index = next(i for i, page in enumerate(st_pages) if page.url_path == current.url_path)
_chip_temp = f"{round(weather['temperature_f'])}°F" if weather is not None else "—°"
_sky_preview_value = st.session_state["atm_sky_preview"]
_sky_slot = "sky_popover_slot" if _sky_preview_value == "live" else "sky_popover_slot_preview"

st.html(
    f"""
<style>
.st-key-deck_nav {{ --active-index: {_active_index}; }}
.st-key-station_chip_popover_slot {{ --chip-icon-mask: {_sky.icon_mask_url(scene)}; }}
.st-key-{_sky_slot} {{ --sky-icon-mask: {_sky.icon_mask_url(_sky_preview_value)}; }}
{_sky.landing_css(scene)}
</style>
{_sky.render_sky(scene)}
"""
)

with st.container(key="masthead", horizontal=True, vertical_alignment="center"):
    with st.container(key="masthead_wordmark"):
        st.page_link(st_pages[0], label="Forecast Accuracy")
    with st.container(key="deck_nav", horizontal=True, vertical_alignment="center"):
        for page in st_pages:
            page_slug = page.url_path or "today"
            is_current = (page.url_path or "") == current_slug
            key = f"nav_current_{page_slug}" if is_current else f"nav_regular_{page_slug}"
            with st.container(key=key):
                st.page_link(page)
    with st.container(key="masthead_station"):
        with st.container(key="station_chip_popover_slot"):
            with st.popover(
                f"{active_station.nws_code} · {_chip_temp}",
                use_container_width=False,
            ):
                st.markdown(
                    '<p class="popover-heading">Pick a city</p>',
                    unsafe_allow_html=True,
                )
                for station in stations:
                    st.button(
                        f"{station.city}  ({station.nws_code})",
                        key=f"pick_city_{station.id}",
                        use_container_width=True,
                        type="primary" if station.id == active_station.id else "secondary",
                        on_click=st.session_state.update,
                        kwargs={"atm_station": station.id},
                    )
        with st.container(key=_sky_slot):
            with st.popover("Sky preview", use_container_width=False, help="Sky preview"):
                st.html('<p class="popover-heading">Sky preview</p>')
                for scene_id, scene_label in [("live", "Live"), *_sky.SCENE_LABELS.items()]:
                    st.button(
                        scene_label,
                        key=f"pick_sky_{scene_id}",
                        use_container_width=True,
                        type="primary" if scene_id == _sky_preview_value else "secondary",
                        on_click=st.session_state.update,
                        kwargs={"atm_sky_preview": scene_id},
                    )
        with st.container(key="theme_toggle_slot"):
            st.button(
                "Toggle dark / light theme",
                key="theme_toggle",
                help="Toggle dark / light theme",
                on_click=st.session_state.update,
                kwargs={"atm_theme": "light" if _theme == "dark" else "dark"},
            )

# 7 — Dispatch to the selected page.
current.run()

# 8 — Navbar auto-hide-on-scroll-down / show-on-scroll-up. Runs in a 1px
# components iframe so the <script> isn't stripped by st.markdown's
# sanitizer. window.parent reaches the main page; we find the actual
# scrolling element (Streamlit's main container, not window) and toggle
# two classes on the masthead: fl-nav--hidden (slide up + fade) and
# fl-nav--scrolled (gradient background appears). Survives reruns by
# detaching any previously-registered handler before re-attaching.
components.html(
    """
<script>
(function() {
  try {
    var win = window.parent;
    var doc = win.document;

    // Detach any listener we installed in a previous rerun.
    var KEY = '__fl_nav_scroll_state__';
    var prev = win[KEY];
    if (prev) {
      prev.scroller.removeEventListener('scroll', prev.handler);
      win.removeEventListener('scroll', prev.handler);
      win.cancelAnimationFrame(prev.frameId);
    }

    // Pick whichever element is actually scrolling. Streamlit may
    // scroll inside stMain, stAppViewContainer, stAppScrollToBottomContainer,
    // or the document scrollingElement — try in order.
    var scroller =
      doc.querySelector('[data-testid="stAppScrollToBottomContainer"]')
      || doc.querySelector('[data-testid="stMain"]')
      || doc.querySelector('[data-testid="stAppViewContainer"]')
      || doc.scrollingElement
      || doc.documentElement;

    var findNav = function() { return doc.querySelector('.st-key-masthead'); };

    var lastY = scroller.scrollTop || win.scrollY || 0;
    var frameId = null;
    var JITTER = 10;
    var TOP_THRESHOLD = 80;

    var handler = function() {
      if (frameId !== null) return;
      frameId = win.requestAnimationFrame(function() {
        frameId = null;
        var nav = findNav();
        if (!nav) return;
        var y = scroller.scrollTop || win.scrollY || 0;
        var delta = y - lastY;

        // At the very top: always visible, no scrolled background.
        if (y < TOP_THRESHOLD) {
          nav.classList.remove('fl-nav--hidden');
          nav.classList.remove('fl-nav--scrolled');
          lastY = y;
          return;
        }

        // Ignore tiny jitter.
        if (Math.abs(delta) < JITTER) {
          return;
        }

        if (delta > 0) {
          // Scrolling down: hide.
          nav.classList.add('fl-nav--hidden');
        } else {
          // Scrolling up: show + scrolled background.
          nav.classList.remove('fl-nav--hidden');
          nav.classList.add('fl-nav--scrolled');
        }
        lastY = y;
      });
    };

    scroller.addEventListener('scroll', handler, { passive: true });
    // Window-level scroll as a fallback if the main container doesn't scroll
    win.addEventListener('scroll', handler, { passive: true });
    win[KEY] = { scroller: scroller, handler: handler, get frameId() { return frameId; } };
    // Kick once so initial state is correct after each rerun.
    handler();
  } catch (err) {
    // silent — this is purely decorative
  }
})();
</script>
""",
    height=1,
)
