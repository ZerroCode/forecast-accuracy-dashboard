# Live forecast collection

As of 2027-01-02T13:31:48Z — complete analysis.

Expected captures: 3755. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 290 |
| Collection | provider_unavailable | 7 |
| Collection | request_failed | 1 |
| Collection | saved | 3407 |
| Timing | daily_before_schedule | 320 |
| Timing | daily_late | 817 |
| Timing | market_late | 2270 |
| Outcome | awaiting_outcome | 54 |
| Outcome | measurement_pending | 160 |
| Outcome | ready | 4330 |

## Market openings

- High: 0 of 232 discovered station-days qualified.
- Low: 0 of 232 discovered station-days qualified.

Dates with a verified high and low at the same station: 0 (milestone: 5).

## Provider accuracy across stations

Lower mean absolute error is better. Positive bias means the forecast was too warm.

### Early daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 64 shared station-days and 8 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.78 | -0.81 |
| Open-Meteo | 1.95 | -0.84 |
| Visual Crossing | 2.07 | -1.67 |
| OpenWeather | 2.10 | +0.24 |
| Pirate Weather | 2.10 | -1.55 |

### Early daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 64 shared station-days and 8 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| Pirate Weather | 1.36 | +0.31 |
| NWS | 1.53 | +0.41 |
| Visual Crossing | 2.12 | +1.00 |
| OpenWeather | 2.40 | +0.52 |
| Open-Meteo | 2.92 | -1.82 |

### Late daily forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 149 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.90 | -0.83 |
| Pirate Weather | 2.07 | -1.27 |
| Visual Crossing | 2.20 | -1.78 |
| OpenWeather | 2.22 | -0.42 |
| Open-Meteo | 2.62 | -1.97 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 149 shared station-days and 19 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.69 | +0.55 |
| Pirate Weather | 1.86 | +0.86 |
| Visual Crossing | 2.05 | +1.16 |
| OpenWeather | 2.52 | +0.58 |
| Open-Meteo | 2.82 | -1.88 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 216 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.86 | -0.73 |
| Pirate Weather | 1.96 | -1.22 |
| Visual Crossing | 2.13 | -1.72 |
| OpenWeather | 2.15 | -0.26 |
| Open-Meteo | 2.58 | -1.83 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 216 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.62 | +0.53 |
| Pirate Weather | 1.73 | +0.75 |
| Visual Crossing | 2.05 | +1.09 |
| OpenWeather | 2.60 | +0.64 |
| Open-Meteo | 2.73 | -1.72 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
