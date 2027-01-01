# What's left: the to-do list (written 25 Dec 2026)

Everything from the handoff "guida didattica e tema" is done and live. This page lists every open item, so a
new session (or you) can pick up any of them. Each item says **why** it matters, **how** to do it, how we'll know
it's **done**, and the effort.

Effort: 🟢 under 30 minutes · 🟡 a session · 🔴 several sessions, needs an interview first.

## At a glance

| # | Item | Who | Effort | Priority |
|---|---|---|---|---|
| A1 | Outside reader's feedback on the guide | You + reader | 🟢 | High |
| A2 | Personal `CLAUDE.md` on your PC (Karpathy rules) | You | 🟢 | Medium |
| A3 | Show the app to a first client or contact | You | 🟢 | Medium |
| B1 | ~~Check the 🟡 book references~~ **Done 30 Dec 2026** (decision 110) | | | |
| B2 | ~~Benchmark choice vs DFBP ch.10~~ **Confirmed 30 Dec 2026** (decision 110) | | | |
| B3 | ~~Live check with the PJM hourly file~~ **Done 1 Jan 2027**, live app included: same as before | | | |
| C1 | ~~Bug: "mirror" lasting changes~~ **Fixed 31 Dec 2026** (decision 111) | | | |
| C2 | ~~Short daily files read as monthly~~ **Fixed 1 Jan 2027** (decision 112) | | | |
| C3 | ~~Excel report still uses the old blue~~ **Fixed 1 Jan 2027** | | | |
| C4 | ~~Memory on big hourly files~~ **Left as a known limit, 1 Jan 2027** (measurements in C4) | | | |
| D1 | "What if" scenarios | Interview first | 🔴 | Portfolio value: high |
| D2 | Working-days option for monthly data | Interview first | 🟡 | Medium |
| D3 | Lagged promotion effects | Needs a real file | 🟡 | Low |
| D4 | Step-change column for LightGBM | Needs a real file | 🟡 | Low |
| D5 | Yearly waves for weekly data | Needs a real file | 🟡 | Low |
| D6 | Multi-level hierarchies (shop × product) | Interview first | 🔴 | Low |
| D7 | Build module 2 (demand planning), lean slice | After A1/A3 | 🔴 | Portfolio value: high |
| E1 | Decide whether to archive this session | You | 🟢 | Anytime |

---

## A. Things only you can do (no computer needed)

### A1. Outside reader's feedback on the guide
- **Why:** all 28 entries use the pilot's format (In short, then what / how / why, then a deeper layer). One real
  reader tells us whether it's too long, too technical, or just right before clients see it.
- **How:** send the live link. Ask them to open **Data analysis → Patterns → Show technical details → 📖 Guide**,
  then ask two questions: *"What does a tall bar at 7 tell you?"* and *"Did you read it all, or stop? Where?"*
  Optional: the **🧭 Walk me through** tour in the Guide tab.
- **Done when:** you paste their answers into a new session; it adjusts all entries in one pass if needed.
- **Watch for:** if they answer correctly from the "In short" box alone, the long base layer could be shortened.

### A2. Personal `CLAUDE.md` on your PC
- **Why:** so the four working principles (think first, simplest thing, surgical changes, define "done") apply
  to every project on your PC, not just this one. Already done: this project's `CLAUDE.md` and your claude.ai
  preferences.
- **How:** File Explorer → address bar `%USERPROFILE%\.claude` → open or create `CLAUDE.md` with Notepad → paste
  the block from "How Claude works here" in this project's `CLAUDE.md` (drop the line about this app) → save.
- **Done when:** in a new project, Claude states what "done" means before making a change.

### A3. Show the app to a first client or contact
- **Why:** it's a portfolio piece; real reactions show what to polish next better than any checklist.
- **How:** share the live link; ask what they would use it for and what confused them.
- **Done when:** you have 2-3 notes to bring to a session.

## B. Things that need your PC (the books and the big file live there)

### B1. Check the 🟡 book references: ✅ done 30 Dec 2026 (decision 110; 2 🔴 remain, no book covers them)
- **Why:** the guide marks a reference 🟡 when I couldn't read the book (DFBP and MMTSF aren't in the cloud).
  A client-facing guide is stronger when every reference is 🟢, and the handoff forbids guessing chapter numbers.
- **How:** open a Claude Code session on your PC (the books are in `references/`). Ask it to open each 🟡 source,
  read the cited chapter, and either turn it 🟢 (with the exact section and today's date) or correct the text.
- **The list:** DFBP ch.3 (out of stock, zeros), ch.5 (aggregation level), ch.6 (horizon), ch.7 (one-number
  forecast), ch.8-10 (metrics, KPI, benchmarks), ch.9 (MAE + |bias|), ch.11 (portfolio, value weighting), ch.12
  (FVA), ch.13 (ABC-XYZ), ch.15 (machine learning); MMTSF ch.4 (ARIMA), ch.5 (ETS), ch.6 (evaluation, changepoints),
  ch.7-8 (LightGBM, global models), ch.9-11 (deep learning, foundation models).
- **Also look at the 3 🔴 sources** (not found in any book checked): the ADI-CV² demand grid, the anomaly thresholds
  (6 / 4.5 / 3.5), Theta and CES. If DFBP or MMTSF covers them, they can turn 🟢 or 🟡.
- **Done when:** no 🟡 left that a book can settle; the test `test_every_guide_entry_complete` still passes.

### B2. Benchmark choice vs DFBP ch.10 (decision 78): ✅ confirmed by DFBP 10.1
- **Why:** FPP uses naive / seasonal naive as THE benchmark; the app uses a tuned moving average (a slightly
  tougher bar). DFBP decides what business users see, so it should confirm or overrule.
- **How:** same PC session as B1; read DFBP ch.10; if it disagrees, Claude explains and asks before changing.
- **Done when:** decision 78 says "confirmed by DFBP" or a new decision records the change.

### B3. Live check with your real PJM hourly file
- **Why:** the cloud tests use the sample and made-up data; several changes since (yearly waves in ARIMA,
  Regression fix, bottom-up Total, number reading) haven't been tried on your real file.
- **How:** upload it on the live app; check the AEP region still shows about 10 events (63 hours) at Medium, and
  that nothing errors in the Forecast and All series tabs.
- **Done when:** you report "same as before" or paste what changed.
- **Result (1 Jan 2027):** run in this cloud session on the same code as the live app (Linux, the live site isn't
  reachable from here). AEP at Medium: **10 events, 63 hours, same as before.** Forecast tab: no errors, Combination
  of top 3 best, 51.5% smaller error than the benchmark. All series: 12 series in 97 seconds, no errors, Total row
  and ABC-XYZ grid shown. Lasting changes: correctly "not checked on hourly data". **New finding: memory** (see C4).
  **Then on the live Cloud app** (same day, after allowing its address in this project's environment): identical
  results (10 events / 63 hours, 92.4% inside the band), All series in 136 seconds, no errors, no memory message.

## C. Known bugs and gaps

### C1. "Mirror" lasting changes on daily data: ✅ fixed 31 Dec 2026 (decision 111)
- **What:** near the start of a series, the lasting-change check compares with the year *after*, so a real change
  can also show up as a fake opposite change one year earlier (test: a planted +25% on 1 Sep 2017 also reported
  −23.7% on 31 Aug 2016). Strong yearly cycles (energy, tourism) are most affected; the sample is fine.
- **How:** fix with MMTSF ch.6 at hand (PC), test with a planted change, re-check the sample (only Torino around
  8 May 2024).
- **Done when:** the planted test shows one change, the sample is unchanged, all tests green.
- **Recorded in:** `docs/upgrade-plan.md` after decision 57; the guide entry "Lasting changes" tells readers a fix
  is planned.
- **Result:** new method (decision 111); all "Done when" checks pass, and Torino now reads 6 May 2024 (was 8 May).

### C2. Very short daily files read as monthly (known issue 3): ✅ fixed 1 Jan 2027 (decision 112)
- **What:** a file with only days 1-12 of one month (e.g. 01/03 … 10/03) is read as monthly. You hit it on your
  first try with a hand-made file.
- **How (proposal):** when both readings are valid and the file is short, prefer daily (nobody uploads 10 months as
  10 rows). Interview first: confirm the rule.
- **Done when:** the xfail test in `tests/test_dates_numbers.py` passes (pytest will flag it automatically).

### C3. Excel report still uses the old dark blue: ✅ fixed 1 Jan 2027 (`report.py` BLUE = 3B6EA5)
- **What:** the app moved to the mid blue `#3b6ea5` in Phase 1; the report's headers and titles still use
  `#1F4E79`. Cosmetic only.
- **How:** change `BLUE` in `report.py`, open a report in real Excel (lesson from decision 57), light and dark.
- **Done when:** report and app share the same palette.

### C4. Memory on a big hourly file: ⏸️ left as a known limit (Francesco, 1 Jan 2027)
- **What:** with the PJM file (12 series, 121,296 hours each), one visitor running every tab peaks at about
  **860 MB** (measured 1 Jan 2027, fresh server). Streamlit Community Cloud gives an app between **690 MB and
  2.7 GB** ("as of February 2024", docs.streamlit.io, Manage your app → Resource limits). Over the limit, visitors
  see "😦 Oh no." until a reboot. Two visitors at once reached about 960 MB here.
  The live app survived one visitor's full run on 1 Jan 2027; two or more at once are untested there.
- **How (proposal):** measure which step uses the most (likely the 12 full hourly histories kept in the cache);
  options are limits on the cache (`max_entries`) or keeping less history per series. Interview first.
- **Done when:** the same PJM run stays well under 690 MB, with AEP still 10 events / 63 hours.
- **Measured 1 Jan 2027** (one visitor, full PJM run: upload, Data analysis, Anomalies, Forecast, All series;
  fresh server each time, peak memory):

  | Setup | Run 1 | Run 2 | Earlier runs |
  |---|---|---|---|
  | Today's code | 819 MB | 710 MB | 694, 884 MB |
  | Fast CSV reader (same table, 5x faster) | 701 MB | 822 MB | |
  | Fast reader + `MALLOC_ARENA_MAX=2` | 697 MB | 754 MB | |

  Where it goes: about 300 MB before any upload (libraries + sample), +350 MB on upload and first analysis,
  then a spike of up to +150 MB while All series runs 12 hourly forecasts. Run-to-run noise (about ±100 MB) is
  bigger than what either tweak saves (30 to 60 MB), so neither was kept. The live app handled the full run.
  Open: leave as is (daily files, the usual case, use far less), or a bigger change (e.g. All series on hourly
  data forecasting fewer series at a time), which needs an interview.

## D. Candidate features (ideas recorded, not promised)

Rule for model changes (in `CLAUDE.md`): try in a scratch copy, keep only if better on most series **and** not worse
on average.

| # | Idea | Why it might help | What's needed first | Recorded in |
|---|---|---|---|---|
| D1 | **"What if" scenarios**: change future factors (cancel a promotion) and see the forecast move | Very appealing to clients; strong portfolio piece | Interview: which factors, which screen | Decision 83 |
| D2 | **Working-days option** for monthly/weekly data | Removes "February is short" noise from monthly sales | Interview; holiday calendar already in the app | Decision 69 |
| D3 | **Lagged promotion effects** (the dip after a promotion) | Captures stock-up behaviour | A real file with promotions | Decision 82 |
| D4 | **Step-change column for LightGBM only** | LightGBM improved on Torino (7.7% → 7.1%) | More than one series with a real change | Decision 81 |
| D5 | **Yearly waves for weekly data** in ARIMA | Gave mixed results on the sample | A real weekly client file | Decision 98 |
| D6 | **Multi-level hierarchies** (shop × product, regions) | Bigger clients have them | Interview; handoff section 11 "future modules" | Decision 96 |

### D7. Module 2, demand planning
- **Designed, not built:** `docs/module2-demand-planning.md` (decision 109).
- **Start rule:** only after the forecaster has been used for real (A1/A3).
- **First step when building:** choose the database provider and set up sign-in (keys in Streamlit secrets).

## E. Housekeeping

### E1. Archiving this session
- **What it means:** closes this chat session; your code, `main`, the live app and all notes stay on GitHub. You can
  still read the conversation, and unarchive it if needed.
- **When:** whenever you've finished reviewing; nothing depends on it.

### Already fixed, for the record
- Decision 91 ("Regression's yearly shape mismatch, waiting for a decision") was fixed by decision 93.
