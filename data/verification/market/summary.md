# Live forecast collection

As of 2026-12-19T06:07:49Z — complete analysis.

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
| Outcome | awaiting_outcome | 100 |
| Outcome | measurement_pending | 220 |
| Outcome | ready | 4158 |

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
| NWS | 1.75 | -0.67 |
| Pirate Weather | 2.13 | -1.39 |
| Visual Crossing | 2.14 | -1.95 |
| OpenWeather | 2.28 | -0.11 |
| Open-Meteo | 2.56 | -2.02 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 124 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.57 | +0.57 |
| Pirate Weather | 1.60 | +0.73 |
| Visual Crossing | 1.80 | +0.89 |
| OpenWeather | 2.16 | +0.30 |
| Open-Meteo | 2.90 | -2.08 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 199 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.73 | -0.72 |
| Pirate Weather | 2.04 | -1.35 |
| Visual Crossing | 2.18 | -1.92 |
| OpenWeather | 2.26 | -0.19 |
| Open-Meteo | 2.73 | -2.18 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 199 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.52 | +0.58 |
| NWS | 1.60 | +0.43 |
| Visual Crossing | 1.91 | +0.87 |
| OpenWeather | 2.33 | +0.50 |
| Open-Meteo | 2.81 | -1.94 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
