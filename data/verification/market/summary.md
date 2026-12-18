# Live forecast collection

As of 2026-12-18T09:27:54Z — complete analysis.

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

Verified against Kalshi settlement from The Weather Company over 77 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.87 | -0.83 |
| Open-Meteo | 2.23 | -1.27 |
| Visual Crossing | 2.24 | -1.82 |
| Pirate Weather | 2.26 | -1.72 |
| OpenWeather | 2.28 | +0.08 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 77 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.50 | +0.33 |
| NWS | 1.78 | +0.40 |
| Visual Crossing | 2.12 | +0.95 |
| OpenWeather | 2.21 | +0.55 |
| Open-Meteo | 2.85 | -1.83 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 127 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.81 | -0.69 |
| Pirate Weather | 2.16 | -1.41 |
| Visual Crossing | 2.17 | -1.93 |
| OpenWeather | 2.31 | -0.17 |
| Open-Meteo | 2.59 | -2.00 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 127 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.61 | +0.49 |
| Pirate Weather | 1.63 | +0.67 |
| Visual Crossing | 1.82 | +0.80 |
| OpenWeather | 2.23 | +0.28 |
| Open-Meteo | 2.97 | -2.16 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 199 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.72 |
| Pirate Weather | 2.07 | -1.36 |
| Visual Crossing | 2.21 | -1.91 |
| OpenWeather | 2.27 | -0.20 |
| Open-Meteo | 2.76 | -2.16 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 199 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.55 | +0.56 |
| NWS | 1.62 | +0.41 |
| Visual Crossing | 1.93 | +0.84 |
| OpenWeather | 2.37 | +0.53 |
| Open-Meteo | 2.84 | -1.96 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
