"""build_fixconf_launch.v2.py from build_fixconf_launch.py: an optional --n-sittings gives the lane's sitting count when a packet folder holds one sitting only (sitting 4 in packets.s4.v1). Nothing else changes.
usage: mk_build_fixconf_v2.py IN OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:50], t.count(old)); t = t.replace(old, new)
rep('ap.add_argument("--calls", type=int, default=30);', 'ap.add_argument("--calls", type=int, default=30); ap.add_argument("--n-sittings", type=int);')
rep('ns = len({p.name.split("_")[1] for p in pk.glob("sitting_*_part_*.md")})', 'ns = a.n_sittings or len({p.name.split("_")[1] for p in pk.glob("sitting_*_part_*.md")})')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
