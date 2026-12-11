# Live forecast collection

As of 2026-12-11T10:09:05Z — complete analysis.

Expected captures: 3832. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missing | 201 |
| Collection | request_failed | 3 |
| Collection | saved | 3628 |
| Timing | daily_before_schedule | 200 |
| Timing | daily_late | 1012 |
| Timing | market_late | 2416 |
| Outcome | awaiting_outcome | 160 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4074 |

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
| NWS | 1.79 | -0.87 |
| Pirate Weather | 2.24 | -1.66 |
| OpenWeather | 2.30 | -0.70 |
| Visual Crossing | 2.36 | -2.17 |
| Open-Meteo | 2.94 | -2.51 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 201 shared station-days and 26 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.63 | +0.42 |
| Pirate Weather | 1.64 | +0.52 |
| Visual Crossing | 1.95 | +0.68 |
| OpenWeather | 2.35 | +0.19 |
| Open-Meteo | 2.87 | -2.15 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
