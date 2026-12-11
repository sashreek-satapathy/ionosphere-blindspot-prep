# Method specification — owner: Logan

Status: **DRAFT** · Closes issues labelled `area:method` in the Prep milestone.

## 1. Grid
- Resolution (deg): · Bounds: from `science-brief.md` · Cell count target: ≤ 2,500 (keeps GPR fast)

## 2. Reconstruction
| Model | Role | Settings |
|---|---|---|
| IDW | Baseline | power p = , neighbours = |
| GPR (scikit-learn) | Main model: mean + variance | kernel = (e.g. RBF(length) + WhiteKernel), length-scale bounds from science brief |
| Kriging (optional) | Cross-check | |

## 3. Uncertainty and blind-spot score
- Predictive std from GPR on the grid.
- Blind-spot score (proposal): `B = w1·norm(σ) + w2·norm(dist_to_nearest_station) + w3·missingness` — record final weights and why.
- Keep **data coverage** and **model confidence** as separate layers.

## 4. Placement optimizer (pseudocode)
```
candidates = valid candidate sites (land, constraints)
selected = []
for i in 1..k:
    for c in candidates \ selected:
        score[c] = Σ_grid var_before − Σ_grid var_after(add c)   # GP variance does not need y
    best = argmax score
    selected.append(best)
    update model with best (simulated observation from reference data)
return selected
```
Advanced (only if time): expected information gain / mutual information.

## 5. Baselines
1. No added stations (current network)
2. Random placement — ≥ 20 seeds
3. Uniform grid / farthest-point
4. Optional ablation: distance-only vs uncertainty-only greedy

## 6. Evaluation protocol
1. Spatially meaningful split: observed / tuning holdout / **final-test holdout** (blocked by region, not random points).
2. Fit on observed only.
3. Select k sites per policy using the tuning holdout or model variance only — **never the final-test set**.
4. Simulate acquisition from reference data, refit, evaluate on final-test set.
5. Metrics: MAE, RMSE, 1σ/2σ coverage (calibration). Repeat across removal levels {25, 50, 75 %} × seeds.
6. Report every setting and every failure.

## 7. Compute budget
- Target end-to-end benchmark runtime: < 5 min on a laptop.
