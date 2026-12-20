# Live forecast collection

As of 2026-12-20T18:17:20Z — complete analysis.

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
| NWS | 1.79 | -0.68 |
| Pirate Weather | 2.08 | -1.30 |
| Visual Crossing | 2.13 | -1.92 |
| OpenWeather | 2.21 | +0.02 |
| Open-Meteo | 2.68 | -1.96 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 132 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.45 | +0.58 |
| Pirate Weather | 1.54 | +0.72 |
| Visual Crossing | 1.82 | +1.01 |
| OpenWeather | 2.18 | +0.42 |
| Open-Meteo | 2.82 | -1.84 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 215 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.73 | -0.69 |
| Pirate Weather | 2.01 | -1.30 |
| Visual Crossing | 2.15 | -1.87 |
| OpenWeather | 2.23 | -0.13 |
| Open-Meteo | 2.74 | -2.05 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 215 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.50 | +0.55 |
| NWS | 1.54 | +0.44 |
| Visual Crossing | 1.93 | +0.92 |
| OpenWeather | 2.33 | +0.50 |
| Open-Meteo | 2.76 | -1.79 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
