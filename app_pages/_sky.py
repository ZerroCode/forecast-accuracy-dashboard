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

``storm`` is the rain scene plus lightning, so it carries both the ``--rain``
and ``--storm`` classes. ``landing_css(scene)`` returns the matching splashes or
settled snow for the top edge of every card.

Scatter positions use the same deterministic ``sin``-based hash as the Figma
Make `Sky.tsx`, so the particle layout is stable between reruns.
"""

from __future__ import annotations

import math
import urllib.parse
from functools import lru_cache

SCENE_LABELS: dict[str, str] = {
    "rain": "Rain",
    "storm": "Thunderstorm",
    "snow": "Snow",
    "day": "Clear day",
    "night": "Clear night",
    "cloud": "Cloudy",
    "fog": "Fog",
    "sunrise": "Sunrise",
    "sunset": "Sunset",
}
SCENE_IDS = tuple(SCENE_LABELS)


def _scatter(i: int, salt: int) -> float:
    value = math.sin((i + 1) * 12.9898 + salt * 78.233) * 43758.5453
    return value - math.floor(value)


def _particles(scene: str) -> str:
    raining = scene in ("rain", "storm")
    if raining:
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
        x = _scatter(i, 1)  # 0-1; styles.css spreads it across the scene's width
        y = _scatter(i, 2) * 115 - 22
        if raining:
            time = (0.75 if near else 1.15) + _scatter(i, 3) * 0.5
        elif scene == "snow":
            time = (7 if near else 12) + _scatter(i, 3) * 8
        else:
            time = 3 + _scatter(i, 3) * 6
        lag = -_scatter(i, 4) * 22
        size = 0.6 + _scatter(i, 5) * (3.5 if near else 1.65)
        streak = (40 if near else 17) + _scatter(i, 6) * (42 if near else 26)
        cls = "near" if near else "far"
        items.append(
            f'<i class="{cls}" style="--x:{x:.4f};--y:{y:.3f}%;--time:{time:.3f}s;'
            f'--lag:{lag:.3f}s;--size:{size:.3f}px;--streak:{streak:.2f}px"></i>'
        )
    return f'<div class="precipitation">{"".join(items)}</div>'


def _ripples(scene: str) -> str:
    if scene not in ("rain", "storm"):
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
        bits.append('<div class="shooting-stars"><i></i><i></i><i></i></div>')
    if scene == "storm":
        bits.append('<div class="lightning"><i></i><i></i></div>')
    if scene in ("sunrise", "sunset"):
        bits.append('<div class="natural-horizon"></div>')
    if scene == "fog":
        bits.append('<div class="fog-lines"><span></span><span></span><span></span></div>')
    return "".join(bits)


@lru_cache(maxsize=len(SCENE_LABELS) + 1)
def render_sky(scene: str = "day") -> str:
    if scene not in SCENE_IDS:
        scene = "day"
    classes = "fl-sky--rain fl-sky--storm" if scene == "storm" else f"fl-sky--{scene}"
    return (
        f'<div class="fl-sky {classes}" aria-hidden="true">'
        f'<div class="live-sky">'
        f'<div class="sky-cloud-plate"></div>'
        f'<div class="sky-cloud-veil"></div>'
        f"{_naturals(scene)}"
        f"{_particles(scene)}"
        f"{_ripples(scene)}"
        f"</div>"
        f'<div class="sky-scrim"></div>'
        f"</div>"
    )


# ---------------------------------------------------------------------------
# Rain and snow landing on the cards. Each effect is one animated SVG tile that
# repeats along a card's top edge, so pages need no extra markup.
# ---------------------------------------------------------------------------


def _svg_url(svg: str) -> str:
    return 'url("data:image/svg+xml;utf8,' + urllib.parse.quote(svg, safe="") + '")'


def _splash_tile(width: int = 640, height: int = 22, count: int = 26) -> str:
    """Splashes: a faint flat ring, and three uneven droplets thrown to the left,
    the way the rain is blowing."""
    floor = height - 2
    drops: list[str] = []
    for i in range(count):
        x = 24 + (i + _scatter(i, 11) * 0.9) / count * (width - 44)
        timing = (
            f"dur='{0.8 + _scatter(i, 14) * 1.3:.2f}s' begin='{-_scatter(i, 15) * 2.1:.2f}s' "
            "repeatCount='indefinite'"
        )
        # Each splash plays in the first 40% of its cycle, then waits for the next drop.
        ring = 5 + _scatter(i, 13) * 5
        drops.append(
            f"<ellipse cx='{x:.1f}' cy='{floor + 1}' rx='0' ry='.6' fill='#d9edff' opacity='0'>"
            f"<animate attributeName='rx' values='1;{ring:.1f};{ring:.1f}' keyTimes='0;.4;1' {timing}/>"
            f"<animate attributeName='opacity' values='.6;0;0' keyTimes='0;.4;1' {timing}/></ellipse>"
        )
        for k, lean in enumerate((-9, -4, 4)):
            reach = lean * (0.6 + _scatter(i * 3 + k, 16) * 0.8)
            hop = 4 + _scatter(i * 3 + k, 12) * 13
            size = 0.5 + _scatter(i * 3 + k, 17) * 0.7
            end = 0.22 + _scatter(i * 3 + k, 18) * 0.18
            path = f"M{x:.1f} {floor}q{reach / 2:.1f} {-2 * hop:.1f} {reach:.1f} 0"
            drops.append(
                f"<circle r='{size:.2f}' fill='#e6f4ff' opacity='0'>"
                f"<animateMotion path='{path}' calcMode='linear' keyPoints='0;1;1' keyTimes='0;{end:.2f};1' {timing}/>"
                f"<animate attributeName='opacity' values='.95;.6;0;0' keyTimes='0;{end - 0.04:.2f};{end:.2f};1' {timing}/>"
                "</circle>"
            )
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}'>"
        f"{''.join(drops)}</svg>"
    )


def _snowbank_tile(width: int = 480, height: int = 14) -> str:
    """A lumpy snowbank whose two ends meet, so it repeats without a seam."""
    points = []
    for x in range(0, width + 1, 8):
        turn = x / width * 2 * math.pi
        lump = math.sin(turn * 3) * 1.7 + math.sin(turn * 7 + 1) * 1.2 + math.sin(turn * 13 + 2) * 0.6
        points.append(f"{x} {5 - lump:.2f}")
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}'>"
        "<linearGradient id='g' x2='0' y2='1'><stop offset='.3' stop-color='#fff'/>"
        "<stop offset='1' stop-color='#c3d8ec'/></linearGradient>"
        f"<path d='M0 {height}L{'L'.join(points)}L{width} {height}Z' fill='url(#g)'/></svg>"
    )


def _touchdown_tile(width: int = 560, height: int = 60, count: int = 12) -> str:
    """Flakes that drift down the last stretch and rest on the snowbank as they fade."""
    flakes: list[str] = []
    for i in range(count):
        x = 20 + (i + _scatter(i, 21) * 0.8) / count * (width - 40)
        sway = (_scatter(i, 22) - 0.5) * 22
        timing = (
            f"dur='{5 + _scatter(i, 23) * 5:.2f}s' begin='{-_scatter(i, 24) * 10:.2f}s' "
            "repeatCount='indefinite'"
        )
        flakes.append(
            f"<circle r='{1.1 + _scatter(i, 25) * 1.3:.2f}' fill='#fff' opacity='0'>"
            f"<animateMotion path='M{x:.1f} 2q{sway:.1f} {height / 2:.1f} 0 {height - 5}' "
            f"calcMode='linear' keyPoints='0;1;1' keyTimes='0;.7;1' {timing}/>"
            f"<animate attributeName='opacity' values='0;.9;.9;0' keyTimes='0;.15;.75;1' {timing}/></circle>"
        )
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}'>"
        f"{''.join(flakes)}</svg>"
    )


# Every HTML card, plus the Today page card that is a Streamlit container.
CARDS = ":is(.deck-card,.st-key-results_cta)"


@lru_cache(maxsize=len(SCENE_LABELS) + 1)
def landing_css(scene: str) -> str:
    """CSS that makes the scene's rain or snow land on the cards ("" for dry scenes)."""
    if scene in ("rain", "storm"):
        return (
            f"{CARDS}::before{{content:'';position:absolute;pointer-events:none;"
            "inset:-21px 16px auto;height:22px;"
            f"background:{_svg_url(_splash_tile())} 0 100% repeat-x}}"
            # SVG animations ignore the stylesheet's `animation: none`, so drop them here.
            f"@media (prefers-reduced-motion:reduce){{{CARDS}::before{{display:none}}}}"
        )
    if scene == "snow":
        return (
            f"{CARDS}::before,{CARDS}::after{{content:'';position:absolute;pointer-events:none}}"
            f"{CARDS}::before{{inset:-11px 9px auto;height:14px;border-radius:44px 44px 6px 6px/14px 14px 3px 3px;"
            f"background:{_svg_url(_snowbank_tile())} 0 100% repeat-x;"
            "mask-image:linear-gradient(90deg,transparent,#000 26px calc(100% - 26px),transparent);"
            "transform-origin:bottom;animation:snow-settle 40s ease-out backwards}"
            f"{CARDS}::after{{inset:-62px 24px auto;height:60px;"
            f"background:{_svg_url(_touchdown_tile())} 0 100% repeat-x}}"
            f"@media (prefers-reduced-motion:reduce){{{CARDS}::after{{display:none}}}}"
        )
    return ""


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
    "storm": (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
        "stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M19 16.9A5 5 0 0 0 18 7h-1.26a8 8 0 1 0-11.62 9'/>"
        "<polyline points='13 11 9 17 15 17 11 23'/>"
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


@lru_cache(maxsize=len(SCENE_LABELS) + 1)
def icon_mask_url(scene: str) -> str:
    """Return a ready-to-use ``url("data:image/svg+xml;utf8,...")`` for the
    given scene, suitable for CSS ``mask-image``. Falls back to "live"."""
    return _svg_url(SCENE_SVGS.get(scene, SCENE_SVGS["live"]))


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
    if code >= 95:
        return "storm"
    if code >= 51:
        return "rain"
    if code >= 2:
        return "cloud"
    return "day" if is_day else "night"


def weather_condition(weather: dict | None) -> str:
    """Name the reported condition independently of the decorative preview."""
    if not weather:
        return "Current reading unavailable"
    code = weather["weather_code"]
    scene = resolve_scene(weather)
    if scene == "snow":
        return "Light snow" if code == 71 else "Snow"
    if scene == "rain":
        return "Light rain" if code in (51, 53, 55, 61, 80) else "Rain"
    if scene == "cloud":
        return "Partly cloudy" if code == 2 else "Cloudy"
    if scene in ("fog", "storm"):
        return {"fog": "Fog", "storm": "Thunderstorms"}[scene]
    if code == 1:
        return "Mostly clear"
    return "Sunny" if scene == "day" else "Clear"
