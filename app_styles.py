"""Load the dashboard stylesheet from disk when it changes."""

from functools import lru_cache
from pathlib import Path

import streamlit as st

STYLES_PATH = Path(__file__).resolve().parent / ".streamlit" / "dashboard.css"


@lru_cache(maxsize=1)
def _stylesheet(mtime_ns: int) -> str:
    return f"<style>{STYLES_PATH.read_text(encoding='utf-8')}</style>"


def load_css() -> None:
    st.markdown(_stylesheet(STYLES_PATH.stat().st_mtime_ns), unsafe_allow_html=True)
