"""True places in RP and SBLGNT for keys (Strong's numbers or Greek runs), and sign verses in a range. usage: lookup.py SP KEY [KEY ...] [--signs C:V-C:V]"""
import json, sys
from collections import Counter
from pathlib import Path
sp = Path(sys.argv[1]); a = sys.argv[2:]; sg = None
if "--signs" in a: i = a.index("--signs"); sg = a[i + 1]; del a[i:i + 2]
sys.path.insert(0, str(sp / "Acts/p0_scripts")); sys.argv = ["x"]
import check_place_claims_acts as C
B = C.Book(sp / "Acts/lexical/acts_words.v1.jsonl"); f = lambda ps: " ".join("%d:%d%s" % (*v, "" if n == 1 else "x%d" % n) for v, n in Counter(ps).items())
for k in a: p, q = B.places(k, "rp"), B.places(k, "sbl"); print(k, "| RP", len(p), "in", len(set(p)), "verses:", f(p)[:330], "| SBL", len(q), "" if p == q else f(q)[:160])
if sg:
    x, y = (tuple(map(int, z.split(":"))) for z in sg.split("-")); P = json.loads((sp / "Acts/pmarks_Acts.json").read_text(encoding="utf-8"))
    print("signs", [v for v in P["sbl_variant_sites"] if x <= tuple(map(int, str(v if isinstance(v, str) else v.get("ref", v)).replace("Acts.", "").split("."))) <= y] if isinstance(P["sbl_variant_sites"], list) else [v for v in P["sbl_variant_sites"] if x <= tuple(map(int, v.replace("Acts.", "").split("."))) <= y])
