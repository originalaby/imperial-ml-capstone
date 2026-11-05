"""
Week 4 analysis: reproduces the numbers behind the week 4 proposals.
Run from the repository root: python analysis/week4_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-3 only).
"""
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bo_toolkit import (load_data, summarise, explore_far, check_point,
                        fit_source, explained_by_source, to_submission)

UPTO_WEEK = 3   # data available when the week 4 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 4 (including the two flagged alternatives) ----
proposals = {
    1: [[0.628, 0.629], [0.05, 0.55]],
    2: [[0.76, 0.30]],
    3: [[0.58, 0.55, 0.45]],
    4: [[0.004, 0.417, 0.627, 0.55]],
    5: [[0.01, 0.999999, 0.999999, 0.999999]],
    6: [[0.489, 0.26, 0.546, 0.927, 0.0], [0.205, 0.03, 0.97, 0.944, 0.002]],
    7: [[0.093, 0.003, 0.665, 0.548, 0.041, 0.998]],
    8: [[0.116, 0.065, 0.114, 0.022, 0.912, 0.649, 0.201, 0.622]],
}
EXPLORE = {2: 0.25, 4: 0.5, 6: 0.35, 7: 0.45}   # functions searched far from the best, and how far

data = {fn: load_data(fn, upto_week=UPTO_WEEK) for fn in range(1, 9)}

# ---- Function 1: source model (a GP can't use readings like 1e-80) ----
X1, y1 = data[1]
src = fit_source(X1, y1)
print("=== Function 1 source model ===")
print(f"Centre {np.round(src['centre'], 4)}, peak {src['peak']:.3f}, width {src['width']:.4f}")
for x, sign, actual, predicted in explained_by_source(X1, y1, src):
    print(f"  {np.round(x, 3)} {sign} log10 reading {actual:7.1f}   source predicts {predicted:7.1f}")
for p in proposals[1]:
    print("  proposal", to_submission(p))

# ---- Functions 2-8: GP analysis ----
for fn in range(2, 9):
    X, y = data[fn]
    log_y = fn in LOG_Y
    gp, y_fit = summarise(fn, X, y, log_y)

    if fn in EXPLORE:
        for name, r in explore_far(gp, X, y_fit, min_dist=EXPLORE[fn], log_y=log_y).items():
            print(f"  explore {name:5} {np.round(r['x'], 3)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}"
                  f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")

    for p in proposals[fn]:
        r = check_point(gp, X, y_fit, p, log_y)
        extra = f"  range {r['range'][0]:.4g}-{r['range'][1]:.4g}" if log_y else ""
        print(f"  proposal {to_submission(p)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}{extra}"
              f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")
