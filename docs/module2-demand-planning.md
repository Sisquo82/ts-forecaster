# Module 2 · Demand planning: design (not built)

Written 30 Dec 2026 from a five-round interview with Francesco. **Design only:** nothing here is built until the
forecaster has been used for real (start rule below). Sources: DFBP (read 30 Dec 2026 from the uploaded copy:
ch.7.4, ch.12, ch.16), FPP online (ch.6, read 23 Dec 2026), and the handoff's section 11.

## In one picture

```
Forecast (module 1)            Demand plan (module 2)                         Inventory (module 3, later)
  model forecast  ──▶  1 Review last cycle: what happened, value added    ──▶  final plan + band
  + band              2 Adjust this cycle: % / override / event / copy,       (the plan file)
  (data contract)       each with a reason; gentle warnings
                      3 Sign off: freeze, stamp, save, download
```

## 1. Decisions from the interview

| Topic | Decision | Why (source) |
|---|---|---|
| Users | **One planner**, working alone | Simplest; fits the free hosting. Multi-user is a later step |
| Jobs, in order | Adjust for what the model can't know · prove adjustments add value · one agreed plan to share · feed inventory | DFBP 16.1: adjust only with information the model lacks; 12.2: track value added |
| Cadence | **Monthly** cycle, monthly buckets | Classic S&OP rhythm |
| Audience now | **Portfolio story first**, lean but able to grow | Handoff rule 11.5 |
| Purity | **Demand only**: no budgets, targets or supply limits mixed in | DFBP ch.16: a forecast is an unbiased estimate of unconstrained demand, not a budget, target or supply plan |
| Edit kinds | % change on chosen months · override with a number · event from a calendar · copy a similar series | All four chosen; the first version ships the first two (see 7) |
| Reasons | **Required**, from a short list + free note | DFBP 12.2.3 and FPP 6.2: documenting adjustments reduces bias and makes value added measurable by reason |
| Guardrails | **Warn, don't block** | DFBP 12.2.3 (Fildes and Goodwin): small changes add little, increases often hurt |
| Level | **One series at a time** | Matches today's one series column; Total = sum of series (decision 95) |
| Memory | **A database**, private per planner, **sign-in required** | Planners won't manage files; looks professional; ready for more users later. Overrides handoff 11.2 "no database" (Francesco's decision, 30 Dec 2026) |
| Stored data | **Plans, not raw sales**; EU hosting; short privacy note | Keeps client data exposure small |
| Value-added steps | **Benchmark → Model → Planner** | DFBP 12.2.1: one line per step, each scored against the step before |
| Lags | **Every lag stored**; show lag 1 and the average over the horizon | DFBP 12.2.3: track value added over the whole relevant horizon |
| Sign-off | **Freeze and stamp**: no edits after sign-off in that cycle | So the measured version can't be "fixed" afterwards |
| Value-added view | **Step table** (error, bias, value added) + **ups vs downs** | DFBP table 12.3; 12.2.3 on positive vs negative adjustments |
| Tone | **Coach, not judge** | DFBP 12.2.3 quoting Gilliland: present results tactfully |
| Band | Moves with the adjustment, **same width** | The planner moved the centre, not the uncertainty. Widening it by the planner's track record is a later option |
| Plan file | Contract + **10 new columns** at the end | Inventory, value added by reason, and version status all need them |
| Screen | **New tab "Demand plan"** | Keeps the Forecast tab readable |
| First version | **Lean slice** (section 7) | Fastest working story for a portfolio |
| Start rule | **Only once the forecaster has been used for real** (to-do A1/A3) | Handoff rule 11.5 |

## 2. The monthly cycle, step by step

1. **Sign in** (Google or Microsoft account). The planner sees only their own plans.
2. **Review last cycle.** For each series and month: what the model said, what the planner signed off, and what
   really happened (the new sales file supplies the actuals). The value-added table and coaching notes appear here.
3. **Adjust this cycle.** The model's fresh forecast (from module 1) is the starting point. The planner changes
   only where they know something the model doesn't, choosing an edit kind, a value and a reason.
4. **Sign off.** The plan is frozen with a version (e.g. `2027-03 v1`) and date, saved to the database, and the plan
   file can be downloaded for purchasing or module 3.

## 3. Adjustments

| Edit kind | Example | First version? |
|---|---|---|
| % change on chosen months | +20% in March for a promotion | ✅ |
| Override with a number | 1,200 in April (a known order) | ✅ |
| Event from a calendar | "Promotion, 1-14 March": the app proposes the lift from past events of the same type (it already measures promotion and holiday effects in Data analysis → Drivers) | Later |
| Copy a similar series | A new product starts from an existing one's shape (forecasting by analogy, FPP 6.4) | Later |

**Reason list** (required): Promotion · Price change · New product · Customer information · Market event · Other.
A free note is optional. An adjustment without a reason can't be saved.

**Gentle warnings** (never blocking), each with a 📖 guide entry:
- *Small change:* "This change is inside the model's normal error (±X); it probably won't make a difference."
  X comes from the model's test errors for that series and lag.
- *Trend or season by feel:* when the reason is "Other" and the change is spread evenly over many months:
  "The model already follows trend and seasonality; change it only with information it doesn't have." (DFBP 16.1)
- *Past increases too high:* once history exists: "Your past increases for 'Promotion' were too high 4 times out
  of 5; consider a smaller lift." (DFBP 12.2.3)

## 4. Measuring value added

- **Steps:** Benchmark (the tuned moving average) → Model (the app's chosen forecast) → Planner (the signed-off plan).
- **Scores per step:** error % and bias %, the app's existing definitions; value added = improvement vs the step
  before, using the same rule as today (error + |bias|).
- **Lags:** each signed-off plan covers several future months; every month's value is stored with its lag (months
  between sign-off and the month itself). The screen shows **lag 1** (next month, what purchasing feels) and the
  **average over the horizon**. Numbers appear after the first cycle's actuals arrive.
- **Ups vs downs:** value added of increases and of decreases, separately.
- **Coaching notes:** two or three plain sentences per cycle, kind and specific, e.g. "Your price-change
  adjustments improved the plan by 6%. Promotion increases were too high in 4 of 5 cases: try smaller lifts."
- The existing **Your forecast vs the app** block (decision 79) is the seed of this: same maths, now over cycles.

## 5. The plan file (extends the data contract)

The 12 contract columns stay first and unchanged (decision 108). Ten columns are added **at the end**:

| Column | Meaning | Example |
|---|---|---|
| `plan_quantity` | The signed-off number (= `forecast` where not adjusted) | 1200 |
| `plan_lower`, `plan_upper` | The model's band moved by the adjustment, same width | 1050, 1350 |
| `adjustment_type` | `percent`, `override`, empty if none | percent |
| `adjustment_value` | The % or the typed number | 20 |
| `reason_code` | `promotion`, `price_change`, `new_product`, `customer_info`, `market_event`, `other` | promotion |
| `note` | Free text | Spring promo, 2 weeks |
| `plan_status` | `draft` or `approved` | approved |
| `approved_on` | Sign-off date | 2027-02-25 |
| `plan_version` | Cycle and version | 2027-03 v1 |

Codes are English and fixed in both languages, as for the contract.

## 6. Storage, sign-in and privacy

- **Sign-in:** Streamlit's built-in `st.login` (checked: present in Streamlit 1.68, works with any OpenID Connect
  provider such as Google or Microsoft; it needs the `Authlib` package and the provider's keys in Streamlit
  secrets, never in the repo).
- **What is stored:** for each planner, each cycle, series, month and lag: model forecast and band, plan number and
  band, adjustment, reason, note, status, version, and later the actual value. **No uploaded files, no raw sales
  history.**
- **Where (to decide at build time):** compare two or three providers with a free tier on cost, EU hosting, limits
  and setup. Candidates: a hosted Postgres with built-in auth (e.g. Supabase), a serverless Postgres (e.g. Neon),
  or Google Sheets for a very small demo. Free-tier limits change often: check them on the providers' own pages when
  building, and record the choice as a decision.
- **Privacy note in the app:** what is stored, where, for how long, and how to delete it.
- **Watch:** handoff 11.5 says that if many simultaneous users or shared scenarios are needed, the choice of
  Streamlit must be re-evaluated. One signed-in planner at a time is fine.

## 7. First version (the lean slice)

1. "Demand plan" tab, sample data, sign-in.
2. Two edit kinds: % change and override, with required reasons and the three warnings.
3. Sign-off: freeze, stamp, save, download the plan file.
4. A ready-made "last cycle" for the sample, so the review step shows value added on day one.
5. Value-added table (benchmark → model → planner) with ups vs downs and coaching notes, lag 1 and horizon average.
6. Guide entries for every new element, both languages; tests for the contract columns, the freeze and the maths.

**Later:** events from a calendar, copy a similar series, value added by reason, a manager sign-off step,
widening the band by the planner's track record, multi-user.

## 8. Start rule and open questions

- **Start building only when** the forecaster has been used for real by at least one person on their own data
  (to-do A1/A3, handoff rule 11.5).
- When building, define "done" first (CLAUDE.md rule 4), e.g. the demo story works end to end on the sample, an
  outside reader can explain value added, and tests guard the contract, the freeze and the maths.
- Open: which database provider; reason list wording with a real planner; whether a planner ever needs to adjust
  the Total directly (today: no, the Total is the sum of the series).

## 9. Sources

| Source | What it supports | Status |
|---|---|---|
| DFBP 7.4 One number mindset | One agreed plan; shared assumptions | 🟢 read 30 Dec 2026 |
| DFBP 12.1-12.2 Forecast value added (efficacy, efficiency, best practices, getting started) | Steps, lags, ups vs downs, tactful presentation, needs stored versions | 🟢 read 30 Dec 2026 |
| DFBP 16.1-16.3 Judgmental forecasting | When to adjust, biases, demand ≠ budget/target/supply plan | 🟢 read 30 Dec 2026 |
| FPP 6.2, 6.4, 6.7 | Document and justify, analogies, adjust sparingly | 🟢 read 23 Dec 2026 |
| Handoff section 11 | Module order, data contract, start rule | 🟢 |
| Streamlit `st.login` | Sign-in | 🟢 checked in Streamlit 1.68 docstring, 30 Dec 2026 |
| Database providers' free tiers | Where to store | 🟡 to check at build time |

## 10. Second interview and build plan (1 Jan 2027): paused until the reader test

**Decided by Francesco (decision 113):** test first with a real reader (`docs/first-reader-test.md`) · first version
**with** sign-in and a database · forecast **by month** · a fourth gentle warning against counting promotions twice.

**Gaps found in this design, to settle when building:**

| Gap | Proposal |
|---|---|
| Section 6 doesn't store the benchmark forecast, but section 4 needs it (DFBP 12.2.4: keep every step's version) | Store the benchmark with the plan at sign-off |
| Section 6 says no raw sales are stored, but monthly actuals are | Say so plainly in the privacy note |
| The monthly number can differ from the daily one in the Forecast tab | One sentence on the screen explaining why |
| How many months a plan covers | 3: with two years of history the app's own tests reach only 3 months ahead |
| Visitors who won't sign in | Open question: let them try the sample, and ask for sign-in only to save |

**Why by month** (scratch test, sample data, 3 shops × 3 quarters of 2024, monthly error as % of sales; without ARIMA,
CES, MSTL, holidays and the out-of-stock column): by month **6.5%**, days added up **9.1%**, monthly benchmark
**11.4%**. By month was closer in 7 of 9 cases; it lost twice, both on Torino, the shop with the lasting drop. Small
test on invented data: a hint, not proof.

**Fourth warning:** when the reason is "Promotion" and the model already uses a promotion column: "The model already
knows about this promotion. Adjust only if this one is different." (DFBP 16.1 makes the same point about price.)

**Build steps (proposed, waiting for Francesco's go-ahead):**

| # | Step | Checked by |
|---|---|---|
| 0 | Reader test | The go rule in `docs/first-reader-test.md` |
| 1 | Choose the database (EU, free tier, current limits), set up sign-in keys | One test plan saved and read back; a second account can't see it |
| 2 | The maths: monthly forecast, adjustment, band, sign-off, value added | New tests with numbers worked out by hand |
| 3 | The tab: adjust, reasons, four warnings | An adjustment without a reason can't be saved; each warning appears when it should |
| 4 | Sign off, save, download | A signed-off plan can't be changed; the 12 contract columns are unchanged, the 10 new ones at the end |
| 5 | Review with a ready-made last cycle, clearly labelled as invented | Value added matches the hand calculation |
| 6 | Guide entries, English and Italian, light and dark | All 53 existing tests and the golden numbers unchanged; browser check |
