"""
Builds the downloadable Excel report: Summary, Data analysis, Forecast (with a chart), Models,
Anomalies, Lasting changes and, when "All series" has run, All series, Portfolio (KPIs + ABC-XYZ)
and All forecasts. Text comes from i18n via the t() function.
"""

import io

import pandas as pd
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.axis import DateAxis
from openpyxl.chart.series import SeriesLabel
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

BLUE = "3B6EA5"  # same mid blue as the app (history color, app.py)
HEADER_FILL = PatternFill("solid", fgColor=BLUE)
HEADER_FONT = Font(bold=True, color="FFFFFF")


# Hourly data: dates need their time too, or every hour of a day shows the same date
DATE_FMT, DATETIME_FMT = "yyyy-mm-dd", "yyyy-mm-dd hh:mm"
# Hourly anomaly sheet = one row per event: start, end, hours, peak, actual, expected, diff %, type
EVENT_COLS = {"date_cols": (1, 2, 4), "number_cols": (5, 6), "pct_cols": (7,)}


def _style_table(ws, n_cols, date_cols=(), number_cols=(), pct_cols=(), start_row=1, date_fmt=DATE_FMT):
    for col in range(1, n_cols + 1):
        cell = ws.cell(row=start_row, column=col)
        cell.fill, cell.font = HEADER_FILL, HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        letter = get_column_letter(col)
        width = max(len(str(c.value or "")) for c in ws[letter][start_row - 1:start_row + 200])
        ws.column_dimensions[letter].width = min(max(12, width + 2), 50)
        for row in ws.iter_rows(min_row=start_row + 1, min_col=col, max_col=col):
            c = row[0]
            if col in date_cols:
                c.number_format = date_fmt
            elif col in number_cols:
                c.number_format = "#,##0.00"
            elif col in pct_cols:
                c.number_format = '0.0"%"'
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1)


def _analysis_sheet(xw, t, analysis):
    """'Data analysis' sheet: key findings, data quality checks and forecastability facts."""
    name = t("tab_analysis").split(" ", 1)[-1]  # without the emoji
    ws = xw.book.create_sheet(name, 1)  # right after Summary
    ws["A1"] = name
    ws["A1"].font = Font(bold=True, size=16, color=BLUE)
    row = 3
    ws.cell(row=row, column=1, value=t("an_findings")).font = Font(bold=True, size=12, color=BLUE)
    for f in analysis["findings"]:
        row += 1
        ws.cell(row=row, column=1, value="• " + f)
    row += 2
    ws.cell(row=row, column=1, value=t("an_quality")).font = Font(bold=True, size=12, color=BLUE)
    for light, check, text in analysis["quality"]:
        row += 1
        ws.cell(row=row, column=1, value=f"{light} {check}").font = Font(bold=True)
        ws.cell(row=row, column=2, value=text)
    row += 2
    ws.cell(row=row, column=1, value=t("an_forecastability").split(":")[0]).font = Font(bold=True, size=12, color=BLUE)
    for label, value in analysis["facts"]:
        row += 1
        ws.cell(row=row, column=1, value=label).font = Font(bold=True)
        ws.cell(row=row, column=2, value=value)
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 100


def _portfolio_sheet(xw, t, kpis, grid, caption):
    """'Portfolio' sheet: pooled accuracy KPIs and the ABC-XYZ grid [DFBP ch.11, 13]."""
    name = t("r_sheet_portfolio")
    ws = xw.book.create_sheet(name)
    ws["A1"] = t("pf_title")
    ws["A1"].font = Font(bold=True, size=16, color=BLUE)
    row = 3
    for label, value in kpis:
        ws.cell(row=row, column=1, value=label).font = Font(bold=True)
        ws.cell(row=row, column=2, value=value)
        row += 1
    if grid is not None:
        row += 1
        ws.cell(row=row, column=1, value=t("abc_title")).font = Font(bold=True, size=12, color=BLUE)
        row += 1
        fills = [["FECACA", "FED7AA", "FEF3C7"], ["FED7AA", "FEF3C7", "ECFCCB"], ["FEF3C7", "ECFCCB", "DCFCE7"]]
        for j, col in enumerate(grid.columns):
            c = ws.cell(row=row, column=j + 2, value=col)
            c.fill, c.font = HEADER_FILL, HEADER_FONT
        for i, (label, values) in enumerate(grid.iterrows()):
            ws.cell(row=row + 1 + i, column=1, value=label).font = Font(bold=True)
            for j, v in enumerate(values):
                c = ws.cell(row=row + 1 + i, column=j + 2, value=v)
                c.fill = PatternFill("solid", fgColor=fills[i][j])
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=row + 5, column=1, value=caption).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 34
    for letter in "BCD":
        ws.column_dimensions[letter].width = 30


def build_report(t, meta, y, forecast_df, scores_df, anomalies, all_part, level, agg, analysis=None,
                 shifts=None, portfolio=None, hourly=False) -> bytes:
    buf = io.BytesIO()
    dfmt = DATETIME_FMT if hourly else DATE_FMT
    with pd.ExcelWriter(buf, engine="openpyxl", datetime_format=dfmt, date_format=DATE_FMT) as xw:
        # --- Summary ---------------------------------------------------------
        pd.DataFrame(meta, columns=["", ""]).to_excel(xw, sheet_name=t("r_sheet_summary"), index=False, startrow=2,
                                                      header=False)
        ws = xw.sheets[t("r_sheet_summary")]
        ws["A1"] = t("r_title")
        ws["A1"].font = Font(bold=True, size=16, color=BLUE)
        for row in ws.iter_rows(min_row=3, max_col=1):
            row[0].font = Font(bold=True)
        # Column A as wide as its longest label (Italian labels are longer); long values wrap in B
        ws.column_dimensions["A"].width = max(30, max(len(str(r[0])) for r in meta) + 2)
        ws.column_dimensions["B"].width = 60
        for row in ws.iter_rows(min_row=3, min_col=2, max_col=2):
            row[0].alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        if analysis:
            _analysis_sheet(xw, t, analysis)

        # --- Forecast + chart -------------------------------------------------
        n_hist = min(len(y), max(3 * len(forecast_df), 36))
        hist = y.iloc[-n_hist:]
        fc_sheet = pd.DataFrame({
            t("col_date"): list(hist.index) + list(forecast_df.index),
            t("col_actual"): list(hist.to_numpy()) + [None] * len(forecast_df),
            t("f_forecast"): [None] * (n_hist - 1) + [hist.iloc[-1]] + list(forecast_df["forecast"]),
            t("col_lower", level=level): [None] * n_hist + list(forecast_df["lower"]),
            t("col_upper", level=level): [None] * n_hist + list(forecast_df["upper"]),
        })
        fc_sheet.to_excel(xw, sheet_name=t("r_sheet_forecast"), index=False)
        ws = xw.sheets[t("r_sheet_forecast")]
        _style_table(ws, 5, date_cols=(1,), number_cols=(2, 3, 4, 5), date_fmt=dfmt)
        n = len(fc_sheet)

        chart = LineChart()
        chart.title = t("r_chart_title")
        chart.height, chart.width = 10, 26
        chart.add_data(Reference(ws, min_col=2, min_row=1, max_col=5, max_row=n + 1), titles_from_data=True)
        chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=n + 1))
        colors = [BLUE, "2A9D8F", "8D99AE", "8D99AE"]
        for s, name in zip(chart.series, fc_sheet.columns[1:]):
            s.tx = SeriesLabel(v=str(name))  # the name itself, not a link to a cell: every program shows it
        for s, color in zip(chart.series, colors):
            s.graphicalProperties.line.solidFill = color
            s.graphicalProperties.line.width = 22000 if color != "8D99AE" else 12000
            s.smooth = False
        for s in chart.series[2:]:
            s.graphicalProperties.line.dashStyle = "dash"
        chart.y_axis.crossAx = 500
        if hourly:
            # Hourly: a plain time line. A date axis puts all 24 hours of a day on the same spot,
            # which draws vertical bars instead of a line. One label per day.
            chart.x_axis.auto = False  # Excel would otherwise turn date labels into a date axis by itself
            chart.x_axis.number_format = "dd mmm"
            chart.x_axis.tickLblSkip = chart.x_axis.tickMarkSkip = 24
        else:
            chart.x_axis = DateAxis(crossAx=100)
            chart.x_axis.number_format = "mmm yy"
            chart.x_axis.majorTimeUnit = "months"
        # The vertical axis must point to the horizontal axis actually in use (Excel drops the whole
        # chart if it points to one that doesn't exist; LibreOffice doesn't mind, so test in Excel)
        chart.y_axis.crossAx = chart.x_axis.axId
        chart.x_axis.axPos = "b"  # along the bottom
        chart.y_axis.number_format = "#,##0"
        chart.y_axis.tickLblPos = chart.x_axis.tickLblPos = "nextTo"  # always show the axis numbers
        chart.x_axis.delete = False
        chart.y_axis.delete = False
        chart.legend.position = "b"
        chart.legend.overlay = False  # legend and title get their own space, never on top of the plot
        chart.title.overlay = False
        ws.add_chart(chart, "G2")

        # --- Models -------------------------------------------------------------
        # columns: model, settings, error %, bias %, band check %, MAE, RMSE, MAPE %
        scores_df.to_excel(xw, sheet_name=t("r_sheet_models"), index=False)
        _style_table(xw.sheets[t("r_sheet_models")], scores_df.shape[1], number_cols=(6, 7), pct_cols=(3, 4, 5, 8))

        # --- Anomalies -----------------------------------------------------------
        if len(anomalies):
            anomalies.to_excel(xw, sheet_name=t("r_sheet_anomalies"), index=False)
            layout = EVENT_COLS if hourly else {"date_cols": (1,), "number_cols": (2, 3), "pct_cols": (4,)}
            _style_table(xw.sheets[t("r_sheet_anomalies")], anomalies.shape[1], date_fmt=dfmt, **layout)
        else:
            pd.DataFrame({t("r_sheet_anomalies"): [t("a_none")]}).to_excel(
                xw, sheet_name=t("r_sheet_anomalies"), index=False)
            _style_table(xw.sheets[t("r_sheet_anomalies")], 1)

        # --- Lasting changes (level shifts) ------------------------------------------
        if shifts is not None:
            shifts.to_excel(xw, sheet_name=t("r_sheet_shifts"), index=False)
            _style_table(xw.sheets[t("r_sheet_shifts")], shifts.shape[1], date_cols=(1,), number_cols=(3, 4),
                         pct_cols=(2,), date_fmt=dfmt)

        # --- All series ------------------------------------------------------------
        if all_part is not None:
            summary, forecasts = all_part
            word = t("all_total") if agg == "sum" else t("all_avg")
            ok = summary
            yoy = "basis" in ok and (ok["basis"] == "yoy").all()
            table = pd.DataFrame({
                t("all_series"): ok["series"],
                t("all_class"): ok["class"] if "class" in ok else None,
                t("all_best"): ok["best"],
                t("f_col_error"): ok["error_pct"], t("f_col_bias"): ok["bias_pct"], t("all_fva"): ok["fva"],
                t("r_steps"): ok["steps"],
                (t("all_last_year", w=word) if yoy else t("all_last", w=word, n="N")): ok["before"],
                t("all_next", w=word, n="N"): ok["ahead"], t("all_change"): ok["change"],
            })
            has_value = "value" in ok and ok["value"].notna().any()
            if has_value:
                table[t("pf_value_col", n="N")] = ok["value"]
            table.to_excel(xw, sheet_name=t("r_sheet_all"), index=False)
            ws = xw.sheets[t("r_sheet_all")]
            _style_table(ws, table.shape[1], number_cols=(8, 9) + ((11,) if has_value else ()), pct_cols=(4, 5, 6, 10))
            if "total" in ok:  # the Total row in bold
                for i, is_total in enumerate(ok["total"].to_numpy()):
                    if is_total:
                        for c in ws[i + 2]:
                            c.font = Font(bold=True)
            if portfolio is not None:
                _portfolio_sheet(xw, t, *portfolio)
            if len(forecasts):
                fc = forecasts.rename(columns={"series": t("all_series"), "date": t("col_date"),
                                               "forecast": t("f_forecast"), "lower": t("col_lower", level=95),
                                               "upper": t("col_upper", level=95)})
                fc.to_excel(xw, sheet_name=t("r_sheet_all_fc"), index=False)
                _style_table(xw.sheets[t("r_sheet_all_fc")], 5, date_cols=(2,), number_cols=(3, 4, 5),
                             date_fmt=dfmt)
    return buf.getvalue()
