import json, re
from collections import Counter
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
L = json.load(open(SP + r"review\r1\FIX_LIST.json", encoding="utf-8")); items = L["items"] if isinstance(L, dict) else L
for i in items:
    if i.get("kind") == "boundary": print("ITEM", i["rows"], "...", i["should_stand"][500:], "\n", {k: v for k, v in i.items() if k not in ("wrong", "evidence", "should_stand", "rows")}, "\n")
load = lambda p: [json.loads(x) for x in open(p, encoding="utf-8").read().split("\n") if x]
b = load(SP + r"review\r1\reviewed_rows.jsonl"); a = load(OUT + "rows_fixed.jsonl")
q = lambda r: bool(re.search(r"[Oo]pen question|end review|stays? open|remains open|left open", r["device_notes"] + r["strongest_rejected_alternative"] + r["boundary_rationale"]))
print("before (confidence, flag, open-question words):"); 
for k, n in sorted(Counter((r["confidence"], r["frontier_flag_considered"], q(r)) for r in b).items(), key=str): print(k, n)
print("high+true:", [(r["decision_id"], q(r)) for r in b if r["confidence"] == "high" and r["frontier_flag_considered"]])
print("old:", [(r["decision_id"], r["confidence"], r["frontier_flag_considered"], q(r)) for r in b if r["decision_id"] in ("W8-001", "W8-002", "W9-007")])
for r in b:
    if r["decision_id"] in ("W8-001", "W8-002"):
        for m in re.finditer(r"[^.]*(?:[Oo]pen question|end review|frontier)[^.]*\.", r["device_notes"] + r["strongest_rejected_alternative"] + r["boundary_rationale"]): print(r["decision_id"], m.group(0))
