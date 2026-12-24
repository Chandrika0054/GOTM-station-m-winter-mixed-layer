"""Apply the rules of the design note to the 36 Step 9 runs.

Physical check: for each closure and grid, the February to March median
should deepen from weak to ref to strong.
2 m rule: a closure is rerun at 2 m if its February to March median or its
deepest value differs by more than 5 per cent between the 8 m and 4 m grids
at any forcing level (difference relative to the finer grid, as in Step 7).

Usage: python3 matrix_checks.py <metrics_csv>
"""
import sys
import pandas as pd

LIMIT = 5.0                                            # per cent
LEVELS = ["weak", "ref", "strong"]
t = pd.read_csv(sys.argv[1]).set_index(["closure", "layer_m", "forcing"])

print("Physical check: February to March median (m) and its change per step")
passed = 0
for closure in t.index.unique("closure"):
    for dz in (20, 8, 4):
        weak, ref, strong = (t.loc[(closure, dz, f), "febmar_median_m"] for f in LEVELS)
        ok = weak < ref < strong
        passed += ok
        print(f"  {closure:7s}{dz:3d} m {weak:7.1f}{ref:7.1f}{strong:7.1f}   "
              f"weak to ref {ref - weak:+5.1f}   ref to strong {strong - ref:+5.1f}   {'ok' if ok else 'EXCEPTION'}")
print(f"  {passed} of 12 combinations deepen at both steps")

print("\n2 m rule: difference between the 8 m and 4 m grids (per cent of the 4 m value)")
for closure in t.index.unique("closure"):
    worst = 0.0
    for metric, label in [("febmar_median_m", "median "), ("deepest_m", "deepest")]:
        diff = [100 * (t.loc[(closure, 8, f), metric] / t.loc[(closure, 4, f), metric] - 1) for f in LEVELS]
        worst = max(worst, *map(abs, diff))
        print(f"  {closure:7s}{label}  " + "  ".join(f"{f} {d:+5.2f}" for f, d in zip(LEVELS, diff)))
    print(f"  {closure:7s}largest {worst:.2f}: {'RERUN AT 2 m' if worst > LIMIT else 'no rerun needed'}")
