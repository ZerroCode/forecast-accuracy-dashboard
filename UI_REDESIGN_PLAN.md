# UI Redesign Plan — Forecast Accuracy Dashboard

Target design: Figma Make file "Weather Forecast Dashboard" (`wv5EvaJGppaBxE1yAgRi4e`). The Make source is React + Tailwind + vanilla CSS, with a `STREAMLIT_HANDOFF.md` co-authored by the designer that explicitly scopes a Streamlit port.

This plan covers investigation findings, approach comparison, recommended approach, file-level task breakdown, and data-gap handling. **No code changes will be made until you approve this plan.**

Baseline state captured on `feature/ui-redesign`:
- `python -m unittest discover -s tests -v` → 134 tests pass, 3 skipped, 0 failures.
- Current app: 2 pages (Provider accuracy + Forecast model), cream/teal light theme, DM Sans + Bricolage Grotesque fonts, hero banner on `static/weather-front.jpg`.

---

## 1. What the Figma design actually is

### Pages (4)
| # | Title | Purpose |
|---|---|---|
| 1 | **Today** | Live station snapshot: hero temp, tomorrow's forecast by three sources, thermometer with NWS/model/Kalshi markers, "How did yesterday go?" scorecard, teaser to Model vs Market |
| 2 | **Accuracy** | Provider ranking bars (miss / within-2°F / bias) + by-city heatmap. Essentially the current Provider accuracy page re-skinned. |
| 3 | **Model vs Market** | Two paired bar charts (error indexed to NWS, right-bracket hit rate) + calibration callout. |
| 4 | **How It Works** | 5-step pipeline timeline (Sources → GitHub Actions → Archive → Scoring → Dashboard) + collection health strip. |

### Visual system
- **Fonts.** Inter (all weights, display + body) and JetBrains Mono (monospaced labels). Different from the current DM Sans / Bricolage Grotesque.
- **Colors.** Base "Forecast Ledger" theme has a cream/navy postcard palette; the active "atmosphere" theme overrides with glass panels tuned to the sky. CSS variables (`--bg --paper --ink --muted --blue --line --wash --orange --shadow --chart-fill --glass-hover --nav-cloud --nav-glow`) switch via `[data-theme='dark']` and `[data-scene='...']`.
- **Dark-first.** The Make app defaults to dark; the designer intends a `st.toggle` to flip CSS variables on rerun.
- **Container width.** 1,200 px centered (confirmed in `STREAMLIT_HANDOFF.md`).
- **Masthead.** Sticky, transparent until scrolled; then a dark gradient fade (`linear-gradient(#081329eb, #081329bf 52%, transparent)`). Text-only tabs. Below the active tab sits a small cloud SVG whose X position + width are set via CSS vars `--active-x` / `--active-width` for a sliding indicator.
- **Entrance animation.** `@keyframes enter` (translateY(16px) → 0 + opacity 0 → 1) on every `.enter` element, staggered via a `--delay` CSS variable. `prefers-reduced-motion` disables all transforms and transitions.
- **Card style.** `.deck-card` in base theme = navy "postcard" with a hard 8px/8px offset shadow and hover translateY(-4px). `.atmosphere .deck-card` overrides to a frosted glass panel: `backdrop-filter: blur(21px) saturate(125%)`, 24px radius, hover glow.
- **Readout.** Each numeric digit is wrapped in a rolling-strip animation (`@keyframes roll` → `translateY(-1em × digit)`). Pure CSS, no JS. Nice flourish; keep it.

### Sky system (the one piece with a code-vs-screenshot distinction)
- 8 scenes (`rain`, `snow`, `day`, `night`, `cloud`, `fog`, `sunrise`, `sunset`) chosen by `getWeather(code, is_day, phase, horizon)` in `src/Sky.tsx`.
- Phase chosen from local clock vs sunrise/sunset (morning / afternoon / evening / night), with "horizon" sub-states when within ±40–45 min of sunrise/sunset.
- Rendered as fixed-position layered divs in the background (no JS rain engine — pure CSS keyframes + ~84–144 `<i>` particle elements with CSS variables for position/size/duration). The scatter positions use a deterministic `sin` hash so the output is stable between reruns.
- Scene cross-fade via React mounting the previous and current `SceneLayer` simultaneously for 620 ms. **In Streamlit, each rerun just swaps scenes instantly** — no cross-fade. The handoff says "seamless cross-fading through a rerun may require a persistent component." We will accept the instant swap for v1.
- Uses `public/forecast-storm.webp` as a cloud plate (vapor drift animation).

### Interactive controls in the design
- **Sky preview dropdown** on every page: Live, Rain, Snow, Clear, Night, Sunset, Cloudy. (Forces the sky scene for demo.)
- **City dropdown** on Today only. All 8 stations.
- **Theme toggle** in the masthead (sun/moon icon).
- **Station + Measure filters** on Accuracy.
- **Model selector** on Model vs Market.
- **Heatmap hover** — highlights row + column via `data-hot`, `data-match`, `data-dim` attributes; pure CSS, no JS state needed.
- **Workflow details** on How It Works — `<details>` disclosure.

### Placeholder "SAMPLE" data we must replace
The Make `src/App.tsx` hard-codes `misses`, `biases`, `providers`, `[48, 68, 39, ...]` sample temps, and `"$38¢"` bracket prices. Every one of these must come from our real data files or be hidden entirely. Each card currently carries a `<Sample/>` chip — all must be removed.

---

## 2. Data mapping — every element, every page

Legend: **LIVE** = already in the pipeline; **HISTORICAL** = in the training dataset only; **GAP** = doesn't exist yet in any form; **DERIVABLE** = exists in source files but needs a new helper to shape it.

### Today page
| Element | Source | Status |
|---|---|---|
| Hero current temperature + condition + H/L | Open-Meteo `api.open-meteo.com/v1/forecast` (free, no key) | LIVE — needs new `@st.cache_data(ttl=600)` helper |
| Sky scene + phase | From Open-Meteo `weather_code` + `is_day` + `sunrise`/`sunset` vs local clock | LIVE |
| Station chip (code · current temp) | Open-Meteo + `config/stations.csv` | LIVE |
| Tomorrow's high — NWS forecast | `data/forecasts/YYYY/MM/*.jsonl` filtered to provider=nws, station=nyc_central_park, target=tomorrow | LIVE — reuse `load_forecast_rows()` style helper |
| Tomorrow's high — Our model prediction + 80% range | **GAP** (no live-model pipeline writes this) | **HIDE** marker + row; show "Live model coming soon" placeholder if the row is required for layout |
| Tomorrow's high — Kalshi favorite bracket + price | Market contract defs in `data/markets/*.jsonl`; **prices GAP** (no live price scraper found in main) | **HIDE** marker + row until a live prices artifact lands |
| Thermometer axis + ticks | Derived from NWS forecast ± 8 °F window | LIVE |
| Thermometer markers (NWS / Model / Kalshi) | NWS: LIVE. Model + Kalshi: GAP → render only NWS marker; design must gracefully handle 1-marker state (just omit model + market blocks) |
| "How did yesterday go?" — Actual high | `data/observations/*.jsonl` latest complete day (lag ~2 days) | LIVE — show actual date, not the literal word "yesterday" (per handoff) |
| "How did yesterday go?" — NWS forecast | Forecast row from the matching captured day | LIVE |
| "How did yesterday go?" — Our model | GAP for live; for a specific past date we could backfill from the historical dataset *only if the date is inside the test window* — **hide for v1** |
| "How did yesterday go?" — Kalshi | `data/history/kalshi/*.csv` has `settled_value_f` + bracket for historical dates. **Will show for past-only dates covered by the historical archive**; hide otherwise |
| CTA "This is Kalshi. Can a model beat it?" | Static link to page 3 | LIVE |

### Accuracy page
| Element | Source | Status |
|---|---|---|
| Station filter | `config/stations.csv` + "All" | LIVE |
| Measure filter (miss / within 2°F / bias) | `accuracy.json` fields `mae_f`, `within_2f`, `bias_f` | LIVE |
| Provider ranking bars | `data/verification/{daily,market}/accuracy.json` → `metrics[]` | LIVE (already loaded by the current page) |
| By-city heatmap | Same `accuracy.json`, groups keyed by `station_id` | LIVE |
| "What makes it a fair comparison?" copy | Static, mirrors existing caption | LIVE |

### Model vs Market page
| Element | Source | Status |
|---|---|---|
| Model selector (Ridge / Boost / Bias-corrected avg) | `MODELS` dict in `app_pages/model_dashboard.py` + the baseline comparison already computed by `train_and_evaluate()` | LIVE |
| "How far off was each forecast?" bars | `model["evaluation"]` method table: `mae` indexed to NWS baseline | LIVE (historical test set) |
| "Who picked the right bracket?" bars | `src/forecast_model/markets.py:load_priced_markets` + top-bracket hit calc already in `src/evaluate_models.py` | LIVE historical — may need a tiny shim to surface the two numbers (model, kalshi) |
| Calibration callout | `model["calibration"]` interval-coverage table | LIVE |

### How It Works page
| Element | Source | Status |
|---|---|---|
| 5-step timeline copy | Static | LIVE |
| Expected captures | `data/verification/{daily,market}/health.json` → `len(snapshots)` | LIVE |
| Captures saved % | Derived from `health.json` | LIVE |
| Automated runs + fail count | `health.json` → workflow runs | LIVE |
| Snapshot date caption | `health.json.generated_at_utc` | LIVE |

**Summary of the three gaps the user already flagged, plus one new one:**
1. **Live model prediction for tomorrow** (point, 80% range, bracket probabilities). Will be supplied later on a separate branch; the Today page is built so these slot in automatically once a file like `data/predictions/live/<station>.json` (format TBD, not this branch's problem) is present.
2. **Live Kalshi bracket prices for tomorrow.** Same — hide markers until a price artifact exists.
3. **Current conditions (temp + condition + H/L).** The user listed this as a possible gap; it's actually solvable today via Open-Meteo (free, no key) with a cached 10-minute fetch. We'll add that fetcher.
4. **New (surfaced by investigation).** "How did yesterday go?" needs a model prediction for the recent past, which doesn't exist either; we'll show only Actual + NWS (+ Kalshi if settled) for now.

---

## 3. Approach comparison

### A — Restyle Streamlit with custom CSS + `st.html` HTML blocks
**What matches the design**
- All layout, cards, bars, heatmap, thermometer, timeline, nav masthead, sky (CSS-only), theme toggle, entrance animations, hover states, reduced-motion handling — all portable 1:1 since the design is ~90% pure CSS.
- The `STREAMLIT_HANDOFF.md` explicitly scopes this path and names the exact Streamlit primitives (`st.selectbox`, `st.html`, `st.toggle`, `st.session_state`, `st.altair_chart(theme=None)`).
- Open-Meteo fetch + sky-scene selection are pure Python logic.

**What looks worse than Figma**
- **Scene cross-fade.** Make keeps both scene layers mounted for 620 ms; Streamlit swaps on rerun (visible flash). Acceptable for v1.
- **Readout "flip" animations on first mount only.** They'll re-run on every Streamlit rerun (every widget interaction), which may feel noisier than Figma's one-time entrance. Mitigation: shorten durations and/or put interactive widgets at the top so the content below doesn't rerun as often.
- **Native select widgets.** The city/sky/station dropdowns render Streamlit's `st.selectbox` chrome, not the design's pill-shaped `.hero-control`. Can be partly restyled via CSS, but won't be pixel-perfect.
- **Chart tooltips.** Altair's built-in tooltips replace the design's `.chart-tip` CSS tooltip. Acceptable because tooltips in the design are aesthetic.

**Effort** Medium. ~5–6 focused build days. Reuses current data loaders, `report_header`, `show_chart`, dataset loader. New: CSS file, sky-scene Python, Open-Meteo fetcher, thermometer HTML renderer, theme session-state.

**Risk** Low. We don't touch `src/`, `data/`, `.github/workflows/`, `config/`, or scoring code. Every number still comes from existing helpers.

**Deployment** No change. Streamlit Cloud (or wherever it runs now).

---

### B — Streamlit for data + custom React component for sky/nav
**What matches** Sky animation becomes exactly 1:1 (including cross-fade). Everything else same as A.
**What looks worse** Only the sky is improved; the rest of the page is still Streamlit. A custom Streamlit Component also lives inside an iframe, so it can't blend the gradient-fade navbar with the page content directly.
**Effort** Large. Adds Vite build, `streamlit-component-template` scaffold, publish-to-wheel step, versioning. ~2 weeks realistic for a first-timer.
**Risk** Medium. Build pipeline + iframe sandbox + CORS for Open-Meteo.
**Deployment** Streamlit + bundled JS bundle.

---

### C — Separate React front-end reading our report JSON files
**What matches** Can be exactly 1:1 with the Figma Make design.
**What looks worse** Nothing visually.
**Effort** Large-plus. Port 4 pages of logic + chart rendering + Altair → recharts/d3 + loaders + deploy pipeline (Vercel/Netlify). ~3 weeks. Two codebases to keep in sync.
**Risk** Highest. Doubles the frontend surface area; any pipeline change needs a react-side change. Also puts the dashboard outside the current single-deploy story.
**Deployment** New (Vercel/Netlify) + static JSON contract.

---

### Recommendation — **Approach A**
Three reasons:
1. The designer already wrote a Streamlit port spec. Not following it means re-doing their decisions for no visual payoff.
2. The design's visual richness is almost entirely CSS, not JS. Approach A gets the frosted cards, animated sky particles, entrance animations, hover highlights, moving nav indicator, and theme toggle all for free.
3. We present in about a week. A and B start building Monday; B's first run is a Component scaffold that doesn't ship a single visible pixel until the back half of the week. A ships pages incrementally.

---

## 4. Files to create / change / not touch

### Create
| Path | Purpose |
|---|---|
| `app_pages/today.py` | New Today page — hero + tomorrow card + thermometer + yesterday scorecard + CTA |
| `app_pages/model_vs_market.py` | New page — error bars + bracket-hit bars + calibration callout |
| `app_pages/how_it_works.py` | New page — pipeline timeline + collection health strip |
| `app_pages/_atmosphere.py` | Shared helpers: sky-scene picker (Python port of `getWeather`), Open-Meteo cached fetch, HTML renderers for sky + masthead + thermometer, theme-token injector |
| `.streamlit/atmosphere.css` | New stylesheet ported from `index.css` + `sky.css` (compiled, no Tailwind runtime) |
| `static/fonts/inter.woff2` | Inter variable font (OFL, shipped locally like current fonts) |
| `static/fonts/jetbrainsmono.woff2` | JetBrains Mono (OFL) |
| `static/forecast-storm.webp` | Cloud plate image from the Make `public/` folder |

### Change
| Path | Change |
|---|---|
| `streamlit_app.py` | Add two new pages to `st.navigation`; render the atmosphere wrapper + sky + new masthead; init `st.session_state["theme"]`, `st.session_state["sky_preview"]`, `st.session_state["city"]` |
| `app_pages/provider_accuracy.py` | Re-skin the existing filter row + ranking bars + heatmap to use the atmosphere CSS classes (`report-glass`, `bar-row`, `heatmap`). Keep every data call unchanged. |
| `.streamlit/config.toml` | Point `theme.font` → `"Inter, sans-serif"`, `theme.headingFont` → `"Inter, sans-serif"`; register the two new woff2 fonts via `[[theme.fontFaces]]`. **Leave `base = "light"`** — our dark mode runs from CSS vars, not Streamlit theme config, because Streamlit can't hot-swap `config.toml`. |
| `.streamlit/dashboard.css` | Leave as-is for now and have `atmosphere.css` layered on top. If atmosphere fully replaces it, delete it in the final commit — otherwise keep it scoped to the legacy chrome. |
| `app_pages/presentation.py` | Add an Altair chart theme that reads CSS variables so chart colors follow the light/dark toggle. `show_chart()` already takes options; extend. |

### Explicitly NOT touching (per the safety rules)
- `.github/workflows/*` — none.
- `src/**` — no data collection, no scoring, no model code. We may add a *read-only* helper in a new `app_pages/_atmosphere.py`, not inside `src/`.
- `data/**` — no writes, no schema changes.
- `data/verification/**` or `reports/**` — reports are inputs.
- `config/stations.csv` — read-only.
- Any model training logic in `app_pages/model_dashboard.py` beyond pulling out chart data for Model vs Market — the training call itself stays.
- `tests/**` — unless an existing test asserts text/structure that we change (e.g. hard-coded page titles). I'll re-run `python -m unittest discover -s tests -v` after each commit.
- `.env`, secrets.

---

## 5. Step order (one commit each)

1. **Scaffold CSS + fonts** — add `atmosphere.css`, Inter + JetBrains Mono woff2, `forecast-storm.webp`. Register fonts in `config.toml`. No visual change yet because the CSS isn't loaded.
2. **Shared helpers** — add `app_pages/_atmosphere.py` with the Open-Meteo fetch, scene picker (port of `getWeather`), masthead HTML renderer, theme/sky session-state init.
3. **Wire the shell** — in `streamlit_app.py`, load `atmosphere.css`, wrap the page in the `.deck.atmosphere` HTML, render the new masthead + sky + theme toggle + sky preview. Existing two pages still render (unstyled) inside this wrapper so nothing breaks.
4. **Today page** — add `app_pages/today.py` behind a new nav entry. Use real NWS forecast + Open-Meteo + observation data; model and Kalshi markers hidden.
5. **Accuracy page re-skin** — update `app_pages/provider_accuracy.py` to use the new CSS classes for filters, bars, heatmap. Data unchanged.
6. **Model vs Market page** — add `app_pages/model_vs_market.py` pulling from `train_and_evaluate()` + `markets.load_priced_markets`.
7. **How It Works page** — add `app_pages/how_it_works.py` reading `health.json`.
8. **Polish pass** — reduced-motion audit, projector-readability pass (contrast, font sizes), Altair theme-aware colors, remove any remaining "SAMPLE" chips.
9. **Delete legacy CSS if fully superseded** — if `.streamlit/dashboard.css` is no longer referenced, remove it.

After each commit: `python -m unittest discover -s tests -v`. Any failure halts and gets diagnosed before continuing.

---

## 6. Data-gap behavior (what gets shown when something's missing)

| Gap | V1 behavior |
|---|---|
| Live model prediction for tomorrow | Hide: thermometer "Our model" marker, "Our model" row in Tomorrow card, "Our model" column in Yesterday scorecard, 80% range band on thermometer. Code path: `atmosphere.live_model_prediction(station)` returns `None` → each consumer checks for `None` and omits. |
| Live Kalshi price for tomorrow | Hide: thermometer "Kalshi favorite" marker, "Kalshi favorite" row in Tomorrow card. Contract definitions (bracket ranges) still loaded, so when a live-prices file arrives later we just add the price field. Code path: `atmosphere.live_kalshi_price(ticker)` returns `None` → consumers skip. |
| Historical model prediction for the yesterday-scorecard date | Hide "Our model" column in the scorecard. Code path: same `None`-check pattern. |
| Open-Meteo request fails | Fall back to: hero shows `—°`, condition says "Current reading unavailable", sky defaults to the current-time "day" or "night" scene (no weather code → `day`/`night` by `is_day` guess from local clock). No crash, no stale cached numbers. |
| NOAA observation not yet available for the target date | Scorecard caption says "No fully-settled observation yet" and hides the row. |
| `accuracy.json` or `health.json` unreadable | Same report-unavailable error states the current page already handles (`st.warning` / `st.error` / `st.stop`). |

**No "SAMPLE" chips, no fake numbers, no placeholder prices.** If a block has no real data, it's hidden, with one terse "coming soon" line only where the layout would otherwise collapse.

---

## 7. Open questions before building

1. **Dark-first or light-first?** The Make design defaults dark. Our current app is light-only. Confirm which mode should load on first visit.
2. **Scene-preview dropdown stays on every page, or Today only?** Make has it on every page; most of its visual value is on Today.
3. **Default station for the Today page** — you said NYC/KNYC. Lock it in.
4. **Model vs Market "right-bracket hit rate" number** — this currently lives only inside `src/evaluate_models.py` output. OK to add a thin loader in `app_pages/_atmosphere.py` that reads the evaluation output (no changes to the evaluator), or do we need to regenerate the stats? I'll scope this to "read whatever file the current pipeline writes."

---

## 8. Checklist I'll produce after building

When I come back with code, you'll get:
- `python -m unittest discover -s tests -v` output (must be ≥ 134 passing, 0 failing).
- Running local app (`streamlit run streamlit_app.py`) with a screenshot of each page.
- A per-page QA checklist (hero loads, sky changes on preview, theme toggle flips, Today hides unrecorded markers, Accuracy filters still work, Model vs Market numbers match evaluator output, How It Works numbers match `health.json`).
- An explicit list of visual differences from the Figma Make design and why each one exists (e.g. "native `<select>` chrome instead of design's pill — Streamlit limitation").

---

**Stopping here. Awaiting your approval + answers to §7 before any code changes.**
