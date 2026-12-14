"""
Week 8 analysis: the numbers behind the week 8 proposals.
Run from the repository root: python analysis/week8_analysis.py
Data comes from data/initial/ and data/queries.csv (weeks 1-7 only).
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scipy.spatial import cKDTree
from bo_toolkit import (load_data, summarise, suggest, explore_far, check_point, candidates,
                        fit_source, fit_second_source, where_a_source_could_hide, to_submission)

UPTO_WEEK = 7   # data available when the week 8 queries were chosen

LOG_Y = {5, 7}   # skewed, all-positive outputs: model log(y)

# ---- Points proposed for week 8 ----
proposals = {
    1: [[0.95, 0.95]],                       # last place a stronger source could hide
    2: [[0.88, 0.15]],                       # second band at x1 = 0.88, lower x2
    3: [[0.52, 0.60, 0.45]],                 # one-input test on x2
    4: [[0.414, 0.422, 0.353, 0.425]],       # 0.01 step opposite the week 5 drop (F4 is noise-free)
    5: [[0.08, 0.999999, 0.999999, 0.999999]],
    6: [[0.523, 0.384, 0.709, 0.851, 0.0]],
    7: [[0.198, 0.07, 0.331, 0.285, 0.32, 0.73]],
    8: [[0.148, 0.102, 0.125, 0.128, 0.999999, 0.559, 0.236, 0.601]],
}
EXPLORE = {}
GAP_SEARCH = {}
LOCAL_SD = {6: 0.03, 7: 0.05, 8: 0.05, 4: 0.01}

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
