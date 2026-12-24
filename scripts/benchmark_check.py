"""Apply the Step 8 pass criterion to the entrainment benchmark and draw the figure.

Reads the hourly table of benchmark_mld.py. A run passes when, at 24 hours,
its mixed-layer depth h lies within 10 per cent of the Kato and Phillips
(1969) depth and the largest N^2 exceeds the initial N0^2 (ratio r above 1).
The growth exponent is the slope of log h against log t over the hours with
r above 1 (expected 0.5). Panel (a) shows h against time with the empirical
curve and its 10 per cent band; panel (b) shows the validity ratio r.

Usage: python3 benchmark_check.py <hourly_csv> <metrics_csv> <figure_png>
"""
import sys, pathlib
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TOL = 10.0                                   # per cent, fixed before the runs
STYLE = {  # label, colour, line style (colours: validated categorical order)
    "keps":   ("k-epsilon", "#257de0", "-"),
    "komega": ("k-omega", "#f47230", "-"),
    "my25":   ("Mellor-Yamada 2.5, Station M floors", "#00b894", "--"),
    "my25e8": ("Mellor-Yamada 2.5, eps_min 1e-8", "#00b894", "-"),
    "komega_nolim": ("k-omega, no Galperin limit", "#f47230", ":"),
    "my25e9": ("Mellor-Yamada 2.5, eps_min 1e-9", "#00b894", ":"),
    "kpp":    ("KPP", "#f2a600", "-"),
}

tab = pd.read_csv(pathlib.Path(sys.argv[1]).expanduser())
runs = [c[:-2] for c in tab.columns if c.endswith("_m") and c != "kp_m"]
last = tab.iloc[-1]

rows = []
for r in runs:
    ok = tab[f"{r}_r"] > 1
    slope = (np.polyfit(np.log(tab.hour[ok]), np.log(tab[f"{r}_m"][ok]), 1)[0]
             if ok.sum() >= 2 else np.nan)
    err = 100 * (last[f"{r}_m"] / last.kp_m - 1)
    passed = abs(err) <= TOL and last[f"{r}_r"] > 1
    rows.append({"run": r, "h24_m": last[f"{r}_m"], "kp24_m": last.kp_m,
                 "error_pct": round(err, 1), "r24": last[f"{r}_r"],
                 "exponent": round(slope, 2), "fit_hours": int(ok.sum()),
                 "verdict": "PASS" if passed else "FAIL"})
metrics = pd.DataFrame(rows)
out = pathlib.Path(sys.argv[2]).expanduser()
metrics.to_csv(out, index=False)
print(metrics.to_string(index=False))
print(f"written to {out}")

fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5))
a.fill_between(tab.hour, 0.9 * tab.kp_m, 1.1 * tab.kp_m, color="#e8e8e8",
               label="Kato and Phillips, +/-10 per cent")
a.plot(tab.hour, tab.kp_m, color="#191919", lw=2, label="Kato and Phillips (1969)")
for r in runs:
    lab, col, ls = STYLE.get(r, (r, "#666666", "-"))
    a.plot(tab.hour, tab[f"{r}_m"], color=col, ls=ls, lw=2, label=lab)
    b.plot(tab.hour, tab[f"{r}_r"], color=col, ls=ls, lw=2, label=lab)
a.set(xlabel="Time (hours)", ylabel="Mixed-layer depth h (m)", xlim=(0, 24), ylim=(40, 0))
a.set_title("(a) Depth of maximum N$^2$", loc="left")
b.axhline(1, color="#666666", lw=1, ls=":")
b.text(23.5, 1.15, "r = 1: no interface below", ha="right", color="#666666", fontsize=9)
b.set(xlabel="Time (hours)", ylabel="r = max N$^2$ / N$_0^2$", xlim=(0, 24), ylim=(0, None))
b.set_title("(b) Validity ratio", loc="left")
for ax in (a, b):
    ax.grid(color="#e0e0e0", lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=4,
           fontsize=8, frameon=False)
fig.tight_layout(rect=(0, 0.1, 1, 1))
png = pathlib.Path(sys.argv[3]).expanduser()
png.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(png, dpi=200)
print(f"figure written to {png}")
