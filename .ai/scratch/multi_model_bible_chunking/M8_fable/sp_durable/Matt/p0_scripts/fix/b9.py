"""Batch 9 of Matthew's fix pass: one verse number in row 093 that the confirm lane FC found false (sitting 5, run matt_fixconf_FC_a1#e5, item R003).
The coordinating session's ruling R265 (2026-12-29T20:53Z), way B, under OW-40's rule for a later factual error:
"The Matthew session changes "14:33" to "14:34" in that one clause of row 093 and in the two places of its entry that repeat it. Nothing else."
This script does the row. One exact replacement that must stand once; every other value of every row is asserted unchanged. The new number was measured on Matthew's witness files first (witness_b9.py, PASS).
usage: b9.py ROWS_B8 OUTDIR   (writes rows_fixed.jsonl, FIX_LIST.json, FIX_LOG.json; create-only)"""
import copy, hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); O = Path(sys.argv[2]); O.mkdir(exist_ok=True); R = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]; was = copy.deepcopy(R)
assert hashlib.sha256(raw).hexdigest().startswith("03ee831704b5"), "not rows b8"
F = [("093", "strongest_rejected_alternative", "14:22 starts the sea crossing that runs to 14:33 (INFERRED)", "14:22 starts the sea crossing that runs to 14:34 (INFERRED)",
      "The row lets the crossing of the sea run to 14:33. The confirm lane FC (sitting 5, item R003) found that the crossing ends at 14:34; at 14:33 they are still in the boat.",
      "rp:Matt.14.34 \"Καὶ διαπεράσαντες ἦλθον\"; rp:Matt.14.33 \"οἱ δὲ ἐν τῷ πλοίῳ\"; SBLGNT has the same words at both verses, with a critical sign before πλοίῳ; WEB 14:34 \"When they had crossed over, they came to the land of Gennesaret\" (witness_b9.py); decision_trail/readers/FC/s5/fc_verdicts_FC_s5.json (item R003)",
      "Let the crossing run to 14:34.")]
items, log = [], []
for n, (d, f, old, new, wrong, ev, should) in enumerate(F, 1):
    r = next(x for x in R if x["decision_id"] == "M8-Matt-" + d)
    assert r[f].count(old) == 1 and sum(json.dumps(x, ensure_ascii=False).count(old) for x in R) == 1 and new not in r[f], (d, f); r[f] = r[f].replace(old, new)
    items.append({"n": n, "rows": ["M8-Matt-" + d], "kind": "fact", "finding": "claims", "fields": [f], "wrong": wrong, "evidence": ev, "should_stand": should, "source": "orchestrator"})
    log.append({"n": n, "status": "done", "rows": {"M8-Matt-" + d: [f]}, "note": ""})
diff = [(a["decision_id"], k) for a, b in zip(was, R) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
assert len(was) == len(R) == 202 and diff == [("M8-Matt-093", "strongest_rejected_alternative")], diff
(O / "rows_fixed.jsonl").open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R))
A, B = raw.split(b"\n"), (O / "rows_fixed.jsonl").read_bytes().split(b"\n"); assert len(A) == len(B) and [i for i, (x, y) in enumerate(zip(A, B)) if x != y] == [next(i for i, r in enumerate(R) if r["decision_id"] == "M8-Matt-093")], "another line's bytes differ"
json.dump({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 9, "sources": ["the confirm lane FC, sitting 5 (item R003), and the coordinating session's ruling R265 for that one number"], "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}, (O / "FIX_LIST.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"items": log}, (O / "FIX_LOG.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", len(items), "row lines with other bytes: 1 of", len(R), hashlib.sha256((O / "rows_fixed.jsonl").read_bytes()).hexdigest()[:12])
