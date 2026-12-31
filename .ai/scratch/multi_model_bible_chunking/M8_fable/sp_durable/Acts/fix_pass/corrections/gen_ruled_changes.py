"""Lists the changes that rulings R253, R255 and R209 (point 3) ask for in Acts' decision record, one line per change. It changes nothing itself.
usage (sp_durable): gen_ruled_changes.py WORDS_RULED.json OUT.json ROUTED.jsonl [ROUTED.jsonl ...]   (the new end-review item files, in the order of their names)"""
import hashlib, json, sys
from pathlib import Path
ITEM = "A question about it was sent on to the end review"; EITHER = "The Sonnet reader could go either way on a break here"
W = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); files = [Path(p) for p in sys.argv[3:]]; assert [p.name for p in files] == sorted(p.name for p in files)
live = [p.name for p in Path("Acts/fable_end_review").glob("routed_items*.jsonl") if ".pre_" not in p.name]
assert all(p.name > max(n for n in live if n not in {q.name for q in files}) for p in files), "the new files must sort after the live ones, or the items would stand in another order"
R253 = "R253, point 2 (one end-review item for each passage whose row holds a statement a reader called false)"; WQ = "R253, point 4 (the writer's questions are sent on)"
OBJ = "R253, point 5 (the two readers' objection is an end-review item)"; EDGE = "R209, point 3 (a question about an edge stands under both passages of that edge)"; HARD = "R255, point 1 (the doubt is named among the reasons for listing)"
out, items = [], {}
for p in files:
    dig = hashlib.sha256(p.read_bytes()).hexdigest()
    for l in p.read_text(encoding="utf-8").splitlines():
        x = json.loads(l); own = "M8-Acts-" + x["id"].rsplit("-", 1)[1]
        for u in x["decision_ids"]:
            why = OBJ if x["id"].startswith("Acts-LISTING-") else EDGE if u != own else R253 if x["id"].startswith("Acts-ROWS-") else WQ
            items.setdefault(u, []).append(why)
            if (x["id"], u) == ("Acts-WRITER-085", "M8-Acts-085"): continue  # finding K5-05 puts this one in
            out.append({"decision_id": u, "field": "end_review_items", "op": "add", "new": {"item": x["id"], "words": x["what"], "file": "sp_durable/Acts/fable_end_review/" + p.name, "sha256": dig}, "ruling": why})
for u in sorted(items): out.append({"decision_id": u, "field": "listed_because", "op": "add_if_missing", "new": ITEM, "ruling": items[u][-1]})
for n in W["sonnet_either_way"]: out.append({"decision_id": "M8-Acts-" + n, "field": "listed_because", "op": "add", "new": EITHER, "ruling": HARD})
for n, (old, new) in sorted(W["still_open"].items()):
    u = "M8-Acts-" + n; assert u in items, n
    out.append({"decision_id": u, "field": "still_open", "op": "replace", "old": old, "new": new, "ruling": items[u][-1], "why": "the sentence said that nothing about this passage was sent to the end review, and that is no longer true"})
Path(sys.argv[2]).write_bytes((json.dumps({"schema": "acts_ruled_changes.v1", "book": "Acts", "changes": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(out), "changes in", len({c["decision_id"] for c in out}), "entries:", " ".join(sorted({c["decision_id"][8:] for c in out})))
