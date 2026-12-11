# Kickoff phrase adaptation (hour 0–1)

The phrase is revealed by email and Discord at kickoff. The project must connect to it "in some way". Goal: the **narrowest meaningful connection** — keep the core (sparse observations → uncertainty → next measurement), change the framing.

## 15-minute protocol
1. **(0–5 min)** Everyone reads the phrase and writes 3 interpretations in the team channel.
2. **(5–10 min)** Score each against the lenses below (1–3 each).
3. **(10–15 min)** Sashreek (coordinator) calls the decision; write the one-sentence problem in `decision-log.md` and in the build repo issue *"Freeze problem statement"*.

## Lenses
| Lens | Question |
|---|---|
| Blind spots / unseen | Does the phrase map to "where we can't see / don't know"? |
| Measurement / sensing | Does it map to "where to look next"? |
| Uncertainty / trust | Does it map to "how confident can we be"? |
| Scarcity / neglect | Does it map to under-served regions with few receivers? |
| Time / change | Does it map to fast changes the network misses (temporal gaps)? |
| People / users | Does it map to a specific user group (field campaigns, educators)? |

## Pre-mapped pivots
| If the phrase is about… | Framing change | Code impact |
|---|---|---|
| hidden / invisible / blind | Lead with the blind-spot layer | none |
| decisions / choices / budget | Lead with the optimizer and budget k | none |
| trust / truth / confidence | Lead with calibration and "a smooth map can lie" | add calibration plot |
| time / speed / change | Temporal blind spots: masking time windows instead of stations | masking on time axis |
| the underserved / forgotten | Region choice: least-instrumented low-latitude region | data choice |
| something unrelated | Use the go/no-go gate in `dday-runbook.md`; pivot if forced | possibly large |

## Go / no-go (by hour 2)
Proceed only if: (1) phrase connects naturally, (2) one dataset or benchmark is available, (3) a residual gap survives prior-art check, (4) we can name a test that would falsify our claim.
