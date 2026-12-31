"""Batch 8 of Matthew's fix pass: one phrase of row 181 that the confirm lane FC found false (sitting 1, item R010). The orchestrating session's ruling, 2026-12-22:
"yes to b8, for that one phrase only: 'the named garden' becomes 'the named place'. It is a factual byte error" (OW-40: orchestrator fix plus the ONE confirm lane, FC sitting 4).
One exact replacement that must stand once; spans are asserted unchanged. The new wording's facts were measured on Matthew's witness files first (witness_b8.v2.py, PASS).
usage: b8.py ROWS_B7 OUTDIR   (writes rows_fixed.jsonl, FIX_LIST.json, FIX_LOG.json; create-only)"""
import hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); O = Path(sys.argv[2]); O.mkdir(exist_ok=True); R = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]; spans = [r["span"] for r in R]
F = [("181", "observed_substrate_signals", 0, "place clause opening 26:36, the named garden (INFERRED)", "place clause opening 26:36, the named place (INFERRED)",
      "The row calls the place of 26:36 a garden. The confirm lane FC (sitting 1, item R010) found that Matthew 26:36 says only a place called Gethsemane; the garden is John 18:1.",
      "rp:Matt.26.36 \"εἰς χωρίον λεγόμενον Γεθσημανῆ\"; WEB 26:36 \"a place called Gethsemane\"; no 'garden' in WEB 26:36-26:46 and no κῆπος in RP 26:36-26:46 (witness_b8.v2.py); decision_trail/readers/FC/s1/confirm_FC_s1.json (item R010)",
      "Say the named place.")]
items, log = [], []
for n, (d, f, ix, old, new, wrong, ev, should) in enumerate(F, 1):
    r = next(x for x in R if x["decision_id"] == "M8-Matt-" + d)
    assert r[f][ix] == old and sum(json.dumps(x, ensure_ascii=False).count("the named garden") for x in R) == 1, (d, f, ix); r[f][ix] = new
    items.append({"n": n, "rows": ["M8-Matt-" + d], "kind": "fact", "finding": "claims", "fields": [f], "wrong": wrong, "evidence": ev, "should_stand": should, "source": "orchestrator"})
    log.append({"n": n, "status": "done", "rows": {"M8-Matt-" + d: [f]}, "note": ""})
assert [r["span"] for r in R] == spans
(O / "rows_fixed.jsonl").open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R))
json.dump({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 8, "sources": ["the confirm lane FC, sitting 1 (item R010), and the orchestrating session's ruling allowing b8 for that one phrase"], "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}, (O / "FIX_LIST.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"items": log}, (O / "FIX_LOG.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", len(items), hashlib.sha256((O / "rows_fixed.jsonl").read_bytes()).hexdigest()[:12])
