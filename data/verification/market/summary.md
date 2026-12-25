# Live forecast collection

As of 2026-12-25T13:35:35Z — complete analysis.

Expected captures: 3795. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 370 |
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
| NWS | 1.77 | -0.93 |
| Pirate Weather | 2.00 | -1.40 |
| Visual Crossing | 2.21 | -2.00 |
| OpenWeather | 2.24 | -0.16 |
| Open-Meteo | 2.77 | -2.18 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 128 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.62 | +0.41 |
| Pirate Weather | 1.72 | +0.64 |
| Visual Crossing | 2.05 | +0.92 |
| OpenWeather | 2.63 | +0.35 |
| Open-Meteo | 3.05 | -2.09 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 216 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.87 |
| Pirate Weather | 1.97 | -1.35 |
| Visual Crossing | 2.22 | -1.94 |
| OpenWeather | 2.24 | -0.17 |
| Open-Meteo | 2.87 | -2.22 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 215 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.64 | +0.50 |
| NWS | 1.67 | +0.35 |
| Visual Crossing | 2.06 | +0.83 |
| OpenWeather | 2.60 | +0.46 |
| Open-Meteo | 2.94 | -2.00 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
