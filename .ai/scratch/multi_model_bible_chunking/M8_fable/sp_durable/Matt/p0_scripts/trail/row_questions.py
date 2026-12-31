"""Every question a final row puts to the end review, as an item of the end-review list, so that none stands only inside a row.
usage: row_questions.py FINAL_ROWS.jsonl OUT.jsonl LIST.jsonl [LIST.jsonl ...]   (LIST: the lists that exist; the items name what they already hold on the same passage; OUT is create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
rows, out, lists = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]; R = [json.loads(l) for l in rows.read_text(encoding="utf-8").splitlines() if l.strip()]; H = collections.defaultdict(list)
for f in lists:
    for l in Path(f).read_text(encoding="utf-8").splitlines():
        if l.strip(): x = json.loads(l); [H[d].append(x["id"]) for d in x.get("decision_ids") or []]
ASK = re.compile(r"\bend[- ]review\b|\bto Fable\b"); TIER = re.compile(r"\s*\((?:EXTRACTED|MEASURED|INFERRED|REPORTED|ASSUMED|UNAVAILABLE)[^()]*\)"); o, seen = [], set()
def strings(v): return [v] if isinstance(v, str) else [s for q in (v.values() if isinstance(v, dict) else v) for s in strings(q)] if isinstance(v, (list, dict)) else []
for r in R:
    for k, v in r.items():
        for t in strings(v):
            for s in re.split(r"(?<=[.])\s+(?=[A-Z0-9])", t):
                if not ASK.search(s) or (r["decision_id"], s) in seen: continue
                seen.add((r["decision_id"], s)); q = TIER.sub("", s).strip(); q = re.sub(r"^Question for the end review:\s*(\w)", lambda m: m[1].upper(), q); q = q[:-1] + "?" if s.startswith("Question for") and q.endswith(".") else q
                o.append({"schema": "m8_fable_end_review_item.v1", "book": "Matt", "id": "ROWQ-%02d" % (len(o) + 1), "from": "the row itself", "ruling": "route_to_fable", "decision": "The passage %s stands as it is." % r["span"].replace("Matt.", "").replace(".", ":"), "order": q, "source": "%s, field %s" % (rows.name, k), "rows_sha256": hashlib.sha256(rows.read_bytes()).hexdigest(), "also_on_this_passage": H[r["decision_id"]], "status": "open", "decision_ids": [r["decision_id"]]})
with out.open("xb") as f: f.write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in o).encode("utf-8"))
print(len(o), "questions in", len({x["decision_ids"][0] for x in o}), "rows;", sum(not x["also_on_this_passage"] for x in o), "on passages the lists do not name")
for x in o: print(x["id"], x["decision_ids"][0][-3:], x["decision"][12:30], "|", x["order"][:170])
