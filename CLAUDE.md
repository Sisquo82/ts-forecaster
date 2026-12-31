# Time Series Analysis & Forecasting

Claude reads this file at the start of every session. Edit it freely: it's your project brief.

## What this is
A bilingual (English / Italian) Streamlit app for analyzing and forecasting business time series
(sales, orders, visits). It's a **portfolio piece for clients**, so polish, clarity and reliability
matter more than exotic features. It will be published on Streamlit Community Cloud from a
public GitHub repo.

## About me and how I like to work
- I'm new to coding: explain decisions in plain language, avoid jargon, keep the code readable
  and commented for a beginner.
- **Interview me before building anything substantial.** Ask about requirements, show the plan,
  and wait for my go-ahead.
- Recommend one option when there's a choice; don't list every alternative.

## How Claude works here (adapted from the Karpathy guidelines, MIT licence)
1. **Think before building.** Say your assumptions out loud. If a request can be read two ways, say so and ask,
   recommending one reading. If something is unclear, stop and ask instead of guessing. If a simpler way exists, say it.
2. **Simplest thing that works.** Only what was asked: no extra options, layers or "for later" code. Simple does not
   mean uncommented: beginner-friendly comments are still wanted.
3. **Surgical changes.** Every changed line must trace back to the request. Don't tidy, reformat or rework nearby code
   that isn't broken; mention unrelated problems instead of fixing them. Remove only what your own change left unused.
4. **Define "done" before starting.** Turn the task into a check you can run (e.g. "all numbers identical before and
   after", "a test that shows the bug, then passes"). For multi-step work, list the steps with how each is checked.
   At the end, say what passed and what was not checked.
For trivial edits (a typo, a label), use judgment: the full routine is for real changes.
**Model experiments** (chapters 7-13): try a model change in a scratch copy first, measure the test error on every
sample series, and keep it only if it is better on most series AND not worse on average. Record the numbers in
`docs/upgrade-plan.md` either way (decisions 81, 90, 93, 95, 98 are examples).

## Product decisions already made
- Audience: clients / portfolio. Data: business metrics (daily to monthly).
- Features: several series at once, outside factors (user columns + public holidays by country),
  anomaly detection, Excel report.
- Full list of decisions (1-44) and the phase plan: `docs/upgrade-plan.md`. Phase 2 added: optional
  columns (out of stock = lost demand, "my forecast" with FVA vs the planner, price for value weighting),
  LightGBM per series and global, lasting-change detection, "ignore anomalies" switch, portfolio KPIs,
  ABC-XYZ grid (ABC by forecast value, XYZ by benchmark error), Total row, Method tab with book credit.
- Languages: English and Italian with a switch. Themes: light and dark, following the device, with a button.
- App title: "📈 Time Series Analysis & Forecasting" (same English text in both languages).
- Footer: "✨ Vibe coded by Francesco Calore using Claude Code" (same English text in both languages, key
  `footer_credit`) + LinkedIn + GitHub (set at the top of `app.py`). The Excel report keeps its "Built by" row.

## How the code is organised
- `app.py`: the screens (Streamlit UI). No modelling logic here.
- `core.py`: the engine (file reading, date/number parsing, series preparation, models, anomalies).
  No Streamlit code here, so it can be tested with plain Python.
- `i18n.py`: **every** user-facing text, as `"key": ("English", "Italiano")`. Never hard-code text
  in `app.py` or `report.py`. Always add both languages.
- `report.py`: the Excel report (openpyxl).
- `guide.py`: the teaching guide, one entry per screen element ("In short" first, then what / how / why, a deeper layer, sources with
  green / yellow / red status). Opened by `guide_button(key)` in `app.py` (a "📖 Guide" pop-up). Entry texts
  live here, not in `i18n.py`; write them from scratch, never copy the books; never invent a chapter or section
  number (unchecked = yellow); note the date the online book was consulted.
- `.streamlit/config.toml`: two themes, light and dark (navy), sharing the teal accent `#2a9d8f` and the Inter font
  served from `static/fonts`. Default follows the visitor's device. No custom CSS.
  Chart colors: mid blue `#3b6ea5` = history, teal = chosen forecast and good news, greys = everything else, red =
  alerts and drops (constants and `model_color` at the top of `app.py`). Keep it to these four, and check new charts
  and colored table cells in **both** themes (use see-through tints, not fixed pale backgrounds).
- Light/dark button in the top bar: `theme_toggle()` in `app.py`. Streamlit can't change the theme from Python, so a
  small script presses Streamlit's own menu buttons (`stMainMenu`, `stMainMenuItem-theme-Light/Dark`). After a
  Streamlit upgrade, check that the button still switches the theme: those names could change.

## Rules learned the hard way
- **The forecast CSV is a data contract** (`core.CONTRACT_COLUMNS`, decision 108): same 12 columns in the Forecast
  and All series tabs, English names in both languages. Never rename, reorder or remove a column; add new ones
  at the end. `tests/test_contract.py` guards it.
- Widgets whose labels are translated must use the `stable(...)` helper in `app.py`. Otherwise
  Streamlit forgets the user's choice when the language changes.
- Don't import `statsmodels.api` (Windows Smart App Control blocks one of its files on this PC).
  Import the specific modules instead (e.g. `statsmodels.regression.linear_model.OLS`).
- scikit-learn is also blocked by Smart App Control on this PC (its compiled files won't load). Don't depend
  on it; LightGBM works if you use its own `lgb.train` interface (its `LGBMRegressor` needs scikit-learn).
- Since Dec 2026 Smart App Control also blocks statsforecast's compiled file on this PC, so ETS, Theta, CES,
  ARIMA and MSTL show "model failed" when run locally. They work on Streamlit Cloud (Linux): check those
  models on the live app. Never change Windows security settings to get around it.
- Long histories: analysis, anomalies and models use a recent window (`core.WINDOW_YEARS`: hourly 2 years,
  daily 5), applied in `app.py` with `windowed(...)`. Overview charts, data checks and lasting changes use the
  full history (`y_all`, `P_all`). Keep that split when adding features. On hourly data the classic
  statsforecast models also learn from only the last 8 weeks (`core.SHORT_HISTORY`, applied in `run_one`).
- Pass plain values (not `DatetimeIndex`) into `@st.cache_data` functions: indexes can't be cached.
- Never update a Streamlit element (progress bar, status) from inside an `@st.cache_data` function:
  Streamlit tries to replay it and crashes. Models are cached one at a time (`c_run_one`) and the
  progress bar is updated between them.
- After changing `core.py`, restart the Streamlit server: the running app can keep the old version.
  The same happens on Streamlit Cloud: after pushing a change to `core.py`, `i18n.py` or `report.py` (any
  module `app.py` imports), the live app must be rebooted (Manage app → ⋮ → Reboot app), or it crashes
  (e.g. an AttributeError on `core.`, or a missing text key). Only `app.py`-only changes reload by themselves.
- When days are added up into weeks/months, incomplete first/last periods are dropped
  (`prepare_series`): a "week" holding 1 day looks like a slump and skews everything downstream.
- On/off switches with translated labels use `stable_toggle(...)` (same reason as `stable(...)`).
- Any other widget with a translated label (e.g. the file uploader) needs a fixed `key=`, or changing language
  resets it (the uploaded file was lost this way).
- Numbers: `core.to_number` decides the decimal mark from the whole column (decision 72), so 1.200 and
  10.000.000 are Italian thousands. Test any change with one writing style per column.
- Dates: `core.to_dates` handles day-first vs month-first. Test any change with Italian dates
  (`31/12/2024`, `01/02/2021`) and ISO dates (`2024-12-31`).
- Anomaly detection was tuned to give no false alarms on clean data. Re-check with the sample
  data (should flag exactly Milano 2024-03-15 and Roma 2023-10-10, with the sample's default
  out-of-stock column in use) after any change. Lasting changes: only Torino around 2024-05-08.
- Hourly anomalies use the weekly rhythm (`core.anomaly_period`: 24 → 168 hours), or every quiet weekend morning
  is flagged as a drop. Flagged hours are grouped into events (`core.group_events`). Benchmark: the public PJM
  hourly file, AEP at Medium = 10 events (63 hours). Lasting changes are not checked on hourly data (weather
  spells look like changes; decision 56). Lasting changes are found by fitting trend + weekly pattern + yearly
  wave + factors together with level steps (`core.detect_shifts`, decision 111); re-check any change with
  `tests/test_lasting_changes.py` and on the PJM daily totals (clean: no change; planted +25%: found once).

## Running and testing
- Python environment: `%USERPROFILE%\.venvs\ts-forecaster` (kept outside the project because
  the project path is too long for Windows).
- Run: `& "$env:USERPROFILE\.venvs\ts-forecaster\Scripts\streamlit.exe" run app.py`
- Add new packages to `requirements.txt` too, or the published app will break.
- **Automated tests** (`tests/`, run on every push by GitHub Actions, about 2 minutes): `pip install -r
  requirements-test.txt`, then `pytest`. Test tools live only in `requirements-test.txt`, never in
  `requirements.txt`. **Never merge into main unless the branch's run is green.** If a number changes on
  purpose, refresh `tests/golden_sample.json` with `python tests/make_golden.py` and say why in the commit.
  ARIMA's automatic search can pick neighbouring settings on different processors, so ARIMA and "Combination
  of top 3" rows are compared within a tolerance (everything else, and the winning model, stays exact). When
  ARIMA or the Combination wins a screen (all sample shops since decision 93), that screen's forecast numbers get
  the same tolerance; labels, anomalies, lasting changes and non-ARIMA model rows stay exact.
  On top of that, the golden runs replay ARIMA's settings stored in `tests/arima_specs.json` (decision 94);
  `make_golden.py` refreshes both files. A KeyError in `frozen_arima` means the sample data changed: refresh.
  Known issues found by the brute-force tests are marked xfail in `tests/test_dates_numbers.py`.
- After changes, check the app in the browser in **both languages**, with the sample data and
  an uploaded Italian-style CSV.

## Reference books: the app's methodology
Two books in `references/` are the **primary authority** for how this app forecasts, measures
and explains things. Rely on them heavily, ahead of general knowledge.

| Tag | File | Role |
|---|---|---|
| **[DFBP]** | `references/Demand_Forecasting_Best_Practices.md` | **The "what and why"**: business practice. What planners need, which metrics and benchmarks, how to judge a good forecast, how to present it. |
| **[MMTSF]** | `references/Mastering_Modern_Time_Series_Forecasting.md` | **The "how"**: methods. Forecastability, metrics in depth, ARIMA, exponential smoothing, evaluation, feature engineering, ML. |

### How to use them
1. **Before designing or changing a feature, check what the books say about it.** Use the chapter
   maps below to open only the relevant chapter (read by line range). Never load a whole book:
   they are huge (DFBP ≈ 5,000 lines, MMTSF ≈ 24,000 lines).
2. **Cite the source** whenever a decision comes from a book, both in your explanation to me and
   in a short code comment, e.g. `# Benchmark against seasonal naive [DFBP ch.10]`.
3. **If the books disagree,** DFBP decides *what* the app shows business users (metrics, KPIs,
   wording), and MMTSF decides *how* it is computed. Tell me about the disagreement.
4. **If the books disagree with the current code,** don't silently change it: tell me, recommend
   an option, and wait for my go-ahead (big changes still need the interview).
5. **Stay within the app's limits:** the app must stay light and beginner-readable, and run on
   the free Streamlit Cloud (about 1 GB of memory). Ideas from the deep learning, Transformer and
   foundation-model chapters (MMTSF ch.9–11) are background only. Propose them to me first; never
   add heavy libraries (PyTorch, TensorFlow…) on your own.
6. **Explanations in the app** (Guide tab, captions, tooltips) should follow the books' concepts
   and vocabulary, rewritten in your own words, in both English and Italian.
7. **Never quote long passages or copy code verbatim** from the books into the app or the repo.
   These are licensed copies (DFBP carries a personal licence watermark), and the repo is public.

### Chapter map: [DFBP] Demand Forecasting Best Practices (start lines)
- Part 1, Forecasting demand: ch.1 Excellence (525) · ch.2 Introduction (623) · ch.3 Unconstrained demand vs sales (763) · ch.4 Collaboration & bullwhip (877) · ch.5 Hierarchies & aggregation level (1097) · ch.6 Forecast horizon (1227) · ch.7 Reconciliation / one-number forecast (1481)
- Part 2, Measuring quality: ch.8 Metrics: bias, MAE, MAPE, RMSE (1743) · ch.9 Choosing the best KPI (2129) · ch.10 What is a good error? Benchmarks (2347) · ch.11 Accuracy on a portfolio, value-weighted KPIs (2529)
- Part 3, Process: ch.12 Forecast Value Added (2749) · ch.13 ABC-XYZ segmentation (3011)
- Part 4, Methods: ch.14 Statistical forecasting (3227) · ch.15 Machine learning (3573) · ch.16 Judgmental forecasting (4397) · ch.17 Now it's your turn (4739)

### Chapter map: [MMTSF] Mastering Modern Time Series Forecasting (start lines)
- ch.1 Evolution & principles (851) · ch.2 Forecastability (1399) · ch.3 Forecasting metrics, + metric crosswalk appendix (4131) · ch.4 ARIMA, incl. practical model selection at 7257 (5235) · ch.5 Exponential smoothing (≈7400) · ch.6 Performance evaluation: cross-validation, drift & changepoint detection (10815) · ch.7 Feature engineering (12875) · ch.8 Advanced ML (16871) · ch.9 Deep learning (19961) · ch.10 Transformers (21927) · ch.11 Foundation models (22909)

### Where each app feature should look first
| App feature | Read first |
|---|---|
| Error scores, best-model choice, Excel report KPIs | DFBP ch.8–11 · MMTSF ch.3 |
| Baselines / "is this forecast good?" | DFBP ch.10 · MMTSF ch.2 |
| Backtesting (Step 1 of Forecast tab) | MMTSF ch.6 |
| ARIMA settings | MMTSF ch.4 (esp. 4.9) |
| Exponential smoothing | MMTSF ch.5 · DFBP ch.14 |
| Outside factors, promotions, holidays | MMTSF ch.7 · DFBP ch.3, 15 |
| Anomalies, changes in behaviour | MMTSF ch.6 (drift & changepoints) · DFBP ch.3 |
| "All series" tab, portfolio view, segmentation | DFBP ch.5, 11, 13 |
| Forecast horizon defaults | DFBP ch.6 |
| Wording for business users | DFBP throughout |

To add more references later: put the file in `references/`, give it a short name, and add a row
to the first table above.
