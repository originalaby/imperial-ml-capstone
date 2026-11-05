"""
Week 1 analysis: the numbers behind the week 1 queries.
Run from the repository root: python analysis/week1_analysis.py
Data comes from data/initial/ and data/queries.csv (initial data only).

Rebuilt in week 5 with the current toolkit. It reproduces the predictions recorded in the
tracker for week 1. Some queries were chosen partly by direct reasoning (for example,
one-input steps), which is written up in the tracker's Reasoning column. It checks the
submitted points rather than re-running every search done at the time.
Only Function 1 explored this week (logged as a deviation in docs/strategy.md).
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bo_toolkit import (load_data, summarise, check_point,
                        to_submission)

UPTO_WEEK = 0   # data available when the week 1 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Queries submitted in week 1 ----
submitted = {
    1: [[0.42, 0.464]],
    2: [[0.71, 0.53]],
    3: [[0.45, 0.55, 0.45]],
    4: [[0.44, 0.42, 0.38, 0.39]],
    5: [[0.15, 0.9, 0.95, 0.95]],
    6: [[0.59, 0.14, 0.78, 0.82, 0.05]],
    7: [[0.04, 0.45, 0.27, 0.26, 0.38, 0.75]],
    8: [[0.056, 0.066, 0.023, 0.039, 0.6, 0.801, 0.2, 0.893]],
}

data = {fn: load_data(fn, upto_week=UPTO_WEEK) for fn in range(1, 9)}

# ---- Function 1: readings so far (a GP can't use readings like 1e-80) ----
X1, y1 = data[1]
print("=== Function 1 readings ===")
for x, v in zip(X1, y1):
    print(f"  {np.round(x, 3)}  {v:.3g}")
print("  submitted", to_submission(submitted[1][0]))

# ---- Functions 2-8: GP analysis ----
for fn in range(2, 9):
    X, y = data[fn]
    log_y = fn in LOG_Y
    gp, y_fit = summarise(fn, X, y, log_y)

    for p in submitted[fn]:
        r = check_point(gp, X, y_fit, p, log_y)
        extra = f"  range {r['range'][0]:.4g}-{r['range'][1]:.4g}" if log_y else ""
        print(f"  submitted {to_submission(p)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}{extra}"
              f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")
