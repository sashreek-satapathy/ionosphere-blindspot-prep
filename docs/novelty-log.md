# Novelty / prior-art search log

Owner: all (Sashreek coordinates). Log every search, even empty ones.

## Search terms to run
- "optimal GNSS ionospheric station placement"
- "ionospheric observability"
- "ROTI network design"
- "GNSS sensor placement ionosphere"
- "Gaussian process TEC interpolation uncertainty"
- region-specific monitoring studies for the chosen region

## Log

| Date | Who | Where | Query / resource | What it already does | Overlap with us |
|---|---|---|---|---|---|
| 12 Dec | Sashreek | Space Weather (AGU) | **Wang et al. 2022**, "Ground GNSS Station Selection to Generate the Global Ionosphere Maps Using the Information Content" https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2020SW002675 | Selects stations **iteratively, one with maximum information content per step**, until 95 % of total information is covered, for global maps | **High (method).** Our greedy variance reduction is the same family. We must cite it and must not claim the greedy idea is new |
| 12 Dec | Sashreek | Radio Science (AGU) | **Dashora et al. 2022**, "Designing an Optimal GNSS Receiver Network for Space Weather Studies Using Unsupervised Machine Learning Algorithm" https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2022RS007548 | Designs a receiver network **over the Indian region**, aiming to capture EIA structure, with simulation and clustering | **High (region + goal) for India.** Strong reason to keep India as illustration only and benchmark on Brazil |
| 12 Dec | Sashreek | Springer (Acta Geod. Geophys.) | GP-based real-time regional TEC maps from sparse stations https://link.springer.com/article/10.1007/s40328-021-00368-y ; Ackermann et al. 2011 compared GP vs neural nets over South Africa | GP interpolation of TEC from sparse stations | Medium. GP mapping itself is not new |
| 12 Dec | Sashreek | arXiv 2503.06144 | VTEC estimates with uncertainty https://arxiv.org/html/2503.06144v1 | Uncertainty-aware VTEC (not GP) | Low–medium |
| 12 Dec | Sashreek | arXiv 1909.05213; INPE TECMAP (Takahashi et al. 2016) | Near-real-time VTEC maps for Latin America https://arxiv.org/pdf/1909.05213 | Operational/regional South American VTEC maps; reports RMS < 1 TECU vs independent slant TEC | Medium: South American mapping exists. Useful comparison context |
| 12 Dec | Sashreek | Adv. Space Res. 2019 (via search) | Evaluation of ionospheric models for Central & South America | States the IGS network in Central/South America is **sparse** | Supports "why it matters" |
| 12 Dec | Sashreek | GitHub | `sgp-tools` https://github.com/itskalvik/sgp-tools | Generic GP sensor placement (greedy MI, SGP, Bayesian opt.); nothing ionosphere-specific | Low (generic tool). Shows placement methods are standard |
| 12 Dec | Sashreek | arXiv 2211.10381 | Environmental sensor placement with ConvGNPs https://arxiv.org/pdf/2211.10381 | DeltaVar: greedy decrease in average marginal variance (environmental data) | Method precedent for our objective |
| | | NASA CCMC ITMAP | https://ccmc.gsfc.nasa.gov/tools/ITMAP/ | Model assessment vs many observations | Context; not placement |
| | | JPL GIM / GAIM | https://www.jpl.nasa.gov/go/iono/ | Global TEC maps, assimilative modelling | Context |
| | | IGS products | https://igs.org/products/ | Combined VTEC maps, ROTI products | Context |
| | | USU-GAIM | https://ccmc.gsfc.nasa.gov/models/USU-GAIM~2.4.3/ | Physics-based assimilation | Context |
| | | WBMOD | https://ccmc.gsfc.nasa.gov/models/WBMOD~17/ | Irregularity/scintillation climatology | Context |

Still to search (teammates, 2 each): "ionospheric observability", "ROTI network design", "TEC map holdout validation station removal", "low-cost GNSS receiver deployment ionosphere Africa/Brazil".

## Conclusion (draft, 12 Dec)

**Not new, and we say so:** GP mapping of TEC; greedy station selection by information content (Wang 2022); designing receiver networks for the Indian EIA region (Dashora 2022).

**Residual gap we can defend (if the benchmark works):** an open, reproducible **holdout benchmark** for a low-latitude region that (1) uses a *binned, non-interpolated* product so "observed vs not observed" is honest, (2) shows the uncertainty map alongside the estimate, and (3) **tests** whether variance-reduction placement beats random and evenly spaced placement on withheld real observations, with every setting reported. The prior work above designs or selects networks; we found none that publishes this kind of withheld-data comparison against simple baselines for the Brazilian sector. This is a narrow claim and still needs teammates' searches.

**Demo wording:** "Station selection by information content (Wang et al. 2022) and network design for India (Dashora et al. 2022) already exist. We built a small, open test of whether that kind of placement actually beats simple baselines on held-out real data in the Brazilian sector, and where it fails."
