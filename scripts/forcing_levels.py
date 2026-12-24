"""Compare the Step 9 heat-forcing offset with the ERA5 heat loss at Station M.

Reads the GOTM forcing files (positive into the ocean, W m-2), adds the
non-solar heat flux and net shortwave, and prints monthly means and the
means of two periods. The offset is then given as a share of the mean net
heat loss. Nothing is changed or written.

Usage: python3 forcing_levels.py <folder_with_dat_files> <offset>
"""
import sys, pathlib
import pandas as pd

folder = pathlib.Path(sys.argv[1]).expanduser()
offset = float(sys.argv[2])

def read(name):
    d = pd.read_csv(folder / name, sep=r"\s+", header=None, usecols=[0, 1, 2])
    d.index = pd.to_datetime(d[0] + " " + d[1], format="%Y/%m/%d %H:%M:%S")
    return d[2]

flux = pd.DataFrame({"non_solar": read("heatflux_file.dat"), "shortwave": read("swr_file.dat")})
flux["net"] = flux.non_solar + flux.shortwave
run = flux["2002-09-12 12:00":"2003-05-31 12:00"]
print(f"{len(run)} hourly records in the run period, missing values: {int(run.isna().sum().sum())}")
print("\nMonthly mean heat flux into the ocean (W m-2):")
print(run.resample("MS").mean().round(0).astype(int).to_string())

print(f"\nOffset of {offset:.0f} W m-2 against the mean net heat flux:")
for name, end in [("12 Sep to 28 Feb", "2003-02-28"), ("whole run", "2003-05-31")]:
    m = run[:end].net.mean()
    print(f"  {name:17s} mean {m:7.1f}   weak {m + offset:7.1f}   strong {m - offset:7.1f}"
          f"   offset = {100 * offset / abs(m):.1f} per cent")
