"""Draw the Step 9 figure and print the mean effect of each factor.

Two rows (February to March median, deepest value) and three columns (20, 8
and 4 m grids). Each line is one closure across the three forcing levels, so
a steep line means a strong response to the heat flux, and distance between
lines means a difference between closures. The printed summary averages each
metric over all runs that share one level of a factor.

Usage: python3 matrix_figure.py <metrics_csv> <figure_png>
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LEVELS, GRIDS = ["weak", "ref", "strong"], [20, 8, 4]
TICKS = ["weak\n(+15)", "ref\n(ERA5)", "strong\n(-15)"]
STYLE = {  # label, colour, marker
    "keps": ("k-epsilon", "#257de0", "o"), "kpp": ("KPP", "#f2a600", "s"),
    "komega": ("k-omega", "#cf4a14", "^"), "my25": ("Mellor-Yamada 2.5", "#00b894", "D")}
METRICS = {"febmar_median_m": "February to March median (m)", "deepest_m": "Deepest value (m)"}

table = pd.read_csv(sys.argv[1])
t = table.set_index(["closure", "layer_m", "forcing"])

for metric, label in METRICS.items():
    print(f"{label}: mean over all runs that share the level")
    for factor, order in [("closure", list(STYLE)), ("layer_m", GRIDS), ("forcing", LEVELS)]:
        m = table.groupby(factor)[metric].mean().loc[order]
        print(f"  {factor:8s} " + "   ".join(f"{k} {v:.1f}" for k, v in m.items()) + f"   range {m.max() - m.min():.1f}")

fig, axes = plt.subplots(2, 3, figsize=(10, 8), sharex=True, sharey="row")
for row, (metric, label) in zip(axes, METRICS.items()):
    for ax, dz in zip(row, GRIDS):
        for closure, (name, colour, marker) in STYLE.items():
            ax.plot(range(3), [t.loc[(closure, dz, f), metric] for f in LEVELS], color=colour, marker=marker,
                    ms=12 if closure == "kpp" else 8, lw=2, mec="white", mew=1, label=name, clip_on=False, zorder=3)
        ax.grid(axis="y", color="#dcdcdc", lw=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xticks(range(3), TICKS)
        ax.margins(x=0.12)
    row[0].set_ylabel(label)
    row[0].invert_yaxis()                              # deeper is lower
for ax, dz in zip(axes[0], GRIDS):
    ax.set_title(f"{dz} m grid", fontsize=11)
axes[1, 1].set_xlabel("Heat forcing: offset added to the ERA5 heat flux (W m$^{-2}$)")
fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False)
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(sys.argv[2], dpi=200)
print(f"figure written to {sys.argv[2]}")
