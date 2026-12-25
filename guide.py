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
            {"book": "MMTSF", "where": ("Chapter 4, ARIMA", "Capitolo 4, ARIMA"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "DFBP", "where": ("Chapter 9, choosing the KPI (the MAE + |bias| score)",
                                       "Capitolo 9, scelta del KPI (il punteggio MAE + |distorsione|)"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "DFBP", "where": ("Chapter 12, Forecast Value Added", "Capitolo 12, Forecast Value Added"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "MMTSF", "where": ("Chapter 5, exponential smoothing", "Capitolo 5, livellamento esponenziale"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "MMTSF", "where": ("Chapter 4, ARIMA", "Capitolo 4, ARIMA"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "DFBP", "where": ("Chapter 7, the one-number forecast", "Capitolo 7, la previsione unica"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "DFBP", "where": ("Chapter 3, unconstrained demand vs sales (out of stock)",
                                       "Capitolo 3, domanda non vincolata e vendite (esaurito)"),
             "url": None, "status": "yellow", "checked": None},
            {"book": "DFBP", "where": ("Chapter 11, value-weighted KPIs (price)", "Capitolo 11, KPI pesati per valore (prezzo)"),
             "url": None, "status": "yellow", "checked": None},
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
            {"book": "DFBP", "where": ("Chapter 5, choosing the aggregation level", "Capitolo 5, scegliere il livello di aggregazione"),
             "url": None, "status": "yellow", "checked": None},
        ],
    },
}
