# Judging: criteria and prepared answers

Criteria (official page): **Importance** (matters most) · **Neglectedness** · **Build** · **Honesty**. Tiebreak: *would this exist if you hadn't built it?*
Entries must answer, in this order: **Why does this matter? → Who else is working on it? → Why is 24 hours enough?**

**Gate question, word for word (checked first; entries that fail it are not judged on the rest):** "Has this team made a defensible case that the problem matters? If their tool worked perfectly and were widely adopted, would the world be meaningfully better?" Our importance answer must name who is affected and what gets better, not only that maps have gaps.

Zone fit: **Research infrastructure: shared benchmarks** (an open, repeatable holdout benchmark for receiver placement), or enter as a wildcard.

| Question | Our answer (refine before kickoff) | Speaker |
|---|---|---|
| Why does this matter? | Ionospheric disturbances affect GNSS propagation; uneven low-latitude coverage hides where maps are unconstrained. We make that visible and measurable for a specific region/event. | Sashreek |
| Who else is working on it? | Mapping: ITMAP, JPL GIM/GAIM, IGS, USU-GAIM, WBMOD, INPE TECMAP. Placement: Wang et al. 2022 (greedy station selection by information content) and Dashora et al. 2022 (receiver-network design for India). Our claim is narrower: an open holdout benchmark testing whether such placement beats simple baselines in the Brazilian sector. | Sashreek |
| Why is 24 h enough? | One bounded data → map → uncertainty → placement experiment with a repeatable holdout benchmark. Not solving ionospheric physics. | Prithwijit |
| Isn't this done by NASA/IGS? | They provide modelling, mapping and assessment; we don't replace them. | Sashreek |
| Are you measuring scintillation? | No — TEC-related structure; ROTI is a proxy, not S4/σφ. | Sashreek |
| How do you know the optimizer works? | Hide known observations, select sites without the final-test set, compare vs random/uniform over repeated trials. | Logan |
| Aviation/safety use? | No. Research prototype. | Prithwijit |
| Why quantum? | Not used. Statistical inference + optimization expertise only; no quantum-advantage claim. | Logan |
| How does it connect to the kickoff phrase? | (fill on D-Day) | All |

**Final claim template:** "In this defined test region and dataset, our method selected additional observation locations that reduced withheld-point reconstruction error by X % versus [baseline]." — **X is filled only from a real run.**
