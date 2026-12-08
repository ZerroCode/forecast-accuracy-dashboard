"""Shared encodings for accuracy charts. Rates are fractions; errors are in °F."""

from html import escape


def quality_color(measure: str, value: float) -> str:
    """Interpolate red → yellow → green using fixed, labeled reference points."""
    quality = value if measure == "rate" else 1 - abs(value) / 4
    quality = max(0.0, min(quality, 1.0))
    if quality < 0.5:
        start, end, fraction = "poor", "mid", quality * 2
    else:
        start, end, fraction = "mid", "good", (quality - 0.5) * 2
    return f"color-mix(in srgb, var(--quality-{start}), var(--quality-{end}) {fraction:.2%})"


def quality_legend(measure: str) -> str:
    if measure == "rate":
        labels = ("0% hits", "50% hits", "100% hits")
    elif measure == "bias":
        labels = ("≥4°F from zero", "2°F from zero", "Zero bias")
    else:
        labels = ("≥4°F miss", "2°F miss", "0°F miss")
    return (
        '<div class="quality-legend" role="group" aria-label="Accuracy color scale">'
        '<div class="quality-ramp" aria-hidden="true"></div><div class="quality-labels">'
        + "".join(f"<span>{level}<small>{label}</small></span>"
                  for level, label in zip(("Less ideal", "Neutral midpoint", "More ideal"), labels))
        + "</div></div>"
    )


def value_label(measure: str, value: float) -> str:
    if measure == "rate":
        return f"{value:.1%}"
    sign = "+" if measure == "bias" and value > 0 else ""
    return f"{sign}{value:.2f}°F"


def ranking_bars(entries: list[tuple[str, float]], measure: str, limit: float) -> str:
    """Render one measured value per row, using the same axis for comparable panels."""
    signed = measure == "bias"
    edge = "100%" if measure == "rate" else f"{limit:g}°F"
    left_tick = f"−{edge}" if signed else "0"
    middle_tick = "<span>0</span>" if signed else ""
    rows = []
    for name, value in entries:
        left = 0.0
        width = abs(value) / limit * 100
        if signed:
            width /= 2
            left = 50 - width if value < 0 else 50
        label = value_label(measure, value)
        name = escape(name)
        rows.append(
            f'<div class="bar-row" role="group" aria-label="{name}: {label}">'
            f'<span>{name}</span><span class="bar-track" aria-hidden="true">'
            f'<span class="bar-fill" style="left:{left:.3f}%;width:{width:.3f}%;'
            f'background:{quality_color(measure, value)}"></span></span>'
            f'<span class="bar-value">{label}</span></div>'
        )
    axis = f'<div class="quality-axis" aria-hidden="true"><div><span>{left_tick}</span>{middle_tick}<span>{edge}</span></div></div>'
    return f'<div class="quality-bars{" signed" if signed else ""}">{axis}{"".join(rows)}</div>'
