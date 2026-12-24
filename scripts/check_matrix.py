"""Check the output of the 36 Step 9 runs before any result is calculated.

For every run of the index table: 262 daily output times, the full number of
layers down to 1,000 m, no missing temperature or salinity, and a mean heat
flux that differs from the k-epsilon 4 m ref run by exactly the planned offset.

Usage: python3 check_matrix.py <index_csv> <runs_dir>
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr

index = pd.read_csv(sys.argv[1])
runs = pathlib.Path(sys.argv[2]).expanduser()

def read(name):
    with xr.open_dataset(runs / name / f"{name}.nc") as ds:
        secs = float((ds.time[-1] - ds.time[0]) / np.timedelta64(1, "s"))
        heat = ds.int_heat.values.ravel()
        return {"times": ds.time.size, "layers_saved": ds.sizes["z"],
                "bottom_m": round(float(-ds.zi.min()), 1),
                "missing": int(ds.temp.isnull().sum() + ds.salt.isnull().sum()),
                "mean_heat": float(heat[-1] - heat[0]) / secs}

ref = read("keps_4m_ref")["mean_heat"]
rows = []
for r in index.itertuples():
    out = read(r.run)
    out["offset_found"] = out["mean_heat"] - ref
    good = (out["times"] == 262 and out["layers_saved"] == r.layers and out["bottom_m"] == 1000
            and out["missing"] == 0 and abs(out["offset_found"] - r.offset_w_m2) < 0.01)
    rows.append({"run": r.run, **out, "check": "ok" if good else "PROBLEM"})
table = pd.DataFrame(rows).round({"mean_heat": 2, "offset_found": 2})
table["offset_found"] += 0.0                           # prints -0.0 as 0.0
print(table.to_string(index=False))
good = int((table.check == "ok").sum())
print(f"\n{good} of {len(table)} runs ok")
print("OUTPUT CHECK PASSED" if good == len(table) == 36 else "OUTPUT CHECK FAILED")
