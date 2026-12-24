"""Build the 36 run folders of the Step 9 experiment matrix.

Every combination of 4 closures, 3 vertical grids and 3 heat-forcing levels
is written by set_closure_config.py (unchanged), as fixed in the design note
docs/step9_design.md. The full configuration limits the output to 250 layers,
so the output range (k_stop, k1_stop) is set together with the grid.
Each configuration is then read back and compared with the 4 m ref run of the
same closure: only the title, the output name, the offset (weak and strong)
and the three grid settings (20 m and 8 m) may differ.

Usage: python3 make_matrix.py <base_yaml> <runs_dir> <index_csv>
"""
import sys, pathlib, subprocess, itertools
import pandas as pd

CLOSURES = {"keps": [], "kpp": [],
            "komega": ["turbulence.turb_param.length_lim=false"],
            "my25": ["turbulence.turb_param.eps_min=1.0E-09"]}
GRIDS = {20: 50, 8: 125, 4: 250}                       # layer thickness (m): number of layers
FORCING = {"weak": 15.0, "ref": 0.0, "strong": -15.0}  # W m-2, positive into the ocean

base, runs, index = (pathlib.Path(a).expanduser() for a in sys.argv[1:4])
tool = pathlib.Path(__file__).with_name("set_closure_config.py")

rows = []
for closure, dz, level in itertools.product(CLOSURES, GRIDS, FORCING):
    name, nlev, offset = f"{closure}_{dz}m_{level}", GRIDS[dz], FORCING[level]
    settings = CLOSURES[closure] + [
        f"grid.nlev={nlev}", f"output.station_m_keps.k_stop={nlev}",
        f"output.station_m_keps.k1_stop={nlev + 1}", f"surface.fluxes.heat.offset={offset}"]
    done = subprocess.run([sys.executable, tool, base, runs / name, closure, *settings],
                          capture_output=True, text=True)
    if done.returncode:
        sys.exit(f"{name}: {done.stderr.strip()}")
    rows.append({"run": name, "closure": closure, "layer_m": dz, "layers": nlev,
                 "forcing": level, "offset_w_m2": offset})

def settings_of(name):
    """Lines of the configuration without their comments."""
    return [l.split("#")[0].rstrip() for l in (runs / name / "gotm.yaml").read_text().splitlines()]

wrong = 0
for r in rows:
    ref = settings_of(f"{r['closure']}_4m_ref")
    new = settings_of(r["run"])
    r["lines_changed"] = sum(a != b for a, b in zip(ref, new))
    expected = 0 if r["run"].endswith("_4m_ref") else 2 + (r["forcing"] != "ref") + 3 * (r["layer_m"] != 4)
    wrong += len(ref) != len(new) or r["lines_changed"] != expected

table = pd.DataFrame(rows)
index.parent.mkdir(parents=True, exist_ok=True)
table.to_csv(index, index=False)
print(table.to_string(index=False))
print(f"\n{len(table)} run folders in {runs}, index in {index}")
print("CONFIGURATION CHECK PASSED" if wrong == 0 else f"CONFIGURATION CHECK FAILED for {wrong} runs")
