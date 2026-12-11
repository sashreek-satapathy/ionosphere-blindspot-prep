# UI wireframe — owner: Rudra

Status: **DRAFT** · Closes issues labelled `area:ui` in the Prep milestone.

## Layout (Streamlit, standard components + Plotly)

```
┌──────────── Sidebar ────────────┐ ┌──────────────── Main ────────────────────────┐
│ Region / time window (select)   │ │ [Tabs] Map | Benchmark | About & Limits       │
│ Observable: VTEC / ROTI         │ │                                              │
│ Layer: Estimate / Uncertainty / │ │  Map: stations (●), masked stations (○),     │
│        Coverage / Blind-spot    │ │  field heatmap, suggested sites (★ 1..k)     │
│ Station mask: % removed slider  │ │                                              │
│   or multiselect stations       │ │  Scorecard: MAE / RMSE before vs after,      │
│ Budget k (1–10)                 │ │  % change vs random / uniform                │
│ Seed                            │ │                                              │
│ [Run placement] [Run benchmark] │ │  Benchmark: bar/box plot per policy, table   │
└─────────────────────────────────┘ └──────────────────────────────────────────────┘
```

## Map layers
| Layer | Colour scale | Legend text |
|---|---|---|
| Estimate | sequential (viridis) | VTEC (TECU) |
| Uncertainty | sequential (magma) | Predictive std (TECU) |
| Coverage | binary/greys | Distance to nearest station (km) |
| Blind-spot | sequential (reds) | Blind-spot score (0–1) |

Always show magnetic equator line and region box.

## States
- Loading spinner on fit/benchmark; cached results with `st.cache_data`.
- Clear error box for missing data / bad coordinates.
- Banner: "Research prototype — not for navigation or safety use." Banner when data is synthetic.

## Coordinate QA checklist
- [ ] lon in [−180, 180], lat in [−90, 90]
- [ ] Projection for distances (geodesic via pyproj)
- [ ] Magnetic coordinates source documented
