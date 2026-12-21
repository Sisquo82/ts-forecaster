# 📈 Time Series Analysis & Forecasting

A bilingual (English / Italian) Streamlit app for business time series. Upload sales, orders or
visits, and in a few clicks you can:

- **Analyze** the data first: key findings, quality checks, trend and seasonality, how predictable
  it is and what drives it (promotions, holidays, prices)
- **Spot anomalies** (one-off spikes and drops) and **lasting changes** (a new normal, such as a
  competitor opening), with seasonal swings ruled out
- **Forecast:** 11 models, from simple averages to ARIMA and LightGBM machine learning, are tested 3 times
  on your recent past; the most accurate and least biased one forecasts ahead, with an honest
  uncertainty band built from its real test errors
- **Compare with your own forecast:** add a "my forecast" column and see whether the app adds value
- **Handle stock-outs:** out-of-stock periods are treated as lost demand, not low demand
- **Forecast all series at once:** portfolio accuracy weighted by volume or value, an ABC-XYZ grid that
  shows where to focus, a Total row, and one LightGBM model that learns from all series together
- **Download an Excel report** with every result, including the analysis, the models, the anomalies,
  lasting changes and the portfolio view
- **Method page** explaining how everything is calculated

Built by **Francesco Calore** · [LinkedIn](https://www.linkedin.com/in/francescocalore/) · [GitHub](https://github.com/Sisquo82/)

---

## Files

| File | What it is |
|---|---|
| `app.py` | The screens. Your name and links are at the top. |
| `core.py` | The engine: reading data, models, anomaly detection |
| `i18n.py` | Every piece of text, in English and Italian. Edit translations here. |
| `report.py` | The Excel report |
| `requirements.txt` | The Python packages the app needs. Streamlit Cloud reads this. |
| `packages.txt` | A system library LightGBM needs on Streamlit Cloud (`libgomp1`). |
| `.streamlit/config.toml` | The light theme and colours |
| `CLAUDE.md` | Project brief for Claude (not needed on GitHub) |
| `references/` | Private reference material. **Never upload this folder.** |

## Data format

One date column and one number column are enough. Optionally, add:
- a column naming each series (e.g. `shop`, `product`), or one number column per series
- outside-factor columns (e.g. `promo`, `price`). To use them in the forecast, add rows with
  **future** dates, the factors filled in, and the value left **empty**.
- an **out of stock** column (1 = out of stock), a **my forecast** column, and a **price** column
  (sidebar → Optional columns).

Both `2024-01-31` and Italian-style files (`31/01/2024`, `1.234,5`, `;` separators) work.

---

## Run it on your computer

```powershell
& "$env:USERPROFILE\.venvs\ts-forecaster\Scripts\streamlit.exe" run app.py
```

It opens at http://localhost:8501. To stop it, press `Ctrl+C` in PowerShell.

---

## Publish it on Streamlit Community Cloud

1. On GitHub, create a **public** repository (e.g. `ts-forecaster`).
2. Click **uploading an existing file** and drag in: `app.py`, `core.py`, `i18n.py`, `report.py`,
   `requirements.txt`, `packages.txt`, `README.md`. Click **Commit changes**.
3. Add the theme: **Add file → Create new file**, type the name `.streamlit/config.toml`
   (typing the `/` creates the folder), paste the contents of that file, and commit.
4. Go to **share.streamlit.io** → **Continue with GitHub** → **Create app** → pick the repo,
   branch `main`, file `app.py`, Python **3.12** (under Advanced settings) → **Deploy**.

To update the app, upload changed files to the repo. The live app refreshes within a minute.
