# Data access & rehearsal

Rule of thumb: use the first source we can access **and** interpret reliably. Start with a gridded product, add station-level data if feasible.

| Source | What | Access needs | Rehearsal result (who / date / file opened?) |
|---|---|---|---|
| NASA CDDIS IONEX archive | IGS GIM VTEC grids | Earthdata login | |
| NASA CDDIS daily GNSS | 30 s RINEX obs | Earthdata login, RINEX parser | |
| IGS Data / Products | Station network, ROTI products | | |
| Madrigal | TEC and other geospace data, Python API | Free registration fields | Sashreek / 12 Dec 2026 / yes: `gps241227g.002.hdf5` opened with h5py, see below |
| NASA Open Data (rapid iono) | Metadata/coverage | | |

## Madrigal files for the event day (27 Dec 2024)

Experiment: *World-wide TEC from GPS/GLONASS: 2024-12-27 00:00:00 to 2024-12-28 00:00:00* (PI: Anthea Coster, MIT Haystack).
Files go in `data/raw/` (git-ignored, never committed).

| File | What | Use |
|---|---|---|
| `gps241227g.002.hdf5` | TEC binned 1° × 1° × 5 min, final | Main observable (required) |
| `site_20241227.001.h5` | Receiver sites used that day | Real station map |
| `roti_362_2024.h5` | Calculated ROTI, final | Bubble-overlay check. Units are **TECU/s**, so multiply by 60 before comparing with the 0.25 TECU/min threshold |
| `los_20241227.001.h5` | Line-of-sight TEC | Not used (many GB) |

The 21 LT slice (00:00 UTC 28 Dec) uses the last 5-min bin of the 27 Dec file (23:55–24:00 UTC), so no second day's file is needed.

### Rehearsal result (12 Dec 2026): go

Opened with `h5py` (no special parser needed). Main array: `Data/Array Layout/2D Parameters/tec`, shape (180 lat, 360 lon, 288 times), plus `dtec` (error). Axes: `gdlat` −90…89, `glon` −180…179, `timestamps` = start of each 5-min bin (00:00 … 23:55 UTC). Empty bins are NaN.

Brazil box (lat −35° to +12°, lon −75° to −30°) = 48 × 46 = 2208 cells:

| Slice | Filled cells | VTEC in box (TECU) | Median `dtec` |
|---|---|---|---|
| 17:00 UTC (~14 LT) | 1252 (57%); 1776 with a ±15 min window | 30–95, median 65, 5–95% range 58–71 | 0.92 |
| 23:55 UTC (~21 LT) | 1372 (62%); 1724 with a ±15 min window | 0.3–121, median 33, 5–95% range 6–66 | 1.24 |
| India box at 08:40 UTC (~14 LT) | 175 of 1296 (14%) | — | — |

- Every full hour of the day has 1150–1430 filled Brazil cells, so coverage is stable.
- Gaps are mostly the open Atlantic east of −40° and parts of the Amazon. 196 receivers in the site list fall inside the box, concentrated in south-east Brazil and Argentina.
- The 21 LT slice shows the structure we want to reconstruct: a trough under 10 TECU along the dip equator and a southern crest of 70–90 TECU near 15–22°S, 40–50°W. The 14 LT slice is nearly flat (most cells within 58–71 TECU), so a constant-mean predictor would already score well on it.
- India coverage in this product is poor, which supports keeping India as an illustration only.

Figure: [`docs/figures/data-rehearsal-27dec2024.png`](figures/data-rehearsal-27dec2024.png)

### Citation (as given by Madrigal)

> Anthea Coster, MIT/Haystack Observatory. (2024) Data from the CEDAR Madrigal database. Available from https://w3id.org/cedar?experiment_list=experiments4/2024/gps/27dec24&file_list=gps241227g.002.hdf5

The experiment page asks users to contact the PI before using the data. That matters for publication rather than a hackathon demo. We credit the dataset in the build README and can send a courtesy note after the event.

## Parsers to test
- IONEX reader (e.g. an existing Python package) — confirm it opens a sample file.
- RINEX reader (e.g. `georinex`) — only if station-level route is chosen.

## Fallback
Synthetic benchmark: smooth EIA-like field + noise sampled at real station coordinates. **Always labelled synthetic** in UI, README and demo.

## Earthdata / registrations
| Member | Account ready? |
|---|---|
| Sashreek | |
| Logan | |
| Prithwijit | |
| Rudra | |
