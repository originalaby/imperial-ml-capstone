# Imperial ML capstone: black-box optimisation

My capstone project for the Professional Certificate in Machine Learning and AI (Imperial College).

The task is to find the maximum of eight unknown functions. I can't see their formulas. All I can do is send one query per function per week, get one number back, and use what I've learned to choose the next query. There are about 13 weeks, so about 13 queries per function on top of the starting data. Only the best value found for each function counts.

## Inputs and outputs

- **Inputs:** each function takes 2 to 8 inputs, each between 0 and 1. Queries go to the portal as six-decimal values joined by hyphens, for example `0.123456-0.654321`.
- **Outputs:** one number per query. Higher is always better.
- **Starting data:** each function came with 10 to 40 evaluated points (see `data/initial/`).

| Function | Inputs | Initial points | What the brief says, and what I've learned |
|---|---|---|---|
| 1 | 2 | 10 | Radiation sources: a signal only near a source. Found one at (0.63, 0.63) in week 3. |
| 2 | 2 | 10 | Noisy, with local optima. A narrow good band at x1 = 0.7. |
| 3 | 3 | 15 | Outputs are negated side-effect counts, so 0 is probably the ceiling. The model is unreliable here. |
| 4 | 4 | 30 | Full of local optima, but the data so far shows one broad hill. |
| 5 | 4 | 20 | One peak. The best results are at the corner where x2, x3 and x4 are 1. |
| 6 | 5 | 20 | No hint. Noisy, with small gains left. |
| 7 | 6 | 30 | Model hyperparameters. Two good regions found. |
| 8 | 8 | 40 | A strong local maximum is enough. Some inputs barely matter. |

## Approach

**Surrogate model.** For each function I fit a Gaussian process (GP): a Matern kernel with one length scale per input, so I can see which inputs matter, plus a noise term. Functions 5 and 7 have skewed outputs, so I model log(y) for those. I chose a GP over a neural network because it gives an uncertainty with every prediction, which is what the search runs on. In week 4 I compared them directly: on these small datasets, neural networks predicted worse than the GP (see `experiments/`).

**Trusting the model.** Each week I check the GP with a leave-one-out score: refit without each point and see how well it predicts that point. Near 1, I follow the model closely. Near 0, I don't rely on it.

**Choosing points.** I score 300,000 random candidate points with three acquisition functions: the predicted mean, an optimistic upper bound (UCB) and Expected Improvement. I search both across the whole space and near the best point. For exploration I take the best upper bound at least a set distance from the best point.

**When the GP doesn't fit.** Function 1's readings range from about 2 down to 1e-108, which a GP can't handle. Instead I fit a model of a single narrow source to the size of each reading. Where the model is unreliable, as on Function 3, I use direct tests: change one input at a time and fit a curve through the results.

**Strategy.** The plan is written down before each week's queries are chosen. Functions that may have several peaks explore early, alternate in weeks 6 to 8, and every function exploits from week 9 and refines its best point in weeks 12 and 13. Any deviation is flagged with its reason before I submit, and logged. See `docs/strategy.md`.

## Results so far

| Function | Initial best | Best after week 4 | Leave-one-out score (week 5) |
|---|---|---|---|
| 1 | 7.7e-16 | 1.98 | n/a (source model) |
| 2 | 0.611 | 0.736 | 0.49 |
| 3 | -0.0348 | -0.00014 | 0.06 |
| 4 | -4.03 | 0.644 | 0.98 |
| 5 | 1,089 | 4,440 | 0.80 |
| 6 | -0.714 | -0.489 | 0.78 |
| 7 | 1.365 | 2.016 | 0.69 |
| 8 | 9.599 | 9.947 | 0.99 |

All eight functions have improved on their starting data. The full week-by-week record, with predictions against results, is in `tracker/capstone_bo_tracker.xlsx`.

## Repository layout

```
data/initial/function_N/     starting data from the portal, never edited
data/queries.csv             every query and result: week, function, mode, query, output
src/bo_toolkit.py            shared functions: loading data, GP fit, acquisition, search
analysis/weekN_analysis.py   the numbers behind each week's queries
experiments/                 one-off studies (week 4: neural networks, SVMs, gradients)
docs/strategy.md             the plan and the deviation log
docs/reflections/            weekly reflections
tracker/                     spreadsheet of predictions against results
requirements.txt             library versions used
```

## How to reproduce

```
pip install -r requirements.txt
python analysis/week5_analysis.py
```

Each analysis script loads only the data available when that week's queries were chosen, so it prints the same predictions I used at the time. Weeks 4 and 5 are the scripts I used then. Weeks 1 to 3 were rebuilt in week 5 with the current toolkit: they reproduce the predictions recorded in the tracker and check the submitted points, but don't re-run every search I did at the time. To add a week: append the results to `data/queries.csv`, copy the latest analysis script, raise `UPTO_WEEK` by one and update the proposals.

## Limitations

- About 13 queries in up to 8 dimensions is very little data. The models are rough guides, and on Function 3 the GP can't predict its own data.
- Predicted ranges are plus or minus one standard deviation, so about a third of results should land outside them.
- Some choices are judgement calls rather than rules, which is why deviations are logged. Week 1 exploited more than the plan intended.
- The search scores random points rather than optimising the acquisition function directly. That's cruder, but robust at this size.
- Different library versions can shift the GP fits slightly.

## Status

Week 5 submitted, results pending. In week 6, Functions 1, 2, 3 and 4 explore; the rest exploit.
