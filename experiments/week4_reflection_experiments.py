"""
Week 4 reflection experiments: neural-network surrogate vs GP vs linear regression,
input gradients at the best point, and good/bad classification with
logistic regression, SVMs and a neural-network classifier.
Uses data up to week 3. Run from the repository root: python experiments/week4_reflection_experiments.py
"""
import warnings
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sklearn.neural_network import MLPRegressor, MLPClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import LeaveOneOut
from sklearn.metrics import accuracy_score, balanced_accuracy_score
from sklearn.gaussian_process import GaussianProcessRegressor
from bo_toolkit import load_data, fit_gp

warnings.filterwarnings("ignore")

FUNCTIONS = [2, 4, 8]   # 2D with few points, 4D bowl, 8D near-linear


# ---------- regression surrogates ----------

def nn_ensemble(hidden, alpha, seeds):
    """Several small networks with different random starts; predictions are averaged."""
    return [make_pipeline(StandardScaler(),
                          MLPRegressor(hidden_layer_sizes=hidden, activation="tanh", alpha=alpha,
                                       solver="lbfgs", max_iter=5000, random_state=s))
            for s in range(seeds)]


def fit_ensemble(models, X, y):
    mu, sd = y.mean(), y.std()
    for m in models:
        m.fit(X, (y - mu) / sd)
    return lambda Z: np.mean([m.predict(Z) for m in models], axis=0) * sd + mu


def loo_r2(build, X, y):
    """Leave-one-out R² for any model-building function."""
    preds = []
    for tr, te in LeaveOneOut().split(X):
        preds.append(build(X[tr], y[tr])(X[te])[0])
    preds = np.array(preds)
    return 1 - np.sum((y - preds) ** 2) / np.sum((y - y.mean()) ** 2)


def input_gradient(predict, x, h=0.02):
    """How fast the prediction changes with each input at x (central differences).
    This is the same quantity backpropagation computes with respect to the inputs."""
    g = []
    for j in range(len(x)):
        e = np.zeros(len(x)); e[j] = h
        up, dn = np.clip(x + e, 0, 1), np.clip(x - e, 0, 1)
        g.append((predict(up[None])[0] - predict(dn[None])[0]) / (up[j] - dn[j]))
    return np.array(g)


NN_CONFIGS = {"small NN (8 units, strong reg)": ((8,), 1e-1),
              "medium NN (16x16)": ((16, 16), 1e-2),
              "large NN (32x32, weak reg)": ((32, 32), 1e-4)}

# ---------- classifiers ----------

CLASSIFIERS = {
    "logistic": lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)),
    "logistic+squares": lambda: make_pipeline(PolynomialFeatures(2, include_bias=False), StandardScaler(),
                                              LogisticRegression(max_iter=2000)),
    "linear SVM (soft)": lambda: make_pipeline(StandardScaler(), SVC(kernel="linear", C=1.0)),
    "RBF SVM (soft)": lambda: make_pipeline(StandardScaler(), SVC(kernel="rbf", C=1.0, gamma="scale")),
    "NN classifier": lambda: make_pipeline(StandardScaler(), MLPClassifier(
        hidden_layer_sizes=(16, 16), activation="tanh", alpha=1e-2, solver="lbfgs",
        max_iter=5000, random_state=0)),
}

for fn in FUNCTIONS:
    X, y = load_data(fn, upto_week=3)
    print(f"\n===== Function {fn}: {len(y)} points =====")

    # 1. Surrogate accuracy on held-out points
    print(" LOO R² linear:", round(loo_r2(lambda A, b: LinearRegression().fit(A, b).predict, X, y), 2))
    gp = fit_gp(X, y)
    fixed = lambda A, b: GaussianProcessRegressor(kernel=gp.kernel_, optimizer=None,
                                                  normalize_y=True).fit(A, b).predict
    print(" LOO R² GP:", round(loo_r2(fixed, X, y), 2))
    for name, (h, a) in NN_CONFIGS.items():
        r = loo_r2(lambda A, b: fit_ensemble(nn_ensemble(h, a, 3), A, b), X, y)
        print(f" LOO R² {name}:", round(r, 2))

    # 2. Input gradients at the best point
    b = np.argmax(y)
    nn = fit_ensemble(nn_ensemble((16, 16), 1e-2, 10), X, y)
    print(" best point", np.round(X[b], 3), "->", round(y[b], 4))
    print(" gradient NN :", np.round(input_gradient(nn, X[b]), 2))
    print(" gradient GP :", np.round(input_gradient(gp.predict, X[b]), 2))
    print(" linear coef :", np.round(LinearRegression().fit(X, y).coef_, 2))

    # 3. Good (top 30%) vs bad classification
    thr = np.quantile(y, 0.7)
    lab = (y >= thr).astype(int)
    print(f" good = top 30% (y >= {thr:.4g}): {lab.sum()} good of {len(y)}")
    for name, make in CLASSIFIERS.items():
        p = []
        for tr, te in LeaveOneOut().split(X):
            if len(set(lab[tr])) < 2:
                p.append(lab[tr][0]); continue
            p.append(make().fit(X[tr], lab[tr]).predict(X[te])[0])
        p = np.array(p)
        print(f"  {name:18} accuracy {accuracy_score(lab, p):.2f}  balanced {balanced_accuracy_score(lab, p):.2f}"
              f"  missed good {int(((p == 0) & (lab == 1)).sum())}  false good {int(((p == 1) & (lab == 0)).sum())}")

    # 4. Support vectors of the RBF SVM, with their rank by output
    svm = CLASSIFIERS["RBF SVM (soft)"]().fit(X, lab)
    rank = np.empty(len(y), int); rank[np.argsort(-y)] = np.arange(1, len(y) + 1)
    sv = svm[-1].support_
    print(f"  RBF SVM support vectors: {len(sv)} of {len(y)}")
    for i in sv:
        print(f"    {np.round(X[i], 3)}  y {y[i]:.4g}  {'good' if lab[i] else 'bad '}  rank {rank[i]}")
