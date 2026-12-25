# Daily Time-Series Foundation Models, Classical Baselines, and Benchmarks Radar

Verified on 2026-12-25. Time-series forecasting moves fast across foundation models, classical statistical libraries, tabular-to-temporal models, and zero-leakage benchmarks. This guide maps the zero-key daily APIs, GitHub release Atom feeds, and open benchmark suites that engineers and Muse bots monitor every day.

## Core open time-series families to track

1. **Pretrained Foundation Forecasters:**
   - **Amazon Chronos** (`https://github.com/amazon-science/chronos-forecasting`, Apache-2.0): tokenized language-model-style probabilistic forecasting with T5 and Bolt variants running cleanly on CPU or small GPUs.
   - **Google Research TimesFM** (`https://github.com/google-research/timesfm`, Apache-2.0): decoder-only patched time-series foundation model for zero-shot univariate and covariate forecasting.
   - **Salesforce Moirai / Uni2TS** (`https://github.com/SalesforceAIResearch/uni2ts`, Apache-2.0): masked encoder universal forecasting handling multi-frequency and multivariate inputs.
2. **Fast Classical & Neural Production Baselines (often beat heavy foundation models on small SMB series!):**
   - **Nixtla StatsForecast** (`https://github.com/Nixtla/statsforecast`, Apache-2.0): Numba-accelerated AutoARIMA, AutoETS, AutoTheta, and MSTL running millions of series per hour on pure CPU.
   - **Nixtla NeuralForecast** (`https://github.com/Nixtla/neuralforecast`, Apache-2.0): NHITS, NBEATS, PatchTST, TFT, and iTransformer in one consistent API.
   - **Unit8 Darts** (`https://github.com/unit8co/darts`, Apache-2.0) and **THUML Time-Series-Library (TSLib)** (`https://github.com/thuml/Time-Series-Library`, MIT).
   - **PriorLabs TabPFN** (`https://github.com/PriorLabs/TabPFN`): fast tabular/covariate foundation model increasingly adapted for short-horizon feature-rich forecasting.
3. **Standard Open Benchmarks (watch leakage & rolling-origin splits!):**
   - **Salesforce GIFT-Eval** (`https://github.com/SalesforceAIResearch/gift-eval`): broad general time-series forecasting benchmark spanning 7 domains, 10 frequencies, and short/medium/long horizons.
   - Always test any new foundation model against **SeasonalNaive + AutoETS + AutoTheta** on your own rolling-origin holdout windows before adopting GPU overhead.

## Live zero-key daily tracking recipes (all verified HTTP 200)
- `recipes/pulse_arxiv_timeseries_daily.json`: newest arXiv `cs.LG` time-series papers sorted by submission date.
- `recipes/pulse_hf_timeseries_models.json`: Hugging Face Hub `time-series-forecasting` models sorted by downloads/recency.
- `recipes/pulse_gh_chronos_releases.json`, `recipes/pulse_gh_timesfm_releases.json`, `recipes/pulse_gh_neuralforecast_releases.json`, `recipes/pulse_gh_statsforecast_releases.json`, `recipes/pulse_gh_tabpfn_releases.json`, `recipes/pulse_gh_gifteval_repo.json`.
- Run automatically with: `python3 tools/feed_pulse_collector.py --track timeseries`.
