# Live forecast collection

As of 2026-12-28T08:00:03Z — complete analysis.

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
| NWS | 1.82 | -0.94 |
| OpenWeather | 2.11 | -0.31 |
| Pirate Weather | 2.12 | -1.40 |
| Visual Crossing | 2.21 | -1.91 |
| Open-Meteo | 2.62 | -2.06 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 123 shared station-days and 16 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.59 | +0.37 |
| Pirate Weather | 1.78 | +0.70 |
| Visual Crossing | 2.09 | +1.02 |
| OpenWeather | 2.60 | +0.40 |
| Open-Meteo | 3.05 | -2.08 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.81 | -0.87 |
| Pirate Weather | 2.02 | -1.35 |
| OpenWeather | 2.18 | -0.24 |
| Visual Crossing | 2.22 | -1.90 |
| Open-Meteo | 2.78 | -2.15 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 210 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.64 | +0.33 |
| Pirate Weather | 1.66 | +0.52 |
| Visual Crossing | 2.09 | +0.88 |
| OpenWeather | 2.57 | +0.46 |
| Open-Meteo | 2.95 | -2.01 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
