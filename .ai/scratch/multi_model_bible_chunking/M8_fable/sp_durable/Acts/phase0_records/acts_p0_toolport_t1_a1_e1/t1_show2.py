"""Compact view of the Acts inventory's evidence, formulae and pairs for the claim-arm decision."""
import json, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T1")
inv = json.loads((OUT / "mirror/M8/sp_durable/Acts/acts_device_inventory.json").read_text(encoding="utf-8"))
csc = inv["citation_sweep_constants"]
for f, e in csc["claim_arm_evidence"].items():
    e = dict(e)
    print("EV", f, json.dumps({k: v for k, v in e.items() if k not in ("members",)}, ensure_ascii=False)[:700])
fo = inv["formulae"]
print("FORMULAE type", type(fo).__name__, (list(fo)[:5] if isinstance(fo, dict) else len(fo)))
mem = set(m for f in ("RESURRECTION_KERYGMA", "VISION", "SPIRIT_FILLING", "ANGEL", "WITNESS") for m in csc["family_members"][f])
items = fo.items() if isinstance(fo, dict) else enumerate(fo)
for k, v in items:
    name = k if isinstance(fo, dict) else (v.get("name") or v.get("id"))
    if name in mem or (isinstance(fo, dict) and k in ("_schema", "note", "statement")):
        print("F", name, json.dumps(v, ensure_ascii=False)[:600])
for k in ("RESURRECTION_KERYGMA_PAIRS", "VISION_PAIRS", "NARRATIVE_TRANSITION_SBL_ONLY_PAIRS", "SPIRIT_FILLING_PAIRS",
          "ANGEL_PAIRS", "WITNESS_PAIRS", "GROWTH_NOTICE_PAIRS", "CITATION_PAIRS"):
    print("P", k, csc[k])
print("NT19", [p for p in csc["NARRATIVE_TRANSITION_PAIRS"] if p[0] in (19, 24, 28)])
print("ABSENT", csc["consumer_keys_absent_in_acts"])
print("FFER", json.dumps(inv.get("for_fable_end_review"), ensure_ascii=False)[:1500])
