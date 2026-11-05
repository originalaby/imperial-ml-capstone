"""
Week 3 analysis: the numbers behind the week 3 queries.
Run from the repository root: python analysis/week3_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-2 only).

Rebuilt in week 5 with the current toolkit. It reproduces the predictions recorded in the
tracker for week 3. Some queries were chosen partly by direct reasoning (for example,
one-input steps), which is written up in the tracker's Reasoning column. It checks the
submitted points rather than re-running every search done at the time.
Functions 1, 2 and 4 explored this week. Function 1's query came from the source model.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bo_toolkit import (load_data, summarise, check_point,
                        fit_source, to_submission)

UPTO_WEEK = 2   # data available when the week 3 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Queries submitted in week 3 ----
submitted = {
    1: [[0.63, 0.63]],
    2: [[0.05, 0.85]],
    3: [[0.52, 0.55, 0.45]],
    4: [[0.517, 0.458, 0.033, 0.373]],
    5: [[0.03, 0.93, 0.999999, 0.999999]],
    6: [[0.48, 0.25, 0.6, 0.97, 0.01]],
    7: [[0.04, 0.24, 0.36, 0.31, 0.33, 0.89]],
    8: [[0.02, 0.03, 0.05, 0.02, 0.75, 0.8, 0.2, 0.6]],
}

data = {fn: load_data(fn, upto_week=UPTO_WEEK) for fn in range(1, 9)}

# ---- Function 1: readings so far, and the source model first used this week ----
X1, y1 = data[1]
print("=== Function 1 readings ===")
for x, v in zip(X1, y1):
    print(f"  {np.round(x, 3)}  {v:.3g}")
src = fit_source(X1, y1)
print(f"Source model: centre {np.round(src['centre'], 4)}, peak {src['peak']:.3g}, width {src['width']:.4f}")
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
