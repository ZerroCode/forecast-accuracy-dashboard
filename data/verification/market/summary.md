# Live forecast collection

As of 2026-12-31T10:39:55Z — complete analysis.

Expected captures: 3715. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 250 |
| Collection | request_failed | 1 |
| Collection | saved | 3414 |
| Timing | daily_before_schedule | 360 |
| Timing | daily_late | 784 |
| Timing | market_late | 2270 |
| Outcome | awaiting_outcome | 170 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4228 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 72 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.88 | -0.82 |
| Open-Meteo | 2.14 | -1.11 |
| Visual Crossing | 2.20 | -1.75 |
| Pirate Weather | 2.21 | -1.64 |
| OpenWeather | 2.32 | +0.17 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 72 shared station-days and 9 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.41 | +0.27 |
| NWS | 1.64 | +0.33 |
| Visual Crossing | 2.12 | +0.91 |
| OpenWeather | 2.29 | +0.48 |
| Open-Meteo | 2.91 | -1.94 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 140 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.84 | -0.75 |
| Pirate Weather | 2.05 | -1.28 |
| OpenWeather | 2.10 | -0.27 |
| Visual Crossing | 2.14 | -1.75 |
| Open-Meteo | 2.49 | -1.79 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 139 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.71 | +0.50 |
| Pirate Weather | 1.85 | +0.79 |
| Visual Crossing | 2.09 | +1.14 |
| OpenWeather | 2.43 | +0.53 |
| Open-Meteo | 2.84 | -1.95 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.87 | -0.73 |
| Pirate Weather | 1.98 | -1.21 |
| OpenWeather | 2.12 | -0.13 |
| Visual Crossing | 2.14 | -1.73 |
| Open-Meteo | 2.57 | -1.83 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 210 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.66 | +0.44 |
| Pirate Weather | 1.72 | +0.66 |
| Visual Crossing | 2.12 | +1.04 |
| OpenWeather | 2.51 | +0.61 |
| Open-Meteo | 2.82 | -1.86 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
