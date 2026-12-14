"""
Week 10 analysis: the numbers behind the week 10 proposals.
Run from the repository root: python analysis/week10_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-9 only).
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scipy.spatial import cKDTree
from bo_toolkit import (load_data, summarise, suggest, explore_far, check_point, candidates,
                        fit_source, fit_second_source, where_a_source_could_hide, to_submission)

UPTO_WEEK = 9   # data available when the week 10 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 10 (exploitation) ----
proposals = {
    1: [[0.62935, 0.62593]],                 # peak of the source shape fitted to the four readings near the top
    2: [[0.699, 0.557]],
    3: [[0.52, 0.55, 0.47]],                 # one-input test: x3 up, the last untested direction
    4: [[0.4131, 0.4215, 0.3546, 0.4262]],   # top of the curve through the three readings on the step line
    5: [[0.32, 0.999999, 0.999999, 0.999999]],
    6: [[0.535, 0.338, 0.601, 0.892, 0.0]],  # exact repeat of the best point: real or noise?
    7: [[0.204, 0.095, 0.369, 0.288, 0.313, 0.695]],
    8: [[0.144, 0.115, 0.125, 0.142, 0.999999, 0.574, 0.238, 0.585]],
}
EXPLORE = {}
GAP_SEARCH = {}
LOCAL_SD = {2: 0.008, 7: 0.015, 8: 0.008}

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
# Function 1: fit the source shape (width fixed from the full source model) to the readings near the top
near = (np.linalg.norm(X1 - [0.628, 0.629], axis=1) < 0.01) & (y1 > 0)
Ln = np.log10(y1[near])
fit = least_squares(lambda p: p[0] - src["k"] * ((X1[near, 0] - p[1]) ** 2 + (X1[near, 1] - p[2]) ** 2) - Ln,
                    [0.3, 0.628, 0.629])
print(f"\nFunction 1 local fit: peak {10 ** fit.x[0]:.4f} at {np.round(fit.x[1:], 5)}")

# Function 4: curve through the three readings on the line from the week 2 best through week 8
X4, y4 = data[4]
p0, p1 = np.array([0.41, 0.42, 0.36, 0.43]), np.array([0.414, 0.422, 0.353, 0.425])
ts = []
for x, v in zip(X4, y4):
    t = np.dot(x - p0, p1 - p0) / np.dot(p1 - p0, p1 - p0)
    if np.linalg.norm(p0 + t * (p1 - p0) - x) < 1e-3:
        ts.append((t, v))
t, v = map(np.array, zip(*sorted(set(ts))))
c = np.polyfit(t, v, 2)
tv = -c[1] / (2 * c[0])
print(f"Function 4 line search: top at {np.round(p0 + tv * (p1 - p0), 4)}, value {np.polyval(c, tv):.4f}")

# Function 5: trend along x1 at the corner
X5, y5 = data[5]
corner = (X5[:, 1:] > 0.99).all(axis=1)
c5 = np.polyfit(X5[corner, 0], y5[corner], 2)
print(f"Function 5 corner trend: x1 = 0.32 -> {np.polyval(c5, 0.32):.1f}")
