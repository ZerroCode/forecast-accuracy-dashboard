# Live forecast collection

As of 2026-12-26T12:52:40Z — complete analysis.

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
| Outcome | awaiting_outcome | 170 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4148 |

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
| NWS | 1.84 | -0.97 |
| Pirate Weather | 2.06 | -1.44 |
| OpenWeather | 2.16 | -0.20 |
| Visual Crossing | 2.23 | -2.01 |
| Open-Meteo | 2.74 | -2.19 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 123 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.63 | +0.35 |
| Pirate Weather | 1.74 | +0.62 |
| Visual Crossing | 2.08 | +0.94 |
| OpenWeather | 2.69 | +0.32 |
| Open-Meteo | 3.09 | -2.12 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.82 | -0.89 |
| Pirate Weather | 1.99 | -1.36 |
| OpenWeather | 2.21 | -0.18 |
| Visual Crossing | 2.23 | -1.95 |
| Open-Meteo | 2.85 | -2.23 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 210 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.64 | +0.48 |
| NWS | 1.66 | +0.32 |
| Visual Crossing | 2.08 | +0.84 |
| OpenWeather | 2.63 | +0.42 |
| Open-Meteo | 2.97 | -2.03 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
