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
}
