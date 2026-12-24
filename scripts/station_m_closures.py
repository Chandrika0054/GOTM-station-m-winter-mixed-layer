"""Compare the closure runs at Station M, winter 2002/03 (Step 8).

For each run it reads the model table of model_mld.py and compares the model
with the observed 15-day centred running median at every observed profile
time, exactly as figure_1.py does: bias (model minus observed) and RMSE for
the whole run, 12 September to 28 February, and 1 March to 31 May. It also
gives the winter metrics of Step 9 and the background test of 8.5 (KPP with
and without background mixing; negligible below 1 per cent).

Usage: python3 station_m_closures.py <observed_csv> <processed_dir> <metrics_csv> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

STYLE = {  # label, colour, line style (colours: validated categorical order)
    "keps":         ("k-epsilon", "#257de0", "-"),
    "kpp":          ("KPP", "#f2a600", "-"),
    "kpp_nobg":     ("KPP, no background mixing", "#f2a600", "--"),
    "komega":       ("k-omega, Galperin limit 0.53", "#f47230", "-"),
    "komega_nolim": ("k-omega, no Galperin limit", "#f47230", ":"),
    "my25":         ("Mellor-Yamada 2.5, Station M floors", "#00b894", "-"),
    "my25e9":       ("Mellor-Yamada 2.5, eps_min 1e-9", "#00b894", ":"),
}
obs_f, proc, out_csv, out_png = (pathlib.Path(a).expanduser() for a in sys.argv[1:5])
secs = lambda t: pd.to_datetime(t).values.astype("datetime64[s]").astype(float)

obs = pd.read_csv(obs_f, parse_dates=["time"])
obs = obs[(obs.time >= "2002-09-01") & (obs.time < "2003-06-01")].dropna(subset=["mld_m"]).sort_values("time")
obs["median15"] = obs.set_index("time").mld_m.rolling("15D", center=True, min_periods=3).median().values

models, rows = {}, []
for r in STYLE:
    m = pd.read_csv(proc / f"station_m_model_mld_closures_{r}.csv", parse_dates=["time"])
    models[r] = m
    c = obs[(obs.time >= m.time.min()) & (obs.time <= m.time.max())].dropna(subset=["median15"]).copy()
    c["diff"] = np.interp(secs(c.time), secs(m.time), m.mld_m) - c.median15
    row = {"run": r, "n": len(c)}
    for tag, sel in [("all", c.time >= c.time.min()), ("sep_feb", c.time < "2003-03-01"),
                     ("mar_may", c.time >= "2003-03-01")]:
        d = c.loc[sel, "diff"]
        row[f"bias_{tag}_m"] = round(d.mean(), 1)
        row[f"rmse_{tag}_m"] = round(np.sqrt((d ** 2).mean()), 1)
    fm = m[m.time.dt.month.isin([2, 3])].mld_m
    row["febmar_median_m"] = round(fm.median(), 1)
    row["deepest_m"] = round(m.mld_m.max(), 1)
    for depth in (100, 200):
        past = m.time[m.mld_m > depth]
        row[f"past_{depth}m"] = past.iloc[0].strftime("%Y-%m-%d") if len(past) else "never"
    rows.append(row)
res = pd.DataFrame(rows)
res.to_csv(out_csv, index=False)
pd.set_option("display.width", 200)
print("Model minus observed running median (m), as in Figure 1:")
print(res[["run", "n"] + [c for c in res.columns if c.startswith(("bias", "rmse"))]].to_string(index=False))
print("\nWinter metrics:")
print(res[["run", "febmar_median_m", "deepest_m", "past_100m", "past_200m"]].to_string(index=False))

k, nb = res.set_index("run").loc["kpp"], res.set_index("run").loc["kpp_nobg"]
ch = {c: 100 * abs(nb[c] / k[c] - 1) for c in ["febmar_median_m", "deepest_m"]}
verdict = "negligible" if max(ch.values()) < 1 else "NOT negligible (report in Step 10)"
print(f"\nBackground test (KPP without against with background mixing): February to March median "
      f"{ch['febmar_median_m']:.2f} per cent, deepest {ch['deepest_m']:.2f} per cent: {verdict}")
print(f"written to {out_csv}")

fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
groups = (["keps", "kpp", "kpp_nobg", "komega", "komega_nolim"], ["keps", "my25", "my25e9"])
titles = ("(a) k-epsilon, KPP and k-omega", "(b) k-epsilon and Mellor-Yamada 2.5")
for ax, group, title in zip(axes, groups, titles):
    ax.scatter(obs.time, obs.mld_m, s=10, color="#9a9a9a", alpha=0.4, lw=0, label="Observed profiles")
    ax.plot(obs.time, obs.median15, color="#191919", lw=2, label="Observed, 15-day running median")
    for r in group:
        lab, col, ls = STYLE[r]
        ax.plot(models[r].time, models[r].mld_m, color=col, ls=ls, lw=2, label=lab)
    deepest = max(obs.mld_m.max(), *(models[r].mld_m.max() for r in group))
    ax.set(ylabel="Mixed-layer depth (m)", ylim=(1.05 * deepest, 0))
    ax.set_title(title, loc="left")
    ax.grid(color="#e0e0e0", lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="lower left")
axes[1].set_xlim(pd.Timestamp("2002-09-01"), pd.Timestamp("2003-06-15"))
axes[1].xaxis.set_major_locator(mdates.MonthLocator())
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
fig.tight_layout()
fig.savefig(out_png, dpi=200)
print(f"figure written to {out_png}")
