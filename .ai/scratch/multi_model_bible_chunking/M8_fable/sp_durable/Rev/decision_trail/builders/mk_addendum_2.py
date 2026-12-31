"""Write Rev/fable_end_review/routed_items.addendum_2.jsonl: the five new end-review items of the Fable boss run rev_merged_close_boss_mb3_a1, word for word.
They stand beside routed_items.v1.jsonl, not in it: the two closing lanes a5 graded the atlas feed, and the feed counts the items of the v1 list per passage.
usage: mk_addendum_2.py SP OUT"""
import hashlib, json, sys
from pathlib import Path
SP, out = Path(sys.argv[1]), Path(sys.argv[2])
rel = "Rev/merged_close/boss_mb3_e1/ruling.json"
b = (SP / rel).read_bytes(); h = hashlib.sha256(b).hexdigest()
assert h == "793612580efe95b3dc9307bc0c119ff469cd18964ea5c8a277cd43770727d21b", h
r = json.loads(b)
known = set()
for p in sorted((SP / "Rev/fable_end_review").glob("routed_items*.jsonl")):
    if ".pre_" not in p.name and p.name != "routed_items.addendum_2.jsonl":
        known |= {json.loads(x)["id"] for x in p.read_text(encoding="utf-8").splitlines() if x.strip()}
last = max(int(i.rsplit("-", 1)[1]) for i in known if i.startswith("REV-FE-BOSS-"))
assert last == 14, last
rows = []
for k, x in enumerate(r["end_review_items"], 1):
    rows.append({"id": "REV-FE-BOSS-%02d" % (last + k), "book": "Rev", "from": "the Fable boss ruling on the merged close",
                 "ruling": "none: sent to the end review by the boss ruling", "verses": x["verses"], "verses_from": x.get("verses_from") or "the item's own words",
                 "source": {"path": rel, "sha256": h, "list": "end_review_items", "position": k, "key": x["key"]},
                 "what": x["what"], "why": x["why"], "status": "open", "tier": "TRANSCRIBED", "decision_ids": x["decision_ids"]})
assert len(rows) == 5 and not known & {y["id"] for y in rows}
for y, x in zip(rows, r["end_review_items"]): assert (y["what"], y["why"], y["verses"]) == (x["what"], x["why"], x["verses"])
out.write_text("".join(json.dumps(y, ensure_ascii=False) + "\n" for y in rows), encoding="utf-8", newline="\n")
sys.stdout.reconfigure(encoding="utf-8")
print(len(rows), [(y["id"], y["source"]["key"], y["decision_ids"]) for y in rows], hashlib.sha256(out.read_bytes()).hexdigest())
