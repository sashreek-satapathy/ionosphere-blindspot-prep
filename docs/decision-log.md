# Decision log

Newest first. One row per frozen decision.

| Date (UTC) | Decision | Options considered | Why | Owner |
|---|---|---|---|---|
| 2026-12-12 (proposed) | Data rehearsal passed. Showcase slice = 23:55 UTC 27 Dec (~21 LT; last bin of the day file, stands in for 00:00 UTC 28 Dec); 17:00 UTC kept as the smooth-field contrast | 17:00 UTC as the main slice | 1372 of 2208 Brazil cells filled at 23:55, with a strong trough and crest; the 14 LT field is nearly flat, so it cannot separate good methods from a constant mean | Sashreek |
| 2026-12-11 | Prep in a private repo; build in a fresh public repo after kickoff | Build everything early and declare it | Rules: only work done during the event is scored; hidden old code disqualifies | Sashreek |
| 2026-12-12 | Python 3.11; no apexpy (dip latitude from IGRF via ppigrf instead) | apexpy, ppigrf | apexpy fails to build on macOS with 3.11 and 3.15 | Sashreek |
| 2026-12-12 | Cite Wang 2022 and Dashora 2022; claim only the holdout benchmark | broader novelty claim | Both papers found in novelty search | Sashreek |
| 2026-12-11 | Event window: 27 Dec 2024 (backup 28 Dec); slices 17:00 UTC and 00:00 UTC next day | 9 quiet days in Dec 2024 | Max Kp 1.3 after the month's quietest day; F10.7 ~258 (strong EIA); December = Brazilian bubble season | Sashreek |
| 2026-12-11 (proposed) | Region: Brazilian/South American sector for the benchmark; Indian sector as illustration only | Indian, SE Asian, Brazilian, East African sectors | Dense public network allows a real holdout test; straddles dip equator and southern EIA crest; Dec is plasma-bubble season | Sashreek |
| 2026-12-11 (proposed) | Observable: VTEC from Madrigal 1°×1° 5-min binned TEC; ROTI optional | VTEC, ROTI | Binned (not interpolated) product gives an honest observability mask; no RINEX processing needed | Sashreek |
| | Main model: | IDW, GPR, kriging | | Logan |
| | Data source: | | | Prithwijit |
| | UI stack: | Streamlit + Plotly | | Rudra |
