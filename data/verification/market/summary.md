# Live forecast collection

As of 2026-12-16T22:03:10Z — complete analysis.

Expected captures: 3907. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 330 |
| Collection | request_failed | 3 |
| Collection | saved | 3524 |
| Timing | daily_before_schedule | 400 |
| Timing | daily_late | 758 |
| Timing | market_late | 2366 |
| Outcome | measurement_pending | 320 |
| Outcome | ready | 4362 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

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

Verified against Kalshi settlement from The Weather Company over 141 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.79 | -0.77 |
| Pirate Weather | 2.21 | -1.54 |
| Visual Crossing | 2.21 | -1.99 |
| OpenWeather | 2.30 | -0.33 |
| Open-Meteo | 2.54 | -1.95 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 141 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.56 | +0.52 |
| Pirate Weather | 1.64 | +0.64 |
| Visual Crossing | 1.87 | +0.78 |
| OpenWeather | 2.25 | +0.16 |
| Open-Meteo | 3.02 | -2.21 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 212 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.78 |
| Pirate Weather | 2.12 | -1.46 |
| Visual Crossing | 2.25 | -1.97 |
| OpenWeather | 2.28 | -0.33 |
| Open-Meteo | 2.74 | -2.16 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 212 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.56 | +0.44 |
| Pirate Weather | 1.58 | +0.51 |
| Visual Crossing | 1.95 | +0.77 |
| OpenWeather | 2.35 | +0.40 |
| Open-Meteo | 2.93 | -2.06 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
