# Frontend Context — Forecast Accuracy Dashboard

An audit of the current Streamlit app aimed at a designer preparing a Figma redesign. The dashboard reads published verification reports (public aggregates) and a local historical training dataset, then renders two pages: a provider-accuracy report and a forecast-model lab.

Entrypoint: `streamlit_app.py` (multi-page via `st.navigation`). CSS is injected from `.streamlit/dashboard.css`. Theme comes from `.streamlit/config.toml`.

---

## 1. Pages & Navigation

### Top-level app shell — `streamlit_app.py`

- `st.set_page_config(page_title="Forecast Accuracy", page_icon=":material/air:", layout="wide")` at `streamlit_app.py:6`.
- CSS loaded via `st.html(... .streamlit/dashboard.css)` at `streamlit_app.py:7`.
- Navigation uses `st.navigation(pages, position="hidden")` at `streamlit_app.py:13` — the built-in sidebar nav is suppressed and a custom masthead is drawn manually.
- Custom masthead (`streamlit_app.py:15-22`): a horizontal flex row with:
  - A wordmark container with text `:material/air: **Forecast Accuracy**` (Material icon + bold label).
  - A `st.page_link` per page. The "current" page gets a different container key (`nav_current`) which CSS styles with a filled background.
- Footer (`streamlit_app.py:25-30`): a divider plus three horizontal markdown links to the GitHub docs:
  - "Scoring guide" → `docs/reports-and-scoring.md`
  - "Model methodology" → `docs/model-evaluation.md`
  - "Data sources and attribution" → `data/README.md`

### Pages, in display order

| Order | Title | URL path | Default | File |
|-------|-------|----------|---------|------|
| 1 | Provider accuracy | (root) | yes | `app_pages/provider_accuracy.py` |
| 2 | Forecast model | `/forecast_model` | no | `app_pages/model_dashboard.py` |

---

### Page 1 — Provider accuracy (`app_pages/provider_accuracy.py`)

**Purpose.** Shows aggregate accuracy of eight weather providers against NOAA observations and Kalshi settlements, plus collection-pipeline health. No individual forecasts are shown — only cohort-level metrics.

**Tabs** (`app_pages/provider_accuracy.py:229`):
1. Provider ranking
2. By station
3. Collection health

**Interactive controls (in top-to-bottom order):**

Hero / report selector (`provider_accuracy.py:202-213`):

| Control | Type | Label | Options |
|---------|------|-------|---------|
| Popover trigger | `st.popover` | "Reports" (icon `:material/tune:`) | — |
| Workflow radio | `st.radio` | "Published by" | Keys of `REPORTS = {"daily": "Daily weather workflow", "market": "Market openings workflow"}` (`provider_accuracy.py:25`). The newest is pre-selected and tagged "(newest)". |
| Reload button | `st.button` | "Reload files" (icon `:material/refresh:`) | Clears cache and reruns. |

Tab 1 — Provider ranking filter row (`provider_accuracy.py:238-249`):

| Control | Type | Label | Options |
|---------|------|-------|---------|
| Capture window | `st.selectbox` | "Capture window" | Cohort keys sorted by `CAPTURE_WINDOWS` order: `daily_before_schedule`, `daily_scheduled`, `daily_late`, `market_near_open`, `market_late` (from `src/weather_pipeline/live_report.py:315`). Labels: "Early daily forecasts", "On-time daily forecasts", "Late daily forecasts", "Near-opening market forecasts", "Late market forecasts". |
| Temperature | `st.radio` (horizontal) | "Temperature" | `high`, `low` — see `temperature_control` at `app_pages/presentation.py:22`. |
| Station | `st.selectbox` | "Station" | `All stations` + the eight stations from `config/stations.csv` (New York, Los Angeles, Chicago, Miami, Dallas, Seattle, Boston, San Francisco). Format: `"{city} ({nws_station_id})"`. |
| Outcome source | `st.selectbox` (conditional) | "Outcome source" | Appears only if more than one outcome source exists for the current filter; values like `noaa_ncei_daily_summaries` and `kalshi_settlement:*` (`provider_accuracy.py:79-84`). |

Tab 2 — By station filter row (`provider_accuracy.py:317-323`):

| Control | Type | Label | Options |
|---------|------|-------|---------|
| Capture window | `st.selectbox` | "Capture window" | Sorted cohorts present in scored rows. |
| Temperature | `st.radio` | "Temperature" | `high`, `low`. |
| Outcome source | `st.selectbox` (conditional) | "Outcome source" | Same conditional logic as Tab 1. |

Tab 3 — Collection health: no additional controls; an `st.expander("Station scorecard")` on Tab 2 and `st.expander("Archive problems (N)")` on Tab 3 open auxiliary tables.

---

### Page 2 — Forecast model (`app_pages/model_dashboard.py`)

**Purpose.** Lets a visitor select a model family, cutoff and uncertainty treatment, then inspect one station-day's prediction and the model's test-set evaluation.

**Tabs** (`model_dashboard.py:248`): "Station forecast", "Model evaluation".

**Interactive controls:**

Top filter row (`model_dashboard.py:221-230`) — visible on both tabs:

| Control | Type | Label | Options |
|---------|------|-------|---------|
| Model | `st.selectbox` | "Model" | `ridge` → "Ridge regression", `boost` → "Gradient boosting" (`MODELS` in `model_dashboard.py:34-49`). |
| Prediction cutoff | `st.selectbox` | "Prediction cutoff" | `open` → "Prior day, 11 AM ET", `midnight` → "Target day, midnight" (from `CUTOFFS` in `src/forecast_model/data.py:22-34`). |
| Uncertainty | `st.selectbox` | "Uncertainty" | `model3` → "Daily (Model 3)", `fixed` → "Fixed by city" (`SIGMAS` in `model_dashboard.py:50`). |
| Temperature | `st.radio` (horizontal) | "Temperature" | `high`, `low`. |

Tab 1 — Station forecast row (`model_dashboard.py:250-259`):

| Control | Type | Label | Options |
|---------|------|-------|---------|
| Station | `st.selectbox` | "Station" | Stations present in the model's test-set, labeled by `CITY` map (`src/forecast_model/data.py:42`): New York, Los Angeles, Chicago, Miami, Dallas, Seattle, Boston, San Francisco. |
| Test date | `st.date_input` | "Test date" | Bounded by the first and last test-period date for the selected station; default is the last date. Format `YYYY-MM-DD`. |

Expanders on Tab 1: `st.expander("How the prediction is built")` (`model_dashboard.py:313`).

Tab 2 — Model evaluation: no filters beyond the top row. Includes `st.expander("How the model was chosen")` at `model_dashboard.py:361`.

---

## 2. Every Component On Every Page

### Shared layout primitives

- Hero banners `report_hero` and `model_hero` — `st.container` keys styled by CSS to show a dark overlay on `static/weather-front.jpg` with a short caption-eyebrow, large title, and description. Content comes from `report_header(container, context=..., title=..., description=...)` in `app_pages/presentation.py:15-19`.
- All metric strips use `st.columns` inside keyed `st.container`s (`rank_metrics`, `eval_metrics`, `health_metrics`, `prediction_metrics`). CSS gives the first metric in a strip a dark teal "hero" treatment (`.streamlit/dashboard.css:128-134`).
- Chart panels wrap each `st.altair_chart` in a keyed container (`error_panel`, `bias_panel`, `station_error`, `station_bias`, `brackets_panel`, `input_panel`, `method_panel`, `city_panel`, `prediction_panel`, `health_chart`) that CSS turns into a white card with a 0.9rem radius and 1px border.
- Charts render via `show_chart(...)` which applies font `"DM Sans"`, transparent background, grey gridlines and ink-colored labels (`app_pages/presentation.py:26-33`).

---

### Page 1 — Provider accuracy: components

#### Hero / publication header

- **Hero (`report_hero` container).** Eyebrow caption `"{lookback_days}-day verification report"`, title "Provider accuracy", description "Track high and low forecast errors across eight U.S. stations." (`provider_accuracy.py:217-219`).
- **Publication row (`publication` container).** Left side: caption "Generated {timestamp} UTC" — rendered by `utc_label(accuracy['generated_at_utc'])` (`provider_accuracy.py:215`). Right side: a popover "Reports" with the radio selector and a "Reload files" button (see §1).
- **Status warnings** (`provider_accuracy.py:220-226`):
  - `st.warning("Excluded providers: ...")` listing names from `accuracy["excluded_providers"]`.
  - `st.warning("{N} archive problems. See the Collection health tab.")` from `accuracy["archive_problems"]`.
  - `st.error("An unreadable public archive blocks fair comparison in this report.")` when `ranking_status == "blocked_by_unreadable_archive"`.

#### Tab: Provider ranking

- **Empty-state banner** — `st.info("Waiting for comparable forecasts with verified outcomes.")` when there are zero scored groups (`provider_accuracy.py:234`).
- **Filter bar** (`rank_filters` container) — three columns of controls described in §1.
- **Not-scored banner** — `st.info` message that explains why a combination is not yet scored, using `distinct_dates`, `candidate_cases`, `missing_provider_cases`, `capture_time_mismatch_cases` and the configured `minimum_distinct_dates` (`provider_accuracy.py:264-269`).
- **Metric strip** (`rank_metrics` container, 4 cols at `provider_accuracy.py:272-279`):
  - "Most accurate" → `best["Provider"]`
  - "Lowest MAE" → `best["MAE (°F)"]` formatted as `"X.XX °F"`
  - "Shared station-days" → `group["common_cases"]`
  - "Distinct target dates" → `group["distinct_dates"]`
- **MAE chart panel** (`error_panel`) — horizontal bar chart from `mae_chart(view, colors)` (`provider_accuracy.py:114-128`). Fields: `Provider`, `MAE (°F)`, `Bias (°F)`, `Within 2°F`, `Cases`. Lowest-MAE bar is colored teal; others are pale teal. Subheader "Mean absolute error", caption "Lower values indicate a closer forecast."
- **Bias chart panel** (`bias_panel`) — signed horizontal bars with a dashed zero-rule from `bias_chart(view, colors)` (`provider_accuracy.py:131-150`). Fields: `Provider`, `Bias (°F)`, `Cases`. Positive bars orange/warm, negative blue/cool. Caption "Negative is too cool. Positive is too warm."
- **Provider scorecard table** (`provider_accuracy.py:292-302`) — `st.dataframe` with columns:
  - `Provider` (text)
  - `MAE (°F)` as NumberColumn `%.2f`
  - `Bias (°F)` as NumberColumn `%+.2f`
  - `Within 1°F` as `ProgressColumn` (percent, 0-1)
  - `Within 2°F` as `ProgressColumn` (percent, 0-1)
  - `Cases` (int)
- **Explanatory caption** — details about cases, outcome source, capture-time tolerance (`provider_accuracy.py:303-307`).
- **Freshness caption** (`provider_accuracy.py:309`) — "Latest capture {utc_label} · Report generated {utc_label}".

#### Tab: By station

- **Empty-state banner** — `st.info("No station has enough shared target dates to score yet.")` (`provider_accuracy.py:315`).
- **Filter bar** (`station_filters` container) — two columns (see §1). Conditional source selector.
- **Empty-sub-state banner** — `st.info("No scored stations in this combination yet.")` (`provider_accuracy.py:325`).
- **MAE heatmap** (`station_error` panel, `heatmap(..., diverging=False)` at `provider_accuracy.py:153-179`). Y = station names; X = provider names at top. Sequential light-to-dark teal gradient. Cells labeled with `MAE (°F)`. Subheader "Mean absolute error (°F)".
- **Bias heatmap** (`station_bias` panel, diverging cool-mid-warm scale). Subheader "Signed bias (°F)".
- **Caption** — notes each station is scored on its own shared station-days and that under-sampled stations are omitted (`provider_accuracy.py:334-336`).
- **Expander "Station scorecard"** — `st.dataframe` of `station`, `Provider`, `MAE (°F)`, `Bias (°F)`, `Within 2°F`, `Cases`, formatted as NumberColumns (`provider_accuracy.py:337-345`).

#### Tab: Collection health

- **Empty-state** — `st.info("No expected captures in this lookback window.")` (`provider_accuracy.py:351`).
- **Metric strip** (`health_metrics` container, 4 cols at `provider_accuracy.py:358-363`):
  - "Expected captures" → `len(snaps)` formatted with thousands separator.
  - "Saved" → percent of captures saved, with `help` text showing the raw ratio.
  - "Outcomes ready" → count of `outcomes == "ready"`.
  - "Awaiting measurement" → count of `measurement_pending` + `awaiting_outcome`.
- **Stacked status bar** (`health_chart` panel, `provider_accuracy.py:365-383`). Altair stacked horizontal bar normalized to percent. Fields: `Provider`, `Status`, `Captures`. Status colors: Saved teal, Missed-before-measurement amber, Missing orange, Request-failed red. Legend below.
- **Side-by-side tallies** (`provider_accuracy.py:385-390`) — two small `st.dataframe`s:
  - "Collection kind" × `Captures`
  - "Capture window" × `Captures` (using the window name map)
- **Workflow runs section** (`provider_accuracy.py:392-420`):
  - Metric strip: "Runs in window", "Failed runs".
  - Altair scatter: X `Started` (timestamp), Y `Collector (s)`, color = Workflow ("Daily weather" / "Market openings"), shape = `status`. Fields: `Workflow`, `Started`, `status`, `Collector (s)`, `trigger`, `workflow_url`.
  - If failures exist: `st.dataframe` of failed runs with `Workflow`, `Started`, `Failures`, and a `workflow_url` rendered as a `LinkColumn` whose link text is "Open".
- **Market-opening coverage block** (`provider_accuracy.py:422-433`) — appears only if `accuracy["near_open_coverage"]` is present. Three metric cards: "High: qualified station-days", "Low: qualified station-days", "Paired high+low dates" (each shown as `N / M`).
- **Archive problems expander** — `st.expander("Archive problems (N)")` containing a dataframe of the raw problem rows (`provider_accuracy.py:435-438`).
- **Footer caption** — a one-sentence summary of comparison rules (`provider_accuracy.py:441-443`).

#### Report-unavailable states

- `st.warning(f"{label} report unavailable.")` if any of the two workflow JSON pairs cannot be read.
- `st.error("No readable published report is available."); st.stop()` if neither can be loaded (`provider_accuracy.py:196-198`).

---

### Page 2 — Forecast model: components

#### Hero + top filters

- **Hero (`model_hero` container).** Eyebrow "Historical forecast model", title = model's display name (e.g. "Ridge regression"), description "Compare a station's prediction with its observed temperature." (`model_dashboard.py:232-233`).
- **Top filter bar** (`model_filters` container) — four columns described in §1.
- **Dataset-missing error** — `st.error("data/history/dataset.csv is missing. ...")` then `st.stop()` (`model_dashboard.py:236-238`).
- **Training spinner** — `st.spinner("Training {name} and Model 3 (first load only)…")` wraps the cached training call (`model_dashboard.py:241`).

#### Tab: Station forecast

- **Case filter bar** (`case_filters` container) — two columns: Station and Test date.
- **Prediction panel** (`prediction_panel` container, `model_dashboard.py:261-285`):
  - Subheader "Prediction".
  - Caption `"{City} · {DD Month YYYY} · Daily {high|low}"`.
  - No-row banner: `st.info("No verified observation for this station and date, so it isn't in the test set. Pick another date.")`.
  - When row exists:
    - Three-metric strip (`prediction_metrics` container):
      - `Predicted {metric}` → `mu` in °F, with `delta` showing `mu − observed`.
      - `Observed` → observed °F.
      - `Uncertainty σ` → sigma in °F, with help "One standard deviation of forecast uncertainty."
    - Right column: `"**80% prediction interval**"` markdown, then an Altair band chart from `interval_chart(lower, upper, mu, observed)` showing the interval band plus two markers (teal circle = prediction, orange diamond = observation) with a legend at top. Fields: `Temperature`, `Series ∈ {Prediction, Observation}`.
    - Caption `"{lower:.1f} to {upper:.1f} °F · Observation {inside|outside} the interval."`
- **Bracket probabilities panel** (`brackets_panel`, `model_dashboard.py:289-296`):
  - Subheader "Bracket probabilities".
  - Chart from `bracket_chart(df)` — horizontal bars of per-bracket probabilities, top bracket highlighted teal. Fields: `Bracket` (string like "≤ 61°", "62–63°", "✓ marker"), `Probability` (percent), `Settled` (bool), `top` (bool).
  - Source of brackets: `bracket_table(station, day, metric, mu, sigma, nu, observed)` at `model_dashboard.py:129-151`. Uses settled Kalshi events from `src/forecast_model/markets.py:load_settled_markets` when available, otherwise generates illustrative 2 °F brackets around `mu`.
  - Caption flags whether brackets are real settled Kalshi or illustrative, and includes distribution + sigma floor info.
- **Source forecasts table** (`input_panel` container, `model_dashboard.py:300-310`) — `st.dataframe` of the cutoff's source forecasts with columns:
  - `Source` — human label from `label(source)` in `src/forecast_model/data.py:51`.
  - `Forecast (°F)` from dataset column `{source}_{metric}_f` — NumberColumn `%.0f`.
  - `30-day bias (°F)` from `{source}_bias_30d` — NumberColumn `%+.1f`.
  - `Bias-corrected (°F)` from `{source}_debiased` — NumberColumn `%.1f`.
  - Caption: `"Average {ens_mean:.1f} °F · spread {ens_spread:.1f} °F · observed 2 days earlier {persistence:.0f} °F"`.
- **"How the prediction is built" expander** — ordered list of 8 steps describing feature engineering, the picked pipeline name, and the sigma mode (`model_dashboard.py:313-325`).

#### Tab: Model evaluation

- **Caption** — "Test period from {TEST_START}: every method scored on the same {N:,} station-days. Cutoff: {description}." (`model_dashboard.py:329-330`).
- **Metric strip** (`eval_metrics` container, 4 cols at `model_dashboard.py:332-337`):
  - "Test MAE" → `mae` °F
  - "Within 1 °F" → `within_1f` percent
  - "Bias" → `bias` °F
  - "Rank" → `rank of N` methods
- **Method comparison panel** (`method_panel`, `model_dashboard.py:340-342`) — Altair horizontal bar chart from `method_chart(table, info["method"])`. Fields: `method`, `mae`, `bias`, `within_1f`, `n`. The current model's bar is teal; others base-grey.
- **Error-by-city panel** (`city_panel`, `model_dashboard.py:343-346`) — bar chart from `simple_bars(cities, "City", "MAE (°F)", ...)`. Fields: `City`, `MAE (°F)`.
- **Interval coverage table** (`model_dashboard.py:348-357`) — `st.dataframe` from `model["calibration"]`:
  - `σ` — "Daily (Model 3)" / "Fixed by city".
  - `Log score` — NumberColumn `%.3f` with "Lower is better." help.
  - `Mean σ (°F)` — NumberColumn `%.2f`.
  - `In 50% range`, `In 80% range`, `In 90% range` — percent columns.
- **Caption** — one line on what a calibrated forecast means (`model_dashboard.py:358-359`).
- **"How the model was chosen" expander** (`model_dashboard.py:361-386`):
  - Paragraph of `info["description"]` plus a caption naming the scikit-learn version, the chosen candidate name, training+validation sizes, and the split dates.
  - Left sub-column: "Candidates on validation" table from `fit.val_mae` — columns `Candidate`, `Validation MAE (°F)` (NumberColumn `%.3f`), `Chosen`.
  - Right sub-column (ridge only): "Largest weights (°F per standard deviation)" bar chart of the 12 largest `|weight|` features with signed coloring. Weights come from the Ridge pipeline's final estimator and are relabeled via `feature_label(...)` (`model_dashboard.py:97-114`).
  - Right sub-column (boost): plain text explanation of boosting settings.

---

## 3. Data Available For A Homepage (one station, one day)

Target: New York Central Park (`station_id = "nyc_central_park"`, NWS code `KNYC`, NCEI `USW00094728`), for a single day.

The repo has **two distinct data surfaces** that could feed a homepage. The current app uses only (A) and (B) for the published pages.

- (A) **Live public collection** (`data/forecasts/YYYY/MM/*.jsonl`, `data/market_forecasts/YYYY/MM/*.jsonl`, `data/observations/YYYY/MM/*.jsonl`, `data/markets/YYYY/MM/*.jsonl`) — written daily by GitHub Actions. Each unencrypted JSONL row is one forecast or observation (`data/README.md:20-35`).
- (B) **Aggregated reports** (`data/verification/{daily,market}/accuracy.json` and `health.json`) — summary snapshots the Provider-accuracy page reads.
- (C) **Historical training dataset** (`data/history/dataset.csv`, `data/history/kalshi/*.csv`, `data/history/kalshi_prices_open/*.csv`) — used only by the Forecast-model page. Historical, not updated per day in the live pipeline.

### What's available per claim

| Fact | Status | Where it lives | Notes |
|---|---|---|---|
| Each provider's forecast for tomorrow's high at KNYC | LIVE | `data/forecasts/YYYY/MM/YYYY-MM-DD.jsonl` rows with `station_id="nyc_central_park"` and `target_date_local=tomorrow`. Fields `forecast_high_f`, `forecast_low_f`, `provider`, `retrieved_at_utc`, `source_url`, `attribution`. | Four providers are ENCRYPTED on disk (`openweathermap`, `pirate_weather`, `visual_crossing`, `meteosource`) — files end in `.enc` and need the archive key to read (`data/README.md:22-26`). The streamlit app does not decrypt them. Unencrypted plaintext is available for `nws`, `open_meteo`, `tomorrow_io`, `weatherbit` (subject to attribution flags in `data/README.md:70-74`). |
| Each provider's forecast for tomorrow's low at KNYC | LIVE | Same rows as above (`forecast_low_f`). | Same encryption caveat. |
| The model's point prediction for tomorrow's high/low | DOES-NOT-EXIST-YET for live | Historical only (C): `data/history/dataset.csv` has observed highs/lows and source forecasts up to the end of the backfill. The model in `app_pages/model_dashboard.py` trains on this CSV and scores only the baked-in `TEST_START = "2026-01-01"` (`src/forecast_model/data.py:48`). It does not consume today's live forecast rows; there is no pipeline that writes a daily `mu` for tomorrow. |
| The model's 80% prediction interval | DOES-NOT-EXIST-YET for live, HISTORICAL-ONLY for test-period dates | `model_dashboard.py:280-285` computes `lower = mu − std_ppf(0.9, nu) * sigma`, `upper = mu + ...` on the fly for any test-set row. No daily production artifact. |
| The model's bracket probabilities | HISTORICAL-ONLY (test period) | Computed in `bracket_table` at `model_dashboard.py:129-151` using `bracket_prob` from `src/forecast_model/markets.py:26-38`. If a settled Kalshi event exists for that station-date in `data/history/kalshi/KXHIGHNY.csv` or `KXLOWTNYC.csv`, real brackets are used; otherwise fallback is illustrative. |
| Kalshi's bracket contract definitions for tomorrow | LIVE | `data/markets/YYYY/MM/YYYY-MM-DD.jsonl` — one row per market ticker (e.g. `KXHIGHNY-26DEC04-B58.5`) with `floor_strike`, `cap_strike`, `strike_type`, `market_open_time_utc`, `market_close_time_utc`, `rules_primary`, `station_id`, `target_date_local`. | Contracts, not prices. |
| Kalshi's bracket contract **prices** for tomorrow | NOT WIRED INTO THE APP | The live market JSONL above does **not** include `yes_bid`/`yes_ask` fields in the row I inspected for 2026-12-04. Historical prices exist in `data/history/kalshi_prices_open/*.csv` (columns `market_ticker`, `date`, `snapshot_ts`, `yes_bid`, `yes_ask`, `last_price`, `volume`). The `kalshi_prices_open/` directory was recently added (branch `kalshi-prices-and-attribution`, backfill via `src/backfill_prices.py`) and is only wired into `src/forecast_model/markets.py:load_priced_markets`. **Unclear from code** whether an automated live-price capture runs — I did not find a scheduled scraper writing a current snapshot alongside each day's markets file. |
| Yesterday's actual temperature at KNYC | LIVE | `data/observations/YYYY/MM/YYYY-MM-DD.jsonl` rows with `station_id="nyc_central_park"`, fields `actual_high_f`, `actual_low_f`, `complete`, `provider="noaa_ncei_daily_summaries"`. Published with a 2-3 day lag per `OBS_LAG_DAYS = 2` in `src/forecast_model/data.py:38`. | NOAA publication lag means "yesterday" is usually not yet available; typically the most recent complete day is D-2 or D-3. |
| Per-provider error ("too warm by 3°") for yesterday at KNYC | DERIVABLE (not pre-computed) | Available by joining the day's `data/forecasts/*.jsonl` with the matching day's `data/observations/*.jsonl` on `station_id` and `target_date_local`. The Provider-accuracy page shows this at cohort/report level only (`accuracy.json`), not per-day. | Would require new code to surface per-station-day on a homepage. |
| Report-aggregated per-provider MAE/bias at KNYC over last 30 days | LIVE | `data/verification/{daily,market}/accuracy.json` — groups include `station_id="nyc_central_park"`. | `lookback_days` is in the report; currently 30. |
| Latest capture freshness for KNYC | LIVE | `data/verification/{daily,market}/health.json` → `snapshots[].captured_at_utc`. | The current page uses this for the freshness caption. |
| Kalshi settlement for a past KNYC day | LIVE (historical) | `data/history/kalshi/KXHIGHNY.csv` and `KXLOWTNYC.csv` — one row per settled contract with `result ∈ {yes, no}` and `settled_value_f`. | Provides the "winning" bracket, not raw temperatures. |
| Model-vs-market comparison (model probability vs Kalshi mid-price) | HISTORICAL-ONLY | `src/forecast_model/markets.py:load_priced_markets` joins settled contracts to `kalshi_prices_open` snapshots. | No UI exposes this today; evaluated in `src/evaluate_models.py`. |

**Summary for a KNYC homepage:** You can show (today, without new backend work): each live provider's high/low forecast for tomorrow at KNYC (four providers plaintext, four providers only if you decrypt), the Kalshi contract brackets for tomorrow (strike ranges, no prices), the most recent fully-settled NOAA high/low (usually two days back), the 30-day aggregate MAE/bias per provider at this station, collection-freshness timestamps, and — as a historical demo only — a model prediction/interval/bracket probabilities picked from the test period. You **cannot** show a live model prediction for tomorrow, and you probably **cannot** show live Kalshi prices without adding a live price scraper.

---

## 4. Current Styling

### `.streamlit/config.toml`

| Key | Value |
|-----|-------|
| `[server].enableStaticServing` | `true` (lets the CSS reference `app/static/weather-front.jpg`, `app/static/fonts/*.woff2`) |
| `[client].toolbarMode` | `"viewer"` |
| `[theme].base` | `"light"` |
| `[theme].primaryColor` | `#08746e` (teal) |
| `[theme].backgroundColor` | `#f7f8f5` (warm off-white) |
| `[theme].secondaryBackgroundColor` | `#edf1ee` |
| `[theme].textColor` | `#182f34` (deep teal-ink) |
| `[theme].linkColor` | `#006b65` |
| `[theme].borderColor` | `#d3deda` |
| `[theme].dataframeHeaderBackgroundColor` | `#eaf0ee` |
| `[theme].baseRadius` | `0.6rem` |
| `[theme].buttonRadius` | `0.5rem` |
| `[theme].showWidgetBorder` | `true` |
| `[theme].font` | `"DM Sans, sans-serif"` |
| `[theme].headingFont` | `"Bricolage Grotesque, sans-serif"` |
| `[theme].headingFontWeights` | `[700, 650, 650]` (h1, h2, h3) |
| `[theme].chartCategoricalColors` | `["#08746e", "#b76329", "#496f91", "#78865d", "#835e85"]` |
| `[[theme.fontFaces]]` × 2 | DM Sans → `app/static/fonts/dmsans.woff2` (weight `100 900`), Bricolage Grotesque → `app/static/fonts/bricolagegrotesque.woff2` (weight `200 800`) |
| `[browser].gatherUsageStats` | `false` |

Light mode only. There is no `[theme.dark]` or `prefers-color-scheme` override anywhere in the repo.

### `.streamlit/dashboard.css`

The file (236 lines) targets Streamlit's data-testid selectors and the `.st-key-*` classes Streamlit emits when `st.container(key=...)` is used.

What it styles:

- **Page container** (`:3-6`): max-width `89rem`, fluid horizontal padding `clamp(1rem, 4vw, 4rem)`, generous vertical padding; scroll-padding-top `4rem` so anchor jumps clear the sticky masthead.
- **Masthead** (`:8-44`): a 3-column grid of wordmark / nav links; bottom border `1px solid #ccd9d5`. Wordmark text uses `font: 700 1.3rem/1.25 "Bricolage Grotesque"` with letter-spacing `-0.045em`. The Material icon beside it gets a filled chip: background `#11665f`, foreground `#f4fffb`, radius `0.55rem`, padded `0.4rem`. Nav links have radius `0.55rem`, weight `600`. The current-page link gets background `#d9eae4`, color `#074d48`.
- **Hero banners** (`:46-94`): dark card with background color `#0c3038` and the gradient
  `linear-gradient(90deg, rgba(4, 28, 35, 0.93) 0%, rgba(4, 28, 35, 0.78) 35%, rgba(4, 28, 35, 0.04) 78%)` layered over `./app/static/weather-front.jpg` positioned `center 65%` (model hero: `center 38%`). Radius `1rem`, padding `1.6rem clamp(1.3rem, 3vw, 2.8rem)`, min-height `12rem`. Headings inside are white, `font-size: clamp(2.15rem, 4.1vw, 3.7rem)`, line-height `1.04`, letter-spacing `-0.045em`, weight `650`. Captions above the title are mint `#c1f0df`, uppercase, letter-spacing `0.11em`, prefixed by a 1.6rem green bar `#8edec1`.
- **Publication row** (`:97-103`): 2-column grid (title / popover trigger), vertically centered.
- **Headings** (`:105-106`): `h2` letter-spacing `-0.04em`; `h3` letter-spacing `-0.03em`, size `1.28rem`.
- **Metric cards** (`:107-134`): numeric values use `"Bricolage Grotesque"`, weight `650`, `font-variant-numeric: tabular-nums`, letter-spacing `-0.045em`, fluid size `clamp(1.55rem, 2.3vw, 2.25rem)`. Cards in the three metric strips (`rank_metrics`, `eval_metrics`, `health_metrics`) have white background, 1px border `#d3deda`, radius `0.8rem`, padding `1rem 1.05rem`, min-height `6rem`. The first card in `rank_metrics`/`eval_metrics` is the dark hero variant — background `#10494a`, text `#f3fffa`.
- **Chart panels** (`:136-144`): the ten keyed panels get a white background, border `#d3deda`, radius `0.9rem`, fluid padding `clamp(0.85rem, 1.7vw, 1.4rem)`, `gap: 0.55rem`.
- **Filter bars** (`:146-150`): `rank_filters`, `model_filters`, `station_filters`, `case_filters` get background `#eef2ee`, radius `0.75rem`, padding `0.85rem 1rem`.
- **Segmented toggle style** on the temperature radios (`:152-171`): nowrap labels with radius `0.4rem`, 1px border transparent until selected, then background `#d8e9e3` with border `#83ada4`.
- **Tabs** (`:173-174`): gap `clamp(0.6rem, 2vw, 2rem)`; tab labels weight `650`.
- **Breakpoints**: `@media (max-width: 700px)` (`:176-223`) collapses the masthead, trims hero padding, reflows metric strips into 2-column grids, hides decorative wordmark text. `@media (max-width: 360px)` (`:225-232`) further compresses nav spacing and tab font size.
- **Footer** (`:234-235`): link gap `1.6rem`, link size `0.85rem`.

### Images

- `static/weather-front.jpg` — the hero banner background on both pages (`.streamlit/dashboard.css:54, :60, :189`). Loaded via CSS `background-image: url("./app/static/weather-front.jpg")` using Streamlit's static-serving prefix `app/static/`.
- No logo image file. The wordmark is Material icon `:material/air:` + bold text (`streamlit_app.py:17`).

### Fonts

- Two local `.woff2` files served from `static/fonts/`: `dmsans.woff2` (variable 100-900) and `bricolagegrotesque.woff2` (variable 200-800).
- Registered via `[[theme.fontFaces]]` blocks in `.streamlit/config.toml:24-34` — no `@font-face` in the CSS file itself, no Google Fonts import.
- OFL license texts included alongside the woff2 files (`bricolagegrotesque-OFL.txt`, `dmsans-OFL.txt`).

### Light / dark mode support

- **Light only.** `base = "light"` and all CSS color values are hard-coded. No `prefers-color-scheme`, no dark-mode class, no toggle widget in the code.

---

## 5. Streamlit Design Limits

### What IS customizable

- **Theme tokens** (color, font, radius, border, chart categorical palette) via `.streamlit/config.toml` — already in use.
- **Custom fonts** by shipping `.woff2` files and declaring `[[theme.fontFaces]]` — already in use.
- **Custom CSS** by injecting a stylesheet via `st.html(Path("...css"))` or inline via `st.markdown("<style>...</style>", unsafe_allow_html=True)` — already in use via `.streamlit/dashboard.css`. Targetable surfaces: `data-testid` attributes (stable-ish but internal), and `st-key-<your-key>` classes auto-generated by `st.container(key=...)`.
- **Altair / Plotly figure styling** — the app's `show_chart` already overrides Altair's background, fonts, grid, label color. Both Plotly and Altair accept `theme=None` to disable Streamlit's defaults.
- **Material icons** via the `:material/name:` syntax in any markdown/title/button/page icon.
- **Third-party components** via `st.components.v1.html/iframe` or packages like `streamlit-option-menu`, `streamlit-antd-components`, `streamlit-shadcn-ui`.
- **Custom navigation layout** by using `st.navigation(..., position="hidden")` and rendering your own masthead with `st.page_link` — already done here at `streamlit_app.py:13-22`.

### What is HARD or IMPOSSIBLE in pure Streamlit

- **Pixel-perfect component positioning.** Streamlit's layout model is vertical blocks + `st.columns`; you cannot absolutely position widgets inside a layout without fighting generated class names.
- **Truly custom input widgets.** You can skin the default selectbox/radio/date_input via CSS but not replace their internals; you can't make a fully custom segmented control without a custom component.
- **Real-time DOM reactivity.** Streamlit reruns the whole script on each interaction. No local state transitions, no in-place DOM updates beyond what `st.*` widgets provide, no entrance animations keyed to data. Streaming of chart updates requires `st.fragment` or component tricks.
- **Nested tabs / popovers / expanders beyond one level** — technically possible, but usability and styling degrade.
- **Conditional rendering tied to viewport size** — only CSS media queries work, no JS hook into the current breakpoint from Python.
- **Shared global sticky header + per-page body scroll** — Streamlit's main scroll container is one block; CSS alone can simulate stickiness but has edge cases.
- **Dynamic light/dark mode toggled without a rerun** — themes are set at config time; there is no first-class in-app toggle. Workarounds exist (see below) but have trade-offs.

### Rough effort estimates

| Task | Effort | Notes |
|------|--------|-------|
| Custom fonts (OFL / woff2) | **Small** | Already shipped. Any OFL font can be dropped into `static/fonts/` and registered via `[[theme.fontFaces]]`. |
| Custom nav bar replacing the default sidebar nav | **Already done** / **Small** to change | `st.navigation(position="hidden")` + custom container + `st.page_link` is what the repo already does (`streamlit_app.py:13-22`). CSS restyles it. For a more complex nav (dropdowns, search, mobile drawer), consider `streamlit-option-menu` or a custom `st.components.v1` wrapper — bumps to Medium. |
| Manual light/dark toggle in-app | **Medium → Large** | Streamlit does not hot-swap themes. Options: (a) inject a second stylesheet and flip a `data-theme` attribute via a small JS-backed custom component; (b) store a user choice in `st.session_state` and re-render all charts with alternate palettes while serving two CSS files — the theme tokens in `config.toml` will not update, so metric backgrounds / primary color stay fixed unless you override them in CSS too; (c) ship as two separate deployments. Expect to touch every hard-coded color in `dashboard.css` (`#0c3038`, `#10494a`, `#fff`, etc.) and both chart color dicts in `provider_accuracy.py:34-36` and `model_dashboard.py:33`. |
| Background image that changes with NYC's current weather or time of day | **Medium** if you accept rerun-time swaps; **Out-of-scope for pure Streamlit** if you want seamless client-side transitions | A Python helper could pick an image URL from current time / a live weather fetch and inject a `<style>` block that overrides `.st-key-report_hero` / `.st-key-model_hero` background-image. The CSS layered-gradient scheme already in place (`.streamlit/dashboard.css:54`) is friendly to swapping the bottom image. For live weather, you'd add a small cached fetch (`@st.cache_data(ttl=600)`) against the NOAA or an existing provider's record from `data/forecasts/`. Smooth cross-fades between images require a custom component. |

---

## Appendix — Field dictionary

Common fields referenced above (not exhaustive):

- **Forecast JSONL** (`data/forecasts/*.jsonl`, `data/market_forecasts/*.jsonl`): `provider`, `station_id`, `target_date_local`, `forecast_high_f`, `forecast_low_f`, `retrieved_at_utc`, `request_started_at_utc`, `provider_updated_at_utc`, `source_url`, `attribution`, `aggregation_method`, `sample_count`, `schema_version`.
- **Market JSONL** (`data/markets/*.jsonl`): `event_ticker`, `market_ticker`, `series_ticker`, `strike_type`, `floor_strike`, `cap_strike`, `market_open_time_utc`, `market_close_time_utc`, `rules_primary`, `rules_version`, `station_id`, `target_date_local`, `temperature_metric`, `settlement_source_name`, `status`, `result`.
- **Observation JSONL** (`data/observations/*.jsonl`): `station_id`, `target_date_local`, `actual_high_f`, `actual_low_f`, `complete`, `provider`, `ncei_station_id`, `retrieved_at_utc`.
- **accuracy.json groups**: `cohort`, `metric`, `station_id`, `outcome_source`, `status`, `common_cases`, `candidate_cases`, `missing_provider_cases`, `capture_time_mismatch_cases`, `distinct_dates`, and `metrics[]` each with `provider`, `mae_f`, `bias_f`, `within_1f`, `within_2f`, `n`.
- **health.json snapshots**: `provider`, `station_id`, `collection_status`, `captured_at_utc`, `cohort`, `kind`, `outcomes` (map of outcome name → status).
- **Training dataset** (`data/history/dataset.csv`): `station_id`, `date`, `obs_high_f`, `obs_low_f`, then `{source}_{metric}_f` for sources `mos`, `mos00`, `gfs_day1..3`, `hrrr_day1..3`, `icon_day1..3`, `gem_day1..3`, `ecmwf_day1..3`. Engineered features added in `src/forecast_model/features.py`: `ens_mean`, `ens_median`, `ens_spread`, `ens_range`, `{source}_bias_7d`, `{source}_bias_30d`, `{source}_debiased`, `persistence`, `doy_sin`, `doy_cos`.
- **Kalshi settled history** (`data/history/kalshi/*.csv`): `station_id`, `metric`, `series`, `event_ticker`, `date`, `market_ticker`, `strike_type`, `floor_strike`, `cap_strike`, `result`, `settled_value_f`.
- **Kalshi open-cutoff prices** (`data/history/kalshi_prices_open/*.csv`): `market_ticker`, `date`, `snapshot_ts`, `yes_bid`, `yes_ask`, `last_price`, `volume`.
