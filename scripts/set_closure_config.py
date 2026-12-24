"""Make a run folder for one turbulence closure (Step 8).

The base configuration is a full GOTM configuration (written with
gotm --write_yaml <file> --detail full) and is never changed. Each setting
is addressed by its full path, for example turbulence.turb_param.length_lim,
so a key that appears in several sections changes only in the right one.
Each path must match exactly one line, or the script stops without writing
anything. Title and output name become the name of the run folder. Any .dat
input files next to the base configuration are copied into the run folder.
The changed lines are printed for checking.

Usage: python3 set_closure_config.py <base_yaml> <run_dir> <closure> [path=value ...]
closure: keps, komega, my25 or kpp
"""
import sys, pathlib, re, shutil

CLOSURES = {
    # k-epsilon: TKE equation and dissipation-rate equation (the reference)
    "keps": [("turbulence.turb_method", "second_order"),
             ("turbulence.tke_method", "tke"),
             ("turbulence.len_scale_method", "dissipation")],
    # k-omega as a generic length-scale model (Umlauf, Burchard and Hutter 2003)
    "komega": [("turbulence.turb_method", "second_order"),
               ("turbulence.tke_method", "tke"),
               ("turbulence.len_scale_method", "gls"),
               ("turbulence.generic.compute_param", "false"),
               ("turbulence.generic.gen_m", "0.5"),
               ("turbulence.generic.gen_n", "-1.0"),
               ("turbulence.generic.gen_p", "-1.0"),
               ("turbulence.generic.cpsi1", "0.555"),
               ("turbulence.generic.cpsi2", "0.833"),
               ("turbulence.generic.sig_kpsi", "2.0"),
               ("turbulence.generic.sig_psi", "2.0")],
    # Mellor-Yamada 2.5: q^2/2 equation and q^2 l equation
    "my25": [("turbulence.turb_method", "second_order"),
             ("turbulence.tke_method", "mellor_yamada"),
             ("turbulence.len_scale_method", "mellor_yamada")],
    # KPP through CVMix, interior background and shear mixing on,
    # interior convection off (GOTM v6.0.8 defect, see the technical audit)
    "kpp": [("turbulence.turb_method", "cvmix"),
            ("cvmix.surface_layer.use", "true"),
            ("cvmix.surface_layer.kpp.use", "true"),
            ("cvmix.interior.use", "true"),
            ("cvmix.interior.background.use", "true"),
            ("cvmix.interior.shear.use", "true"),
            ("cvmix.interior.convection.use", "false")],
}

base = pathlib.Path(sys.argv[1]).expanduser()
run = pathlib.Path(sys.argv[2]).expanduser()
closure = sys.argv[3]
if closure not in CLOSURES:
    sys.exit(f"STOPPED: closure must be one of {', '.join(CLOSURES)}; nothing written")
extra = [tuple(a.split("=", 1)) for a in sys.argv[4:]]
lines = base.read_text().splitlines()

def find(path):
    """Index of the one line that holds path, searching level by level."""
    start, end, indent = 0, len(lines), 0
    for key in path.split("."):
        pat = re.compile(" " * indent + re.escape(key) + r":(\s|$)")
        hits = [i for i in range(start, end) if pat.match(lines[i])]
        if len(hits) != 1:
            sys.exit(f"STOPPED: '{path}' matched {len(hits)} lines at '{key}'; nothing written")
        start = hits[0] + 1
        end = next((i for i in range(start, end) if lines[i].strip()
                    and len(lines[i]) - len(lines[i].lstrip()) <= indent), end)
        indent += 3
    return hits[0]

def change(line, new_text):
    """Replace the text before the comment, keeping the comment in its column."""
    head, sep, comment = line.partition("#")
    if not sep:
        return new_text
    return new_text + " " * max(1, len(head) - len(new_text)) + "#" + comment

new_lines, done = list(lines), {}
for path, value in [("title", run.name)] + CLOSURES[closure] + extra:
    i = find(path)
    key_part = lines[i].split(":", 1)[0]
    new_lines[i] = change(lines[i], f"{key_part}: {value}")
    done[i] = f"{path} = {value}"

i = find("output") + 1                     # first line below output: is the file name
key_part = lines[i].split(":", 1)[0]
indent = key_part[:len(key_part) - len(key_part.lstrip())]
new_lines[i] = change(lines[i], f"{indent}{run.name}:")
done[i] = f"output file = {run.name}.nc"

run.mkdir(parents=True, exist_ok=True)
for f in sorted(base.parent.glob("*.dat")):
    shutil.copy(f, run / f.name)
(run / "gotm.yaml").write_text("\n".join(new_lines) + "\n")
print(f"{closure}: {run / 'gotm.yaml'}; settings written:")
for i in sorted(done):
    print(f"line {i + 1:3d}: {done[i]}" + ("" if lines[i] != new_lines[i] else " (already set)"))
