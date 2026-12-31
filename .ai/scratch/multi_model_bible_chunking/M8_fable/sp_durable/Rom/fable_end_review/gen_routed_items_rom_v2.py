#!/usr/bin/env python3
"""Romans routed items, version 2: every line of version 1 unchanged, then the items that version 1 left out.

Found at the close by the atlas lane (2026-12-14): 148 end-review entries of landed packets were carried by no routed item.
  * The open questions of the INSTALLED strategy plan (19) are questions about the book: each becomes an item of its own.
  * The entries about tools and lanes (133 in 26 packets) are not about the rows: ONE item names the packets, with the count in
    each, so that none is lost and the list of book questions stays readable.
Version 1 stays: closing lanes pin it. usage (from SP): gen_routed_items_rom_v2.py (--write | --check)"""
import collections, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]; V1 = BK / "fable_end_review/routed_items.v1.jsonl"; OUT = BK / "fable_end_review/routed_items.v2.jsonl"
PLAN = "Rom/strategy_plan_Rom.json"; DIM = "Rom/deliverables/Rom_atlas_dimensions.v1.jsonl"
sha = lambda b: hashlib.sha256(b).hexdigest(); rd = lambda r: (BK.parent / r).read_bytes()
v1 = V1.read_bytes(); assert v1.endswith(b"\n") and b"\r" not in v1; old = [json.loads(l) for l in v1.decode("utf-8").splitlines()]
pb = rd(PLAN); q = json.loads(pb)["for_fable_end_review"]; add = []
first = {x["question"] for x in json.loads(rd("Rom/strategy_candidate/strategy_plan_Rom.a1.json"))["for_fable_end_review"]}
for n, x in enumerate(q, 1):
    add.append({"id": "ROM-FE-STRAT-%02d" % n, "book": "Rom", "from": "rom_strategy_a1#e1" if x["question"] in first else "the orchestrator's reconciliation of the two strategy checks (strategy_plan_Rom.a2 and a3)", "ruling": PLAN, "source": {"path": PLAN, "sha256": sha(pb), "list": "for_fable_end_review", "position": n, "source_id": "item-%d" % n},
                "what": x["question"], "why": "Working answer in force: %s Evidence: %s" % (x["working_answer"], x["evidence"]), "status": "open", "tier": "TRANSCRIBED"})
db = rd(DIM); c = [r for r in map(json.loads, db.decode("utf-8").splitlines()) if r.get("kind") == "end_review_entry_not_in_the_routed_list"]
tool = collections.Counter(r["source"]["path"] for r in c if "rom_strategy_a1" not in r["source"]["path"])
if len(c) - sum(tool.values()) != 15 or not first <= {y["question"] for y in q}:
    raise SystemExit("REFUSED: a strategy question is not covered by the installed plan")
add.append({"id": "ROM-FE-TOOLING-01", "book": "Rom", "from": "rom_close_atlas_a1#e1", "ruling": DIM, "source": {"path": DIM, "sha256": sha(db), "list": "end_review_entry_not_in_the_routed_list", "position": 1, "source_id": "tooling"},
            "what": "%d end-review entries about tools, checks and lanes stand in %d landed packets of this book and were not routed one by one: %s" % (sum(tool.values()), len(tool), "; ".join("Rom/%s (%d)" % k for k in sorted(tool.items()))),
            "why": "They question the tools, not the rows. Some were cured by a later tooling round; which ones was not measured.", "status": "open", "tier": "MEASURED"})
ids = [r["id"] for r in old + add]
if len(set(ids)) != len(ids): raise SystemExit("REFUSED: an id repeats")
b = v1 + b"".join((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8") for r in add)
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as o: o.write(b)
    print(json.dumps({"sha256": sha(b), "from_v1": len(old), "strategy": len(q), "tooling_entries": sum(tool.values()), "tooling_packets": len(tool), "written": len(ids)}))
else: raise SystemExit("usage: --write | --check")
