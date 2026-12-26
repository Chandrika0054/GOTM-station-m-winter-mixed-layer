"""Draw Figure 3: shares of the spread between the 36 runs (Step 10).

Panel (a) shows the five metrics of the main analysis. Panels (b) and (c) show
the February to March median and the deepest value again, next to the four
robustness tests of docs/step10_design.md. The four interaction terms are added
into one block. Shares below 4 per cent are drawn without a number.

Usage: python3 figure_3.py <shares_csv> <robustness_csv> <figure_png>
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLOCKS = {"forcing": ("Heat forcing", "#ec4647", "white"), "closure": ("Closure", "#6a4ce2", "white"),
          "grid": ("Vertical grid", "#008a17", "white"), "interactions": ("Interactions", "#cfcec6", "#191919")}
METRICS = {"febmar_median_m": "February to March median", "deepest_m": "Deepest value",
           "past_100m_days": "Days to pass 100 m", "past_200m_days": "Days to pass 200 m",
           "densest_kg_m3": "Densest water"}
TESTS = {"main": "Main analysis", "T1": "T1: equal numbers of levels", "T2": "T2: without the 20 m grid",
         "T3": "T3: without KPP", "T4": r"T4: forcing $\pm$5 W m$^{-2}$"}

def bars(ax, table, names, title):
    """One horizontal bar per row, divided into the four blocks."""
    t = table.loc[list(names)].copy()
    t["interactions"] = t[[c for c in t.columns if " x " in c]].sum(axis=1)
    left = pd.Series(0.0, t.index)
    for block, (label, colour, ink) in BLOCKS.items():
        ax.barh(range(len(t)), t[block], left=left, height=0.68, color=colour, edgecolor="white", lw=1.5, label=label)
        for i, (start, share) in enumerate(zip(left, t[block])):
            if share >= 4:
                ax.text(start + share / 2, i, f"{share:.0f}", ha="center", va="center", color=ink, fontsize=9)
        left += t[block]
    ax.set_yticks(range(len(t)), names.values())
    ax.invert_yaxis()
    ax.set_title(title, loc="left", fontsize=10)
    ax.set_xlim(0, 100)
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)

shares = pd.read_csv(sys.argv[1], index_col="metric")
tests = pd.read_csv(sys.argv[2], index_col=["metric", "test"])
fig, axes = plt.subplots(3, 1, figsize=(8, 8.4), sharex=True)
bars(axes[0], shares, METRICS, "(a) Main analysis, five metrics")
bars(axes[1], tests.loc["febmar_median_m"], TESTS, "(b) February to March median, robustness tests")
bars(axes[2], tests.loc["deepest_m"], TESTS, "(c) Deepest value, robustness tests")
axes[2].set_xlabel("Share of the spread between the runs (per cent)")
fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False)
fig.tight_layout(rect=(0, 0, 1, 0.96), h_pad=1.5)
fig.savefig(sys.argv[3], dpi=200)
print(f"figure written to {sys.argv[3]}")
