"""
The teaching guide: one entry for each element on screen (handoff, section 4).

Each entry opens from a "📖 Guide" button next to its chart, number or block, and has two layers:
  - the base layer, for someone who knows nothing about time series: what am I looking at, how is it
    calculated, why does the app show it. Plain words and a concrete example.
  - "Want to go deeper?": the technical detail, with exact references to the books.

Fields of an entry (all texts are ("English", "Italiano") pairs, like in i18n.py):
  kind     "in_tool" (explains something on screen) or "theory_only" (the books cover it, the app doesn't use it)
  title    the entry's name
  tldr     "In short": one or two sentences, TL;DR + explain-like-I'm-five, shown first. Someone who reads
           only this line should still get the point.
  what     base layer: what am I looking at? (ends with a concrete example)
  how      base layer: how is it calculated?
  why      base layer: why does the app show it?
  deep     the "Want to go deeper?" layer
  sources  the books it rests on, each with a status:
             green  = checked against the book's text
             yellow = reference given but not yet checked (never invent a chapter or section number)
             red    = no book covers it: general knowledge, and the reader is told so

Rules: every text is written from scratch (no copying or paraphrasing the books, which are licensed);
the online book is consulted on the date written in "checked"; only our own words and links, no figures or code.
The labels around the entries ("What am I looking at?", the status names...) live in i18n.py.
"""

FPP = "https://otexts.com/fpppy/"  # Forecasting: Principles and Practice, the Pythonic Way (free online)

# Full names of the books, as credited in the Method tab
BOOKS = {
    "FPP": "Forecasting: Principles and Practice, the Pythonic Way (Hyndman, Athanasopoulos, Garza, Challu, "
           "Mergenthaler, Olivares)",
    "DFBP": "Demand Forecasting Best Practices (Nicolas Vandeput, Manning, 2023)",
    "MMTSF": "Mastering Modern Time Series Forecasting (Valery Manokhin, 2025)",
    "GENERAL": "General knowledge (not found in the books checked so far)",  # for red sources
}

GUIDE = {
    # ------------------------------------------------------------------------------------------------
    # Pilot entry (Phase 2): the autocorrelation chart in Data analysis → Patterns → Expert view
    # ------------------------------------------------------------------------------------------------
    "g_an_acf": {
        "kind": "in_tool",
        "title": ("Autocorrelation (ACF and PACF)", "Autocorrelazione (ACF e PACF)"),
        "tldr": (
            "These bars show how much your past helps predict today. A bar sticking out of the dotted band at "
            "7 means \"the same day last week\" is a good clue for today.",
            "Queste barre mostrano quanto il passato aiuta a prevedere oggi. Una barra che esce dalla fascia "
            "tratteggiata al ritardo 7 vuol dire che \"lo stesso giorno della settimana scorsa\" è un buon "
            "indizio per oggi.",
        ),
        "what": (
            "Two bar charts that answer one question: **does the past help predict today?**\n\n"
            "Each bar is one step back in time, called a *lag*: on daily data, bar 1 is yesterday and bar 7 "
            "is the same day last week. The taller the bar, the more today tends to resemble that moment in "
            "the past. A bar below zero means the opposite: when that moment was high, today tends to be low.\n\n"
            "The dotted band shows how tall bars can get **by pure chance**. Bars that stick out of it (dark "
            "blue) are the ones worth noticing; bars inside it (light grey) can be ignored.\n\n"
            "*Example: a shop is busy every Saturday. On its daily sales the bar at lag 7 sticks out: knowing "
            "last Saturday tells you a lot about this one.*",

            "Due grafici a barre che rispondono a una domanda: **il passato aiuta a prevedere oggi?**\n\n"
            "Ogni barra è un passo indietro nel tempo, chiamato *ritardo*: sui dati giornalieri la barra 1 è "
            "ieri e la barra 7 è lo stesso giorno della settimana scorsa. Più la barra è alta, più oggi tende "
            "a somigliare a quel momento del passato. Una barra sotto lo zero indica il contrario: quando quel "
            "momento era alto, oggi tende a essere basso.\n\n"
            "La fascia tratteggiata mostra quanto possono essere alte le barre **per puro caso**. Le barre che "
            "ne escono (blu scuro) sono quelle da notare; quelle dentro (grigio chiaro) si possono ignorare.\n\n"
            "*Esempio: un negozio è pieno ogni sabato. Sulle sue vendite giornaliere la barra al ritardo 7 esce "
            "dalla fascia: sapere com'è andato sabato scorso dice molto su questo sabato.*",
        ),
        "how": (
            "The app takes your series and slides a copy of it back by 1 step, then 2 steps, and so on. Each "
            "time it measures how closely the shifted copy moves together with the original, on a scale from "
            "−1 to +1 (a *correlation*). One bar per shift: that is the **ACF** (left).\n\n"
            "The **PACF** (right) does the same, but first takes away what the steps in between already "
            "explain. It shows what each step back adds that is **new**.\n\n"
            "The band sits at ±1.96 ÷ √(number of points). A series of pure noise keeps about 95 bars out of "
            "100 inside it.",

            "L'app prende la serie e ne fa scorrere una copia indietro di 1 passo, poi di 2, e così via. Ogni "
            "volta misura quanto la copia spostata si muove insieme all'originale, su una scala da −1 a +1 "
            "(una *correlazione*). Una barra per ogni spostamento: questa è l'**ACF** (a sinistra).\n\n"
            "La **PACF** (a destra) fa lo stesso, ma prima toglie ciò che spiegano già i passi intermedi. "
            "Mostra cosa aggiunge di **nuovo** ogni passo indietro.\n\n"
            "La fascia sta a ±1,96 ÷ √(numero di punti). Una serie di puro rumore tiene dentro circa 95 barre "
            "su 100.",
        ),
        "why": (
            "It shows the rhythm in your data before any model sees it:\n"
            "- **Which season is real.** The tallest bar after the first few should sit at the season length "
            "set in the sidebar (7 on daily data with a weekly pattern). If it sits elsewhere, that setting "
            "deserves a second look.\n"
            "- **How long the data remembers.** Many bars outside the band = the past carries a lot of "
            "information, and models such as ARIMA and LightGBM can use it. Almost none = the series behaves "
            "close to random, and a simple average is hard to beat.",

            "Mostra il ritmo dei dati prima che li veda qualsiasi modello:\n"
            "- **Quale stagionalità è reale.** La barra più alta dopo le prime dovrebbe cadere sulla durata "
            "della stagione impostata nella barra laterale (7 sui dati giornalieri con andamento settimanale). "
            "Se cade altrove, quell'impostazione merita un secondo sguardo.\n"
            "- **Quanto a lungo i dati \"ricordano\".** Molte barre fuori dalla fascia = il passato contiene "
            "molta informazione, e modelli come ARIMA e LightGBM possono usarla. Quasi nessuna = la serie si "
            "comporta quasi a caso, e una semplice media è difficile da battere.",
        ),
        "deep": (
            "**Reading the shapes.** With a trend, the first bars are tall and shrink slowly, because values "
            "close in time are also close in size. With seasonality, bars rise again at the season length and "
            "its multiples (7, 14, 21 on daily data). With both, you see a slow decline with regular bumps.\n\n"
            "**The picture behind each bar.** Draw a dot for every day: across, the value *k* steps earlier; up, "
            "the value that day. That cloud is a *lag plot*. If the dots line up along a rising diagonal, the "
            "bar at lag *k* is tall; a shapeless cloud gives a bar near zero. The ACF sums up each cloud in one "
            "number, so you can compare many lags at a glance.\n\n"
            "**Why a second chart (PACF).** If today resembles yesterday, and yesterday resembles the day "
            "before, then today also resembles the day before *second-hand*. The ACF counts that echo; the "
            "PACF removes it and keeps only each lag's own contribution. Technically, the PACF at lag *k* is "
            "the last coefficient of a regression of the series on its own *k* previous values (an "
            "autoregression). Both charts use the same band.\n\n"
            "**What the band is not.** It is built for a series with no pattern at all (*white noise*). On a "
            "series with trend or seasonality, many bars will be outside it: that is the signal, not a fault. "
            "And even on pure noise, about 1 bar in 20 crosses it by chance, so one lone bar just outside the "
            "band is weak evidence.\n\n"
            "**A limit of this chart.** Textbooks read the ACF and PACF of the *differenced* series (the "
            "changes from one step to the next) to choose ARIMA's settings by hand. Here the chart shows your "
            "series as it is, to reveal trend and rhythm. The app's ARIMA chooses its settings automatically, "
            "so you don't need this chart for that.\n\n"
            "**Settings.** The chart uses the recent window of history (see the sidebar) and shows at least 24 "
            "lags, or two full seasons if that is more (fewer on very short series).",

            "**Leggere le forme.** Con una tendenza, le prime barre sono alte e calano lentamente, perché "
            "valori vicini nel tempo sono vicini anche come grandezza. Con la stagionalità, le barre risalgono "
            "alla durata della stagione e ai suoi multipli (7, 14, 21 sui dati giornalieri). Con entrambe, si "
            "vede un calo lento con gobbe regolari.\n\n"
            "**L'immagine dietro ogni barra.** Disegna un punto per ogni giorno: in orizzontale il valore di *k* "
            "passi prima, in verticale il valore di quel giorno. Quella nuvola è un *lag plot* (grafico dei "
            "ritardi). Se i punti si allineano lungo una diagonale in salita, la barra al ritardo *k* è alta; una "
            "nuvola senza forma dà una barra vicina a zero. L'ACF riassume ogni nuvola in un numero, così si "
            "confrontano molti ritardi a colpo d'occhio.\n\n"
            "**Perché un secondo grafico (PACF).** Se oggi somiglia a ieri, e ieri somiglia all'altro ieri, "
            "allora oggi somiglia all'altro ieri anche *di riflesso*. L'ACF conta quell'eco; la PACF la "
            "toglie e tiene solo il contributo proprio di ogni ritardo. Tecnicamente, la PACF al ritardo *k* è "
            "l'ultimo coefficiente di una regressione della serie sui suoi *k* valori precedenti (un modello "
            "autoregressivo). Entrambi i grafici usano la stessa fascia.\n\n"
            "**Cosa la fascia non è.** È costruita per una serie senza alcun andamento (*rumore bianco*). Su "
            "una serie con tendenza o stagionalità molte barre ne usciranno: è il segnale, non un difetto. E "
            "anche sul puro rumore circa 1 barra su 20 la supera per caso, quindi una sola barra appena fuori "
            "è un indizio debole.\n\n"
            "**Un limite di questo grafico.** I manuali leggono ACF e PACF della serie *differenziata* (le "
            "variazioni da un passo al successivo) per scegliere a mano le impostazioni di ARIMA. Qui il "
            "grafico mostra la serie così com'è, per far vedere tendenza e ritmo. L'ARIMA dell'app sceglie le "
            "impostazioni da solo, quindi questo grafico non serve a quello.\n\n"
            "**Impostazioni.** Il grafico usa la finestra recente della storia (vedi barra laterale) e mostra "
            "almeno 24 ritardi, o due stagioni intere se sono di più (meno sulle serie molto corte).",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.7 Lag plots", "Sezione 2.7 Lag plots"),
             "url": FPP + "02-graphics.html#lag-plots", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 2.8 Autocorrelation", "Sezione 2.8 Autocorrelation"),
             "url": FPP + "02-graphics.html#sec-acf", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 2.9 White noise (the band)", "Sezione 2.9 White noise (la fascia)"),
             "url": FPP + "02-graphics.html#sec-wn", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 9.5, part \"ACF and PACF plots\"",
                                      "Sezione 9.5, parte \"ACF and PACF plots\""),
             "url": FPP + "09-arima.html#acf-and-pacf-plots", "status": "green", "checked": "2026-12-23"},
            {"book": "MMTSF", "where": ("Section 4.2.7 Using ACF/PACF in Box-Jenkins Methodology", "Sezione 4.2.7 Using ACF/PACF in Box-Jenkins Methodology"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # Data analysis → All series → Series map (added with FPP chapter 4, decision 73)
    # ------------------------------------------------------------------------------------------------
    "g_an_series_map": {
        "kind": "in_tool",
        "title": ("Series map: trend and seasonality", "Mappa delle serie: tendenza e stagionalità"),
        "tldr": (
            "Each dot is one of your series. Higher up means a stronger repeating rhythm, further right a "
            "clearer long-term trend; dots in the bottom-left corner are mostly noise and the hardest to forecast.",
            "Ogni punto è una delle tue serie. Più in alto vuol dire un ritmo ricorrente più forte, più a destra "
            "una tendenza di fondo più chiara; i punti nell'angolo in basso a sinistra sono soprattutto rumore e "
            "i più difficili da prevedere.",
        ),
        "what": (
            "A map of all your series at once. Each dot is one series (a shop, a product...). It is placed by two "
            "scores from 0 to 1 that the app computes for every series: **across**, how strong its trend is; "
            "**up**, how strong its seasonality is. Hover a dot to see its name and scores.\n\n"
            "*Example: ice cream sales sit high (a strong summer rhythm); a product that keeps growing sits to "
            "the right; a spare part sold now and then sits in the bottom-left.*",
            "Una mappa di tutte le serie insieme. Ogni punto è una serie (un negozio, un prodotto...). È "
            "posizionato da due punteggi da 0 a 1 che l'app calcola per ogni serie: **in orizzontale**, quanto è "
            "forte la tendenza; **in verticale**, quanto è forte la stagionalità. Passa sopra un punto per "
            "vederne nome e punteggi.\n\n"
            "*Esempio: le vendite di gelati stanno in alto (un ritmo estivo forte); un prodotto che continua a "
            "crescere sta a destra; un ricambio venduto ogni tanto sta in basso a sinistra.*",
        ),
        "how": (
            "The app splits each series into trend, seasonality and noise (the same split as in Patterns). Then "
            "it compares how much the noise moves with how much each pattern moves. If the trend moves the "
            "numbers far more than the noise does, the trend score is close to 1; if the noise is just as big, "
            "it is close to 0. The same goes for seasonality. These are the same scores shown in Patterns and in "
            "the table above.",
            "L'app scompone ogni serie in tendenza, stagionalità e rumore (la stessa scomposizione di Andamenti). "
            "Poi confronta quanto si muove il rumore con quanto si muove ciascun andamento. Se la tendenza muove "
            "i numeri molto più del rumore, il punteggio della tendenza è vicino a 1; se il rumore è altrettanto "
            "grande, è vicino a 0. Lo stesso vale per la stagionalità. Sono gli stessi punteggi mostrati in "
            "Andamenti e nella tabella qui sopra.",
        ),
        "why": (
            "With many series you can't open each one. The map shows the whole portfolio in one picture:\n"
            "- **Groups.** Series that sit together behave alike and often deserve the same treatment.\n"
            "- **Odd ones out.** A dot far from its neighbours (one shop with no weekly rhythm when all the "
            "others have one) can mean a data problem, or a real difference worth knowing.\n"
            "- **Where to expect good forecasts.** High or to the right = patterns a model can learn; "
            "bottom-left = mostly noise, where a simple average is hard to beat.",
            "Con molte serie non si può aprirle una per una. La mappa mostra tutto il portafoglio in un'immagine:\n"
            "- **Gruppi.** Le serie vicine si comportano in modo simile e spesso meritano lo stesso trattamento.\n"
            "- **Casi isolati.** Un punto lontano dagli altri (un negozio senza ritmo settimanale quando tutti "
            "gli altri ce l'hanno) può indicare un problema nei dati, o una differenza reale da conoscere.\n"
            "- **Dove aspettarsi buone previsioni.** In alto o a destra = andamenti che un modello può imparare; "
            "in basso a sinistra = soprattutto rumore, dove una semplice media è difficile da battere.",
        ),
        "deep": (
            "**The two scores.** Trend strength = 1 − (variance of the noise ÷ variance of trend plus noise), "
            "never below 0. Seasonality strength is the same with the seasonal part instead of the trend. In "
            "words: once the other pattern is set aside, how much of what is left does this pattern explain?\n\n"
            "**Why a map of features.** Describing each series by a few numbers (its *features*) turns a pile of "
            "charts into a table you can plot, sort and compare. The book uses the same idea on hundreds of "
            "tourism series to find groups and unusual ones.\n\n"
            "**Limits.** The scores depend on the season length in the sidebar: with the wrong one, seasonality "
            "looks weak. Short series give shaky scores, and series with very little history are left off the "
            "map. A high score means a *regular* pattern, not a *big* one: a small but very regular series can "
            "sit at the top.",
            "**I due punteggi.** Forza della tendenza = 1 − (varianza del rumore ÷ varianza di tendenza più "
            "rumore), mai sotto 0. La forza della stagionalità è uguale, con la parte stagionale al posto della "
            "tendenza. A parole: messo da parte l'altro andamento, quanta parte di ciò che resta è spiegata da "
            "questo?\n\n"
            "**Perché una mappa di caratteristiche.** Descrivere ogni serie con pochi numeri (le sue "
            "*caratteristiche*) trasforma una pila di grafici in una tabella da disegnare, ordinare e "
            "confrontare. Il libro usa la stessa idea su centinaia di serie turistiche per trovare gruppi e casi "
            "insoliti.\n\n"
            "**Limiti.** I punteggi dipendono dalla durata della stagione nella barra laterale: con quella "
            "sbagliata la stagionalità sembra debole. Le serie corte danno punteggi incerti, e quelle con "
            "pochissima storia restano fuori dalla mappa. Un punteggio alto indica un andamento *regolare*, non "
            "*grande*: una serie piccola ma molto regolare può stare in alto.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 4.3 STL features (the two scores)",
                                      "Sezione 4.3 STL features (i due punteggi)"),
             "url": FPP + "04-features.html#sec-stlfeatures", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 4.5 Exploring Australian tourism data (features to compare series)",
                                      "Sezione 4.5 Exploring Australian tourism data (caratteristiche per "
                                      "confrontare le serie)"),
             "url": FPP + "04-features.html#exploring-australian-tourism-data", "status": "green",
             "checked": "2026-12-23"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # Forecast → Step 1 → More scores (for experts) (MASE and Winkler added with FPP chapter 5, decision 77)
    # ------------------------------------------------------------------------------------------------
    "g_fc_more_scores": {
        "kind": "in_tool",
        "title": ("More scores (for experts)", "Altri punteggi (per esperti)"),
        "tldr": (
            "Six ways to grade the same test forecasts. Lower is always better. MASE under 1 means the model beats "
            "simply repeating the last season; Winkler grades the uncertainty band, not just the line.",
            "Sei modi di dare il voto alle stesse previsioni di prova. Più basso è sempre meglio. MASE sotto 1 vuol "
            "dire che il modello batte la semplice ripetizione dell'ultima stagione; il Winkler giudica la fascia di "
            "incertezza, non solo la linea.",
        ),
        "what": (
            "One row per model, one column per score, all measured on the same three test blocks as the main "
            "table:\n"
            "- **MAE**: the average miss, in your data's units (e.g. 42 pieces).\n"
            "- **RMSE**: like MAE, but big misses count extra.\n"
            "- **MAPE %**: the average miss as a % of the real value (zero values skipped).\n"
            "- **MASE**: the average miss compared with a lazy forecast that repeats the last season.\n"
            "- **Winkler**: how good the uncertainty band was: narrow, yet catching reality.\n"
            "- **Score**: MAE + |bias|, the number the app uses to pick the best model.\n\n"
            "*Example: on daily sales with a weekly rhythm, a MASE of 0.6 means the model's typical miss is 40% smaller than the typical change from one week to the next in the past.*",
            "Una riga per modello, una colonna per punteggio, tutti misurati sugli stessi tre blocchi di prova della "
            "tabella principale:\n"
            "- **MAE**: l'errore medio, nelle unità dei tuoi dati (es. 42 pezzi).\n"
            "- **RMSE**: come il MAE, ma i grandi errori pesano di più.\n"
            "- **MAPE %**: l'errore medio in % del valore reale (i valori a zero sono saltati).\n"
            "- **MASE**: l'errore medio confrontato con una previsione pigra che ripete l'ultima stagione.\n"
            "- **Winkler**: quanto è stata buona la fascia di incertezza: stretta, ma capace di contenere la realtà.\n"
            "- **Punteggio**: MAE + |distorsione|, il numero che l'app usa per scegliere il modello migliore.\n\n"
            "*Esempio: su vendite giornaliere con ritmo settimanale, un MASE di 0,6 vuol dire che l'errore tipico del modello è del 40% più piccolo della variazione tipica da una settimana all'altra nel passato.*",
        ),
        "how": (
            "Every model forecast the three hidden test blocks; each score sums up those misses in its own way. "
            "**MASE** divides the MAE by how much the data typically changed from one season to the next *before* "
            "the tests (from one step to the next if there's no season). **Winkler** takes, for each test point, "
            "the width of the band, and adds a penalty when reality fell outside it: the size of the miss times "
            "2 ÷ (1 − the band level), so 40 times the miss for a 95% band. The bands used are the same honest ones "
            "as the \"inside the band\" check, each built without the block it judges.",
            "Ogni modello ha previsto i tre blocchi di prova nascosti; ogni punteggio riassume quegli errori a modo "
            "suo. Il **MASE** divide il MAE per quanto i dati cambiavano tipicamente da una stagione alla successiva "
            "*prima* delle prove (da un periodo al successivo se non c'è stagione). Il **Winkler** prende, per ogni "
            "punto di prova, la larghezza della fascia e aggiunge una penalità quando la realtà ne è uscita: "
            "l'errore moltiplicato per 2 ÷ (1 − il livello della fascia), cioè 40 volte l'errore per una fascia al "
            "95%. Le fasce usate sono le stesse oneste del controllo \"dentro la fascia\", ciascuna costruita senza "
            "il blocco che giudica.",
        ),
        "why": (
            "The main table shows the two numbers a planner needs (error % and bias %). These extra scores let an "
            "expert check the choice from other angles: RMSE if big misses are costly, MASE to compare series in "
            "different units or against a known yardstick, Winkler if the band drives safety stock.",
            "La tabella principale mostra i due numeri che servono a un pianificatore (errore % e distorsione %). "
            "Questi punteggi extra permettono a un esperto di verificare la scelta da altri punti di vista: l'RMSE "
            "se i grandi errori costano cari, il MASE per confrontare serie in unità diverse o con un metro noto, "
            "il Winkler se la fascia decide la scorta di sicurezza.",
        ),
        "deep": (
            "**Why several scores.** Each one rewards a different thing: MAE the typical miss, RMSE avoiding big "
            "misses, MAPE relative misses (but it explodes near zero and can't be used with zeros). No single score "
            "is \"right\"; they can rank models differently.\n\n"
            "**MASE.** A *scaled* error: dividing by a simple method's typical miss removes the units, so a MASE "
            "can be compared across products sold in pieces, kilos or euros. Below 1: better than the yardstick; "
            "above 1: worse. Here the yardstick is the seasonal naive change measured on the history before the "
            "tests, so it never peeks at the test blocks.\n\n"
            "**Winkler.** It judges an interval, not a point. A wide band never misses but is useless; a narrow "
            "one is useful but misses often. The score balances the two: width always counts, misses count heavily. "
            "It is in your data's units, so compare it only between models of the same series.\n\n"
            "**Score (MAE + |bias|).** How the app picks the best model: accurate *and* not leaning to one side.",
            "**Perché più punteggi.** Ognuno premia una cosa diversa: il MAE l'errore tipico, l'RMSE l'evitare "
            "grandi errori, il MAPE gli errori relativi (ma esplode vicino allo zero e non si usa con gli zeri). "
            "Nessun punteggio è \"quello giusto\"; possono ordinare i modelli in modo diverso.\n\n"
            "**MASE.** Un errore *scalato*: dividere per l'errore tipico di un metodo semplice toglie le unità, "
            "quindi un MASE si può confrontare tra prodotti venduti a pezzi, chili o euro. Sotto 1: meglio del "
            "metro; sopra 1: peggio. Qui il metro è la variazione da stagione a stagione misurata sulla storia "
            "prima delle prove, quindi non sbircia mai i blocchi di prova.\n\n"
            "**Winkler.** Giudica un intervallo, non un punto. Una fascia larga non sbaglia mai ma è inutile; una "
            "stretta è utile ma sbaglia spesso. Il punteggio bilancia le due cose: la larghezza conta sempre, gli "
            "errori contano molto. È nelle unità dei tuoi dati, quindi va confrontato solo tra modelli della "
            "stessa serie.\n\n"
            "**Punteggio (MAE + |distorsione|).** Come l'app sceglie il modello migliore: preciso *e* non "
            "sbilanciato da una parte.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.8 Evaluating point forecast accuracy (MAE, RMSE, MAPE, MASE)",
                                      "Sezione 5.8 Evaluating point forecast accuracy (MAE, RMSE, MAPE, MASE)"),
             "url": FPP + "05-toolbox.html#sec-accuracy", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 5.9, part \"Winkler Score\"", "Sezione 5.9, parte \"Winkler Score\""),
             "url": FPP + "05-toolbox.html#winkler-score", "status": "green", "checked": "2026-12-23"},
            {"book": "DFBP", "where": ("Section 9.3 The best forecasting KPI (score = MAE + |bias|)", "Sezione 9.3 The best forecasting KPI (punteggio = MAE + |distorsione|)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # Forecast → Your forecast vs the app (event split added with FPP chapter 6, decision 79)
    # ------------------------------------------------------------------------------------------------
    "g_fc_planner": {
        "kind": "in_tool",
        "title": ("Your forecast vs the app", "La tua previsione contro l'app"),
        "tldr": (
            "Your own forecast and the app's model are graded on the same past periods. 'Value added' says who "
            "did better, overall and separately on ordinary and event days, so you know where your judgment pays.",
            "La tua previsione e il modello dell'app sono valutati sugli stessi periodi passati. Il 'valore "
            "aggiunto' dice chi ha fatto meglio, in generale e separatamente nei giorni normali e con eventi, così "
            "sai dove il tuo giudizio rende.",
        ),
        "what": (
            "If your file has a \"my forecast\" column, the app compares it with its best model on the test "
            "periods where both exist:\n"
            "- **Error and bias** of each: how far off, and whether it leaned too high (+) or too low (−).\n"
            "- **Value added by the app**: positive = the model was better; negative = you were.\n"
            "- **Ordinary vs event periods**: the same comparison, split into normal days and days with "
            "promotions, holidays or other 0/1 columns.\n\n"
            "*Example: the model wins by 50% on ordinary days, you win on promotion days. Lesson: let the model "
            "run, and adjust it only when you know a promotion is coming.*",
            "Se il file ha una colonna \"la mia previsione\", l'app la confronta con il suo modello migliore sui "
            "periodi di prova dove esistono entrambi:\n"
            "- **Errore e distorsione** di ciascuno: quanto si sbaglia, e se si tende troppo in alto (+) o troppo "
            "in basso (−).\n"
            "- **Valore aggiunto dall'app**: positivo = meglio il modello; negativo = meglio tu.\n"
            "- **Periodi normali e con eventi**: lo stesso confronto, diviso tra giorni normali e giorni con "
            "promozioni, festività o altre colonne 0/1.\n\n"
            "*Esempio: il modello vince del 50% nei giorni normali, tu vinci nei giorni di promozione. Lezione: "
            "lascia lavorare il modello, e correggilo solo quando sai che arriva una promozione.*",
        ),
        "how": (
            "Each side gets a score = average miss + |average lean| on the same periods (the rule used to pick "
            "the best model). Value added = how much smaller the model's score is than yours, in %. For the split, "
            "a period counts as an event if any column that stays between 0 and 1 (a promo flag, the holiday flag, "
            "the share of holiday days in a week) is above zero there; numbers like temperature don't count. The "
            "split appears only with at least 5 test periods of each kind.",
            "Ciascuno riceve un punteggio = errore medio + |sbilanciamento medio| sugli stessi periodi (la regola "
            "usata per scegliere il modello migliore). Valore aggiunto = di quanto il punteggio del modello è più "
            "piccolo del tuo, in %. Per la divisione, un periodo conta come evento se una colonna che resta tra 0 "
            "e 1 (un indicatore di promozione, quello delle festività, la quota di giorni festivi in una "
            "settimana) è sopra zero; numeri come la temperatura non contano. La divisione compare solo con "
            "almeno 5 periodi di prova per tipo.",
        ),
        "why": (
            "People and models are good at different things. Models read regular patterns from the data better "
            "than people do; people know about one-off events the data can't contain. Measuring both, on the "
            "same periods, replaces opinions with evidence, and the split shows *where* each one is worth "
            "listening to.",
            "Persone e modelli sono bravi in cose diverse. I modelli leggono gli andamenti regolari dei dati meglio "
            "delle persone; le persone conoscono eventi unici che i dati non possono contenere. Misurare entrambi, "
            "sugli stessi periodi, sostituisce le opinioni con le prove, e la divisione mostra *dove* conviene "
            "ascoltare l'uno o l'altro.",
        ),
        "deep": (
            "**Human forecasts lean.** Memory favours recent events, moods shift, and people who are judged on "
            "the numbers may shade them up or down. The bias figure makes that lean visible.\n\n"
            "**Adjust sparingly.** Changing a statistical forecast to \"fix\" a pattern the model already sees "
            "tends to make it worse: people spot patterns in noise. Adjustments pay off for information the model "
            "lacks, such as a promotion, a big event or a recent change not yet in the data.\n\n"
            "**Keep score.** The book's advice is to record forecasts and check them against what happened. This "
            "block does exactly that on the test periods; doing it over time, period after period, is how a team "
            "learns which adjustments are worth making.\n\n"
            "**Limits.** Only the test periods count (where both forecasts exist), so a handful of event days can "
            "swing the event figure: read it as a hint, not a verdict, when the count in brackets is small.",
            "**Le previsioni umane sono sbilanciate.** La memoria privilegia gli eventi recenti, l'umore cambia, e "
            "chi è valutato sui numeri può spingerli in su o in giù. La distorsione rende visibile questo "
            "sbilanciamento.\n\n"
            "**Correggere con parsimonia.** Modificare una previsione statistica per \"aggiustare\" un andamento "
            "che il modello vede già tende a peggiorarla: le persone vedono schemi nel rumore. Le correzioni "
            "rendono per le informazioni che il modello non ha, come una promozione, un grande evento o un "
            "cambiamento recente non ancora nei dati.\n\n"
            "**Tenere il conto.** Il libro consiglia di registrare le previsioni e confrontarle con ciò che è "
            "successo. Questo blocco fa proprio questo sui periodi di prova; farlo nel tempo, periodo dopo "
            "periodo, è il modo in cui un gruppo impara quali correzioni valgono la pena.\n\n"
            "**Limiti.** Contano solo i periodi di prova (dove esistono entrambe le previsioni), quindi pochi "
            "giorni con eventi possono spostare molto il dato sugli eventi: se il numero tra parentesi è piccolo, "
            "leggilo come un indizio, non come un verdetto.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 6.1 Beware of limitations (human biases)",
                                      "Sezione 6.1 Beware of limitations (i limiti del giudizio)"),
             "url": FPP + "06-judgmental.html#sec-judgmental-limitations", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 6.2, part \"Systematically evaluate forecasts\"",
                                      "Sezione 6.2, parte \"Systematically evaluate forecasts\""),
             "url": FPP + "06-judgmental.html#systematically-evaluate-forecasts", "status": "green",
             "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 6.7 Judgmental adjustments (use them sparingly)",
                                      "Sezione 6.7 Judgmental adjustments (usarle con parsimonia)"),
             "url": FPP + "06-judgmental.html#sec-judgmental-adjustments", "status": "green", "checked": "2026-12-23"},
            {"book": "DFBP", "where": ("Section 12.2.1 Process efficacy (Forecast Value Added)", "Sezione 12.2.1 Process efficacy (Forecast Value Added)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # Forecast → Advanced: choose the models → Exponential smoothing (plain-words label added with FPP ch.8)
    # ------------------------------------------------------------------------------------------------
    "g_model_ets": {
        "kind": "in_tool",
        "title": ("Exponential smoothing (ETS)", "Livellamento esponenziale (ETS)"),
        "tldr": (
            "A forecast built from a weighted average of the past where recent days count most, keeping track of "
            "the level, the trend and the season. Its label, like ETS(M,N,M), says which of those it uses.",
            "Una previsione costruita con una media pesata del passato in cui i giorni recenti contano di più, "
            "tenendo traccia di livello, tendenza e stagionalità. La sua etichetta, come ETS(M,N,M), dice quali usa.",
        ),
        "what": (
            "One of the models the app tests. In the results table its settings read like **ETS(M,N,M): no "
            "trend, season grows with the level**. The three letters are **E**rror, **T**rend, **S**eason:\n"
            "- **Trend**: N = none, A = a straight trend, Ad = a trend that flattens out (*damped*).\n"
            "- **Season**: N = none, A = the same size every season, M = bigger when sales are higher.\n"
            "- **Error**: A or M, how the uncertainty grows (it doesn't change the forecast line).\n\n"
            "*Example: an ice-cream shop that keeps growing, with summer peaks that grow too, would be ETS(M,A,M).*",
            "Uno dei modelli che l'app mette alla prova. Nella tabella dei risultati le sue impostazioni si leggono "
            "come **ETS(M,N,M): senza tendenza, stagionalità che cresce con il livello**. Le tre lettere sono "
            "**E**rrore, **T**endenza, **S**tagionalità:\n"
            "- **Tendenza**: N = nessuna, A = lineare, Ad = una tendenza che si appiattisce (*smorzata*).\n"
            "- **Stagionalità**: N = nessuna, A = sempre della stessa ampiezza, M = più ampia quando le vendite "
            "sono più alte.\n"
            "- **Errore**: A o M, come cresce l'incertezza (non cambia la linea della previsione).\n\n"
            "*Esempio: una gelateria che continua a crescere, con picchi estivi che crescono anche loro, sarebbe "
            "ETS(M,A,M).*",
        ),
        "how": (
            "Each new value nudges three running estimates: the current **level**, the current **trend** and the "
            "**seasonal** shape. How strongly it nudges them (how fast old data is forgotten) is learned from the "
            "data. The app tries the possible combinations of letters and keeps the one with the best balance "
            "between fitting the past and staying simple; then, like every model, it is judged on the three "
            "hidden test blocks.",
            "Ogni nuovo valore corregge tre stime che si aggiornano: il **livello** attuale, la **tendenza** "
            "attuale e la forma **stagionale**. Quanto forte le corregge (quanto in fretta si dimentica il passato) "
            "viene imparato dai dati. L'app prova le combinazioni di lettere possibili e tiene quella con il "
            "miglior equilibrio tra adattarsi al passato e restare semplice; poi, come ogni modello, viene "
            "giudicata sui tre blocchi di prova nascosti.",
        ),
        "why": (
            "It is one of the most widely used and reliable families of forecasting methods for business data, "
            "and its label tells a planner in a few letters what the model believes about the series.",
            "È una delle famiglie di metodi di previsione più usate e affidabili sui dati aziendali, e la sua "
            "etichetta dice a un pianificatore in poche lettere cosa pensa il modello della serie.",
        ),
        "deep": (
            "**Weighted averages.** The simplest version (no trend, no season) is a weighted average where the "
            "weights shrink the further back you go: yesterday counts most, last month a little. Its forecast is a "
            "flat line at the latest level.\n\n"
            "**Damped trends.** A straight trend carried forever tends to overshoot on long horizons; a damped "
            "trend fades to flat. That is why damped versions are popular and often among the most accurate.\n\n"
            "**Choosing the letters.** The app's engine (AutoETS) fits the combinations and picks the one with the "
            "lowest AICc, a score that rewards a good fit and penalises extra parts. For seasons longer than 24 steps "
            "(e.g. 365 days) the app leaves the season out of this model, because seasonal exponential smoothing "
            "becomes unstable there; it also needs at least two full seasons of history.",
            "**Medie pesate.** La versione più semplice (senza tendenza né stagionalità) è una media pesata in cui i "
            "pesi calano andando indietro nel tempo: ieri conta di più, il mese scorso poco. La sua previsione è "
            "una linea piatta all'ultimo livello.\n\n"
            "**Tendenze smorzate.** Una tendenza lineare portata avanti per sempre tende a esagerare sugli orizzonti "
            "lunghi; una tendenza smorzata si appiattisce. Per questo le versioni smorzate sono molto usate e spesso "
            "tra le più precise.\n\n"
            "**Scegliere le lettere.** Il motore dell'app (AutoETS) prova le combinazioni e sceglie quella con "
            "l'AICc più basso, un punteggio che premia un buon adattamento e penalizza le parti in più. Per stagioni più "
            "lunghe di 24 periodi (es. 365 giorni) l'app toglie la stagionalità da questo modello, perché lì il "
            "livellamento stagionale diventa instabile; servono inoltre almeno due stagioni intere di storia.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 8.1 Simple exponential smoothing", "Sezione 8.1 Simple exponential smoothing"),
             "url": FPP + "08-exponential-smoothing.html#sec-ses", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 8.2, part \"Damped trend methods\"",
                                      "Sezione 8.2, parte \"Damped trend methods\""),
             "url": FPP + "08-exponential-smoothing.html#damped-trend-methods", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 8.4 A taxonomy of exponential smoothing methods (the letters)",
                                      "Sezione 8.4 A taxonomy of exponential smoothing methods (le lettere)"),
             "url": FPP + "08-exponential-smoothing.html#sec-taxonomy", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 8.6 Estimation and model selection (AICc)",
                                      "Sezione 8.6 Estimation and model selection (AICc)"),
             "url": FPP + "08-exponential-smoothing.html#sec-ets-estimation", "status": "green", "checked": "2026-12-24"},
            {"book": "MMTSF", "where": ("Sections 5.1.4 Mechanics of exponentially decaying weights, 5.2.5 Damped trend, 5.3 What modern libraries do", "Sezioni 5.1.4 pesi che decadono esponenzialmente, 5.2.5 tendenza smorzata, 5.3 cosa fanno le librerie moderne"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # Forecast → Advanced: choose the models → ARIMA (added with FPP chapter 9, decision 88)
    # ------------------------------------------------------------------------------------------------
    "g_model_arima": {
        "kind": "in_tool",
        "title": ("ARIMA", "ARIMA"),
        "tldr": (
            "A model that forecasts from the series' own recent values and its own recent mistakes, often after "
            "turning the data into changes. Its label, like ARIMA(2,0,2)(2,1,1)[7], lists how much of each it uses.",
            "Un modello che prevede partendo dai valori recenti della serie e dai suoi errori recenti, spesso dopo "
            "aver trasformato i dati in variazioni. La sua etichetta, come ARIMA(2,0,2)(2,1,1)[7], dice quanto usa "
            "di ciascuno.",
        ),
        "what": (
            "One of the models the app tests. Its label has two groups of three numbers, then the season length:\n"
            "- **(p, d, q)** for the days just before: **p** = how many past values it looks at, **d** = how many "
            "times it turns the data into changes first (0 or 1), **q** = how many past mistakes it corrects for.\n"
            "- **(P, D, Q)[m]**: the same three ideas, one season back (m = 7: the same weekday last week).\n"
            "- **+ n factor(s)**: your own columns and holidays, used alongside.\n\n"
            "*Example: ARIMA(2,0,2)(2,1,1)[7] looks at the last 2 days and the same day of the last 2 weeks, works "
            "on week-on-week changes (D = 1), and corrects for its 2 latest daily misses and last week's miss.*",
            "Uno dei modelli che l'app mette alla prova. La sua etichetta ha due gruppi di tre numeri, poi la "
            "durata della stagione:\n"
            "- **(p, d, q)** per i giorni appena prima: **p** = quanti valori passati guarda, **d** = quante volte "
            "trasforma prima i dati in variazioni (0 o 1), **q** = di quanti errori passati tiene conto.\n"
            "- **(P, D, Q)[m]**: le stesse tre idee, una stagione indietro (m = 7: lo stesso giorno della "
            "settimana scorsa).\n"
            "- **+ n fattore/i**: le tue colonne e le festività, usate insieme.\n\n"
            "*Esempio: ARIMA(2,0,2)(2,1,1)[7] guarda gli ultimi 2 giorni e lo stesso giorno delle ultime 2 "
            "settimane, lavora sulle variazioni da una settimana all'altra (D = 1), e tiene conto dei suoi 2 errori "
            "giornalieri più recenti e dell'errore della settimana scorsa.*",
        ),
        "how": (
            "The app's engine (AutoARIMA) first decides whether to work on changes instead of levels (a test for a "
            "wandering level), then tries many combinations of the other numbers, step by step, keeping the one "
            "with the best balance between fit and simplicity (the AICc score). With your factors it becomes a "
            "regression whose leftover errors are modelled by ARIMA. Then, like every model, it is judged on the "
            "three hidden test blocks.",
            "Il motore dell'app (AutoARIMA) decide prima se lavorare sulle variazioni invece che sui livelli (un "
            "test per il livello che vaga), poi prova molte combinazioni degli altri numeri, passo dopo passo, e "
            "tiene quella con il miglior equilibrio tra adattamento e semplicità (il punteggio AICc). Con i tuoi "
            "fattori diventa una regressione i cui errori residui sono modellati da ARIMA. Poi, come ogni modello, "
            "viene giudicato sui tre blocchi di prova nascosti.",
        ),
        "why": (
            "ARIMA captures how today depends on the recent past in a way other models don't, and with factors it "
            "can also measure promotions and holidays. Having it in the line-up gives the comparison a strong, "
            "well-known contender.",
            "ARIMA coglie il modo in cui oggi dipende dal passato recente in un modo che gli altri modelli non "
            "colgono, e con i fattori può anche misurare promozioni e festività. Averlo tra i candidati dà al "
            "confronto un concorrente forte e conosciuto.",
        ),
        "deep": (
            "**Why changes.** ARIMA needs data whose behaviour doesn't depend on when you look (*stationary*). A "
            "trend or a season breaks that, so ARIMA first takes differences: today minus yesterday (d) or minus "
            "the same day last season (D).\n\n"
            "**Values and mistakes.** The AR part is a regression on the series' own past values; the MA part is "
            "a regression on its own past forecast errors (not the same thing as a moving average of the data).\n\n"
            "**Different machines, slightly different picks.** The step-by-step search can land on a neighbouring "
            "combination when tiny rounding differs, so the label may change a little between computers while the "
            "accuracy stays close. The app tests both ARIMA and ETS and lets the test errors decide.\n\n"
            "**The yearly shape.** A 365-day season is too long for ARIMA's seasonal part, so on daily data with a "
            "year or more of history the app adds the shape of the year as smooth sine/cosine waves (shown as "
            "\"+ yearly shape\"): the book's *dynamic harmonic regression*.\n\n"
            "**Limits here.** Other seasons longer than 24 steps are left out of ARIMA, and the seasonal part needs at "
            "least three full seasons of history. Because the search is slow, ARIMA is off by default on hourly "
            "data and in \"All series\" (you can tick it back on).",
            "**Perché le variazioni.** ARIMA vuole dati il cui comportamento non dipende da quando li si guarda "
            "(*stazionari*). Una tendenza o una stagionalità lo impediscono, quindi ARIMA prima calcola differenze: "
            "oggi meno ieri (d) o meno lo stesso giorno della stagione scorsa (D).\n\n"
            "**Valori ed errori.** La parte AR è una regressione sui valori passati della serie; la parte MA è una "
            "regressione sui suoi errori di previsione passati (non è la stessa cosa di una media mobile dei "
            "dati).\n\n"
            "**Computer diversi, scelte un po' diverse.** La ricerca passo dopo passo può fermarsi su una "
            "combinazione vicina quando cambiano piccoli arrotondamenti, quindi l'etichetta può variare un po' tra "
            "computer mentre la precisione resta simile. L'app prova sia ARIMA sia ETS e lascia decidere gli errori "
            "di prova.\n\n"
            "**L'andamento annuale.** Una stagione di 365 giorni è troppo lunga per la parte stagionale di ARIMA, "
            "quindi sui dati giornalieri con almeno un anno di storia l'app aggiunge la forma dell'anno come onde "
            "seno/coseno morbide (mostrate come \"+ andamento annuale\"): la *dynamic harmonic regression* del "
            "libro.\n\n"
            "**Limiti qui.** Le altre stagioni più lunghe di 24 periodi non entrano in ARIMA, e la parte stagionale "
            "richiede almeno tre stagioni intere di storia. Poiché la ricerca è lenta, ARIMA è spento di default "
            "sui dati orari e in \"Tutte le serie\" (si può riattivare).",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 9.1 Stationarity and differencing", "Sezione 9.1 Stationarity and differencing"),
             "url": FPP + "09-arima.html#sec-stationarity", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Sections 9.3 to 9.5 AR, MA and ARIMA models", "Sezioni da 9.3 a 9.5 modelli AR, MA e ARIMA"),
             "url": FPP + "09-arima.html#sec-AR", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 9.7, part \"How does AutoARIMA() work?\"",
                                      "Sezione 9.7, parte \"How does AutoARIMA() work?\""),
             "url": FPP + "09-arima.html#how-does-autoarima-work", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 9.9 Seasonal ARIMA models", "Sezione 9.9 Seasonal ARIMA models"),
             "url": FPP + "09-arima.html#sec-seasonal-arima", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 10.5 Dynamic harmonic regression (the yearly shape)",
                                      "Sezione 10.5 Dynamic harmonic regression (l'andamento annuale)"),
             "url": FPP + "10-dynamic-regression.html#sec-dhr", "status": "green", "checked": "2026-12-24"},
            {"book": "MMTSF", "where": ("Sections 4.2.2 Differencing, 4.2.12 ARIMAX, 4.3 AutoARIMA (AICc)", "Sezioni 4.2.2 differenziazione, 4.2.12 ARIMAX, 4.3 AutoARIMA (AICc)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },

    # ------------------------------------------------------------------------------------------------
    # All series → Total (bottom-up added with FPP chapter 11, decision 95)
    # ------------------------------------------------------------------------------------------------
    "g_all_total": {
        "kind": "in_tool",
        "title": ("The Total row", "La riga Totale"),
        "tldr": (
            "The Total is the sum of your series added together, and its forecast is the sum of their forecasts, "
            "so the numbers always add up: one consistent plan from shop to company level.",
            "Il Totale è la somma delle tue serie, e la sua previsione è la somma delle loro previsioni, così i "
            "numeri tornano sempre: un unico piano coerente dal negozio all'azienda.",
        ),
        "what": (
            "An extra row in the All series table, for data that is added up (sales, orders). Its actual values "
            "are your series added together; its forecast adds up each series' chosen forecast. The table shows "
            "how accurate that sum was on the test blocks, like any other row.\n\n"
            "*Example: Milano 22,000 + Roma 17,000 + Torino 7,000 = Total 46,000, never a Total of 45,600 that "
            "contradicts the shops.*",
            "Una riga in più nella tabella Tutte le serie, per dati che si sommano (vendite, ordini). I suoi valori "
            "reali sono le tue serie sommate; la sua previsione somma la previsione scelta di ciascuna serie. La "
            "tabella mostra quanto è stata precisa quella somma sui blocchi di prova, come per ogni altra riga.\n\n"
            "*Esempio: Milano 22.000 + Roma 17.000 + Torino 7.000 = Totale 46.000, mai un Totale di 45.600 che "
            "contraddice i negozi.*",
        ),
        "how": (
            "Each series is forecast with its own best model first. The Total's forecast is then their sum, step "
            "by step (the *bottom-up* approach), and the same sum of their test forecasts is compared with the real "
            "Total to score it. If some series ran on different test blocks or horizons, the Total keeps a model of "
            "its own instead.",
            "Prima ogni serie viene prevista con il suo modello migliore. La previsione del Totale è poi la loro "
            "somma, periodo per periodo (l'approccio *bottom-up*), e la stessa somma delle loro previsioni di prova "
            "viene confrontata con il Totale reale per dargli un voto. Se alcune serie hanno blocchi di prova o "
            "orizzonti diversi, il Totale tiene invece un modello suo.",
        ),
        "why": (
            "A plan must be consistent: purchasing, finance and each shop should work from numbers that add up. "
            "Forecasting the Total separately would give a figure that doesn't match the shops. On the sample, the "
            "sum was also more accurate than forecasting the Total on its own.",
            "Un piano deve essere coerente: acquisti, finanza e ogni negozio devono lavorare su numeri che "
            "tornano. Prevedere il Totale a parte darebbe una cifra che non coincide con i negozi. Sul campione, la "
            "somma è stata anche più precisa della previsione del Totale da solo.",
        ),
        "deep": (
            "**Coherent forecasts.** When series form a hierarchy (shops into a company), forecasts are *coherent* "
            "if the lower levels add up to the higher ones. Bottom-up is the simplest way to get there.\n\n"
            "**Other ways.** Top-down splits a Total forecast by historical shares; *reconciliation* adjusts all "
            "forecasts together so they add up. The app tried the book's simple (OLS) reconciliation on the sample: "
            "it made the shops' forecasts worse, so the app uses bottom-up.\n\n"
            "**Limits.** Only one level (series and their Total), and only for data that is summed. Deeper "
            "structures (shop × product, regions) are not handled here.",
            "**Previsioni coerenti.** Quando le serie formano una gerarchia (negozi dentro un'azienda), le "
            "previsioni sono *coerenti* se i livelli bassi si sommano a quelli alti. Il bottom-up è il modo più "
            "semplice per arrivarci.\n\n"
            "**Altri modi.** Il top-down divide la previsione del Totale secondo le quote storiche; la "
            "*riconciliazione* corregge tutte le previsioni insieme perché tornino. L'app ha provato sul campione la "
            "riconciliazione semplice del libro (OLS): peggiorava le previsioni dei negozi, quindi l'app usa il "
            "bottom-up.\n\n"
            "**Limiti.** Un solo livello (le serie e il loro Totale), e solo per dati che si sommano. Strutture più "
            "profonde (negozio × prodotto, regioni) qui non sono gestite.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 11.1 Hierarchical and grouped time series",
                                      "Sezione 11.1 Hierarchical and grouped time series"),
             "url": FPP + "11-hierarchical-forecasting.html#sec-hts", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 11.2, part \"The bottom-up approach\"",
                                      "Sezione 11.2, parte \"The bottom-up approach\""),
             "url": FPP + "11-hierarchical-forecasting.html#the-bottom-up-approach", "status": "green",
             "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 11.3 Forecast reconciliation", "Sezione 11.3 Forecast reconciliation"),
             "url": FPP + "11-hierarchical-forecasting.html#sec-reconciliation", "status": "green",
             "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Sections 7.2 One number forecast and 7.4 One number mindset", "Sezioni 7.2 One number forecast e 7.4 One number mindset"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 1: the sidebar (one entry per section, decision 101)
    # ================================================================================================
    "g_sb_data": {
        "kind": "in_tool",
        "title": ("1 · Data: what the app needs", "1 · Dati: cosa serve all'app"),
        "tldr": (
            "A table with one column of dates and one of numbers is enough. Try the sample first, or upload your "
            "own CSV or Excel file: Italian dates and numbers (31/12/2024, 1.234,5) are understood.",
            "Basta una tabella con una colonna di date e una di numeri. Prova prima l'esempio, oppure carica un tuo "
            "file CSV o Excel: date e numeri all'italiana (31/12/2024, 1.234,5) vengono capiti.",
        ),
        "what": (
            "- **Language** (top): English or Italian; your choices stay when you switch.\n"
            "- **Where's your data?** The *sample* is invented daily sales for three shops (Milano, Roma, Torino) "
            "with promotions, holidays and a few planted surprises, good for exploring. *Upload* takes your file.\n"
            "- **The file**: one row per date (or per date and series), a date column, at least one number column. "
            "Extra columns, such as a shop name or a promotion flag, are optional.\n\n"
            "*Example: a sheet with columns date, shop, sales, promo, exported from your till system.*",
            "- **Lingua** (in alto): inglese o italiano; le tue scelte restano quando cambi.\n"
            "- **Da dove arrivano i dati?** L'*esempio* sono vendite giornaliere inventate di tre negozi (Milano, "
            "Roma, Torino) con promozioni, festività e qualche sorpresa inserita apposta, utile per esplorare. "
            "*Carica* prende il tuo file.\n"
            "- **Il file**: una riga per data (o per data e serie), una colonna di date, almeno una colonna di "
            "numeri. Altre colonne, come il nome del negozio o un indicatore di promozione, sono facoltative.\n\n"
            "*Esempio: un foglio con le colonne data, negozio, vendite, promo, esportato dal tuo gestionale.*",
        ),
        "how": (
            "The app guesses the column separator (comma, semicolon, tab), then reads every column as a whole: "
            "for dates it decides between day-first (Italian) and month-first (US) by which reading gives a "
            "regular calendar; for numbers it decides from the whole column whether the dot or the comma is the "
            "decimal mark, so 1.200 is read as one thousand two hundred in an Italian file.",
            "L'app indovina il separatore delle colonne (virgola, punto e virgola, tabulazione), poi legge ogni "
            "colonna per intero: per le date sceglie tra giorno-prima (italiano) e mese-prima (americano) in base a "
            "quale lettura dà un calendario regolare; per i numeri decide dall'intera colonna se il punto o la "
            "virgola è il separatore decimale, così 1.200 in un file italiano vale milleduecento.",
        ),
        "why": (
            "Most business files come straight out of a spreadsheet or a management system, with local habits. "
            "Reading them as they are means no reformatting before you can see anything.",
            "La maggior parte dei file aziendali esce direttamente da un foglio di calcolo o da un gestionale, con "
            "le abitudini locali. Leggerli così come sono vuol dire non doverli riformattare prima di vedere "
            "qualcosa.",
        ),
        "deep": (
            "**One series or many.** A *long* file has one row per date per series (date, shop, sales); a *wide* "
            "file has one column per series (date, Milano, Roma). Both work: pick the series column in step 2, or "
            "leave it empty for wide files.\n\n"
            "**Ambiguous files.** A very short file whose dates all fall on days 1 to 12 of one month can be read "
            "either way (1-10 March, or January to October): give it a few more rows, or ISO dates (2024-03-01). "
            "A column where every number looks like 1.200 is read as thousands; the app is built for volumes.\n\n"
            "**Your data stays here.** The file is read inside the app; nothing is sent to outside services.",
            "**Una serie o molte.** Un file *lungo* ha una riga per data e per serie (data, negozio, vendite); uno "
            "*largo* ha una colonna per serie (data, Milano, Roma). Vanno bene entrambi: scegli la colonna delle "
            "serie al punto 2, o lasciala vuota per i file larghi.\n\n"
            "**File ambigui.** Un file molto corto con date tutte tra il 1 e il 12 di un mese può essere letto in "
            "due modi (1-10 marzo, o da gennaio a ottobre): aggiungi qualche riga in più, o usa date ISO "
            "(2024-03-01). Una colonna in cui ogni numero è come 1.200 viene letta come migliaia: l'app è pensata "
            "per i volumi.\n\n"
            "**I tuoi dati restano qui.** Il file viene letto dentro l'app; nulla viene inviato a servizi esterni.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.1 DataFrame objects (one row per time and series)",
                                      "Sezione 2.1 DataFrame objects (una riga per tempo e serie)"),
             "url": FPP + "02-graphics.html#sec-DataFrame", "status": "green", "checked": "2026-12-23"},
        ],
    },
    "g_sb_columns": {
        "kind": "in_tool",
        "title": ("2 · Columns: telling the app what is what", "2 · Colonne: dire all'app cosa è cosa"),
        "tldr": (
            "Point the app to your date column, the numbers to forecast and, if your file holds several shops or "
            "products, the column that names them. Optional columns (promotions, out of stock, your own forecast, "
            "price) make the analysis smarter.",
            "Indica all'app la colonna delle date, i numeri da prevedere e, se il file contiene più negozi o "
            "prodotti, la colonna che li distingue. Le colonne facoltative (promozioni, esaurito, la tua "
            "previsione, prezzo) rendono l'analisi più intelligente.",
        ),
        "what": (
            "- **Date column, Value to analyze**: when and how much.\n"
            "- **Column that names each series**: e.g. *shop*; each name becomes its own series, picked above the "
            "tabs.\n"
            "- **Out of stock (1 = yes)**: days when you couldn't sell, so sales show less than real demand.\n"
            "- **My forecast**: your own forecast, graded against the app's.\n"
            "- **Price**: to weigh series by value (units × price) in All series.\n"
            "- **Each series is a…, Unit of measure**: only for the forecast CSV, so other tools know what the "
            "numbers are (an item or a site, in pieces, boxes, kg...).\n"
            "- **Outside factors**: columns that move the numbers, like a promotion flag or temperature.\n"
            "- **Public holidays**: a country's holidays, added as a factor automatically.\n\n"
            "*Example: promo = 1 on promotion days lets the app measure the promotion's lift and plan for future "
            "ones.*",
            "- **Colonna delle date, Valore da analizzare**: quando e quanto.\n"
            "- **Colonna che identifica le serie**: es. *negozio*; ogni nome diventa una serie, scelta sopra le "
            "schede.\n"
            "- **Esaurito (1 = sì)**: giorni in cui non potevi vendere, quindi le vendite mostrano meno della "
            "domanda reale.\n"
            "- **La mia previsione**: la tua previsione, valutata contro quella dell'app.\n"
            "- **Prezzo**: per pesare le serie per valore (pezzi × prezzo) in Tutte le serie.\n"
            "- **Ogni serie è un…, Unità di misura**: solo per il CSV della previsione, così altri strumenti sanno "
            "cosa sono i numeri (un articolo o un sito, in pezzi, casse, kg...).\n"
            "- **Fattori esterni**: colonne che muovono i numeri, come un indicatore di promozione o la "
            "temperatura.\n"
            "- **Festività nazionali**: le festività di un paese, aggiunte automaticamente come fattore.\n\n"
            "*Esempio: promo = 1 nei giorni di promozione permette all'app di misurare l'effetto della promozione "
            "e di pianificare quelle future.*",
        ),
        "how": (
            "Out-of-stock days are treated as missing and estimated from the days around them, so the models learn "
            "demand rather than empty shelves; a week with some out-of-stock days is scaled up from its good days. "
            "Factors and holidays become extra inputs for the models that can use them (ARIMA, Regression, "
            "LightGBM). To forecast with a factor, add future rows with its planned values and the number left empty.",
            "I giorni esauriti vengono trattati come mancanti e stimati dai giorni vicini, così i modelli imparano "
            "la domanda invece degli scaffali vuoti; una settimana con alcuni giorni esauriti viene riportata in "
            "proporzione dai giorni buoni. Fattori e festività diventano input in più per i modelli che li sanno "
            "usare (ARIMA, Regressione, LightGBM). Per prevedere con un fattore, aggiungi righe future con i valori "
            "pianificati e il numero lasciato vuoto.",
        ),
        "why": (
            "Sales are not demand: an empty shelf or a promotion changes what you sell without changing what "
            "customers want in the same way. Telling the app about them separates the real pattern from the "
            "one-offs.",
            "Le vendite non sono la domanda: uno scaffale vuoto o una promozione cambiano ciò che vendi senza "
            "cambiare allo stesso modo ciò che i clienti vogliono. Dirlo all'app separa l'andamento vero dagli "
            "eventi isolati.",
        ),
        "deep": (
            "**Factors known in advance.** Calendar facts (holidays, planned promotions) can be used for real "
            "forecasts because their future values are known. A factor you can't know ahead, like next month's "
            "temperature, needs your own guess in the future rows: the forecast is then only as good as that "
            "guess.\n\n"
            "**Holidays as 0/1 columns.** A holiday is a *dummy variable*: 1 on the day, 0 otherwise. On weekly or "
            "monthly data it becomes the share of holiday days in the period.\n\n"
            "**Your forecast** is never used to build the app's forecast: it is only compared with it, so the "
            "comparison stays fair.",
            "**Fattori noti in anticipo.** I fatti di calendario (festività, promozioni pianificate) si possono "
            "usare per previsioni vere perché i loro valori futuri sono noti. Un fattore che non si conosce prima, "
            "come la temperatura del mese prossimo, richiede una tua stima nelle righe future: la previsione è "
            "allora buona quanto quella stima.\n\n"
            "**Festività come colonne 0/1.** Una festività è una *variabile indicatrice*: 1 nel giorno, 0 "
            "altrimenti. Sui dati settimanali o mensili diventa la quota di giorni festivi del periodo.\n\n"
            "**La tua previsione** non viene mai usata per costruire quella dell'app: viene solo confrontata, così "
            "il confronto resta onesto.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 7.4, parts \"Dummy variables\" and \"Intervention variables\"",
                                      "Sezione 7.4, parti \"Dummy variables\" e \"Intervention variables\""),
             "url": FPP + "07-regression.html#dummy-variables", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 7.6, part \"Ex-ante versus ex-post forecasts\" (future factor values)",
                                      "Sezione 7.6, parte \"Ex-ante versus ex-post forecasts\" (valori futuri dei fattori)"),
             "url": FPP + "07-regression.html#ex-ante-versus-ex-post-forecasts", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 13.7, part \"Missing values\"", "Sezione 13.7, parte \"Missing values\""),
             "url": FPP + "13-practical.html#missing-values", "status": "green", "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Section 3.2 Shortage-censoring and uncollected orders (out of stock)", "Sezione 3.2 Shortage-censoring and uncollected orders (esauriti)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "DFBP", "where": ("Section 11.2 Value-weighted KPIs (price)", "Sezione 11.2 Value-weighted KPIs (prezzo)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_sb_time": {
        "kind": "in_tool",
        "title": ("3 · Time settings: the rhythm of your data", "3 · Impostazioni temporali: il ritmo dei dati"),
        "tldr": (
            "Choose how detailed the series should be (day, week, month...), how to add up values when you "
            "go coarser, how to fill gaps, and the season length. The app pre-fills sensible choices from your data.",
            "Scegli quanto deve essere dettagliata la serie (giorno, settimana, mese...), come sommare i valori "
            "quando la rendi meno dettagliata, come riempire i buchi e la durata della stagione. L'app propone "
            "scelte sensate a partire dai tuoi dati.",
        ),
        "what": (
            "- **One data point per…**: hour, day, week, month, quarter or year.\n"
            "- **Combine values by**: sum for things you count (sales, visits), average for levels (prices, "
            "temperatures).\n"
            "- **Fill missing time steps by**: connecting the dots, repeating the last value, or zero.\n"
            "- **Season length**: how many steps before the pattern repeats (7 days, 12 months, 24 hours); the "
            "app says which rhythms it found.\n"
            "- **History used**: for long, detailed files, only the recent years are analysed and forecast.\n\n"
            "*Example: three years of daily sales viewed per week becomes about 156 weekly totals, with a yearly "
            "season of 52 weeks.*",
            "- **Un dato ogni…**: ora, giorno, settimana, mese, trimestre o anno.\n"
            "- **Combina i valori con**: somma per ciò che si conta (vendite, visite), media per i livelli "
            "(prezzi, temperature).\n"
            "- **Riempi i periodi mancanti con**: interpolazione (unire i punti), ripetizione dell'ultimo valore, o "
            "zero.\n"
            "- **Lunghezza della stagionalità**: quanti periodi prima che l'andamento si ripeta (7 giorni, 12 mesi, 24 "
            "ore); l'app dice quali ritmi ha trovato.\n"
            "- **Storico usato**: per file lunghi e dettagliati, si analizzano e prevedono solo gli anni recenti.\n\n"
            "*Esempio: tre anni di vendite giornaliere viste per settimana diventano circa 156 totali settimanali, "
            "con una stagione annuale di 52 settimane.*",
        ),
        "how": (
            "Values are grouped into the chosen periods with the chosen rule. When days are summed into weeks or "
            "months, an incomplete first or last period is dropped, because a \"week\" holding one day would look "
            "like a slump. Gaps are then filled. The suggested season comes from checking which repeat lengths "
            "really show up in the data (a high autocorrelation at that lag).",
            "I valori vengono raggruppati nei periodi scelti con la regola scelta. Quando i giorni si sommano in "
            "settimane o mesi, un primo o ultimo periodo incompleto viene scartato, perché una \"settimana\" con un "
            "solo giorno sembrerebbe un crollo. Poi si riempiono i buchi. La stagione suggerita nasce dal "
            "controllare quali durate di ripetizione compaiono davvero nei dati (un'autocorrelazione alta a quel "
            "ritardo).",
        ),
        "why": (
            "The right level of detail depends on the decision: daily for staffing, weekly or monthly for "
            "purchasing. Coarser data is also smoother and faster to forecast. The season length tells every model "
            "which rhythm to look for, so it matters a lot.",
            "Il giusto livello di dettaglio dipende dalla decisione: giornaliero per i turni, settimanale o "
            "mensile per gli acquisti. I dati meno dettagliati sono anche più lisci e più veloci da prevedere. La "
            "durata della stagione dice a ogni modello quale ritmo cercare, quindi conta molto.",
        ),
        "deep": (
            "**Common season lengths.** Daily data: 7 (week), and 365 for the year; hourly: 24 (day) and 168 "
            "(week); weekly: 52; monthly: 12; quarterly: 4. Weeks don't fit a year exactly (52.18 on average), one "
            "reason weekly data is tricky.\n\n"
            "**Filling gaps** changes the data the models learn from: connecting the dots suits smooth series, "
            "zero suits genuinely empty days (a closed shop), repeating the last value suits levels like prices.\n\n"
            "**Recent history only.** Very long series rarely follow one model all the way; the app keeps the "
            "recent years (5 for daily data, 2 for hourly) for analysis and forecasts, and still uses the full "
            "history for the overview, the data checks and lasting changes.",
            "**Durate di stagione comuni.** Dati giornalieri: 7 (settimana) e 365 per l'anno; orari: 24 (giorno) e "
            "168 (settimana); settimanali: 52; mensili: 12; trimestrali: 4. Le settimane non stanno esattamente in "
            "un anno (52,18 in media), uno dei motivi per cui i dati settimanali sono difficili.\n\n"
            "**Riempire i buchi** cambia i dati da cui i modelli imparano: l'interpolazione va bene per serie lisce, "
            "zero per giorni davvero vuoti (negozio chiuso), ripetere l'ultimo valore per livelli come i prezzi.\n\n"
            "**Solo la storia recente.** Le serie molto lunghe raramente seguono un unico modello dall'inizio alla "
            "fine; l'app tiene gli anni recenti (5 per i dati giornalieri, 2 per gli orari) per analisi e "
            "previsioni, e usa comunque tutta la storia per la panoramica, i controlli dei dati e i cambiamenti "
            "duraturi.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.1, part \"The seasonal period\"", "Sezione 2.1, parte \"The seasonal period\""),
             "url": FPP + "02-graphics.html#the-seasonal-period", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 13.1 Weekly, daily and sub-daily data", "Sezione 13.1 Weekly, daily and sub-daily data"),
             "url": FPP + "13-practical.html#sec-weekly", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 13.6, part \"Forecasting very long time series\"",
                                      "Sezione 13.6, parte \"Forecasting very long time series\""),
             "url": FPP + "13-practical.html#forecasting-very-long-time-series", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 13.7, part \"Missing values\"", "Sezione 13.7, parte \"Missing values\""),
             "url": FPP + "13-practical.html#missing-values", "status": "green", "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Section 5.3 How do you select the most appropriate aggregation level?", "Sezione 5.3 How do you select the most appropriate aggregation level?"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 2: Data analysis (one entry per section, decision 102)
    # ================================================================================================
    "g_an_findings": {
        "kind": "in_tool",
        "title": ("Key findings", "Risultati principali"),
        "tldr": (
            "The most important facts about your series in a few lines: is it growing, what is its rhythm, how "
            "hard is it to forecast, what moves it, and is the data clean.",
            "I fatti più importanti sulla tua serie in poche righe: cresce o cala, qual è il suo ritmo, quanto è "
            "difficile da prevedere, cosa la muove, e se i dati sono puliti.",
        ),
        "what": (
            "A short list written for a busy reader, each line backed by a section further down:\n"
            "- **Growth**: the last 12 months vs the 12 before (or the trend per year with less history).\n"
            "- **Rhythm**: the main repeating pattern, its strength, and its highest and lowest points.\n"
            "- **Forecastability**: how wrong a simple average would be, and the demand type.\n"
            "- **Events and factors**: how much promotions or holidays move the numbers.\n"
            "- **Lasting changes** and **data check**.\n\n"
            "*Example: \"highest on Saturday (+31% vs trend), lowest on Monday (−15%)\" tells a manager where to "
            "put staff.*",
            "Un breve elenco scritto per chi ha poco tempo, ogni riga sostenuta da una sezione più in basso:\n"
            "- **Crescita**: gli ultimi 12 mesi rispetto ai 12 precedenti (o la tendenza annua con meno storia).\n"
            "- **Ritmo**: l'andamento ricorrente principale, la sua forza, i punti più alti e più bassi.\n"
            "- **Prevedibilità**: quanto sbaglierebbe una semplice media, e il tipo di domanda.\n"
            "- **Eventi e fattori**: quanto promozioni o festività muovono i numeri.\n"
            "- **Cambiamenti duraturi** e **controllo dei dati**.\n\n"
            "*Esempio: \"punto più alto sabato (+31% sulla tendenza), più basso lunedì (−15%)\" dice a un "
            "responsabile dove mettere il personale.*",
        ),
        "how": (
            "Each line is a summary of a calculation shown in detail below: growth from the totals of two "
            "12-month periods, the rhythm from the seasonal part of the trend/season/noise split, forecastability "
            "from testing a simple moving average on the recent past, event effects from comparing event periods "
            "with similar ordinary ones.",
            "Ogni riga riassume un calcolo mostrato in dettaglio più sotto: la crescita dai totali di due periodi "
            "di 12 mesi, il ritmo dalla parte stagionale della scomposizione tendenza/stagionalità/rumore, la "
            "prevedibilità dal mettere alla prova una semplice media mobile sul passato recente, l'effetto degli "
            "eventi dal confronto tra periodi con eventi e periodi normali simili.",
        ),
        "why": (
            "Looking at the data before forecasting is the first rule of good forecasting. These lines give the "
            "big picture in seconds, so you know what to expect from the models.",
            "Guardare i dati prima di prevedere è la prima regola di una buona previsione. Queste righe danno il "
            "quadro generale in pochi secondi, così sai cosa aspettarti dai modelli.",
        ),
        "deep": (
            "**Trend, season, cycle.** A *trend* is a long-term rise or fall; a *seasonal* pattern repeats with a "
            "fixed length (week, year); a *cycle* rises and falls without a fixed length (the business cycle). The "
            "findings talk about trend and seasons; cycles need many years of data.\n\n"
            "**Numbers vs trend.** \"+31% vs trend\" means that day is typically 31% above the series' underlying "
            "level at that time, not 31% above the yearly average.",
            "**Tendenza, stagionalità, ciclo.** Una *tendenza* è una crescita o un calo di lungo periodo; un "
            "andamento *stagionale* si ripete con una durata fissa (settimana, anno); un *ciclo* sale e scende senza "
            "una durata fissa (il ciclo economico). I risultati parlano di tendenza e stagionalità; i cicli "
            "richiedono molti anni di dati.\n\n"
            "**Numeri rispetto alla tendenza.** \"+31% sulla tendenza\" vuol dire che quel giorno è tipicamente il "
            "31% sopra il livello di fondo della serie in quel momento, non il 31% sopra la media dell'anno.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.3 Time series patterns", "Sezione 2.3 Time series patterns"),
             "url": FPP + "02-graphics.html#sec-tspatterns", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 4.3 STL features (strength, peak and trough)",
                                      "Sezione 4.3 STL features (forza, picco e minimo)"),
             "url": FPP + "04-features.html#sec-stlfeatures", "status": "green", "checked": "2026-12-23"},
        ],
    },
    "g_an_quality": {
        "kind": "in_tool",
        "title": ("Data quality", "Qualità dei dati"),
        "tldr": (
            "Six quick checks with traffic lights: gaps, unreadable dates, repeated dates, odd values, runs of zeros "
            "and length of history. Green is fine, yellow is worth a look, red should be fixed before trusting a "
            "forecast.",
            "Sei controlli rapidi con semaforo: buchi, date illeggibili, date ripetute, valori strani, sequenze di "
            "zeri e lunghezza dello storico. Verde va bene, giallo merita uno sguardo, rosso va sistemato prima di "
            "fidarsi di una previsione.",
        ),
        "what": (
            "- **Gaps**: dates with no data, and how they were filled.\n"
            "- **Dates**: rows whose date couldn't be read (skipped).\n"
            "- **Duplicates**: dates appearing more than once (combined).\n"
            "- **Values**: text instead of numbers, or negative values.\n"
            "- **Zeros**: long runs of zero, which may be stock-outs or closures.\n"
            "- **History**: enough years to learn the seasons?\n"
            "- **Out of stock**: how many periods had their demand estimated.\n"
            "You can also look at the cleaned data and download it as CSV.\n\n"
            "*Example: 14 zero days in a row in August may be a summer closure, not a lack of demand.*",
            "- **Buchi**: date senza dati, e come sono state riempite.\n"
            "- **Date**: righe la cui data non si è potuta leggere (saltate).\n"
            "- **Duplicati**: date che compaiono più volte (combinate).\n"
            "- **Valori**: testo al posto dei numeri, o valori negativi.\n"
            "- **Zeri**: lunghe sequenze di zeri, che possono essere esauriti o chiusure.\n"
            "- **Storico**: abbastanza anni per imparare le stagionalità?\n"
            "- **Esaurito**: quanti periodi hanno avuto la domanda stimata.\n"
            "Puoi anche guardare i dati puliti e scaricarli in CSV.\n\n"
            "*Esempio: 14 giorni di fila a zero in agosto possono essere una chiusura estiva, non mancanza di "
            "domanda.*",
        ),
        "how": (
            "Each check counts the problem in the prepared series (after grouping into the chosen periods) and "
            "colours it: green when there is nothing to report, yellow when it is worth a look, red when it would "
            "seriously mislead the models (for example less than two full seasons of history).",
            "Ogni controllo conta il problema nella serie preparata (dopo il raggruppamento nei periodi scelti) e "
            "lo colora: verde quando non c'è nulla da segnalare, giallo quando merita uno sguardo, rosso quando "
            "ingannerebbe seriamente i modelli (per esempio meno di due stagioni intere di storia).",
        ),
        "why": (
            "Every model learns from the data as it is: a gap filled badly, a run of zeros from a closure or a "
            "duplicated day becomes a pattern the model tries to repeat. Checking first is cheaper than "
            "explaining a strange forecast later.",
            "Ogni modello impara dai dati così come sono: un buco riempito male, una sequenza di zeri per una "
            "chiusura o un giorno duplicato diventano un andamento che il modello cerca di ripetere. Controllare "
            "prima costa meno che spiegare dopo una previsione strana.",
        ),
        "deep": (
            "**Missing values can bias forecasts.** If a shop is closed on holidays and the day after is busier, "
            "simply filling the gap hides that effect; the holiday factor helps the models learn it.\n\n"
            "**Zero is not always \"no demand\".** A long run of zeros often means nothing could be sold (out of "
            "stock, closed). Marking it with an out-of-stock column lets the app estimate the real demand.\n\n"
            "**Outliers.** Unusual single values are handled in the Anomalies tab, where you can choose to let the "
            "models ignore them.",
            "**I valori mancanti possono distorcere le previsioni.** Se un negozio è chiuso nei festivi e il giorno "
            "dopo è più pieno, riempire semplicemente il buco nasconde l'effetto; il fattore festività aiuta i "
            "modelli a impararlo.\n\n"
            "**Zero non vuol dire sempre \"nessuna domanda\".** Una lunga sequenza di zeri spesso significa che non "
            "si poteva vendere (esaurito, chiuso). Segnarla con una colonna di esaurito permette all'app di stimare "
            "la domanda reale.\n\n"
            "**Valori anomali.** I singoli valori insoliti si gestiscono nella scheda Anomalie, dove puoi scegliere "
            "di farli ignorare ai modelli.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 13.7 Dealing with outliers and missing values",
                                      "Sezione 13.7 Dealing with outliers and missing values"),
             "url": FPP + "13-practical.html#sec-missing-outliers", "status": "green", "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Section 3.2 Shortage-censoring and uncollected orders (zeros and stock-outs)", "Sezione 3.2 Shortage-censoring and uncollected orders (zeri ed esauriti)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_an_overview": {
        "kind": "in_tool",
        "title": ("Overview: five ways to look at the series", "Panoramica: cinque modi di guardare la serie"),
        "tldr": (
            "Key numbers, then five views of the same data: over time, year over year, as a calendar, as a "
            "distribution, and as growth. Each view makes a different pattern easy to spot.",
            "Numeri chiave, poi cinque viste degli stessi dati: nel tempo, anno su anno, come calendario, come "
            "distribuzione e come crescita. Ogni vista rende facile notare un andamento diverso.",
        ),
        "what": (
            "- **Numbers**: data points, average, lowest, highest, growth.\n"
            "- **Over time**: the series as a line, with an optional moving average to see the direction.\n"
            "- **Year over year**: each year as its own line on the same Jan–Dec axis.\n"
            "- **Calendar**: one square per day, darker = higher.\n"
            "- **Distribution**: how often each value occurs, and the spread by weekday or month.\n"
            "- **Growth**: the rolling 12-month total vs the same 12 months a year earlier.\n\n"
            "*Example: in the calendar, a pale column every Monday and pale squares at Christmas show the weekly "
            "rhythm and the holidays at a glance.*",
            "- **Numeri**: punti dati, media, minimo, massimo, crescita.\n"
            "- **Nel tempo**: la serie come linea, con una media mobile facoltativa per vedere la direzione.\n"
            "- **Anno su anno**: ogni anno come linea a sé sullo stesso asse gen–dic.\n"
            "- **Calendario**: un quadratino per giorno, più scuro = più alto.\n"
            "- **Distribuzione**: quanto spesso compare ogni valore, e la dispersione per giorno o mese.\n"
            "- **Crescita**: il totale mobile di 12 mesi rispetto agli stessi 12 mesi dell'anno prima.\n\n"
            "*Esempio: nel calendario, una colonna chiara ogni lunedì e quadratini chiari a Natale mostrano a colpo "
            "d'occhio il ritmo settimanale e le festività.*",
        ),
        "how": (
            "The moving average replaces each point with the average of the points around it (centred), so short "
            "wiggles cancel out. Year over year puts every year on the same calendar axis (smoothed over 7 days on "
            "daily data). The distribution boxes show the middle half of the values, with dots for unusual ones. "
            "Growth compares rolling 12-month totals, which removes the season from the comparison.",
            "La media mobile sostituisce ogni punto con la media dei punti intorno (centrata), così le piccole "
            "oscillazioni si annullano. Anno su anno mette ogni anno sullo stesso asse di calendario (lisciato su 7 "
            "giorni sui dati giornalieri). I box della distribuzione mostrano la metà centrale dei valori, con punti "
            "per quelli insoliti. La crescita confronta totali mobili di 12 mesi, il che toglie la stagionalità dal "
            "confronto.",
        ),
        "why": (
            "No single chart shows everything: the line shows direction, year over year shows whether the season "
            "is changing, the calendar shows rhythms and closures, the distribution shows how wide the swings are.",
            "Nessun grafico mostra tutto: la linea mostra la direzione, anno su anno mostra se la stagionalità sta "
            "cambiando, il calendario mostra ritmi e chiusure, la distribuzione mostra quanto sono ampie le "
            "oscillazioni.",
        ),
        "deep": (
            "**Moving-average window.** A window equal to the season length (7 on daily data) cancels the seasonal "
            "wiggle. For an even season such as 12 months, the book uses a \"2×12\" average to stay exactly centred; "
            "the app's simple 12-step average is very slightly off-centre.\n\n"
            "**Seasonal plots.** Year over year is the book's *seasonal plot*. A close relative, the *subseries "
            "plot* (one mini chart per month across the years), shows whether a single month is changing over "
            "time; the app doesn't draw it.\n\n"
            "**Five-number summary.** Each box is drawn from the minimum, quartiles and maximum: half the values "
            "sit inside the box.",
            "**Finestra della media mobile.** Una finestra pari alla durata della stagione (7 sui dati "
            "giornalieri) annulla l'oscillazione stagionale. Per una stagione pari, come 12 mesi, il libro usa una "
            "media \"2×12\" per restare esattamente centrata; la semplice media a 12 passi dell'app è leggermente "
            "fuori centro.\n\n"
            "**Grafici stagionali.** Anno su anno è il *seasonal plot* del libro. Un parente stretto, il *subseries "
            "plot* (un mini grafico per ogni mese attraverso gli anni), mostra se un singolo mese sta cambiando nel "
            "tempo; l'app non lo disegna.\n\n"
            "**Riepilogo a cinque numeri.** Ogni box nasce da minimo, quartili e massimo: metà dei valori sta "
            "dentro il box.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.2 Time plots", "Sezione 2.2 Time plots"),
             "url": FPP + "02-graphics.html#time-plots", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Sections 2.4 and 2.5 Seasonal and subseries plots",
                                      "Sezioni 2.4 e 2.5 Seasonal e subseries plots"),
             "url": FPP + "02-graphics.html#seasonal-plots", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 3.3 Moving averages", "Sezione 3.3 Moving averages"),
             "url": FPP + "03-decomposition.html#sec-moving-averages", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 4.1 Some simple statistics (five-number summary)",
                                      "Sezione 4.1 Some simple statistics (riepilogo a cinque numeri)"),
             "url": FPP + "04-features.html#some-simple-statistics", "status": "green", "checked": "2026-12-23"},
        ],
    },
    "g_an_patterns": {
        "kind": "in_tool",
        "title": ("Patterns: trend and seasonality", "Andamenti: tendenza e stagionalità"),
        "tldr": (
            "The series split into three layers: the long-term trend, the repeating season, and the leftover "
            "noise. Two scores from 0 to 1 say how strong the trend and the season are.",
            "La serie divisa in tre strati: la tendenza di lungo periodo, la stagionalità che si ripete e il rumore "
            "che resta. Due punteggi da 0 a 1 dicono quanto sono forti tendenza e stagionalità.",
        ),
        "what": (
            "- **Trend strength, Seasonality strength**: 0 = no pattern, 1 = a perfectly clean one; above about "
            "0.6 is worth modelling.\n"
            "- **Repeating seasons found**: e.g. weekly and yearly.\n"
            "- **Average seasonal pattern**: how far above or below the trend each weekday (or month, hour) "
            "typically is.\n"
            "- **Trend, seasonality and noise**: four stacked charts, the data and its three layers.\n"
            "- **Show technical details**: a stationarity test and the autocorrelation charts (with their own guide).\n\n"
            "*Example: a seasonal pattern of +30% on Saturday and −15% on Monday means a Saturday sells about half "
            "as much again as a Monday.*",
            "- **Forza della tendenza, Forza della stagionalità**: 0 = nessun andamento, 1 = uno perfettamente "
            "pulito; sopra circa 0,6 vale la pena modellarlo.\n"
            "- **Stagionalità ricorrenti trovate**: es. settimanale e annuale.\n"
            "- **Schema stagionale medio**: quanto sopra o sotto la tendenza è tipicamente ogni giorno della "
            "settimana (o mese, ora).\n"
            "- **Tendenza, stagionalità e rumore**: quattro grafici impilati, i dati e i loro tre strati.\n"
            "- **Mostra dettagli tecnici**: un test di stazionarietà e i grafici di autocorrelazione (con la loro guida).\n\n"
            "*Esempio: uno schema stagionale di +30% il sabato e −15% il lunedì vuol dire che un sabato vende circa "
            "una volta e mezza un lunedì.*",
        ),
        "how": (
            "The app uses STL, a robust method that splits the series into trend + season + noise, adding up "
            "(*additive*), and lets the season change slowly over time. The strength scores compare how much the "
            "noise moves with how much each pattern moves. The seasons are found by checking which repeat lengths "
            "really show up in the data.",
            "L'app usa STL, un metodo robusto che divide la serie in tendenza + stagionalità + rumore, che si "
            "sommano (*additivo*), e permette alla stagionalità di cambiare lentamente nel tempo. I punteggi di "
            "forza confrontano quanto si muove il rumore con quanto si muove ciascun andamento. Le stagionalità si "
            "trovano controllando quali durate di ripetizione compaiono davvero nei dati.",
        ),
        "why": (
            "Knowing how much of the series is trend, season and noise tells you how forecastable it is and which "
            "models make sense: strong seasons call for seasonal models, mostly noise means simple averages are "
            "hard to beat.",
            "Sapere quanto della serie è tendenza, stagionalità e rumore dice quanto è prevedibile e quali modelli "
            "hanno senso: stagionalità forti chiedono modelli stagionali, soprattutto rumore vuol dire che le medie "
            "semplici sono difficili da battere.",
        ),
        "deep": (
            "**Additive or multiplicative.** In an additive split the season has the same size in euros whatever the "
            "level; in a multiplicative one it grows with the level (a % effect). The chart is additive; the "
            "anomaly check works on logged data, the multiplicative route, when all values are positive.\n\n"
            "**Seasonally adjusted data** = the data minus its season. It answers \"real growth, or just the "
            "time of year?\"; the trend panel is its smoothed version.\n\n"
            "**Which season?** The pattern follows the season length in the sidebar: change it (e.g. 7 to 365 on "
            "daily data) to see the other rhythm.\n\n"
            "**Stationarity.** A series whose behaviour doesn't depend on when you look is *stationary*; a trend or "
            "a season makes it non-stationary. The test shown only checks for a wandering level.",
            "**Additivo o moltiplicativo.** In una scomposizione additiva la stagionalità ha la stessa ampiezza in "
            "euro qualunque sia il livello; in una moltiplicativa cresce con il livello (un effetto in %). Il "
            "grafico è additivo; il controllo delle anomalie lavora sui dati in logaritmo, la via moltiplicativa, "
            "quando tutti i valori sono positivi.\n\n"
            "**Dati destagionalizzati** = i dati meno la loro stagionalità. Rispondono a \"crescita vera, o solo il "
            "periodo dell'anno?\"; il grafico della tendenza ne è la versione lisciata.\n\n"
            "**Quale stagionalità?** Lo schema segue la lunghezza della stagionalità nella barra laterale: cambiala "
            "(es. da 7 a 365 sui dati giornalieri) per vedere l'altro ritmo.\n\n"
            "**Stazionarietà.** Una serie il cui comportamento non dipende da quando la si guarda è *stazionaria*; "
            "una tendenza o una stagionalità la rendono non stazionaria. Il test mostrato controlla solo se il "
            "livello vaga.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 3.2 Time series components (additive, multiplicative, seasonally adjusted)",
                                      "Sezione 3.2 Time series components (additiva, moltiplicativa, destagionalizzata)"),
             "url": FPP + "03-decomposition.html#sec-components", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 3.6 STL decomposition", "Sezione 3.6 STL decomposition"),
             "url": FPP + "03-decomposition.html#sec-stl", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 4.3 STL features (the strength scores)", "Sezione 4.3 STL features (i punteggi di forza)"),
             "url": FPP + "04-features.html#sec-stlfeatures", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 9.1 Stationarity and differencing", "Sezione 9.1 Stationarity and differencing"),
             "url": FPP + "09-arima.html#sec-stationarity", "status": "green", "checked": "2026-12-24"},
        ],
    },
    "g_an_forecastability": {
        "kind": "in_tool",
        "title": ("Forecastability: how predictable is it?", "Prevedibilità: quanto è prevedibile?"),
        "tldr": (
            "How wrong a simple average would have been on the recent past: the lower, the easier the series. It "
            "is also the bar every model must beat. The demand type tells you whether sales are regular or "
            "patchy.",
            "Quanto avrebbe sbagliato una semplice media sul passato recente: più basso, più facile la serie. È "
            "anche la soglia che ogni modello deve superare. Il tipo di domanda dice se le vendite sono regolari o "
            "a singhiozzo.",
        ),
        "what": (
            "- **Error of a simple average**: total miss ÷ total actual, when a moving average forecast the recent "
            "past.\n"
            "- **…too high (+) or too low (−)**: whether that average leaned one way.\n"
            "- **Demand type**: smooth, erratic, intermittent (many zero periods) or lumpy (many zeros and very "
            "different sizes).\n\n"
            "*Example: 15% means a lazy forecast already gets within about 15% of reality; a model scoring 6% is a "
            "real improvement.*",
            "- **Errore di una media semplice**: errore totale ÷ totale reale, quando una media mobile ha previsto "
            "il passato recente.\n"
            "- **…troppo alta (+) o bassa (−)**: se quella media tendeva da una parte.\n"
            "- **Tipo di domanda**: regolare, irregolare, intermittente (molti periodi a zero) o sporadica (molti "
            "zeri e quantità molto diverse).\n\n"
            "*Esempio: 15% vuol dire che una previsione pigra arriva già a circa il 15% dalla realtà; un modello al "
            "6% è un miglioramento vero.*",
        ),
        "how": (
            "The benchmark is the best of a few simple moving averages (for example the average of the same "
            "weekday over the last weeks), tested three times on recent blocks using only the data before each "
            "block. The demand type uses two numbers: the average gap between non-zero periods (ADI) and how much "
            "the non-zero values vary (CV²), measured around the trend and the season.",
            "Il riferimento è la migliore tra alcune medie mobili semplici (per esempio la media dello stesso "
            "giorno della settimana nelle ultime settimane), messa alla prova tre volte su blocchi recenti usando "
            "solo i dati prima di ogni blocco. Il tipo di domanda usa due numeri: la distanza media tra periodi non "
            "nulli (ADI) e quanto variano i valori non nulli (CV²), misurata attorno a tendenza e stagionalità.",
        ),
        "why": (
            "A forecast error means little without a comparison: 10% is excellent for a noisy product and poor for "
            "a steady one. The simple average gives every series its own fair yardstick.",
            "Un errore di previsione dice poco senza un confronto: 10% è ottimo per un prodotto rumoroso e scarso "
            "per uno stabile. La media semplice dà a ogni serie il suo metro equo.",
        ),
        "deep": (
            "**Benchmarks.** FPP's standard benchmarks are the mean, naive (repeat the last value), seasonal naive "
            "and drift. DFBP advises against naive (too easy to beat) and recommends trying a few moving averages and "
            "keeping the best: that is what the app does. It also tests seasonal naive as a model.\n\n"
            "**Another measure.** *Spectral entropy* scores forecastability from 0 (easy) to 1 (pure noise) without "
            "any forecast. The app prefers the benchmark error because it is in the same units as the model "
            "errors.\n\n"
            "**Demand types.** The cut-offs are ADI 1.32 and CV² 0.49. Intermittent and lumpy series suit the "
            "Croston model, which forecasts an average rate rather than each period.",
            "**Riferimenti.** I riferimenti classici di FPP sono la media, il naive (ripetere l'ultimo valore), il "
            "naive stagionale e il drift. DFBP sconsiglia il naive (troppo facile da battere) e raccomanda di provare "
            "alcune medie mobili e tenere la migliore: è ciò che fa l'app. Mette alla prova anche il naive stagionale "
            "come modello.\n\n"
            "**Un'altra misura.** L'*entropia spettrale* misura la prevedibilità da 0 (facile) a 1 (puro rumore) "
            "senza fare alcuna previsione. L'app preferisce l'errore del riferimento perché è nelle stesse unità "
            "degli errori dei modelli.\n\n"
            "**Tipi di domanda.** Le soglie sono ADI 1,32 e CV² 0,49. Le serie intermittenti e sporadiche si adattano "
            "al modello Croston, che prevede un ritmo medio invece di ogni periodo.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.2 Some simple forecasting methods (benchmarks)",
                                      "Sezione 5.2 Some simple forecasting methods (riferimenti)"),
             "url": FPP + "05-toolbox.html#sec-simple-methods", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 4.4 Other features (spectral entropy)", "Sezione 4.4 Other features (entropia spettrale)"),
             "url": FPP + "04-features.html#other-features", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 13.2 Time series of counts (Croston)", "Sezione 13.2 Time series of counts (Croston)"),
             "url": FPP + "13-practical.html#sec-counts", "status": "green", "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Section 10.1 Benchmarking (naive vs moving average) and 10.2 Why not the coefficient of variation", "Sezione 10.1 Benchmarking (naive o media mobile) e 10.2 perché non il coefficiente di variazione"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "MMTSF", "where": ("Sections 2.3 and 2.4.1 ADI-CV framework (Syntetos and Boylan cut-offs 1.32 and 0.49)", "Sezioni 2.3 e 2.4.1 schema ADI-CV (soglie di Syntetos e Boylan 1,32 e 0,49)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_an_drivers": {
        "kind": "in_tool",
        "title": ("Drivers: what moves the numbers", "Fattori: cosa muove i numeri"),
        "tldr": (
            "How much promotions, holidays and your other columns move the numbers: a % effect for on/off events, "
            "a correlation for numeric factors like temperature.",
            "Quanto promozioni, festività e le tue altre colonne muovono i numeri: un effetto in % per gli eventi "
            "sì/no, una correlazione per i fattori numerici come la temperatura.",
        ),
        "what": (
            "- **Event effect** (promo, holidays): e.g. +25% means event periods sell about a quarter more than "
            "similar ordinary periods.\n"
            "- **Correlation** (numeric factors): from −1 to +1, with a scatter chart of the factor against the "
            "numbers.\n\n"
            "*Example: holidays at −61% in the sample shops say they are mostly closed or quiet on public "
            "holidays.*",
            "- **Effetto degli eventi** (promo, festività): es. +25% vuol dire che i periodi con l'evento vendono "
            "circa un quarto in più di periodi normali simili.\n"
            "- **Correlazione** (fattori numerici): da −1 a +1, con un grafico a punti del fattore contro i "
            "numeri.\n\n"
            "*Esempio: festività a −61% nei negozi d'esempio dice che nei giorni festivi sono per lo più chiusi o "
            "tranquilli.*",
        ),
        "how": (
            "Each event period is compared with ordinary periods at the same point of the season, one or two "
            "seasons before and after (for example the same weekday in nearby weeks), so the weekly rhythm doesn't "
            "get mistaken for the event. For numeric factors, the correlation measures how closely the factor and "
            "the numbers move together in a straight line.",
            "Ogni periodo con l'evento viene confrontato con periodi normali nello stesso punto della stagione, una "
            "o due stagioni prima e dopo (per esempio lo stesso giorno della settimana nelle settimane vicine), "
            "così il ritmo settimanale non viene scambiato per l'evento. Per i fattori numerici, la correlazione "
            "misura quanto il fattore e i numeri si muovono insieme in linea retta.",
        ),
        "why": (
            "Knowing what moves demand helps plan it: if a promotion lifts sales by 25%, future promotions can be "
            "planned into the forecast, and the models that use factors (ARIMA, Regression, LightGBM) can learn it.",
            "Sapere cosa muove la domanda aiuta a pianificarla: se una promozione alza le vendite del 25%, le "
            "promozioni future possono entrare nella previsione, e i modelli che usano i fattori (ARIMA, "
            "Regressione, LightGBM) possono impararlo.",
        ),
        "deep": (
            "**Correlation is not causation.** Two things moving together doesn't mean one causes the other: ice "
            "cream sales and drownings both rise in summer. A factor can still help forecasting without causing "
            "anything.\n\n"
            "**Straight lines only.** Correlation sees straight-line links; a U-shape (electricity demand high on "
            "both cold and hot days) can have a weak correlation and a strong effect. Always look at the scatter "
            "chart.\n\n"
            "**A first look.** This comparison is simple on purpose; the Regression model measures each factor's "
            "effect more precisely, shown under \"What drives the numbers\" in the Forecast tab.",
            "**Correlazione non è causalità.** Due cose che si muovono insieme non vuol dire che una causi l'altra: "
            "vendite di gelati e annegamenti crescono entrambi d'estate. Un fattore può comunque aiutare a prevedere "
            "senza causare nulla.\n\n"
            "**Solo linee rette.** La correlazione vede i legami in linea retta; una forma a U (domanda di "
            "elettricità alta sia nei giorni freddi sia in quelli caldi) può avere una correlazione debole e un "
            "effetto forte. Guarda sempre il grafico a punti.\n\n"
            "**Una prima occhiata.** Questo confronto è semplice di proposito; il modello di Regressione misura "
            "l'effetto di ogni fattore con più precisione, mostrato in \"Cosa influenza i numeri\" nella scheda "
            "Previsione.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.6, part \"Correlation\"", "Sezione 2.6, parte \"Correlation\""),
             "url": FPP + "02-graphics.html#correlation", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 7.4, part \"Dummy variables\" (events and holidays)",
                                      "Sezione 7.4, parte \"Dummy variables\" (eventi e festività)"),
             "url": FPP + "07-regression.html#dummy-variables", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 7.8 Correlation, causation and forecasting",
                                      "Sezione 7.8 Correlation, causation and forecasting"),
             "url": FPP + "07-regression.html#sec-causality", "status": "green", "checked": "2026-12-23"},
        ],
    },
    "g_an_all": {
        "kind": "in_tool",
        "title": ("All series at a glance", "Tutte le serie a colpo d'occhio"),
        "tldr": (
            "Every series side by side: a summary table, which few series make most of the total, all lines on one "
            "chart, and which series rise and fall together.",
            "Tutte le serie una accanto all'altra: una tabella riassuntiva, quali poche serie fanno la maggior "
            "parte del totale, tutte le linee in un grafico, e quali serie salgono e scendono insieme.",
        ),
        "what": (
            "- **Overview of every series**: size, growth, seasonality strength, demand type, benchmark error, data "
            "quality.\n"
            "- **Share of the total** (Pareto): series sorted by size, with the cumulative share.\n"
            "- **Series map**: trend vs seasonality strength (its own guide).\n"
            "- **Compare all series**: every line on one chart, optionally as % of each series' average.\n"
            "- **Which series move together**: a grid of correlations between series.\n\n"
            "*Example: if 2 shops out of 20 make 60% of sales, their accuracy matters most.*",
            "- **Panoramica di ogni serie**: dimensione, crescita, forza della stagionalità, tipo di domanda, "
            "errore del riferimento, qualità dei dati.\n"
            "- **Quota sul totale** (Pareto): serie ordinate per dimensione, con la quota cumulata.\n"
            "- **Mappa delle serie**: forza di tendenza e stagionalità (con la sua guida).\n"
            "- **Confronta tutte le serie**: tutte le linee in un grafico, eventualmente con \"Mostra come % della "
            "media di ogni serie\".\n"
            "- **Quali serie si muovono insieme**: una griglia di correlazioni tra le serie.\n\n"
            "*Esempio: se 2 negozi su 20 fanno il 60% delle vendite, la loro precisione conta di più.*",
        ),
        "how": (
            "Each series is analysed the same way as the one picked above the tabs (without its factors, for "
            "speed). The Pareto chart sorts series by total and adds up their shares. The similarity grid computes "
            "the correlation between every pair of series over the same dates.",
            "Ogni serie viene analizzata come quella scelta sopra le schede (senza i suoi fattori, per velocità). "
            "Il grafico di Pareto ordina le serie per totale e ne somma le quote. La griglia di somiglianza calcola "
            "la correlazione tra ogni coppia di serie sulle stesse date.",
        ),
        "why": (
            "With many series, attention is the scarce resource: the overview shows where the volume is, which "
            "series are hard, and which behave alike and could be treated the same way.",
            "Con molte serie, l'attenzione è la risorsa scarsa: la panoramica mostra dove sta il volume, quali "
            "serie sono difficili e quali si comportano in modo simile e potrebbero essere trattate allo stesso "
            "modo.",
        ),
        "deep": (
            "**Normalising.** Showing each series as % of its own average puts a big and a small shop on the same "
            "scale, so their shapes can be compared.\n\n"
            "**Correlation between series.** High correlation often means shared drivers (the same promotions, "
            "weather, holidays). Beware of trends: two series that both grow will look correlated even if they "
            "have nothing to do with each other.\n\n"
            "**Many series.** Above 15 series the analysis runs only on request, to keep the app fast.",
            "**Normalizzare.** Mostrare ogni serie in % della sua media mette un negozio grande e uno piccolo sulla "
            "stessa scala, così se ne confrontano le forme.\n\n"
            "**Correlazione tra serie.** Una correlazione alta spesso indica fattori comuni (le stesse promozioni, "
            "il meteo, le festività). Attenzione alle tendenze: due serie che crescono entrambe sembreranno "
            "correlate anche se non hanno nulla a che fare.\n\n"
            "**Molte serie.** Sopra le 15 serie l'analisi parte solo su richiesta, per mantenere l'app veloce.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 2.6, part \"Scatterplot matrices\" (correlations between series)",
                                      "Sezione 2.6, parte \"Scatterplot matrices\" (correlazioni tra serie)"),
             "url": FPP + "02-graphics.html#scatterplot-matrices", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 7.3, part \"Spurious regression\" (trending series look related)",
                                      "Sezione 7.3, parte \"Spurious regression\" (serie con tendenza sembrano collegate)"),
             "url": FPP + "07-regression.html#spurious-regression", "status": "green", "checked": "2026-12-23"},
            {"book": "DFBP", "where": ("Section 11.1 Forecasting metrics and product portfolios (where volume is)",
                                       "Sezione 11.1 metriche e portafogli di prodotti (dove sta il volume)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 3: Anomalies (decision 103)
    # ================================================================================================
    "g_anom_spikes": {
        "kind": "in_tool",
        "title": ("Unusual spikes and drops", "Picchi e cali insoliti"),
        "tldr": (
            "Each point is compared with what it should have been, given the trend, the season and known events. "
            "Points far off are flagged as anomalies: worth a look, they might be a data error, a stock-out or a "
            "one-off event.",
            "Ogni punto viene confrontato con quello che avrebbe dovuto essere, dati tendenza, stagionalità ed "
            "eventi noti. I punti molto distanti vengono segnalati come anomalie: da verificare, potrebbero essere "
            "un errore nei dati, un esaurito o un evento isolato.",
        ),
        "what": (
            "- **Sensitivity**: low flags only big surprises, high flags more.\n"
            "- **Anomalies found** and their share of all points.\n"
            "- **The chart**: real values, expected values (dotted), red dots for anomalies (bigger = more unusual), "
            "grey crosses for out-of-stock periods.\n"
            "- **The table**: date, actual, expected, difference %, spike or drop, and the holiday if any.\n"
            "- **Hourly data**: unusual hours close together are grouped into **events** (a heatwave afternoon, an "
            "outage), one row each, counted in **Events found** and **Unusual hours**.\n\n"
            "*Example: a day at 106 when about 423 was expected (−75%) is flagged as a drop: maybe the shop closed "
            "early, or a delivery failed.*",
            "- **Sensibilità**: bassa segnala solo grandi sorprese, alta segnala di più.\n"
            "- **Anomalie trovate** e la loro quota sul totale.\n"
            "- **Il grafico**: valori reali, valori attesi (tratteggiati), punti rossi per le anomalie (più grandi = "
            "più insolite), croci grigie per i periodi esauriti.\n"
            "- **La tabella**: data, reale, atteso, differenza %, picco o calo, e l'eventuale festività.\n"
            "- **Dati orari**: le ore insolite vicine tra loro sono raggruppate in **eventi** (un pomeriggio di "
            "caldo, un guasto), una riga ciascuno, contati in **Eventi trovati** e **Ore insolite**.\n\n"
            "*Esempio: un giorno a 106 quando ci si aspettava circa 423 (−75%) viene segnalato come calo: forse il "
            "negozio ha chiuso prima, o una consegna è saltata.*",
        ),
        "how": (
            "The app works on a log scale when all values are positive, so percentage effects (a promotion = +25%) "
            "become steady shifts. It removes the effect of known factors (promotions, holidays), then splits the "
            "rest into trend, season and noise. The *expected* value is trend + season + factor effects. Each "
            "point's distance from it is measured in \"typical deviations\", using a method that big outliers "
            "can't distort. A point is flagged beyond 6 (low sensitivity), 4.5 (medium) or 3.5 (high).",
            "L'app lavora in scala logaritmica quando tutti i valori sono positivi, così gli effetti in percentuale "
            "(una promozione = +25%) diventano spostamenti costanti. Toglie l'effetto dei fattori noti (promozioni, "
            "festività), poi divide il resto in tendenza, stagionalità e rumore. Il valore *atteso* è tendenza + "
            "stagionalità + effetti dei fattori. La distanza di ogni punto viene misurata in \"deviazioni "
            "tipiche\", con un metodo che i grandi valori anomali non possono falsare. Un punto viene segnalato "
            "oltre 6 (sensibilità bassa), 4,5 (media) o 3,5 (alta).",
        ),
        "why": (
            "Unusual points can be data errors to fix, missed demand to explain (stock-outs), or events worth "
            "turning into a factor. Left alone, they also pull the models: one huge day teaches a model a "
            "pattern that isn't there.",
            "I punti insoliti possono essere errori da correggere, domanda persa da spiegare (esauriti) o eventi da "
            "trasformare in un fattore. Lasciati lì, tirano anche i modelli: un giorno enorme insegna a un modello "
            "un andamento che non esiste.",
        ),
        "deep": (
            "**Don't just delete outliers.** Replacing an unusual value without asking why it happened is risky: "
            "it may be a real event that will happen again. The Forecast tab lets you choose to have the models "
            "ignore flagged points; it is off by default.\n\n"
            "**Tuned for no false alarms.** The thresholds were set so that clean data gives no anomalies; on the "
            "sample, exactly the two planted surprises are found.\n\n"
            "**Hourly data** uses the weekly rhythm (24 × 7 hours), otherwise every quiet weekend morning would be "
            "flagged as a drop.\n\n"
            "**Select your factors.** If promotions or holidays aren't chosen in the sidebar, their peaks and dips "
            "look surprising and get flagged.",
            "**Non cancellare semplicemente i valori anomali.** Sostituire un valore insolito senza chiedersi "
            "perché è successo è rischioso: potrebbe essere un evento reale che si ripeterà. La scheda Previsione "
            "permette di far ignorare ai modelli i punti segnalati; è spento di default.\n\n"
            "**Tarato per non dare falsi allarmi.** Le soglie sono state scelte in modo che dati puliti non diano "
            "anomalie; sul campione vengono trovate esattamente le due sorprese inserite.\n\n"
            "**I dati orari** usano il ritmo settimanale (24 × 7 ore), altrimenti ogni mattina tranquilla del fine "
            "settimana verrebbe segnalata come calo.\n\n"
            "**Seleziona i fattori.** Se promozioni o festività non sono scelte nella barra laterale, i loro picchi "
            "e cali sembrano sorprendenti e vengono segnalati.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 13.7, part \"Outliers\"", "Sezione 13.7, parte \"Outliers\""),
             "url": FPP + "13-practical.html#outliers", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 3.6 STL decomposition (robust to outliers)",
                                      "Sezione 3.6 STL decomposition (robusta ai valori anomali)"),
             "url": FPP + "03-decomposition.html#sec-stl", "status": "green", "checked": "2026-12-23"},
            {"book": "MMTSF", "where": ("Section 6.2.2 Strategies for outliers, missing values and noise", "Sezione 6.2.2 Strategies for outliers, missing values and noise"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "MMTSF", "where": ("Section 7.2.4 Robust statistical descriptors (median absolute deviation)", "Sezione 7.2.4 descrittori statistici robusti (deviazione assoluta mediana)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "GENERAL", "where": ("The thresholds 6 / 4.5 / 3.5, tuned on the app's sample data",
                                          "Le soglie 6 / 4,5 / 3,5, tarate sui dati d'esempio dell'app"),
             "url": None, "status": "red", "checked": None},
        ],
    },
    "g_anom_lasting": {
        "kind": "in_tool",
        "title": ("Lasting changes", "Cambiamenti duraturi"),
        "tldr": (
            "Not one odd day but a new normal: the series moved to a different level and stayed there, e.g. after a "
            "competitor opened nearby. Seasonal swings, promotions and holidays are taken out first, so they aren't "
            "mistaken for a change.",
            "Non un giorno strano ma una nuova normalità: la serie si è spostata su un altro livello e ci è "
            "rimasta, per esempio dopo l'apertura di un concorrente vicino. Stagionalità, promozioni e festività "
            "vengono tolte prima, così non vengono scambiate per un cambiamento.",
        ),
        "what": (
            "A line per change: when it happened, how big it was (%, with the season taken out), and the typical "
            "level before and after. The anomaly chart marks each change with a dashed red line. A change counts "
            "only if it is 10% or more and stands out clearly from the normal ups and downs.\n\n"
            "*Example: the sample's Torino shop drops about 24% around 6 May 2024 and never comes back: a planted "
            "competitor.*",
            "Una riga per cambiamento: quando è successo, quanto è grande (%, senza la stagionalità), e il livello "
            "tipico prima e dopo. Il grafico delle anomalie segna ogni cambiamento con una linea rossa tratteggiata. "
            "Un cambiamento conta solo se è del 10% o più e spicca chiaramente rispetto ai normali alti e bassi.\n\n"
            "*Esempio: il negozio di Torino del campione cala di circa il 24% intorno al 6 maggio 2024 e non torna "
            "più su: un concorrente inserito apposta.*",
        ),
        "how": (
            "First the app describes what the series would do with no change at all: its trend, its weekly rhythm, a "
            "smooth yearly wave, and the effect of promotions and holidays. Then it tries every date and asks: if "
            "the level had jumped here and stayed, how much more would that explain? The best date is kept if the "
            "jump is 10% or more and stands out clearly from the normal ups and downs; the search then repeats, up "
            "to three changes, each at least a window apart (9 weeks on daily data).",
            "Prima l'app descrive cosa farebbe la serie senza alcun cambiamento: la tendenza, il ritmo settimanale, "
            "un'onda annuale morbida e l'effetto di promozioni e festività. Poi prova ogni data e si chiede: se il "
            "livello fosse saltato qui e fosse rimasto lì, quanto in più spiegherebbe? La data migliore viene tenuta "
            "se il salto è del 10% o più e spicca chiaramente rispetto ai normali alti e bassi; poi la ricerca "
            "riparte, fino a tre cambiamenti, ciascuno ad almeno una finestra di distanza (9 settimane sui dati "
            "giornalieri).",
        ),
        "why": (
            "A lasting change makes old history misleading: a model that averages over the old, higher level will "
            "over-forecast. Knowing when it happened tells you how much history still reflects today, and prompts "
            "the question \"what changed?\".",
            "Un cambiamento duraturo rende ingannevole la storia vecchia: un modello che fa la media anche sul "
            "vecchio livello più alto prevederà troppo. Sapere quando è successo dice quanta storia riflette ancora "
            "l'oggi, e porta alla domanda \"cosa è cambiato?\".",
        ),
        "deep": (
            "**Why not just compare with last year.** Comparing each date's jump with the same date a year earlier "
            "sounds natural, but a hot summer followed by a mild one then looks like a change, and a real change "
            "echoes as a fake opposite one a year later. Fitting the season and the change together avoids both: "
            "on 11 real energy series the app went from 25 false changes to none (decision 111).\n\n"
            "**Shifts in models.** In a regression, a lasting change can be modelled with a before/after (0/1) "
            "column, an *intervention variable*. The app tried feeding detected changes to its models: it didn't "
            "improve the tested accuracy, so it isn't done.\n\n"
            "**Limits.** A change in the first or last few weeks can't be confirmed yet (it needs a window after "
            "it). With only two years of data, a change and an unusual year can look alike, so the bar is strict. "
            "**Not on hourly data**: weather spells of a few days look like changes in level there.",
            "**Perché non confrontare semplicemente con l'anno prima.** Confrontare il salto di ogni data con la "
            "stessa data dell'anno prima sembra naturale, ma un'estate calda seguita da una mite sembra allora un "
            "cambiamento, e un cambiamento vero torna come un falso cambiamento opposto un anno dopo. Stimare "
            "insieme stagionalità e cambiamento evita entrambi: su 11 serie reali di energia l'app è passata da 25 "
            "falsi cambiamenti a nessuno (decisione 111).\n\n"
            "**Cambiamenti nei modelli.** In una regressione, un cambiamento duraturo si può rappresentare con una "
            "colonna prima/dopo (0/1), una *variabile di intervento*. L'app ha provato a dare ai modelli i "
            "cambiamenti trovati: la precisione nelle prove non è migliorata, quindi non lo fa.\n\n"
            "**Limiti.** Un cambiamento nelle prime o ultime settimane non può ancora essere confermato (serve una "
            "finestra dopo). Con soli due anni di dati, un cambiamento e un anno insolito si somigliano, quindi la "
            "soglia è severa. **Non sui dati orari**: lì periodi di meteo particolare di qualche giorno sembrano "
            "cambi di livello.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 7.4, part \"Intervention variables\" (level shifts)",
                                      "Sezione 7.4, parte \"Intervention variables\" (cambi di livello)"),
             "url": FPP + "07-regression.html#intervention-variables", "status": "green", "checked": "2026-12-23"},
            {"book": "MMTSF", "where": ("Section 6.4.2 Detecting concept drift via residuals (offline changepoint search)", "Sezione 6.4.2 Detecting concept drift via residuals (ricerca offline dei punti di cambiamento)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 4: Forecast tab (decision 104)
    # ================================================================================================
    "g_fc_settings": {
        "kind": "in_tool",
        "title": ("Forecast settings", "Impostazioni della previsione"),
        "tldr": (
            "Choose how far ahead to forecast and how wide the uncertainty band should be. Every model that suits "
            "your data is tested automatically; you can untick models or tell them to ignore one-off anomalies.",
            "Scegli quanto avanti prevedere e quanto larga deve essere la fascia di incertezza. Ogni modello adatto "
            "ai tuoi dati viene provato automaticamente; puoi togliere modelli o dire loro di ignorare anomalie "
            "isolate.",
        ),
        "what": (
            "- **Notes at the top**: what the Data analysis found that matters here (data problems, the season "
            "used, future rows of your factors, a lasting change).\n"
            "- **How far ahead?**: the number of future steps.\n"
            "- **Uncertainty range**: 80, 90 or 95%: how often the band should contain the real value.\n"
            "- **Advanced: choose the models**: which models compete (the moving average always runs, as the "
            "benchmark), and **Ignore flagged anomalies when forecasting**.\n\n"
            "*Example: if a new order takes 3 weeks to arrive and you order weekly, forecast about 4 weeks ahead, "
            "not 6 months.*",
            "- **Note in alto**: ciò che l'Analisi dei dati ha trovato e che conta qui (problemi nei dati, la "
            "stagionalità usata, righe future dei tuoi fattori, un cambiamento duraturo).\n"
            "- **Quanto avanti?**: il numero di periodi futuri.\n"
            "- **Intervallo di incertezza**: 80, 90 o 95%: quanto spesso la fascia dovrebbe contenere il valore "
            "reale.\n"
            "- **Avanzate: scegli i modelli**: quali modelli competono (la media mobile gira sempre, come "
            "riferimento), e **Ignora le anomalie segnalate nella previsione**.\n\n"
            "*Esempio: se un nuovo ordine impiega 3 settimane ad arrivare e ordini ogni settimana, prevedi circa 4 "
            "settimane avanti, non 6 mesi.*",
        ),
        "how": (
            "The horizon is capped by your data: with factors, by how many future rows they have. Models that don't "
            "suit the data are skipped and the reason is shown (e.g. Croston only for series with many zeros). "
            "With \"ignore anomalies\" on, the flagged periods are replaced by their expected value before the "
            "models learn.",
            "L'orizzonte è limitato dai tuoi dati: con i fattori, da quante righe future hanno. I modelli che non "
            "si adattano ai dati vengono saltati e il motivo viene mostrato (es. Croston solo per serie con molti "
            "zeri). Con \"ignora le anomalie\" attivo, i periodi segnalati vengono sostituiti dal valore atteso "
            "prima che i modelli imparino.",
        ),
        "why": (
            "A forecast is for a decision: the horizon should match the time you need to act, because further ahead "
            "is usually less accurate. The band level sets how cautious the plan is: 95% is wider and safer, 80% "
            "narrower and riskier.",
            "Una previsione serve a una decisione: l'orizzonte deve corrispondere al tempo che ti serve per agire, "
            "perché più avanti è di solito meno preciso. Il livello della fascia decide quanto è prudente il piano: 95% "
            "è più larga e sicura, 80% più stretta e rischiosa.",
        ),
        "deep": (
            "**The horizon in practice.** A common rule is lead time (how long new stock takes to arrive) plus the "
            "review period (time until the next order).\n\n"
            "**Ignoring anomalies** helps only for true one-offs (a data error, a one-day closure). If the surprise "
            "can happen again (a big event every year), keep it, or better, add it as a factor.\n\n"
            "**Hourly data.** ARIMA is off by default (slow), and the classic models learn from the last 8 weeks "
            "only.\n\n"
            "**Messages you may see.** \"Not enough history\" means there is too little data to hide test blocks; "
            "\"model failed\" means one model couldn't run on this series (the others still compete); \"not much "
            "history\" is a warning to treat the forecast with caution.",
            "**L'orizzonte nella pratica.** Una regola comune è il tempo di consegna (quanto impiega ad arrivare la "
            "nuova merce) più il periodo di revisione (il tempo fino al prossimo ordine).\n\n"
            "**Ignorare le anomalie** aiuta solo per veri eventi isolati (un errore nei dati, una chiusura di un "
            "giorno). Se la sorpresa può ripetersi (un grande evento ogni anno), tienila, o meglio aggiungila come "
            "fattore.\n\n"
            "**Dati orari.** ARIMA è spento di default (lento), e i modelli classici imparano solo dalle ultime 8 "
            "settimane.\n\n"
            "**Messaggi che puoi vedere.** \"Storico insufficiente\" vuol dire che i dati sono troppo pochi per "
            "nascondere blocchi di prova; \"non riuscito\" vuol dire che un modello non ha potuto girare su questa "
            "serie (gli altri restano in gara); \"poco storico\" è un avviso a usare la previsione con cautela.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.5 Distributional forecasts and prediction intervals",
                                      "Sezione 5.5 Distributional forecasts and prediction intervals"),
             "url": FPP + "05-toolbox.html#sec-prediction-intervals", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 13.7, part \"Outliers\"", "Sezione 13.7, parte \"Outliers\""),
             "url": FPP + "13-practical.html#outliers", "status": "green", "checked": "2026-12-24"},
            {"book": "DFBP", "where": ("Section 6.1 Lead times and review periods (risk horizon = lead time + review period)", "Sezione 6.1 tempi di consegna e periodi di revisione (orizzonte di rischio = consegna + revisione)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_fc_step1": {
        "kind": "in_tool",
        "title": ("Step 1 · Testing the models on the past", "Passo 1 · Mettere alla prova i modelli sul passato"),
        "tldr": (
            "Before trusting any model, the app hides recent data, asks each model to forecast it, and compares "
            "with what really happened. The model with the smallest, most balanced error wins.",
            "Prima di fidarsi di un modello, l'app nasconde dati recenti, chiede a ogni modello di prevederli e "
            "confronta con quello che è successo davvero. Vince il modello con l'errore più piccolo ed equilibrato.",
        ),
        "what": (
            "- **The verdict**: the best model and how much smaller its error is than the simple moving average.\n"
            "- **The table**: for each model, **Error %** (total miss ÷ total actual), **Bias %** (leaning too high + "
            "or too low −; amber beyond ±5%) and **In band** (how often reality fell inside its band).\n"
            "- **The test chart**: real values and each model's test forecasts, with the three blocks marked.\n"
            "- **Error by steps ahead**: how the error grows the further ahead the model looks.\n"
            "- **Is the band honest?**: the share of real values inside the band, against the target level.\n\n"
            "*Example: Error 6%, Bias +2% means the model was off by about 6% of volume and ran slightly high.*",
            "- **Il verdetto**: il modello migliore e di quanto il suo errore è più piccolo di quello della media "
            "mobile semplice.\n"
            "- **La tabella**: per ogni modello, **Errore %** (errore totale ÷ totale reale), **Distorsione %** "
            "(tendenza troppo in alto + o troppo in basso −; in arancione oltre ±5%) e **Nella fascia** (quanto spesso "
            "la realtà è caduta dentro la sua fascia).\n"
            "- **Il grafico delle prove**: valori reali e previsioni di prova di ogni modello, con i tre blocchi "
            "segnati.\n"
            "- **Errore per periodi in avanti**: come cresce l'errore più il modello guarda avanti.\n"
            "- **La fascia è affidabile?**: la quota di valori reali dentro la fascia, rispetto al livello obiettivo.\n\n"
            "*Esempio: Errore 6%, Distorsione +2% vuol dire che il modello ha sbagliato di circa il 6% del volume e "
            "tendeva un po' in alto.*",
        ),
        "how": (
            "Three times, a block of recent points (as long as the horizon, if the data allows) is hidden; each "
            "model learns only from the data before it and forecasts the block. All three blocks are scored "
            "together. The best model has the lowest MAE + |average bias|. The band is built from each model's own "
            "test errors, and its honesty is checked fairly: each block is judged with a band made from the other "
            "blocks only.",
            "Tre volte, un blocco di punti recenti (lungo quanto l'orizzonte, se i dati lo permettono) viene "
            "nascosto; ogni modello impara solo dai dati precedenti e prevede il blocco. I tre blocchi vengono "
            "valutati insieme. Il modello migliore ha il valore più basso di MAE + |distorsione media|. La fascia "
            "nasce dagli errori di prova di ogni modello, e la sua onestà viene controllata in modo equo: ogni "
            "blocco è giudicato con una fascia fatta solo dagli altri blocchi.",
        ),
        "why": (
            "A model that fits the past well can still forecast badly. Testing on hidden data, the way the model "
            "will really be used, is the fairest way to compare models and to know how much to trust the winner.",
            "Un modello che si adatta bene al passato può comunque prevedere male. Mettere alla prova su dati "
            "nascosti, nel modo in cui il modello verrà davvero usato, è il modo più equo per confrontare i "
            "modelli e sapere quanto fidarsi del vincitore.",
        ),
        "deep": (
            "**Rolling tests.** This is time series cross-validation with a few long blocks instead of many "
            "one-step tests: closer to how a planner uses a forecast (weeks ahead, not tomorrow only).\n\n"
            "**Why error % and not MAPE.** Error % divides the total miss by the total volume, so small or zero "
            "days don't blow it up; MAPE is in the expert table.\n\n"
            "**Error + bias.** Picking by MAE alone can favour a model that is always a little low; adding the "
            "bias rewards balance, which matters for stock.\n\n"
            "**Bands from real errors.** Instead of assuming a bell curve, the band uses the errors the model really "
            "made (a *conformal* approach), so it widens where the model is less reliable.",
            "**Prove a rotazione.** È la validazione incrociata per serie storiche con pochi blocchi lunghi invece "
            "di molte prove di un passo: più vicina a come un pianificatore usa una previsione (settimane avanti, non "
            "solo domani).\n\n"
            "**Perché l'errore % e non il MAPE.** L'errore % divide l'errore totale per il volume totale, così i "
            "giorni piccoli o a zero non lo fanno esplodere; il MAPE è nella tabella per esperti.\n\n"
            "**Errore + distorsione.** Scegliere solo con il MAE può favorire un modello sempre un po' basso; "
            "aggiungere la distorsione premia l'equilibrio, che conta per le scorte.\n\n"
            "**Fasce dagli errori reali.** Invece di supporre una curva a campana, la fascia usa gli errori che il "
            "modello ha fatto davvero (un approccio *conformal*), così si allarga dove il modello è meno affidabile.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.10 Time series cross-validation", "Sezione 5.10 Time series cross-validation"),
             "url": FPP + "05-toolbox.html#sec-tscv", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 5.8 Evaluating point forecast accuracy", "Sezione 5.8 Evaluating point forecast accuracy"),
             "url": FPP + "05-toolbox.html#sec-accuracy", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 5.5, part \"Conformal prediction\" (bands from past errors)",
                                      "Sezione 5.5, parte \"Conformal prediction\" (fasce dagli errori passati)"),
             "url": FPP + "05-toolbox.html#conformal-prediction-for-distribution-free-prediction-intervals",
             "status": "green", "checked": "2026-12-23"},
            {"book": "DFBP", "where": ("Sections 8.2-8.3 Error, bias, MAE; 9.3 The best forecasting KPI; 10.1 Benchmarking", "Sezioni 8.2-8.3 errore, distorsione, MAE; 9.3 The best forecasting KPI; 10.1 Benchmarking"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "MMTSF", "where": ("Section 6.5 Rolling-origin cross-validation (walk-forward validation)", "Sezione 6.5 Rolling-origin cross-validation (walk-forward validation)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_fc_step2": {
        "kind": "in_tool",
        "title": ("Step 2 · The forecast", "Passo 2 · La previsione"),
        "tldr": (
            "The winning model, trained on all your data, forecasts the future with a shaded band showing the "
            "likely range. Key numbers, the table and the Excel report sit underneath.",
            "Il modello vincente, allenato su tutti i tuoi dati, prevede il futuro con una fascia colorata che "
            "mostra l'intervallo probabile. Numeri chiave, tabella e report Excel sono sotto.",
        ),
        "what": (
            "- **What drives the numbers** (above, with factors): the estimated effect of each factor per step, "
            "e.g. +150 = a promotion day adds about 150.\n"
            "- **Model to show**: the best is pre-selected; you can display any other.\n"
            "- **The chart**: history, the forecast and its band, plus your own forecast if you gave one.\n"
            "- **Next step, Last step, Total, Average** over the horizon.\n"
            "- **See the forecast numbers**: the table, with the band's lower and upper limits.\n"
            "- **Download Excel report**: summary, analysis, forecast with chart, model comparison, anomalies.\n"
            "- **Download forecast CSV**: the forecast as a plain table for other software (see below).\n\n"
            "*Example: a 95% band from 600 to 900 means that, if the future behaves like the tests, the real "
            "value should land in that range 19 times out of 20.*",
            "- **Cosa influenza i numeri** (sopra, con i fattori): l'effetto stimato di ogni fattore per periodo, "
            "es. +150 = un giorno di promozione aggiunge circa 150.\n"
            "- **Modello da mostrare**: il migliore è già scelto; puoi mostrarne un altro.\n"
            "- **Il grafico**: storia, previsione e sua fascia, più la tua previsione se l'hai data.\n"
            "- **Prossimo periodo, Ultimo periodo, Totale, Media** sull'orizzonte.\n"
            "- **Vedi i numeri della previsione**: la tabella, con i limiti inferiore e superiore della fascia.\n"
            "- **Scarica il report Excel**: riepilogo, analisi, previsione con grafico, confronto modelli, anomalie.\n"
            "- **Scarica il CSV della previsione**: la previsione come tabella semplice per altri programmi (vedi "
            "sotto).\n\n"
            "*Esempio: una fascia al 95% da 600 a 900 vuol dire che, se il futuro si comporta come nelle prove, il "
            "valore reale dovrebbe cadere in quell'intervallo 19 volte su 20.*",
        ),
        "how": (
            "The chosen model is retrained on the whole history and forecasts the horizon. The band's width at each "
            "step comes from that model's test errors at the chosen level, widening the further ahead you go. For "
            "sales and other values that can't be negative, forecasts and lower limits are cut at zero.",
            "Il modello scelto viene riallenato su tutta la storia e prevede l'orizzonte. La larghezza della fascia "
            "a ogni periodo viene dagli errori di prova di quel modello al livello scelto, e si allarga andando "
            "avanti. Per vendite e altri valori che non possono essere negativi, previsioni e limiti inferiori "
            "sono tagliati a zero.",
        ),
        "why": (
            "A single number hides the risk; the band shows it. Planners can size safety stock from the band, and "
            "the Excel report carries the same numbers to people who don't use the app.",
            "Un solo numero nasconde il rischio; la fascia lo mostra. I pianificatori possono dimensionare la scorta "
            "di sicurezza dalla fascia, e il report Excel porta gli stessi numeri a chi non usa l'app.",
        ),
        "deep": (
            "**The band assumes the future behaves like the tests.** A new competitor, a price change or a crisis "
            "can push reality outside it: the band measures known uncertainty, not surprises.\n\n"
            "**Combinations.** When \"Combination of top 3\" wins, the forecast is the average of the three best "
            "models: averaging different methods usually beats picking one.\n\n"
            "**Staying positive.** The book keeps forecasts positive with a log transformation; the app simply cuts "
            "at zero, which is enough when the band already comes from real errors.\n\n"
            "**The forecast CSV** has the same 12 columns in this tab and in All series, in English whatever the "
            "screen language, so a planning tool can read it: series, date, forecast, lower, upper, item, site, "
            "granularity, unit, interval_level, model (a fixed code such as lgbm), forecast_version (when the file "
            "was made, plus an id that stays the same for the same data and settings).",
            "**La fascia presume che il futuro si comporti come nelle prove.** Un nuovo concorrente, un cambio di "
            "prezzo o una crisi possono spingere la realtà fuori: la fascia misura l'incertezza nota, non le "
            "sorprese.\n\n"
            "**Combinazioni.** Quando vince \"Combinazione dei migliori 3\", la previsione è la media dei tre "
            "modelli migliori: fare la media di metodi diversi di solito batte sceglierne uno.\n\n"
            "**Restare positivi.** Il libro mantiene le previsioni positive con una trasformazione logaritmica; "
            "l'app taglia semplicemente a zero, il che basta quando la fascia viene già dagli errori reali.\n\n"
            "**Il CSV della previsione** ha le stesse 12 colonne in questa scheda e in Tutte le serie, in inglese "
            "qualunque sia la lingua dello schermo, così uno strumento di pianificazione può leggerlo: series, date, "
            "forecast, lower, upper, item, site, granularity, unit, interval_level, model (un codice fisso come "
            "lgbm), forecast_version (quando è stato creato il file, più un codice che resta uguale per gli stessi "
            "dati e impostazioni).",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.5 Distributional forecasts and prediction intervals",
                                      "Sezione 5.5 Distributional forecasts and prediction intervals"),
             "url": FPP + "05-toolbox.html#sec-prediction-intervals", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 13.4 Forecast combinations", "Sezione 13.4 Forecast combinations"),
             "url": FPP + "13-practical.html#sec-combinations", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 13.3, part \"Positive forecasts\"", "Sezione 13.3, parte \"Positive forecasts\""),
             "url": FPP + "13-practical.html#positive-forecasts", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 7.4 Some useful predictors (factor effects)",
                                      "Sezione 7.4 Some useful predictors (effetti dei fattori)"),
             "url": FPP + "07-regression.html#sec-useful-predictors", "status": "green", "checked": "2026-12-23"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 5: All series tab (decision 105)
    # ================================================================================================
    "g_all_run": {
        "kind": "in_tool",
        "title": ("Forecasting all series at once", "Prevedere tutte le serie insieme"),
        "tldr": (
            "One button forecasts every series, each with its own best model. One extra option trains a single "
            "machine-learning model on all series together, kept only where it beats the series' own model.",
            "Un pulsante prevede tutte le serie, ognuna con il suo modello migliore. Un'opzione in più allena un "
            "unico modello di machine learning su tutte le serie insieme, tenuto solo dove batte il modello della "
            "serie.",
        ),
        "what": (
            "- **How far ahead?**: one horizon for all series.\n"
            "- **Models to compare**: as in the Forecast tab; ARIMA is off by default because it's the slowest.\n"
            "- **Also try one LightGBM model for all series**: a shared model that learns from every series.\n"
            "- **Add a Total row**: all series added up (see its own guide).\n"
            "- **▶️ Forecast all series**: runs everything, with a progress bar.\n"
            "- **The table**: per series, the best model, error, bias, **Better than benchmark**, the next "
            "period's forecast, the expected change and the **Class** (ABC-XYZ).\n\n"
            "*Example: with 50 products, one click gives 50 tested forecasts and shows which product the shared "
            "model improved.*",
            "- **Quanto avanti?**: un unico orizzonte per tutte le serie.\n"
            "- **Modelli da confrontare**: come nella scheda Previsione; ARIMA è spento di default perché è il più "
            "lento.\n"
            "- **Prova anche un modello LightGBM per tutte le serie**: un modello comune che impara da ogni "
            "serie.\n"
            "- **Aggiungi una riga Totale**: tutte le serie sommate (vedi la sua guida).\n"
            "- **▶️ Prevedi tutte le serie**: fa girare tutto, con una barra di avanzamento.\n"
            "- **La tabella**: per serie, il modello migliore, errore, distorsione, **Meglio del riferimento**, la "
            "previsione del prossimo periodo, la variazione attesa e la **Classe** (ABC-XYZ).\n\n"
            "*Esempio: con 50 prodotti, un clic dà 50 previsioni messe alla prova e mostra per quale prodotto il "
            "modello comune ha fatto meglio.*",
        ),
        "how": (
            "Each series goes through the same tests as in the Forecast tab: three hidden blocks, then the best "
            "model by error + bias. The shared LightGBM learns shapes rather than sizes (each series divided by its "
            "own recent level), so a big and a small shop can teach each other; it is scored on each series' own "
            "test blocks and replaces that series' model only if it does better there.",
            "Ogni serie passa per le stesse prove della scheda Previsione: tre blocchi nascosti, poi il modello "
            "migliore per errore + distorsione. Il LightGBM comune impara forme invece che dimensioni (ogni serie "
            "divisa per il suo livello recente), così un negozio grande e uno piccolo possono insegnarsi a vicenda; "
            "viene valutato sui blocchi di prova di ciascuna serie e sostituisce il modello di quella serie solo se "
            "lì fa meglio.",
        ),
        "why": (
            "Planning many products one by one doesn't scale. A single run gives every series a tested forecast; "
            "the shared model helps series with little history learn from similar ones.",
            "Pianificare molti prodotti uno per uno non è sostenibile. Un'unica esecuzione dà a ogni serie una "
            "previsione messa alla prova; il modello comune aiuta le serie con poca storia a imparare da quelle "
            "simili.",
        ),
        "deep": (
            "**Local vs global models.** A *local* model learns one series; a *global* model learns many at once. "
            "Global machine-learning models often win when series share patterns (the same weekly rhythm, the same "
            "promotions).\n\n"
            "**Expected change** compares the next period's forecast with the same period last year when there is "
            "enough history (fairer for seasonal data), otherwise with the most recent period.\n\n"
            "**Speed.** Every series runs every chosen model, three times each; with many series this takes a while.",
            "**Modelli locali e globali.** Un modello *locale* impara una serie; uno *globale* ne impara molte "
            "insieme. I modelli globali di machine learning spesso vincono quando le serie condividono andamenti "
            "(lo stesso ritmo settimanale, le stesse promozioni).\n\n"
            "**La variazione attesa** confronta la previsione del prossimo periodo con lo stesso periodo dell'anno "
            "scorso quando c'è abbastanza storia (più equo per dati stagionali), altrimenti con il periodo più "
            "recente.\n\n"
            "**Velocità.** Ogni serie fa girare ogni modello scelto, tre volte ciascuno; con molte serie richiede un po' "
            "di tempo.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.10 Time series cross-validation", "Sezione 5.10 Time series cross-validation"),
             "url": FPP + "05-toolbox.html#sec-tscv", "status": "green", "checked": "2026-12-23"},
            {"book": "MMTSF", "where": ("Section 8.9 Global machine learning models", "Sezione 8.9 Global machine learning models"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "DFBP", "where": ("Section 15.1.1 How does the machine learn? (local vs global models)", "Sezione 15.1.1 How does the machine learn? (modelli locali e globali)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_all_portfolio": {
        "kind": "in_tool",
        "title": ("Portfolio KPIs and the ABC-XYZ grid", "KPI di portafoglio e griglia ABC-XYZ"),
        "tldr": (
            "One accuracy figure for the whole portfolio, where big series count more, and a grid that sorts every "
            "series by importance (A, B, C) and by how hard it is to forecast (X, Y, Z), so you know where to spend "
            "your time.",
            "Un unico dato di precisione per tutto il portafoglio, dove le serie grandi contano di più, e una "
            "griglia che ordina ogni serie per importanza (A, B, C) e per difficoltà di previsione (X, Y, Z), così "
            "sai dove investire il tuo tempo.",
        ),
        "what": (
            "- **Your portfolio at a glance**: the **Portfolio error**, all series' test errors added up, divided by total actual sales; weighted by "
            "value (units × price) when you chose a price column, otherwise by volume.\n"
            "- **Better than benchmark** and **Forecast value** for the portfolio.\n"
            "- **Where to focus: ABC-XYZ grid**: A = the series making up the first 60% of the forecast, B = up to 80%, C = the "
            "rest; X = easy (a simple average misses by under 15%), Y = moderate, Z = hard (over 30%).\n"
            "- **Expected change**: next period vs the same period last year, per series.\n"
            "- **Forecasts**: every series on one chart, and the forecast CSV (same columns as the Forecast tab, 95% band, "
            "with the Total as the last rows).\n\n"
            "*Example: AZ series (important and hard) deserve a planner's attention; CX series (small and easy) can "
            "be left to the app.*",
            "- **Il tuo portafoglio in sintesi**: l'**Errore di portafoglio**, gli errori di prova di tutte le serie sommati, divisi per le vendite reali "
            "totali; pesati per valore (pezzi × prezzo) se hai scelto una colonna prezzo, altrimenti per volume.\n"
            "- **Meglio del riferimento** e **Valore previsto** per il portafoglio.\n"
            "- **Dove concentrarsi: griglia ABC-XYZ**: A = le serie che fanno il primo 60% della previsione, B = fino all'80%, C = il "
            "resto; X = facile (una semplice media sbaglia meno del 15%), Y = moderata, Z = difficile (oltre il 30%).\n"
            "- **Variazione attesa**: prossimo periodo rispetto allo stesso periodo dell'anno scorso, per serie.\n"
            "- **Previsioni**: tutte le serie in un grafico, e il CSV della previsione (stesse colonne della scheda "
            "Previsione, fascia al 95%, con il Totale nelle ultime righe).\n\n"
            "*Esempio: le serie AZ (importanti e difficili) meritano l'attenzione di un pianificatore; le CX "
            "(piccole e facili) si possono lasciare all'app.*",
        ),
        "how": (
            "The portfolio error pools every series' test blocks: big series weigh more because their errors are "
            "bigger in units (or in value). Importance (ABC) is taken from the *forecast* value, looking ahead, not "
            "from past sales. Difficulty (XYZ) is taken from how wrong the simple benchmark was in the tests, not "
            "from how much the series varies: a strongly seasonal series varies a lot but can be easy to forecast.",
            "L'errore di portafoglio mette insieme i blocchi di prova di tutte le serie: le serie grandi pesano di "
            "più perché i loro errori sono più grandi in unità (o in valore). L'importanza (ABC) viene dal valore "
            "della *previsione*, guardando avanti, non dalle vendite passate. La difficoltà (XYZ) viene da quanto ha "
            "sbagliato il riferimento semplice nelle prove, non da quanto varia la serie: una serie molto "
            "stagionale varia molto ma può essere facile da prevedere.",
        ),
        "why": (
            "Averaging the errors of a top product and a tiny one would treat them as equally important. Weighting "
            "by volume or value, and sorting series into the grid, points the effort where mistakes cost the most.",
            "Fare la media degli errori di un prodotto di punta e di uno minuscolo li tratterebbe come ugualmente "
            "importanti. Pesare per volume o valore, e ordinare le serie nella griglia, indirizza lo sforzo dove gli "
            "errori costano di più.",
        ),
        "deep": (
            "**Value beats volume** when prices differ a lot: a 10% miss on an expensive item costs more than the "
            "same miss on a cheap one.\n\n"
            "**XYZ from forecastability, not variability.** Many tools use the coefficient of variation for XYZ; that "
            "tends to call strongly seasonal series \"hard\". Using the benchmark error measures how hard the series really is "
            "to forecast.\n\n"
            "**Cut-offs** (60/80% and 15/30%) are common starting points, not laws; they are the same as in the "
            "Data analysis.",
            "**Il valore batte il volume** quando i prezzi sono molto diversi: un errore del 10% su un articolo "
            "costoso costa più dello stesso errore su uno economico.\n\n"
            "**XYZ dalla prevedibilità, non dalla variabilità.** Molti strumenti usano il coefficiente di "
            "variazione per l'XYZ; così le serie molto stagionali tendono a risultare \"difficili\". Usare l'errore del riferimento "
            "misura quanto la serie è davvero difficile da prevedere.\n\n"
            "**Le soglie** (60/80% e 15/30%) sono punti di partenza comuni, non leggi; sono le stesse dell'Analisi "
            "dei dati.",
        ),
        "sources": [
            {"book": "DFBP", "where": ("Sections 11.1 Metrics and product portfolios, 11.2 Value-weighted KPIs", "Sezioni 11.1 metriche e portafogli di prodotti, 11.2 Value-weighted KPIs"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "DFBP", "where": ("Sections 13.1 ABC XYZ segmentations (60/20/20 cut-offs), 13.2 Using ABC XYZ (importance from future value, forecastability from forecast errors)", "Sezioni 13.1 ABC XYZ segmentations (soglie 60/20/20), 13.2 Using ABC XYZ (importanza dal valore futuro, prevedibilità dagli errori)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "FPP", "where": ("Section 5.8, part \"Scale-dependent errors\" (pooling errors across series)",
                                      "Sezione 5.8, parte \"Scale-dependent errors\" (sommare errori tra serie)"),
             "url": FPP + "05-toolbox.html#scale-dependent-errors", "status": "green", "checked": "2026-12-23"},
        ],
    },
    # ================================================================================================
    # Phase 4, batch 6: the other models, and methods the app doesn't use (decision 106)
    # ================================================================================================
    "g_models": {
        "kind": "in_tool",
        "title": ("The other models in the line-up", "Gli altri modelli in gara"),
        "tldr": (
            "Besides ETS and ARIMA, the app tests nine more models, from very simple (repeat last week) to machine "
            "learning. Each has data it suits best; all are judged on the same hidden tests, so you don't need to "
            "pick one yourself.",
            "Oltre a ETS e ARIMA, l'app mette alla prova altri nove modelli, dai più semplici (ripetere la "
            "settimana scorsa) al machine learning. Ognuno ha i dati per cui è più adatto; tutti sono giudicati "
            "sulle stesse prove nascoste, quindi non devi sceglierne uno tu.",
        ),
        "what": (
            "- **Moving average (benchmark)**: the average of recent values, or of the same weekday/month in the "
            "last few seasons. The bar every model must clear.\n"
            "- **Seasonal Naive**: the next season is a copy of the last one.\n"
            "- **Theta**: the long-term trend line blended with a smoothed recent level; simple and often strong.\n"
            "- **Complex Exp. Smoothing (CES)**: a smoothing method that doesn't have to decide up front whether "
            "there is a trend.\n"
            "- **MSTL (several seasons)**: splits several rhythms (weekly + yearly) and a trend, forecasts each, "
            "adds them back.\n"
            "- **Croston (many zeros)**: for patchy demand, forecasts the average rate (how big an order is and how "
            "often one comes).\n"
            "- **Regression**: trend + season + your factors; says how much each factor adds.\n"
            "- **LightGBM (machine learning)**: decision trees that learn from recent values, the calendar and "
            "your factors.\n"
            "- **Combination of top 3**: the average of the three best models.\n\n"
            "*Example: a shop with a steady weekly rhythm often goes to Seasonal Naive or ETS; one with strong "
            "promotions often to Regression or LightGBM.*",
            "- **Media mobile (riferimento)**: la media dei valori recenti, o dello stesso giorno/mese nelle "
            "ultime stagioni. La soglia che ogni modello deve superare.\n"
            "- **Naive stagionale**: la prossima stagione è una copia dell'ultima.\n"
            "- **Theta**: la linea di tendenza di lungo periodo unita a un livello recente lisciato; semplice e "
            "spesso forte.\n"
            "- **Livellamento esp. complesso (CES)**: un metodo di livellamento che non deve decidere prima se c'è "
            "una tendenza.\n"
            "- **MSTL (più stagionalità)**: separa più ritmi (settimanale + annuale) e una tendenza, prevede "
            "ciascuno e li risomma.\n"
            "- **Croston (molti zeri)**: per domanda a singhiozzo, prevede il ritmo medio (quanto è grande un "
            "ordine e quanto spesso arriva).\n"
            "- **Regressione**: tendenza + stagionalità + i tuoi fattori; dice quanto aggiunge ogni fattore.\n"
            "- **LightGBM (machine learning)**: alberi decisionali che imparano dai valori recenti, dal calendario "
            "e dai tuoi fattori.\n"
            "- **Combinazione dei migliori 3**: la media dei tre modelli migliori.\n\n"
            "*Esempio: un negozio con un ritmo settimanale stabile spesso va a Naive stagionale o ETS; uno con "
            "promozioni forti spesso a Regressione o LightGBM.*",
        ),
        "how": (
            "Every model gets the same three hidden test blocks and the same score (error + bias). Models that don't "
            "suit the data are skipped with a reason shown: Croston only runs on series with many zero periods, "
            "MSTL needs two seasons with enough history, Seasonal Naive needs a repeating season. LightGBM is "
            "trained to minimise absolute error, like the app's main score.",
            "Ogni modello riceve gli stessi tre blocchi di prova nascosti e lo stesso punteggio (errore + "
            "distorsione). I modelli che non si adattano ai dati vengono saltati con il motivo mostrato: Croston "
            "gira solo su serie con molti periodi a zero, MSTL richiede due stagionalità con abbastanza storia, "
            "Naive stagionale richiede una stagionalità ricorrente. LightGBM è allenato a minimizzare l'errore "
            "assoluto, come il punteggio principale dell'app.",
        ),
        "why": (
            "No single method wins on every series. Testing a varied line-up, simple and advanced, and letting the "
            "hidden tests decide is more reliable than any rule of thumb about which model to use.",
            "Nessun metodo vince su ogni serie. Mettere alla prova una squadra varia, semplice e avanzata, e "
            "lasciare decidere le prove nascoste è più affidabile di qualsiasi regola pratica su quale modello "
            "usare.",
        ),
        "deep": (
            "**Simple can win.** On noisy series a simple average or seasonal naive is often hard to beat; that's "
            "why they are in the line-up and why the benchmark always runs.\n\n"
            "**Combinations** usually beat single models, because different methods make different mistakes that "
            "partly cancel out.\n\n"
            "**Machine learning here** means one light model (LightGBM, decision trees) that runs on the free "
            "cloud. Heavier deep-learning methods are explained separately as theory.",
            "**Il semplice può vincere.** Sulle serie rumorose una media semplice o il naive stagionale sono spesso "
            "difficili da battere; per questo sono in gara e per questo il riferimento gira sempre.\n\n"
            "**Le combinazioni** di solito battono i modelli singoli, perché metodi diversi fanno errori diversi "
            "che in parte si annullano.\n\n"
            "**Il machine learning qui** è un solo modello leggero (LightGBM, alberi decisionali) che gira sul "
            "cloud gratuito. I metodi di deep learning più pesanti sono spiegati a parte come teoria.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 5.2 Some simple forecasting methods", "Sezione 5.2 Some simple forecasting methods"),
             "url": FPP + "05-toolbox.html#sec-simple-methods", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 12.1 Complex seasonality (MSTL)", "Sezione 12.1 Complex seasonality (MSTL)"),
             "url": FPP + "12-advanced.html#sec-complexseasonality", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 13.2 Time series of counts (Croston)", "Sezione 13.2 Time series of counts (Croston)"),
             "url": FPP + "13-practical.html#sec-counts", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 13.4 Forecast combinations", "Sezione 13.4 Forecast combinations"),
             "url": FPP + "13-practical.html#sec-combinations", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Chapter 7 Time series regression models", "Capitolo 7 Time series regression models"),
             "url": FPP + "07-regression.html", "status": "green", "checked": "2026-12-23"},
            {"book": "MMTSF", "where": ("Section 8.7 Gradient boosting for time series forecasting (LightGBM)", "Sezione 8.7 Gradient boosting for time series forecasting (LightGBM)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "MMTSF", "where": ("Section 6.3.2 Stability characteristics of forecasting models (Theta method)", "Sezione 6.3.2 stabilità dei modelli di previsione (metodo Theta)"),
             "url": None, "status": "green", "checked": "2026-12-30"},
            {"book": "GENERAL", "where": ("Complex Exponential Smoothing (not covered in FPP or MMTSF)",
                                          "Complex Exponential Smoothing (non trattato in FPP né in MMTSF)"),
             "url": None, "status": "red", "checked": None},
        ],
    },
    "g_theory_nn": {
        "kind": "theory_only",
        "title": ("Neural networks", "Reti neurali"),
        "why_not": (
            "they need heavy libraries (such as PyTorch) and a lot of computing power, beyond the free cloud this "
            "app runs on (about 1 GB of memory).",
            "richiedono librerie pesanti (come PyTorch) e molta potenza di calcolo, oltre il cloud gratuito su cui "
            "gira l'app (circa 1 GB di memoria).",
        ),
        "tldr": (
            "Models built from layers of simple connected units that learn patterns from many examples. Powerful "
            "with lots of data, but heavy to run; the app uses a lighter machine-learning model instead.",
            "Modelli fatti di strati di unità semplici collegate che imparano andamenti da molti esempi. Potenti con "
            "tanti dati, ma pesanti da far girare; l'app usa invece un modello di machine learning più leggero.",
        ),
        "deep": (
            "**How they forecast.** The simplest kind (a *multilayer perceptron*) takes recent values as inputs, "
            "passes them through hidden layers, and outputs the next values; with no hidden layer it is just a "
            "linear regression. Modern designs (recurrent networks, NHITS and others) are built for sequences.\n\n"
            "**What they need.** Data scaled to similar ranges, many settings to tune (layers, input length, "
            "learning objective) and enough history, usually across many series. They can also output full "
            "probability ranges and take outside factors.\n\n"
            "**In this app.** LightGBM, a tree-based machine-learning model, covers much of the same ground (recent "
            "values, calendar, factors, one model for many series) at a fraction of the cost.",
            "**Come prevedono.** Il tipo più semplice (un *multilayer perceptron*) prende i valori recenti come "
            "input, li fa passare per strati nascosti e restituisce i valori successivi; senza strati nascosti è "
            "solo una regressione lineare. I modelli moderni (reti ricorrenti, NHITS e altri) sono pensati per le "
            "sequenze.\n\n"
            "**Di cosa hanno bisogno.** Dati riportati a scale simili, molte impostazioni da regolare (strati, "
            "lunghezza degli input, obiettivo di apprendimento) e abbastanza storia, di solito su molte serie. "
            "Possono anche dare interi intervalli di probabilità e usare fattori esterni.\n\n"
            "**In questa app.** LightGBM, un modello di machine learning ad alberi, copre buona parte dello stesso "
            "terreno (valori recenti, calendario, fattori, un modello per molte serie) a una frazione del costo.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Sections 14.1-14.2 Neural forecasting, multilayer perceptron",
                                      "Sezioni 14.1-14.2 Neural forecasting, multilayer perceptron"),
             "url": FPP + "14-neural-networks.html#sec-neural-forecasting", "status": "green", "checked": "2026-12-25"},
            {"book": "FPP", "where": ("Sections 14.3-14.7 Modern architectures, scaling, objectives, exogenous variables, tuning",
                                      "Sezioni 14.3-14.7 Architetture moderne, scalatura, obiettivi, variabili esogene, regolazione"),
             "url": FPP + "14-neural-networks.html#sec-modern-architectures", "status": "green", "checked": "2026-12-25"},
            {"book": "MMTSF", "where": ("Chapters 9 Deep learning and 10 Transformers for time series", "Capitoli 9 Deep learning e 10 Transformer per le serie storiche"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_theory_foundation": {
        "kind": "theory_only",
        "title": ("Pretrained (foundation) models", "Modelli pre-addestrati (foundation model)"),
        "why_not": (
            "they need heavy libraries and computing power, and some (like TimeGPT) run on an outside service that "
            "needs an account key, which would mean sending your data outside the app.",
            "richiedono librerie e potenza di calcolo pesanti, e alcuni (come TimeGPT) girano su un servizio esterno "
            "che richiede una chiave d'accesso, il che vorrebbe dire inviare i tuoi dati fuori dall'app.",
        ),
        "tldr": (
            "Large models trained in advance on huge collections of time series, able to forecast a new series "
            "without training on it first. Promising and still early; not used here.",
            "Grandi modelli allenati in anticipo su enormi raccolte di serie storiche, capaci di prevedere una serie "
            "nuova senza allenarsi prima su di essa. Promettenti e ancora agli inizi; qui non sono usati.",
        ),
        "deep": (
            "**The idea.** Like large language models for text, a foundation model learns general patterns once, "
            "from very many series, then forecasts new ones *zero-shot* (no training) or after a short "
            "*fine-tuning* on your data. This is *transfer learning*.\n\n"
            "**Examples.** TimeGPT, Lag-Llama, TimesFM, Tiny Time Mixers, Moirai, Chronos: mostly built on the "
            "*transformer* design, which weighs which past points matter most.\n\n"
            "**Trade-offs.** Easy to use and sometimes cheap to run, but results vary by dataset, the field is "
            "young, and the hosted ones mean your data leaves your hands.",
            "**L'idea.** Come i grandi modelli linguistici per il testo, un foundation model impara andamenti "
            "generali una volta, da moltissime serie, poi prevede serie nuove *zero-shot* (senza allenamento) o "
            "dopo un breve *fine-tuning* sui tuoi dati. È il *transfer learning*.\n\n"
            "**Esempi.** TimeGPT, Lag-Llama, TimesFM, Tiny Time Mixers, Moirai, Chronos: per lo più costruiti sul "
            "*transformer*, che pesa quali punti passati contano di più.\n\n"
            "**Pro e contro.** Facili da usare e a volte economici da far girare, ma i risultati variano con i "
            "dati, il campo è giovane, e quelli ospitati da terzi fanno uscire i tuoi dati dalle tue mani.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Section 15.1 Introduction (transformers, potential advantages)",
                                      "Sezione 15.1 Introduction (transformer, possibili vantaggi)"),
             "url": FPP + "15-foundation-models.html#introduction", "status": "green", "checked": "2026-12-25"},
            {"book": "FPP", "where": ("Sections 15.2-15.3 Transfer learning, overview of foundation models",
                                      "Sezioni 15.2-15.3 Transfer learning, panoramica dei foundation model"),
             "url": FPP + "15-foundation-models.html#sec-transfer", "status": "green", "checked": "2026-12-25"},
            {"book": "MMTSF", "where": ("Sections 11.1 What are foundation models for time series?, 11.2 Prominent foundation models", "Sezioni 11.1 cosa sono i foundation model, 11.2 i principali foundation model"),
             "url": None, "status": "green", "checked": "2026-12-30"},
        ],
    },
    "g_theory_other": {
        "kind": "theory_only",
        "title": ("Other methods the app doesn't use", "Altri metodi che l'app non usa"),
        "why_not": (
            "each is either too slow for the free cloud, needs a heavy install, or overlaps with something the app "
            "already does more cheaply; the details are below.",
            "ognuno è troppo lento per il cloud gratuito, richiede un'installazione pesante, o si sovrappone a "
            "qualcosa che l'app fa già in modo più economico; i dettagli sono sotto.",
        ),
        "tldr": (
            "Well-known methods from the reference books that were reviewed and left out on purpose, each with its "
            "reason: Prophet, bagging, vector autoregression, hierarchical reconciliation, Box-Cox transformations "
            "and the official seasonal adjustment methods.",
            "Metodi noti dei libri di riferimento esaminati e lasciati fuori di proposito, ognuno con il suo "
            "motivo: Prophet, bagging, autoregressione vettoriale, riconciliazione gerarchica, trasformazioni "
            "Box-Cox e i metodi ufficiali di destagionalizzazione.",
        ),
        "deep": (
            "- **Prophet**: a regression with trend, seasons and holidays; heavy to install and slow. Regression and "
            "MSTL cover the same ideas.\n"
            "- **Bagging**: forecast many look-alike copies of the series and average them; it multiplies run time, "
            "and the Combination of top 3 is a cheaper relative.\n"
            "- **Vector autoregression (VAR)**: series that drive each other; the shared LightGBM already learns "
            "across series.\n"
            "- **Reconciliation (OLS, MinT)**: adjusting all levels so they add up; tested on the sample, it made the "
            "shops worse, so the Total uses bottom-up.\n"
            "- **Box-Cox transformations**: reshape the data before modelling; the app uses logs only where needed "
            "(anomalies) and cuts forecasts at zero.\n"
            "- **X-11 and SEATS**: the methods statistics offices use for seasonal adjustment; monthly and quarterly "
            "only, and they need extra software.",
            "- **Prophet**: una regressione con tendenza, stagionalità e festività; pesante da installare e lento. "
            "Regressione e MSTL coprono le stesse idee.\n"
            "- **Bagging**: prevedere molte copie simili della serie e farne la media; moltiplica il tempo di "
            "calcolo, e la Combinazione dei migliori 3 è una parente più economica.\n"
            "- **Autoregressione vettoriale (VAR)**: serie che si influenzano a vicenda; il LightGBM comune impara "
            "già attraverso le serie.\n"
            "- **Riconciliazione (OLS, MinT)**: correggere tutti i livelli perché tornino; provata sul campione, "
            "peggiorava i negozi, quindi il Totale usa il bottom-up.\n"
            "- **Trasformazioni Box-Cox**: rimodellano i dati prima del modello; l'app usa i logaritmi solo dove "
            "serve (anomalie) e taglia le previsioni a zero.\n"
            "- **X-11 e SEATS**: i metodi che gli istituti di statistica usano per destagionalizzare; solo mensili e "
            "trimestrali, e richiedono altro software.",
        ),
        "sources": [
            {"book": "FPP", "where": ("Sections 12.2-12.4 Prophet, VAR, bagging", "Sezioni 12.2-12.4 Prophet, VAR, bagging"),
             "url": FPP + "12-advanced.html#sec-prophet", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 11.3 Forecast reconciliation", "Sezione 11.3 Forecast reconciliation"),
             "url": FPP + "11-hierarchical-forecasting.html#sec-reconciliation", "status": "green", "checked": "2026-12-24"},
            {"book": "FPP", "where": ("Section 3.1, part \"Mathematical transformations\" (Box-Cox)",
                                      "Sezione 3.1, parte \"Mathematical transformations\" (Box-Cox)"),
             "url": FPP + "03-decomposition.html#mathematical-transformations", "status": "green", "checked": "2026-12-23"},
            {"book": "FPP", "where": ("Section 3.5 Methods used by official statistics agencies (X-11, SEATS)",
                                      "Sezione 3.5 Methods used by official statistics agencies (X-11, SEATS)"),
             "url": FPP + "03-decomposition.html#methods-used-by-official-statistics-agencies", "status": "green",
             "checked": "2026-12-23"},
        ],
    },
}


# The "walk me through" tour (Guide tab): every entry once, in the order a visitor meets it (decision 107).
# Each step is (where it is on screen, entry key); the place names are i18n keys of the tabs/sections.
WALK = [
    ("sb_data", "g_sb_data"), ("sb_columns", "g_sb_columns"), ("sb_time", "g_sb_time"),
    ("tab_analysis", "g_an_findings"), ("tab_analysis", "g_an_quality"), ("tab_analysis", "g_an_overview"),
    ("tab_analysis", "g_an_patterns"), ("tab_analysis", "g_an_acf"), ("tab_analysis", "g_an_forecastability"),
    ("tab_analysis", "g_an_drivers"), ("tab_analysis", "g_an_all"), ("tab_analysis", "g_an_series_map"),
    ("tab_anom", "g_anom_spikes"), ("tab_anom", "g_anom_lasting"),
    ("tab_forecast", "g_fc_settings"), ("tab_forecast", "g_model_ets"), ("tab_forecast", "g_model_arima"),
    ("tab_forecast", "g_models"), ("tab_forecast", "g_fc_step1"), ("tab_forecast", "g_fc_more_scores"),
    ("tab_forecast", "g_fc_planner"), ("tab_forecast", "g_fc_step2"),
    ("tab_all", "g_all_run"), ("tab_all", "g_all_total"), ("tab_all", "g_all_portfolio"),
    ("tab_forecast", "g_theory_nn"), ("tab_forecast", "g_theory_foundation"), ("tab_forecast", "g_theory_other"),
]

# Phase 0 inventory item -> the guide entry that explains it (handoff section 8, check 1; decision 107).
# Entries were written one per section (decisions 101-106), so several items share an entry.
_SECTIONS = {
    "g_sb_data": "g_sb_language g_start_format g_sb_source g_sb_upload",
    "g_sb_columns": "g_sb_date_col g_sb_series_col g_sb_value_col g_sb_stockout g_sb_planner g_sb_price g_sb_factors "
                    "g_sb_holidays g_start_series_pick",
    "g_sb_time": "g_sb_freq g_sb_agg g_sb_fill g_sb_season g_sb_window",
    "g_an_findings": "g_an_findings",
    "g_an_quality": "g_an_quality",
    "g_an_overview": "g_an_kpis g_an_growth g_an_line g_an_years g_an_calendar g_an_distribution g_an_growth_chart",
    "g_an_patterns": "g_an_strength g_an_cycles g_an_profile g_an_decomposition g_an_stationarity",
    "g_an_acf": "g_an_acf",
    "g_an_forecastability": "g_an_demand_type g_an_benchmark g_an_bench_bias",
    "g_an_drivers": "g_an_uplift g_an_correlation",
    "g_an_all": "g_an_series_table g_an_pareto g_an_compare g_an_similarity",
    "g_anom_spikes": "g_anom_sensitivity g_anom_counts g_anom_events g_anom_chart g_anom_table g_anom_holiday",
    "g_anom_lasting": "g_anom_lasting",
    "g_fc_settings": "g_fc_context g_fc_horizon g_fc_level g_fc_models g_fc_clean g_fc_messages",
    "g_fc_step1": "g_fc_verdict g_fc_scores g_fc_backtest g_fc_by_step g_fc_band_check",
    "g_fc_more_scores": "g_fc_more_scores",
    "g_fc_planner": "g_fc_planner",
    "g_fc_step2": "g_fc_drivers g_fc_show_model g_fc_chart g_fc_kpis g_fc_table g_fc_report",
    "g_all_run": "g_all_settings g_all_global g_all_table",
    "g_all_total": "g_all_total",
    "g_all_portfolio": "g_all_kpis g_all_abc g_all_change g_all_forecasts",
    "g_models": "g_model_baselines g_model_mstl g_model_croston g_model_regression",
    "g_theory_nn": "g_theory_neural",
}
COVERS = {item: entry for entry, items in _SECTIONS.items() for item in items.split()}

