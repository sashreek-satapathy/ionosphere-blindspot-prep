# IONOSPHERE BLINDSPOT

> Blind Spot Hackathon 2026 · Kickoff phrase: **"(paste phrase here)"**
> Research prototype — not for navigation, aviation or safety use.

**Problem (one sentence):** _(frozen in hour 0)_

**How it connects to the kickoff phrase:** _(one paragraph)_

## Progress

<!-- PROGRESS:START -->
_Filled automatically from issues._
<!-- PROGRESS:END -->

## 1. Why does this matter?

## 2. Who else is working on it?

| Work | What it already does | What we test that it doesn't, in this form |
|---|---|---|
| NASA CCMC ITMAP | | |
| JPL GIM / GAIM | | |
| IGS ionosphere products | | |
| USU-GAIM | | |
| WBMOD | | |

## 3. Why is 24 hours enough?

## Demo

- Video (2–3 min): _link_
- Live app: _link or "run locally"_

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_experiment.py --config configs/default.yaml   # reproduces the benchmark
streamlit run app.py                                    # opens the app
```

## Data and provenance

| Dataset | Source / URL | Observable | Region | Time window | Real or synthetic |
|---|---|---|---|---|---|
| Madrigal GNSS TEC, binned 1° × 1° × 5 min (`gps241227g.002.hdf5`) | CEDAR Madrigal, MIT Haystack | VTEC (TECU) | Brazil, lat −35° to +12°, lon −75° to −30° | 27 Dec 2024, 17:00 and 23:55 UTC | Real |

Data citation: Anthea Coster, MIT/Haystack Observatory. (2024) Data from the CEDAR Madrigal database. Available from https://w3id.org/cedar?experiment_list=experiments4/2024/gps/27dec24&file_list=gps241227g.002.hdf5

## Method

- Reconstruction:
- Uncertainty:
- Blind-spot score:
- Placement policy:
- Baselines:
- Evaluation protocol (splits, seeds, removal levels):

## Results

_Only numbers produced by `run_experiment.py`. Run id and config are listed for each._

| Policy | MAE | RMSE | 1σ coverage | Runs |
|---|---|---|---|---|

## Limitations

- Not S4 / σφ; TEC-related observability only (ROTI as a proxy if used).
- Region- and event-specific; not a global or real-time product.

## Team

| Member | Role |
|---|---|
| Sashreek Satapathy | Coordinator · physical modelling |
| Logan | Statistical modelling & optimization |
| Prithwijit | Technical lead & integration |
| Rudra Jadhav | Geospatial + UI |

## AI tools used

_The rules ask every team to say which AI tools were used and how. List each tool and what it was used for._

| Tool | Used for |
|---|---|

## Pre-existing code declaration

Written before kickoff and **not** part of the scored project:

- Repository tooling only: issue templates, PR template, `.github/workflows/progress.yml` and `scripts/update_progress.py` (progress tracking for our issue board).
- Planning documents (research notes, specs) were prepared privately and are not code.

All project code in this repository was written after kickoff; see the commit history.
