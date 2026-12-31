# R275 point 3: compares every Acts-READERS-* item with the breaks in the final rows. Reads only.
# usage: compare_reader_items.py ROWS OUT.json   (run from sp_durable)
import hashlib, json, re, sys
from pathlib import Path
rows_p, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = [json.loads(l) for l in rows_p.read_text(encoding="utf-8").splitlines() if l.strip()]
start = {}
for r in rows:
    a = re.fullmatch(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)", r["span"]); start[f"{a[1]}:{a[2]}"] = r["decision_id"]
breaks = [k for k in start if k != "1:1"]
end = {r["decision_id"]: r["span"] for r in rows}
items = []
for p in sorted(Path("Acts/fable_end_review").glob("routed_items*.jsonl")):
    if ".pre_" in p.name: continue
    for n, l in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        x = json.loads(l)
        if x["id"].startswith("Acts-READERS-"): items.append((p, n, x))
res = []
for p, n, x in items:
    w = x["what"]; v = x["verse"]
    m = re.fullmatch(r"Neither blind reader drew the break Acts makes at (\d+:\d+) \(between (M8-Acts-\d+)(?: and (M8-Acts-\d+))?\)\.", w)
    b = re.fullmatch(r"Both blind readers drew a break at (\d+:\d+), where Acts has none.*", w, re.S)
    kind = "neither_drew" if m else "both_drew" if b else "UNREAD"
    if kind == "UNREAD": res.append({"id": x["id"], "line": n, "kind": kind, "what": w}); continue
    at = (m or b)[1]; has = at in start
    names_ok = (not m) or (has and start[at] == m[3])      # an item that names one passage (7:2, inside M8-Acts-028) speaks of a break that is no longer there
    now = "holds" if (has if m else not has) else "no longer true"
    res.append({"id": x["id"], "line": n, "file": p.name, "kind": kind, "at": at, "same_verse_field": at == v, "break_there_now": has,
                "opens": start.get(at), "statement_today": now, "passages_named_right": names_ok, "decision_ids": x["decision_ids"], "what": w})
o = {"rows": str(rows_p).replace("\\", "/"), "rows_sha256": hashlib.sha256(rows_p.read_bytes()).hexdigest(), "breaks": len(breaks), "items": len(res), "results": res}
out.write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
from collections import Counter
print(o["rows_sha256"][:12], "breaks", len(breaks), "items", len(res), Counter((r["kind"], r.get("statement_today"), r.get("passages_named_right")) for r in res))
for r in res:
    if r["kind"] == "UNREAD" or r["statement_today"] != "holds" or not r["passages_named_right"] or not r["same_verse_field"] or r["kind"] == "both_drew": print(json.dumps(r, ensure_ascii=False))
