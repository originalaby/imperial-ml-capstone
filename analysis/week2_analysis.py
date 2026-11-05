"""
Week 2 analysis: the numbers behind the week 2 queries.
Run from the repository root: python analysis/week2_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-1 only).

Rebuilt in week 5 with the current toolkit. It reproduces the predictions recorded in the
tracker for week 2. Some queries were chosen partly by direct reasoning (for example,
one-input steps), which is written up in the tracker's Reasoning column. It checks the
submitted points rather than re-running every search done at the time.
Functions 1, 2 and 7 explored this week.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bo_toolkit import (load_data, summarise, check_point,
                        to_submission)

UPTO_WEEK = 1   # data available when the week 2 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Queries submitted in week 2 ----
submitted = {
    1: [[0.79, 0.79]],
    2: [[0.95, 0.5]],
    3: [[0.42, 0.5, 0.52]],
    4: [[0.41, 0.42, 0.36, 0.43]],
    5: [[0.1, 0.88, 0.99, 0.99]],
    6: [[0.52, 0.17, 0.68, 0.9, 0.03]],
    7: [[0.24, 0.21, 0.4, 0.32, 0.31, 0.9]],
    8: [[0.02, 0.03, 0.05, 0.02, 0.75, 0.8, 0.2, 0.89]],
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
