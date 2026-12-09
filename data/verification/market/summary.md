# Live forecast collection

As of 2026-12-09T12:40:40Z — complete analysis.

Expected captures: 3800. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 20 |
| Collection | missing | 121 |
| Collection | request_failed | 3 |
| Collection | saved | 3656 |
| Timing | daily_before_schedule | 120 |
| Timing | daily_late | 1108 |
| Timing | market_late | 2428 |
| Outcome | awaiting_outcome | 160 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 3926 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 16 shared station-days and 2 distinct target dates.

Waiting for 5 common target dates.

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 16 shared station-days and 2 distinct target dates.

Waiting for 5 common target dates.

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 141 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.79 | -0.81 |
| Visual Crossing | 2.20 | -2.01 |
| Pirate Weather | 2.22 | -1.59 |
| OpenWeather | 2.36 | -0.48 |
| Open-Meteo | 2.51 | -1.92 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 141 shared station-days and 18 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.61 | +0.45 |
| Pirate Weather | 1.68 | +0.54 |
| Visual Crossing | 1.88 | +0.67 |
| OpenWeather | 2.29 | +0.08 |
| Open-Meteo | 3.05 | -2.39 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 193 shared station-days and 25 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.81 | -0.90 |
| Pirate Weather | 2.25 | -1.68 |
| OpenWeather | 2.37 | -0.71 |
| Visual Crossing | 2.38 | -2.21 |
| Open-Meteo | 2.92 | -2.53 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 193 shared station-days and 25 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.67 | +0.49 |
| NWS | 1.67 | +0.37 |
| Visual Crossing | 1.91 | +0.62 |
| OpenWeather | 2.42 | +0.09 |
| Open-Meteo | 2.88 | -2.24 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
