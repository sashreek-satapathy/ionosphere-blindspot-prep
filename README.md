# IONOSPHERE BLINDSPOT — Team Prep HQ

> **Private preparation repository** for the Blind Spot Hackathon (Sat 12 Dec 2026, 06:00 AoE → Sun 13 Dec 2026, 06:00 AoE).
> The scored project is built in a **fresh public repository created after kickoff**. This repo holds research, specs, plans and the D-Day kit that creates that repository in under a minute.

**One-sentence idea:** Given sparse ground-based GNSS observations over a low-latitude region, identify where an ionospheric reconstruction is poorly constrained, quantify uncertainty, and recommend where the next measurement would reduce that uncertainty most.

---

## Progress

<!-- PROGRESS:START -->
![progress](https://img.shields.io/badge/progress-19%25-red)

**Overall:** `████░░░░░░░░░░░░░░░░` **19%** — 6 of 31 tasks done

| Milestone | Progress | Done |
|---|---|---|
| [P1 · Setup & access](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/milestone/1) | `░░░░░░░░░░░░` 0% | 0/3 |
| [P2 · Specs & research](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/milestone/2) | `███░░░░░░░░░` 24% | 5/21 |
| [P3 · Kickoff ready](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/milestone/3) | `██░░░░░░░░░░` 14% | 1/7 |

| Owner | Progress | Done | Open tasks |
|---|---|---|---|
| Sashreek | `████░░░░░░░░` 35% | 6/17 | [view](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues?q=is%3Aopen+label%3Aowner%3Asashreek) |
| Logan | `░░░░░░░░░░░░` 0% | 0/13 | [view](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues?q=is%3Aopen+label%3Aowner%3Alogan) |
| Prithwijit | `██░░░░░░░░░░` 17% | 2/12 | [view](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues?q=is%3Aopen+label%3Aowner%3Aprithwijit) |
| Rudra | `░░░░░░░░░░░░` 0% | 0/10 | [view](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues?q=is%3Aopen+label%3Aowner%3Arudra) |

| Epic | Status |
|---|---|
| 🔄 [#1 EPIC · Setup & coordination](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/1) | 1/5 |
| 🔄 [#2 EPIC · Science brief (Sashreek)](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/2) | 4/5 |
| ⬜ [#3 EPIC · Method spec (Logan)](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/3) | 0/6 |
| 🔄 [#4 EPIC · Architecture & data (Prithwijit)](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/4) | 1/6 |
| ⬜ [#5 EPIC · UI & geospatial (Rudra)](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/5) | 0/4 |
| ⬜ [#6 EPIC · Shared readiness (all)](https://github.com/sashreek-satapathy/ionosphere-blindspot-prep/issues/6) | 0/5 |
<!-- PROGRESS:END -->

---

## Team

| Member | Role | Owner label | Prep focus |
|---|---|---|---|
| **Sashreek Satapathy** | Coordinator · Physical modelling lead | `owner:sashreek` | Science brief, region/event choice, physical assumptions, "cannot claim" list |
| **Logan** | Statistical modelling & optimization lead | `owner:logan` | GPR/IDW spec, holdout protocol, greedy placement, baselines, metrics |
| **Prithwijit** | Technical lead & system integration | `owner:prithwijit` | Architecture, data contracts, ingestion, experiment runner, submission |
| **Rudra Jadhav** | Geospatial + UI developer | `owner:rudra` | Streamlit wireframe, map layers, controls, charts, coordinate QA, demo polish |

## How we work

1. **Every task is an issue.** Pick one up, assign yourself (or check your `owner:` label), move it to *In progress*.
2. **Close the issue when the deliverable exists** (a doc in `docs/`, a tested script, a decision written down). Closing it ticks it off in its parent epic, the milestone progress bar and the progress section above.
3. **Epics** (label `epic`) group the tasks for each workstream. Their checklists and sub-issue bars update automatically.
4. **Decisions** go in [`docs/decision-log.md`](docs/decision-log.md). Anything not written down did not happen.
5. **Questions / blockers:** open an issue with the `blocked` label and mention the person.

## Repository map

| Path | What it is |
|---|---|
| [`docs/rules-compliance.md`](docs/rules-compliance.md) | What the official rules allow before kickoff. **Read first.** |
| [`docs/science-brief.md`](docs/science-brief.md) | Sashreek — physics, observable, region/event, limits |
| [`docs/method-spec.md`](docs/method-spec.md) | Logan — reconstruction, uncertainty, optimizer, evaluation |
| [`docs/architecture.md`](docs/architecture.md) | Prithwijit — modules, data contracts, runner, runbook |
| [`docs/ui-wireframe.md`](docs/ui-wireframe.md) | Rudra — Streamlit layout, map layers, controls |
| [`docs/novelty-log.md`](docs/novelty-log.md) | Prior-art search log (ITMAP, JPL GIM/GAIM, IGS, WBMOD, papers) |
| [`docs/data-access.md`](docs/data-access.md) | Data sources and the access rehearsal results |
| [`docs/glossary.md`](docs/glossary.md) | Shared vocabulary: VTEC, ROTI, S4, σφ, GIM … |
| [`docs/judging-qa.md`](docs/judging-qa.md) | Judge questions and our honest answers |
| [`docs/phrase-adaptation.md`](docs/phrase-adaptation.md) | How we connect the kickoff phrase in the first hour |
| [`docs/dday-runbook.md`](docs/dday-runbook.md) | Hour-by-hour plan for the 24 hours |
| [`docs/decision-log.md`](docs/decision-log.md) | Every frozen decision, with date and owner |
| [`docs/sashreek-plan.md`](docs/sashreek-plan.md) | Sashreek's timed plan to kickoff and through D-Day |
| [`plan/`](plan/) | Machine-readable labels, milestones and issues (prep + D-Day) |
| [`dday-kit/`](dday-kit/) | Templates copied into the public build repo at kickoff |
| [`scripts/`](scripts/) | `setup_prep_repo.sh`, `create_build_repo.sh`, `gh_bootstrap.py` |

## Coordinator commands

```bash
scripts/setup_prep_repo.sh                 # upload this repo (private) + create prep issues
python3 scripts/gh_bootstrap.py --repo OWNER/ionosphere-blindspot-prep --plan plan/prep_issues.json --assign-only   # after filling plan/team.json
scripts/create_build_repo.sh --dry-run     # preview the D-Day board
scripts/create_build_repo.sh               # AT KICKOFF ONLY: fresh public build repo + all D-Day issues
```

## Key times

| Event | AoE (UTC−12) | UTC | India — Sashreek, Rudra (UTC+5:30) | Bangladesh — Prithwijit (UTC+6) | USA Eastern — Logan (UTC−5) |
|---|---|---|---|---|---|
| Kickoff + phrase | Sat 12 Dec 06:00 | Sat 12 Dec 18:00 | Sat 12 Dec 23:30 | Sun 13 Dec 00:00 | Sat 12 Dec 13:00 |
| Submission close | Sun 13 Dec 06:00 | Sun 13 Dec 18:00 | Sun 13 Dec 23:30 | Mon 14 Dec 00:00 | Sun 13 Dec 13:00 |

US Central/Mountain/Pacific: 1/2/3 hours earlier than Eastern. Sleep rota: [`docs/dday-runbook.md`](docs/dday-runbook.md).

Reconfirm the organizer's displayed times before kickoff.
