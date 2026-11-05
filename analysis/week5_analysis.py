"""
Week 5 analysis: reproduces the numbers behind the week 5 proposals.
Run from the repository root: python analysis/week5_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-4 only).
"""
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bo_toolkit import (load_data, summarise, explore_far, check_point,
                        fit_source, explained_by_source, to_submission)

UPTO_WEEK = 4   # data available when the week 5 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 5 ----
proposals = {
    1: [[0.628, 0.629]],
    2: [[0.703, 0.33]],
    3: [[0.495, 0.55, 0.45]],
    4: [[0.398, 0.414, 0.379, 0.445]],
    5: [[0.0, 0.999999, 0.999999, 0.999999]],
    6: [[0.536, 0.262, 0.516, 0.913, 0.023]],
    7: [[0.158, 0.813, 0.641, 0.331, 0.363, 0.976]],
    8: [[0.242, 0.108, 0.134, 0.0, 0.961, 0.462, 0.169, 0.511]],
}
EXPLORE = {7: 0.45}   # week 5: only Function 7 is an exploration week
EXPLORE_SEED = 3      # random seed for the far search (the Function 7 point came from seed 3)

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

# ---- Function 3: parabola through the three x1 tests (x2 = 0.55, x3 = 0.45 held fixed) ----
x1_tests = np.array([0.45, 0.52, 0.58])
X3, y3 = data[3]
f3_out = np.array([y3[np.all(np.isclose(X3, [x, 0.55, 0.45]), axis=1)][0] for x in x1_tests])
a, b, c = np.polyfit(x1_tests, f3_out, 2)
vertex = -b / (2 * a)
print(f"\n=== Function 3 parabola: peak at x1 = {vertex:.3f}, value {np.polyval([a, b, c], vertex):.4f} ===")

# ---- Functions 2-8: GP analysis ----
for fn in range(2, 9):
    X, y = data[fn]
    log_y = fn in LOG_Y
    gp, y_fit = summarise(fn, X, y, log_y)

    if fn in EXPLORE:
        for name, r in explore_far(gp, X, y_fit, min_dist=EXPLORE[fn], log_y=log_y, seed=EXPLORE_SEED).items():
            print(f"  explore {name:5} {np.round(r['x'], 3)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}"
                  f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")

    for p in proposals[fn]:
        r = check_point(gp, X, y_fit, p, log_y)
        extra = f"  range {r['range'][0]:.4g}-{r['range'][1]:.4g}" if log_y else ""
        print(f"  proposal {to_submission(p)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}{extra}"
              f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")
