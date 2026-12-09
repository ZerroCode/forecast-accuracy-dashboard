"""Forecast Accuracy — Streamlit entry point.

Foundation only. The route table, sticky masthead, fixed sky layer, and sidebar
toggles live here. Each page's content lives in its own ``app_pages/*.py``
module.
"""

import sys
from pathlib import Path
from threading import Lock

import streamlit as st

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
    # Palette
    "--bg": "#0d1828",
    "--paper": "#131f32e8",
    "--paper-solid": "#172443",
    "--ink": "#f7faff",
    "--card-text": "#f7faff",
    "--muted": "#c0d0e4",
    "--card-muted": "#9db0cf",
    "--blue": "#b6ddff",
    "--line": "#ffffff38",
    "--card-line": "#ffffff26",
    "--wash": "#31465d",
    "--orange": "#ffd3ac",
    "--glass-hover": "#26384cf0",
    "--chart-fill": "#9ec9f1",
    # Scrim darkens the sky so light text contrasts
    "--sky-scrim": "linear-gradient(96deg, #07101c9c, transparent 80%)",
    # Masthead dark gradient fading-in on scroll
    "--masthead-fade": "linear-gradient(#081329eb, #081329bf 52%, #08132900)",
    # Nav
    "--nav-text": "#ffffffb0",
    "--nav-text-current": "#ffffff",
    "--nav-cloud": "#d7eaff",
    "--nav-glow": "#eaf5ff",
    # Chip + toggle + popover-trigger buttons
    "--chip-bg": "#182b43cc",
    "--chip-border": "#ffffff52",
    "--chip-text": "#ffffff",
    # Popover panel + its buttons
    "--popover-bg": "#0f1d32f5",
    "--popover-text": "#f7faff",
    "--popover-border": "#ffffff40",
    "--button-bg": "#1b2b47",
    "--button-bg-hover": "#263c5f",
    "--button-border": "#ffffff2e",
    "--button-text": "#f7faff",
    "--button-primary-bg": "#4a85c8",
    "--button-primary-text": "#ffffff",
    # Streamlit's own CSS variables (from config.toml) — overridden per theme
    # so native widgets (buttons, selectboxes) re-color on toggle instead of
    # staying at their boot-time config.toml values.
    "--background-color": "#0d1828",
    "--secondary-background-color": "#1b2b47",
    "--primary-color": "#4a85c8",
    "--text-color": "#f7faff",
    # Theme toggle icon state (dark mode = sun visible, moon hidden)
    "--sun-opacity": "1",
    "--sun-rotate": "0deg",
    "--moon-opacity": "0",
    "--moon-rotate": "-65deg",
}
_LIGHT_VARS = {
    # Palette — daytime sky, dark navy text
    "--bg": "#b8d4ec",
    "--paper": "#ffffffe6",
    "--paper-solid": "#ffffff",
    "--ink": "#0f2340",
    "--card-text": "#0f2340",
    "--muted": "#48607a",
    "--card-muted": "#48607a",
    "--blue": "#2a548a",
    "--line": "#0f234033",
    "--card-line": "#0f234022",
    "--wash": "#dae7f3",
    "--orange": "#a84e2d",
    "--glass-hover": "#ffffffee",
    "--chart-fill": "#2a548a",
    # Scrim brightens the sky so dark text contrasts, even over a night scene
    "--sky-scrim": "linear-gradient(94deg, #f0f7ffee, #f0f7ffbb 60%, #f0f7ff55)",
    # Masthead light gradient
    "--masthead-fade": "linear-gradient(#f0f6ffe6, #f0f6ffb0 52%, #f0f6ff00)",
    # Nav — dark text on light overlay
    "--nav-text": "#0f2340a0",
    "--nav-text-current": "#0f2340",
    "--nav-cloud": "#4a85c8",
    "--nav-glow": "#2a548a",
    # Chip + toggle
    "--chip-bg": "#ffffffd9",
    "--chip-border": "#0f234040",
    "--chip-text": "#0f2340",
    # Popover panel + buttons
    "--popover-bg": "#ffffffee",
    "--popover-text": "#0f2340",
    "--popover-border": "#0f234022",
    "--button-bg": "#eef3f9",
    "--button-bg-hover": "#dce8f3",
    "--button-border": "#0f234022",
    "--button-text": "#0f2340",
    "--button-primary-bg": "#2a548a",
    "--button-primary-text": "#ffffff",
    # Streamlit-native variable names flipped for light mode
    "--background-color": "#b8d4ec",
    "--secondary-background-color": "#eef3f9",
    "--primary-color": "#2a548a",
    "--text-color": "#0f2340",
    # Theme toggle icon state (light mode = moon visible, sun hidden)
    "--sun-opacity": "0",
    "--sun-rotate": "-65deg",
    "--moon-opacity": "1",
    "--moon-rotate": "0deg",
}
_theme = st.session_state["atm_theme"]

# Set data-theme on <html> via a tiny 1-px components iframe so CSS
# attribute selectors apply to React-portaled elements (popovers, tooltips).
# st.components.v1.html is marked for 2026-06-01 removal but is still the
# supported path for 0-height inline scripts in current Streamlit.
import streamlit.components.v1 as _components  # noqa: E402

_components.html(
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

# 4 — Fixed sky stage behind every page.
st.markdown(_sky.render_sky(scene), unsafe_allow_html=True)
st.markdown(f"<style>{_sky.landing_css(scene)}</style>", unsafe_allow_html=True)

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
_chip_mask_url = _sky.icon_mask_url(scene)
st.markdown(
    f"<style>.st-key-station_chip_popover_slot "
    f"{{--chip-icon-mask: {_chip_mask_url};}}</style>",
    unsafe_allow_html=True,
)

if weather is not None:
    _chip_temp = f"{round(weather['temperature_f'])}°F"
else:
    _chip_temp = "—°"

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
        # City is a popover whose trigger IS the station chip. The condition
        # icon is a Material Symbol so it renders big + perfectly centered
        # inside the chip; the label carries the station code and current
        # temperature.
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
                    is_current_station = station.id == active_station.id
                    if st.button(
                        f"{station.city}  ({station.nws_code})",
                        key=f"pick_city_{station.id}",
                        use_container_width=True,
                        type="primary" if is_current_station else "secondary",
                    ):
                        st.session_state["atm_station"] = station.id
                        st.rerun()
        with st.container(
            key=f"sky_popover_slot{'' if _is_live_sky else '_preview'}"
        ):
            with st.popover("Sky preview", use_container_width=False, help="Sky preview"):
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
        with st.container(key="theme_toggle_slot"):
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

# 8 — Navbar auto-hide-on-scroll-down / show-on-scroll-up. Runs in a 1px
# components iframe so the <script> isn't stripped by st.markdown's
# sanitizer. window.parent reaches the main page; we find the actual
# scrolling element (Streamlit's main container, not window) and toggle
# two classes on the masthead: fl-nav--hidden (slide up + fade) and
# fl-nav--scrolled (gradient background appears). Survives reruns by
# detaching any previously-registered handler before re-attaching.
_components.html(
    """
<script>
(function() {
  try {
    var win = window.parent;
    var doc = win.document;

    // Detach any listener we installed in a previous rerun.
    var KEY = '__fl_nav_scroll_state__';
    var prev = win[KEY];
    if (prev && prev.scroller && prev.handler) {
      prev.scroller.removeEventListener('scroll', prev.handler);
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
    var ticking = false;
    var JITTER = 10;
    var TOP_THRESHOLD = 80;

    var handler = function() {
      if (ticking) return;
      ticking = true;
      win.requestAnimationFrame(function() {
        var nav = findNav();
        if (!nav) { ticking = false; return; }
        var y = scroller.scrollTop || win.scrollY || 0;
        var delta = y - lastY;

        // At the very top: always visible, no scrolled background.
        if (y < TOP_THRESHOLD) {
          nav.classList.remove('fl-nav--hidden');
          nav.classList.remove('fl-nav--scrolled');
          lastY = y;
          ticking = false;
          return;
        }

        // Ignore tiny jitter.
        if (Math.abs(delta) < JITTER) {
          ticking = false;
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
        ticking = false;
      });
    };

    scroller.addEventListener('scroll', handler, { passive: true });
    // Window-level scroll as a fallback if the main container doesn't scroll
    win.addEventListener('scroll', handler, { passive: true });
    win[KEY] = { scroller: scroller, handler: handler };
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
