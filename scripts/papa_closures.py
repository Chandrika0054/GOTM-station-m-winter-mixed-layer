"""Compare the closure runs at Ocean Weather Station Papa (1961 to 1962), Step 8.

Model SST is the temperature of the top layer (the output variable sst holds
the observed SST read from file), compared with the observed SST file. The
mixed-layer depth is the depth where TEOS-10 potential density first exceeds
its 10 m value by 0.03 kg/m3, as in model_mld.py, with the station position
read from the output. Panels (a) and (b) show model and observed SST.

Usage: python3 papa_closures.py <runs_dir> <sst_file> <metrics_csv> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd, xarray as xr, gsw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STYLE = {  # label, colour, line style (colours: validated categorical order)
    "keps":         ("k-epsilon", "#257de0", "-"),
    "kpp":          ("KPP", "#f2a600", "-"),
    "komega":       ("k-omega, Galperin limit 0.53", "#f47230", "-"),
    "komega_g027":  ("k-omega, Galperin limit 0.27", "#f47230", "--"),
    "komega_nolim": ("k-omega, no Galperin limit", "#f47230", ":"),
    "my25":         ("Mellor-Yamada 2.5, Station M floors", "#00b894", "-"),
    "my25e8":       ("Mellor-Yamada 2.5, eps_min 1e-8", "#00b894", "--"),
    "my25e9":       ("Mellor-Yamada 2.5, eps_min 1e-9", "#00b894", ":"),
}
runs_dir, sst_file, out_csv, out_png = (pathlib.Path(a).expanduser() for a in sys.argv[1:5])

def mld(ds):
    lat, lon = float(ds.lat[0]), float(ds.lon[0])
    z = -ds.z.values[:, ::-1, 0, 0]                    # depth, increasing downwards
    th, sp = ds.temp.values[:, ::-1, 0, 0], ds.salt.values[:, ::-1, 0, 0]
    sa = gsw.SA_from_SP(sp, gsw.p_from_z(-z, lat), lon, lat)
    sig = gsw.sigma0(sa, gsw.CT_from_pt(sa, th))
    h = np.full(len(z), np.nan)
    for k in range(len(z)):
        ref = np.interp(10.0, z[k], sig[k])
        i = np.where((z[k] > 10.0) & (sig[k] >= ref + 0.03))[0]
        if len(i):
            i = i[0]
            z0, s0 = (10.0, ref) if z[k, i - 1] < 10.0 else (z[k, i - 1], sig[k, i - 1])
            h[k] = z0 + (ref + 0.03 - s0) * (z[k, i] - z0) / (sig[k, i] - s0)
    return h

obs = pd.read_csv(sst_file, sep=r"\s+", header=None, names=["d", "t", "sst"])
obs = pd.Series(obs.sst.values, index=pd.to_datetime(obs.d + " " + obs.t))
obs = obs[~obs.index.duplicated()].sort_index()       # the file repeats some times

sst, rows = {}, []
for r in STYLE:
    ds = xr.open_dataset(runs_dir / r / f"{r}.nc")
    t = pd.to_datetime(ds.time.values)
    s = pd.Series(ds.temp.values[:, -1, 0, 0], index=t)
    h = pd.Series(mld(ds), index=t)
    sst[r] = s
    rows.append({"run": r,
                 "sst_rmse_C": round(float(np.sqrt(np.mean((s - obs.reindex(t, method="nearest")) ** 2))), 2),
                 "aug_sst_C": round(float(s["1961-08"].mean()), 1),
                 "summer_mld_m": round(h["1961-06":"1961-09"].median(), 1),
                 "winter_mld_m": round(h["1962-02":"1962-03"].median(), 1)})
    ds.close()
m = pd.DataFrame(rows)
m.to_csv(out_csv, index=False)
print(f"observed August 1961 SST: {obs['1961-08'].mean():.1f} C")
print(m.to_string(index=False))
print(f"written to {out_csv}")

fig, axes = plt.subplots(2, 1, figsize=(10, 7.5), sharex=True)
groups = (["keps", "kpp", "komega", "komega_g027", "komega_nolim"], ["keps", "my25", "my25e8", "my25e9"])
titles = ("(a) k-omega and the Galperin limit", "(b) Mellor-Yamada 2.5 and the floors")
o = obs[sst["keps"].index[0]:sst["keps"].index[-1]].resample("D").mean()
for ax, group, title in zip(axes, groups, titles):
    ax.plot(o.index, o.values, color="#191919", lw=2, label="Observed SST")
    for r in group:
        lab, col, ls = STYLE[r]
        ax.plot(sst[r].index, sst[r].values, color=col, ls=ls, lw=2, label=lab)
    ax.set(ylabel="SST (deg C)", ylim=(0, 35))
    ax.set_title(title, loc="left")
    ax.grid(color="#e0e0e0", lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(out_png, dpi=200)
print(f"figure written to {out_png}")
