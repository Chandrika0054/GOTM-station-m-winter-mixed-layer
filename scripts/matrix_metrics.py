"""Collect the winter metrics of the 36 Step 9 runs in one table.

Metrics, as fixed in docs/step9_design.md, from the daily mixed-layer depths
written by model_mld.py:
  febmar_median_m  median mixed-layer depth, February to March (main result)
  deepest_m        deepest daily value
  past_100m/200m   first day deeper than 100 m and 200 m, as a date and as
                   the number of days since the start of the run
  densest_kg_m3    highest daily potential density (sigma0, TEOS-10) at 10 m,
                   the density of the densest water formed in the mixed layer
The 10 m density is interpolated exactly as in model_mld.py.

Usage: python3 matrix_metrics.py <index_csv> <mld_dir> <runs_dir> <metrics_csv>
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr, gsw

LAT, LON, ZREF = 66.0, 2.0, 10.0
index = pd.read_csv(sys.argv[1])
mld_dir, runs, out_csv = (pathlib.Path(a).expanduser() for a in sys.argv[2:5])

def densest(path):
    """Highest daily sigma0 at 10 m and the day on which it occurs."""
    with xr.open_dataset(path) as ds:
        times = pd.to_datetime(ds.time.values)
        z, theta, sp = (v.values.reshape(len(times), -1) for v in (ds.z, ds.temp, ds.salt))
    SA = gsw.SA_from_SP(sp, gsw.p_from_z(z, LAT), LON, LAT)
    sigma = gsw.sigma0(SA, gsw.CT_from_pt(SA, theta))
    s10 = [np.interp(-ZREF, zk, sk) for zk, sk in zip(z, sigma)]   # z increases upwards
    k = int(np.argmax(s10))
    return s10[k], times[k].date()

rows = []
for r in index.itertuples():
    m = pd.read_csv(mld_dir / f"{r.run}.csv", parse_dates=["time"])
    row = {"run": r.run, "closure": r.closure, "layer_m": r.layer_m, "forcing": r.forcing,
           "offset_w_m2": r.offset_w_m2,
           "febmar_median_m": m[m.time.dt.month.isin([2, 3])].mld_m.median(),
           "deepest_m": m.mld_m.max(), "deepest_date": m.time[m.mld_m.idxmax()].date()}
    for depth in (100, 200):
        day = m.time[m.mld_m > depth].min()
        row[f"past_{depth}m"] = day.date()
        row[f"past_{depth}m_days"] = (day - m.time[0]).days
    row["densest_kg_m3"], row["densest_date"] = densest(runs / r.run / f"{r.run}.nc")
    rows.append(row)

table = pd.DataFrame(rows).round({"febmar_median_m": 3, "deepest_m": 3, "densest_kg_m3": 5})
table.to_csv(out_csv, index=False)
show = table.drop(columns=["closure", "layer_m", "forcing", "offset_w_m2", "past_100m_days", "past_200m_days"])
print(show.to_string(index=False, formatters={"febmar_median_m": "{:.1f}".format,
      "deepest_m": "{:.1f}".format, "densest_kg_m3": "{:.3f}".format}))
print(f"\n{len(table)} runs, missing values: {int(table.isna().sum().sum())}; written to {out_csv}")
