# Model card: plan-guided Bayesian optimisation for the BBO capstone

## Overview

| | |
|---|---|
| **Name** | Plan-guided Gaussian process Bayesian optimisation, with function-specific models |
| **Type** | Sequential Bayesian optimisation with a person deciding each query (one query per function per week) |
| **Version** | 1.0, as used for rounds 1 to 11 |
| **Code** | `src/bo_toolkit.py`, `analysis/weekN_analysis.py` |
| **Data** | See the [datasheet](datasheet.md) |
| **Libraries** | NumPy, SciPy and scikit-learn (versions in `requirements.txt`) |

## Intended use

**Suitable for:**
- maximising expensive black-box functions with up to about eight continuous inputs;
- small budgets of tens of evaluations;
- problems where results come back one at a time and each decision can be reviewed before it's made.

**Not suitable for:**
- large parallel batches (the method picks one point at a time);
- many inputs (beyond about 10–20 the GP becomes unreliable);
- inputs that are categories or depend on each other;
- running fully automatically: several decisions rely on human judgement, which is written down but not coded;
- safety-critical settings, unless exploration is limited to cases where a bad result is acceptable.

## Details

**How it makes decisions.** Each week, for each function:
1. Fit a GP surrogate: a Matérn 5/2 kernel with one length scale per input, a noise term, and log(y) for skewed outputs.
2. Check the fit with leave-one-out validation, which sets how far to trust it.
3. Score 300,000 random candidate points, both across the whole space and near the best point, with three acquisition functions: the predicted mean (pure exploitation), the upper confidence bound (mean + 1.96 × standard deviation) and Expected Improvement.
4. Choose the point according to the written plan for that week (explore or exploit), and log any deviation with its reason.

**How it evolved over the rounds:**

| Rounds | What changed |
|---|---|
| 1 | Mostly exploitation, more than the plan intended (logged as a deviation) |
| 2–5 | A written plan alternating exploration and exploitation for functions that may have several peaks. A source model replaced the GP for Function 1 and found its peak in week 3 (from about 1e-36 to 1.98). In week 4, neural network and SVM surrogates were tested and performed worse than the GP. |
| 5–8 | Strategy reviews logged and agreed: Function 4's exploration was cut back, and the way exploration points were picked was refined. For Function 1, readings the main source couldn't explain revealed a weak second source, and a map of where a third could hide led to two final checks that ruled it out. In week 7, repeating Function 4's best point showed the function has no noise. |
| 8–11 | Exploitation only, with shorter steps after overshoots. The GP smooths over sharp peaks, so small curve fits to the readings nearest the best point took over for Functions 1, 3, 4 and 5. Function 4 used a line search, which landed on its predicted top, and Function 5 a line search along x1. Repeating Function 6's best point showed it is noisy. |

## Performance

**Metrics used:**
- the best value found for each function, compared with the best in the starting data;
- how many weeks set a new best;
- calibration: how many results each week landed inside the predicted ±1 standard deviation range;
- the leave-one-out score of each GP.

**Results after round 10:**

| Function | Best in starting data | Best found | Leave-one-out score | Status |
|---|---|---|---|---|
| 1 | 7.7e-16 | 1.998 | n/a (source model) | Solved: both sources found, as the brief describes |
| 2 | 0.611 | 0.736 | 0.40 | Limited by noise |
| 3 | -0.0348 | -0.00014 | 0.16 | Solved: at the ceiling of 0 |
| 4 | -4.03 | 0.667 | 0.98 (misses the sharp peak) | Refining a sharp, noise-free peak |
| 5 | 1,089 | 4,483 | 0.85 | Still rising along x1 |
| 6 | -0.714 | -0.286 | 0.88 | Noisy; the best reading was partly luck |
| 7 | 1.365 | 3.170 | 0.79 | Still improving |
| 8 | 9.598 | 9.966 | 0.99 | Converged on a strong local maximum |

All eight functions beat their starting data. Calibration improved as data accumulated: about half of predictions landed in range in weeks 1–5, rising to 5 of 7 in weeks 7–8 and 6 of 7 in week 9. The week-by-week record is in [the tracker](tracker.md).

## Assumptions and limitations

**Assumptions:**
- **Scoring.** Only the best value found for each function counts, which makes exploration and late probes cheap. If the final query were scored instead, late risky steps would cost points.
- **Smoothness.** The GP assumes one smoothness across the whole space. That held for Functions 7 and 8 but failed for Function 4's sharp peak and Function 5's corner.
- **The briefs.** They're treated as reliable, for example that Function 5 has one peak and Function 1 has strong and weak sources.

**Limitations and failure modes:**
- **Local, not global.** About 13 queries in up to eight dimensions can confirm local improvements, not global optima.
- **Clustered data.** The queries cluster around best points, so large regions stay unexplored.
- **Overconfidence.** The GP can be confident and wrong. Function 4 had a leave-one-out score of 0.98, yet a point 0.03 from its best scored 0.08 against a prediction of 0.67.
- **Noise.** It limits Functions 2 and 6: some of their best readings are probably lucky.
- **Human judgement.** Some steps were judgement calls, such as Function 4's hand-picked step, which no algorithm would reproduce automatically.
- **Search and library effects.** Random candidate search is cruder than optimising the acquisition function directly, and different library versions can shift results slightly.

## Ethical considerations

- **Transparency makes the work reproducible.** Each week's script loads only the data available at the time and reprints the same predictions. Every query has written reasoning in the tracker, and every change to the plan is logged with its reason. Someone else can audit each decision or rerun the whole process.
- **AI assistance is disclosed.** An AI assistant was used for brainstorming, coding help, structuring and drafting. Every number comes from code that was run, and the assistant's mistakes that were caught are noted in the week 8 reflection.
- **Adapting it to real problems needs care.** The same approach could tune expensive real systems, such as the configuration of large risk-calculation grids. There, a bad trial has a real cost, so exploration should be limited to cases where failure is acceptable, a proven baseline kept for comparison, and every decision logged.
- **No personal data is involved.**

## Is this card detailed enough?

For its purpose, yes. The card summarises the approach and links to the detail instead of repeating it: the [datasheet](datasheet.md), [strategy and deviation log](strategy.md), [week-by-week tracker](tracker.md) and weekly reflections. Adding per-week detail here would duplicate those documents and make the card harder to scan. The one addition worth making after round 13 is the final results and calibration for all thirteen rounds.
