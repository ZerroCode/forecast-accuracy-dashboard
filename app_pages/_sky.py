"""Pure HTML + CSS sky layer.

``render_sky(scene)`` returns a self-contained HTML string for a fixed-
position background. No JavaScript — every animation runs from the shared
stylesheet via class hooks:

    <div class="fl-sky fl-sky--rain">
      <div class="live-sky">
        <div class="sky-cloud-plate"></div>
        ...
        <div class="precipitation">
          <i class="near" style="--x:…;--y:…;…"></i>
          … 144 particles for rain, 84 for snow, 110 stars for night …
        </div>
      </div>
      <div class="sky-scrim"></div>
    </div>

Scatter positions use the same deterministic ``sin``-based hash as the Figma
Make `Sky.tsx`, so the particle layout is stable between reruns.
"""

from __future__ import annotations

import math

SCENE_IDS: tuple[str, ...] = (
    "rain",
    "snow",
    "day",
    "night",
    "cloud",
    "fog",
    "sunrise",
    "sunset",
)

SCENE_LABELS: dict[str, str] = {
    "rain": "Rain",
    "snow": "Snow",
    "day": "Clear day",
    "night": "Clear night",
    "cloud": "Cloudy",
    "fog": "Fog",
    "sunrise": "Sunrise",
    "sunset": "Sunset",
}


def _scatter(i: int, salt: int) -> float:
    value = math.sin((i + 1) * 12.9898 + salt * 78.233) * 43758.5453
    return value - math.floor(value)


def _particles(scene: str) -> str:
    if scene == "rain":
        count = 144
    elif scene == "snow":
        count = 84
    elif scene == "night":
        count = 110
    else:
        return ""
    items: list[str] = []
    for i in range(count):
        near = i % 3 == 0
        x = _scatter(i, 1) * 115 - 4
        y = _scatter(i, 2) * 115 - 22
        if scene == "rain":
            time = (0.66 if near else 1.05) + _scatter(i, 3) * 0.64
        elif scene == "snow":
            time = (7 if near else 12) + _scatter(i, 3) * 8
        else:
            time = 3 + _scatter(i, 3) * 6
        lag = -_scatter(i, 4) * 22
        size = 0.6 + _scatter(i, 5) * (3.5 if near else 1.65)
        streak = (40 if near else 17) + _scatter(i, 6) * (42 if near else 26)
        cls = "near" if near else "far"
        items.append(
            f'<i class="{cls}" style="--x:{x:.3f}%;--y:{y:.3f}%;--time:{time:.3f}s;'
            f'--lag:{lag:.3f}s;--size:{size:.3f}px;--streak:{streak:.2f}px"></i>'
        )
    return f'<div class="precipitation">{"".join(items)}</div>'


def _ripples(scene: str) -> str:
    if scene != "rain":
        return ""
    items: list[str] = []
    for idx, x in enumerate((15, 37, 64, 83)):
        bottom = 4 + (idx % 2) * 4
        items.append(
            f'<i style="left:{x}%;bottom:{bottom}%;animation-delay:{-idx * 1.7:.1f}s"></i>'
        )
    return f'<div class="rain-ripples">{"".join(items)}</div>'


def _naturals(scene: str) -> str:
    bits: list[str] = []
    if scene == "day":
        bits.append('<div class="natural-sun"></div>')
    if scene == "night":
        bits.append('<div class="natural-moon"><span></span></div>')
    if scene in ("sunrise", "sunset"):
        bits.append('<div class="natural-horizon"></div>')
    if scene == "fog":
        bits.append('<div class="fog-lines"><span></span><span></span><span></span></div>')
    return "".join(bits)


def render_sky(scene: str = "day") -> str:
    if scene not in SCENE_IDS:
        scene = "day"
    return (
        f'<div class="fl-sky fl-sky--{scene}" aria-hidden="true">'
        f'<div class="live-sky">'
        f'<div class="sky-cloud-plate"></div>'
        f'<div class="sky-cloud-veil"></div>'
        f'<div class="sky-horizon"></div>'
        f"{_naturals(scene)}"
        f"{_particles(scene)}"
        f"{_ripples(scene)}"
        f"</div>"
        f'<div class="sky-scrim"></div>'
        f"</div>"
    )


# ---------------------------------------------------------------------------
# SVG icon library for sky scenes (used by the chip popover + sky popover).
# Rendered via CSS mask-image so the icon color follows currentColor + the
# theme. No font dependency.
# ---------------------------------------------------------------------------

SCENE_SVGS: dict[str, str] = {
    "live": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<polyline points='23 4 23 10 17 10'/>"
        "<polyline points='1 20 1 14 7 14'/>"
        "<path d='M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15'/>"
        "</svg>"
    ),
    "day": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<circle cx='12' cy='12' r='4'/>"
        "<path d='M12 2v2M12 20v2M4 12H2M22 12h-2M5.6 5.6 4.2 4.2M19.8 19.8l-1.4-1.4M5.6 18.4l-1.4 1.4M19.8 4.2l-1.4 1.4'/>"
        "</svg>"
    ),
    "night": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M20 15A9 9 0 0 1 9 4a9 9 0 1 0 11 11Z'/>"
        "</svg>"
    ),
    "cloud": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z'/>"
        "</svg>"
    ),
    "rain": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M20 16.58A5 5 0 0 0 18 7h-1.26A8 8 0 1 0 4 15.25'/>"
        "<line x1='16' y1='14' x2='15' y2='18'/>"
        "<line x1='8' y1='14' x2='7' y2='18'/>"
        "<line x1='12' y1='16' x2='11' y2='20'/>"
        "</svg>"
    ),
    "snow": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<line x1='12' y1='2' x2='12' y2='22'/>"
        "<line x1='2' y1='12' x2='22' y2='12'/>"
        "<line x1='4.9' y1='4.9' x2='19.1' y2='19.1'/>"
        "<line x1='4.9' y1='19.1' x2='19.1' y2='4.9'/>"
        "</svg>"
    ),
    "fog": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<line x1='3' y1='8' x2='21' y2='8'/>"
        "<line x1='5' y1='13' x2='19' y2='13'/>"
        "<line x1='3' y1='18' x2='21' y2='18'/>"
        "</svg>"
    ),
    "sunrise": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M17 18a5 5 0 0 0-10 0'/>"
        "<line x1='12' y1='9' x2='12' y2='2'/>"
        "<line x1='4.2' y1='10.2' x2='5.6' y2='11.6'/>"
        "<line x1='1' y1='18' x2='3' y2='18'/>"
        "<line x1='21' y1='18' x2='23' y2='18'/>"
        "<line x1='18.4' y1='11.6' x2='19.8' y2='10.2'/>"
        "<line x1='23' y1='22' x2='1' y2='22'/>"
        "<polyline points='8 6 12 2 16 6'/>"
        "</svg>"
    ),
    "sunset": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M17 18a5 5 0 0 0-10 0'/>"
        "<line x1='12' y1='9' x2='12' y2='2'/>"
        "<line x1='4.2' y1='10.2' x2='5.6' y2='11.6'/>"
        "<line x1='1' y1='18' x2='3' y2='18'/>"
        "<line x1='21' y1='18' x2='23' y2='18'/>"
        "<line x1='18.4' y1='11.6' x2='19.8' y2='10.2'/>"
        "<line x1='23' y1='22' x2='1' y2='22'/>"
        "<polyline points='16 5 12 9 8 5'/>"
        "</svg>"
    ),
}


def icon_mask_url(scene: str) -> str:
    """Return a ready-to-use ``url("data:image/svg+xml;utf8,...")`` for the
    given scene, suitable for CSS ``mask-image``. Falls back to "live"."""
    import urllib.parse as _url

    svg = SCENE_SVGS.get(scene, SCENE_SVGS["live"])
    return "url(\"data:image/svg+xml;utf8," + _url.quote(svg, safe="") + "\")"


def resolve_scene(weather: dict | None, preview: str | None = "live") -> str:
    """Pick the scene id from weather data, or honour the preview override.

    ``weather`` has the Open-Meteo trim produced by
    ``_atmosphere.fetch_station_weather``.
    """
    if preview and preview != "live" and preview in SCENE_IDS:
        return preview
    if not weather:
        return "day"
    code = int(weather.get("weather_code", 0) or 0)
    is_day = bool(weather.get("is_day", 1))
    if code in (71, 73, 75, 77, 85, 86):
        return "snow"
    if code in (45, 48):
        return "fog"
    if code >= 51:
        return "rain"
    if code >= 2:
        return "cloud"
    return "day" if is_day else "night"
