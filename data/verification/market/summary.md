# Live forecast collection

As of 2026-12-24T11:24:13Z — complete analysis.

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
| Outcome | awaiting_outcome | 160 |
| Outcome | measurement_pending | 160 |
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
| NWS | 1.76 | -0.89 |
| Pirate Weather | 2.05 | -1.43 |
| Visual Crossing | 2.20 | -2.02 |
| OpenWeather | 2.28 | -0.27 |
| Open-Meteo | 2.78 | -2.13 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 124 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.49 | +0.30 |
| Pirate Weather | 1.59 | +0.55 |
| Visual Crossing | 1.92 | +0.87 |
| OpenWeather | 2.32 | +0.01 |
| Open-Meteo | 2.95 | -2.00 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 209 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.75 | -0.87 |
| Pirate Weather | 2.00 | -1.40 |
| Visual Crossing | 2.22 | -1.96 |
| OpenWeather | 2.27 | -0.24 |
| Open-Meteo | 2.86 | -2.21 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 209 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.55 | +0.43 |
| NWS | 1.59 | +0.29 |
| Visual Crossing | 2.00 | +0.80 |
| OpenWeather | 2.43 | +0.28 |
| Open-Meteo | 2.92 | -1.96 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
