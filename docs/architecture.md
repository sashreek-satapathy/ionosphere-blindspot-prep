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

## Tested environment (12 Dec, Sashreek's Mac: Apple M4, macOS)

Python **3.11.14** — all installed from ready-made packages:

| Package | Version | | Package | Version |
|---|---|---|---|---|
| numpy | 2.4.6 | | pyproj | 3.7.2 |
| pandas | 3.1.2 | | plotly | 7.2.0 |
| xarray | 2026.9.0 | | streamlit | 1.68.0 |
| netCDF4 | 1.7.5.1.post1 | | matplotlib | 3.11.2 |
| h5py | 3.16.0 | | ppigrf | 2.2.0 |
| scipy | 1.17.1 | | geopandas | 1.2.1 |
| scikit-learn | 1.9.1 | | apexpy | **fails to build: dropped** |

- Python 3.15 is too new: apexpy fails there too, so use **3.11** for the project.
- Timing at planned size (2,208-cell grid, ~1,000 observations): GPR fit 3.5 s, prediction 0.02 s, greedy k = 10 placement 14 s.
- Each teammate: install the same list and add your OS and result below.

| Member | OS | Python | All imports OK? |
|---|---|---|---|
| Sashreek | macOS (M4) | 3.11.14 | Yes (without apexpy) |
| Logan | | | |
| Prithwijit | | | |
| Rudra | | | |

## Runbook
- Environment: Python 3.11+, `requirements.txt` pinned at kickoff.
- One command: `python run_experiment.py --config configs/default.yaml`
- Offline fallback: small bundled example dataset (clearly labelled) + synthetic generator.
- Deploy only if stable (Streamlit Community Cloud); local demo + recording is the fallback.
