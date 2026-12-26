# Live forecast collection

As of 2026-12-26T18:35:34Z — complete analysis.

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
| NWS | 1.83 | -0.87 |
| Pirate Weather | 2.03 | -1.33 |
| OpenWeather | 2.13 | -0.17 |
| Visual Crossing | 2.19 | -1.91 |
| Open-Meteo | 2.68 | -2.14 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 131 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.61 | +0.39 |
| Pirate Weather | 1.76 | +0.69 |
| Visual Crossing | 2.08 | +0.99 |
| OpenWeather | 2.66 | +0.34 |
| Open-Meteo | 3.10 | -2.12 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.81 | -0.83 |
| Pirate Weather | 1.98 | -1.30 |
| OpenWeather | 2.19 | -0.16 |
| Visual Crossing | 2.20 | -1.89 |
| Open-Meteo | 2.81 | -2.20 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 218 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.65 | +0.34 |
| Pirate Weather | 1.66 | +0.53 |
| Visual Crossing | 2.08 | +0.87 |
| OpenWeather | 2.61 | +0.42 |
| Open-Meteo | 2.98 | -2.03 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
