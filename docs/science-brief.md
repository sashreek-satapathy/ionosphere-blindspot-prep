# Science brief — owner: Sashreek

Status: **v2 (11 Dec)**: magnetic equator computed from IGRF, quiet day chosen from GFZ Kp, ROTI and drift values checked against literature. Covers issues #12 #13 #14 #15. Items still marked **[verify]** are checked on our own data in hour 1–2. **12 Dec:** daytime and evening VTEC ranges checked on the Madrigal file for 27 Dec 2024 (see `docs/data-access.md`).

---

## 1. Observable (#13)

**Decision (proposed): primary observable = VTEC (TECU), from a gridded, receiver-binned product.** ROTI is optional. Madrigal publishes a daily ROTI file for the event day (`roti_362_2024.h5`, in TECU/s, so multiply by 60 for TECU/min), which means no RINEX processing is needed if we use it.

| Field | Value |
|---|---|
| Observable | Vertical Total Electron Content (VTEC) |
| Unit | TECU = 10¹⁶ electrons/m² |
| Primary source | Madrigal (MIT Haystack) GNSS TEC: 1° × 1° bins, 5-minute cadence, HDF5, from 2000 onward |
| Context source | IGS GIM (IONEX, 2.5° lat × 5° lon, CDDIS) — context only, not ground truth |
| Optional station source | RBMC (IBGE, Brazil), ~146 stations, 15 s RINEX 2/3 (Hatanaka) and 1 s RINEX 3 since 2020 |
| Why VTEC first | It is what gridded products give directly; no receiver-bias or cycle-slip processing needed during the 24 h |

**Why the Madrigal product fits our idea especially well:** it is *binned, not interpolated*. A bin is either filled by real observations or empty. That gives us a natural, honest observability mask, and real filled bins we can hide and try to reconstruct.

### What VTEC physically represents
VTEC is the total number of free electrons in a 1 m² column from the ground to GNSS orbit, mapped to the vertical with a thin-shell assumption (typically at ~350–450 km). It is dominated by the F-region peak. At low latitudes it shows:

- **Background structure** (what we reconstruct): the equatorial ionization anomaly (EIA) — two crests either side of the magnetic equator, formed by the daytime fountain effect (E×B uplift, then diffusion along field lines). Scales: hundreds to thousands of km, hours.
- **Small-scale irregularities** (what we do *not* resolve): post-sunset equatorial plasma bubbles and their sub-km to tens-of-km structure. These cause scintillation. A 1° × 1° / 5-min grid smooths them out; at best we see larger depletions.

**One-line answer for judges:** *"Our map shows where the column electron content is known, and where it's a guess. It does not measure scintillation."*

---

## 2. Study region and event window (#12)

### Recommendation

| Field | Primary: **Brazilian / South American sector** | Fallback / story: **Indian sector** |
|---|---|---|
| Bounds (geographic) | lat −35° to **+12°**, lon −75° to −30° (north edge raised so the dip equator stays inside the box) | lat 0° to +35°, lon 65° to 100° |
| Magnetic (dip) equator, IGRF, 27 Dec 2024, 350 km | Strongly tilted: **+8.9° at 30°W, +3.3° at 44°W, 0° at 50°W, −5.8° at 60°W, −10.9° at 75°W**. It now lies *north* of the geographic equator over NE Brazil | Almost flat: **~6.7–7.1°N** from 65°E to 100°E |
| EIA crest (~15° from dip equator) | Southern crest roughly 10–25°S depending on longitude (SE Brazil, São Paulo region) | Northern crest ~20–25°N (central/northern India, Bangladesh) |
| Station density | High: RBMC (~146) + other South American networks | Low in public archives — itself a blind spot |
| Holdout experiment possible? | **Yes** — enough filled bins to hide some and still have truth | Weak — too few observations to validate |
| Plasma-bubble season | Sep–Mar, strongest around Dec–Jan | Equinox months |

**Why Brazil for the benchmark:** a holdout test needs dense real observations to hide and recover. Brazil has one of the densest public low-latitude GNSS networks, it straddles the magnetic equator *and* the southern EIA crest, and December is its plasma-bubble season. It also has the South Atlantic Magnetic Anomaly and a strongly tilted magnetic equator, so geographic ≠ magnetic latitude is visible on the map.

**Why mention the Indian sector:** it is where our team lives, it sits under the northern EIA crest, and its public coverage is sparse. That makes it the motivating "real blind spot". We demonstrate and validate on Brazil, then *show* the blind-spot map for India as an application, without claiming validated accuracy there.

### Time window
- **Primary: 27 Dec 2024.** Max 3-hourly Kp 1.3, Ap 2, and the day before was the quietest of the month (max Kp 0.3, Ap 1). F10.7 = 258.5 s.f.u., so solar activity is very high and the EIA should be strong. Source: GFZ Potsdam definitive Kp.
- **Backup: 28 Dec 2024** (max Kp 1.3, Ap 3, F10.7 260.3). Other quiet days (max Kp ≤ 2): 4, 7, 11, 13, 25, 26, 29 Dec.
- Avoid 17 Dec (max Kp 5.3, Ap 28) as a "quiet" case.
- Analyse two slices (Brazil, LT ≈ UTC − 3 at 45°W):
  - **14:00 LT = 27 Dec 17:00 UTC**: strong EIA, smooth large-scale structure.
  - **21:00 LT = 28 Dec 00:00 UTC**: post-sunset, plasma-bubble time.
- India illustration slice: 14:00 LT ≈ 27 Dec 08:40 UTC at 80°E.
- **Optional stress test:** 10–11 May 2024 geomagnetic superstorm. Only if the quiet-day pipeline works first.

### Magnetic coordinates
Draw the dip equator (inclination = 0) from IGRF for the chosen date at 350 km; the values above were computed with the `ppigrf` package (IGRF-14). For the magnetic latitude of each cell use **dip latitude** from the same IGRF field, tan(dip lat) = ½·tan(inclination), or MODIP if needed. We do **not** use apexpy: it fails to install on macOS (tested 12 Dec with Python 3.11 and 3.15). Document the `ppigrf` version. Note: geographic declination is about −21° over eastern Brazil and about −1° over India.

---

## 3. Physical assumptions and plausible ranges (#14)

These are starting values. We re-estimate the spatial scales from the data (empirical variogram) in hour 2.

| Quantity | Plausible range | QA flag if | Notes |
|---|---|---|---|
| VTEC, daytime, low latitude, solar max | ~20–120 TECU; EIA crest can exceed 100 | < 0 or > 200 TECU | 2024–25 is near solar-cycle-25 maximum, so values are high. **Checked 12 Dec:** 30–95 TECU in the Brazil box at 17:00 UTC 27 Dec 2024, median 65, and a fairly flat field (5–95% range 58–71) |
| VTEC, night | ~2–40 TECU late at night; early evening (~21 LT) still up to ~120 TECU | < 0 | Post-sunset depletions can drop several to tens of TECU locally. **Checked 12 Dec** at 23:55 UTC: 0.3–121 TECU, median 33, a trough under 10 TECU along the dip equator and a southern crest of 70–90 TECU near 15–22°S |
| Spatial correlation length (GPR length-scale bounds) | **200–2000 km**; shorter in latitude than longitude | fitted value at a bound | Low-latitude VTEC is anisotropic and non-stationary near the EIA. Use separate lat/lon length scales **[estimate from variogram]** |
| Temporal scale, background | hours (EIA builds ~10–14 LT) | — | A 5-min slice can be treated as a snapshot |
| Bubble zonal drift (Brazil) | ~50–200 m/s eastward: ~200 m/s near the dip equator, ~50 m/s at low latitudes; ~150 m/s early in the night falling to ~60 m/s later (~10 m/s per hour) | westward drift | Can reverse westward during storms. Higher at solar maximum. A bubble crosses a 1° cell (~110 km) in roughly 10–30 min |
| ROTI (if used) | < 0.25 TECU/min: no fluctuation · 0.25–0.5 weak · 0.5–1 moderate · ≥ 1 strong. **ROTI ≥ 0.25 TECU/min** is the common indicator of possible bubbles / spread-F | negative | Depends on sampling rate (30 s cannot see Fresnel-scale structure) and window; not equal to S4. **Checked 12 Dec** on Madrigal's ROTI file: Brazil daytime 2–6% of points ≥ 0.25 TECU/min, 23 UTC 43%, so the showcase evening has real irregularities. Values above ~10 TECU/min look like cycle slips |
| Thin-shell height | 350–450 km | — | Fixed by the data product; state it |

**Assumptions we make and say out loud**
1. A 2-D thin-shell VTEC field is a fair description at our 1° × 1° scale.
2. Within one 5-min slice the field is static.
3. The gridded product's bins are noisy measurements of the true field (we model noise with a white-noise term).
4. Separate latitude and longitude length scales are enough. We do *not* model non-stationarity across the EIA. This is a known limitation.

---

## 4. Physics notes

- Ionosphere: ionized upper atmosphere, ~60 km to >1,000 km. The F region (~150–500 km) holds most electrons and matters most for GNSS.
- EIA: daytime eastward electric field → upward E×B drift at the magnetic equator → plasma diffuses down field lines → crests at ~±15° magnetic latitude, trough at the equator.
- Pre-reversal enhancement after sunset → rapid uplift → Rayleigh–Taylor instability → equatorial plasma bubbles → scintillation.
- TEC/VTEC, ROTI, S4, σφ are **not interchangeable** (see `glossary.md`).

---

## 5. "Cannot claim" list (#15)

1. We do **not** measure or estimate S4 or σφ. Our data are low-rate VTEC.
2. ROTI, if used, is an irregularity *proxy*, not scintillation.
3. We are **not** a global, real-time or forecast ionosphere model.
4. **Not** for aviation, navigation integrity or any safety decision.
5. IGS GIMs are context, **not** independent ground truth (they share input stations).
6. No "first" or "only" claims unless `novelty-log.md` supports them.
7. Results hold for **our region, date and data product**; we do not claim they generalise.
8. Indian-sector maps are illustrations, **not** validated results.
9. No quantum-computing advantage claims.
10. No improvement percentage before the benchmark has actually run.

---

## 6. Prepared answers (#15)

**What is ionospheric scintillation?**
Rapid fluctuations in the amplitude (S4) and phase (σφ) of a radio signal after it passes through small-scale electron-density irregularities in the ionosphere. Near the magnetic equator these come mostly from post-sunset plasma bubbles. Measuring it needs high-rate receivers (typically 50 Hz). Our ordinary low-rate data cannot measure it.

**What does our map actually measure?**
Vertical TEC: the column electron content above each point, binned at 1° × 1° every 5 minutes. Our contribution is a second layer showing **how well each point is constrained by real observations**, and where one more receiver would help most.

**Is the model just interpolating, or making a meaningful inference?**
The estimate itself *is* an interpolation, and we say so. The inference is in the uncertainty. A Gaussian process gives each point a predictive variance based on how far it is from data and how quickly VTEC varies with distance. We test that inference honestly: hide real observations, check whether the errors are as large as the model said, and check whether the sites the model picks actually reduce error more than random or evenly spaced sites.

**Why low latitudes?**
They have the strongest TEC gradients (EIA) and most plasma bubbles, and many low-latitude regions have the fewest public receivers. That is exactly where a smooth map can hide that it is guessing.

---

## Sources
- Magnetic equator: computed with IGRF via the `ppigrf` Python package (27 Dec 2024, 0 and 350 km).
- Kp / Ap / F10.7: GFZ Potsdam, https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt (definitive values).
- ROTI categories and the 0.25 TECU/min indicator: https://f1000research.com/articles/12-44 · https://www.frontiersin.org/journals/astronomy-and-space-sciences/articles/10.3389/fspas.2023.1125950/pdf
- Bubble zonal drift over Brazil: https://frontiersin.org/articles/10.3389/fspas.2023.1252511/pdf · https://doaj.org/article/b76b5797ab7041b18b0d2cf103acb49f
- Madrigal GNSS TEC product (1° × 1° bins, 5-min): https://www.haystack.mit.edu/geospace/geospace-projects/using-gnss-to-measure-ionospheric-tec · https://indico.ictp.it/event/9831/session/48/contribution/183/material/slides/2.pdf
- RBMC (IBGE): https://www.ibge.gov.br/en/geosciences/geodetic-positioning/geodetic-networks/20079-brazilian-network-for-continuous-monitoring-gnss-systems.html
- Anisotropic / non-stationary VTEC correlation in kriging: https://angeo.copernicus.org/articles/33/1071/2015/angeo-33-1071-2015.pdf
- ROTI vs S4 and ROTI limits: https://doi.org/10.1029/2018JA026353 · https://doi.org/10.1029/2021RS007420
- Data use: Madrigal TEC requires an acknowledgement in any publication; add it to the build README.
