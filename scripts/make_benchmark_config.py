"""Build the entrainment benchmark configuration for Step 8.

The full entrainment configuration provides the physical set-up of the
benchmark. Its turbulence and cvmix sections are replaced by those of the
full Station M configuration, so the benchmark tests the closures exactly
as they are set up for Station M. Both input files stay unchanged.

Usage: python3 make_benchmark_config.py <entrainment_full.yaml> <station_m_full.yaml> <output.yaml>
"""
import sys, pathlib

SECTIONS = ["turbulence", "cvmix"]

def sections(lines):
    """First and last line (plus one) of every top-level section."""
    starts = [i for i, l in enumerate(lines) if l[:1].isalpha()]
    ends = starts[1:] + [len(lines)]
    return {lines[s].split(":")[0]: (s, e) for s, e in zip(starts, ends)}

ent = pathlib.Path(sys.argv[1]).expanduser().read_text().splitlines()
stm = pathlib.Path(sys.argv[2]).expanduser().read_text().splitlines()
out = pathlib.Path(sys.argv[3]).expanduser()
se, ss = sections(ent), sections(stm)

new = list(ent)
for name in sorted(SECTIONS, key=lambda n: se[n][0], reverse=True):  # bottom-up
    a, b = se[name]
    c, d = ss[name]
    new[a:b] = stm[c:d]
    print(f"{name}: lines {a + 1} to {b} replaced by Station M lines {c + 1} to {d}")

out.write_text("\n".join(new) + "\n")
print(f"{len(new)} lines written to {out}")
