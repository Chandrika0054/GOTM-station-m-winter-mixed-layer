"""Adapt the ows_papa gotm.yaml to Ocean Weather Station M (reference k-epsilon run).

The untouched ows_papa version is kept as gotm_papa_template.yaml and is
always used as the starting point, so the script can safely be run again.
Each change must match exactly one line, or the script stops without
writing anything. The changed lines are printed for checking.

Usage: python3 set_station_m_config.py <model_dir>
"""
import sys, pathlib, re, shutil

model = pathlib.Path(sys.argv[1]).expanduser()
cfg = model / "gotm.yaml"
template = model / "gotm_papa_template.yaml"
if not template.exists():
    shutil.copy(cfg, template)
    print("backup written:", template)
lines = template.read_text().splitlines()

# (key, old value, new value)
CHANGES = [
    ("title", "GOTM Simulation", "Station M winter 2002-03 k-epsilon"),
    ("name", "Ocean Weather Station Papa", "Ocean Weather Station M"),
    ("latitude", "50.0", "66.0"),
    ("longitude", "-145.0", "2.0"),
    ("depth", "250.0", "1000.0"),
    ("start", "1961-03-25 00:00:00", "2002-09-12 12:00:00"),
    ("stop", "1962-03-25 00:00:00", "2003-05-31 12:00:00"),
    ("tau", "86400.0", "1.00000000E+15"),
    ("tau_s", "86400.0", "1.00000000E+15"),
    ("tau_b", "86400.0", "1.00000000E+15"),
    ("ows_papa", "", "station_m_keps"),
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

cfg.write_text("\n".join(new_lines) + "\n")
print(f"{len(CHANGES)} settings changed in {cfg}:")
for i, (a, b) in enumerate(zip(lines, new_lines)):
    if a != b:
        print(f"line {i + 1:3d}: {b.split('#')[0].rstrip()}")
