# Live forecast collection

As of 2026-12-17T18:49:20Z — complete analysis.

Expected captures: 3875. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 330 |
| Collection | request_failed | 1 |
| Collection | saved | 3494 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 744 |
| Timing | market_late | 2350 |
| Outcome | measurement_pending | 320 |
| Outcome | ready | 4318 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 77 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.87 | -0.83 |
| Open-Meteo | 2.23 | -1.27 |
| Visual Crossing | 2.24 | -1.82 |
| Pirate Weather | 2.26 | -1.72 |
| OpenWeather | 2.28 | +0.08 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 77 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.50 | +0.33 |
| NWS | 1.78 | +0.40 |
| Visual Crossing | 2.12 | +0.95 |
| OpenWeather | 2.21 | +0.55 |
| Open-Meteo | 2.85 | -1.83 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 135 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.72 |
| Pirate Weather | 2.16 | -1.46 |
| Visual Crossing | 2.18 | -1.95 |
| OpenWeather | 2.30 | -0.24 |
| Open-Meteo | 2.59 | -1.96 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 135 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.56 | +0.51 |
| Pirate Weather | 1.64 | +0.63 |
| Visual Crossing | 1.85 | +0.77 |
| OpenWeather | 2.22 | +0.22 |
| Open-Meteo | 3.03 | -2.24 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 207 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.74 | -0.74 |
| Pirate Weather | 2.07 | -1.39 |
| Visual Crossing | 2.21 | -1.92 |
| OpenWeather | 2.26 | -0.24 |
| Open-Meteo | 2.75 | -2.14 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 207 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.56 | +0.54 |
| NWS | 1.59 | +0.43 |
| Visual Crossing | 1.94 | +0.82 |
| OpenWeather | 2.36 | +0.48 |
| Open-Meteo | 2.88 | -2.01 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
