"""Batch 10 of Matthew's fix pass: two references that row 150 (23:13-15) left out beside two quoted Greek words. The words are true and stay as they are.
Found on 2026-12-29 by the book's own suite (citation_sweep.py, two problems), which had not been run on rows b7, b8 and b9. The quotation came in with batch 7 item 8.
The coordinating session's ruling R284 (2026-12-29T23:48Z), way B, its reading of OW-40:
"The words are true and stay as they are. Two references are added so the citation check can find them." ... "exactly that one field changes; the whole suite is GREEN on the new rows"
One exact replacement that must stand once; every other value of every row is asserted unchanged. Both words were measured at the two places first (witness_b10.py, PASS).
usage: b10.py ROWS_B9 OUTDIR   (writes rows_fixed.jsonl, FIX_LIST.json, FIX_LOG.json; create-only)"""
import copy, hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); O = Path(sys.argv[2]); O.mkdir(exist_ok=True); R = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]; was = copy.deepcopy(R)
assert hashlib.sha256(raw).hexdigest().startswith("81f2ed543dfd"), "not rows b9"
F = [("150", "device_notes", "(RP \"τῶν χηρῶν\", SBLGNT \"τῶν οὐρανῶν\")", "(RP \"τῶν χηρῶν\" rp:Matt.23.13, SBLGNT \"τῶν οὐρανῶν\" sbl:Matt.23.13)",
      "Two quoted Greek words stand without the reference that the citation check looks for beside a quotation. The words themselves are true at 23:13 in their editions.",
      "citation_sweep.py on rows b9: two problems, both in this field; rp:Matt.23.13 \"τῶν χηρῶν\"; sbl:Matt.23.13 \"κλείετε τὴν βασιλείαν τῶν οὐρανῶν\" (witness_b10.py)",
      "Give each of the two quotations its reference: rp:Matt.23.13 and sbl:Matt.23.13. No word changes.")]
items, log = [], []
for n, (d, f, old, new, wrong, ev, should) in enumerate(F, 1):
    r = next(x for x in R if x["decision_id"] == "M8-Matt-" + d)
    assert r[f].count(old) == 1 and sum(str(v).count(old) for x in R for v in x.values()) == 1 and new not in r[f], (d, f); r[f] = r[f].replace(old, new)
    items.append({"n": n, "rows": ["M8-Matt-" + d], "kind": "form", "finding": "notes", "fields": [f], "wrong": wrong, "evidence": ev, "should_stand": should, "source": "orchestrator"})
    log.append({"n": n, "status": "done", "rows": {"M8-Matt-" + d: [f]}, "note": ""})
diff = [(a["decision_id"], k) for a, b in zip(was, R) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
assert len(was) == len(R) == 202 and diff == [("M8-Matt-150", "device_notes")], diff
A0, B0 = was[[x["decision_id"] for x in was].index("M8-Matt-150")]["device_notes"], next(x for x in R if x["decision_id"] == "M8-Matt-150")["device_notes"]
assert B0.replace(" rp:Matt.23.13, SBLGNT \"τῶν οὐρανῶν\" sbl:Matt.23.13)", ", SBLGNT \"τῶν οὐρανῶν\")") == A0, "more than the two references changed"
(O / "rows_fixed.jsonl").open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R))
A, B = raw.split(b"\n"), (O / "rows_fixed.jsonl").read_bytes().split(b"\n"); assert len(A) == len(B) and [i for i, (x, y) in enumerate(zip(A, B)) if x != y] == [next(i for i, r in enumerate(R) if r["decision_id"] == "M8-Matt-150")], "another line's bytes differ"
json.dump({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 10, "sources": ["the book's own suite (citation_sweep.py on rows b9, 2026-12-29) and the coordinating session's ruling R284 for the two references"], "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}, (O / "FIX_LIST.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"items": log}, (O / "FIX_LOG.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", len(items), "row lines with other bytes: 1 of", len(R), hashlib.sha256((O / "rows_fixed.jsonl").read_bytes()).hexdigest()[:12])
