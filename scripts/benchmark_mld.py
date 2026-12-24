"""Mixed-layer depth of the entrainment benchmark runs, hour by hour (Step 8).

For each closure, the mixed-layer depth h is the depth of the interface with
the largest N^2 (Van Roekel et al. 2018). The ratio r of that largest N^2 to
the initial N0^2 is kept as a validity check: an entrainment interface is
sharper than the initial stratification (r above 1), so r at or below 1
means no interface exists and h is not meaningful. The Kato and Phillips
(1969) depth h = 1.05 u* t^(1/2) N0^(-1/2) uses u* and N0^2 from the output.

Usage: python3 benchmark_mld.py <runs_dir> <output_csv> [run ...]
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr

CLOSURES = sys.argv[3:] or ["keps", "komega", "my25", "kpp"]
runs = pathlib.Path(sys.argv[1]).expanduser()
out = pathlib.Path(sys.argv[2]).expanduser()

table = None
for c in CLOSURES:
    ds = xr.open_dataset(runs / c / f"{c}.nc")
    nn = ds["NN"][:, :, 0, 0].values          # N^2 on interfaces (time, interface)
    zi = ds["zi"][:, :, 0, 0].values          # interface heights, negative below surface
    k = nn.argmax(axis=1)                     # interface with the largest N^2
    n0sq = float(np.median(nn[0]))            # initial N0^2
    if table is None:
        hours = ((ds["time"] - ds["time"][0]) / np.timedelta64(1, "h")).values.round().astype(int)
        ustar = float(ds["u_taus"][-1, 0, 0])
        table = pd.DataFrame({"hour": hours,
                              "kp_m": 1.05 * ustar * np.sqrt(hours * 3600.0) / n0sq ** 0.25})
    table[f"{c}_m"] = -zi[np.arange(len(k)), k]
    table[f"{c}_r"] = nn.max(axis=1) / n0sq
    ds.close()

table = table[table.hour >= 1].round(2)
out.parent.mkdir(parents=True, exist_ok=True)
table.to_csv(out, index=False)
print(f"u* = {ustar:.4f} m/s, N0^2 = {n0sq:.2e} s^-2")
print(table.to_string(index=False))
print(f"{len(table)} rows written to {out}")
