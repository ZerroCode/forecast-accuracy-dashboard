# Live forecast collection

As of 2026-12-08T13:07:27Z — complete analysis.

Expected captures: 3816. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 52 |
| Collection | missing | 121 |
| Collection | request_failed | 3 |
| Collection | saved | 3640 |
| Timing | daily_before_schedule | 120 |
| Timing | daily_late | 1108 |
| Timing | market_late | 2412 |
| Outcome | awaiting_outcome | 160 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 3830 |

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

Verified against Kalshi settlement from The Weather Company over 133 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.77 | -0.75 |
| Visual Crossing | 2.19 | -1.98 |
| Pirate Weather | 2.21 | -1.54 |
| OpenWeather | 2.38 | -0.45 |
| Open-Meteo | 2.50 | -1.90 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 133 shared station-days and 17 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.65 | +0.49 |
| Pirate Weather | 1.70 | +0.55 |
| Visual Crossing | 1.91 | +0.67 |
| OpenWeather | 2.35 | +0.08 |
| Open-Meteo | 3.02 | -2.33 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 185 shared station-days and 24 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.81 | -0.87 |
| Pirate Weather | 2.25 | -1.65 |
| Visual Crossing | 2.37 | -2.20 |
| OpenWeather | 2.39 | -0.70 |
| Open-Meteo | 2.92 | -2.53 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 185 shared station-days and 24 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.68 | +0.50 |
| NWS | 1.70 | +0.39 |
| Visual Crossing | 1.93 | +0.61 |
| OpenWeather | 2.43 | +0.07 |
| Open-Meteo | 2.87 | -2.22 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
