"""Single entry point for loading the atmosphere stylesheet.

The CSS is read from ``design-handoff/styles.css`` (the flattened, Streamlit-
ready copy of the Figma source) and wrapped in a ``<style>`` tag before being
injected via ``st.markdown``. ``st.markdown`` is deliberate — passing a
``Path`` to ``st.html`` inserts the file content as raw HTML (not inside a
``<style>`` tag) and breaks loading.
"""

from pathlib import Path

import streamlit as st

STYLES_PATH = Path(__file__).resolve().parent / "design-handoff" / "styles.css"


def load_css() -> None:
    """Inject the design-handoff stylesheet into the current page."""
    css = STYLES_PATH.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
