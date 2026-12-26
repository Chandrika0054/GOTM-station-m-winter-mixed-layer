"""Test whether the ranking of closure, grid and forcing is robust (Step 10).

Tests fixed in docs/step10_design.md, for the February to March median and the
deepest value:
  T1  equal levels: average over the four possible sets of three closures
      (after the subsampling of Bosshard et al. 2013)
  T2  without the 20 m grid
  T3  without KPP
  T4  forcing range of +5 and -5 W m-2, interpolated linearly between the runs
Rule: the ranking is robust for a metric only if the main analysis and all four
tests give the same order.

Usage: python3 robustness.py <metrics_csv> <robustness_csv>
"""
import sys
import pandas as pd
from anova_shares import direct, TERMS

MAIN = TERMS[:3]                                       # closure, grid, forcing
RANGE = 5.0                                            # W m-2, used in T4
t = pd.read_csv(sys.argv[1])

def smaller_forcing(t, metric):
    """Move the weak and strong runs towards ref, in proportion to the offset."""
    ref = t[t.forcing == "ref"].set_index(["closure", "layer_m"])[metric]
    new = t.copy()
    for i, r in t[t.forcing != "ref"].iterrows():
        base = ref[(r.closure, r.layer_m)]
        new.loc[i, metric] = base + (r[metric] - base) * RANGE / abs(r.offset_w_m2)
    return new

rows = []
for metric in ("febmar_median_m", "deepest_m"):
    subsets = [direct(t[t.closure != c], metric) for c in t.closure.unique()]
    cases = {"main": direct(t, metric), "T1": sum(subsets) / len(subsets),
             "T2": direct(t[t.layer_m != 20], metric), "T3": direct(t[t.closure != "kpp"], metric),
             "T4": direct(smaller_forcing(t, metric), metric)}
    print(f"{metric}: share of the spread (per cent)")
    print("  test  closure   grid  forcing  interactions  ranking")
    ranks = {}
    for name, s in cases.items():
        ranks[name] = " > ".join(s[MAIN].sort_values(ascending=False).index)
        print(f"  {name:4s}{s['closure']:9.2f}{s['grid']:7.2f}{s['forcing']:9.2f}{s[3:].sum():14.2f}  {ranks[name]}")
        rows.append({"metric": metric, "test": name, **s.round(4), "ranking": ranks[name]})
    changed = [name for name in ranks if ranks[name] != ranks["main"]]
    print("  RANKING ROBUST\n" if not changed else f"  RANKING NOT ROBUST, changed by {', '.join(changed)}\n")

pd.DataFrame(rows).to_csv(sys.argv[2], index=False)
print(f"written to {sys.argv[2]}")
