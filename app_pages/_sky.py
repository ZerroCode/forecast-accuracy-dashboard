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
