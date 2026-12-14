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

E = explore, X = exploit, R = refine the best point. Weeks 1-9 are what was submitted; week 10 is in progress; later weeks are the plan.

| Function | What we know | Rule | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Solved: strong source at (0.628, 0.629), 2.00; weak negative source at (0.42, 0.42); both corners checked, nothing else can hide | Multi-peak schedule from W4: alternate W6-8 | E | E | E | E | X | E | X | E | X | X | X | R | R |
| 2 | Brief: noisy, local optima; main band x1 = 0.7 reads 0.52-0.62; the 0.736 looks like a lucky draw | 2 of 3 explore in W3-5; alternate W6-8 | X | E | E | E | X | E | X | E | X | X | X | R | R |
| 3 | Outputs negated side effects; best -0.00014; every direction tested so far is slightly worse | Exploit; one check before W8 | X | X | X | X | X | E | X | X | X | X | X | R | R |
| 4 | Brief: full of local optima; noise-free; sharp peak, best 0.665 (W8), refined by line search | 2 of 3 explore in W3-5; explore W6, then exploit (W8 changed to X) | X | X | E | E | X | E | X | X | X | X | X | R | R |
| 5 | Brief: one peak; at the high corner, rising faster with x1 (4,443.78 at x1 = 0.16) | Exploit throughout | X | X | X | X | X | X | X | X | X | X | X | R | R |
| 6 | No hint; best -0.286 (W7) not repeated since; best point re-tested in W10 | Exploit; one check before W8 (moved to W4) | X | X | X | E | X | X | X | X | X | X | X | R | R |
| 7 | Hyperparameters; best 2.98 (W8); W9 step towards x2 = 0 went too far | 2 of 3 explore in W3-5; alternate W6-8 | X | E | X | E | E | X | E | X | X | X | X | R | R |
| 8 | A strong local maximum is enough; converged (changes in the fourth decimal) | Exploit; one-input tests allowed | X | X | X | X | X | X | X | X | X | X | X | R | R |

**Notes:** Decided (W5): Function 4 keeps its W6 exploration and exploits in W8. Reviewed after W6: the W6 gap search landed where the model predicted, so W8 stays as exploitation. W7 repeats F4's best point to test whether the peak is sharp or noisy. Confirmed in W7: F4 W8 stays as exploitation. W7 result: the repeat returned exactly the same value, so F4 is noise-free and its peak is sharp.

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
| 6 | 4 | Agreed and submitted: the exploration targets the most promising point among the big gaps (at least 0.40 from any data) rather than the single largest gap, a corner the model expects at about -30. Still an exploration week, as planned. |
| 7 | 7 | Agreed: the exploration takes the far point with the best predicted value instead of the most optimistic one, because the optimistic pick (x2 near 0, x6 near 1) resembled the week 4 region that scored 0.30. Still an exploration week, as planned; swapping weeks 7 and 8 was considered and rejected. |
