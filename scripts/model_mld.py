"""Mixed-layer depth from GOTM output, with the same criterion as the observations.

GOTM writes potential temperature (temp) and practical salinity (salt) on
its layer centres (z, negative below the surface). For every output time
this script computes TEOS-10 potential density (sigma0) with gsw and finds
the depth where density first exceeds its 10 m value by 0.03 kg/m3,
interpolating linearly between layers, exactly as observed_mld.py does
for the Station M profiles. It saves a table and prints a summary.

Usage: python3 model_mld.py <gotm_output.nc> <output_csv>
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr, gsw

LAT, LON = 66.0, 2.0
ZREF, DSIG = 10.0, 0.03

src = pathlib.Path(sys.argv[1]).expanduser()
out = pathlib.Path(sys.argv[2]).expanduser()
ds = xr.open_dataset(src)
times = pd.to_datetime(ds.time.values)
depth = -ds.z.values.reshape(len(times), -1)          # positive downwards
theta = ds.temp.values.reshape(len(times), -1)
sp = ds.salt.values.reshape(len(times), -1)

rows = []
for k, t in enumerate(times):
    o = np.argsort(depth[k])
    z, th, s = depth[k][o], theta[k][o], sp[k][o]
    p = gsw.p_from_z(-z, LAT)
    SA = gsw.SA_from_SP(s, p, LON, LAT)
    sig = gsw.sigma0(SA, gsw.CT_from_pt(SA, th))
    s_ref = np.interp(ZREF, z, sig)
    below = np.where((z > ZREF) & (sig >= s_ref + DSIG))[0]
    if len(below) == 0:
        rows.append((t, np.nan, True))                 # mixed to the bottom of the model
        continue
    i = below[0]
    z0, s0 = (ZREF, s_ref) if z[i - 1] < ZREF else (z[i - 1], sig[i - 1])
    rows.append((t, z0 + (s_ref + DSIG - s0) * (z[i] - z0) / (sig[i] - s0), False))

m = pd.DataFrame(rows, columns=["time", "mld_m", "mixed_to_bottom"])
out.parent.mkdir(parents=True, exist_ok=True)
m.to_csv(out, index=False)

print(f"{len(m)} model days, {str(times[0])[:16]} to {str(times[-1])[:16]}")
print(f"layers: {depth.shape[1]}, from {depth[0].min():.1f} to {depth[0].max():.1f} m")
print(f"first day MLD: {m.mld_m.iloc[0]:.1f} m;  days mixed to the bottom: {int(m.mixed_to_bottom.sum())}")
k = m.mld_m.idxmax()
print(f"deepest MLD: {m.mld_m.max():.0f} m on {m.time[k].date()}")
print(f"median MLD, February to March: {m[m.time.dt.month.isin([2, 3])].mld_m.median():.0f} m")
print("\nmonthly median MLD (m):")
print(m.set_index("time").mld_m.resample("MS").median().round(0).to_string())
print("\nsaved", out)
