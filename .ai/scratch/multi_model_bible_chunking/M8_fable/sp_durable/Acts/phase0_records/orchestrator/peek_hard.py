import json, sys
from pathlib import Path
SP = Path(sys.argv[1])


def find_all(o, book, path="$"):
    out = []
    if isinstance(o, dict):
        if o.get("book") == book:
            out.append((path, o))
        for k, v in o.items():
            out += find_all(v, book, path + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += find_all(v, book, "%s[%d]" % (path, i))
    return out


for f in ("campaign/book_hardness_classification.v1.json", "campaign/hardness_batch_02.json"):
    for p, d in find_all(json.loads((SP / f).read_text(encoding="utf-8")), "Acts"):
        print(f.split("/")[-1], p, sorted(d), {k: d[k] for k in ("total", "track", "severe_axes", "owner_named", "source_batch") if k in d})
hb = find_all(json.loads((SP / "campaign/hardness_batch_02.json").read_text(encoding="utf-8")), "Acts")[0][1]
print("hb focus type", type(hb.get("extra_scrutiny_focus")).__name__, len(hb.get("extra_scrutiny_focus") or []))
