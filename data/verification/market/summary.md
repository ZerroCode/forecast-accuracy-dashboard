# Live forecast collection

As of 2026-12-19T13:10:09Z — complete analysis.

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
| Outcome | awaiting_outcome | 70 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4248 |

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

Verified against Kalshi settlement from The Weather Company over 129 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.68 |
| Pirate Weather | 2.13 | -1.37 |
| Visual Crossing | 2.14 | -1.93 |
| OpenWeather | 2.25 | -0.17 |
| Open-Meteo | 2.55 | -2.01 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 128 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.54 | +0.55 |
| Pirate Weather | 1.57 | +0.69 |
| Visual Crossing | 1.81 | +0.89 |
| OpenWeather | 2.19 | +0.29 |
| Open-Meteo | 2.91 | -2.00 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 204 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.75 | -0.73 |
| Pirate Weather | 2.04 | -1.34 |
| Visual Crossing | 2.18 | -1.91 |
| OpenWeather | 2.24 | -0.22 |
| Open-Meteo | 2.72 | -2.16 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 203 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.51 | +0.56 |
| NWS | 1.58 | +0.42 |
| Visual Crossing | 1.91 | +0.87 |
| OpenWeather | 2.35 | +0.50 |
| Open-Meteo | 2.82 | -1.88 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
