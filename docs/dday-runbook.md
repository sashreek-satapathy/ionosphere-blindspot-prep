# D-Day runbook (24 hours)

Team spans three time zones: **Sashreek & Rudra — India (IST, UTC+5:30) · Prithwijit — Bangladesh (BST, UTC+6) · Logan — USA**.
Logan's times below assume **US Eastern (UTC−5)**; subtract 1 h for Central, 2 h for Mountain, 3 h for Pacific. Every row is an issue in the build repo (see `plan/build_issues.json`).

## Clock: hour H in each zone

| H | UTC | India (IST) | Bangladesh (BST) | Logan (US Eastern) |
|---|---|---|---|---|
| 0 (kickoff) | Sat 18:00 | Sat 23:30 | Sun 00:00 | Sat 13:00 |
| 4 | Sat 22:00 | Sun 03:30 | Sun 04:00 | Sat 17:00 |
| 8 | Sun 02:00 | Sun 07:30 | Sun 08:00 | Sat 21:00 |
| 12 | Sun 06:00 | Sun 11:30 | Sun 12:00 | Sun 01:00 |
| 16 | Sun 10:00 | Sun 15:30 | Sun 16:00 | Sun 05:00 |
| 20 | Sun 14:00 | Sun 19:30 | Sun 20:00 | Sun 09:00 |
| 24 (deadline) | Sun 18:00 | Sun 23:30 | Mon 00:00 | Sun 13:00 |

**The shape of the day:** kickoff is midnight in South Asia but early afternoon for Logan. Logan is freshest in H0–H11, while India/Bangladesh is at night, so the modelling core is front-loaded onto him. When Logan sleeps (H11–H17), India and Bangladesh are in their daytime and take over baselines, UI and integration. Everyone is awake together for H0–H2 and H17–H24.

## Sleep rota (at least two people online at all times)

| Member | Sleeps (H) | Local time | Online with |
|---|---|---|---|
| Rudra | H2–H7 | IST 01:30–06:30 | — |
| Sashreek | H3–H8 | IST 02:30–07:30 | — |
| Prithwijit | H7–H12 | BST 07:00–12:00 | — |
| Logan | H11–H17 | ET 00:00–06:00 | — |

| Window | Awake |
|---|---|
| H0–H2 | all four |
| H2–H3 | Sashreek, Logan, Prithwijit |
| H3–H7 | **Logan + Prithwijit** (model ↔ integration pair) |
| H7–H8 | Logan, Rudra |
| H8–H11 | Sashreek, Logan, Rudra — **Logan hands off before sleeping** |
| H11–H12 | Sashreek, Rudra |
| H12–H17 | Sashreek, Rudra, Prithwijit |
| H17–H24 | all four |

**Logan's hand-off at H11** (written in the build repo issue before he sleeps): optimizer pushed and working, a short note on how to run it, the baseline spec, known issues.

## Plan
| Hours | Milestone | Sashreek | Logan | Prithwijit | Rudra | Exit criterion |
|---|---|---|---|---|---|---|
| 0–1 | **H0 Kickoff** | Science fit of phrase; call decision | Method fit | Run `create_build_repo.sh`; skeleton | Streamlit shell | One-sentence problem; fresh repo exists |
| 1–2 | **H1 Feasibility gate** | Data/region check | Fields & missingness | Ingestion + schema, one sample end-to-end | App shell in parallel | Decision log: dataset, observable, region, window |
| 2–4 | **H2 Data + baseline map** | Physical sanity checks (sleeps at H3) | Grid + IDW baseline | Normalize data, stable interface | *asleep H2–H7* | Station map + first field |
| 4–6 | **H4 Reconstruction** | *asleep H3–H8* | IDW + GPR | Model interface, first full run | *asleep* | End-to-end reconstruction |
| 6–8 | **H6 Uncertainty** | *asleep* | Predictive variance, blind-spot score | Save run results (sleeps at H7) | Layer toggles + legends (from H7) | Estimate / coverage / uncertainty toggles |
| 8–10 | **H8 Masking experiment** | Pick test case; interpret uncertainty map | Masking + holdout splits + metrics | *asleep H7–H12* | Station-mask controls | Reproducible sparse experiment |
| 10–12 | **H10 Optimizer** | Sanity-check geography | Greedy placement → **hand-off at H11** | *asleep* | Show proposed sites | k candidate sites |
| 12–14 | **H12 Baselines** | Random + farthest-point baselines (from Logan's spec) | *asleep H11–H17* | Experiment runner, run all policies | Comparison charts | Optimizer vs baselines table |
| 14–16 | **H14 Audit** | Physics audit, failure cases | *asleep* | Robustness checks, logs | UI workflow test | Benchmark + limits draft |
| 16–18 | **H16 Polish** | Limitations + related work | Leakage + calibration audit (from H17) | Stabilize backend | Polish layout/states | Clean-start run works; audit done |
| 18–20 | **H18 README** | Science section | Methods/results | Pinned deps, clean clone | Screenshots | README + reproducible command |
| 20–22 | **H20 Demo** | Science answers | Stats answers | Architecture/results | UI walkthrough | Script + backup recording |
| 22–23 | **H22 Freeze** | Claims check | Rerun benchmark | Clean-clone test | UI regression | Release candidate |
| 23–24 | **H23 Submit** | Final science check | Final results check | Upload video + form | Final UI check | Submission confirmed |

**Time discipline:** no valid real dataset by hour 2 → switch to the labelled synthetic benchmark or a public gridded product. A working, honest bounded experiment beats a half-built platform.

## Demo script (2–3 min)
| Time | Beat |
|---|---|
| 0:00–0:20 | "A map can look complete even when the observations do not constrain it." |
| 0:20–0:45 | Region, dataset, stations, observable |
| 0:45–1:15 | Hide stations; reconstruction + blind-spot layer change |
| 1:15–1:45 | Run optimizer; recommended sites |
| 1:45–2:15 | Optimizer vs random/uniform — real numbers |
| 2:15–2:40 | Who else works on this, the narrow gap, limitations, next step |

## Communication
- Channel: (fill) · Screen share: (fill) · Check-ins: every 2 hours at milestone boundaries.
- Sleep rota: see the table at the top. Before sleeping, post what you finished and what is next in the team channel.
