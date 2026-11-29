"""Convert ERA5 hourly fluxes at Station M into GOTM prescribed-flux input files.

Writes, in the same layout as the ows_papa case:
  heatflux_file.dat      sensible + latent + net longwave  [W m-2, positive into the ocean]
  swr_file.dat           net shortwave                     [W m-2]
  momentumflux_file.dat  eastward and northward stress     [Pa]
  sst_file.dat           sea surface temperature           [Celsius]
ERA5 accumulations are J m-2 (or N m-2 s) per hour, so each is divided by 3600.
ERA5 uses downward-positive fluxes, the same sign convention as GOTM.

Usage: python era5_to_gotm.py <output_dir> era5_stationM_*.nc
"""
import sys, pathlib
import numpy as np
import xarray as xr

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
parts = [xr.open_dataset(f) for f in sorted(sys.argv[2:])]
tname = "valid_time" if "valid_time" in parts[0].dims else "time"
ds = xr.concat([p.sel(latitude=66.0, longitude=2.0, method="nearest") for p in parts], dim=tname)
ds = ds.sortby(tname).load()
print(f"grid point used: {float(ds.latitude):.2f}N {float(ds.longitude):.2f}E")

t = ds[tname].values
# ERA5 accumulations are labelled at the END of the hour; shift to the centre of the hour
t_mid = t - np.timedelta64(30, "m")
stamp = [np.datetime_as_string(x, unit="s").replace("-", "/").replace("T", " ") for x in t_mid]

heat = (ds["sshf"] + ds["slhf"] + ds["str"]).values / 3600.0
swr = np.clip(ds["ssr"].values / 3600.0, 0, None)
taux = ds["ewss"].values / 3600.0
tauy = ds["nsss"].values / 3600.0
sst = ds["sst"].values - 273.15

def write(name, cols):
    with open(out / name, "w") as f:
        for i, s in enumerate(stamp):
            f.write(s + "".join(f"   {c[i]: .6e}" for c in cols) + "\n")

write("heatflux_file.dat", [heat]); write("swr_file.dat", [swr])
write("momentumflux_file.dat", [taux, tauy])
with open(out / "sst_file.dat", "w") as f:
    for s, v in zip(stamp, sst):
        f.write(f"{s} {v:.3f}\n")

print(f"{len(t)} hourly records, {stamp[0]} to {stamp[-1]}")
print(f"mean non-solar heat flux {np.nanmean(heat):.0f} W m-2, mean shortwave {np.nanmean(swr):.0f} W m-2")
print(f"strongest heat loss {np.nanmin(heat):.0f} W m-2; mean wind stress {np.nanmean(np.hypot(taux, tauy)):.3f} Pa")
