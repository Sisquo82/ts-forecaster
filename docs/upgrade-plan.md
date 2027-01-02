# Upgrade plan: book-based methodology (from the 19 Dec 2026 interview)

Findings behind this plan: [book-review.md](book-review.md).
[DFBP] = Vandeput, *Demand Forecasting Best Practices* · [MMTSF] = Manokhin, *Mastering Modern Time Series Forecasting*.

## Decisions (28 interview answers)

**Accuracy scores**
1. Main accuracy figure: **MAE%** (total error ÷ total sales). MAPE stays as a secondary "expert" column. [DFBP ch.8–9]
2. **Bias** is shown in plain words, e.g. "Forecasts ran 3% too high", with an amber warning beyond ±5%. [DFBP ch.9]
3. The best model is picked on **MAE + |Bias|**. [DFBP ch.9]
4. RMSE moves into an expandable "more scores" section.

**Benchmark**

5. The benchmark is a **seasonal moving average**. The books disagree here, and DFBP's choice wins. [DFBP ch.10]
6. The verdict is a **badge + sentence**, e.g. "32% fewer errors than a simple average" (Forecast Value Added). [DFBP ch.12, MMTSF ch.3.2]
7. If no model beats the benchmark, the app **uses the benchmark** and says so. [DFBP ch.10]
8. **Moving average is added as a 5th model.** Seasonal Naive stays.

**Testing**

9. **Rolling-origin testing with 3 windows.** [MMTSF ch.6.5]
10. Up to 30+ seconds of waiting is OK, with a progress bar.
11. A chart of **error by steps ahead**. [DFBP ch.6, MMTSF ch.3.7]
12. A **band check**: "x% of real values fell inside the band". [MMTSF ch.3.8]

**All series (portfolio)**

13. Portfolio total is **weighted by volume**, or by **value** if the user picks an optional price/margin column. [DFBP ch.11]
14. **ABC-XYZ grid**: ABC by forecast value, XYZ by benchmark error (not CoV). [DFBP ch.13]
15. Built for **10–50 series**: fast models are the default in All series, ARIMA is optional.
16. An extra **"Total"** series. [DFBP ch.5]

**Data and business context**

17. Data is mostly regular with **some zeros**, and zero-sale periods are handled safely. No specialist models.
18. Optional **"out of stock" column**: those periods are treated as missing and filled, and greyed out on charts. [DFBP ch.3]
19. **Smart default horizon** per frequency, plus a tooltip on lead time and review period. [DFBP ch.6]
20. Tested on daily, weekly, monthly and quarterly/yearly data.

**Anomalies, explanations, report**

21. **Lasting shifts** (changepoints) are detected with a light method and no new heavy library. [MMTSF ch.6.4]
22. Optional **"ignore flagged anomalies when forecasting"** toggle, off by default.
23. Optional **"my forecast" column**, with Forecast Value Added versus the planner. [DFBP ch.12, 16]
24. Tooltips, a rewritten Guide **and a new "Method" page**, in EN and IT.
25. The Excel report gets **all the new KPIs**.
26. A **short credit** to both books in the Guide/Method page, with no quoted text.
27. **Richer sample**: same 3 shops plus price, a few stock-out days, a planner forecast and one lasting shift.
28. Delivered in **2 phases**, with a check after each.

## Model line-up: "every applicable model" (added after the first interview)
Free Streamlit Cloud: 690 MB memory guaranteed (up to 2.7 GB), up to 2 CPU cores, sleeps after 12 hours without visitors.
Tested on this PC with the sample (Milano, daily, 4-week forecast): peak memory ~216 MB.

29. **Engine:** switch to the **statsforecast** library (~10 MB install).
    It provides AutoETS, AutoARIMA, AutoTheta, AutoCES, MSTL and Croston.
    The hand-built ETS and ARIMA are retired; **Regression** stays, because it explains factor effects.
30. **Model picking:** all applicable models run automatically. Experts can untick some under "Advanced".
31. **Ensemble:** "Combination of top 3" is added as a candidate. It only wins if it scores best in rolling tests. [MMTSF ch.1]
32. **LightGBM:** arrives in Phase 2 as a global model across all series, and also per series. [MMTSF ch.8, DFBP ch.15]

| Model | Runs when | Time on test | MAE% on test |
|---|---|---|---|
| Moving average, seasonal moving average (benchmark), seasonal naive | always | instant | 15.9 (seasonal MA) |
| AutoETS, AutoTheta, AutoCES | always; seasonal form only with ≥ 2 seasons | ≤ 0.3 s | 12.9 / 12.1 / 13.2 |
| AutoARIMA (with factors) | always | 2.1 s | 17.5 |
| Regression (trend + season + factors) | always | fast | (current model) |
| MSTL (weekly + yearly seasons) | daily/hourly data with ≥ 2 years | 0.25 s | 14.3 |
| Croston family | intermittent series (many zeros) | instant | n/a |
| LightGBM (Phase 2) | enough history; best across many series | 0.1 s | 16.7 (single series) |
| Combination of top 3 | always, ≥ 3 models succeeded | free | – |

- **Uncertainty bands:** built from each model's own rolling-test errors (conformal), so every model,
  including ML and the ensemble, gets an honest band of the same kind. [MMTSF ch.4–5]
- **Not included:**
  - Prophet: heavy install, slow.
  - TBATS: slow.
  - scikit-learn: **blocked by Smart App Control on this PC**.
  - Deep learning / foundation models: too heavy for free hosting (CLAUDE.md rule).
- **Using Streamlit's free tier fully:**
  - cache every result;
  - `st.fragment` so a slider doesn't rerun all models;
  - `st.status` progress panel;
  - parallel runs on the 2 cores;
  - pinned versions in `requirements.txt` (the docs recommend this).
- **All series speed:** AutoARIMA is optional there, since it's the slow one.
  The fast set takes about 1–2 s per series, so 50 series take 1–2 minutes with a progress bar.

## EDA module: "Data analysis" (third interview)
Basis in the books:
- a data-quality step before modelling [MMTSF ch.6.2];
- forecastability measured with a benchmark's error [DFBP ch.10] plus the ADI-CV demand class [MMTSF ch.2.4.1];
- seasonality detection [MMTSF ch.8.5];
- demand drivers [MMTSF ch.7, DFBP ch.15];
- "look at the data first" as a step of model building [DFBP ch.14–15].

33. **One "Data analysis" tab** replaces Explore and Patterns. Its sections fold open and shut:
    Findings → Quality → Overview → Patterns → Forecastability → Drivers → All series.
34. **Quality card** (green/amber/red lights):
    - gaps and missing or irregular dates;
    - duplicates and bad values (text, negatives);
    - zeros and long zero runs (possible stock-outs [DFBP ch.3]);
    - whether the history is long enough for each seasonal pattern.
35. **Forecastability:** the error of the simple benchmark (seasonal moving average),
    plus the demand class: smooth / erratic / intermittent / lumpy.
    The coefficient of variation is not used on its own [DFBP ch.10].
36. **Automatic findings:** 3–5 plain-language sentences at the top. They also go into the report.
37. **New charts:** year-over-year overlay, calendar heatmap, distribution (histogram + box plot by month or weekday),
    rolling year-on-year growth. These add to the existing moving-average, decomposition, seasonal-profile and ACF/PACF charts.
38. **Drivers:**
    - promo and holiday uplift compared with similar ordinary days, e.g. "promo days +24%";
    - correlations with each factor;
    - a price-vs-sales scatter.
39. **Across series:**
    - overview table: size, growth, seasonality, demand class, quality light;
    - Pareto share of total (it feeds ABC in Phase 2);
    - a similarity heatmap showing which series move together.
40. **Plain words first.** Technical tests (ADF, ACF/PACF, p-values) move into an "expert details" expander.
41. **EDA feeds the forecast,** with visible notes the user can override:
    - the detected season sets the models' season;
    - the demand class switches Croston on;
    - a short history disables yearly patterns;
    - quality issues show a warning on the Forecast tab.
42. **Season length is detected** from the data (autocorrelation/periodogram) and suggested,
    pre-filling the "Time settings" field. [MMTSF ch.8.5]
43. A **"Data analysis" sheet** in the Excel report, placed right after Summary.
44. **EDA is built first, in Phase 1,** because it comes first in the user journey and feeds the models.

## Big files: speed (21 Dec 2026, after a 12 MB hourly test file)
Timing on the PJM hourly file (121,000 points for one region): anomalies 130 s, data analysis 22 s,
trend/season chart 22 s. The cause was the number of points per series, not the host.

45. **Recent window** for long histories: hourly keeps the last 2 years, daily the last 5; coarser data is kept whole.
    Analysis, anomalies and models use the window; the overview charts, data checks and lasting changes use the
    whole file. The sidebar shows the choice (incl. "all the history") only when it makes a difference. [MMTSF ch.6]
46. **Anomalies and the trend/season chart** use the same recent window.
47. **Tip** to use a coarser level (hourly to daily, daily to weekly) for long detailed files; the user decides. [DFBP ch.5]
48. **Fast chart drawing** (WebGL) for lines over 5,000 points.
49. **Classic models on hourly data learn from the last 8 weeks** (ETS, Theta, CES, ARIMA, MSTL). On the live app,
    with 17,500 hourly points, ETS took over a minute and Theta over 2½ minutes. LightGBM and Regression keep the
    whole window. [MMTSF ch.5: exponential smoothing weighs recent data most]
50. **ARIMA unticked by default for hourly data** (users can add it under Advanced). Even on 8 weeks it took
    3 minutes on the live app and scored 7.1% vs 4.3–5.1% for the top models.

Also: on series over 5,000 points the trend/season split smooths every few points (as R's `stl()` does by
default). Result on the hourly window: anomalies 19.5 s → 4.6 s, nearly the same points flagged.

## Hourly data polish (21 Dec 2026)
At medium sensitivity the PJM file flagged 243 single hours in 2 years, mostly runs of back-to-back hours.

51. **Hours read as clock times**: "19:00", and "highest **at** 19:00" ("alle 19:00"), in findings, the seasonal
    profile and the report. Weekdays and months keep their wording.
52. **Hourly anomalies are grouped into events**: flagged hours at most 3 hours apart, all spikes or all drops,
    form one event (start, end, hours, peak). Detection itself is unchanged; the chart still marks each hour.
    The Excel report lists the same events. Daily, weekly and monthly data keep one row per date.
53. *(Replaced by 56.)* **Lasting changes on hourly data compare with 364 days earlier** (same weekday, same hour), as daily data
    already did. The "did it stay?" check also subtracts the same months one year earlier, on hourly data only,
    so a summer-to-winter swing isn't mistaken for "the change didn't last". [MMTSF ch.6.4]
54. **Excel dates keep their time on hourly data** (`yyyy-mm-dd hh:mm`): before, every hour of a day showed the same date.

55. **Hourly anomaly checks use the weekly rhythm** (168 hours, which holds the daily one), not just the daily one.
    On the live app, AEP at Medium still gave 75 events, mostly short "drops". Tested on the public PJM file
    (all 12 regions): 165 of AEP's 191 flagged drop hours fell on weekends, mostly 07:00 to 09:00. The check expected
    the weekday morning rush every day. With the weekly rhythm, at the same thresholds: AEP 75 → 10 events
    (243 → 63 hours), typical region 80 → 12. The remaining events in the busiest regions (COMED, NI, FE) are
    summer heat episodes. A stricter threshold was considered first and dropped: it hid the symptom, not the cause.
    Applies when the season is the default 24 hours and there are 4+ weeks of history; a hand-set season is kept.
    The 3-hour grouping rule stays (each hot afternoon keeps its own peak).

56. **No lasting changes on hourly data** (a note explains why and points to Time settings). On the real PJM
    file, both the old and the decision-53 version listed ~3 "changes" in every region: long weather spells, not
    a new normal. Longer windows and daily totals did no better. The hourly-only code from 53 was removed.
57. **Excel report fixes** (found by opening the reports in LibreOffice, then confirmed by the user in Excel):
    hourly forecast chart uses a plain time axis (the date axis stacked 24 hours on one spot and drew vertical
    bars); series names stored as text; Summary column A fits the longest label (Italian ones were cut).
    Follow-up after the user opened the hourly report in Excel: the chart was missing (an axis link Excel
    rejects), then drawn as bars (Excel picks a date axis by itself for date labels), then the legend covered
    the dates. All three fixed and confirmed in Excel. Lesson: test report charts in real Excel, not LibreOffice.

**Fixed in decision 111: "mirror" lasting changes on daily data.** Near the start of a series, the check compares
each date with the same date one year *later*. A real change then also shows up a year early, the other way
round (test: a planted +25% on 1 Sep 2017 was reported as -23.7% on 31 Aug 2016, on daily totals). Strong yearly
cycles (energy, tourism) are most affected; the sample passes. To fix on the PC, checked against MMTSF ch.6.

Known limit: the % shown for a lasting change is the raw jump, seasonal movement included (on a made-up test
with a planted +25% change at the start of September, it showed +15.9%). Daily data behaves the same way.

## Teaching guide and theme (22-23 Dec 2026, handoff "guida didattica e tema")
58. **Theme**: teal accent `#2a9d8f`, Inter font served with the app (no outside calls), few chart colors with one
    meaning each (blue history, teal chosen forecast, greys the rest, red alerts). Emojis kept in tabs and menus.
59. **Dark theme (navy)**, following the visitor's device, with a light/dark button in the top bar. Streamlit can't
    switch themes from Python, so the button presses Streamlit's own theme buttons (no reload, nothing lost).
    History color moved to a mid blue `#3b6ea5` to read on both backgrounds.
60. **Guide texts live in `guide.py`** (one entry per screen element: kind, title, what / how / why, deep layer,
    sources with green / yellow / red status and consultation date). Labels around the entries stay in `i18n.py`.
61. **Opening an entry: a "📖 Guide" button** next to the element, opening a pop-up panel (`st.popover`) with the
    base layer and a "Want to go deeper?" fold-out. Kept distinct from the (?) one-line tooltips.
62. **Pilot entry: the ACF/PACF chart** (the hardest idea for a beginner). Checked online against FPP 2.8, 2.9 and
    9.5 (green); MMTSF ch.4 yellow (book not in the cloud). The entry warns that textbooks read these charts on
    differenced data to tune ARIMA by hand, while the app shows the raw series to reveal trend and rhythm.
    The pilot will be read by someone without a statistics background before more entries are written.

63. **Every guide entry opens with "In short"**: one or two sentences, TL;DR + plain words, shown first.

### FPP chapter 2, Time series graphics (read online 23 Dec 2026)
Already in the tool: time plot, year over year (seasonal plot), seasonal profile, calendar, distribution, scatter
+ correlation for numeric factors (with the chart, as 2.6 advises), similarity between series, ACF/PACF with the
±1.96/√T band (2.8, 2.9), automatic season length (2.1).
64. **Seasonal subseries plot (2.5): guide only.** Explained in the "Year over year" entry; no new chart.
65. **Lag plots (2.7): guide only.** Added to the ACF entry's deeper layer ("the picture behind each bar").
66. **Several seasons at once (2.4): guide only.** The profile follows the sidebar's season length; the guide says
    so and how to switch.
67. **"Cycle" renamed "season" on screen** (both languages, about 25 texts). FPP 2.3: a cycle has no fixed length;
    the tool's "cycles" were fixed seasons. Text only. Also fixes "stagionalità giornaliero" (now "giornaliera").

To write in Phase 4 (from chapter 2): the "Year over year" entry must mention subseries plots (64); the "Average
seasonal pattern" entry must explain the season-length switch (66); the "Correlation" entry must warn that
correlation only sees straight-line links, so look at the chart too (2.6).

### FPP chapter 3, Time series decomposition (read online 23 Dec 2026)
Already in the tool, as the chapter recommends: robust STL (3.6) rather than classical decomposition (3.4); a centred
moving average on the Overview chart (3.3); anomaly checks on logged data when all values are positive, the
multiplicative route the chapter suggests for STL (3.6); several seasons through MSTL (3.6, 3.8).
68. **Seasonally adjusted data (3.2): guide only.** The decomposition entry explains it and why the trend panel
    answers the same question ("real growth, or just the season?").
69. **Trading-day adjustment (3.1): guide only for now.** Candidate feature for monthly/weekly data (working days from
    the holiday calendar already in the app), to revisit after Phase 4.
70. **Decomposition chart stays additive** (raw data), so the trend/season strength numbers don't change. The guide
    explains additive vs multiplicative and when each fits; it notes that the anomaly check already uses logs.
71. **Theory-only entries**: inflation and population adjustments and Box-Cox (3.1), classical decomposition (3.4),
    X-11 and SEATS (3.5: monthly/quarterly only, need extra software).

To write in Phase 4 (from chapter 3): decomposition entry (68, 70); trading days in the Time settings entry (69);
the Overview moving-average entry says that a window equal to the season length removes the seasonal wiggle, and that
for an even season (12 months) the book uses a "2×12" average (3.3), which the tool doesn't; the three theory-only
entries (71).

### Automated tests and a parsing fix (23 Dec 2026)
72. **Numbers are read per column, not per value** (`core.to_number`). Found by the brute-force tests: Italian whole
    numbers were misread (1.200 → 1.2, 1,000× too small; 10.000.000 → empty). The column now decides the decimal
    mark: a value with both separators, two thousand groups, or a non-3-digit tail settles it. When EVERY value
    looks like 1.200 (one separator + exactly 3 digits), it is read as thousands (business volumes); accepted
    trade-off: a column of 3-decimal rates (1.085, 1.092) would read as 1085, 1092. A leading 0 or 4+ digits
    before the separator still mean decimals. Still open: very short daily files (days 1-12 only) read as monthly.

### FPP chapter 4, Time series features (read online 23 Dec 2026)
Already in the tool: simple statistics and the five-number spread (4.1: Overview metrics, distribution box), trend
and seasonality strength with exactly the book's formulas (4.3, `core.strengths`), peak and trough positions (4.3:
highest/lowest weekday or month in Key findings), a per-series feature table (4.5: All series overview).
73. **Series map added** (4.3, 4.5): Data analysis → All series, one dot per series by trend strength (across) and
    seasonality strength (up), names on the dots up to 25 series. No new maths: the same scores as Patterns and the
    table. Shipped with its guide entry `g_an_series_map` (both sources green).
74. **Spectral entropy (4.4): guide only.** The Forecastability entry mentions it and why the app shows the
    benchmark error instead [DFBP ch.10].
75. **Theory only**: ACF of the differenced series (4.2, into the ACF entry's "limit" paragraph), Hurst coefficient
    (4.4), principal components of many features (4.5). White-noise tests (Ljung-Box) wait for chapter 5.

### FPP chapter 5, The forecaster's toolbox (read online 23 Dec 2026)
Already in the tool: a benchmark every model must beat (5.2; a tuned moving average, plus Seasonal Naive as a model),
rolling tests on several hidden blocks, i.e. time series cross-validation (5.10), MAE, RMSE, MAPE (5.8), bias,
error by step ahead, bands built from the real test errors, i.e. conformal-style intervals (5.5), with an honest
coverage check (each block judged by a band built without it), no negative forecasts for sales.
76. **Residual checks / Ljung-Box (5.4): guide only.** Explained, with why the app judges models by test errors
    (it also works for LightGBM, which gives no residual series).
77. **MASE and Winkler added** to "More scores (for experts)" (5.8, 5.9): MASE = MAE ÷ the typical season-to-season
    change in the history before the tests; Winkler = band width + 2/(1-level) × misses, on the same honest bands
    as the coverage check. Hand-computed unit tests in `tests/test_scores.py`. Golden file refreshed on purpose:
    only these two columns are new, every other number identical. Guide entry `g_fc_more_scores`. The Excel report
    is unchanged (it doesn't list these scores).
78. **Mean, naive and drift benchmarks (5.2): guide only.** The book's benchmark is naive/seasonal naive; the app
    uses a tuned moving average (a slightly tougher bar). To check against DFBP ch.10 on the PC. **Theory only**:
    bootstrapped intervals (5.5), bias adjustment after transformations (5.6), quantile score and CRPS (5.9).

### FPP chapter 6, Judgmental forecasts (read online 23 Dec 2026)
Already in the tool: the planner's own forecast ("my forecast" column) is graded against the model on the same test
periods (6.2 "systematically evaluate forecasts"), with its bias shown (6.1: human forecasts lean).
79. **"Where does your judgment help?"** (6.7): under "Your forecast vs the app", value added split into ordinary
    and event periods (event = any 0/1-type factor above 0: promotions, holidays; numeric factors don't count).
    Shown with 5+ test periods of each kind. Engine in `core.event_days` / `core.judgment_split`, hand-computed
    tests in `tests/test_judgment.py`. Sample: the model wins on ordinary days, the planner on event days (Milano,
    Roma), as the chapter predicts. Golden file refreshed: only the two new metrics added. Guide entry `g_fc_planner`.
80. **Theory only**: Delphi panels (6.3), forecasting by analogy (6.4), scenarios (6.5), new-product methods (6.6).

### FPP chapter 7, Time series regression models (read online 23 Dec 2026)
Already in the tool (Regression model, `core._design`): linear trend (7.4), one 0/1 column per season position
minus one, avoiding the "dummy variable trap" (7.4), sine/cosine (Fourier) terms for long seasons and the yearly
shape (7.4), holidays and user columns as predictors, future factor values taken from the file (ex-ante, 7.6),
model choice by test errors rather than R² (7.5), factor effects shown in "What drives the numbers".
81. **Lasting change as a before/after predictor (7.4 intervention variables): tried and dropped.** Experiment on
    23 Dec 2026 (scratch copy, Torino): Regression error got WORSE (12.3% -> 14.1%, bias -9.0 -> -13.1), ARIMA
    slightly worse (8.5 -> 8.8), LightGBM better (7.7 -> 7.1, bias -2.0 -> -0.5); Milano/Roma unchanged (no change
    found). Agreed rule was "keep only if Regression improves", so nothing shipped. Revisit with a real client file
    that has lasting changes (more than one series to judge).
82. **Lagged promotion effects (7.4 distributed lags): guide only, candidate** to test on a real file with promotions.
83. **"What if" scenarios (7.6): candidate for later**, a strong portfolio feature to interview about after Phase 4.
84. **Guide only**: correlation is not causation and correlated factors (7.8) in the "What drives the numbers" entry;
    spurious regression on trending data (7.3); why R² is not used to pick models (7.5); residual checks (see 76).
    Theory only: AIC/AICc/BIC, best-subset and stepwise selection (7.5), matrix formulation (7.9).

### FPP chapter 8, Exponential smoothing (read online 24 Dec 2026)
Already in the tool: AutoETS tries the book's whole family (8.4: no/straight/damped trend, no/additive/multiplicative
season, additive/multiplicative errors) and picks by AICc (8.6); Holt-Winters with daily data and a weekly season
(8.3) is the typical pick on the sample, ETS(M,N,M). Long seasons are left out of ETS (over 24 steps).
85. **ETS label in plain words**: "ETS(M,N,M): no trend, season grows with the level" (both languages, helper
    `ets_words` in app.py, texts `ets_t_*` / `ets_s_*`). Golden refreshed: only that Settings text changed. Guide
    entry `g_model_ets` (FPP 8.1, 8.2, 8.4, 8.6 green), button in "Advanced: choose the models".
86. **Theory only**: the state-space equations and ETS prediction-interval formulas (8.5, 8.7; the app builds its
    bands from test errors instead), parameter optimisation details (8.1).

### FPP chapter 9, ARIMA models (read online 24 Dec 2026)
Already in the tool: AutoARIMA with the Hyndman-Khandakar stepwise search and AICc (9.7), seasonal ARIMA (9.9, seasons
up to 24 steps, 3 full seasons needed), factors as regressors (ch.10), ARIMA vs ETS decided by test errors (9.10).
87. **Stationarity messages reworded** (book vs app: FPP 9.1 says trend OR seasonality means non-stationary; the ADF
    test only checks for a wandering level). Now "No wandering level ... seasonal ups and downs can still be there"
    / "Wandering level ... not stationary". Test and p-value unchanged; numbers identical.
88. **ARIMA label: guide only** (no plain words on screen). Entry `g_model_arima` decodes (p,d,q)(P,D,Q)[m]; model guide
    buttons now carry the model's name ("📖 Guide · ETS", "📖 Guide · ARIMA").
89. **Theory only**: picking orders by hand from ACF/PACF (9.5, 9.9), KPSS (book) vs ADF (app) unit-root tests, both
    valid and can disagree (9.1), backshift notation (9.2), characteristic roots (9.7), ARIMA interval formulas (9.8).

### FPP chapter 10, Dynamic regression models (read online 24 Dec 2026)
Already in the tool: regression with ARIMA errors when factors are given (10.1-10.3: the app's ARIMA with
your columns and holidays), future factor values from the file.
90. **Yearly shape in ARIMA ("dynamic harmonic regression", 10.5): tried and KEPT.** Daily data with 1+ year of
    history: 4 sine/cosine pairs over the day of the year as extra inputs (`core.yearly_waves`). Experiment on 24 Dec
    2026, all 3 shops: Milano ARIMA 9.18% -> 8.20% (bias -7.5 -> -1.3), Roma 8.35 -> 7.07 (now Roma's best model,
    bias -6.9 -> -1.1), Torino 8.47 -> 8.58 (slightly worse); faster (13 s vs 19 s). Label shows "+ yearly shape".
    First try used a 2-year threshold: the waves never reached the rolling tests (see 91), so the threshold is 1 year.
    Golden refreshed on purpose. Because ARIMA now wins Roma, that screen's numbers get the ARIMA tolerance.
91. **Found, NOT fixed (rule 3): Regression's yearly shape has the same test/forecast mismatch.** It switches on at
    2 years of history (`m_regression`: `len(y) >= 2 * 365`). With exactly 2 years (the sample), the rolling tests
    run WITHOUT it (less history before each test block) but the final forecast WITH it, so the Regression shown is
    not the one that was tested. Fix candidate: the same 1-year threshold. **Fixed by decision 93.**
92. **Theory only**: stochastic vs deterministic trends (10.4), non-linear factor effects (10.3; LightGBM can learn
    them). Lagged predictors (10.6) stay a candidate under decision 82. Weekly data (yearly season ≈ 52) could get
    the same waves: candidate, not tested.

93. **Regression's yearly shape from 1 year of history (fixes 91).** Before/after on the sample: Milano 12.22% -> 7.04%
    (bias -11.2 -> -2.6), Roma 11.11 -> 7.02, Torino 12.31 -> 10.54. The tested model and the shown model are now the
    same. Side effect: "Combination of top 3" now wins on all three shops (5.9 / 6.0 / 6.7%). Since the Combination
    can contain ARIMA, every sample screen's forecast numbers now get the ARIMA tolerance in the golden test; the
    golden-related deliberate breaks are still caught. Golden refreshed on purpose.

94. **Golden test freezes ARIMA's settings** (tests only, the app is unchanged). After 93, GitHub showed Milano's
    "Value added" at +54.9% vs +58.3% here (same code): ARIMA's search picked other settings on another processor,
    and the winning Combination carried that into headline numbers. Now `make_golden.py` records the search's
    settings (`tests/arima_specs.json`) and the golden runs replay them; the other tests still run the real search.
    Proved by corrupting the stored settings on purpose: the golden test went red (Combination 5.9% -> 7.7%).

### FPP chapter 11, Hierarchical and grouped time series (read online 24 Dec 2026)
Before: the "Total" row in All series had its own model, so its forecast didn't equal the sum of the shops
(incoherent, 11.2-11.3; DFBP ch.7 "one-number forecast", yellow).
95. **Total = sum of the series ("bottom-up", 11.2): tried and KEPT.** Experiment on the hidden test blocks (24 Dec
    2026): bottom-up left the shops unchanged and cut the Total's error 6.13% -> 5.52%; the book's OLS reconciliation
    made every shop worse (7.68 -> 7.85, 8.25 -> 8.75, 8.04 -> 8.31), so it was rejected. Now `core.bottom_up` builds
    the Total from each series' final chosen model (after the global LightGBM step), when all share the Total's test
    blocks and horizon; otherwise the Total keeps its own model. Golden: only the Total row changed ("Sum of the
    series", 6.1% -> 5.2%), and its forecast equals the sum of the shops (46,011). Guide entry `g_all_total`.
96. **Theory only**: grouped and mixed hierarchies (11.1), top-down and middle-out (11.2), MinT (11.3), reconciled
    intervals (11.5). Multi-level hierarchies (shop × product) are a candidate for the future modules (handoff §11).

### FPP chapter 12, Advanced forecasting methods (read online 24 Dec 2026)
Already in the tool: MSTL for several seasons (12.1); dynamic harmonic regression with Fourier terms for the year
in ARIMA (12.1, decision 90) and in Regression; Prophet excluded earlier in the plan (heavy install, slow).
97. **Theory only**: bagging with bootstrapped series (12.4; multiplies run time per copy on the free cloud; the
    "Combination of top 3" is a cheaper relative), Prophet (12.2), vector autoregression VAR (12.3; the "all series
    together" LightGBM already learns across series; the statsmodels VAR import is the kind blocked on the PC).

### FPP chapter 13, Some practical forecasting issues (read online 24 Dec 2026)
Already in the tool: daily and hourly data with several seasons (13.1: MSTL, hourly weekly rhythm, recent window),
counts with many zeros (13.2: Croston), no negative forecasts (13.3: cut at zero), forecast combinations with
bands from test errors (13.4: "Combination of top 3", the book's conformal intervals), very long and short series
(13.6: recent window, short-history warnings), outliers and missing values (13.7: anomaly detection, opt-in
"ignore anomalies", gap filling).
98. **Yearly waves for ARIMA on weekly data (13.1): tried and NOT shipped.** Sample summed to weeks (104 per shop):
    Milano 8.07% -> 7.82%, Roma 6.62 -> 5.70, Torino 19.55 -> 22.58; average 11.41 -> 12.03 (worse), and Regression
    wins weekly data anyway (3.4-4.0% on Milano/Roma). Met the old rule literally (2 of 3) but worse on average with
    thin evidence: candidate for a real weekly client file. Experiment rule tightened (see CLAUDE.md).
99. **Theory only**: positive forecasts by log transform and forecasts inside a range (13.3; the app cuts at zero),
    backcasting (13.5), Croston variants SBA and classic (13.2; the app uses the optimised one).
100. **Third book, chapters 2-13 done.** Chapters 14 and 15 (neural networks, foundation models) were decided as
    theory only in the handoff (section 4.5). Next: Phase 4 (remaining guide entries and the section 8 checks).

### Phase 4: the remaining guide entries (started 25 Dec 2026)
Plan agreed: follow the user's journey in 6 batches (sidebar, Data analysis, Anomalies, Forecast, All series, models
and theory only incl. FPP ch.14-15), review batch by batch, the "walk me through" tour after the entries. Format
stays as the pilot (the outside reader hasn't answered yet; adjust in one pass if needed).
101. **Batch 1, sidebar: one guide entry per section** (`g_sb_data`, `g_sb_columns`, `g_sb_time`), covering the 18
    sidebar items of the Phase 0 inventory without crowding the sidebar. Buttons are icon-only ("📖", "Guide" on hover)
    because the sidebar is narrow. Italian wording checked against the on-screen labels (3 mismatches fixed).

102. **Batch 2, Data analysis: one guide entry per section** (`g_an_findings`, `g_an_quality`, `g_an_overview`,
    `g_an_patterns`, `g_an_forecastability`, `g_an_drivers`, `g_an_all`), next to the existing ACF and series-map
    entries; together they cover the 24 Data analysis items of the inventory. Writes the Phase 4 to-dos from chapters
    2-4 into the entries (subseries plots, 2×12 average, seasonally adjusted, additive vs multiplicative, season
    switch, spectral entropy, correlation ≠ causation, straight-line correlation). First red source: the ADI-CV²
    demand classification (not found in the books checked; new `GENERAL` entry in `BOOKS`). Labels checked against
    the screen (EN 1 and IT 4 fixed). Also fixed a stale caption from Phase 1: the Pareto line is teal, not orange.

103. **Batch 3, Anomalies: two guide entries** (`g_anom_spikes` for unusual points incl. sensitivity, counts, hourly
    events, chart, table and holiday column; `g_anom_lasting` for lasting changes), covering the 7 Anomalies items.
    Known limits stated to the reader: the "mirror" change near the start of a series, the raw % jump. Second red
    source: the robust z-score thresholds (6 / 4.5 / 3.5) are tuned in-house, not from a book.

104. **Batch 4, Forecast tab: three guide entries** (`g_fc_settings`: notes, horizon, uncertainty level, models,
    ignore anomalies; `g_fc_step1`: verdict, accuracy table, test chart, error by step, band check; `g_fc_step2`:
    drivers, model to show, forecast chart, key numbers, table, Excel report). With the existing planner, expert
    scores, ETS and ARIMA entries, they cover the 19 Forecast items. Italian labels aligned (2).

105. **Batch 5, All series tab: two guide entries** (`g_all_run`: settings, shared LightGBM, the series table;
    `g_all_portfolio`: portfolio KPIs, ABC-XYZ grid, expected change, forecasts and CSV), with `g_all_total` covering
    the 8 All series items. Also fixed a stale tooltip: "Add a Total row" still said the Total was forecast on its
    own (out of date since decision 95). Labels aligned (EN 2, IT 4).

106. **Batch 6, models and theory only: four guide entries.** `g_models` (moving average, Seasonal Naive, Theta,
    CES, MSTL, Croston, Regression, LightGBM, Combination), and three theory-only entries required by handoff 4.5:
    `g_theory_nn` (FPP ch.14, read 25 Dec 2026), `g_theory_foundation` (FPP ch.15; TimeGPT needs an outside service
    and a key), `g_theory_other` (Prophet, bagging, VAR, reconciliation, Box-Cox, X-11/SEATS). Six named buttons in
    "Advanced: choose the models". Third red source: Theta and CES aren't covered in the FPP chapters read.
    The guide now has 28 entries; every Phase 0 inventory item is covered (section entries).

107. **"Walk me through" tour and the handoff section 8 checks.** The Guide tab now has a tour of all 28 entries in
    journey order (`guide.WALK`), with Previous / Next and "Go to"; it keeps its step when the language changes.
    Pop-ups and tour share one renderer (`render_entry`). Section 8 results:
    1. every Phase 0 inventory item has an entry: PASS (`guide.COVERS`, tested);
    2. every key and entry in both languages: PASS (tested);
    3. every entry has source, status and kind: PASS (tested; 3 red sources, all said to the reader);
    4. numbers identical before and after: PASS (golden test unchanged since decision 95);
    5. simplifications re-read against the sources: 4 overstatements softened ("always less accurate", "the only
       fair way", "every model", "every seasonal series"), the hourly "events" and out-of-stock markers checked
       against the code, message names matched to the screen. Not checked: yellow sources (DFBP, MMTSF) need the PC.

### After the handoff: the data contract (30 Dec 2026)
108. **The forecast CSV becomes a data contract** (handoff 11.2, step towards module 2 "demand planning", which is
    design only for now). The 5 original columns stay first and unchanged (checked: the 84 old rows are identical);
    added at the end: item, site, granularity, unit, interval_level, model, forecast_version. Choices from the
    interview: the series name fills item or site from a new "Each series is a…" choice (sample: site); one optional
    "Unit of measure" box; English column names in both languages; the CSV in both tabs (Forecast tab: the chosen
    80/90/95% level and the model shown; All series: 95%, Total as the last rows, item and site empty). model is the
    fixed code (lgbm, combo, bottom_up...); forecast_version = when the file was made + an id of the data and
    settings. Item/site/unit follow the sidebar at download time, so changing them needs no rerun.

109. **Module 2 "Demand planning" designed, not built** (`docs/module2-demand-planning.md`, from a five-round
    interview, DFBP ch.7.4, 12 and 16 read from the uploaded copy). One planner, monthly cycle, demand only;
    adjustments with required reasons and gentle warnings; value added benchmark → model → planner with ups vs downs;
    sign-off freezes the plan; plan file = data contract + 10 columns. **Overrides handoff 11.2 "no database":**
    plans are stored in a database, private per planner with sign-in (`st.login`), no raw sales stored, provider
    chosen at build time. Start building only after the forecaster has been used for real (handoff rule 11.5).

110. **All guide references checked against DFBP and MMTSF** (copies uploaded 30 Dec 2026, never committed). Every 🟡
    reference now names its exact section and is 🟢 (24 references); the books agreed with every guide claim checked,
    so no guide text had to be corrected. Two 🔴 settled in part: the ADI-CV² grid and its cut-offs are in MMTSF 2.3 /
    2.4.1 (🟢); the median absolute deviation is in MMTSF 7.2.4 (🟢); Theta is in MMTSF 6.3.2 (🟢). Still 🔴: the
    anomaly thresholds 6 / 4.5 / 3.5 (tuned in-house on the sample) and Complex Exponential Smoothing (in neither
    book). **Decision 78 confirmed by DFBP 10.1:** naive is too easy to beat; try a few moving averages and keep the
    best, which is the app's benchmark. The Forecastability entry now says so. Totals: 104 green, 2 red, 0 yellow.

111. **Lasting changes rebuilt (to-do C1, MMTSF 6.4.2).** The old check compared each date's jump with the same date's
    jump a year earlier (or later, near the start): hot vs mild summers looked like changes, and real changes echoed
    a year away. New method: describe the series without any change (trend, weekly pattern, 8 smooth yearly
    sine/cosine pairs on daily data, promotions and holidays), then search for the level step that explains most of
    what is left (all dates in one pass), keep it if it is 10% or more and its F-statistic is 30 or more (daily
    values counted per week), and repeat up to 3 times. The % shown is now the step's size with the season removed.
    Tried in a scratch copy first (seasonal decomposition + local medians, then a step regression; the second won).
    Measured on the 11 PJM regions (last 4 years of daily totals; weekly and monthly sums of the same), clean and
    with a planted +25% step at 60% of the series:

    | | Old: false changes | Old: planted found | Old: echoes | New: false changes | New: planted found | New: echoes |
    |---|---|---|---|---|---|---|
    | Daily | 33 | 8 / 11 | 1 | **0** | 8 / 11 | **0** |
    | Weekly | 32 | 11 / 11 | 1 | **0** | 9 / 11 | **0** |
    | Monthly | 8 | 11 / 11 | 0 | **0** | 9 / 11 | **0** |

    On the last 3 years (daily): old 25 false / 3 of 11 found / 8 echoes; new 0 / 9 of 11 / 0. Sizes found: old
    +10% to +56% (season mixed in), new +16% to +30% for a true +25%. The misses are planted steps landing in a
    Christmas-to-January stretch, where the yearly wave and a step look alike: the method then stays silent rather
    than guess. Sample: Milano and Roma none, Torino 6 May 2024, -23.5% (was 8 May, -23.5%) on daily, weekly and
    monthly views; golden file refreshed for that one line. Weekly and monthly leave the holiday share out (the
    busiest weeks are holiday weeks, so the two fought). New test `tests/test_lasting_changes.py` fails on the old
    method and passes on the new one.

112. **Short files whose dates fit two readings: the user picks (to-do C2, known issue 3).** A file like 01/03/2024 …
    10/03/2024 is ten days in March (day first) or January to October (month first); nothing in the file decides.
    Francesco chose: show a choice under the date column only in that case, day first preselected (the Italian and
    European order). `core.date_readings` spots the case (both readings valid for every row, both evenly spaced,
    and different); longer files never trigger it, because the wrong reading jumps. Italian short daily and monthly
    files are now right without a click; short US-style files need one click. The frequency is guessed again when
    the reading changes (found on screen: it kept "monthly" and showed "only 1 time step"). Tests: known issue 3
    now passes; the weekly/monthly/quarterly brute-force test accepts "the right reading is offered" for ambiguous
    short files; a new brute-force test checks the default and the choice. Sample numbers identical.
113. **Module 2: reader test first, then build** (Francesco, 1 Jan 2027, second interview). The start rule of decision
     109 stays: no code until a first reader has used the app on their own file (`docs/first-reader-test.md`). When
     built: sign-in and a database from the first version, forecast by month, and a warning against counting a
     promotion twice. Measurements, gaps and build steps: `docs/module2-demand-planning.md`, section 10.
114. **Guide is the first tab and the one the app opens on; Method stays last** (Francesco, 2 Jan 2027, after trying it
     live). Streamlit fills tabs in code order, so the Guide's code must stay before the other tabs: placed after them,
     it showed a blank page for over 12 seconds while the models ran.

## Phase 1: data analysis + forecast quality (check with you after)
- **First:** the EDA module (decisions 33–44), with the season detection and demand class the models will use.
- Model engine and line-up above (except LightGBM), applicability rules, ensemble, conformal bands, Advanced model picker.
- `core.py`:
  - MAE%, Bias%, combined score, MAPE kept; error-by-horizon values; band coverage.
  - Moving-average model and seasonal-moving-average benchmark.
  - Benchmark fallback; rolling-origin testing (3 windows); zero-safe metrics.
- `app.py`:
  - Forecast tab: new score table, verdict badge, bias sentence, horizon chart, band check, progress bar.
  - Smart default horizon.
  - "More scores" expander.
- `report.py`: Summary, Models and Forecast sheets with the new KPIs.
- `i18n.py`: all new text in EN and IT, plus tooltips.
- **Checks:**
  - Sample data and the Italian CSV, in both languages.
  - Anomaly check still flags exactly Milano 2024-03-15 and Roma 2023-10-10.
  - Timing on the sample.

## Phase 2: portfolio and business context
- **LightGBM:** a global model learning across all series (promos, prices, lags, calendar), also usable per series.
- **All series:**
  - Weighted portfolio KPIs, with an optional price column.
  - ABC-XYZ grid and a "Total" series.
  - Fast models by default, ARIMA optional.
- **New optional columns:** out-of-stock and "my forecast" (Forecast Value Added versus the planner).
- **Anomalies:** lasting-shift detection, plus the "ignore anomalies when forecasting" toggle.
- **Sample:** richer sample data.
- **Explanations:** Method page, Guide rewrite and book credit.
- **Excel report:** remaining sheets (portfolio, ABC-XYZ, shifts).
- **Docs:** CLAUDE.md "Product decisions" updated, README features updated.

## Open risks
- **Phase 1 is now large** (EDA + forecast quality). If you'd like an earlier look, I can stop after EDA for a quick check
  before moving on to the forecast upgrades.
- **Speed:** rolling tests with ARIMA on daily data could exceed 30 s on free hosting. I'll measure, and limit ARIMA's search if needed.
- **Anomaly tuning:** stock-out and shift handling touch the anomaly code. The re-check rule in CLAUDE.md applies.
