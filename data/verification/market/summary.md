# Live forecast collection

As of 2026-12-12T20:40:10Z — complete analysis.

Expected captures: 3930. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missing | 250 |
| Collection | request_failed | 3 |
| Collection | saved | 3677 |
| Timing | daily_before_schedule | 240 |
| Timing | daily_late | 957 |
| Timing | market_late | 2480 |
| Outcome | measurement_pending | 270 |
| Outcome | ready | 4268 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 37 shared station-days and 5 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 2.11 | -0.81 |
| Pirate Weather | 2.45 | -1.94 |
| Open-Meteo | 2.57 | -1.85 |
| Visual Crossing | 2.58 | -2.02 |
| OpenWeather | 2.66 | -0.38 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 37 shared station-days and 5 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.57 | +0.46 |
| NWS | 1.78 | +0.43 |
| Visual Crossing | 1.94 | +0.93 |
| OpenWeather | 2.25 | +0.84 |
| Open-Meteo | 2.68 | -1.88 |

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
| NWS | 1.80 | -0.90 |
| Pirate Weather | 2.24 | -1.66 |
| OpenWeather | 2.33 | -0.65 |
| Visual Crossing | 2.36 | -2.14 |
| Open-Meteo | 2.91 | -2.44 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 209 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.58 | +0.40 |
| Pirate Weather | 1.61 | +0.50 |
| Visual Crossing | 1.93 | +0.68 |
| OpenWeather | 2.36 | +0.24 |
| Open-Meteo | 2.95 | -2.23 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
