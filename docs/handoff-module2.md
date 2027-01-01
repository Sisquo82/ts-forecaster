# Handover: starting module 2 (demand planning) in a new session

Written 1 Jan 2027 at the end of the long "guide, theme and fixes" session. A new Claude Code session should read
this file first, then `CLAUDE.md`, then `docs/module2-demand-planning.md`.

## 1. Where things stand
- The forecaster is finished and live (https://ts-forecaster-sisquo82.streamlit.app/), deployed from `main`.
- Decisions 1-112 are in `docs/upgrade-plan.md`; open items in `docs/next-steps.md` (A1-A3 are Francesco's,
  D1-D7 are features; C4 memory is a known limit).
- Module 2 is **designed, not built**: `docs/module2-demand-planning.md` (decision 109). Its own start rule says:
  build only once someone has used the forecaster on their own data (to-do A1/A3). **Ask Francesco whether that
  has happened** before writing code.
- Tests: `pytest` (about 2 minutes, 53 tests + xfails), also run by GitHub Actions on every push.

## 2. What carries over by itself, and what doesn't
| Carries over | Does NOT carry over |
|---|---|
| Everything on `main`: code, `CLAUDE.md`, all `docs/` | The two reference books: **upload them again** in the new session (chat attachment). Never commit them |
| Claude Code memory notes for this repository | The PJM hourly test file: upload it again if a live or memory check is needed. Never commit it |
| The cloud environment "ts-forecaster": allowed hosts (otexts.com, docs.streamlit.io, the live app, share.streamlit.io) | Anything in the old session's scratch folder (test scripts, screenshots) |
| The setup script, if saved (installs `requirements.txt` + `requirements-test.txt`) | This conversation itself: only what is written in the repo survives |

## 3. Rules that must not be lost (all in `CLAUDE.md` or the docs, repeated here for safety)
- **Public repo.** Never commit `references/`, the books, the PJM file, or any personal email. Commit as
  `Francesco Calore <Sisquo82@users.noreply.github.com>`.
- **Books:** cite sections, never quote long passages or copy code; DFBP carries a licence watermark.
- **Branches:** work on the session's branch; merge into `main` (fast-forward) only when Francesco says so, and
  only after the branch's GitHub run is green. Docs-only changes follow the same rule.
- **After merging** a change to `core.py`, `i18n.py`, `guide.py` or `report.py`: ask Francesco to reboot the live
  app (share.streamlit.io → ⋮ → Reboot), then to check it.
- **How Francesco works:** beginner, wants plain language, interview before building, one recommendation (not a
  list), "done" defined as a runnable check, English and Italian for every text, guide entry for every new element.
- The data contract (`core.CONTRACT_COLUMNS`) must not change; module 2's plan file adds 10 columns at the end.

## 4. Suggested first message for the new session
> Read `docs/handoff-module2.md`, `CLAUDE.md` and `docs/module2-demand-planning.md`. I've attached the two
> reference books. We're starting module 2 (demand planning). Interview me first on what's still open, show the
> plan and the "done" check, and wait for my go-ahead.

## 5. Open questions the new session should ask first
1. Has the forecaster been used on real data yet (A1/A3)? If not, build anyway or wait?
2. First slice with or without sign-in and a database? (Suggested: without; keep plans in the session plus the
   plan file download/upload, then add `st.login` + a database once the flow is confirmed.)
3. Which database provider (EU hosting, free tier; check current limits on the providers' own pages)?
4. The wording of the adjustment reasons, ideally checked with a real planner.
