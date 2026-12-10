# Live forecast collection

As of 2026-12-10T04:51:20Z — complete analysis.

Expected captures: 3824. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missing | 161 |
| Collection | request_failed | 3 |
| Collection | saved | 3660 |
| Timing | daily_before_schedule | 160 |
| Timing | daily_late | 1068 |
| Timing | market_late | 2432 |
| Outcome | measurement_pending | 320 |
| Outcome | ready | 4010 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 24 shared station-days and 3 distinct target dates.

Waiting for 5 common target dates.

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 24 shared station-days and 3 distinct target dates.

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

Verified against Kalshi settlement from The Weather Company over 201 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.82 | -0.89 |
| Pirate Weather | 2.23 | -1.67 |
| OpenWeather | 2.33 | -0.68 |
| Visual Crossing | 2.37 | -2.19 |
| Open-Meteo | 2.95 | -2.53 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 201 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.65 | +0.51 |
| NWS | 1.65 | +0.38 |
| Visual Crossing | 1.93 | +0.65 |
| OpenWeather | 2.42 | +0.13 |
| Open-Meteo | 2.86 | -2.17 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
