# Rules compliance — what we may do before kickoff

Source: the official page https://www.blindspothack.io/ (checked twice on 11 Dec 2026; full rules not yet published at the second check). Registration closed Wed 9 Dec, 23:59 AoE: confirm our team registration went through. The full rules and judging guide are promised "before kickoff"; **re-check them as soon as they are published** and update this file.

## What the page says

| Topic | Official wording (short quotes) | What it means for us |
|---|---|---|
| Repository | "A fresh public repo" · "Start a new project after kickoff and keep its full history." | The scored repo is created **after** 12 Dec 06:00 AoE and is public. |
| Kickoff phrase | Project "must connect to it in some way, so it can only be built after kickoff." | The final problem framing is decided in hour 1. |
| Old code | "Allowed, but only new work is scored. Hiding it disqualifies." | Any code reused from this prep repo must be **declared**. It earns no points. |
| AI tools | Allowed; "Tell us which tools you used" (and how). | The build README includes an AI-use disclosure section. |
| Submission | Public repo link + 2–3 minute demo video that shows it working and says who else works on the problem. | See `dday-kit/README.build.md` and the demo script in `dday-runbook.md`. |
| Team | 1–4 people, ages 14–20, not yet at university. | All four of us confirm eligibility (issue in Setup milestone). |

## Our strategy

**Before kickoff (this repo, private):** knowledge, specs, interface contracts, data-access rehearsal, a pre-written issue plan, UI wireframe, demo script, judge Q&A. These make us fast; they are not the scored build.

**At kickoff:** `scripts/create_build_repo.sh` creates the fresh public repo, its labels, milestones and ~30 issues in one minute. All application code is written in that repo during the 24 hours.

**If we reuse anything** (e.g. a data-download snippet or synthetic generator written during prep), it goes in a clearly marked folder and is listed in the build README's *Pre-existing code declaration*. When in doubt, declare.

## Do not

- Do not write the application (ingestion, model, optimizer, Streamlit app) here and paste it into the build repo.
- Do not make this prep repo public before submissions close.
- Do not present synthetic data as observed data.
