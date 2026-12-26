"""Run one GOTM case with each of the four closures in the study design.

Usage: python run_closures.py <case_dir> [gotm_executable]
Writes <case>_<closure>.nc in the case directory.
"""
import copy, re, subprocess, sys, pathlib, yaml


class GotmLoader(yaml.SafeLoader):
    """YAML 1.1 reads off/on/yes/no as booleans; GOTM uses 'off' as an option name."""

GotmLoader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag != "tag:yaml.org,2002:bool"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
GotmLoader.add_implicit_resolver("tag:yaml.org,2002:bool",
                                 re.compile(r"^(?:true|false)$"), list("tf"))

CLOSURES = {
    # k-epsilon: TKE equation plus dynamic dissipation equation
    "keps": {"turb_method": "second_order", "tke_method": "tke",
             "len_scale_method": "dissipation"},
    # k-omega as a member of the GLS family (Umlauf and Burchard 2003 exponents)
    "komega": {"turb_method": "second_order", "tke_method": "tke",
               "len_scale_method": "gls",
               "generic": {"compute_param": False, "gen_m": 0.5, "gen_n": -1.0,
                           "gen_p": -1.0, "cpsi1": 0.555, "cpsi2": 0.833,
                           "cpsi3plus": 1.0, "sig_kpsi": 2.0, "sig_psi": 2.0}},
    # Mellor-Yamada level 2.5: q^2/2 equation plus q^2 l equation
    "my25": {"turb_method": "second_order", "tke_method": "mellor_yamada",
             "len_scale_method": "mellor_yamada"},
    # KPP through CVMix (requires GOTM built with GOTM_USE_CVMIX=ON)
    "kpp": {"turb_method": "cvmix"},
}

def deep_update(d, u):
    for k, v in u.items():
        if isinstance(v, dict):
            d[k] = deep_update(d.get(k, {}) or {}, v)
        else:
            d[k] = v
    return d

case = pathlib.Path(sys.argv[1]).resolve()
gotm = sys.argv[2] if len(sys.argv) > 2 else "gotm"
text = (case / "gotm.yaml").read_text().replace("source: *", "source: '*'")
base = yaml.load(text, Loader=GotmLoader)  # GOTM writes a bare * that strict YAML parsers reject
out_name = list(base["output"].keys())[0]

for name, settings in CLOSURES.items():
    cfg = copy.deepcopy(base)
    deep_update(cfg["turbulence"], settings)
    if name == "kpp":
        cfg["cvmix"] = {"surface_layer": {"use": True, "kpp": {"use": True}},
                        "interior": {"use": True,
                                     "background": {"use": True},
                                     "shear": {"use": True},
                                     # interior convection crashes GOTM v6.0.8
                                     # (segmentation fault, tested 7 Nov 2026)
                                     "convection": {"use": False}}}
    yfile = case / f"gotm_{name}.yaml"
    out = yaml.safe_dump(cfg, sort_keys=False, width=1000)
    # GOTM's own YAML reader accepts no quoted strings and reads null literally
    out = re.sub(r"'([^']*)'", r"\1", out).replace(": null", ":")
    yfile.write_text(out)
    r = subprocess.run([gotm, yfile.name, "--output_id", f"_{name}"],
                       cwd=case, capture_output=True, text=True)
    print(f"{name:7s} exit={r.returncode}  ->  {out_name}_{name}.nc")
    if r.returncode:
        print(r.stdout[-800:], r.stderr[-800:])
