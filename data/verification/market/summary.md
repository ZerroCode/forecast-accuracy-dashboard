# Live forecast collection

As of 2026-12-30T22:00:21Z — complete analysis.

Expected captures: 3875. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 290 |
| Collection | request_failed | 1 |
| Collection | saved | 3534 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 784 |
| Timing | market_late | 2350 |
| Outcome | awaiting_outcome | 10 |
| Outcome | measurement_pending | 320 |
| Outcome | ready | 4388 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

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

Verified against Kalshi settlement from The Weather Company over 140 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.84 | -0.75 |
| Pirate Weather | 2.05 | -1.28 |
| OpenWeather | 2.10 | -0.27 |
| Visual Crossing | 2.14 | -1.75 |
| Open-Meteo | 2.49 | -1.79 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 139 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.71 | +0.50 |
| Pirate Weather | 1.85 | +0.79 |
| Visual Crossing | 2.09 | +1.14 |
| OpenWeather | 2.43 | +0.53 |
| Open-Meteo | 2.84 | -1.95 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.85 | -0.76 |
| Pirate Weather | 1.98 | -1.24 |
| OpenWeather | 2.15 | -0.22 |
| Visual Crossing | 2.17 | -1.77 |
| Open-Meteo | 2.65 | -1.94 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 218 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.66 | +0.40 |
| Pirate Weather | 1.70 | +0.61 |
| Visual Crossing | 2.10 | +0.99 |
| OpenWeather | 2.49 | +0.53 |
| Open-Meteo | 2.82 | -1.90 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
