# Query strategy

The plan every weekly query follows. Each week I set every function's mode from this plan first, then choose the points. Any deviation is flagged with its reason before submitting and logged at the bottom.

## Rules

- About 13 queries per function, one per week. Only the best value found counts.
- Weeks 3-5: functions that may have several peaks (1, 2, 4, 7) explore in two of the three weeks.
- Weeks 6-8: those functions alternate between exploring and exploiting.
- Weeks 9-13: every function exploits; weeks 12-13 only refine each function's best point.
- Function 1 found a source in week 3. Its readings point to a second source, so from week 4 it follows the multi-peak schedule until week 8.
- Single-peak or 'local maximum is enough' functions (5, 8) exploit throughout. Functions with no hint (3, 6) exploit, with one exploratory check before week 8.
- One-input tests (holding all other inputs at the best point) count as exploitation.

## Plan

E = explore, X = exploit, R = refine the best point. Weeks 1-5 are what was submitted; later weeks are the plan.

| Function | What we know | Rule | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Source found W3 (1.98); one reading implies a second source; W4 found nothing at (0.05, 0.55) | Multi-peak schedule from W4: alternate W6-8 | E | E | E | E | X | E | X | E | X | X | X | R | R |
| 2 | Brief: noisy, local optima; good band at x1 = 0.7 is narrow (W2-W4 explorations poor) | 2 of 3 explore in W3-5; alternate W6-8 | X | E | E | E | X | E | X | E | X | X | X | R | R |
| 3 | No hint; GP unreliable | Exploit; one check before W8 | X | X | X | X | X | E | X | X | X | X | X | R | R |
| 4 | Brief: full of local optima; GP sees one broad hill; W3 and W4 explorations poor | 2 of 3 explore in W3-5; explore W6, then exploit (W8 changed to X) | X | X | E | E | X | E | X | X | X | X | X | R | R |
| 5 | Brief: one peak; at the high corner from W4 (4,440) | Exploit throughout | X | X | X | X | X | X | X | X | X | X | X | R | R |
| 6 | No hint; W4 exploration poor (-1.20) | Exploit; one check before W8 (moved to W4) | X | X | X | E | X | X | X | X | X | X | X | R | R |
| 7 | Hyperparameters; second region found W2; W4 new region poor (0.30) | 2 of 3 explore in W3-5; alternate W6-8 | X | E | X | E | E | X | E | X | X | X | X | R | R |
| 8 | Brief: local maximum is enough | Exploit; one-input tests allowed | X | X | X | X | X | X | X | X | X | X | X | R | R |

**Decided in week 5:** Function 4 keeps its week 6 exploration, aimed at the largest unsampled gap, and exploits in week 8. If week 6 finds something, week 8 may switch back (flagged first).

## Deviation log

| Week | Function(s) | Deviation and reason |
|---|---|---|
| 1 | 2-8 | Planned to explore early, but only Function 1 explored. Each function was decided separately, so the local step always looked best. Corrected from week 2. |
| 2 | 2, 7 | First plan exploited almost everywhere again; switched Functions 2 and 7 to exploration before submitting. Function 7's exploration produced a new best. |
| 3 | 4 | First plan exploited Function 4 although the strategy called for exploration; changed to an exploratory query before submitting. |
| 4 | 1 | Plan said exploit once a signal was found, but the query was already within 0.002 of the source centre (under 1% left to gain) and one reading showed a second source. Explored toward it instead, and moved Function 1 onto the multi-peak schedule. Agreed before submitting. |
| 4 | 6 | Swapped the week 4 exploitation and week 5 exploration: the GP predicted no point better than the current best and its noise exceeded any remaining gain. Total explorations unchanged. Agreed before submitting. |
| 5 | - | No deviations: every function follows the W5 column. |
| 5 | 4 | Changed the plan for weeks 6-8: kept the W6 exploration but switched W8 to exploitation. Both explorations (W3 -9.07, W4 -12.16) landed where the GP predicted (leave-one-out 0.98), so further far queries mostly confirm the model. W6 still checks the largest unsampled gap because the brief warns of local optima. Agreed before week 6. |
