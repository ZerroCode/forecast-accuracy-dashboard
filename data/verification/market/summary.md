# Live forecast collection

As of 2026-12-17T12:53:28Z — complete analysis.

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

Verified against Kalshi settlement from The Weather Company over 64 shared station-days and 8 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.88 | -0.75 |
| Pirate Weather | 2.09 | -1.49 |
| Visual Crossing | 2.25 | -1.74 |
| Open-Meteo | 2.29 | -1.36 |
| OpenWeather | 2.38 | +0.01 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 64 shared station-days and 8 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.48 | +0.27 |
| NWS | 1.56 | +0.22 |
| Visual Crossing | 2.06 | +0.72 |
| OpenWeather | 2.19 | +0.34 |
| Open-Meteo | 2.87 | -2.17 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 135 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.72 |
| Pirate Weather | 2.16 | -1.46 |
| Visual Crossing | 2.18 | -1.95 |
| OpenWeather | 2.30 | -0.24 |
| Open-Meteo | 2.59 | -1.96 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 135 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.56 | +0.51 |
| Pirate Weather | 1.64 | +0.63 |
| Visual Crossing | 1.85 | +0.77 |
| OpenWeather | 2.22 | +0.22 |
| Open-Meteo | 3.03 | -2.24 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 204 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.75 | -0.73 |
| Pirate Weather | 2.08 | -1.39 |
| Visual Crossing | 2.22 | -1.93 |
| OpenWeather | 2.28 | -0.26 |
| Open-Meteo | 2.78 | -2.18 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 204 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.57 | +0.44 |
| Pirate Weather | 1.57 | +0.53 |
| Visual Crossing | 1.92 | +0.78 |
| OpenWeather | 2.35 | +0.44 |
| Open-Meteo | 2.91 | -2.04 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
