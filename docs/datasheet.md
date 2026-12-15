# Datasheet: BBO capstone query data set

Following the "Datasheets for Datasets" structure: motivation, composition, collection, preprocessing, uses, distribution and maintenance.

## Motivation

**Why was this data set created?**
To find the maximum of eight unknown ("black-box") functions for the Imperial College Professional Certificate in Machine Learning and AI capstone. Each function can be queried once a week, so every point is expensive, and the data set records every point tried and what it returned.

**What task does it support?**
Sequential black-box optimisation: fitting a surrogate model to the points so far and choosing the next query. It also supports checking that work afterwards, since every week's analysis can be rerun on exactly the data available at the time.

**Who created it?**
Aby (repository owner) as part of the capstone. The starting points came from the course portal; every later point was chosen by me and evaluated by the portal.

## Composition

**What does it contain?**
For each function: input points (each input between 0 and 1) and the single output each one returned. Higher outputs are better for all eight functions.

| Function | Inputs | Starting points | Weekly queries (to week 10) | Total points | Output range seen |
|---|---|---|---|---|---|
| 1 | 2 | 10 | 10 | 20 | about -0.007 to 2.0 (many readings near zero, as small as 1e-316) |
| 2 | 2 | 10 | 10 | 20 | -0.07 to 0.74 |
| 3 | 3 | 15 | 10 | 25 | -0.40 to -0.0001 |
| 4 | 4 | 30 | 10 | 40 | -32.6 to 0.67 |
| 5 | 4 | 20 | 10 | 30 | 0.11 to 4,483 |
| 6 | 5 | 20 | 10 | 30 | -2.57 to -0.29 |
| 7 | 6 | 30 | 10 | 40 | 0.003 to 3.17 |
| 8 | 8 | 40 | 10 | 50 | 5.59 to 9.97 |

**Size and format.**
- `data/initial/function_N/initial_inputs.npy` and `initial_outputs.npy`: the starting data from the portal, as NumPy arrays (255 points in total).
- `data/queries.csv`: one row per weekly query, with columns `week`, `function`, `mode` (explore or exploit), `query` (the portal string, six decimals joined by hyphens) and `output` (full precision). 80 rows to week 10.

**Is anything missing, or are there known gaps?**
- **No missing values**, but the next week's outputs are blank until the portal returns them.
- **Uneven coverage.** The queries were chosen by a strategy, not sampled at random. Exploitation clustered points around a few best points (four of Function 4's points lie within 0.02 of each other), while large parts of each space have no points at all. The eight-input Function 8 has only 50 points.
- **Repeats are rare.** Only two points were deliberately queried twice: Function 4's best point (identical result, so noise-free) and Function 6's best point (different results, so noisy).
- **Extreme values.** Function 1's readings span more than 300 orders of magnitude, and some are below the smallest normal double-precision number.

**Does it contain personal or sensitive data?** No. The functions are synthetic.

## Collection process

**How were the queries generated?**
Each week, a Gaussian process (GP) was fitted to each function's data and checked with leave-one-out validation. Candidate points were scored with three acquisition functions: the predicted mean, the upper confidence bound and Expected Improvement. The final choice followed a written plan that set each function to explore or exploit that week. Where the GP failed, other methods were used: a physical source model for Function 1, single-input tests for Function 3, and small curve fits near the best point for Functions 1, 3, 4 and 5 in the later weeks. Full details are in the [model card](model_card.md).

**Over what time frame?**
One round a week through autumn 2026: ten rounds to date, with three left (13 in total). The `week` column records the round.

**Who decided what?**
The queries come from Python code (`analysis/weekN_analysis.py`). An AI assistant helped with coding, structuring and drafting the explanations, but no query was taken from generated text without running the code. Every departure from the plan is recorded in the [deviation log](strategy.md#deviation-log).

## Preprocessing, cleaning and labelling

**Stored data.** Nothing is transformed. Outputs are stored exactly as the portal returned them, and inputs exactly as submitted.

**At analysis time only:**
- log(y) for Functions 5 and 7, whose outputs are skewed and always positive;
- log10 of the reading's size for Function 1's source model;
- the GP standardises outputs internally (`normalize_y`);
- submitted queries are rounded to six decimals and kept within [0, 0.999999].

## Uses

**Intended uses:**
- reproducing and auditing each week's decisions;
- teaching and comparing small-budget optimisation strategies on these eight functions;
- studying how prediction accuracy (calibration) changes as data accumulates.

**Inappropriate uses:**
- **Treating it as a random sample.** Points cluster where the strategy looked, so averages or general fits across the space are biased.
- **Drawing real-world conclusions.** The briefs describe example settings (radiation sources, drug side effects, a cake recipe), but the functions are synthetic.
- **Comparing results directly with other learners' data.** Each learner's points come from their own strategy, so the data sets aren't comparable point for point.

## Distribution and maintenance

**Where is it available?** In this repository: [github.com/originalaby/imperial-ml-capstone](https://github.com/originalaby/imperial-ml-capstone).

**Terms of use.** The weekly queries, outputs and code are shared for educational use. The starting data belongs to the course provider and is included only so the analysis can be reproduced; check the course rules before reusing it elsewhere. No formal licence has been added yet.

**Who maintains it?** The repository owner. Each week's results are added to `queries.csv`, and the tracker, its markdown copy and the README are updated at the same time. Past rows are never edited. If a result is ever corrected, the change will be recorded in the commit history and noted in the deviation log.
