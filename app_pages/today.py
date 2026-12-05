"""Today — live weather hero, tomorrow's forecast, thermometer, yesterday scorecard.

Filled in by the next commit. This stub ensures the nav tab exists so the
atmosphere shell can light up even before page content lands.
"""
import streamlit as st

st.html(
    """
<section class="deck-width" style="padding-top:24px">
  <p class="eyebrow" style="font: 500 12px/1.4 var(--font-mono); letter-spacing: .12em; text-transform: uppercase; color: var(--muted)">01 / Live station snapshot</p>
  <h1 style="font-size: clamp(2.8rem, 6vw, 4.8rem); line-height: 1.05; margin-top: 8px;">Today</h1>
  <p style="margin-top: 8px; color: var(--muted); max-width: 42rem;">The live hero, tomorrow card, forecast thermometer, and "How did yesterday go?" scorecard arrive in the next commit.</p>
</section>
"""
)
