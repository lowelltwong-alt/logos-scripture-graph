"""Batch 3: the sign labels. Applies b3_edits.py to the rows of batch 2, each edit in the one sentence it names, and writes the rows, the list and the log.
usage: b3.py ROWS SIGNS.json OUTDIR"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; from b3_edits import E
src, O = Path(sys.argv[1]), Path(sys.argv[3]); O.mkdir(exist_ok=True); d = json.load(open(sys.argv[2], encoding="utf-8")); X, SV = d["sentences"], d["signed"]; sh = lambda b: hashlib.sha256(b).hexdigest()
rows = [json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]; R = {r["decision_id"][-3:]: r for r in rows}; items, log, per = [], [], {}
for i, a, b in E:
    x = X[i]; r = R[x["row"]]; f = x["field"]; v = r[f]; assert x["s"].count(a) == 1, (i, "words not once in the sentence"); new = x["s"].replace(a, b)
    if isinstance(v, list): at = [k for k, y in enumerate(v) if isinstance(y, str) and x["s"] in y]; assert len(at) == 1 and v[at[0]].count(x["s"]) == 1, (i, "sentence", at); v[at[0]] = v[at[0]].replace(x["s"], new)
    else: assert v.count(x["s"]) == 1, (i, "sentence"); r[f] = v.replace(x["s"], new)
    per.setdefault(r["decision_id"], []).append((f, x["s"], new, x["refs"]))
for n, (k, L) in enumerate(sorted(per.items(), key=lambda t: next(r["chunk_index_in_book"] for r in rows if r["decision_id"] == t[0])), 1):
    fs = list(dict.fromkeys(f for f, *_ in L)); vs = list(dict.fromkeys(v for *_, q in L for v in q if v in SV))
    items.append({"n": n, "rows": [k], "kind": "fact", "finding": "sign label", "fields": fs, "wrong": " / ".join("%s: %s" % (f, s) for f, s, *_ in L), "evidence": "The words on which SBLGNT's signs stand: " + "; ".join("%s %s" % (v, ", ".join(SV[v])) for v in vs), "should_stand": "Name the word that carries the sign, or say that the sign is in the verse; and if a verse has more signs than the row names, say so.", "source": "orchestrator"})
    log.append({"n": n, "status": "done", "rows": {k: fs}, "note": ""})
w = lambda n, t: (O / n).write_bytes(t.encode("utf-8")); w("rows_fixed.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
w("FIX_LIST.json", json.dumps({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 3, "sources": ["a search of every sentence about SBLGNT's signs in the 201 rows against the words that carry one in Matt_sbl.txt"], "rows_sha256": sh(src.read_bytes()), "items": items}, ensure_ascii=False, indent=1) + "\n"); w("FIX_LOG.json", json.dumps({"items": log}, ensure_ascii=False, indent=1) + "\n")
print(len(E), "sentences in", len(per), "rows;", [k[-3:] for k in per])
