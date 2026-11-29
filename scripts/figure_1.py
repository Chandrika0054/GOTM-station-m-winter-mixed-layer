"""Figure 1: modelled against observed mixed-layer depth at Station M, winter 2002/03.

Reads the observed table (observed_mld.py), the model table (model_mld.py)
and the GOTM output, then:
- computes the observed 15-day centred running median, as in observed_mld.py;
- compares the model with it at every observed profile time inside the run
  (model interpolated in time): bias (model minus observed) and RMSE, for the
  whole run, autumn and winter (before 1 March) and spring (from 1 March);
- prints the monthly mean surface heat fluxes from the model's integrated fluxes;
- saves Figure 1.

Usage: python3 figure_1.py <observed_csv> <model_csv> <gotm_output.nc> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

obs_f, mod_f, nc_f, fig_f = [pathlib.Path(a).expanduser() for a in sys.argv[1:5]]
OBS_C, MOD_C, INK = "#257de0", "#f47230", "0.25"
secs = lambda t: pd.to_datetime(t).values.astype("datetime64[s]").astype(float)

mod = pd.read_csv(mod_f, parse_dates=["time"])
t0, t1 = mod.time.min(), mod.time.max()
obs = pd.read_csv(obs_f, parse_dates=["time"])
obs = obs[(obs.time >= "2002-09-01") & (obs.time < "2003-06-01")].dropna(subset=["mld_m"]).sort_values("time")
obs["median15"] = obs.set_index("time").mld_m.rolling("15D", center=True, min_periods=3).median().values

c = obs[(obs.time >= t0) & (obs.time <= t1)].dropna(subset=["median15"]).copy()
c["model"] = np.interp(secs(c.time), secs(mod.time), mod.mld_m)
c["diff"] = c.model - c.median15
print("Model minus observed running median, at observed profile times:")
stats = {}
for name, sel in [("whole run", c.time >= t0), ("12 Sep to 28 Feb", c.time < "2003-03-01"),
                  ("1 Mar to 31 May", c.time >= "2003-03-01")]:
    d = c.loc[sel, "diff"]
    stats[name] = (len(d), d.mean(), np.sqrt((d ** 2).mean()))
    print(f"  {name:17s} n = {len(d):3d}   bias = {d.mean():6.0f} m   RMSE = {np.sqrt((d ** 2).mean()):6.0f} m")
d2 = c.model - c.mld_m
print(f"Against individual profiles (whole run): bias = {d2.mean():.0f} m, RMSE = {np.sqrt((d2 ** 2).mean()):.0f} m")

ds = xr.open_dataset(nc_f)
tt = pd.to_datetime(ds.time.values)
dt = np.diff(secs(tt))
flux = pd.DataFrame({"non-solar": np.diff(ds.int_heat.values.ravel()) / dt,
                     "shortwave": np.diff(ds.int_swr.values.ravel()) / dt}, index=tt[1:])
flux["net"] = flux["non-solar"] + flux["shortwave"]
print("\nMonthly mean surface heat flux into the ocean (W m-2):")
print(flux.resample("MS").mean().round(0).to_string())

fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(obs.time, obs.mld_m, s=12, color=OBS_C, alpha=0.3, lw=0, label="Observed profiles")
ax.plot(obs.time, obs.median15, color=OBS_C, lw=2, label="Observed, 15-day running median")
ax.plot(mod.time, mod.mld_m, color=MOD_C, lw=2, label="GOTM, k-epsilon")
ax.text(mod.time.iloc[-1], mod.mld_m.iloc[-1], "  model", color=INK, va="center", fontsize=9)
ax.text(obs.time.iloc[-1], obs.median15.iloc[-1], "  observed", color=INK, va="center", fontsize=9)
ax.set_xlim(pd.Timestamp("2002-09-01"), pd.Timestamp("2003-06-15"))
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.invert_yaxis()
ax.set_ylabel("Mixed-layer depth (m)", color=INK)
ax.set_title("Mixed-layer depth at Station M (66 N, 2 E), winter 2002/03", color=INK)
ax.grid(alpha=0.3, lw=0.5)
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
ax.legend(frameon=False, loc="lower left", fontsize=9)
n, b, r = stats["whole run"]
fig.text(0.01, 0.01, f"Model minus running median ({n} profile times): bias {b:.0f} m, RMSE {r:.0f} m. "
         "TEOS-10 potential density; MLD where density exceeds the 10 m value by 0.03 kg m$^{-3}$.",
         fontsize=7, color="0.4")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig_f.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(fig_f, dpi=200)
print("\nsaved", fig_f)
