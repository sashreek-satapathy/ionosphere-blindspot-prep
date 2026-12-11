# Science brief — owner: Sashreek

Status: **DRAFT** · Closes issues labelled `area:science` in the Prep milestone.

## 1. Observable

- [ ] Primary observable chosen: **VTEC** (default) / ROTI-like index (only if station-level, quality-controlled time series exist)
- [ ] Units, cadence and source written down
- [ ] What it represents physically (background TEC structure vs. small-scale irregularity)

## 2. Study region and event window

| Field | Value |
|---|---|
| Region (geographic bounds) | |
| Region in magnetic coordinates (source / conversion) | |
| Magnetic equator position across the region | |
| Event / time window (UTC) | |
| Why this region (EIA crests, plasma bubbles, station sparsity) | |
| Station count in window | |

Candidate regions to evaluate: South / Southeast Asia (Indian sector, EIA crests), East Africa, South America (Brazilian sector). Choose by station availability first.

## 3. Physical assumptions and plausible ranges

| Quantity | Plausible range | Flag if |
|---|---|---|
| VTEC (TECU) | | |
| Spatial correlation length (km) | | |
| Temporal scale of change (min) | | |
| ROTI (TECU/min), if used | | |

## 4. Physics notes (keep short)

- Ionosphere: ionized upper atmosphere, ~60 km to >1,000 km; F region matters most for trans-ionospheric propagation.
- EIA: enhanced density crests either side of the magnetic equator; geographic ≠ magnetic equator.
- Post-sunset equatorial plasma bubbles → irregularities → GNSS tracking effects.
- TEC/VTEC, ROTI, S4, σφ are **not interchangeable** (see `glossary.md`).

## 5. "Cannot claim" list

1. We do not estimate S4 or σφ from ordinary low-rate TEC.
2. We are not a global or real-time ionosphere model.
3. Not for aviation, navigation integrity or safety decisions.
4. No "first ever" without evidence from `novelty-log.md`.
5. GIMs are context/reference, not independent ground truth.
6. No quantum advantage claims.

## 6. Prepared answers

- *What is ionospheric scintillation?*
- *What does our map actually measure?*
- *Is the model just interpolating, or making a meaningful inference?*
