# Forecast Accuracy Dashboard

[Open the live dashboard](https://forecastaccuracydashboard.streamlit.app/)

This project compares daily temperature forecasts at the eight stations used by
Kalshi’s high and low temperature markets. Scheduled workflows capture forecasts
and verify them against observed temperatures or contract settlements. A separate
historical evaluation tests forecast models and can download Kalshi price snapshots
on demand for comparison. A Streamlit dashboard presents the published reports.

## Dashboard demos

<details open>
<summary><strong>Provider accuracy demo</strong> (13 seconds)</summary>

![Recording of the Measure filter switching to Within 2°F and the city matrix switching to daily lows](docs/media/provider-accuracy-demo.webp)

[Open the provider accuracy MP4](docs/media/provider-accuracy.mp4)

</details>

<details open>
<summary><strong>Model vs Market demo</strong> (12 seconds)</summary>

![Recording of the historical model evaluation switching to daily lows and opening a past prediction and its observed temperature](docs/media/model-vs-market-demo.webp)

[Open the Model vs Market MP4](docs/media/model-vs-market.mp4)

</details>

<details>
<summary>Screenshots</summary>

![Dashboard filters and side-by-side provider rankings for daily highs and lows](docs/media/provider-accuracy.webp)

![Historical mean absolute error chart comparing ridge regression with forecast baselines](docs/media/model-vs-market.webp)

</details>

## Latest reports

Each workflow publishes a snapshot of the analysis. The summary shows collection
health, timing, and provider accuracy across stations. It lists providers by mean
absolute error and shows signed bias, shared station-days, and distinct target
dates for each high/low metric, capture window, and outcome source. The accuracy
file also contains station-level scores and sample counts.

| Publishing workflow | Collection summary | Provider scores |
| --- | --- | --- |
| Daily weather | [Summary](data/verification/daily/summary.md) | [Accuracy](data/verification/daily/accuracy.json) |
| Market openings | [Summary](data/verification/market/summary.md) | [Accuracy](data/verification/market/accuracy.json) |

## Run the dashboard

From the repository root, install the app dependencies once and start Streamlit:

```shell
python -m pip install -r requirements-app.txt
streamlit run streamlit_app.py
```

**Today** shows current station weather and the latest observed high and low. Each
has its own NWS forecast comparison and winning Kalshi bracket when available.

**Accuracy** opens the newest readable publication in `data/verification/`. Choose a
capture window and outcome source to compare separate daily-high and daily-low
rankings. Switch between mean absolute error, the share within 2°F, and signed bias.
The city matrix uses the selected measure. Provider scorecards include sample counts
and both 1°F and 2°F hit rates. **How It Works** shows collection health from the
latest health publication, including the daily and market capture counts.

**Model vs Market** compares ridge regression and gradient boosting with the historical
baselines. Select highs or lows for the historical evaluation and past-day lookup.
Both use midnight forecasts. The winning-bracket comparison uses model inputs and
market prices from 11 AM ET the day before measurement. It includes only events
with a priced winning bracket. Trained models are cached across visits.

## Generate a report offline

From the repository root, use Python 3.11 or newer and install the collection
dependencies once in your Python environment. Then build the report from saved files.

```shell
python -m pip install -r requirements-collection.txt
python src/report_collection.py
```

Open `reports/live/summary.md` for the summary or `reports/live/accuracy.json` for
scores. The report command makes no network requests. Without the archive key it
uses the public forecasts and lists the excluded providers. If you have the existing
key in a local `.env`, pass `--key-file .env` to include protected forecasts.

## Documentation

| Guide | Use it to |
| --- | --- |
| [Reports and scoring](docs/reports-and-scoring.md) | Read the newest comparison, understand which station-days qualify, and interpret pending or partial scores. |
| [Forecast collection](docs/collection.md) | Configure scheduled workflows, provider credentials and retention settings, or run the collectors locally. |
| [Historical data and model evaluation](docs/model-evaluation.md) | Build the historical dataset, evaluate forecasts at each prediction cutoff, and compare results with market prices. |
| [Data and archive maintenance](data/README.md) | Look up file formats and attribution, migrate encrypted archives, or rotate the archive key. |

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
