"""Collect every number of the report in one table, with its source file (Step 10).

No value is typed by hand: each one is read or calculated from a result file.
The crossing points in section 7 were calculated after the robustness tests
were known. They were not part of docs/step10_design.md.

Usage: python3 scripts/report_numbers.py <processed_dir> <numbers_csv>
"""
import sys, pathlib
import numpy as np, pandas as pd
from anova_shares import direct, TERMS

folder = pathlib.Path(sys.argv[1])
NAMES = {"keps": "k-epsilon", "kpp": "KPP", "komega": "k-omega", "my25": "Mellor-Yamada 2.5"}
METRIC = {"febmar_median_m": "February to March median", "deepest_m": "deepest value"}
rows = []

def read(name, **kw):
    return pd.read_csv(folder / f"{name}.csv", **kw)

def add(section, what, value, unit, digits, source):
    text = value if isinstance(value, str) else f"{value:.{digits}f}"
    rows.append({"section": section, "what": what, "value": text, "unit": unit, "source": source + ".csv"})

# 1 observations, baseline winter
src, s = "station_m_observed_mld", "1 observations"
o = read(src, parse_dates=["time"]).dropna(subset=["mld_m"])
o = o[(o.time >= "2002-09-01") & (o.time < "2003-06-01")]
deep, late = o.loc[o.mld_m.idxmax()], o[o.time.dt.month.isin([2, 3])]
add(s, "deepest single profile", deep.mld_m, "m", 0, src)
add(s, "date of the deepest profile", deep.time.strftime("%Y-%m-%d"), "", 0, src)
add(s, "February to March profiles", len(late), "profiles", 0, src)
add(s, "February to March median of the profiles", late.mld_m.median(), "m", 0, src)

# 2 grid convergence of k-epsilon (Richardson extrapolation, Celik et al. 2008)
src, s = "step7_grid_metrics", "2 grid convergence"
g = read(src)
g = g[g.dt_s == 3600].set_index("layer_m")
for m, name in METRIC.items():
    fine, mid, coarse = g.loc[2, m], g.loc[4, m], g.loc[8, m]
    p = np.log(abs((coarse - mid) / (mid - fine))) / np.log(2)
    add(s, f"{name}, 4 m grid", mid, "m", 1, src)
    add(s, f"{name}, extrapolated", fine + (fine - mid) / (2**p - 1), "m", 1, src)
    add(s, f"{name}, grid convergence index", 125 * abs((mid - fine) / fine) / (2**p - 1), "%", 2, src)

# 3 verification: benchmark and Papa
src, s = "step8_benchmark_metrics", "3 verification"
used = {"keps": "keps", "kpp": "kpp", "komega_nolim": "komega", "my25e9": "my25"}
b = read(src).set_index("run")
add(s, "Kato-Phillips depth at 24 h", b.kp24_m.iloc[0], "m", 1, src)
for run, c in used.items():
    add(s, f"{NAMES[c]}, benchmark depth error", b.error_pct[run], "%", 1, src)
src = "step8_papa_metrics"
b = read(src).set_index("run")
for run, c in used.items():
    add(s, f"{NAMES[c]}, SST RMSE at Papa", b.sst_rmse_C[run], "deg C", 2, src)

# 4 model against observations at Station M
src, s = "step8_station_m_metrics", "4 model against observations"
b = read(src).set_index("run")
for run, c in used.items():
    add(s, f"{NAMES[c]}, bias September to February", b.bias_sep_feb_m[run], "m", 1, src)
    add(s, f"{NAMES[c]}, RMSE September to February", b.rmse_sep_feb_m[run], "m", 1, src)
add(s, "k-epsilon, bias March to May", b.bias_mar_may_m["keps"], "m", 0, src)
add(s, "k-epsilon, RMSE March to May", b.rmse_mar_may_m["keps"], "m", 0, src)

# 5 the 36 runs
src, s = "step9_matrix_metrics", "5 the 36 runs"
t = read(src)
add(s, "number of runs", len(t), "runs", 0, src)
for m, name in METRIC.items():
    add(s, f"{name}, smallest", t[m].min(), "m", 1, src)
    add(s, f"{name}, largest", t[m].max(), "m", 1, src)
    for f, label in [("closure", "closures"), ("layer_m", "grids"), ("forcing", "forcing levels")]:
        level = t.groupby(f)[m].mean()
        add(s, f"{name}, span across {label}", level.max() - level.min(), "m", 1, src)
r = t[t.forcing == "ref"].pivot(index="closure", columns="layer_m", values="febmar_median_m")
for c, name in NAMES.items():
    add(s, f"{name}, median 20 m minus 4 m grid (ERA5)", r.loc[c, 20] - r.loc[c, 4], "m", 1, src)
w = t.pivot(index=["closure", "forcing"], columns="layer_m", values="febmar_median_m").drop("kpp")
add(s, "largest 20 m to 4 m difference without KPP", (w[20] - w[4]).abs().max(), "m", 1, src)
k = read("step9_kpp_2m_metrics").set_index("forcing")
h = t[(t.closure == "kpp") & (t.layer_m == 4)].set_index("forcing")
worst = max((100 * (h[m] / k[m] - 1)).abs().max() for m in METRIC)
add(s, "KPP, largest 4 m to 2 m difference", worst, "%", 2, "step9_kpp_2m_metrics")

# 6 shares of the spread
src, s = "step10_variance_shares", "6 shares of the spread"
v = read(src, index_col=0)
LABEL = {**METRIC, "past_100m_days": "days to pass 100 m", "past_200m_days": "days to pass 200 m",
         "densest_kg_m3": "densest water"}
for m, name in LABEL.items():
    for term in TERMS[:4]:
        add(s, f"{name}, {term}", v.loc[m, term], "%", 1, src)
    add(s, f"{name}, other interactions", v.loc[m, TERMS[4:]].sum(), "%", 1, src)

# 7 robustness, and the forcing range at which closure and forcing have equal shares
src, s = "step10_robustness", "7 robustness"
q = read(src)
for m, name in METRIC.items():
    a = q[q.metric == m].set_index("test")
    changed = [i for i in a.index if a.ranking[i] != a.ranking["main"]]
    add(s, f"{name}, ranking", a.ranking["main"], "", 0, src)
    add(s, f"{name}, tests that change the ranking", ", ".join(changed) or "none", "", 0, src)
    for term in TERMS[:3]:
        add(s, f"{name}, T4 share of {term}", a.loc["T4", term], "%", 1, src)

def lead(size, m):
    """Forcing share minus closure share if the forcing range were +size and -size W m-2."""
    ref = t[t.forcing == "ref"].set_index(["closure", "layer_m"])[m]
    base = pd.Series([ref[key] for key in zip(t.closure, t.layer_m)], t.index)
    share = direct(t.assign(y=base + (t[m] - base) * size / 15), "y")
    return share["forcing"] - share["closure"]

for m, name in METRIC.items():
    low, high = 1.0, 15.0
    assert lead(low, m) < 0 < lead(high, m)
    for _ in range(40):
        middle = (low + high) / 2
        low, high = (middle, high) if lead(middle, m) < 0 else (low, middle)
    add(s, f"{name}, equal shares at forcing of +/-", high, "W m-2", 1, "step9_matrix_metrics")

# 8 literature search
src, s = "step10_search_counts", "8 literature search"
for line in read(src).itertuples():
    add(s, line.step, line.papers, "papers", 0, src)

n = pd.DataFrame(rows)
n.to_csv(sys.argv[2], index=False)
for section, part in n.groupby("section", sort=False):
    print(f"\n{section}")
    for x in part.itertuples():
        print(f"  {x.what:55s}{x.value:>12s} {x.unit}")
print(f"\n{len(n)} numbers, {n.source.nunique()} source files, empty values: {(n.value == 'nan').sum()}")
print(f"written to {sys.argv[2]}")
