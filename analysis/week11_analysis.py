"""
Week 11 analysis: the numbers behind the week 11 proposals.
Run from the repository root: python analysis/week11_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-10 only).
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scipy.spatial import cKDTree
from bo_toolkit import (load_data, summarise, suggest, explore_far, check_point, candidates,
                        fit_source, fit_second_source, where_a_source_could_hide, to_submission)

UPTO_WEEK = 10   # data available when the week 11 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 11 (last exploitation week) ----
proposals = {
    1: [[0.62854, 0.62854]],                 # peak of the source shape fitted (width free) to the five readings near the top
    2: [[0.699, 0.559]],
    3: [[0.515, 0.55, 0.45]],                # top of the curve through the x1 tests
    4: [[0.4131, 0.4265, 0.3546, 0.4262]],   # one-input probe: x2 up 0.005 from the best point
    5: [[0.64, 0.999999, 0.999999, 0.999999]],
    6: [[0.535, 0.338, 0.601, 0.892, 0.0]],  # third reading at the best point (noisy: -0.286, then -0.343)
    7: [[0.198, 0.117, 0.399, 0.295, 0.314, 0.68]],
    8: [[0.146, 0.107, 0.123, 0.135, 0.999999, 0.568, 0.24, 0.586]],
}
EXPLORE = {}
GAP_SEARCH = {}
LOCAL_SD = {2: 0.008, 6: 0.015, 7: 0.015, 8: 0.015}

data = {fn: load_data(fn, upto_week=UPTO_WEEK) for fn in range(1, 9)}

# ---- Function 1: main source, second source, and where a third could hide ----
X1, y1 = data[1]
src = fit_source(X1, y1)
print(f"=== Function 1 main source: centre {np.round(src['centre'], 4)}, width {src['width']:.4f}")
second = fit_second_source(X1, y1, src)
if second:
    print(f"Second source (same width): centre {np.round(second['centre'], 3)}, "
          f"peak size {second['peak']:.3g}, fit residuals {np.round(second['residuals'], 1)}")
hide, room = where_a_source_could_hide(X1, y1, src["k"], beat=y1.max())
print(f"Share of the square where a source beating {y1.max():.3f} could still hide: {len(hide) / 201**2:.3f}")
if len(hide):
    print(f"  most room at {hide[np.argmax(room)]}")
print("  proposal", to_submission(proposals[1][0]))

# ---- Functions 2-8: GP analysis ----
for fn in range(2, 9):
    X, y = data[fn]
    log_y = fn in LOG_Y
    gp, y_fit = summarise(fn, X, y, log_y)
    if fn in LOCAL_SD:
        for k, r in suggest(gp, X, y_fit, log_y, local_sd=LOCAL_SD[fn]).items():
            if k.startswith("local"):
                print(f"  short {k:12} {np.round(r['x'], 3)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}  dist {r['dist']:.2f}")

    if fn in EXPLORE:
        for name, r in explore_far(gp, X, y_fit, min_dist=EXPLORE[fn], log_y=log_y).items():
            print(f"  explore {name:5} {np.round(r['x'], 3)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}"
                  f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")
    if fn in GAP_SEARCH:
        cand = candidates(X.shape[1], seed=7)
        nearest, _ = cKDTree(X).query(cand)
        mean, std = gp.predict(cand, return_std=True)
        ucb = np.where(nearest >= GAP_SEARCH[fn], mean + 1.96 * std, -np.inf)
        i = np.argmax(ucb)
        print(f"  gap search {np.round(cand[i], 3)}  pred {mean[i]:.4g}  sd {std[i]:.3f}  nearest {nearest[i]:.2f}"
              f"  (largest gap anywhere: {nearest.max():.2f})")

    for p in proposals[fn]:
        r = check_point(gp, X, y_fit, p, log_y)
        extra = f"  range {r['range'][0]:.4g}-{r['range'][1]:.4g}" if log_y else ""
        print(f"  proposal {to_submission(p)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}{extra}"
              f"  dist {r['dist']:.2f}  nearest {r['nearest']:.2f}")


# ---- Checks that don't use the GP ----
from scipy.optimize import least_squares
# Function 1: source shape fitted to the readings near the top, with the width free this time
near = (np.linalg.norm(X1 - [0.628, 0.629], axis=1) < 0.01) & (y1 > 0)
Ln = np.log10(y1[near])
fit = least_squares(lambda p: p[0] - p[3] * ((X1[near, 0] - p[1]) ** 2 + (X1[near, 1] - p[2]) ** 2) - Ln,
                    [0.3, 0.628, 0.629, src["k"]], bounds=([-1, 0.6, 0.6, 10], [1, 0.66, 0.66, 1e5]))
print(f"\nFunction 1 local fit: peak {10 ** fit.x[0]:.5f} at {np.round(fit.x[1:3], 5)}")

# Function 3: curve through the x1 tests at x2 = 0.55, x3 = 0.45
X3, y3 = data[3]
line = np.isclose(X3[:, 1], 0.55) & np.isclose(X3[:, 2], 0.45) & (X3[:, 0] > 0.48)
c3 = np.polyfit(X3[line, 0], y3[line], 2)
print(f"Function 3 x1 curve: top at x1 = {-c3[1] / (2 * c3[0]):.3f}")

# Function 5: readings along x1 at the corner
X5, y5 = data[5]
corner = (X5[:, 1:] > 0.99).all(axis=1)
for x, v in sorted(zip(X5[corner, 0], y5[corner])):
    print(f"Function 5 corner: x1 = {x:.2f} -> {v:.2f}")
