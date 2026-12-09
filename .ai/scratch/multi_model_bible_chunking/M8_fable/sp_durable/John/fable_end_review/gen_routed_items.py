"""Slice John's fable_end_review items from the pinned rulings (r1, r2) and the TF-5 arm-b hits into the 1Cor
m8_fable_end_review_item.v1 form. Writes OUT (scratch); the orchestrator installs it create-only."""
import hashlib, json, sys
from collections import OrderedDict
from pathlib import Path
SP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
ST = "OWED (OW-28: Fable reviews at the campaign's end; OW-30: no Fable call without new owner authorization)"
items = []
for name in ("john_controlling_agent_rulings_r1_e1.v1.json", "john_controlling_agent_rulings_r2_e1.v1.json"):
    p = SP / "John/review" / name
    d = json.loads(p.read_text(encoding="utf-8"))
    for r in d["rulings"]:
        for o in r.get("orders") or []:
            if isinstance(o, dict) and "fable" in str(o.get("to", "")):
                items.append({"schema": "m8_fable_end_review_item.v1", "book": "John", "id": r["id"],
                              "from": d["execution_id"], "ruling": r.get("ruling"), "decision": r.get("decision"),
                              "order": json.dumps(o, ensure_ascii=False),
                              "source": "review/%s sha256 %s" % (name, sha(p)), "status": ST})
p = SP / "John/review/cwo_john_tf5_sweep_report.v1.json"
by = OrderedDict()
for h in json.loads(p.read_text(encoding="utf-8"))["orders"]["CWO-JOHN-05b"]:
    by.setdefault(h["row"][-6:], []).append(h)
for row, hs in by.items():
    items.append({"schema": "m8_fable_end_review_item.v1", "book": "John", "id": "CWO-JOHN-05b:" + row,
                  "from": "cwo_john_tf5_sweep_report (arm b released; S2-03)", "ruling": "adopt",
                  "decision": "Open question(s) disclosed in %s before FIXUP-2 removed the pipeline wording; the "
                              "questions stay on this list unchanged." % row,
                  "order": None, "hits": [{"field": h["field"], "match": h["match"], "context": h["context"]}
                                         for h in hs],
                  "source": "review/%s sha256 %s" % (p.name, sha(p)), "status": ST})
OUT.write_bytes("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items).encode("utf-8"))
print(len(items), [i["id"] for i in items], hashlib.sha256(OUT.read_bytes()).hexdigest())
