# Live forecast collection

As of 2026-12-21T21:58:13Z — complete analysis.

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
| NWS | 1.83 | -0.69 |
| Pirate Weather | 2.09 | -1.34 |
| Visual Crossing | 2.15 | -1.94 |
| OpenWeather | 2.19 | +0.01 |
| Open-Meteo | 2.73 | -2.03 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 132 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.42 | +0.57 |
| Pirate Weather | 1.55 | +0.73 |
| Visual Crossing | 1.86 | +1.04 |
| OpenWeather | 2.09 | +0.47 |
| Open-Meteo | 2.72 | -1.72 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 215 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.73 |
| Pirate Weather | 2.02 | -1.32 |
| Visual Crossing | 2.17 | -1.89 |
| OpenWeather | 2.22 | -0.13 |
| Open-Meteo | 2.78 | -2.09 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 215 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.51 | +0.55 |
| NWS | 1.53 | +0.44 |
| Visual Crossing | 1.95 | +0.94 |
| OpenWeather | 2.28 | +0.53 |
| Open-Meteo | 2.73 | -1.74 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
