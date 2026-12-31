"""cover.v3.py from cover.v2.py: two thresholds while scanning. A piece of the value as read counts from MIN characters (the readers' own wording of this same value), a copy
from the pool only from COPY_MIN characters: v2 took short chance matches (16+ characters of template text found somewhere in the pool) and so jumped past the start of the
reader's own long copy. usage (from SP) of the made file: cover.v3.py MIN COPY_MIN OUT.json. usage: mk_cover_v3.py V2.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b, n=1):
    global t; assert t.count(a) == n, (a[:50], t.count(a)); t = t.replace(a, b)
rep("MIN, OUT = int(sys.argv[1]), sys.argv[2];", "MIN, CMIN, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3];")
rep("        if max(a, b) >= MIN:\n", "        if a >= MIN or b >= CMIN:\n")
rep("            if a >= b: cov.append([\"as_read\", i, a]); i += a\n", "            if a >= MIN and (a >= b or b < CMIN): cov.append([\"as_read\", i, a]); i += a\n")
rep('"schema": "m8_r205a_cover.v2", "min": MIN,', '"schema": "m8_r205a_cover.v3", "min": MIN, "copy_min": CMIN,')
t = '"""v3 (mk_cover_v3.py): as-read pieces from MIN, pool copies from COPY_MIN. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
