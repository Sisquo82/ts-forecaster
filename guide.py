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
}
