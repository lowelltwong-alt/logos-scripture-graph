"""Lane T4: print named line ranges of named files (exact paths). Usage: _ranges.py SPEC where SPEC is
file:a-b[,a-b...];file:... with file relative to the mirror's sp_durable/Acts/tools (or ../ for Acts, gl: for greek_lib)."""
import sys
from pathlib import Path

MIR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4\mirror\M8")
T = MIR / "sp_durable" / "Acts" / "tools"
sys.stdout.reconfigure(encoding="utf-8")
for part in sys.argv[1].split(";"):
    f, rngs = part.split(":")
    p = (MIR / "greek_substrate" / "tools" / f[3:]) if f.startswith("gl=") else (T / f)
    L = p.read_text(encoding="utf-8").split("\n")
    for r in rngs.split(","):
        a, b = map(int, r.split("-"))
        print("===== %s %d-%d" % (f, a, b))
        for i in range(a, min(b, len(L)) + 1):
            print("%4d %s" % (i, L[i - 1][:220]))
