# Sashreek — plan to kickoff and through D-Day

All times **IST, Saturday 12 Dec** unless stated. Kickoff **23:30 IST** (Logan 13:00 ET, Prithwijit 00:00 BST).

Rule for tonight: **work the night now, sleep the morning.** If you stay up straight through to kickoff, you hit your first D-Day sleep slot (02:30 Sun) after ~44 hours awake, right when the build is still fragile.

## Tonight (Logan is awake now; Prithwijit and Rudra are asleep)

| Time | Task | Issue | Who does what |
|---|---|---|---|
| 03:30–04:00 | Send `docs/team-message.md` to the team chat. Logan can answer now (Fri evening ET) | #7 #8 #9 | You |
| | Read and push the overnight changes; close #11 | #11 | You |
| 04:00–05:00 | Make a **NASA Earthdata** account and a **Madrigal** login. Download the **27 Dec 2024** gridded TEC file from Madrigal | #26 | You download; Claude opens it and checks how many Brazil cells have real data (go/no-go for the holdout test) |
| 05:00–06:00 | Synthetic fallback benchmark spec | #35 | Claude drafts; you and Logan agree it before he sleeps (~10:30 IST) |
| | Read the glossary; flag anything you disagree with | #34 | You (10 min) |
| 06:00–07:00 | Write the 10-minute science explainer (outline + 4–5 figures) | #16 | Claude drafts; you practise it once aloud |
| | Write 3 mock kickoff phrases for the drill; rehearse your Q&A answers (Why does it matter? Who else works on it? Scintillation?) | #37 #36 | You + Claude |
| 07:00–07:30 | Push, close what's done, post a status line to the team | — | You |
| **07:30–13:30** | **Sleep (6 h)** | | |

## Afternoon (Prithwijit and Rudra awake, Logan asleep)

| Time | Task | Issue |
|---|---|---|
| 13:30–14:00 | Read team replies. Put GitHub usernames in `plan/team.json`, run the `--assign-only` command | #7 #8 |
| 14:00–15:30 | Environment check on Prithwijit's and Rudra's machines (Python 3.11 + package list in `architecture.md`) | #25 |
| 15:30–17:30 | Data rehearsal with Prithwijit on his machine; chase teammates' 2 novelty searches each; review Rudra's wireframe | #26 #33 |
| 17:30 | **P2 milestone due** | |
| 17:30–19:30 | Dinner + 1 h nap | |

## Team call — 19:30–21:00 IST (Logan 09:00 ET, Prithwijit 20:00 BST)

| Minutes | Item | Issue |
|---|---|---|
| 0–15 | Your science explainer | #16 |
| 15–25 | Glossary: agree, done | #34 |
| 25–55 | Judge Q&A rehearsal, every speaker | #36 |
| 55–80 | Phrase drill: 3 mock phrases, 15-min protocol (time it on one) | #37 |
| 80–90 | Confirm sleep rota, comms, who runs `create_build_repo.sh` | #9 |

## Before kickoff

| Time | Task | Issue |
|---|---|---|
| 21:00–22:00 | Re-check the official site for the full rules; update `rules-compliance.md` and the build README template | #10 |
| 22:00–22:30 | Eat. Close the last prep issues. **P3 milestone due 23:00** | |
| 22:30–23:30 | Desktop and laptop on, repo cloned on both, Discord + email open, team call running | |
| **23:30** | **Kickoff** | |

## D-Day (your part, from `dday-runbook.md`)

| Hours | IST | You |
|---|---|---|
| H0–H1 | Sat 23:30–00:30 | Read phrase, run the 15-min protocol, **call the decision**, freeze the problem statement |
| H1–H3 | 00:30–02:30 | Feasibility gate: data + region check; physical sanity checks |
| H3–H8 | 02:30–07:30 | **Sleep** |
| H8–H12 | 07:30–11:30 | Pick test case, interpret uncertainty map, sanity-check suggested sites |
| H12–H16 | 11:30–15:30 | Random + farthest-point baselines (from Logan's hand-off), physics audit, failure cases |
| H16–H18 | 15:30–17:30 | Limitations + related-work section |
| H18–H22 | 17:30–21:30 | Science section of README; demo science answers; record |
| H22–H24 | 21:30–23:30 | Claims check, final science check, confirm submission |
