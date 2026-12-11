# Shared vocabulary

| Term | Meaning | What we may say |
|---|---|---|
| **TEC / VTEC** | Electron content integrated along a signal path / mapped to vertical. Unit: TECU (10¹⁶ el/m²). | We estimate/visualize TEC-related structure. |
| **ROT** | Rate of TEC: `[TEC(t+Δt) − TEC(t)] / Δt` | |
| **ROTI** | Std of ROT over a window: `√(mean(ROT²) − mean(ROT)²)` | Irregularity proxy only; not S4 or σφ. |
| **S4** | Amplitude scintillation index (high-rate amplitude data). | Never claimed without proper data. |
| **σφ** | Phase scintillation index (high-rate carrier phase). | Never claimed from low-rate TEC. |
| **GIM** | Global Ionospheric Map (gridded VTEC). | Context/reference, not independent truth. |
| **EIA** | Equatorial ionization anomaly — density crests either side of the magnetic equator. | |
| **EPB** | Equatorial plasma bubble — post-sunset depletion. | |
| **Station** | Existing GNSS receiver site with observations. | |
| **Candidate site** | Possible location for a new observation. | |
| **Holdout** | Observations hidden from fitting, used only for evaluation. | |
| **Uncertainty** | Predictive std (GPR) or ensemble spread. | |
| **Blind-spot score** | Our combined poorly-constrained score per grid cell. | Defined in `method-spec.md`. |
