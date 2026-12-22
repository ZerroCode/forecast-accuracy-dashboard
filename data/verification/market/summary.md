# Live forecast collection

As of 2026-12-22T16:41:17Z — complete analysis.

Expected captures: 3875. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 370 |
| Collection | request_failed | 1 |
| Collection | saved | 3454 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 704 |
| Timing | market_late | 2350 |
| Outcome | measurement_pending | 240 |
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
| NWS | 1.82 | -0.76 |
| Pirate Weather | 2.08 | -1.37 |
| Visual Crossing | 2.18 | -1.97 |
| OpenWeather | 2.21 | -0.13 |
| Open-Meteo | 2.76 | -2.08 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 132 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.40 | +0.49 |
| Pirate Weather | 1.53 | +0.72 |
| Visual Crossing | 1.83 | +1.01 |
| OpenWeather | 2.17 | +0.28 |
| Open-Meteo | 2.74 | -1.75 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 217 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.76 | -0.77 |
| Pirate Weather | 2.02 | -1.35 |
| Visual Crossing | 2.20 | -1.93 |
| OpenWeather | 2.24 | -0.19 |
| Open-Meteo | 2.83 | -2.16 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 217 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.51 | +0.53 |
| NWS | 1.53 | +0.41 |
| Visual Crossing | 1.93 | +0.90 |
| OpenWeather | 2.33 | +0.42 |
| Open-Meteo | 2.77 | -1.79 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
