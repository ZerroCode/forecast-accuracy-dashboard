# Live forecast collection

As of 2027-01-01T19:59:46Z — complete analysis.

Expected captures: 3835. Ranking: available.

| Measure | Status | Count |
| --- | --- | ---: |
| Collection | missed_before_measurement_start | 50 |
| Collection | missing | 250 |
| Collection | provider_unavailable | 7 |
| Collection | request_failed | 2 |
| Collection | saved | 3526 |
| Timing | daily_before_schedule | 320 |
| Timing | daily_late | 856 |
| Timing | market_late | 2350 |
| Outcome | measurement_pending | 304 |
| Outcome | ready | 4398 |

## Market openings

- High: 0 of 240 discovered station-days qualified.
- Low: 0 of 240 discovered station-days qualified.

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

Verified against Kalshi settlement from The Weather Company over 156 shared station-days and 20 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.88 | -0.79 |
| Pirate Weather | 2.09 | -1.30 |
| Visual Crossing | 2.19 | -1.78 |
| OpenWeather | 2.21 | -0.40 |
| Open-Meteo | 2.64 | -2.01 |

### Late daily forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 156 shared station-days and 20 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.71 | +0.50 |
| Pirate Weather | 1.85 | +0.82 |
| Visual Crossing | 2.06 | +1.12 |
| OpenWeather | 2.51 | +0.60 |
| Open-Meteo | 2.84 | -1.93 |

### Late market forecasts · high temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.86 | -0.71 |
| Pirate Weather | 1.99 | -1.23 |
| Visual Crossing | 2.13 | -1.72 |
| OpenWeather | 2.16 | -0.24 |
| Open-Meteo | 2.60 | -1.85 |

### Late market forecasts · low temperatures

Verified against Kalshi settlement from The Weather Company over 219 shared station-days and 28 distinct target dates.

| Provider | Mean absolute error (°F) | Signed bias (°F) |
| --- | ---: | ---: |
| NWS | 1.65 | +0.49 |
| Pirate Weather | 1.73 | +0.72 |
| Visual Crossing | 2.09 | +1.07 |
| OpenWeather | 2.58 | +0.66 |
| Open-Meteo | 2.78 | -1.80 |

Comparisons require identical station-days, outcome sources, capture cohort and arrivals within 10 minutes.
Scores remain unpublished until 5 common target dates are available.
Individual predictions, outcomes and errors are not included in these reports.
