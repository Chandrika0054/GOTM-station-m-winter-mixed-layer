"""Plot mixed layer depth for each closure run of one case. Usage: python plot_closures.py <case_dir> <out.png>"""
import sys, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import xarray as xr
from mld import mld_gotm

case = pathlib.Path(sys.argv[1]); out = sys.argv[2]
labels = {"keps": "k-epsilon", "komega": "k-omega", "my25": "Mellor-Yamada 2.5", "kpp": "KPP (CVMix)"}
fig, ax = plt.subplots(figsize=(8, 3.6))
stem = None
for key, lab in labels.items():
    f = next((p for p in case.glob(f"*_{key}.nc") if not p.name.startswith("restart")), None)
    if f is None:
        continue
    ds = xr.open_dataset(f)
    ax.plot(ds.time.values, mld_gotm(ds), label=lab, lw=1.3)
    stem = ds
ax.invert_yaxis(); ax.set_ylabel("Mixed layer depth (m)")
ax.set_title(f"{stem.attrs.get('title', case.name)}: {case.name}, MLD by closure (0.03 kg m$^{{-3}}$ from 10 m)")
ax.legend(frameon=False, ncol=2, fontsize=8); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(out, dpi=150)
print("saved", out)
