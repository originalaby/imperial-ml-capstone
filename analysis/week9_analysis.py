"""
Week 9 analysis: the numbers behind the week 9 proposals.
Run from the repository root: python analysis/week9_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-8 only).
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scipy.spatial import cKDTree
from bo_toolkit import (load_data, summarise, suggest, explore_far, check_point, candidates,
                        fit_source, fit_second_source, where_a_source_could_hide, to_submission)

UPTO_WEEK = 8   # data available when the week 9 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 9 (exploitation from here on) ----
proposals = {
    1: [[0.6283, 0.6292]],                   # fitted centre of the strong source
    2: [[0.698, 0.609]],
    3: [[0.52, 0.50, 0.45]],                 # one-input test: x2 down
    4: [[0.418, 0.424, 0.346, 0.42]],        # another 0.01 step in the direction that worked
    5: [[0.16, 0.999999, 0.999999, 0.999999]],
    6: [[0.537, 0.388, 0.657, 0.866, 0.0]],
    7: [[0.252, 0.0, 0.307, 0.275, 0.332, 0.742]],
    8: [[0.146, 0.11, 0.117, 0.148, 0.999999, 0.566, 0.238, 0.574]],
}
EXPLORE = {}
GAP_SEARCH = {}
LOCAL_SD = {6: 0.015, 7: 0.03, 8: 0.03, 2: 0.03}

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
