# Live forecast collection

As of 2026-12-31T18:39:31Z — complete analysis.

Expected captures: 3835. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 290 |
| Collection | request_failed | 1 |
| Collection | saved | 3494 |
| Timing | daily_before_schedule | 360 |
| Timing | daily_late | 784 |
| Timing | market_late | 2350 |
| Outcome | awaiting_outcome | 10 |
| Outcome | measurement_pending | 240 |
| Outcome | ready | 4388 |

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

Verified against Kalshi settlement from The Weather Company over 147 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.72 | +0.52 |
| Pirate Weather | 1.87 | +0.81 |
| Visual Crossing | 2.10 | +1.16 |
| OpenWeather | 2.46 | +0.60 |
| Open-Meteo | 2.81 | -1.90 |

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

Verified against Kalshi settlement from The Weather Company over 218 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.67 | +0.45 |
| Pirate Weather | 1.74 | +0.68 |
| Visual Crossing | 2.12 | +1.05 |
| OpenWeather | 2.53 | +0.65 |
| Open-Meteo | 2.79 | -1.84 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
