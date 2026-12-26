"""Divide the spread between the 36 Step 9 runs into shares (Step 10).

Three-way analysis of variance of the balanced design, after Yip et al. (2011),
as fixed in docs/step10_design.md: three main effects, three two-way
interactions and one three-way interaction. The share of a term is its sum of
squares divided by the total sum of squares. The runs are deterministic, so
there are no significance tests.

Each share is calculated twice: directly from the level means, and with a
least-squares fit in statsmodels.

Usage: python3 anova_shares.py test
       python3 anova_shares.py <metrics_csv> <shares_csv>
"""
import sys, itertools
import pandas as pd
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

FACTORS = ["closure", "layer_m", "forcing"]
TERMS = ["closure", "grid", "forcing", "closure x grid", "closure x forcing",
         "grid x forcing", "closure x grid x forcing"]
METRICS = ["febmar_median_m", "deepest_m", "past_100m_days", "past_200m_days", "densest_kg_m3"]
LIMIT = 0.01                                           # percentage points

def direct(t, metric):
    """Shares in per cent from the level means."""
    y = t[metric] - t[metric].mean()
    mean = lambda *factors: y.groupby([t[f] for f in factors]).transform("mean")
    parts = [mean(f) for f in FACTORS]                 # main effects
    for i, j in [(0, 1), (0, 2), (1, 2)]:              # what a pair adds to its main effects
        parts.append(mean(FACTORS[i], FACTORS[j]) - parts[i] - parts[j])
    parts.append(y - sum(parts))                       # what remains
    return pd.Series([100 * (p**2).sum() / (y**2).sum() for p in parts], TERMS)

def fitted(t, metric):
    """The same shares from a least-squares fit; its residual is the three-way term."""
    fit = ols(f"{metric} ~ (C(closure) + C(layer_m) + C(forcing))**2", data=t).fit()
    ss = anova_lm(fit)["sum_sq"]
    return pd.Series(100 * ss.values / ss.sum(), TERMS)

def known_table():
    """36 invented values with shares of 18, 9, 48, 12, 3, 8 and 2 per cent."""
    rows = []
    for i, j, k in itertools.product(range(4), range(3), range(3)):
        a, g, f = [1, -1, -1, 1][i], [-1, 0, 1][j], [-1, 0, 1][k]
        y = 200 + [-2, -2, 2, 2][i] + [-2, 1, 1][j] + 4 * f + 2 * a * g + a * f + 2 * g * f + a * g * f
        rows.append({"closure": f"c{i}", "layer_m": j, "forcing": f"f{k}", "y": float(y)})
    return pd.DataFrame(rows), pd.Series([18, 9, 48, 12, 3, 8, 2], TERMS, dtype=float)

if __name__ == "__main__":
    if sys.argv[1] == "test":
        t, known = known_table()
        r = pd.DataFrame({"known": known, "direct": direct(t, "y"), "statsmodels": fitted(t, "y")})
        print(r.round(4).to_string())
        worst = r.sub(known, axis=0).abs().max().max()
        print(f"\nlargest difference from the known answer: {worst:.4f} percentage points")
        print("KNOWN-ANSWER TEST " + ("PASSED" if worst <= LIMIT else "FAILED"))
        sys.exit()
    t = pd.read_csv(sys.argv[1])
    shares = pd.DataFrame({m: direct(t, m) for m in METRICS})
    check = pd.DataFrame({m: fitted(t, m) for m in METRICS})
    print("Share of the spread between the runs (per cent)")
    print(shares.round(2).to_string())
    total, worst = (shares.sum() - 100).abs().max(), (shares - check).abs().max().max()
    print(f"\nlargest distance of a column total from 100: {total:.4f}")
    print(f"largest difference from statsmodels: {worst:.4f} percentage points")
    print("CHECKS " + ("PASSED" if max(total, worst) <= LIMIT else "FAILED"))
    shares.T.round(4).rename_axis("metric").to_csv(sys.argv[2])
    print(f"written to {sys.argv[2]}")
