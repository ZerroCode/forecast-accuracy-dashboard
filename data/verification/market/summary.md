# Live forecast collection

As of 2026-12-29T10:48:07Z — complete analysis.

Expected captures: 3755. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 330 |
| Collection | request_failed | 1 |
| Collection | saved | 3374 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 704 |
| Timing | market_late | 2270 |
| Outcome | awaiting_outcome | 170 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4148 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 80 shared station-days and 10 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.82 | -0.82 |
| Open-Meteo | 2.22 | -1.29 |
| Pirate Weather | 2.22 | -1.70 |
| Visual Crossing | 2.23 | -1.82 |
| OpenWeather | 2.31 | +0.00 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 80 shared station-days and 10 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.49 | +0.28 |
| NWS | 1.74 | +0.36 |
| Visual Crossing | 2.10 | +0.86 |
| OpenWeather | 2.20 | +0.46 |
| Open-Meteo | 2.88 | -1.90 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 124 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.80 | -0.90 |
| Pirate Weather | 2.05 | -1.38 |
| OpenWeather | 2.07 | -0.46 |
| Visual Crossing | 2.18 | -1.87 |
| Open-Meteo | 2.55 | -1.98 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 123 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.61 | +0.39 |
| Pirate Weather | 1.77 | +0.72 |
| Visual Crossing | 2.08 | +1.07 |
| OpenWeather | 2.47 | +0.43 |
| Open-Meteo | 2.93 | -2.08 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.80 | -0.85 |
| Pirate Weather | 1.98 | -1.34 |
| OpenWeather | 2.15 | -0.35 |
| Visual Crossing | 2.20 | -1.87 |
| Open-Meteo | 2.73 | -2.10 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 210 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.64 | +0.35 |
| Pirate Weather | 1.66 | +0.53 |
| Visual Crossing | 2.09 | +0.92 |
| OpenWeather | 2.46 | +0.48 |
| Open-Meteo | 2.88 | -1.99 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
