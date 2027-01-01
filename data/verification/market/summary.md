# Live forecast collection

As of 2027-01-01T08:08:26Z — complete analysis.

Expected captures: 3715. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 250 |
| Collection | provider_unavailable | 7 |
| Collection | request_failed | 2 |
| Collection | saved | 3406 |
| Timing | daily_before_schedule | 320 |
| Timing | daily_late | 816 |
| Timing | market_late | 2270 |
| Outcome | awaiting_outcome | 160 |
| Outcome | measurement_pending | 144 |
| Outcome | ready | 4238 |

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

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.84 | -0.70 |
| Pirate Weather | 1.98 | -1.19 |
| OpenWeather | 2.11 | -0.12 |
| Visual Crossing | 2.11 | -1.68 |
| Open-Meteo | 2.52 | -1.74 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 211 shared station-days and 27 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.64 | +0.49 |
| Pirate Weather | 1.73 | +0.71 |
| Visual Crossing | 2.10 | +1.08 |
| OpenWeather | 2.57 | +0.68 |
| Open-Meteo | 2.78 | -1.79 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
