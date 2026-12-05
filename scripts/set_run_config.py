"""Make a Station M run folder that differs from the reference k-epsilon run
only in the number of layers and the time step (Step 7, grid convergence).

The reference gotm.yaml in the model folder is the starting point and is
never changed. Each change must match exactly one line, or the script stops
without writing anything. The changed lines are printed for checking.

Usage: python3 set_run_config.py <model_dir> <runs_dir> <nlev> <dt>
"""
import sys, pathlib, re, shutil

model = pathlib.Path(sys.argv[1]).expanduser()
nlev, dt = int(sys.argv[3]), float(sys.argv[4])
name = f"keps_nlev{nlev}_dt{dt:.0f}"
run = pathlib.Path(sys.argv[2]).expanduser() / name
cfg = run / "gotm.yaml"
lines = (model / "gotm.yaml").read_text().splitlines()
INPUTS = ["t_prof_file.dat", "s_prof_file.dat", "heatflux_file.dat",
          "momentumflux_file.dat", "swr_file.dat", "sst_file.dat"]

# (key, old value, new value)
CHANGES = [
    ("title", "Station M winter 2002-03 k-epsilon", "Station M " + name),
    ("dt", "3600.0", f"{dt:.1f}"),
    ("nlev", "250", str(nlev)),
    ("time_step", "24", str(round(86400 / dt))),
    ("station_m_keps", "", "station_m_" + name),
]

def change(line, key, old, new):
    if old == "":                      # rename a key, e.g. the output file name
        old, new = key + ":", new + ":"
    out = line.replace(old, new, 1)
    if "#" in line:                    # keep the comment in the same column
        shift = len(new) - len(old)
        head, tail = out.split("#", 1)
        body = head.rstrip()
        pad = max(1, len(head) - len(body) - shift)
        out = body + " " * pad + "#" + tail
    return out

new_lines = list(lines)
for key, old, new in CHANGES:
    pat = re.compile(r"^\s*" + re.escape(key) + r":" + (r"\s+" + re.escape(old) + r"(\s|$)" if old else r"(\s|$)"))
    hits = [i for i, l in enumerate(lines) if pat.match(l)]
    if len(hits) != 1:
        sys.exit(f"STOPPED: '{key}: {old}' matched {len(hits)} lines; nothing written")
    i = hits[0]
    new_lines[i] = change(lines[i], key, old, new)

run.mkdir(parents=True, exist_ok=True)
for f in INPUTS:
    shutil.copy(model / f, run / f)
cfg.write_text("\n".join(new_lines) + "\n")
print(f"{len(CHANGES)} settings set in {cfg}; lines that differ from the reference:")
for i, (a, b) in enumerate(zip(lines, new_lines)):
    if a != b:
        print(f"line {i + 1:3d}: {b.split('#')[0].rstrip()}")
