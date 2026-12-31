"""Read-only probe of the Acts facts acts_lib.py will assert (2026-12-09). Writes nothing; prints JSON."""
import collections
import importlib.util
import json
import re
import sys
from pathlib import Path

SPBOOK = Path(__file__).resolve().parents[1]
G = SPBOOK.parents[1] / "greek_substrate" / "tools" / "greek_lib.py"
spec = importlib.util.spec_from_file_location("greek_lib", G)
g = importlib.util.module_from_spec(spec)
sys.modules["greek_lib"] = g
spec.loader.exec_module(g)
sys.stdout.reconfigure(encoding="utf-8")

clean = (SPBOOK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")
kinds = collections.Counter()
maxv = collections.defaultdict(int)
ch = None
for ln in clean:
    if ln.startswith("===== ACTS "):
        ch = int(ln.split()[2])
    elif ln.startswith("[v] "):
        maxv[ch] = max(maxv[ch], int(ln[4:].split(" ", 1)[0]))
    elif ln in ("", "¶"):
        kinds[repr(ln)] += 1
    else:
        m = re.match(r"\s*(\|[a-z]+\d?|¶)", ln)
        kinds[m.group(1) if m else "OTHER:" + ln[:30]] += 1
web = g.load_web()["Acts"]
rp = g.load_rp()["Acts"]
sbl = g.load_sbl()["Acts"]
sig = collections.Counter(c for t in sbl.values() for c in t if 0x2E00 <= ord(c) <= 0x2E05)
dbl = sum(t.count(c) for t in list(rp.values()) + list(sbl.values()) for c in "⟦⟧")
print(json.dumps({"last_verse_max": dict(maxv), "continuation_kinds": dict(kinds),
                  "web_lib_verses": len(web), "rp_lib": len(rp), "sbl_lib": len(sbl),
                  "rp_empty_texts": [k for k, t in rp.items() if not t],
                  "sbl_signs": {"U+%04X" % ord(k): v for k, v in sorted(sig.items())}, "double_brackets": dbl,
                  "web_empty_acts": sorted((c, v) for b, c, v in g.WEB_EMPTY if b == "Acts")}, ensure_ascii=False))
