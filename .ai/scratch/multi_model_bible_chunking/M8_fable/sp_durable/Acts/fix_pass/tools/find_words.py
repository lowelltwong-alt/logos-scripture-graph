"""Every string field, in every JSON/JSONL record under the given roots, whose text contains WORD; prints file, record id, field path and the
sentence. Searches every field of every record (absence claims need it). Skips .pre_ copies.
usage: find_words.py WORD OUT.txt ROOT ...  (writes all hits to OUT.txt; prints a count per file)"""
import json, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
word, op, roots = sys.argv[1], sys.argv[2], sys.argv[3:]
hits, per = [], Counter()
def walk(v, path, f, rid):
    if isinstance(v, str):
        if word in v:
            for s in re.split(r"(?<=[.;])\s+", v):
                if word in s: hits.append(f"{f} | {rid} | {path} | {s}"); per[f] += 1
    elif isinstance(v, dict):
        for k, x in v.items(): walk(x, f"{path}.{k}" if path else k, f, rid)
    elif isinstance(v, list):
        for n, x in enumerate(v): walk(x, f"{path}[{n}]", f, rid)
for root in roots:
    ps = [Path(root)] if Path(root).is_file() else sorted(Path(root).rglob("*"))
    for p in ps:
        if not p.is_file() or ".pre_" in p.name or p.suffix not in (".json", ".jsonl"): continue
        t = p.read_text(encoding="utf-8", errors="replace")
        if word not in t: continue
        recs = []
        try: recs = [json.loads(t)]
        except Exception:
            recs = [json.loads(x) for x in t.splitlines() if x.strip()]
        for o in recs:
            rid = (o.get("decision_id") or o.get("id") or "") if isinstance(o, dict) else ""
            walk(o, "", p.as_posix(), rid)
open(op, "w", encoding="utf-8", newline="\n").write("\n".join(hits) + "\n")
print("hits", len(hits))
for f, n in per.most_common(): print(n, f)
