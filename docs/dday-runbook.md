# D-Day runbook (24 hours)

Times in Bangladesh time (UTC+6), counted from kickoff (00:00 Sun 13 Dec BST = 06:00 Sat 12 Dec AoE). Every row is an issue in the build repo (see `plan/build_issues.json`).

| Hours | Milestone | Sashreek | Logan | Prithwijit | Rudra | Exit criterion |
|---|---|---|---|---|---|---|
| 0–1 | **H0 Kickoff** | Science fit of phrase; call decision | Method fit | Run `create_build_repo.sh`; skeleton | Streamlit shell | One-sentence problem; fresh repo exists |
| 1–2 | **H1 Feasibility gate** | Data/region check | Fields & missingness | Ingestion + schema, one sample end-to-end | App shell in parallel | Decision log: dataset, observable, region, window |
| 2–4 | **H2 Data + baseline map** | Physical sanity checks | Grid + baseline | Normalize data, stable interface | Station map | Station map + first field |
| 4–6 | **H4 Reconstruction** | Spatial scales/coords | IDW + GPR | Model interface, first full run | Model → map layers | End-to-end reconstruction |
| 6–8 | **H6 Uncertainty** | Interpret plausibility | Predictive variance | Save run results | Layer toggles + legends | Estimate / coverage / uncertainty toggles |
| 8–10 | **H8 Masking experiment** | Pick test case | Masking + metrics | Experiment runner + controls | Station-mask controls | Reproducible sparse experiment |
| 10–12 | **H10 Optimizer** | Sanity-check geography | Greedy variance reduction | Integrate optimizer | Show proposed sites | k candidate sites |
| 12–14 | **H12 Baselines** | Failure cases | Random + uniform | Run experiments, outputs | Comparison charts | Optimizer vs baselines table |
| 14–16 | **H14 Audit** | Physics audit | Leakage + calibration | Robustness checks, logs | UI workflow test | Defensible benchmark + limits |
| 16–18 | **H16 Polish** | Methods explainer | Methods explainer | Stabilize backend | Polish layout/states | Clean-start run works |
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
- Sleep rota: (fill — no one sleeps during H0–H2 or H20–H24).
