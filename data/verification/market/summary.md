# Live forecast collection

As of 2026-12-28T23:39:10Z — complete analysis.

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
| Outcome | awaiting_outcome | 10 |
| Outcome | measurement_pending | 320 |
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
| NWS | 1.80 | -0.90 |
| Pirate Weather | 2.08 | -1.37 |
| OpenWeather | 2.09 | -0.36 |
| Visual Crossing | 2.19 | -1.88 |
| Open-Meteo | 2.54 | -2.01 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 131 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.61 | +0.42 |
| Pirate Weather | 1.79 | +0.74 |
| Visual Crossing | 2.05 | +1.05 |
| OpenWeather | 2.52 | +0.38 |
| Open-Meteo | 2.98 | -2.05 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.80 | -0.86 |
| Pirate Weather | 2.00 | -1.33 |
| OpenWeather | 2.17 | -0.28 |
| Visual Crossing | 2.21 | -1.88 |
| Open-Meteo | 2.73 | -2.12 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 218 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.65 | +0.36 |
| Pirate Weather | 1.67 | +0.55 |
| Visual Crossing | 2.07 | +0.91 |
| OpenWeather | 2.52 | +0.45 |
| Open-Meteo | 2.91 | -1.99 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
