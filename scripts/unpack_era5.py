"""Unpack the ERA5 zip archives and merge each month into one NetCDF file.

The Climate Data Store delivers each month as a zip archive (despite the .nc
name) holding two NetCDF files: the accumulated fields (sshf, slhf, str, ssr,
ewss, nsss) and the instantaneous field (sst). era5_to_gotm.py expects all
seven variables in one NetCDF file per month, so this script merges them.

The original downloads are left unchanged.

Usage: python3 unpack_era5.py <input_dir> <output_dir>
"""
import sys, pathlib, zipfile, tempfile
import xarray as xr

NEEDED = ["sshf", "slhf", "str", "ssr", "ewss", "nsss", "sst"]

src = pathlib.Path(sys.argv[1]).expanduser()
out = pathlib.Path(sys.argv[2]).expanduser()
out.mkdir(parents=True, exist_ok=True)

files = sorted(src.glob("era5_stationM_??????.nc"))
print(f"{len(files)} monthly files found in {src}")

for f in files:
    month = f.stem.split("_")[-1]
    with tempfile.TemporaryDirectory() as tmp:
        if zipfile.is_zipfile(f):
            with zipfile.ZipFile(f) as z:
                members = [m for m in z.namelist() if m.endswith(".nc")]
                z.extractall(tmp, members=members)
            paths = [pathlib.Path(tmp) / m for m in members]
        else:
            members = [f.name]
            paths = [f]
        parts = []
        for p in paths:
            with xr.open_dataset(p) as ds:
                parts.append(ds.load())
    merged = xr.merge(parts, compat="override", join="exact")
    missing = [v for v in NEEDED if v not in merged.data_vars]
    tname = "valid_time" if "valid_time" in merged.dims else "time"
    t = merged[tname].values
    target = out / f"era5_stationM_{month}_merged.nc"
    merged.to_netcdf(target)
    print(f"{month}: {len(members)} part(s), {len(t)} hours, "
          f"{str(t[0])[:16]} to {str(t[-1])[:16]}, "
          f"missing: {', '.join(missing) if missing else 'none'}")

print(f"merged files written to {out}")
