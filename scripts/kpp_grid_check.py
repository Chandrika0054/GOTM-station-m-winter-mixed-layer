"""KPP grid check of Step 9: is 4 m fine enough, and why does the median of
the 20 m run respond so little to stronger cooling?

Part 1 compares the 4 m and 2 m grids with the 5 per cent acceptance limit of
docs/step9_design.md. Part 2 tests the staircase explanation: on a coarse grid
the KPP depth can wait at one layer for weeks and then jump (Van Roekel et al.
2018), so a median can miss a change that the mean shows. It prints the median
and mean of February to March, the largest change in one day and the days spent
within 5 m of the most visited depth, and draws the daily depths.

Usage: python3 kpp_grid_check.py <metrics_csv> <metrics_2m_csv> <mld_dir> <mld_2m_dir> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

LEVELS, GRIDS = ["weak", "ref", "strong"], [20, 8, 4, 2]
t = pd.concat([pd.read_csv(f) for f in sys.argv[1:3]])
t = t[t.closure == "kpp"].set_index(["layer_m", "forcing"])
dirs = {dz: pathlib.Path(sys.argv[4 if dz == 2 else 3]) for dz in GRIDS}
mld = {(dz, f): pd.read_csv(dirs[dz] / f"kpp_{dz}m_{f}.csv", parse_dates=["time"]).set_index("time").mld_m
       for dz in GRIDS for f in LEVELS}

print("Part 1: KPP on the 4 m grid against the 2 m grid")
worst = 0.0
for metric in ("febmar_median_m", "deepest_m"):
    for f in LEVELS:
        a, b = t.loc[(4, f), metric], t.loc[(2, f), metric]
        worst = max(worst, abs(100 * (a / b - 1)))
        print(f"  {metric:16s}{f:7s} 4 m {a:6.1f}   2 m {b:6.1f}   difference {100 * (a / b - 1):+5.2f} per cent")
print(f"  largest {worst:.2f} per cent: 4 m grid " + ("ACCEPTED for KPP" if worst <= 5 else "NOT CONVERGED for KPP"))

print("\nPart 2: February to March statistics of KPP (m)")
print("  grid  forcing  median    mean  largest daily change  days within 5 m of the most visited depth")
means = {}
for dz in GRIDS:
    for f in LEVELS:
        s = mld[dz, f]["2003-02-01":"2003-03-31"]
        near = max(int((abs(s - d) <= 5).sum()) for d in s)
        means[dz, f] = s.mean()
        print(f"  {dz:3d} m {f:7s}{s.median():8.1f}{s.mean():8.1f}{s.diff().abs().max():14.1f}{near:18d} of {len(s)}")
print("\n  change from ref to strong (m)")
for dz in GRIDS:
    med = t.loc[(dz, "strong"), "febmar_median_m"] - t.loc[(dz, "ref"), "febmar_median_m"]
    print(f"  {dz:3d} m   median {med:+5.1f}   mean {means[dz, 'strong'] - means[dz, 'ref']:+5.1f}")

BLUES = {20: "#86b6ef", 8: "#3987e5", 4: "#1c5cab", 2: "#0d366b"}      # light to dark: coarse to fine
FORCE = {"weak": "#e34948", "ref": "#52514e", "strong": "#2a78d6"}     # warm, neutral, cool
bottom = 20 * np.ceil(1.05 * max(s.max() for s in mld.values()) / 20)
fig, axes = plt.subplots(2, 1, figsize=(9, 8.5), sharex=True)
for dz in GRIDS:
    axes[0].plot(mld[dz, "ref"], color=BLUES[dz], lw=2, label=f"{dz} m grid")
for f in reversed(LEVELS):
    axes[1].plot(mld[20, f], color=FORCE[f], lw=2, label=f"{f} forcing")
axes[1].set_yticks(np.arange(0, bottom + 1, 20), minor=True)
axes[1].grid(which="minor", color="#ececec", lw=0.6)
for ax, title in zip(axes, ("(a) KPP with ERA5 forcing on four grids",
                            "(b) KPP on the 20 m grid at three forcing levels (thin lines: layer boundaries)")):
    ax.axvspan(pd.Timestamp("2003-02-01"), pd.Timestamp("2003-04-01"), color="#f3f2ee", zorder=0)
    ax.text(pd.Timestamp("2003-03-02"), 12, "February to March", ha="center", va="top", fontsize=8, color="#52514e")
    ax.set_title(title, loc="left", fontsize=10)
    ax.set(ylabel="Mixed-layer depth (m)", ylim=(bottom, 0))
    ax.grid(color="#dcdcdc", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower left", fontsize=9)
axes[1].xaxis.set_major_locator(mdates.MonthLocator())
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
axes[1].set_xlim(pd.Timestamp("2002-09-12"), pd.Timestamp("2003-06-01"))
fig.tight_layout()
fig.savefig(sys.argv[5], dpi=200)
print(f"\nfigure written to {sys.argv[5]}")
