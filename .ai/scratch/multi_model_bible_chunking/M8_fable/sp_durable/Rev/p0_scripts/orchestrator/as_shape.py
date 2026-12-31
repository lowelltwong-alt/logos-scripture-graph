import json, sys
from pathlib import Path
# shape of one extract: top-level keys, one lemma row, and any field naming Abbott-Smith
p = Path(sys.argv[1]); raw = p.read_text(encoding="utf-8")
try: rows = [json.loads(raw)]
except ValueError: rows = [json.loads(l) for l in raw.splitlines()]
print(p.name, "records", len(rows), {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in list(rows[0].items())[:14]})
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if "abbott" in k.lower() or (isinstance(v, str) and ("abbott" in v.lower() or "K_AS" in v)): yield path + "/" + k, str(v)[:200]
            yield from walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, path + "/%d" % i)
n = 0
for i, r in enumerate(rows):
    for path, v in walk(r):
        print(i, path, "|", v); n += 1
        if n > 7: sys.exit()
