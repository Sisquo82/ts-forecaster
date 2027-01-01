# First reader test (10 minutes)

Written 1 Jan 2027. It covers to-do items A1 and A3, and decides whether module 2 can start (decision 113).

```
Before (you)              During (reader, 10 min)                     After (you)
wake the app      ──▶     1 sample  ▶  2 own file  ▶  3 trust?  ──▶   write answers below
send the message          3 tasks, no help                            apply the go / no go rule
```

## 1. Before: your part

- **Who:** one person who plans or orders something (stock, staff, budget). Not someone who helped build the app.
- **Device:** a computer. Uploading a file from a phone is awkward.
- **Wake the app:** open https://ts-forecaster-sisquo82.streamlit.app/ yourself just before. Apps with no visitors for
  12 hours go to sleep (docs.streamlit.io, "App hibernation").
- **While they try:** stay quiet and take notes. If they get stuck for more than a minute, help, and write down where.

## 2. The message to send

### English

> Could you try an app I built and tell me where it confuses you? It takes about 10 minutes, on a computer. I'm
> testing the app, not you, so getting stuck is useful.
>
> Link: https://ts-forecaster-sisquo82.streamlit.app/
>
> You'll need a CSV or Excel file of your own with a column of dates and a column of numbers (for example sales per
> day or per month), ideally two years or more. Please use data you're allowed to share, with no names of people.
>
> 1. **Sample data (3 min).** In "Data analysis", open "Patterns", turn on "Show technical details" and press the
>    📖 Guide button next to "Autocorrelation".
> 2. **Your file (4 min).** On the left choose "Upload my own file", then find the forecast for your numbers.
> 3. **Trust (3 min).** Find out whether that forecast is better than a simple average.
>
> Then answer these:
>
> 1. What does a tall bar at 7 tell you? Did you read the whole guide text, or stop? Where?
> 2. Where did you hesitate or get stuck?
> 3. Look at your forecast: which number would you change, and what do you know that the app doesn't?

### Italiano

> Ti va di provare un'app che ho creato e dirmi dove ti confonde? Servono circa 10 minuti, al computer. Metto alla
> prova l'app, non te: se ti blocchi, è utile saperlo.
>
> Link: https://ts-forecaster-sisquo82.streamlit.app/ (in alto a sinistra scegli "Italiano")
>
> Ti serve un tuo file CSV o Excel con una colonna di date e una di numeri (per esempio le vendite per giorno o per
> mese), meglio se con almeno due anni. Usa dati che puoi condividere, senza nomi di persone.
>
> 1. **Dati di esempio (3 min).** In "Analisi dei dati" apri "Andamenti", attiva "Mostra dettagli tecnici" e premi il
>    pulsante 📖 Guida accanto ad "Autocorrelazione".
> 2. **Il tuo file (4 min).** A sinistra scegli "Carica il mio file", poi trova la previsione per i tuoi numeri.
> 3. **Fiducia (3 min).** Scopri se quella previsione è migliore di una semplice media.
>
> Poi rispondi:
>
> 1. Che cosa ti dice una barra alta al numero 7? Hai letto tutta la guida o ti sei fermato prima? Dove?
> 2. Dove hai esitato o ti sei bloccato?
> 3. Guarda la tua previsione: quale numero cambieresti, e che cosa sai tu che l'app non sa?

## 3. After: how to read the answers

| Check | Good sign | If not |
|---|---|---|
| Tall bar at 7 | "Each day looks like the same day a week before" | Rewrite the guide entry first |
| Own file | Reached a forecast without help | Fix what blocked them before module 2 |
| Better than an average | Found the 🏆 sentence, or the one saying no model beat the average | Make that message easier to find |
| What they'd change | Names something the model can't know | Module 2 may not solve a real problem: ask a second reader |

**Go / no go for module 2:** go when at least one reader reached a forecast on their own file without help **and**
named a change with a reason. Their reasons also check the reason list in `docs/module2-demand-planning.md`, section 3.

## 4. Answers (fill in, no names of people or companies: this repo is public)

| | Reader 1 | Reader 2 |
|---|---|---|
| Date and role | | |
| Tall bar at 7 | | |
| Where they stopped reading | | |
| Where they got stuck | | |
| Forecast on own file, without help? | | |
| What they'd change, and why | | |
