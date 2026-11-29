"""Create GOTM initial temperature and salinity profiles for Station M.

Takes a good Station M profile from on or after 1 September 2002 that
reaches from 10 m or shallower to at least 1000 m with at least 10 levels:
the profile on the date given as the third argument, or else the first
such profile. It writes the profile in the GOTM layout used by ows_papa:
a header line (date and time of the profile, number of levels, 2 = listed
from the surface down), then one line per level with the height z in
metres (negative below the surface) and the value. GOTM treats temperature
as potential temperature, so the observed in-situ temperature is converted
to potential temperature (reference pressure 0 dbar, TEOS-10 via gsw);
salinity is written as observed (practical salinity).
The model start in gotm.yaml must equal the date and time in the header.

Usage: python3 make_initial_profiles.py <station_m_ctd_file> <model_dir> [YYYY-MM-DD]
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr, gsw

START = pd.Timestamp("2002-09-01 00:00:00")
src = pathlib.Path(sys.argv[1]).expanduser()
out = pathlib.Path(sys.argv[2]).expanduser()
day = pd.Timestamp(sys.argv[3]).date() if len(sys.argv) > 3 else None

ds = xr.open_dataset(src)
df = pd.DataFrame({"time": pd.to_datetime(ds.TIME.values).round("min"),
                   "z": ds.DEPH.values.ravel(), "T": ds.TEMP.values.ravel(),
                   "S": ds.PSAL.values.ravel(),
                   "tq": ds.TEMP_QC.values.ravel(), "sq": ds.PSAL_QC.values.ravel()})
good = df[(df.tq == 1) & (df.sq == 1)].dropna(subset=["z", "T", "S"])
good = good[good.time >= START]

summary = good.groupby("time").agg(levels=("z", "nunique"), zmin=("z", "min"), zmax=("z", "max"))
ok = summary[(summary.zmin <= 10) & (summary.zmax >= 1000) & (summary.levels >= 10)]
print("First candidate profiles on or after", START.date())
print(ok.head(5).to_string())
if day is not None:
    ok = ok[ok.index.date == day]
if ok.empty:
    sys.exit("No profile meets the criteria")

t0 = ok.index[0]
p = good[good.time == t0].groupby("z", as_index=False)[["T", "S"]].mean().sort_values("z")
pres = gsw.p_from_z(-p.z.values, 66.0)
SA = gsw.SA_from_SP(p.S.values, pres, 2.0, 66.0)
p["theta"] = gsw.pt0_from_t(SA, p["T"].values, pres)
print(f"\nUsing the profile of {t0}: {len(p)} levels, {p.z.min():.0f} to {p.z.max():.0f} m")
print(p.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

stamp = t0.strftime("%Y/%m/%d %H:%M:%S")
for name, col in [("t_prof_file.dat", "theta"), ("s_prof_file.dat", "S")]:
    with open(out / name, "w") as f:
        f.write(f"{stamp}  {len(p)} 2\n")
        for z, v in zip(p.z, p[col]):
            f.write(f"{-z + 0.0:10.4f}  {v:10.4f}\n")
    print("written", out / name)
print(f"\nSet the model start in gotm.yaml to {t0.strftime('%Y-%m-%d %H:%M:%S')}")
