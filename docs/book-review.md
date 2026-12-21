# App review against the reference books (19 Dec 2026)

[DFBP] = *Demand Forecasting Best Practices* · [MMTSF] = *Mastering Modern Time Series Forecasting*.
Everything below is summarised in my own words. Nothing in the app has changed yet.

## What the app already does well
- Several models compete, and the best one is picked on data it didn't see (a "holdout"). [MMTSF ch.6]
- MAE is the main score for choosing the best model, which both books recommend over MAPE. [DFBP ch.9, MMTSF ch.3]
- A seasonal benchmark (Seasonal Naive) is in the model race. [DFBP ch.10]
- Outside factors such as promos and holidays are used, and their effect is shown in plain numbers.
  The books value this interpretability. [DFBP ch.14, MMTSF ch.7]
- The Patterns tab measures trend and seasonality strength, rather than a plain coefficient of variation (CoV).
  [DFBP ch.10] warns against using CoV to judge how forecastable a series is.

## Gaps: where the books point somewhere else

| # | Topic | Today in the app | What the books say | Source |
|---|---|---|---|---|
| 1 | **Headline accuracy** | The app's headline accuracy figure is MAPE, shown in the Forecast tab, the All-series table and the Excel report. | Both books say to avoid MAPE: it rewards under-forecasting and breaks on zeros. Use **MAE%** (also called WAPE: total error ÷ total demand) instead. | DFBP ch.8–9 · MMTSF ch.3 |
| 2 | **Bias** | Not measured at all. | Always track **bias** (are we too high or too low on average?) next to accuracy. A bias that stays beyond about 5% is a red flag. | DFBP ch.8–9 · MMTSF ch.3.8 |
| 3 | **Choosing the best model** | Lowest MAE wins. | Pick on **MAE + \|Bias\|** combined. MAE alone tends to favour forecasts that are too low. | DFBP ch.9 |
| 4 | **"Is this forecast good?"** | There's no verdict, only scores. | Compare against a simple **benchmark** and show the gain, called *Forecast Value Added* (FVA). | DFBP ch.10, 12 · MMTSF ch.3.2 |
| 5 | **Which benchmark** | Seasonal Naive is just one of the competing models. | DFBP: plain naive is too easy to beat, so use a (seasonal) **moving average**. MMTSF: naive or seasonal naive, which is what the MASE metric builds on. **The books disagree here** (see below). | DFBP ch.10 · MMTSF ch.3 |
| 6 | **How models are tested** | One holdout at the end of the data. | Use **rolling-origin** testing: several test windows instead of one. MMTSF calls it the gold standard; it's more reliable but slower. | MMTSF ch.6.5 |
| 7 | **Error by forecast horizon** | One overall number. | Report accuracy by **how far ahead** you forecast, because error grows with distance. | DFBP ch.6, 9 · MMTSF ch.3.7 |
| 8 | **Uncertainty band** | The band is shown but never checked. | Check **coverage**: how often reality actually fell inside the band during the test. | MMTSF ch.3.8.1 |
| 9 | **Portfolio accuracy (All series)** | One MAPE per series; no portfolio total. | Use a weighted total. Weight by **value** (price/margin) when it's known, otherwise by volume. Never average percentages across series. | DFBP ch.11 · MMTSF ch.3.7 |
| 10 | **Segmentation** | None. | **ABC-XYZ**: A/B/C ranks series by value (from the forecast), X/Y/Z by benchmark forecast error, *not* by CoV. Tells planners where to focus. | DFBP ch.13 |
| 11 | **Demand vs sales** | Sales are treated as demand. | Out-of-stock periods hide real demand. Exclude or correct those periods. | DFBP ch.3 |
| 12 | **Intermittent data (many zeros)** | Not handled specially. | MAPE breaks on zeros. Use MAE%/RMSE and simpler methods. | DFBP ch.9 · MMTSF ch.3.6 |
| 13 | **Changes in behaviour** | Only one-off spikes/drops are flagged. | Also detect **lasting shifts** (changepoints, drift), e.g. a new competitor. | MMTSF ch.6.4 |
| 14 | **Forecast horizon default** | Fixed default. | Horizon should match the business's planning horizon: supplier lead time + review period. | DFBP ch.6 |
| 15 | **Human vs model forecast** | Not possible. | FVA also compares a planner's own forecast with the statistical one. | DFBP ch.12, 16 |

## Where the two books disagree
- **Benchmark (row 5):** [DFBP] wants a seasonal moving average because naive is "too easy".
  [MMTSF] builds MASE and FVA on (seasonal) naive.
  Under the CLAUDE.md rule, DFBP decides what business users see, so the shown benchmark would be a seasonal moving average.
- **Main % metric:** DFBP calls it "MAE%"; MMTSF calls the same formula "WAPE" and adds MASE.
  Same idea, different labels. The app would show DFBP's wording, with "WAPE" in the tooltip.

## Limits to respect
Free Streamlit Cloud (≈1 GB) and beginner-readable code. Rolling-origin testing multiplies run time,
especially for ARIMA. Deep-learning ideas (MMTSF ch.9–11) stay out.
