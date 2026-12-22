# Phase 0: GUI inventory and document check

Teaching guide and theme handoff (version 3, 22 Dec 2026). Read only: no code was changed.
Repository read at `main` = `58d2d69` (22 Dec 2026). Third book consulted online on 22 Dec 2026.

Legend for the inventory:
- **Tip today**: ✅ the element already has a short tooltip (`help=`), ➖ it has none.
- **FPP**: chapter of *Forecasting: Principles and Practice, the Pythonic Way* whose **title** matches the
  topic. Only chapter titles were checked (plus the section list of ch.13), so every reference is **yellow**
  until the chapter is read in Phase 3. DFBP and MMTSF references are left for the PC (books not in the cloud).
- **Kind**: `in_tool` (explains something on screen) or `theory_only` (the books cover it, the app does not use it).

## 1. Proposed key scheme

`g_<area>_<item>`, all lowercase, in English like the existing 476 keys.
Areas: `start`, `sb` (sidebar), `an` (Data analysis), `anom` (Anomalies), `fc` (Forecast), `all` (All series),
`model` (one entry per model), `theory` (theory only), `basics` (concepts used everywhere).

## 2. Inventory (84 entries)

### 2.1 Start and sidebar (18)

| # | Element on screen | Type | Tip today | Proposed key | FPP |
|---|---|---|---|---|---|
| 1 | Language switch (English / Italiano) | input | ➖ | `g_sb_language` | none |
| 2 | Welcome box and file format example | block | ➖ | `g_start_format` | none |
| 3 | "Where's your data?" sample or upload | input | ➖ | `g_sb_source` | none |
| 4 | File uploader | input | ✅ | `g_sb_upload` | none |
| 5 | Date column | input | ➖ | `g_sb_date_col` | 1 |
| 6 | Column that names each series | input | ✅ | `g_sb_series_col` | 11 |
| 7 | Value to analyze | input | ➖ | `g_sb_value_col` | 1 |
| 8 | Optional: out of stock | input | ✅ | `g_sb_stockout` | none |
| 9 | Optional: my forecast | input | ✅ | `g_sb_planner` | 6 |
| 10 | Optional: price | input | ✅ | `g_sb_price` | none |
| 11 | Outside factors | input | ✅ | `g_sb_factors` | 7, 10 |
| 12 | Public holidays | input | ✅ | `g_sb_holidays` | 7 |
| 13 | One data point per… (frequency) | input | ✅ | `g_sb_freq` | 13 (13.1) |
| 14 | Combine values by | input | ✅ | `g_sb_agg` | none |
| 15 | Fill missing time steps by | input | ➖ | `g_sb_fill` | 13 (13.7) |
| 16 | Season length + cycles found | input | ✅ | `g_sb_season` | 2, 3 |
| 17 | History used (recent window) + tip to go coarser | input | ✅ | `g_sb_window` | 13 (13.6) |
| 18 | Series picker above the tabs | input | ➖ | `g_start_series_pick` | none |

### 2.2 Data analysis tab (24)

| # | Element on screen | Type | Tip today | Proposed key | FPP |
|---|---|---|---|---|---|
| 19 | Key findings | block | ➖ | `g_an_findings` | 4 |
| 20 | Data quality checks (traffic lights, see data, CSV) | block | ➖ | `g_an_quality` | 13 (13.7) |
| 21 | Data points, average, minimum, maximum | metric | ➖ | `g_an_kpis` | none |
| 22 | Growth (vs last year, or trend) | metric | ✅ | `g_an_growth` | 4 |
| 23 | Line chart + moving average switch and slider | chart | ➖ | `g_an_line` | 2 |
| 24 | Years compared | chart | ➖ | `g_an_years` | 2 |
| 25 | Calendar heatmap | chart | ➖ | `g_an_calendar` | 2 |
| 26 | Distribution | chart | ➖ | `g_an_distribution` | 2 |
| 27 | Growth chart | chart | ➖ | `g_an_growth_chart` | 2 |
| 28 | Trend strength, season strength | metric | ➖ | `g_an_strength` | 4 |
| 29 | Cycles found | metric | ➖ | `g_an_cycles` | 2, 12 |
| 30 | Average seasonal pattern (profile) | chart | ➖ | `g_an_profile` | 2 |
| 31 | Trend / season / noise split (STL) | chart | ➖ | `g_an_decomposition` | 3 |
| 32 | Expert view: stationarity test | block | ➖ | `g_an_stationarity` | 9 |
| 33 | Expert view: ACF and PACF | chart | ➖ | `g_an_acf` | 2, 9 |
| 34 | Demand type | metric | ✅ | `g_an_demand_type` | 13 (13.2) |
| 35 | Benchmark error (forecastability) | metric | ✅ | `g_an_benchmark` | 5 |
| 36 | Benchmark bias | metric | ✅ | `g_an_bench_bias` | 5 |
| 37 | Event uplift (promotions, holidays) | metric | ✅ | `g_an_uplift` | 7 |
| 38 | Correlation with numeric factors | chart | ➖ | `g_an_correlation` | 7 |
| 39 | All series: overview table | table | ➖ | `g_an_series_table` | 4 |
| 40 | All series: Pareto | chart | ➖ | `g_an_pareto` | none |
| 41 | All series: compare + normalise | chart | ✅ | `g_an_compare` | 2 |
| 42 | All series: similarity heatmap | chart | ➖ | `g_an_similarity` | 4 |

### 2.3 Anomalies tab (7)

| # | Element on screen | Type | Tip today | Proposed key | FPP |
|---|---|---|---|---|---|
| 43 | Sensitivity | input | ➖ | `g_anom_sensitivity` | 13 (13.7) |
| 44 | Anomalies found / share (daily and up) | metric | ➖ | `g_anom_counts` | 13 (13.7) |
| 45 | Events, unusual hours, share (hourly) + weekly rhythm note | metric | ✅ | `g_anom_events` | 13 (13.1, 13.7) |
| 46 | Chart: actual, expected, markers, out of stock, change lines | chart | ➖ | `g_anom_chart` | 13 (13.7) |
| 47 | Anomaly table (dates or events) | table | ➖ | `g_anom_table` | none |
| 48 | Lasting changes (incl. "not checked on hourly data") | block | ➖ | `g_anom_lasting` | none found |
| 49 | Holiday column in the tables | table | ➖ | `g_anom_holiday` | 7 |

### 2.4 Forecast tab (19)

| # | Element on screen | Type | Tip today | Proposed key | FPP |
|---|---|---|---|---|---|
| 50 | Notes from the analysis (quality, season, factors) | block | ➖ | `g_fc_context` | none |
| 51 | How far ahead (horizon) | input | ✅ | `g_fc_horizon` | 5 |
| 52 | Uncertainty level (80 / 90 / 95%) | input | ✅ | `g_fc_level` | 5 |
| 53 | Models to test | input | ✅ | `g_fc_models` | 5 |
| 54 | Ignore anomalies when forecasting | input | ✅ | `g_fc_clean` | 13 (13.7) |
| 55 | Step 1: verdict vs benchmark | block | ➖ | `g_fc_verdict` | 5 |
| 56 | Accuracy table (error %, bias %) | table | ➖ | `g_fc_scores` | 5 |
| 57 | More scores (MAE, RMSE, MAPE) | table | ➖ | `g_fc_more_scores` | 5 |
| 58 | The 3 rolling tests chart | chart | ➖ | `g_fc_backtest` | 5 |
| 59 | Error by step ahead | chart | ➖ | `g_fc_by_step` | 5 |
| 60 | Band check (real values inside the band) | metric | ➖ | `g_fc_band_check` | 5 |
| 61 | Your forecast vs the app (FVA) | metric | ✅ | `g_fc_planner` | 6 |
| 62 | Effect of outside factors | metric | ➖ | `g_fc_drivers` | 7, 10 |
| 63 | Step 2: model to show | input | ➖ | `g_fc_show_model` | none |
| 64 | Forecast chart with uncertainty band | chart | ➖ | `g_fc_chart` | 5 |
| 65 | Next, last, total, average | metric | ➖ | `g_fc_kpis` | none |
| 66 | See the numbers (table) | table | ➖ | `g_fc_table` | none |
| 67 | Excel report download | block | ➖ | `g_fc_report` | none |
| 68 | Messages: too short, model failed, little history | block | ➖ | `g_fc_messages` | 13 (13.6) |

### 2.5 All series tab (8)

| # | Element on screen | Type | Tip today | Proposed key | FPP |
|---|---|---|---|---|---|
| 69 | Settings: horizon, models, run button | input | ✅ | `g_all_settings` | none |
| 70 | One global LightGBM model | input | ✅ | `g_all_global` | none (MMTSF / DFBP) |
| 71 | Add a Total series | input | ✅ | `g_all_total` | 11 |
| 72 | Portfolio KPIs (error, bias, FVA, value, next) | metric | ✅ | `g_all_kpis` | 5, 11 |
| 73 | Series table (class, best model, FVA) | table | ✅ | `g_all_table` | none |
| 74 | ABC-XYZ grid | table | ➖ | `g_all_abc` | none (DFBP) |
| 75 | Next period vs last year chart | chart | ➖ | `g_all_change` | none |
| 76 | All forecasts chart + CSV download | chart | ➖ | `g_all_forecasts` | none |

### 2.6 Models (11 models in 6 entries) and theory only (2), plus shared basics (proposal)

| # | Entry | Kind | Proposed key | FPP |
|---|---|---|---|---|
| 77 | Moving average (benchmark), seasonal naive | in_tool | `g_model_baselines` | 5 |
| 78 | Exponential smoothing (ETS), Theta, CES | in_tool | `g_model_ets` | 8 |
| 79 | ARIMA (with outside factors) | in_tool | `g_model_arima` | 9, 10 |
| 80 | MSTL (several cycles) | in_tool | `g_model_mstl` | 12 |
| 81 | Croston (many zeros) | in_tool | `g_model_croston` | 13 (13.2) |
| 82 | Regression, LightGBM, combination of top 3 | in_tool | `g_model_regression`, `g_model_lgbm`, `g_model_combo` | 7, none, 13 (13.4) |
| 83 | Neural networks | theory_only | `g_theory_neural` | 14 |
| 84 | Foundation (pretrained) models | theory_only | `g_theory_foundation` | 15 |

Not counted: footer, Guide and Method tabs (they host the guide), temporary messages like "press the button".
Proposal: a few `g_basics_*` entries (what a time series is, trend, seasonality, error) that the others link to.

## 3. Check of table 0.1 (what already exists)

| Element | Document says | Code says | Verdict |
|---|---|---|---|
| Bilingual texts | 476 keys in `i18n.py` | 476 | ✅ |
| Guide tab | `HELP` text | Yes: 3 short sections (how to use, optional columns, tips) | ✅ (it's short: about 1,900 characters) |
| Method tab | `METHOD`, 8 sections | 8 sections | ✅ but see contradiction 1 |
| Short tips | 36 `help=` | 36 | ✅ (they cover 28 of the 76 on-screen entries above; 48 have no tip) |
| Ensembling | "Combination of top 3" | Average of the 3 best models by test error | ✅ |
| Light theme, dark blue | `.streamlit/config.toml` | `primaryColor #1f4e79`, light base | ✅ (no font set) |
| Engine without Streamlit | `core.py` | No `streamlit` import in `core.py` | ✅ |

## 4. Check of table 5.1 (third book vs tool)

Chapter numbers and titles: ✅ all 15 match the online contents page (consulted 22 Dec 2026).

| Ch. | Correction or addition |
|---|---|
| 2 | Also on screen: growth chart, seasonal profile, Pareto, compare all, similarity heatmap, correlation chart |
| 4 | Also: stationarity test (expert view) and a forecastability score from the benchmark error |
| 5 | Benchmark is the **moving average** (best of a few kinds); seasonal naive is also a model. Bands come from the real test errors: ✅ |
| 7 | Also: event uplift and correlation in the Drivers block |
| 9 | AutoARIMA ✅, but unticked by default on hourly data (decision 50) |
| 10 | ✅ ARIMA gets outside factors; Regression and LightGBM use them too |
| 11 | ✅ Total only, no reconciliation found |
| 12 | ✅ MSTL; Prophet excluded in the plan (heavy install, slow); VAR and bagging not found |
| 13 | Section list read: 13.1 sub-daily data (hourly window, weekly rhythm), 13.2 counts (Croston), 13.3 limits (no negative forecasts), 13.4 combinations, 13.6 very long series (recent window), 13.7 outliers and missing values: all present. 13.5 backcasting: absent |
| LightGBM | ✅ not in the FPP chapters by title; keep MMTSF ch.8 and DFBP ch.15 as its sources (to verify on the PC) |

## 5. Contradictions and gaps

1. **Method tab is out of date (rule "no feature without explanation" already broken).** Section 7 doesn't
   mention three things shipped on 21 and 22 Dec: hourly events, the weekly rhythm for hourly anomalies, and no
   lasting changes on hourly data. Small fix, both languages.
2. **`i18n.py` format vs the guide fields.** `i18n.py` holds `(English, Italian)` pairs; a guide entry needs 7
   fields (key, title, base, deep, source, source status, kind). The document allows a dedicated file "with the
   same schema". `CLAUDE.md` says every text lives in `i18n.py`, so that rule would need a one-line update.
3. **Commit.** The document read `3b42ad2`; `main` is now `58d2d69`. The 4 newer commits touch only the Excel
   report and the plan: no effect on this inventory.
4. **Two books not in the cloud.** Every DFBP and MMTSF reference written from a cloud session stays yellow.
   The document says so (0.2); in practice the green check for those two books is PC work.
5. **CSV column names.** The document proposes Italian names (`articolo`, `sito`…); today's CSV and code use
   English (`series`, `date`, `forecast`…). Proposal: English names, Italian only in the guide.
6. **`CLAUDE.md` says data is "daily to monthly"**, but the app now handles hourly data. Not in the document,
   but the guide should cover hourly too.
7. **"Theory only" entries could cite more than FPP.** MMTSF ch.9 to 11 also cover neural networks,
   Transformers and foundation models (to verify on the PC).

## 6. Section 11.3: the data contract (CSV)

### 6.1 Table 11.2, checked

| Field | Document says today | Code says | Verdict |
|---|---|---|---|
| item (`articolo`) | Mixed into the series name | The series name is whatever the user's series column holds; no separate item field | Correction: not "mixed", simply **one** name field |
| site (`sito`) | Missing | Missing | ✅ |
| period | Present | `date` | ✅ |
| granularity | Missing | Missing from CSV, but the app knows it | ✅ |
| quantity | Present | `forecast` | ✅ |
| unit of measure | Missing | Missing; the app doesn't know it (would need a new input) | ✅ |
| lower / upper | Present | `lower`, `upper` | ✅ |
| interval level | Missing | Missing; "All series" **always uses 95%**, while the Forecast tab lets the user pick 80/90/95 | ✅ + note |
| model | Missing in the CSV | Missing in the CSV, but known (it's in the table and Excel) | ✅ |
| forecast version | Missing | Missing | ✅ |

Two more facts: the **Total** series is left out of the CSV, and the CSV only exists in the All series tab
(the single-series Forecast tab has the Excel report, not this CSV).

### 6.2 Cost estimate

| Part | Fields | Cost |
|---|---|---|
| Things the app already knows | granularity, interval level, model, version (run date and time + short id) | **Low**: about 10 lines in `app.py`, no new screen element |
| Things the user must tell the app | item and site (from one or two optional columns), unit of measure | **Medium**: new optional sidebar inputs, texts in both languages, guide entries, tests |
| **Total** | | **Medium**, or **low** if the first part is done alone |
