# Live forecast collection

As of 2026-12-31T20:48:59Z — complete analysis.

Expected captures: 3835. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 250 |
| Collection | provider_unavailable | 7 |
| Collection | request_failed | 2 |
| Collection | saved | 3526 |
| Timing | daily_before_schedule | 360 |
| Timing | daily_late | 816 |
| Timing | market_late | 2350 |
| Outcome | measurement_pending | 304 |
| Outcome | ready | 4398 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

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

Verified against Kalshi settlement from The Weather Company over 148 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.84 | -0.72 |
| Pirate Weather | 2.08 | -1.26 |
| OpenWeather | 2.14 | -0.24 |
| Visual Crossing | 2.15 | -1.71 |
| Open-Meteo | 2.54 | -1.87 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 148 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.72 | +0.53 |
| Pirate Weather | 1.86 | +0.82 |
| Visual Crossing | 2.09 | +1.15 |
| OpenWeather | 2.49 | +0.64 |
| Open-Meteo | 2.82 | -1.91 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.87 | -0.71 |
| Pirate Weather | 2.00 | -1.19 |
| OpenWeather | 2.15 | -0.11 |
| Visual Crossing | 2.15 | -1.71 |
| Open-Meteo | 2.59 | -1.84 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.68 | +0.46 |
| Pirate Weather | 1.74 | +0.68 |
| Visual Crossing | 2.11 | +1.04 |
| OpenWeather | 2.55 | +0.68 |
| Open-Meteo | 2.79 | -1.84 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
