# Live forecast collection

As of 2026-12-25T18:49:12Z — complete analysis.

Expected captures: 3875. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 410 |
| Collection | request_failed | 1 |
| Collection | saved | 3414 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 744 |
| Timing | market_late | 2270 |
| Outcome | awaiting_outcome | 10 |
| Outcome | measurement_pending | 240 |
| Outcome | ready | 4308 |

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

Verified against Kalshi settlement from The Weather Company over 132 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.93 |
| Pirate Weather | 2.00 | -1.41 |
| Visual Crossing | 2.21 | -2.00 |
| OpenWeather | 2.22 | -0.13 |
| Open-Meteo | 2.73 | -2.15 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 131 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.63 | +0.40 |
| Pirate Weather | 1.71 | +0.64 |
| Visual Crossing | 2.06 | +0.96 |
| OpenWeather | 2.63 | +0.32 |
| Open-Meteo | 3.02 | -2.08 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.87 |
| Pirate Weather | 1.97 | -1.35 |
| Visual Crossing | 2.22 | -1.95 |
| OpenWeather | 2.22 | -0.15 |
| Open-Meteo | 2.84 | -2.20 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 218 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.64 | +0.51 |
| NWS | 1.66 | +0.36 |
| Visual Crossing | 2.07 | +0.86 |
| OpenWeather | 2.60 | +0.44 |
| Open-Meteo | 2.92 | -1.99 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
