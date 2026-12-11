# Data access & rehearsal

Rule of thumb: use the first source we can access **and** interpret reliably. Start with a gridded product, add station-level data if feasible.

| Source | What | Access needs | Rehearsal result (who / date / file opened?) |
|---|---|---|---|
| NASA CDDIS IONEX archive | IGS GIM VTEC grids | Earthdata login | |
| NASA CDDIS daily GNSS | 30 s RINEX obs | Earthdata login, RINEX parser | |
| IGS Data / Products | Station network, ROTI products | | |
| Madrigal | TEC and other geospace data, Python API | Free registration fields | |
| NASA Open Data (rapid iono) | Metadata/coverage | | |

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
