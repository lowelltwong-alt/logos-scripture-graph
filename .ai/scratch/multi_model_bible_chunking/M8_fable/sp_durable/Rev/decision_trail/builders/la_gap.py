"""la_gap.py K AGENT: which lines of the entries file the run was not shown after asked_at, and what its Read calls returned."""
import json, sys
from pathlib import Path
sys.path.insert(0, "."); from read_coverage_rev import TD, pieces, sq
k, agent = int(sys.argv[1]), sys.argv[2]
ent = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\decision_trail\readers\R%d\asked_again_entries_R%d.txt" % (k, k))
msg = Path("rec/aa_ptr/asked_again_R%d.txt" % k).read_text(encoding="utf-8").strip()
recs = [json.loads(l) for l in next(TD.glob("agent-%s.jsonl" % agent)).read_text(encoding="utf-8").split("\n") if l.strip()]
txt = lambda c: c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
i0 = next(i for i, r in enumerate(recs) if r.get("type") == "user" and msg in txt((r.get("message") or {}).get("content")))
res = []
for r in recs[i0 + 1:]:
    for b in (r.get("message") or {}).get("content") or []:
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Read" and "asked_again_entries" in json.dumps(b.get("input")): print("READ input:", {x: y for x, y in b["input"].items() if x != "file_path"})
        if isinstance(b, dict) and b.get("type") == "tool_result": res.append(txt(b.get("content")))
for t in res:
    if "asked_again_entries" in t or '"decision_id"' in t: print("result chars", len(t), "| last 200:", repr(t[-200:]))
S = sq("\n".join(res)); L = ent.read_text(encoding="utf-8").split("\n")
print("lines", len(L), "| longest", max(map(len, L)), "| lines over 2000:", sum(len(x) > 2000 for x in L))
for i, x in enumerate(L, 1):
    P = [p for p in pieces(sq(x)) if len(p) >= 12]
    if not P: continue
    c = sum(len(p) for p in P if p in S) / sum(map(len, P))
    if c < .99: print("line %d len %d shown %.2f | %s" % (i, len(x), c, x[:90]))
