# Architecture & data contracts — owner: Prithwijit

Status: **DRAFT** · Closes issues labelled `area:platform` in the Prep milestone.

## Modules (build repo, written after kickoff)

```
data.py          ingest + normalize  -> observations table
preprocessing.py QC, masks, grid     -> clean table, coverage mask
model.py         fit/predict         -> mean grid, std grid
placement.py     policies            -> ordered candidate sites
evaluation.py    holdout benchmark   -> metrics table
run_experiment.py  one command: all of the above -> results/<run_id>/
app.py           Streamlit UI reading the same functions
```

## Data contracts

**Observations table** (pandas / parquet)
| column | type | notes |
|---|---|---|
| station_id | str | |
| lat, lon | float | WGS84 degrees |
| timestamp | datetime64[ns, UTC] | |
| observable | str | `vtec` or `roti` |
| value | float | TECU or TECU/min |
| quality_flag | int | 0 = good |
| source | str | provenance |

**Grid result** — `xarray.Dataset` with dims (lat, lon), vars `mean`, `std`, `blindspot`, `coverage`.

**Model interface**
```python
class Reconstructor(Protocol):
    def fit(self, obs: pd.DataFrame) -> "Reconstructor": ...
    def predict(self, lat: np.ndarray, lon: np.ndarray) -> tuple[np.ndarray, np.ndarray]: ...  # mean, std
```

**Placement interface**
```python
def select_sites(model, candidates: pd.DataFrame, k: int, seed: int) -> pd.DataFrame  # ordered
```

**Run output** — `results/<run_id>/config.json`, `metrics.csv`, `selected_sites.csv`, `figures/`.

## Runbook
- Environment: Python 3.11+, `requirements.txt` pinned at kickoff.
- One command: `python run_experiment.py --config configs/default.yaml`
- Offline fallback: small bundled example dataset (clearly labelled) + synthetic generator.
- Deploy only if stable (Streamlit Community Cloud); local demo + recording is the fallback.
