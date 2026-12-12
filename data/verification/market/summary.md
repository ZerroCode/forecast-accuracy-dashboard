# Live forecast collection

As of 2026-12-12T06:54:49Z — complete analysis.

Expected captures: 3825. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missing | 225 |
| Collection | request_failed | 3 |
| Collection | saved | 3597 |
| Timing | daily_before_schedule | 240 |
| Timing | daily_late | 957 |
| Timing | market_late | 2400 |
| Outcome | awaiting_outcome | 70 |
| Outcome | measurement_pending | 250 |
| Outcome | ready | 4138 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 32 shared station-days and 4 distinct target dates.

Waiting for 5 common target dates.

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 32 shared station-days and 4 distinct target dates.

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

Verified against Kalshi settlement from The Weather Company over 201 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.82 | -0.91 |
| Pirate Weather | 2.27 | -1.67 |
| OpenWeather | 2.33 | -0.69 |
| Visual Crossing | 2.39 | -2.16 |
| Open-Meteo | 2.93 | -2.48 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 201 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.60 | +0.39 |
| Pirate Weather | 1.63 | +0.49 |
| Visual Crossing | 1.92 | +0.67 |
| OpenWeather | 2.34 | +0.22 |
| Open-Meteo | 2.91 | -2.21 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
