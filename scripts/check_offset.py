"""Check that a heat-flux offset changes the forcing of a GOTM run, and nothing else.

Compares a test run with its reference run: the heat flux at every output
time, the mean heat flux from the time-integrated output, shortwave, wind
stress and the initial temperature and salinity profiles.

Usage: python3 check_offset.py <reference.nc> <test.nc> <offset>
"""
import sys
import numpy as np, xarray as xr

ref, new = (xr.open_dataset(f) for f in sys.argv[1:3])
offset = float(sys.argv[3])
secs = float((ref.time[-1] - ref.time[0]) / np.timedelta64(1, "s"))

d = (new.heat - ref.heat).values.ravel()
print(f"output times: {ref.time.size} and {new.time.size}")
print(f"heat flux difference (W m-2): smallest {d.min():.3f}, largest {d.max():.3f}, expected {offset:.3f}")
mean = [float(x.int_heat[-1].squeeze() - x.int_heat[0].squeeze()) / secs for x in (ref, new)]
print(f"mean heat flux of the run (W m-2): reference {mean[0]:.2f}, test {mean[1]:.2f}, difference {mean[1] - mean[0]:.2f}")
ok = np.allclose(d, offset, atol=0.01) and abs(mean[1] - mean[0] - offset) < 0.01
for name, a, b in [("shortwave", ref.I_0, new.I_0), ("wind stress, east", ref.tx, new.tx),
                   ("wind stress, north", ref.ty, new.ty),
                   ("initial temperature", ref.temp[0], new.temp[0]),
                   ("initial salinity", ref.salt[0], new.salt[0])]:
    same = np.array_equal(a.values, b.values)
    ok = ok and same
    print(f"{name:20s} {'unchanged' if same else 'CHANGED'}")
print("OFFSET CHECK PASSED" if ok else "OFFSET CHECK FAILED")
