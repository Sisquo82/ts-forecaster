"""
Every piece of text in the app, in English and Italian.
Format: "key": ("English", "Italiano"). Words in {curly brackets} are filled in by the app.
To fix a translation, just edit the text here.
"""

_T = {
    # --- General -------------------------------------------------------------
    # App title: the same English text in both languages, by choice
    "title": ("📈 Time Series Analysis & Forecasting", "📈 Time Series Analysis & Forecasting"),
    "subtitle": ("Upload your business data, discover its patterns, spot anomalies and forecast what comes next.",
                 "Carica i tuoi dati aziendali, scopri i loro andamenti, individua le anomalie e prevedi il futuro."),
    "built_by": ("Built by", "Realizzato da"),  # Excel report only
    # App footer: the same English text in both languages, by choice
    "theme_to_dark": ("🌙 Dark mode", "🌙 Tema scuro"),
    "theme_to_light": ("☀️ Light mode", "☀️ Tema chiaro"),
    "theme_tip": ("Switch between light and dark", "Passa dal tema chiaro a quello scuro e viceversa"),
    "f_other_models": ("Other models ({n}): click to show or hide", "Altri modelli ({n}): clicca per mostrarli o nasconderli"),
    # Teaching guide (texts of the entries are in guide.py)
    "g_button": ("📖 Guide", "📖 Guida"),
    "g_tldr": ("In short:", "In breve:"),
    "g_other_models": ("Other models", "Altri modelli"),
    "g_nn": ("Neural networks", "Reti neurali"),
    "g_foundation": ("Pretrained models", "Modelli pre-addestrati"),
    "g_not_used": ("Not used here", "Non usati qui"),
    "w_title": ("🧭 Walk me through", "🧭 Accompagnami passo passo"),
    "w_caption": ("All {n} guide entries in the order you meet them in the app, from loading data to the forecast. "
                  "The same texts open from the 📖 buttons next to each section.",
                  "Tutte le {n} voci della guida nell'ordine in cui le incontri nell'app, dal caricamento dei dati "
                  "alla previsione. Gli stessi testi si aprono dai pulsanti 📖 accanto a ogni sezione."),
    "w_jump": ("Go to", "Vai a"),
    "w_prev": ("← Previous", "← Precedente"),
    "w_next": ("Next →", "Successivo →"),
    "w_where": ("Step {n} of {total} · in: {place}", "Passo {n} di {total} · in: {place}"),
    "g_what": ("What am I looking at?", "Cosa sto guardando?"),
    "g_how": ("How is it calculated?", "Come viene calcolato?"),
    "g_why": ("Why does the app show it?", "Perché l'app lo mostra?"),
    "g_deeper": ("Want to go deeper?", "Vuoi andare più a fondo?"),
    "g_sources": ("Sources", "Fonti"),
    "g_status_green": ("checked against the book's text", "verificato sul testo del libro"),
    "g_status_yellow": ("reference not yet checked", "rimando non ancora verificato"),
    "g_status_red": ("no book covers this: general knowledge", "nessun libro lo tratta: conoscenza generale"),
    "g_checked": ("consulted on {date}", "consultato il {date}"),
    "g_theory_only": ("It exists, but this app doesn't use it: {why}", "Esiste, ma qui non lo usiamo: {why}"),
    "footer_credit": ("✨ Vibe coded by {name} using Claude Code", "✨ Vibe coded by {name} using Claude Code"),
    "welcome": ("👈 Upload a CSV or Excel file in the sidebar, or try the sample dataset to start.",
                "👈 Carica un file CSV o Excel nella barra laterale, oppure prova i dati di esempio."),
    "welcome_format": (
        "Your file needs **one column with dates** and **one column with numbers**. Optionally, add a column "
        "that names each series (e.g. *shop* or *product*) and columns with outside factors (e.g. *promo*):\n\n"
        "| date | shop | sales | promo |\n|---|---|---|---|\n| 2024-01-01 | Milano | 520 | 0 |\n"
        "| 2024-01-01 | Roma | 430 | 1 |\n| ... | ... | ... | ... |",
        "Il file deve avere **una colonna con le date** e **una colonna con i numeri**. Facoltativamente, "
        "aggiungi una colonna che identifica ogni serie (es. *negozio* o *prodotto*) e colonne con fattori "
        "esterni (es. *promo*):\n\n"
        "| data | negozio | vendite | promo |\n|---|---|---|---|\n| 01/01/2024 | Milano | 520 | 0 |\n"
        "| 01/01/2024 | Roma | 430 | 1 |\n| ... | ... | ... | ... |"),
    "no_columns": ("I couldn't find a date column and a number column in this file. Check that dates look like "
                   "2024-01-31 or 31/01/2024 and that numbers are numbers.",
                   "Non trovo una colonna di date e una colonna di numeri in questo file. Controlla che le date "
                   "siano nel formato 2024-01-31 o 31/01/2024 e che i numeri siano numeri."),
    "read_error": ("Couldn't read that file: {err}", "Impossibile leggere il file: {err}"),
    "too_few": ("Only {n} time steps after grouping by {freq}: that's too few. Try a more detailed frequency or a "
                "longer file.",
                "Solo {n} periodi dopo il raggruppamento ({freq}): troppo pochi. Prova una frequenza più dettagliata "
                "o un file più lungo."),
    "series_caption": ("**{name}** · {freq} · {n} points from {start} to {end}",
                       "**{name}** · {freq} · {n} punti dal {start} al {end}"),
    "col_date": ("Date", "Data"),
    "col_actual": ("Actual", "Valore reale"),
    "col_expected": ("Expected", "Valore atteso"),
    "col_diff": ("Difference %", "Differenza %"),
    "col_type": ("Type", "Tipo"),
    "col_holiday": ("Holiday", "Festività"),
    "col_lower": ("Lower {level}%", "Minimo {level}%"),
    "col_upper": ("Upper {level}%", "Massimo {level}%"),
    "dl_csv": ("⬇️ Download as CSV", "⬇️ Scarica in CSV"),

    # --- Sidebar ---------------------------------------------------------------
    "sb_data": ("1 · Data", "1 · Dati"),
    "data_source": ("Where's your data?", "Da dove arrivano i dati?"),
    "src_sample": ("Sample: 3 shops' daily sales", "Esempio: vendite giornaliere di 3 negozi"),
    "src_upload": ("Upload my own file", "Carica il mio file"),
    "sample_caption": ("Invented data: daily sales for shops in Milano, Roma and Torino, with promotions, Italian "
                       "holidays, a couple of surprises, and promotions already planned for the next 90 days.",
                       "Dati inventati: vendite giornaliere dei negozi di Milano, Roma e Torino, con promozioni, "
                       "festività italiane, qualche sorpresa e promozioni già pianificate per i prossimi 90 giorni."),
    "upload_label": ("CSV or Excel file", "File CSV o Excel"),
    "upload_help": ("One column with dates, at least one column with numbers.",
                    "Una colonna con le date, almeno una colonna con numeri."),
    "sb_columns": ("2 · Columns", "2 · Colonne"),
    "date_col": ("Date column", "Colonna delle date"),
    "series_col": ("Column that names each series", "Colonna che identifica le serie"),
    "series_col_help": ("If your file mixes several series (e.g. one row per shop per day), pick the column that "
                        "tells them apart. Choose 'None' if every number column is its own series.",
                        "Se il file contiene più serie (es. una riga per negozio al giorno), scegli la colonna che "
                        "le distingue. Scegli 'Nessuna' se ogni colonna numerica è una serie a sé."),
    "none_single": ("None", "Nessuna"),
    "value_col": ("Value to analyze", "Valore da analizzare"),
    "factors": ("Outside factors", "Fattori esterni"),
    "factors_help": ("Columns that influence the value, such as promotions, price or temperature. To use them in "
                     "the forecast, add future rows to your file with the dates and factor values filled in and "
                     "the value left empty.",
                     "Colonne che influenzano il valore, come promozioni, prezzo o temperatura. Per usarle nella "
                     "previsione, aggiungi al file righe future con date e fattori compilati e il valore vuoto."),
    "holidays": ("Public holidays", "Festività nazionali"),
    "no_holidays": ("Don't use holidays", "Non usare festività"),
    "holidays_help": ("The country's public holidays are added automatically as an outside factor.",
                      "Le festività del Paese vengono aggiunte automaticamente come fattore esterno."),
    "sb_time": ("3 · Time settings", "3 · Impostazioni temporali"),
    "freq": ("One data point per…", "Un dato ogni…"),
    "dates_two_ways": ("⚠️ These dates can be read two ways", "⚠️ Queste date si possono leggere in due modi"),
    "dates_two_ways_help": ("The file is short and every date fits both orders (day/month and month/day), so the app "
                            "can't tell. Day first is the Italian and European order.",
                            "Il file è corto e ogni data va bene in entrambi gli ordini (giorno/mese e mese/giorno), "
                            "quindi l'app non può capirlo da sola. Giorno prima è l'ordine italiano ed europeo."),
    "dates_day_first": ("Day first: {span}", "Giorno prima: {span}"),
    "dates_month_first": ("Month first: {span}", "Mese prima: {span}"),
    "freq_help": ("If your data is more detailed than this (e.g. daily data viewed monthly), it gets combined "
                  "using the rule below.",
                  "Se i dati sono più dettagliati (es. giornalieri visti per mese), vengono combinati con la "
                  "regola qui sotto."),
    "freq_hourly": ("Hour", "Ora"),
    "freq_daily": ("Day", "Giorno"),
    "freq_weekly": ("Week", "Settimana"),
    "freq_monthly": ("Month", "Mese"),
    "freq_quarterly": ("Quarter", "Trimestre"),
    "freq_yearly": ("Year", "Anno"),
    "agg": ("Combine values by", "Combina i valori con"),
    "agg_help": ("Sum suits things you count (sales, visits). Average suits levels (temperature, prices).",
                 "La somma è adatta a ciò che si conta (vendite, visite). La media ai livelli (temperatura, prezzi)."),
    "agg_sum": ("Sum", "Somma"),
    "agg_mean": ("Average", "Media"),
    "agg_last": ("Last value", "Ultimo valore"),
    "agg_max": ("Maximum", "Massimo"),
    "agg_min": ("Minimum", "Minimo"),
    "fill": ("Fill missing time steps by", "Riempi i periodi mancanti con"),
    "fill_interpolate": ("Connecting the dots", "Interpolazione"),
    "fill_ffill": ("Repeating the last value", "Ripetizione dell'ultimo valore"),
    "fill_zero": ("Zero", "Zero"),
    "season_len": ("Season length (time steps)", "Lunghezza della stagionalità (periodi)"),
    "season_help": ("How many steps until the pattern repeats: 7 for days in a week, 12 for months in a year, "
                    "24 for hours in a day. Use 1 for no seasonality.",
                    "Dopo quanti periodi lo schema si ripete: 7 giorni in una settimana, 12 mesi in un anno, "
                    "24 ore in un giorno. Usa 1 se non c'è stagionalità."),
    "series_pick": ("Series ({col})", "Serie ({col})"),
    "season_detected": ("Found in the data: {cycles}.", "Trovato nei dati: {cycles}."),
    "season_none": ("No clear repeating season found in the data: using the usual one for this frequency.",
                    "Nessuna stagionalità chiara trovata nei dati: uso quella abituale per questa frequenza."),
    # Recent window for long histories
    "win_label": ("History used for analysis and forecasts", "Storico usato per analisi e previsioni"),
    "win_help": ("Long, detailed histories are slow to analyse, and old patterns matter less than recent ones. "
                 "Analysis, anomalies and forecasts then use only the most recent years. The overview charts, "
                 "the data checks and the lasting changes still cover the whole file.",
                 "Gli storici lunghi e dettagliati sono lenti da analizzare, e gli andamenti vecchi contano meno "
                 "di quelli recenti. Analisi, anomalie e previsioni usano quindi solo gli anni più recenti. I "
                 "grafici di panoramica, i controlli sui dati e i cambiamenti duraturi coprono comunque tutto il file."),
    "win_last1": ("Last year", "Ultimo anno"),
    "win_years": ("Last {n} years", "Ultimi {n} anni"),
    "win_all": ("All the history (slower)", "Tutto lo storico (più lento)"),
    "win_caption": ("Analysis, anomalies and forecasts use: {years} (from {start}, {n} of {total} points). "
                    "You can change this under Time settings.",
                    "Analisi, anomalie e previsioni usano: {years} (dal {start}, {n} punti su {total}). "
                    "Puoi cambiarlo in Impostazioni temporali."),
    "tip_coarser": ("Tip: {years} years of data, one point per {freq}. For planning, one point per {coarser} is "
                    "often enough, and much faster: change it under Time settings in the sidebar.",
                    "Suggerimento: {years} anni di dati, un dato ogni {freq}. Per pianificare spesso basta un dato "
                    "ogni {coarser}, ed è molto più veloce: cambialo in Impostazioni temporali nella barra laterale."),
    "f_arima_off": ("ARIMA is left out for hourly data: its search takes minutes here and it rarely wins. "
                    "Add it under \"Advanced: choose the models\" if you want it anyway.",
                    "ARIMA è escluso per i dati orari: la sua ricerca qui richiede minuti e raramente vince. "
                    "Aggiungilo in \"Avanzate: scegli i modelli\" se lo vuoi comunque."),
    "f_short_history": ("Long hourly data: ETS, Theta, CES, ARIMA and MSTL learn from the last {weeks} weeks "
                        "(much faster, and they rely mostly on recent data anyway). The other models use the "
                        "whole history chosen in the sidebar.",
                        "Dati orari lunghi: ETS, Theta, CES, ARIMA e MSTL imparano dalle ultime {weeks} settimane "
                        "(molto più veloce, e comunque si basano soprattutto sui dati recenti). Gli altri modelli "
                        "usano tutto lo storico scelto nella barra laterale."),
    "a_window_note": ("Anomalies are looked for from {start} on (the recent history chosen under Time settings).",
                      "Le anomalie sono cercate dal {start} in poi (lo storico recente scelto in Impostazioni "
                      "temporali)."),
    "cyc_7": ("weekly", "settimanale"),
    "cyc_24": ("daily", "giornaliera"),  # feminine: always follows "stagionalità"
    "cyc_168": ("weekly", "settimanale"),
    "cyc_52": ("yearly", "annuale"),
    "cyc_12": ("yearly", "annuale"),
    "cyc_4": ("yearly", "annuale"),
    "cyc_365": ("yearly", "annuale"),
    "cyc_n": ("every {n} steps", "ogni {n} periodi"),

    # --- Tabs ------------------------------------------------------------------
    "tab_analysis": ("📊 Data analysis", "📊 Analisi dei dati"),
    "tab_anom": ("🚨 Anomalies", "🚨 Anomalie"),
    "tab_forecast": ("🔮 Forecast", "🔮 Previsione"),
    "tab_all": ("🗂️ All series", "🗂️ Tutte le serie"),
    "tab_help": ("❓ Guide", "❓ Guida"),
    "tab_method": ("📐 Method", "📐 Metodo"),

    # --- Data analysis: findings and sections -----------------------------------
    "an_findings": ("Key findings", "Risultati principali"),
    "an_quality": ("Data quality", "Qualità dei dati"),
    "an_quality_caption": ("Problems in the data hurt every model, so check these first. Yellow = worth a look, "
                           "red = fix before trusting a forecast.",
                           "I problemi nei dati penalizzano ogni modello: controlla prima questi. Giallo = da "
                           "verificare, rosso = da sistemare prima di fidarsi di una previsione."),
    "an_overview": ("Overview", "Panoramica"),
    "an_patterns": ("Patterns: trend and seasonality", "Andamenti: tendenza e stagionalità"),
    "an_forecastability": ("Forecastability: how predictable is it?", "Prevedibilità: quanto è prevedibile?"),
    "an_drivers": ("Drivers: what moves the numbers", "Fattori: cosa muove i numeri"),
    "an_all": ("All series ({n})", "Tutte le serie ({n})"),
    "an_all_toggle": ("Analyse all {n} series (may take a moment)", "Analizza tutte le {n} serie (può richiedere "
                                                                    "qualche istante)"),
    "fi_growth_yoy": ("The last 12 months are **{p}** vs. the 12 before: the business is **{word}**.",
                      "Gli ultimi 12 mesi sono a **{p}** rispetto ai 12 precedenti: l'attività è **{word}**."),
    "fi_growth_trend": ("The underlying trend points **{word}**: about **{p} a year**.",
                        "La tendenza di fondo è **{word}**: circa **{p} all'anno**."),
    "fi_up": ("growing", "in crescita"),
    "fi_down": ("shrinking", "in calo"),
    "fi_season": ("A **{w} {cycle} pattern**: highest on **{top}** ({top_v} vs. trend), lowest on **{low}** "
                  "({low_v}).",
                  "Una **stagionalità {cycle} {w}**: punto più alto **{top}** ({top_v} rispetto alla tendenza), più "
                  "basso **{low}** ({low_v})."),
    # Hourly data: the season's positions are clock times, so "at 19:00" / "alle 19:00"
    "fi_season_h": ("A **{w} {cycle} pattern**: highest at **{top}** ({top_v} vs. trend), lowest at **{low}** "
                    "({low_v}).",
                    "Una **stagionalità {cycle} {w}**: punto più alto alle **{top}** ({top_v} rispetto alla "
                    "tendenza), più basso alle **{low}** ({low_v})."),
    "fi_extra_cycle": ("There is also a **{cycle} pattern** in the data (e.g. busy and quiet periods).",
                       "Nei dati c'è anche una **stagionalità {cycle}** (es. periodi intensi e tranquilli)."),
    "fi_forecastability": ("Forecastability: **{label}**. A simple average is off by about **{e}**; demand type: "
                           "**{cls}**.",
                           "Prevedibilità: **{label}**. Una semplice media sbaglia di circa **{e}**; tipo di "
                           "domanda: **{cls}**."),
    "fi_event": ("**{name}** periods move the numbers by **{v}** vs. similar ordinary periods.",
                 "I periodi con **{name}** muovono i numeri del **{v}** rispetto a periodi simili normali."),
    "fi_corr": ("**{name}** and the numbers tend to move **{word}** (correlation {r}).",
                "**{name}** e i numeri tendono a muoversi **{word}** (correlazione {r})."),
    "fi_together": ("together", "insieme"),
    "fi_opposite": ("in opposite directions", "in direzioni opposte"),
    "fi_quality_issues": ("Data check: **{n} point(s) to review** (see Data quality).",
                          "Controllo dati: **{n} punto/i da verificare** (vedi Qualità dei dati)."),
    "fi_quality_ok": ("Data check: **all clear**.", "Controllo dati: **tutto in ordine**."),

    # --- Data quality checks [MMTSF ch.6.2] ---------------------------------------
    "qc_gaps": ("Missing periods", "Periodi mancanti"),
    "qc_dates": ("Dates", "Date"),
    "qc_dups": ("Repeated dates", "Date ripetute"),
    "qc_values": ("Values", "Valori"),
    "qc_zeros": ("Zeros", "Zeri"),
    "qc_stockout": ("Out of stock", "Esauriti"),
    "qc_history": ("History length", "Lunghezza dello storico"),
    "q_gaps_ok": ("no gaps between the first and last date.", "nessun buco tra la prima e l'ultima data."),
    "q_gaps": ("{n} periods had no data ({share} of the history) and were filled by {how}.",
               "{n} periodi senza dati ({share} dello storico), riempiti con: {how}."),
    "q_dates_ok": ("all dates could be read.", "tutte le date sono leggibili."),
    "q_dates": ("{n} rows have a date that couldn't be read and were skipped.",
                "{n} righe hanno una data illeggibile e sono state ignorate."),
    "q_dups_ok": ("each date appears once.", "ogni data compare una sola volta."),
    "q_dups": ("{n} dates appear more than once; they were combined ({how}). Check they aren't duplicates.",
               "{n} date compaiono più volte; sono state combinate ({how}). Verifica che non siano doppioni."),
    "q_values_ok": ("all values are valid, non-negative numbers.", "tutti i valori sono numeri validi e non "
                                                                    "negativi."),
    "q_values": ("{text} values aren't numbers (ignored) and {neg} are negative (returns? errors?).",
                 "{text} valori non sono numeri (ignorati) e {neg} sono negativi (resi? errori?)."),
    "q_zeros_ok": ("no zero periods.", "nessun periodo a zero."),
    "q_zeros_some": ("{share} of periods are zero (longest run: {run}). Looks normal.",
                     "{share} dei periodi è a zero (sequenza più lunga: {run}). Sembra normale."),
    "q_zeros_warn": ("{share} of periods are zero, with a run of {run} in a row: possible stock-outs or "
                     "closures. Lost sales aren't lack of demand.",
                     "{share} dei periodi è a zero, con {run} di fila: possibili rotture di stock o chiusure. "
                     "Le vendite perse non sono mancanza di domanda."),
    "q_history_ok": ("{years} years ({n} points): enough to learn the patterns.",
                     "{years} anni ({n} punti): abbastanza per imparare gli andamenti."),
    "q_history_warn": ("only {years} years ({n} points): yearly patterns can't be learned reliably.",
                       "solo {years} anni ({n} punti): gli andamenti annuali non si imparano in modo affidabile."),
    "q_history_bad": ("only {n} points: less than two full seasons of {m} steps, so seasonal patterns can't be "
                      "learned. Use a shorter season length or more history.",
                      "solo {n} punti: meno di due stagioni complete da {m} periodi, quindi la stagionalità non si "
                      "può imparare. Usa una stagionalità più corta o più storico."),

    # --- Overview ------------------------------------------------------------------
    "k_points": ("Data points", "Punti dati"),
    "k_avg": ("Average", "Media"),
    "k_min": ("Lowest", "Minimo"),
    "k_max": ("Highest", "Massimo"),
    "k_growth_yoy": ("Growth, last 12 months", "Crescita ultimi 12 mesi"),
    "k_growth_trend": ("Trend per year", "Tendenza annua"),
    "k_growth_help": ("Growth of the last year vs. the year before; with less than 2 years of data, the "
                      "straight-line trend per year instead.",
                      "Crescita dell'ultimo anno rispetto al precedente; con meno di 2 anni di dati, la tendenza "
                      "lineare annua."),
    "ov_line": ("Over time", "Nel tempo"),
    "ov_year": ("Year over year", "Anno su anno"),
    "ov_calendar": ("Calendar", "Calendario"),
    "ov_dist": ("Distribution", "Distribuzione"),
    "ov_growth": ("Growth", "Crescita"),
    "ov_year_need": ("Needs data from at least two different years.", "Servono dati di almeno due anni diversi."),
    "ov_year_caption": ("Each year is one line on the same Jan–Dec axis: the gap between lines is growth, the "
                        "shape is the yearly season.",
                        "Ogni anno è una linea sullo stesso asse gen–dic: la distanza tra le linee è la crescita, "
                        "la forma è la stagionalità annuale."),
    "ov_year_smoothed": ("Lines show a 7-day average so they're easier to read.",
                         "Le linee mostrano una media su 7 giorni per leggerle meglio."),
    "ov_calendar_need": ("Not available for yearly data.", "Non disponibile per dati annuali."),
    "ov_calendar_caption": ("Darker = higher. Look for stripes (a regular rhythm) and pale spots (holidays, "
                            "closures, missing data).",
                            "Più scuro = più alto. Cerca le strisce (un ritmo regolare) e le macchie chiare "
                            "(festività, chiusure, dati mancanti)."),
    "ov_hist": ("How often each value occurs", "Quanto spesso compare ogni valore"),
    "ov_box": ("Spread by position in the {cycle} pattern", "Dispersione per posizione nella stagionalità {cycle}"),
    "ov_dist_caption": ("Boxes show the middle half of the values; dots are unusually high or low points.",
                        "I box mostrano la metà centrale dei valori; i punti sono valori insolitamente alti o "
                        "bassi."),
    "ov_growth_need": ("Needs a bit more than two years of data (each point compares 12 months with the 12 "
                       "before).",
                       "Servono poco più di due anni di dati (ogni punto confronta 12 mesi con i 12 "
                       "precedenti)."),
    "ov_growth_caption": ("Rolling 12-month total vs. the same 12 months a year earlier. Above zero = growing.",
                          "Totale mobile di 12 mesi rispetto agli stessi 12 mesi dell'anno prima. Sopra lo zero = "
                          "crescita."),
    "show_ma": ("Moving average", "Media mobile"),
    "ma_window": ("Moving average window (time steps)", "Finestra della media mobile (periodi)"),
    "ma_name": ("{w}-step moving average", "Media mobile a {w} periodi"),
    "std_band": ("± 1 std. dev.", "± 1 dev. standard"),
    "compare_all": ("Compare all series", "Confronta tutte le serie"),
    "normalise": ("Show as % of each series' average", "Mostra come % della media di ogni serie"),
    "normalise_help": ("Puts big and small series on the same scale.",
                       "Mette serie grandi e piccole sulla stessa scala."),
    "see_data": ("See the cleaned data", "Vedi i dati puliti"),

    # --- Patterns ----------------------------------------------------------------
    "p_cycles": ("Repeating seasons found", "Stagionalità ricorrenti trovate"),
    "p_no_cycle": ("none clear", "nessuna chiara"),
    "p_expert": ("Show technical details (statistical tests)", "Mostra dettagli tecnici (test statistici)"),
    "p_decomp": ("Trend, seasonality and noise", "Tendenza, stagionalità e rumore"),
    "p_need_seasons": ("To split the series into trend + seasonality I need at least two full seasons ({n} points "
                       "with season length {m}). Try a smaller season length in the sidebar.",
                       "Per separare tendenza e stagionalità servono almeno due stagioni complete ({n} punti con "
                       "stagionalità {m}). Prova una stagionalità più corta nella barra laterale."),
    "p_observed": ("Observed", "Osservato"),
    "p_trend": ("Trend", "Tendenza"),
    "p_seasonal": ("Seasonal", "Stagionale"),
    "p_noise": ("Noise (residual)", "Rumore (residuo)"),
    "p_trend_strength": ("Trend strength", "Forza della tendenza"),
    "p_season_strength": ("Seasonality strength", "Forza della stagionalità"),
    "p_strength_caption": ("0 = no pattern at all, 1 = perfectly clean pattern. Above ~0.6 is a pattern worth "
                           "modelling.",
                           "0 = nessuno schema, 1 = schema perfettamente regolare. Sopra ~0,6 è uno schema da "
                           "modellare."),
    "s_very_strong": ("very strong", "molto forte"),
    "s_strong": ("strong", "forte"),
    "s_moderate": ("moderate", "moderata"),
    "s_weak": ("weak", "debole"),
    "p_profile": ("Average seasonal pattern", "Schema stagionale medio"),
    "p_vs_trend": ("Above / below trend", "Sopra / sotto la tendenza"),
    "p_profile_text": ("Typically the **highest** point of the season is **{top}** ({top_v} vs. trend) and the "
                       "**lowest** is **{low}** ({low_v}).",
                       "In genere il punto **più alto** della stagione è **{top}** ({top_v} rispetto alla "
                       "tendenza) e il **più basso** è **{low}** ({low_v})."),
    "p_profile_text_h": ("Typically the **highest** point of the day is at **{top}** ({top_v} vs. trend) and the "
                         "**lowest** at **{low}** ({low_v}).",
                         "In genere il punto **più alto** della giornata è alle **{top}** ({top_v} rispetto alla "
                         "tendenza) e il **più basso** alle **{low}** ({low_v})."),
    "p_stationarity": ("Is the series stable over time? (stationarity)",
                       "La serie è stabile nel tempo? (stazionarietà)"),
    # What the ADF test really checks: whether the level wanders off (a "unit root"). It ignores seasonality, and
    # FPP 9.1 says a seasonal series is not stationary, so the wording never calls a series simply "stationary".
    "p_stationary": ("**No wandering level** (ADF test p-value = {p}): the average doesn't drift away over time. "
                     "Seasonal ups and downs can still be there, so strictly the series may not be 'stationary'.",
                     "**Nessun livello che vaga** (test ADF, p-value = {p}): la media non si allontana nel tempo. "
                     "Possono esserci comunque alti e bassi stagionali, quindi a rigore la serie potrebbe non "
                     "essere 'stazionaria'."),
    "p_not_stationary": ("**Wandering level** (ADF test p-value = {p}): the average drifts over time (a trend or "
                         "drift), so the series is not stationary. Forecasting models handle this by looking at "
                         "step-to-step changes.",
                         "**Livello che vaga** (test ADF, p-value = {p}): la media si sposta nel tempo (tendenza o "
                         "deriva), quindi la serie non è stazionaria. I modelli lo gestiscono guardando le "
                         "variazioni tra un periodo e l'altro."),
    "p_adf_failed": ("Couldn't run the stationarity test: {err}", "Impossibile eseguire il test: {err}"),
    "p_autocorr": ("Does the past predict the future? (autocorrelation)",
                   "Il passato aiuta a prevedere il futuro? (autocorrelazione)"),
    "p_acf": ("Autocorrelation (ACF)", "Autocorrelazione (ACF)"),
    "p_pacf": ("Partial autocorrelation (PACF)", "Autocorrelazione parziale (PACF)"),
    "p_lag": ("Lag (steps back in time)", "Ritardo (periodi indietro)"),
    "p_autocorr_caption": ("Dark bars stick out of the dotted band: those lags carry real information. A spike at "
                           "lag {m} means the value one season ago helps predict today.",
                           "Le barre scure escono dalla fascia tratteggiata: quei ritardi contengono informazione "
                           "utile. Un picco al ritardo {m} significa che il valore di una stagione fa aiuta a "
                           "prevedere oggi."),

    # --- Forecastability [DFBP ch.10, MMTSF ch.2] -----------------------------------
    "dc_title": ("Demand type", "Tipo di domanda"),
    "dc_smooth": ("Smooth", "Regolare"),
    "dc_erratic": ("Erratic", "Irregolare"),
    "dc_intermittent": ("Intermittent", "Intermittente"),
    "dc_lumpy": ("Lumpy", "Sporadica"),
    "dc_help": ("Based on how often periods are zero and how much the non-zero values jump around (the ADI-CV² "
                "grid). Variation is measured around the trend and the seasonal pattern, so a strong but regular "
                "season doesn't count as 'erratic'.",
                "Basato su quanto spesso i periodi sono a zero e quanto variano i valori non nulli (griglia "
                "ADI-CV²). La variabilità è misurata attorno a tendenza e stagionalità, così una stagionalità forte "
                "ma regolare non conta come 'irregolare'."),
    "dc_text_smooth": ("**Smooth**: sales happen in almost every period and stay close to their usual pattern. "
                       "Standard models usually work well.",
                       "**Regolare**: si vende quasi in ogni periodo e i valori restano vicini al solito schema. "
                       "I modelli standard di solito funzionano bene."),
    "dc_text_erratic": ("**Erratic**: sales happen in most periods but jump around a lot (promotions? big "
                        "orders?). Expect wider uncertainty; outside factors can help.",
                        "**Irregolare**: si vende nella maggior parte dei periodi ma con forti salti (promozioni? "
                        "grandi ordini?). Aspettati più incertezza; i fattori esterni possono aiutare."),
    "dc_text_intermittent": ("**Intermittent**: many periods have no sales, but the sizes are fairly steady. "
                             "Special methods (Croston) forecast the average rate rather than each period.",
                             "**Intermittente**: molti periodi senza vendite, ma quantità abbastanza costanti. "
                             "Metodi specifici (Croston) prevedono il ritmo medio, non ogni singolo periodo."),
    "dc_text_lumpy": ("**Lumpy**: many periods with no sales, and very different sizes when sales do happen. The "
                      "hardest type: focus on totals over longer periods.",
                      "**Sporadica**: molti periodi senza vendite e quantità molto diverse quando ci sono. Il tipo "
                      "più difficile: meglio ragionare su totali di periodi più lunghi."),
    "dc_caption": ("Average gap between non-zero periods (ADI) = {adi}; variability of non-zero values (CV²) = "
                   "{cv2}. Thresholds: 1.32 and 0.49.",
                   "Intervallo medio tra periodi non nulli (ADI) = {adi}; variabilità dei valori non nulli (CV²) "
                   "= {cv2}. Soglie: 1,32 e 0,49."),
    "bm_error": ("Error of a simple average", "Errore di una media semplice"),
    "bm_error_help": ("How far a simple moving average missed when tested on the recent past (total error ÷ total "
                      "actual). The lower it is, the easier the series. Any real model should beat it.",
                      "Di quanto ha sbagliato una semplice media mobile, testata sul passato recente (errore "
                      "totale ÷ valore reale totale). Più è basso, più la serie è facile. Ogni modello vero "
                      "dovrebbe batterla."),
    "bm_bias": ("…too high (+) or too low (−)", "…troppo alta (+) o bassa (−)"),
    "bm_bias_help": ("On average, did the simple average overshoot (+) or undershoot (−) the real values?",
                     "In media, la media semplice ha sovrastimato (+) o sottostimato (−) i valori reali?"),
    "bm_caption": ("Benchmark: {desc}, tested {folds} times on blocks of {h} steps, each time using only the data "
                   "before the block.",
                   "Riferimento: {desc}, testato {folds} volte su blocchi di {h} periodi, usando ogni volta solo i "
                   "dati precedenti."),
    "bm_seasonal": ("average of the same position in the last {k} seasons ({cycle})",
                    "media della stessa posizione nelle ultime {k} stagioni ({cycle})"),
    "bm_plain": ("average of the last {k} points", "media degli ultimi {k} punti"),
    "bm_need": ("Not enough history to test a simple average yet.",
                "Storico non sufficiente per testare una media semplice."),
    "fc_easy": ("Easy", "Facile"),
    "fc_moderate": ("Moderate", "Media"),
    "fc_hard": ("Hard", "Difficile"),

    # --- Drivers [MMTSF ch.7, DFBP ch.15] -------------------------------------------
    "dr_none": ("No outside factors selected. Pick factor columns or a holiday country in the sidebar to see "
                "what moves your numbers.",
                "Nessun fattore esterno selezionato. Scegli colonne di fattori o un Paese per le festività nella "
                "barra laterale per vedere cosa muove i numeri."),
    "dr_uplift": ("{name}: effect", "{name}: effetto"),
    "dr_uplift_help": ("Based on {n} periods, each compared with ordinary periods at the same point of the season "
                       "just before and after.",
                       "Basato su {n} periodi, ciascuno confrontato con periodi normali nello stesso punto della "
                       "stagione subito prima e dopo."),
    "dr_events_caption": ("Each event period is compared with ordinary periods in the same position of the {cycle} "
                          "pattern, 1–2 seasons before and after (e.g. the same weekday). A first look; the "
                          "Regression model measures it more precisely.",
                          "Ogni periodo con l'evento è confrontato con periodi normali nella stessa posizione della "
                          "stagionalità {cycle}, 1–2 stagioni prima e dopo (es. lo stesso giorno della settimana). Una prima "
                          "occhiata; il modello di Regressione lo misura con più precisione."),
    "dr_corr": ("**{name}**: correlation with the numbers **{r}** ({w}).",
                "**{name}**: correlazione con i numeri **{r}** ({w})."),
    "dr_strong": ("strong", "forte"),
    "dr_moderate": ("moderate", "moderata"),
    "dr_weak": ("weak", "debole"),
    "dr_caption": ("Correlation runs from −1 to +1. It shows that two things move together, not that one causes "
                   "the other.",
                   "La correlazione va da −1 a +1. Mostra che due cose si muovono insieme, non che una causi "
                   "l'altra."),

    # --- All series in Data analysis [DFBP ch.5, 11, 13] -----------------------------
    "ser_overview": ("Overview of every series", "Panoramica di ogni serie"),
    "ser_total": ("Total", "Totale"),
    "ser_growth": ("Growth / yr", "Crescita / anno"),
    "ser_pareto": ("Share of the total", "Quota sul totale"),
    "ser_share": ("Share", "Quota"),
    "ser_cum": ("Cumulative share", "Quota cumulata"),
    "ser_pareto_caption": ("Series sorted by size. The teal line shows how few series make most of the total: "
                           "that's where accuracy matters most.",
                           "Serie ordinate per dimensione. La linea verde acqua mostra quante poche serie fanno la "
                           "maggior parte del totale: lì la precisione conta di più."),
    "ser_map": ("Series map: trend and seasonality", "Mappa delle serie: tendenza e stagionalità"),
    "ser_map_caption": ("One dot per series. Top: a strong yearly or weekly rhythm. Right: a clear long-term rise or "
                        "fall. Bottom-left: mostly noise, the hardest to forecast. A dot far from the others behaves "
                        "differently: worth a look.",
                        "Un punto per serie. In alto: un ritmo annuale o settimanale forte. A destra: una crescita o "
                        "un calo di fondo chiaro. In basso a sinistra: soprattutto rumore, le più difficili da "
                        "prevedere. Un punto lontano dagli altri si comporta in modo diverso: merita uno sguardo."),
    "ser_similarity": ("Which series move together", "Quali serie si muovono insieme"),
    "ser_similarity_caption": ("Correlation between series: blue = they rise and fall together, red = opposite. "
                               "Similar series often share the same drivers.",
                               "Correlazione tra le serie: blu = salgono e scendono insieme, rosso = all'opposto. "
                               "Serie simili spesso hanno gli stessi fattori."),

    # --- Forecast tab notes from the analysis ----------------------------------------
    "f_quality_note": ("The Data analysis found {n} data problem(s), at least one serious. Check 'Data quality' "
                       "before trusting this forecast.",
                       "L'Analisi dei dati ha trovato {n} problema/i nei dati, almeno uno serio. Controlla "
                       "'Qualità dei dati' prima di fidarti di questa previsione."),
    "f_analysis_note": ("Using a {cycle} season of {m} steps ({src}).",
                        "Stagionalità {cycle} di {m} periodi ({src})."),
    "f_src_detected": ("found in the Data analysis", "trovata nell'Analisi dei dati"),
    "f_src_manual": ("set in the sidebar", "impostata nella barra laterale"),

    # --- Anomalies ---------------------------------------------------------------
    "a_title": ("Unusual spikes and drops", "Picchi e cali insoliti"),
    "a_intro": ("Each point is compared with what trend, seasonality and known factors (promotions, holidays) "
                "would predict. Points that are far off are flagged.",
                "Ogni punto viene confrontato con quanto prevedono tendenza, stagionalità e fattori noti "
                "(promozioni, festività). I punti molto distanti vengono segnalati."),
    "a_sensitivity": ("Sensitivity", "Sensibilità"),
    "sens_low": ("Low: only big surprises", "Bassa: solo grandi sorprese"),
    "sens_medium": ("Medium", "Media"),
    "sens_high": ("High: flag more", "Alta: segnala di più"),
    "a_tip": ("💡 Tip: select public holidays and outside factors (like promotions) in the sidebar, so expected "
              "events aren't flagged as anomalies.",
              "💡 Suggerimento: seleziona festività e fattori esterni (come le promozioni) nella barra laterale, "
              "così gli eventi previsti non vengono segnalati come anomalie."),
    "a_count": ("Anomalies found", "Anomalie trovate"),
    "a_share": ("Share of all points", "Quota sul totale"),
    "a_marker": ("Anomaly", "Anomalia"),
    "a_spike": ("⬆️ Spike", "⬆️ Picco"),
    "a_drop": ("⬇️ Drop", "⬇️ Calo"),
    "a_none": ("✅ No anomalies at this sensitivity.", "✅ Nessuna anomalia con questa sensibilità."),
    "a_table_caption": ("Worth a look: was there an event, a data error, a stock-out? Known causes can be added as "
                        "outside factors.",
                        "Da verificare: c'è stato un evento, un errore nei dati, una rottura di stock? Le cause "
                        "note si possono aggiungere come fattori esterni."),

    # --- Forecast ----------------------------------------------------------------
    # Hourly data: unusual hours grouped into events
    "a_weekly_note": ("Hourly data: the expected values follow both the daily and the weekly rhythm, so quiet "
                      "weekend mornings aren't flagged as drops.",
                      "Dati orari: i valori attesi seguono sia il ritmo giornaliero sia quello settimanale, così le "
                      "mattine tranquille del fine settimana non vengono segnalate come cali."),
    "a_events": ("Events found", "Eventi trovati"),
    "a_events_help": ("Unusual hours at most {gap} hours apart, all going the same way (all spikes or all drops), "
                      "count as one event.",
                      "Le ore insolite distanti al massimo {gap} ore, tutte nella stessa direzione (tutti picchi o "
                      "tutti cali), contano come un solo evento."),
    "a_hours": ("Unusual hours", "Ore insolite"),
    "a_share_hours": ("Share of all hours", "Quota sul totale delle ore"),
    "a_events_caption": ("One row per event: back-to-back unusual hours (a heatwave afternoon, an outage) are "
                         "grouped. The peak is the most unusual hour.",
                         "Una riga per evento: le ore insolite consecutive (un pomeriggio di caldo, un guasto) sono "
                         "raggruppate. Il picco è l'ora più insolita."),
    "col_start": ("Start", "Inizio"),
    "col_end": ("End", "Fine"),
    "col_hours": ("Unusual hours", "Ore insolite"),
    "col_peak": ("Peak", "Picco"),
    "col_actual_peak": ("Actual at peak", "Reale al picco"),
    "col_expected_peak": ("Expected at peak", "Atteso al picco"),
    "f_no_future_factors": ("Your file has no future rows for {cols}, so these factors are used to analyze the past "
                            "but not in the forecast. To use them, add rows with future dates, the factor values "
                            "filled in, and the value left empty.",
                            "Il file non ha righe future per {cols}: questi fattori servono ad analizzare il "
                            "passato ma non per la previsione. Per usarli, aggiungi righe con date future, i "
                            "fattori compilati e il valore vuoto."),
    "f_future_rows": ("Your file has future values of {cols} for {n} time steps, so the forecast can reach that "
                      "far.",
                      "Il file contiene valori futuri di {cols} per {n} periodi: la previsione può arrivare fin lì."),
    "f_horizon": ("How far ahead? (time steps)", "Quanto avanti? (periodi)"),
    "f_horizon_help": ("Pick how far ahead you need to decide, not as far as possible: usually the time it takes to "
                       "get new stock (lead time) plus the time until your next order or review. Further ahead = "
                       "less accurate.",
                       "Scegli quanto avanti ti serve per decidere, non il più lontano possibile: di solito il tempo "
                       "per ricevere nuova merce (lead time) più il tempo fino al prossimo ordine o revisione. Più "
                       "lontano = meno preciso."),
    "f_level": ("Uncertainty range", "Intervallo di incertezza"),
    "f_level_help": ("The shaded band should contain the real future value this % of the time.",
                     "La fascia colorata dovrebbe contenere il valore reale futuro in questa % dei casi."),
    "f_advanced": ("⚙️ Advanced: choose the models", "⚙️ Avanzate: scegli i modelli"),
    "f_models": ("Models to compare", "Modelli da confrontare"),
    "f_models_help": ("All models that suit your data run automatically. Untick any you don't want. The moving "
                      "average always runs: it's the benchmark every model has to beat.",
                      "Tutti i modelli adatti ai tuoi dati vengono eseguiti in automatico. Togli quelli che non "
                      "vuoi. La media mobile viene sempre eseguita: è il riferimento che ogni modello deve battere."),
    "m_ma": ("Moving average", "Media mobile"),
    "m_naive": ("Seasonal Naive", "Naive stagionale"),
    "m_ets": ("Exponential Smoothing", "Livellamento esponenziale"),
    "m_theta": ("Theta", "Theta"),
    "m_ces": ("Complex Exp. Smoothing", "Livellamento esp. complesso"),
    "m_arima": ("ARIMA", "ARIMA"),
    "m_mstl": ("MSTL (several seasons)", "MSTL (più stagionalità)"),
    "m_bottom_up": ("Sum of the series", "Somma delle serie"),
    "m_croston": ("Croston (many zeros)", "Croston (molti zeri)"),
    "m_regression": ("Regression", "Regressione"),
    "m_lgbm": ("LightGBM (machine learning)", "LightGBM (machine learning)"),
    "m_lgbm_global": ("LightGBM, all series together", "LightGBM, tutte le serie insieme"),
    "m_combo": ("Combination of top 3", "Combinazione dei migliori 3"),
    "f_little_history": ("There isn't much history to learn from, so treat these forecasts with caution.",
                         "C'è poco storico da cui imparare: usa queste previsioni con cautela."),
    "f_too_short": ("Not enough history to test models on the past. Add more data or pick a shorter season length.",
                    "Storico insufficiente per testare i modelli sul passato. Aggiungi dati o scegli una "
                    "stagionalità più corta."),
    "f_training": ("Testing the models…", "Test dei modelli in corso…"),
    "f_running": ("Testing {model}…", "Test di {model}…"),
    "f_done": ("Done", "Fatto"),
    "f_trained": ("{n} models tested on your past data", "{n} modelli testati sui tuoi dati passati"),
    "f_model_failed": ("{model} failed: {err}", "{model} non riuscito: {err}"),
    "f_step1": ("Step 1 · Which model would have done best?", "Passo 1 · Quale modello avrebbe funzionato meglio?"),
    "f_step1_caption": ("Each model was tested {folds} times: it was trained **without** a block of {n} recent "
                        "points and asked to predict it, using only the data before the block. The scores below "
                        "cover all the blocks together.",
                        "Ogni modello è stato testato {folds} volte: addestrato **senza** un blocco di {n} punti "
                        "recenti e chiamato a prevederlo, usando solo i dati precedenti. I punteggi qui sotto "
                        "riguardano tutti i blocchi insieme."),
    "f_verdict": ("🏆 **{model}** is the best choice: **{fva} smaller error** than a simple moving average "
                  "(the benchmark).",
                  "🏆 **{model}** è la scelta migliore: **errore ridotto di {fva}** rispetto a una semplice media "
                  "mobile (il riferimento)."),
    "f_verdict_bench": ("No model beat a simple moving average on your data, so the app uses the **moving "
                        "average**. That's normal for very irregular series: a simple, steady forecast is the safest "
                        "choice here.",
                        "Nessun modello ha battuto una semplice media mobile sui tuoi dati, quindi l'app usa la "
                        "**media mobile**. È normale per serie molto irregolari: una previsione semplice e stabile è "
                        "la scelta più sicura."),
    "f_accuracy": ("In the tests it was off by **{e}** of actual volume on average; {bias}",
                   "Nei test l'errore è stato pari a **{e}** del volume reale; {bias}"),
    "f_bias_ok": ("with no tendency to forecast too high or too low.",
                  "senza tendenza a prevedere troppo alto o troppo basso."),
    "f_bias_high": ("forecasts ran **{p} too high** overall.", "nel complesso le previsioni erano **{p} troppo alte**."),
    "f_bias_low": ("forecasts ran **{p} too low** overall.", "nel complesso le previsioni erano **{p} troppo basse**."),
    "f_bias_warn": ("This bias is above 5%: forecasts lean consistently one way, which leads to too much or too "
                    "little stock over time. Check for a recent change in the business (new trend, lost customer, "
                    "price change).",
                    "Questa distorsione supera il 5%: le previsioni pendono sempre dalla stessa parte, il che porta "
                    "nel tempo a troppa o troppo poca merce. Verifica se c'è stato un cambiamento recente (nuova "
                    "tendenza, cliente perso, variazione di prezzo)."),
    "f_bench_tag": ("benchmark", "riferimento"),
    "f_settings": ("Settings", "Impostazioni"),
    "f_col_error": ("Error %", "Errore %"),
    "f_col_error_help": ("Total error ÷ total actual volume (MAE%, also called WAPE). Lower = better. Unlike MAPE, "
                         "it isn't distorted by small or zero values.",
                         "Errore totale ÷ volume reale totale (MAE%, detto anche WAPE). Più basso = meglio. A "
                         "differenza del MAPE, non è falsato da valori piccoli o nulli."),
    "f_col_bias": ("Bias %", "Distorsione %"),
    "f_col_bias_help": ("Do forecasts lean one way? + = too high, − = too low, as a % of actual volume. Close to 0 "
                        "is best; beyond ±5% is shown in amber.",
                        "Le previsioni pendono da una parte? + = troppo alte, − = troppo basse, in % del volume "
                        "reale. Meglio vicino a 0; oltre ±5% è evidenziato in arancione."),
    "f_col_cover": ("In {level}% band", "Nella fascia {level}%"),
    "f_col_cover_help": ("Share of real values that fell inside the uncertainty band in the tests. Ideally close to "
                         "the chosen level.",
                         "Quota di valori reali caduti dentro la fascia di incertezza nei test. Idealmente vicina "
                         "al livello scelto."),
    "f_col_score": ("Score (MAE + |Bias|)", "Punteggio (MAE + |Distorsione|)"),
    "f_more_scores": ("More scores (for experts)", "Altri punteggi (per esperti)"),
    "f_more_scores_caption": ("MAE and RMSE are in your data's units; RMSE punishes big misses more. MAPE skips "
                              "zero values. MASE below 1 = better than repeating the last season; Winkler rates the band (lower = narrow "
                              "and still right). The best model has the lowest score = MAE + |average bias|, so it's "
                              "both accurate and balanced.",
                              "MAE e RMSE sono nelle unità dei tuoi dati; l'RMSE penalizza di più i grandi errori. "
                              "Il MAPE ignora i valori a zero. MASE sotto 1 = meglio che ripetere l'ultima stagione; il Winkler valuta la "
                              "fascia (più basso = stretta e comunque giusta). Il modello migliore ha il punteggio più basso = MAE + "
                              "|distorsione media|, quindi è preciso ed equilibrato."),
    "f_skipped": ("Not used for this series: {models}.", "Non usati per questa serie: {models}."),
    "skip_mstl": ("needs two seasons, such as weekly + yearly, with enough history",
                  "servono due stagionalità, es. settimanale + annuale, con storico sufficiente"),
    "skip_croston": ("only for series with many zero periods", "solo per serie con molti periodi a zero"),
    "skip_naive": ("needs a repeating season", "serve una stagionalità ricorrente"),
    "skip_lgbm": ("needs more history to learn from", "serve più storico da cui imparare"),
    "f_tests_caption": ("Dashed lines: what each model predicted in the test blocks (dotted lines mark where each "
                        "block starts). The best model and the benchmark are shown; click a name in the legend to "
                        "show the others.",
                        "Linee tratteggiate: cosa ha previsto ogni modello nei blocchi di test (le linee puntinate "
                        "segnano l'inizio di ogni blocco). Sono mostrati il modello migliore e il riferimento; clicca "
                        "un nome nella legenda per vedere gli altri."),
    "f_by_step": ("Error by steps ahead", "Errore per periodi in avanti"),
    "f_steps_ahead": ("Steps ahead", "Periodi in avanti"),
    "f_by_step_caption": ("How the error changes the further ahead the model looks. Usually it grows: plan with "
                          "more caution for later periods.",
                          "Come cambia l'errore man mano che il modello guarda più avanti. Di solito cresce: "
                          "pianifica con più prudenza i periodi lontani."),
    "f_band_check": ("Is the band honest?", "La fascia è affidabile?"),
    "f_band_inside": ("Real values inside the {level}% band", "Valori reali nella fascia {level}%"),
    "f_band_ok": ("Close to the {level}% target: the band can be trusted.",
                  "Vicino all'obiettivo del {level}%: la fascia è affidabile."),
    "f_band_low": ("Well below the {level}% target: the real range of outcomes is probably wider than the band "
                   "shows.",
                   "Molto sotto l'obiettivo del {level}%: la gamma reale dei risultati è probabilmente più ampia "
                   "della fascia."),
    "f_band_how": ("The band is built from each model's own errors in the tests, so it reflects how wrong the model "
                   "really was. Each test block is checked with a band made from the other blocks only.",
                   "La fascia è costruita dagli errori di ciascun modello nei test, quindi riflette quanto ha "
                   "sbagliato davvero. Ogni blocco di test è verificato con una fascia costruita solo dagli altri "
                   "blocchi."),
    "f_drivers": ("What drives the numbers", "Cosa influenza i numeri"),
    "f_holiday_factor": ("Public holiday", "Festività"),
    "f_drivers_caption": ("Estimated effect of each factor per time step, from the regression model (e.g. +150 = "
                          "a promo day adds about 150).",
                          "Effetto stimato di ogni fattore per periodo, dal modello di regressione (es. +150 = un "
                          "giorno di promo aggiunge circa 150)."),
    "f_step2": ("Step 2 · The forecast", "Passo 2 · La previsione"),
    "f_show_model": ("Model to show", "Modello da mostrare"),
    "f_best_tag": ("(best)", "(migliore)"),
    "f_history": ("History", "Storico"),
    "f_range": ("{level}% range", "Intervallo {level}%"),
    "f_forecast": ("Forecast", "Previsione"),
    "f_next": ("Next step ({d})", "Prossimo periodo ({d})"),
    "f_last": ("Last step ({d})", "Ultimo periodo ({d})"),
    "f_vs_today": ("{p} vs. today", "{p} rispetto a oggi"),
    "f_total": ("Total over {n} steps", "Totale su {n} periodi"),
    "f_average": ("Average over {n} steps", "Media su {n} periodi"),
    "f_see_numbers": ("See the forecast numbers", "Vedi i numeri della previsione"),
    "note_naive": ("repeats the last season ({m} steps)", "ripete l'ultima stagione ({m} periodi)"),
    # Exponential smoothing in plain words: ETS(Error, Trend, Season) [FPP 8.4]
    "ets_t_N": ("no trend", "senza tendenza"),
    "ets_t_A": ("straight trend", "tendenza lineare"),
    "ets_t_Ad": ("damped trend", "tendenza smorzata"),
    "ets_t_M": ("trend growing by a %", "tendenza che cresce in %"),
    "ets_t_Md": ("damped % trend", "tendenza in % smorzata"),
    "ets_s_N": ("no season", "senza stagionalità"),
    "ets_s_A": ("steady season", "stagionalità costante"),
    "ets_s_M": ("season grows with the level", "stagionalità che cresce con il livello"),
    "note_season": ("with {cycle} season", "con stagionalità {cycle}"),
    "note_no_season": ("no season", "senza stagionalità"),
    "note_mstl": ("{cycles} seasons + trend", "stagionalità {cycles} + tendenza"),
    "note_bottom_up": ("adds up the {n} series' chosen forecasts (bottom-up)",
                       "somma le previsioni scelte delle {n} serie (bottom-up)"),
    "note_croston": ("average demand rate", "ritmo medio della domanda"),
    "note_combo": ("average of {models}", "media di {models}"),
    "note_lgbm": ("leans most on: {top}", "si basa soprattutto su: {top}"),
    "note_lgbm_global": ("one model learned from {n} series", "un modello imparato da {n} serie"),
    "feat_step": ("steps ahead", "periodi avanti"),
    "feat_level_change": ("recent trend", "andamento recente"),
    "feat_same_season": ("same point of the last season", "stesso punto dell'ultima stagione"),
    "feat_last_year": ("same day last year", "stesso giorno dell'anno scorso"),
    "feat_recent": ("latest values", "ultimi valori"),
    "feat_month": ("month", "mese"),
    "feat_weekday": ("day of the week", "giorno della settimana"),
    "feat_day": ("day of the month", "giorno del mese"),
    "feat_yearday": ("time of year", "periodo dell'anno"),
    "feat_hour": ("hour", "ora"),
    "feat_week": ("week of the year", "settimana dell'anno"),
    "feat_quarter": ("quarter", "trimestre"),
    "feat_series": ("which series", "quale serie"),
    "note_with_factors": (" + {n} factor(s)", " + {n} fattore/i"),
    "note_reg": ("trend + seasonality", "tendenza + stagionalità"),
    "note_reg_yearly": (" + yearly shape", " + andamento annuale"),
    "dl_report": ("Download Excel report", "Scarica il report Excel"),
    "dl_report_caption": ("Summary, data analysis, forecast with chart, model comparison, anomalies, and "
                          "all-series results if you've run them.",
                          "Riepilogo, analisi dei dati, previsione con grafico, confronto modelli, anomalie e "
                          "risultati di tutte le serie, se calcolati."),

    # --- All series --------------------------------------------------------------
    "all_need_multiple": ("This dataset has only one series. Pick a column that names each series in the sidebar, "
                          "or upload a file with several number columns.",
                          "Questo dataset contiene una sola serie. Scegli nella barra laterale una colonna che "
                          "identifica le serie, oppure carica un file con più colonne numeriche."),
    "all_intro": ("Forecast all {n} series in one go. Each series gets its most accurate model automatically.",
                  "Prevedi tutte le {n} serie in un colpo solo. Per ogni serie viene scelto automaticamente il "
                  "modello più preciso."),
    "all_models_help": ("ARIMA is left out by default because it's the slowest; add it if you have few series. "
                        "The moving average (benchmark) always runs.",
                        "ARIMA è escluso di default perché è il più lento: aggiungilo se hai poche serie. La media "
                        "mobile (riferimento) viene sempre eseguita."),
    "all_fva": ("Better than benchmark", "Meglio del riferimento"),
    "all_fva_help": ("How much smaller the best model's error (+ bias) is than a simple moving average's. 0% = the "
                     "benchmark itself was the best choice.",
                     "Di quanto l'errore (+ distorsione) del modello migliore è più basso di quello di una semplice "
                     "media mobile. 0% = il riferimento stesso era la scelta migliore."),
    "all_run": ("▶️ Forecast all series", "▶️ Prevedi tutte le serie"),
    "all_running": ("Working on {name}…", "Elaborazione di {name}…"),
    "all_too_short": ("too little data", "dati insufficienti"),
    "all_failed": ("all models failed", "tutti i modelli non riusciti"),
    "all_press_run": ("Press the button to run the forecasts.", "Premi il pulsante per calcolare le previsioni."),
    "all_total": ("total", "totale"),
    "all_avg": ("average", "media"),
    "all_series": ("Series", "Serie"),
    "all_best": ("Best model", "Modello migliore"),
    "all_last": ("Last {n} steps ({w})", "Ultimi {n} periodi ({w})"),
    "all_next": ("Next {n} steps ({w})", "Prossimi {n} periodi ({w})"),
    "all_change": ("Expected change", "Variazione attesa"),
    "all_last_year": ("Same period last year ({w})", "Stesso periodo anno precedente ({w})"),
    "all_vs_last_year": ("next period vs. the same period last year", "prossimo periodo vs. stesso periodo dell'anno scorso"),
    "all_vs_recent": ("next period vs. the most recent one", "prossimo periodo vs. quello più recente"),
    "all_forecasts": ("Forecasts", "Previsioni"),

    # --- Excel report --------------------------------------------------------------
    "r_title": ("Forecast report", "Report di previsione"),
    "r_sheet_summary": ("Summary", "Riepilogo"),
    "r_sheet_forecast": ("Forecast", "Previsione"),
    "r_sheet_models": ("Models", "Modelli"),
    "r_sheet_anomalies": ("Anomalies", "Anomalie"),
    "r_sheet_all": ("All series", "Tutte le serie"),
    "r_sheet_all_fc": ("All forecasts", "Tutte le previsioni"),
    "r_chart_title": ("History and forecast", "Storico e previsione"),
    "r_model": ("Model", "Modello"),
    "r_steps": ("Steps", "Periodi"),
    "r_dataset": ("Dataset", "Dataset"),
    "r_series": ("Series", "Serie"),
    "r_model_shown": ("Model in this report", "Modello nel report"),
    "r_best_model": ("Most accurate model", "Modello più preciso"),
    "r_fva": ("Better than a simple moving average by", "Migliore di una semplice media mobile del"),
    "r_tests": ("Tested on", "Testato su"),
    "r_tests_value": ("{folds} blocks of {n} steps", "{folds} blocchi da {n} periodi"),
    "r_anomalies": ("Anomalies found", "Anomalie trovate"),
    "r_events_value": ("{events} events ({hours} unusual hours)", "{events} eventi ({hours} ore insolite)"),
    "r_generated": ("Generated on", "Generato il"),

    # --- Phase 2: optional columns (out of stock, my forecast, price) ---
    "opt_series_are": ("Each series is a…", "Ogni serie è un…"),
    "opt_series_item": ("item (product)", "articolo (prodotto)"),
    "opt_series_site": ("site (shop, warehouse)", "sito (negozio, magazzino)"),
    "opt_series_are_help": ("Only for the forecast CSV: the series name goes in its 'item' or 'site' column, so "
                            "other tools reading the file know what it is.",
                            "Solo per il CSV della previsione: il nome della serie va nella colonna 'item' o 'site', "
                            "così altri strumenti che leggono il file sanno cos'è."),
    "opt_unit": ("Unit of measure", "Unità di misura"),
    "opt_unit_ph": ("e.g. pieces, boxes, kg", "es. pezzi, casse, kg"),
    "opt_unit_help": ("Optional. Written in the 'unit' column of the forecast CSV.",
                      "Facoltativa. Scritta nella colonna 'unit' del CSV della previsione."),
    "dl_forecast_csv": ("⬇️ Download forecast CSV", "⬇️ Scarica il CSV della previsione"),
    "sb_optional": ("Optional columns", "Colonne facoltative"),
    "opt_none": ("— not used —", "— non usata —"),
    "opt_stockout": ("Out of stock (1 = yes)", "Esaurito (1 = sì)"),
    "opt_stockout_help": ("A column that is 1 (or above 0) when the product was out of stock. Those sales "
                          "don't show real demand, so the app treats them as missing and estimates them.",
                          "Una colonna che vale 1 (o più di 0) quando il prodotto era esaurito. Quelle vendite "
                          "non mostrano la domanda reale: l'app le considera mancanti e le stima."),
    "opt_planner": ("My forecast", "La mia previsione"),
    "opt_planner_help": ("Your own (or your planners') forecast. The app checks whether its models beat it "
                         "on the same test periods, and shows it next to the new forecast.",
                         "La tua previsione (o quella dei tuoi pianificatori). L'app verifica se i modelli "
                         "la battono sugli stessi periodi di test e la mostra accanto alla nuova previsione."),
    "opt_price": ("Price", "Prezzo"),
    "opt_price_help": ("Average price per unit. Used in 'All series' to weigh each series by its value "
                       "(units × price) instead of units. You can also add it as an outside factor.",
                       "Prezzo medio per unità. Usato in 'Tutte le serie' per pesare ogni serie per valore "
                       "(unità × prezzo) invece che per unità. Puoi aggiungerlo anche come fattore esterno."),
    "q_stockout": ("{n} periods were marked out of stock: their demand was estimated instead of using the "
                   "low sales.",
                   "{n} periodi sono segnati come esauriti: la domanda è stata stimata invece di usare le "
                   "vendite basse."),
    "q_stockout_none": ("no periods marked out of stock.", "nessun periodo segnato come esaurito."),
    "so_marker": ("Out of stock (estimated)", "Esaurito (stimato)"),
    "pl_title": ("Your forecast vs the app", "La tua previsione contro l'app"),
    "pl_no_overlap": ("Your forecast doesn't cover the test periods, so it can't be compared yet.",
                      "La tua previsione non copre i periodi di test, quindi non si può ancora confrontare."),
    "pl_yours": ("Your forecast: error", "La tua previsione: errore"),
    "pl_yours_line": ("Your forecast", "La tua previsione"),
    "pl_model": ("{model}: error", "{model}: errore"),
    "pl_bias": ("bias {b}", "distorsione {b}"),
    "pl_fva": ("Value added by the app", "Valore aggiunto dall'app"),
    "pl_fva_help": ("How much lower the app's error (error + |bias|) is than yours, on the same periods. "
                    "Negative means your forecast was better.",
                    "Di quanto l'errore dell'app (errore + |distorsione|) è più basso del tuo, sugli stessi "
                    "periodi. Negativo significa che la tua previsione era migliore."),
    "pl_model_better": ("The app's model would have cut your forecast error by {p}.",
                        "Il modello dell'app avrebbe ridotto l'errore della tua previsione del {p}."),
    "pl_you_better": ("Your forecast was better by {p}: your knowledge adds value the data alone doesn't have.",
                      "La tua previsione era migliore del {p}: la tua conoscenza aggiunge valore che i soli "
                      "dati non hanno."),
    # --- Phase 2: lasting changes and cleaning anomalies ---
    "fi_shift": ("A **lasting change** around **{date}**: the level went {word} by **{p}** (from about {before} "
                 "to {after} per period) and stayed there.",
                 "Un **cambiamento duraturo** intorno al **{date}**: il livello è {word} del **{p}** (da circa "
                 "{before} a {after} per periodo) ed è rimasto lì."),
    "fi_shift_up": ("up", "salito"),
    "fi_shift_down": ("down", "sceso"),
    "sh_title": ("Lasting changes", "Cambiamenti duraturi"),
    "sh_caption": ("Unlike an anomaly (one odd period), here the series moved to a new normal: a competitor, a "
                   "price change, a lost or new customer. Seasonal swings, promotions and holidays are taken out first, "
                   "so they aren't mistaken for a change. The dashed line on the chart marks the change.",
                   "A differenza di un'anomalia (un periodo strano), qui la serie è passata a una nuova normalità: "
                   "un concorrente, un cambio di prezzo, un cliente perso o nuovo. Stagionalità, promozioni e festività "
                   "vengono tolte prima, così non vengono scambiate per un cambiamento. La linea tratteggiata sul "
                   "grafico segna il cambiamento."),
    "sh_none": ("✅ No lasting change of 10% or more (a change must hold for at least {w}).",
                "✅ Nessun cambiamento duraturo del 10% o più (un cambiamento deve durare almeno {w})."),
    "sh_hourly_off": ("ℹ️ Not checked on hourly data: hour-by-hour series (like energy use) swing with the weather "
                      "for days or weeks, and those spells look like lasting changes. To check, switch to daily, "
                      "weekly or monthly data under Time settings.",
                      "ℹ️ Non verificato sui dati orari: le serie ora per ora (come i consumi di energia) oscillano col "
                      "meteo per giorni o settimane, e questi periodi sembrano cambiamenti duraturi. Per verificarli, "
                      "passa a dati giornalieri, settimanali o mensili nelle Impostazioni temporali."),
    "sh_window_D": ("9 weeks", "9 settimane"),
    "sh_window_W": ("9 weeks", "9 settimane"),
    "sh_window_MS": ("4 months", "4 mesi"),
    "sh_window_QS": ("2 quarters", "2 trimestri"),
    "sh_window_YS": ("2 years", "2 anni"),
    "f_clean": ("Ignore flagged anomalies when forecasting", "Ignora le anomalie segnalate nella previsione"),
    "f_clean_help": ("Replaces the periods flagged in the Anomalies tab with their expected value before the "
                     "models learn. Use it when those surprises were one-offs that won't happen again.",
                     "Sostituisce i periodi segnalati nella scheda Anomalie con il loro valore atteso prima che i "
                     "modelli imparino. Usalo quando quelle sorprese erano casi isolati che non si ripeteranno."),
    "f_clean_on": ("Flagged anomalies replaced by their expected value before training: {n}.",
                   "Anomalie segnalate sostituite dal valore atteso prima dell'addestramento: {n}."),
    "f_shift_note": ("A lasting change was found around {date} (see Anomalies). Models that weigh recent data "
                     "more (exponential smoothing, LightGBM) usually adapt to it fastest.",
                     "È stato trovato un cambiamento duraturo intorno al {date} (vedi Anomalie). I modelli che "
                     "danno più peso ai dati recenti (livellamento esponenziale, LightGBM) di solito si adattano "
                     "più in fretta."),
    # --- Phase 2: All series (portfolio, ABC-XYZ, Total, global model) ---
    "all_global": ("Also try one LightGBM model for all series", "Prova anche un modello LightGBM per tutte le serie"),
    "all_global_help": ("Trains ONE machine-learning model on all series together, so similar series help each "
                        "other. It's kept for a series only if it beats that series' own best model in the tests.",
                        "Addestra UN modello di machine learning su tutte le serie insieme, così le serie simili si "
                        "aiutano a vicenda. Viene tenuto per una serie solo se nei test batte il suo miglior modello."),
    "all_running_global": ("Training one model on all series…", "Addestramento di un modello su tutte le serie…"),
    "all_global_won": ("The shared LightGBM model beat the single-series models for {n} series.",
                       "Il modello LightGBM condiviso ha battuto i modelli per singola serie in {n} serie."),
    "all_total_toggle": ("Add a Total row", "Aggiungi una riga Totale"),
    "all_total_help": ("Adds a Total row: all series added up. Its forecast is the sum of the series' own forecasts "
                       "(bottom-up), so the numbers always add up; on the sample this was also more accurate than "
                       "forecasting the Total on its own.",
                       "Aggiunge una riga Totale: tutte le serie sommate. La sua previsione è la somma delle "
                       "previsioni delle singole serie (bottom-up), così i numeri tornano sempre; sul campione è "
                       "stata anche più precisa della previsione del Totale da solo."),
    "all_total_name": ("Total", "Totale"),
    "all_class": ("Class", "Classe"),
    "all_class_help": ("ABC-XYZ class: letter 1 = importance (A = biggest), letter 2 = how hard to forecast "
                       "(X = easy, Z = hard). See the grid below.",
                       "Classe ABC-XYZ: lettera 1 = importanza (A = la più grande), lettera 2 = difficoltà di "
                       "previsione (X = facile, Z = difficile). Vedi la griglia sotto."),
    "pf_title": ("Your portfolio at a glance", "Il tuo portafoglio in sintesi"),
    "pf_error": ("Portfolio error ({w})", "Errore di portafoglio ({w})"),
    "pf_by_value": ("by value", "per valore"),
    "pf_by_volume": ("by volume", "per volume"),
    "pf_error_help": ("The errors of all series in the tests, added up and divided by total actual sales. Big "
                      "series count more, as they should.",
                      "Gli errori di tutte le serie nei test, sommati e divisi per le vendite reali totali. Le serie "
                      "grandi contano di più, com'è giusto."),
    "pf_value": ("Forecast value, next {n}", "Valore previsto, prossimi {n}"),
    "pf_value_help": ("Forecast units × price, summed over all series.",
                      "Unità previste × prezzo, sommate su tutte le serie."),
    "pf_value_col": ("Value, next {n}", "Valore, prossimi {n}"),
    "pf_caption_value": ("Weighted by value (units × price): an error on an expensive item counts more than the "
                         "same error on a cheap one.",
                         "Ponderato per valore (unità × prezzo): un errore su un articolo costoso conta più dello "
                         "stesso errore su uno economico."),
    "pf_caption_volume": ("Weighted by volume. Choose a price column (sidebar, Optional columns) to weigh by value "
                          "instead, which is fairer when items have very different prices.",
                          "Ponderato per volume. Scegli una colonna prezzo (barra laterale, Colonne facoltative) per "
                          "pesare per valore, più corretto quando gli articoli hanno prezzi molto diversi."),
    "abc_title": ("Where to focus: ABC-XYZ grid", "Dove concentrarsi: griglia ABC-XYZ"),
    "abc_row_X": ("X · easy to forecast", "X · facile da prevedere"),
    "abc_row_Y": ("Y · moderate", "Y · media"),
    "abc_row_Z": ("Z · hard to forecast", "Z · difficile da prevedere"),
    "abc_col_A": ("A · most important", "A · più importanti"),
    "abc_col_B": ("B", "B"),
    "abc_col_C": ("C · least important", "C · meno importanti"),
    "abc_caption": ("Importance comes from the forecast {base} (looking ahead, not at past sales): A = the series "
                    "making up the first {a}%, B = up to {b}%, C = the rest. Difficulty comes from how wrong a "
                    "simple average was in the tests: X under {x}%, Z over {z}%. Review the red corner first "
                    "(important and hard); the green corner can be left to the app.",
                    "L'importanza viene dal {base} previsto (guardando avanti, non alle vendite passate): A = le "
                    "serie che fanno il primo {a}%, B = quelle fino a quota {b}%, C = il resto. La difficoltà viene da quanto "
                    "ha sbagliato una semplice media nei test: X sotto il {x}%, Z oltre il {z}%. Controlla prima "
                    "l'angolo rosso (importanti e difficili); l'angolo verde si può lasciare all'app."),
    "abc_by_value": ("value", "valore"),
    "r_sheet_portfolio": ("Portfolio", "Portafoglio"),
    "r_sheet_shifts": ("Lasting changes", "Cambiamenti duraturi"),
    "r_shifts": ("Lasting changes", "Cambiamenti duraturi"),
    "sh_col_change": ("Change %", "Variazione %"),
    "sh_col_before": ("Typical level before", "Livello tipico prima"),
    "sh_col_after": ("Typical level after", "Livello tipico dopo"),
    "abc_by_volume": ("volume", "volume"),
    "pl_fva_ordinary": ("Value added, ordinary periods ({n})", "Valore aggiunto, periodi normali ({n})"),
    "pl_fva_events": ("Value added, event periods ({n})", "Valore aggiunto, periodi con eventi ({n})"),
    "pl_split_caption": ("Event periods = promotions, holidays or other 0/1 columns. Positive = the app was better, "
                         "negative = you were. Judgment usually helps most on events the data can't know about: "
                         "if you win only there, adjust the app's forecast just for those.",
                         "Periodi con eventi = promozioni, festività o altre colonne 0/1. Positivo = meglio l'app, "
                         "negativo = meglio tu. Il giudizio di solito aiuta soprattutto sugli eventi che i dati non "
                         "possono conoscere: se vinci solo lì, correggi la previsione dell'app solo per quelli."),
    "pl_caption": ("Compared on the {n} test periods where both exist.",
                   "Confronto sui {n} periodi di test in cui ci sono entrambe."),
}

TEXTS = {key: {"en": en, "it": it} for key, (en, it) in _T.items()}

HELP = {
    "en": """
### How to use this app
1. **Load data**: try the sample, or upload a CSV/Excel file with a date column and a number column.
   Italian-style dates and numbers (`31/12/2024`, `1.234,5`) are understood.
2. **Pick the columns** in the sidebar: the date, the value to forecast and, for files with many products
   or shops in one column, the column that names each series.
3. **Data analysis**: look before you forecast. Key findings at the top, then data quality, an overview,
   trend and seasonality, how predictable the series is and what drives it.
4. **Anomalies**: one-off surprises (a special event, a data error) and **lasting changes** (a new normal).
5. **Forecast**: every suitable model is tested on your recent past; the most accurate one forecasts the
   future. Download everything as an **Excel report**.
6. **All series**: forecast every product/shop at once, see the portfolio's accuracy and where to focus.

### Optional columns (sidebar)
| Column | What it does |
|---|---|
| **Outside factors** | Promotions, prices, weather… To use them in the forecast, add rows with future dates, the factor filled in and the value left **empty**. Public holidays are added when you pick a country. |
| **Out of stock** | 1 on days the product wasn't available. Those sales don't show real demand, so they're estimated instead of copied (greyed crosses on the charts). |
| **My forecast** | Your own or your team's forecast. The app checks, on the same test periods, whether its model beats it. |
| **Price** | Lets "All series" weigh each series by **value** (units × price) instead of units. |

### Tips
- More history is better: two full years let the app see yearly patterns.
- If a big one-off event distorts the forecast, switch on *Ignore flagged anomalies* in Forecast → Advanced.
- The **Method** tab explains how everything is calculated.
""",
    "it": """
### Come usare l'app
1. **Carica i dati**: prova l'esempio, oppure carica un file CSV/Excel con una colonna di date e una di numeri.
   Date e numeri all'italiana (`31/12/2024`, `1.234,5`) vengono riconosciuti.
2. **Scegli le colonne** nella barra laterale: la data, il valore da prevedere e, per i file con molti prodotti
   o negozi in una colonna, la colonna che dà il nome a ogni serie.
3. **Analisi dei dati**: guarda prima di prevedere. In alto i risultati principali, poi qualità dei dati,
   panoramica, tendenza e stagionalità, quanto è prevedibile la serie e cosa la muove.
4. **Anomalie**: sorprese isolate (un evento speciale, un errore nei dati) e **cambiamenti duraturi** (una nuova
   normalità).
5. **Previsione**: ogni modello adatto viene testato sul passato recente; il più preciso prevede il futuro.
   Scarica tutto in un **report Excel**.
6. **Tutte le serie**: prevedi ogni prodotto/negozio in un colpo solo, guarda la precisione del portafoglio e
   dove concentrarti.

### Colonne facoltative (barra laterale)
| Colonna | A cosa serve |
|---|---|
| **Fattori esterni** | Promozioni, prezzi, meteo… Per usarli nella previsione aggiungi righe con date future, il fattore compilato e il valore **vuoto**. Le festività si aggiungono scegliendo un Paese. |
| **Esaurito** | 1 nei giorni in cui il prodotto non era disponibile. Quelle vendite non mostrano la domanda reale, quindi vengono stimate invece che copiate (crocette grigie sui grafici). |
| **La mia previsione** | La previsione tua o del tuo team. L'app verifica, sugli stessi periodi di test, se il suo modello la batte. |
| **Prezzo** | Permette a "Tutte le serie" di pesare ogni serie per **valore** (unità × prezzo) invece che per unità. |

### Consigli
- Più storico è meglio: due anni interi permettono all'app di vedere gli andamenti annuali.
- Se un grande evento isolato distorce la previsione, attiva *Ignora le anomalie segnalate* in Previsione →
  Avanzate.
- La scheda **Metodo** spiega come viene calcolato tutto.
""",
}

METHOD = {
    "en": """
### 1 · Look at the data first
Before forecasting, the app checks the data (gaps, unreadable dates, repeated dates, negative or text values,
runs of zeros, length of history), splits the series into **trend**, **seasonality** and **noise**, and
measures how predictable it is: how far off a simple moving average would have been. That number is the
bar every model must clear.

**Long histories.** For very detailed data over many years (e.g. hourly for more than 2 years, daily for more
than 5), the analysis, anomalies and forecasts use only the most recent years. Recent patterns describe
tomorrow better than old ones, and the app stays fast. The overview charts still show the whole file, and
the window can be changed in the sidebar. On hourly data, the classic models (ETS, Theta, CES, ARIMA, MSTL)
learn from the last 8 weeks only: they weigh recent data most anyway, and on thousands of hours they would
take minutes each. ARIMA is left out by default on hourly data (it can be added back under Advanced): its
search for the daily season still takes minutes.

### 2 · Out-of-stock periods are demand, not sales
When a product is out of stock, low sales don't mean low demand. Periods marked out of stock are treated as
missing and estimated from the days around them, so the models learn what customers wanted, not what the
shelf allowed.

### 3 · How models are tested
Every suitable model is **tested 3 times on the recent past**: it's trained without a recent block of data
and asked to predict that block, using only what came before it. Testing on several blocks, not just one,
makes the result less dependent on luck.

### 4 · How the best model is picked
- **Error %**: all test errors added up (ignoring their sign) ÷ total actual volume. The main score.
- **Bias %**: do the forecasts lean one way? + = too high, − = too low. Close to 0 is best.
- The winner has the smallest **error + bias**, so it's both accurate and balanced.
- **Better than benchmark** (Forecast Value Added): how much smaller the winner's error is than the simple
  moving average's. If no model beats the benchmark, the app uses the benchmark and says so.
- *For experts:* MAE, RMSE and MAPE are also shown. MAPE is not used to pick the model, because it
  exaggerates errors on small values.

### 5 · The models
| Model | Idea in one line | Good when |
|---|---|---|
| **Moving average** (benchmark) | Average of recent values, or of the same weekday/month in the last few seasons | The bar every model must clear |
| **Seasonal Naive** | Next season = copy of the last season | Very regular series |
| **Exponential Smoothing** | Weighted average where recent data counts more; best variant picked automatically | Most business data |
| **Theta** | Long-term trend line combined with a smoothed recent level | Trending data |
| **Complex Exp. Smoothing** | Smoothing that doesn't need to decide up front if there's a trend | Steady series |
| **ARIMA** | Learns from its own past values and errors, plus outside factors | Stable behaviour, factors matter |
| **MSTL** | Splits several seasons (e.g. weekly + yearly) and forecasts each | Daily/hourly data with 2+ years |
| **Croston** | Forecasts the average demand rate, not each period | Many zero periods |
| **Regression** | Trend + seasonality + outside factors added together | When you want each factor's effect |
| **LightGBM** | Machine learning (decision trees) on recent values, calendar and factors | Long histories, promotions, many series |
| **Combination of top 3** | Average of the 3 best models | Often steadier than any single model |

**LightGBM in more detail.** For many past dates the model pretends "this is the last day I know" and learns
to predict 1, 2, 3… steps later from what was known then: recent values, the same point of the last season,
the same day last year, the calendar and outside factors of the target date. Values are divided by the recent
average, so it learns shapes rather than sizes. In *All series* one model can also learn from **all series
together**; it's kept for a series only if it wins that series' tests.

### 6 · Uncertainty range
The shaded band is built from each model's **real errors in the tests**, and widens further ahead the way
those errors did. The *band check* shows how many real values fell inside it, each test block checked with a
band made from the other blocks only.

### 7 · Anomalies and lasting changes
- **Anomalies**: each point is compared with what trend, seasonality and known factors predict; points that
  are unusually far off (measured with a method that big outliers can't distort) are flagged.
- **Lasting changes**: the series is described without any change (trend, weekly pattern, a smooth yearly
  wave, promotions and holidays), then the app looks for the date where "the level jumped and stayed" explains
  most of what is left. A change counts if it is at least 10%, stands out clearly from the normal ups and downs,
  and holds; its size is shown with the season taken out.
- **Hourly data**: each hour is compared with the same hour on the same weekday, so quiet weekend mornings are
  not flagged as drops. Unusual hours close together are grouped into one **event** (a heatwave, an outage).
  Lasting changes are not checked on hourly data: weather spells of a few days look like changes in level.

### 8 · Portfolio view (All series)
- **Portfolio accuracy** adds up the errors of all series, so big series count more; with a price column,
  errors are weighed by **value**.
- **ABC-XYZ**: *importance* comes from the **forecast** value (looking ahead), *difficulty* from how wrong a
  simple benchmark was (not from how much the series varies: a seasonal series varies a lot but can be easy
  to forecast). Important and hard series deserve a planner's attention first.
- **Your forecast vs the app**: with a "my forecast" column, the same error + bias rule shows whether the
  model adds value over your current process, or the other way round.

---
*The methods in this app follow two books: **Demand Forecasting Best Practices** by Nicolas Vandeput
(Manning, 2023) for business practice and KPIs, and **Mastering Modern Time Series Forecasting** by Valery
Manokhin (2025) for the statistical and machine-learning methods. All explanations here are written
independently.*
""",
    "it": """
### 1 · Prima si guardano i dati
Prima di prevedere, l'app controlla i dati (buchi, date illeggibili, date ripetute, valori negativi o testuali,
sequenze di zeri, lunghezza dello storico), scompone la serie in **tendenza**, **stagionalità** e **rumore**
e misura quanto è prevedibile: di quanto avrebbe sbagliato una semplice media mobile. Quel numero è la soglia
che ogni modello deve superare.

**Storici lunghi.** Con dati molto dettagliati su molti anni (es. orari per più di 2 anni, giornalieri per più
di 5), analisi, anomalie e previsioni usano solo gli anni più recenti. Gli andamenti recenti descrivono il
domani meglio di quelli vecchi, e l'app resta veloce. I grafici di panoramica mostrano comunque tutto il file,
e la finestra si può cambiare nella barra laterale. Sui dati orari, i modelli classici (ETS, Theta, CES, ARIMA,
MSTL) imparano solo dalle ultime 8 settimane: danno comunque più peso ai dati recenti, e su migliaia di ore
impiegherebbero minuti ciascuno. Sui dati orari ARIMA è escluso di default (si può riaggiungere in Avanzate):
la sua ricerca della stagionalità giornaliera richiede comunque minuti.

### 2 · I periodi esauriti sono domanda, non vendite
Quando un prodotto è esaurito, vendite basse non significano domanda bassa. I periodi segnati come esauriti
vengono trattati come mancanti e stimati dai giorni vicini, così i modelli imparano cosa volevano i clienti,
non cosa permetteva lo scaffale.

### 3 · Come vengono testati i modelli
Ogni modello adatto viene **testato 3 volte sul passato recente**: addestrato senza un blocco di dati recenti
e chiamato a prevedere quel blocco, usando solo ciò che c'era prima. Testare su più blocchi, non uno solo,
rende il risultato meno dipendente dalla fortuna.

### 4 · Come viene scelto il modello migliore
- **Errore %**: tutti gli errori dei test sommati (senza segno) ÷ volume reale totale. La misura principale.
- **Distorsione %**: le previsioni pendono da una parte? + = troppo alte, − = troppo basse. Meglio vicino a 0.
- Vince chi ha il più basso **errore + distorsione**, quindi è preciso ed equilibrato.
- **Meglio del riferimento** (valore aggiunto della previsione): di quanto l'errore del vincitore è più basso
  di quello della media mobile. Se nessun modello batte il riferimento, l'app usa il riferimento e lo dice.
- *Per esperti:* vengono mostrati anche MAE, RMSE e MAPE. Il MAPE non si usa per scegliere il modello, perché
  esagera gli errori sui valori piccoli.

### 5 · I modelli
| Modello | L'idea in una riga | Ideale quando |
|---|---|---|
| **Media mobile** (riferimento) | Media dei valori recenti, o dello stesso giorno/mese nelle ultime stagioni | La soglia che ogni modello deve superare |
| **Naive stagionale** | La prossima stagione = copia dell'ultima | Serie molto regolari |
| **Livellamento esponenziale** | Media ponderata in cui i dati recenti contano di più; variante scelta in automatico | La maggior parte dei dati aziendali |
| **Theta** | Linea di tendenza di lungo periodo unita a un livello recente smussato | Dati con tendenza |
| **Livellamento esp. complesso** | Livellamento che non deve decidere in anticipo se c'è una tendenza | Serie stabili |
| **ARIMA** | Impara dai propri valori ed errori passati, più i fattori esterni | Comportamento stabile, fattori importanti |
| **MSTL** | Separa più stagionalità (es. settimanale + annuale) e prevede ciascuna | Dati giornalieri/orari con 2+ anni |
| **Croston** | Prevede il ritmo medio della domanda, non ogni periodo | Molti periodi a zero |
| **Regressione** | Tendenza + stagionalità + fattori esterni sommati | Quando vuoi l'effetto di ogni fattore |
| **LightGBM** | Machine learning (alberi decisionali) su valori recenti, calendario e fattori | Storici lunghi, promozioni, molte serie |
| **Combinazione dei migliori 3** | Media dei 3 modelli migliori | Spesso più stabile di ogni singolo modello |

**LightGBM nel dettaglio.** Per molte date passate il modello finge "questo è l'ultimo giorno che conosco" e
impara a prevedere 1, 2, 3… periodi dopo da ciò che si sapeva allora: valori recenti, lo stesso punto
dell'ultima stagione, lo stesso giorno dell'anno prima, il calendario e i fattori esterni della data da
prevedere. I valori sono divisi per la media recente, così impara forme e non dimensioni. In *Tutte le serie*
un modello può anche imparare da **tutte le serie insieme**; viene tenuto per una serie solo se vince i suoi
test.

### 6 · Intervallo di incertezza
La fascia colorata è costruita dagli **errori reali di ogni modello nei test** e si allarga andando avanti
come facevano quegli errori. La *verifica della fascia* mostra quanti valori reali ci sono caduti dentro;
ogni blocco di test è verificato con una fascia costruita solo dagli altri blocchi.

### 7 · Anomalie e cambiamenti duraturi
- **Anomalie**: ogni punto è confrontato con ciò che prevedono tendenza, stagionalità e fattori noti; i punti
  insolitamente lontani (misurati con un metodo che i grandi valori anomali non possono falsare) vengono
  segnalati.
- **Cambiamenti duraturi**: la serie viene descritta senza alcun cambiamento (tendenza, ritmo settimanale, un'onda
  annuale morbida, promozioni e festività), poi l'app cerca la data in cui "il livello è saltato ed è rimasto lì"
  spiega di più ciò che resta. Un cambiamento conta se è almeno del 10%, spicca chiaramente rispetto ai normali
  alti e bassi e dura; la sua ampiezza è mostrata senza la stagionalità.
- **Dati orari**: ogni ora è confrontata con la stessa ora dello stesso giorno della settimana, così le mattine
  tranquille del fine settimana non vengono segnalate come cali. Le ore insolite vicine tra loro sono raggruppate
  in un unico **evento** (un'ondata di caldo, un guasto). I cambiamenti duraturi non vengono cercati sui dati
  orari: periodi di meteo particolare di qualche giorno sembrano cambi di livello.

### 8 · Vista portafoglio (Tutte le serie)
- La **precisione del portafoglio** somma gli errori di tutte le serie, così le serie grandi contano di più;
  con una colonna prezzo, gli errori sono pesati per **valore**.
- **ABC-XYZ**: l'*importanza* viene dal valore **previsto** (guardando avanti), la *difficoltà* da quanto ha
  sbagliato un semplice riferimento (non da quanto varia la serie: una serie stagionale varia molto ma può
  essere facile da prevedere). Le serie importanti e difficili meritano per prime l'attenzione di un
  pianificatore.
- **La tua previsione contro l'app**: con una colonna "la mia previsione", la stessa regola errore +
  distorsione mostra se il modello aggiunge valore al tuo processo attuale, o viceversa.

---
*I metodi di questa app seguono due libri: **Demand Forecasting Best Practices** di Nicolas Vandeput
(Manning, 2023) per la pratica aziendale e gli indicatori, e **Mastering Modern Time Series Forecasting** di
Valery Manokhin (2025) per i metodi statistici e di machine learning. Tutte le spiegazioni qui sono scritte
in modo indipendente.*
""",
}
