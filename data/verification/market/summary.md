# Live forecast collection

As of 2026-12-10T19:35:32Z — complete analysis.

Expected captures: 3944. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missing | 201 |
| Collection | request_failed | 3 |
| Collection | saved | 3740 |
| Timing | daily_before_schedule | 160 |
| Timing | daily_late | 1068 |
| Timing | market_late | 2512 |
| Outcome | measurement_pending | 240 |
| Outcome | ready | 4170 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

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

Verified against Kalshi settlement from The Weather Company over 149 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.79 | -0.83 |
| Visual Crossing | 2.22 | -2.01 |
| Pirate Weather | 2.23 | -1.59 |
| OpenWeather | 2.32 | -0.45 |
| Open-Meteo | 2.50 | -1.92 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 149 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.59 | +0.48 |
| Pirate Weather | 1.66 | +0.58 |
| Visual Crossing | 1.92 | +0.76 |
| OpenWeather | 2.25 | +0.13 |
| Open-Meteo | 3.03 | -2.24 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 209 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.82 | -0.90 |
| Pirate Weather | 2.24 | -1.67 |
| OpenWeather | 2.30 | -0.65 |
| Visual Crossing | 2.38 | -2.19 |
| Open-Meteo | 2.92 | -2.51 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 209 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.63 | +0.54 |
| NWS | 1.64 | +0.40 |
| Visual Crossing | 1.94 | +0.70 |
| OpenWeather | 2.38 | +0.17 |
| Open-Meteo | 2.82 | -2.10 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
