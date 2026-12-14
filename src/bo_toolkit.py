"""
Utility functions for the BBO capstone.

Everything used for the weekly analysis lives here:
  - loading each function's data set (initial points + data/queries.csv)
  - fitting and validating a Gaussian process
  - scoring candidate points with acquisition functions
  - searching near the best point, or far from it for exploration
  - checking predictions at specific points
  - the single-source model used for Function 1
  - formatting queries for the portal
"""

import csv
import warnings
from pathlib import Path
import numpy as np
from scipy.stats import norm
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel, ConstantKernel as C
from sklearn.model_selection import LeaveOneOut


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[1]
INITIAL_DIR = REPO_ROOT / "data" / "initial"
QUERIES_CSV = REPO_ROOT / "data" / "queries.csv"


def parse_query(text):
    """'0.123456-0.654321' -> array([0.123456, 0.654321])"""
    return np.array([float(v) for v in text.split("-")])


def load_data(fn, upto_week=None, initial_dir=INITIAL_DIR, queries_csv=QUERIES_CSV):
    """
    Initial data for function `fn` plus every weekly query with a result,
    read from data/queries.csv. `upto_week` limits it to weeks 1..upto_week,
    so any past week's analysis can be rerun exactly as it was.
    """
    X = np.load(Path(initial_dir) / f"function_{fn}" / "initial_inputs.npy")
    y = np.load(Path(initial_dir) / f"function_{fn}" / "initial_outputs.npy")
    with open(queries_csv, newline="") as f:
        rows = [r for r in csv.DictReader(f) if int(r["function"]) == fn]
    for r in sorted(rows, key=lambda r: int(r["week"])):
        if r["output"] == "" or (upto_week is not None and int(r["week"]) > upto_week):
            continue
        X = np.vstack([X, parse_query(r["query"])])
        y = np.append(y, float(r["output"]))
    return X, y


def load_function(fn, weekly_inputs, weekly_outputs, folder="function_{}"):
    """Older loader (weekly lists pasted into each script). Kept for reference; use load_data."""
    """
    Initial data for function `fn` plus every weekly query and result.

    weekly_inputs  : list of weeks; each week is a list of 8 arrays (one per function)
    weekly_outputs : list of weeks; each week is a list of 8 numbers
    """
    X = np.load(f"{folder.format(fn)}/initial_inputs.npy")
    y = np.load(f"{folder.format(fn)}/initial_outputs.npy")
    for week_x, week_y in zip(weekly_inputs, weekly_outputs):
        X = np.vstack([X, np.asarray(week_x[fn - 1], dtype=float)])
        y = np.append(y, week_y[fn - 1])
    return X, y


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

def fit_gp(X, y, nu=2.5, seed=0):
    """GP with one length scale per input (shows which inputs matter) and a noise term."""
    d = X.shape[1]
    kernel = (C(1.0, (1e-2, 1e2))
              * Matern(length_scale=[0.3] * d, length_scale_bounds=(0.05, 5), nu=nu)
              + WhiteKernel(noise_level=1e-3, noise_level_bounds=(1e-6, 1)))
    gp = GaussianProcessRegressor(kernel=kernel, normalize_y=True,
                                  n_restarts_optimizer=25, random_state=seed)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        gp.fit(X, y)
    return gp


def loo_r2(gp, X, y):
    """Leave-one-out R²: refit without each point in turn and predict it.
    Near 1 = trustworthy; near 0 or negative = don't follow the model."""
    preds = []
    for train, test in LeaveOneOut().split(X):
        g = GaussianProcessRegressor(kernel=gp.kernel_, optimizer=None, normalize_y=True)
        g.fit(X[train], y[train])
        preds.append(g.predict(X[test])[0])
    preds = np.array(preds)
    return 1 - np.sum((y - preds) ** 2) / np.sum((y - y.mean()) ** 2)


def transform(y, log_y):
    """Model log(y) for skewed, all-positive outputs (Functions 5 and 7)."""
    return np.log(y) if log_y else y


def back(v, log_y):
    """Undo the log transform for display."""
    return np.exp(v) if log_y else v


# ---------------------------------------------------------------------------
# Acquisition
# ---------------------------------------------------------------------------

def acquisition_scores(mean, std, best, beta=1.96):
    """Three scores per candidate:
       mean - pure exploitation
       UCB  - mean + beta * std (optimistic; leans toward exploration)
       EI   - expected amount by which the point beats the current best"""
    z = (mean - best) / np.maximum(std, 1e-9)
    ei = (mean - best) * norm.cdf(z) + std * norm.pdf(z)
    return {"mean": mean, "UCB": mean + beta * std, "EI": ei}


def candidates(d, n=300_000, around=None, sd=0.05, seed=0):
    """Random candidate points in [0, 1)^d, either everywhere or clustered around a point."""
    rng = np.random.default_rng(seed)
    if around is None:
        return rng.random((n, d))
    return np.clip(around + rng.normal(0, sd, (n, d)), 0, 0.999999)


def suggest(gp, X, y_fit, log_y=False, local_sd=0.05, seed=0):
    """Best candidate under each acquisition function, searched globally and near the best point."""
    b = np.argmax(y_fit)
    out = {}
    for where, cand in [("global", candidates(X.shape[1], seed=seed)),
                        ("local", candidates(X.shape[1], around=X[b], sd=local_sd, seed=seed + 1))]:
        mean, std = gp.predict(cand, return_std=True)
        for name, score in acquisition_scores(mean, std, y_fit.max()).items():
            i = np.argmax(score)
            out[f"{where} {name}"] = dict(x=cand[i], pred=back(mean[i], log_y), sd=std[i],
                                          dist=np.linalg.norm(cand[i] - X[b]))
    return out


def explore_far(gp, X, y_fit, min_dist=0.35, log_y=False, beta=1.96, seed=0):
    """Exploration: best UCB and best mean among points at least `min_dist` from the best point."""
    b = np.argmax(y_fit)
    cand = candidates(X.shape[1], n=400_000, seed=seed)
    mean, std = gp.predict(cand, return_std=True)
    far = np.linalg.norm(cand - X[b], axis=1) > min_dist
    tree = cKDTree(X)
    out = {}
    for name, score in [("UCB", mean + beta * std), ("mean", mean)]:
        i = np.argmax(np.where(far, score, -np.inf))
        out[name] = dict(x=cand[i], pred=back(mean[i], log_y), sd=std[i],
                         dist=np.linalg.norm(cand[i] - X[b]), nearest=tree.query(cand[i])[0])
    return out


def check_point(gp, X, y_fit, point, log_y=False):
    """Prediction at a specific point, plus distance to the best point and to the nearest data."""
    p = np.asarray(point, dtype=float).reshape(1, -1)
    m, s = gp.predict(p, return_std=True)
    b = np.argmax(y_fit)
    res = dict(pred=back(m[0], log_y), sd=s[0],
               dist=np.linalg.norm(p[0] - X[b]), nearest=cKDTree(X).query(p[0])[0])
    if log_y:  # 1-sd range on the original scale
        res["range"] = (np.exp(m[0] - s[0]), np.exp(m[0] + s[0]))
    return res


# ---------------------------------------------------------------------------
# Function 1: single narrow source, fitted to log-magnitudes
# ---------------------------------------------------------------------------

def fit_source(X, y, centre_guess=(0.68, 0.70), radius=0.32):
    """Fit log10(y) = P - k * distance² to the positive readings near a guessed centre.
    Returns centre, peak value and width."""
    pos = y > 0
    Xp, Lp = X[pos], np.log10(y[pos])
    near = np.linalg.norm(Xp - np.array(centre_guess), axis=1) < radius
    Xn, Ln = Xp[near], Lp[near]

    def resid(p):
        P, k, cx, cy = p
        return P - k * ((Xn[:, 0] - cx) ** 2 + (Xn[:, 1] - cy) ** 2) - Ln

    best = None
    for cx in np.linspace(0.05, 0.95, 10):          # several starts, keep the best fit
        for cy in np.linspace(0.05, 0.95, 10):
            r = least_squares(resid, [0, 1000, cx, cy], bounds=([-5, 1, 0, 0], [5, 1e5, 1, 1]))
            if best is None or r.cost < best.cost:
                best = r
    P, k, cx, cy = best.x
    return dict(centre=(cx, cy), peak=10 ** P, log_peak=P, k=k,
                width=np.sqrt(1 / (2 * k * np.log(10))), residuals=best.fun)


def explained_by_source(X, y, src):
    """For every reading: its log10 magnitude and what the fitted source predicts.
    Large gaps point to something the single source can't explain."""
    pred = src["log_peak"] - src["k"] * np.sum((X - np.array(src["centre"])) ** 2, axis=1)
    return [(x, "+" if v > 0 else "-", np.log10(abs(v)), p) for x, v, p in zip(X, y, pred)]


def fit_second_source(X, y, src, min_gap=20):
    """Readings much stronger than the main source predicts (by more than `min_gap`
    orders of magnitude) point to another source. Fit one with the same width."""
    info = explained_by_source(X, y, src)
    keep = [(x, a) for x, sign, a, p in info if a - p > min_gap]
    if len(keep) < 3:
        return None
    U = np.array([x for x, _ in keep]); L = np.array([a for _, a in keep])
    k = src["k"]

    def resid(p):
        P, cx, cy = p
        return P - k * ((U[:, 0] - cx) ** 2 + (U[:, 1] - cy) ** 2) - L

    best = None
    for cx in np.linspace(0, 1, 11):
        for cy in np.linspace(0, 1, 11):
            r = least_squares(resid, [0, cx, cy], bounds=([-5, 0, 0], [5, 1, 1]))
            if best is None or r.cost < best.cost:
                best = r
    P, cx, cy = best.x
    return dict(centre=(cx, cy), peak=10 ** P, log_peak=P, readings=U, residuals=best.fun)


def where_a_source_could_hide(X, y, k, beat, n_grid=201):
    """Grid points where a source of the same width, strong enough to beat `beat`,
    would still be consistent with every reading so far (each reading caps how strong
    a nearby source can be). Returns those points and, for each, how strong it could be."""
    g = np.linspace(0, 1, n_grid)
    G = np.array([(a, b) for a in g for b in g])
    L = np.log10(np.abs(y))
    d2 = ((G[:, None, :] - X[None, :, :]) ** 2).sum(-1)
    max_log_peak = (L[None, :] + k * d2).min(axis=1)
    ok = max_log_peak > np.log10(beat)
    return G[ok], max_log_peak[ok]


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def to_submission(x):
    """Portal format: six decimals, hyphen-separated, kept inside [0, 1)."""
    return "-".join(f"{min(max(v, 0.0), 0.999999):.6f}" for v in x)


def summarise(fn, X, y, log_y=False):
    """Fit, validate and print everything used to choose a query for one function."""
    y_fit = transform(y, log_y)
    gp = fit_gp(X, y_fit)
    b = np.argmax(y)
    print(f"\n=== Function {fn}: {len(y)} points, {X.shape[1]} inputs ===")
    print("Kernel:", gp.kernel_)
    print(f"Leave-one-out R²: {loo_r2(gp, X, y_fit):.2f}")
    print(f"Best so far: {np.round(X[b], 3)} -> {y[b]:.6g}")
    for k, r in suggest(gp, X, y_fit, log_y).items():
        print(f"  {k:12} {np.round(r['x'], 3)}  pred {r['pred']:.4g}  sd {r['sd']:.3f}  dist {r['dist']:.2f}")
    return gp, y_fit
