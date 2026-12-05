"""Figure 2: grid and time-step convergence of the Station M k-epsilon run.

Reads the five mixed-layer depth tables written by model_mld.py, then:
- computes for each run the February to March median, the deepest value
  and the first days on which the mixed layer passes 100 m and 200 m;
- estimates the observed order of convergence, the Richardson-extrapolated
  value and the grid convergence index (GCI) from the 8, 4 and 2 m grids
  (refinement ratio 2), following Celik et al. (2008);
- applies the acceptance criterion: the 4 m grid and the 3,600 s time step
  are kept if, against the 2 m grid and the 1,800 s run, both depths change
  by less than 5 per cent and both dates by no more than 3 days;
- saves a table of the metrics and Figure 2.

Usage: python3 figure_2.py <processed_dir> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates, matplotlib.ticker

proc, fig_f = [pathlib.Path(a).expanduser() for a in sys.argv[1:3]]
GRIDS = {20: "keps_nlev50_dt3600", 8: "keps_nlev125_dt3600", 4: "keps_nlev250_dt3600", 2: "keps_nlev500_dt3600"}
DT_RUN = "keps_nlev250_dt1800"
BLUES = {20: "#84b9f3", 8: "#338ced", 4: "#1b64be", 2: "#0e3d7e"}
ORANGE, INK, INK2 = "#f47230", "#191919", "#666666"

runs = {n: pd.read_csv(proc / f"station_m_model_mld_{n}.csv", parse_dates=["time"]).set_index("time").mld_m
        for n in list(GRIDS.values()) + [DT_RUN]}

def metrics(s):
    first = lambda z: s[s >= z].index[0] if (s >= z).any() else pd.NaT
    return {"febmar_median_m": s[s.index.month.isin([2, 3])].median(), "deepest_m": s.max(),
            "deepest_date": s.idxmax().date(), "date_100m": first(100).date(), "date_200m": first(200).date()}

m = pd.DataFrame({n: metrics(s) for n, s in runs.items()}).T
m.insert(0, "layer_m", [20, 8, 4, 2, 4]); m.insert(1, "dt_s", [3600, 3600, 3600, 3600, 1800])
print("Metrics for each run:")
print(m.to_string(float_format=lambda v: f"{v:.1f}"))

print("\nGrid convergence, 8, 4 and 2 m grids (refinement ratio 2):")
for col in ["febmar_median_m", "deepest_m"]:
    f3, f2, f1 = (m.loc[GRIDS[h], col] for h in (8, 4, 2))
    e21, e32 = f2 - f1, f3 - f2
    if abs(e21) < 1e-9:
        print(f"  {col}: 4 m and 2 m grids identical; discretisation error not measurable")
        continue
    ratio = e32 / e21
    kind = "monotone" if ratio > 0 else "oscillatory (indicative only)"
    if abs(ratio) > 1:
        p = np.log(abs(ratio)) / np.log(2)
        f_ext = (2 ** p * f1 - f2) / (2 ** p - 1)
        gci = 1.25 * abs(e21 / f1) / (2 ** p - 1) * 100
        print(f"  {col}: 2 m {f1:.1f}, 4 m {f2:.1f}, 8 m {f3:.1f} m; {kind} convergence, observed order p = {p:.2f}, "
              f"extrapolated {f_ext:.1f} m, GCI (2 m grid) = {gci:.2f} per cent")
    else:
        print(f"  {col}: 2 m {f1:.1f}, 4 m {f2:.1f}, 8 m {f3:.1f} m; difference does not shrink with refinement, order not defined")

print("\nAcceptance criterion (4 m against 2 m grid; 1,800 s against 3,600 s):")
ok = True
for label, a, b in [("grid", GRIDS[4], GRIDS[2]), ("time step", GRIDS[4], DT_RUN)]:
    for col in ["febmar_median_m", "deepest_m"]:
        pct = abs(m.loc[a, col] - m.loc[b, col]) / m.loc[b, col] * 100
        ok &= pct < 5
        print(f"  {label:9s} {col:16s} change {pct:5.2f} per cent  {'PASS' if pct < 5 else 'FAIL'} (limit 5)")
    for col in ["date_100m", "date_200m"]:
        gap = pd.Timestamp(m.loc[a, col]) - pd.Timestamp(m.loc[b, col])
        days = 999 if pd.isna(gap) else abs(gap.days)
        ok &= days <= 3
        print(f"  {label:9s} {col:16s} change {days:5d} days      {'PASS' if days <= 3 else 'FAIL'} (limit 3)")
print("  Overall:", "PASS - keep 4 m layers and 3,600 s" if ok else "FAIL - finer resolution needed")
m.to_csv(proc / "step7_grid_metrics.csv")

fig = plt.figure(figsize=(12, 7))
gs = fig.add_gridspec(2, 2, width_ratios=[2.2, 1], height_ratios=[1.6, 1], hspace=0.12, wspace=0.28)
ax_a = fig.add_subplot(gs[0, 0]); ax_b = fig.add_subplot(gs[1, 0], sharex=ax_a); ax_c = fig.add_subplot(gs[:, 1])
ref = runs[GRIDS[2]]
diffs = pd.DataFrame({f"{h} m minus 2 m": runs[n] - ref for h, n in GRIDS.items() if h != 2})
diffs["1,800 s minus 3,600 s (4 m)"] = runs[DT_RUN] - runs[GRIDS[4]]
off = diffs.index[(diffs.abs() > 30).any(axis=1)]          # days of brief spring restratification
for h, n in GRIDS.items():
    ax_a.plot(runs[n].index, runs[n], color=BLUES[h], lw=2, label=f"{h} m layers")
for (lab, s), c in zip(diffs.items(), [BLUES[20], BLUES[8], BLUES[4], ORANGE]):
    ax_b.plot(s.index, s.where(~s.index.isin(off)), color=c, lw=2, ls="--" if c == ORANGE else "-", label=lab)
for d in off:
    ax_b.axvspan(d - pd.Timedelta("1D"), d + pd.Timedelta("1D"), color="#e7e7e7", lw=0, zorder=0)
if len(off):
    ax_b.text(off[0] - pd.Timedelta("2D"), 28, "shaded: brief spring restratification;\ndifferences beyond 30 m not shown",
              fontsize=7, color=INK2, ha="right", va="top")
ax_a.invert_yaxis(); ax_b.axhline(0, color="#c2c2c2", lw=1); ax_b.set_ylim(-30, 30)
ax_a.set_ylabel("Mixed-layer depth (m)", color=INK2); ax_b.set_ylabel("Difference (m)", color=INK2)
ax_a.set_title("(a) Mixed-layer depth on four grids", loc="left", fontsize=10, color=INK)
ax_b.set_title("(b) Difference from the 2 m grid (positive: deeper)", loc="left", fontsize=10, color=INK)
ax_b.xaxis.set_major_locator(mdates.MonthLocator()); ax_b.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
plt.setp(ax_a.get_xticklabels(), visible=False)
ax_a.legend(frameon=False, fontsize=8, loc="lower left")
ax_b.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.2), ncol=4)

lim = 0
ax_c.axhspan(-5, 5, color="#efefef", lw=0)
ax_c.text(2.1, 4.4, "acceptance band (5 per cent)", fontsize=8, color=INK2, va="top")
for col, mk, lab in [("febmar_median_m", "o", "February to March median"), ("deepest_m", "s", "Deepest value")]:
    h = np.array(list(GRIDS)); v = np.array([m.loc[GRIDS[k], col] for k in h])
    pct = (v - m.loc[GRIDS[2], col]) / m.loc[GRIDS[2], col] * 100
    lim = max(lim, np.abs(pct).max())
    ax_c.plot(h, pct, marker=mk, ms=8, color=INK, lw=1.5, mfc="white" if mk == "s" else INK, label=lab)
ax_c.axhline(0, color="#c2c2c2", lw=1)
ax_c.set_xscale("log"); ax_c.set_xticks([2, 4, 8, 20]); ax_c.set_xticklabels(["2", "4", "8", "20"])
ax_c.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax_c.set_xlim(1.6, 25); ax_c.set_ylim(-max(8, 1.2 * lim), max(8, 1.2 * lim))
ax_c.set_xlabel("Layer thickness (m)", color=INK2); ax_c.set_ylabel("Difference from the 2 m grid (per cent)", color=INK2)
ax_c.set_title("(c) Convergence with layer thickness", loc="left", fontsize=10, color=INK)
ax_c.legend(frameon=False, fontsize=8, loc="lower left")
for ax in (ax_a, ax_b, ax_c):
    ax.grid(color="#e7e7e7", lw=0.5); ax.tick_params(colors=INK2, labelsize=8)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    for sp in ["left", "bottom"]:
        ax.spines[sp].set_color("#c2c2c2")
fig.suptitle("Grid and time-step convergence, Station M k-epsilon run, winter 2002/03", color=INK, fontsize=12, x=0.07, ha="left")
fig.text(0.07, 0.01, "Layers of 20, 8, 4 and 2 m over 1,000 m; time step 3,600 s unless stated. MLD: TEOS-10 potential density "
         "0.03 kg m$^{-3}$ above its 10 m value.", fontsize=7, color=INK2)
fig.subplots_adjust(left=0.07, right=0.98, top=0.9, bottom=0.15)
fig_f.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(fig_f, dpi=200)
print("\nsaved", fig_f, "and", proc / "step7_grid_metrics.csv")
