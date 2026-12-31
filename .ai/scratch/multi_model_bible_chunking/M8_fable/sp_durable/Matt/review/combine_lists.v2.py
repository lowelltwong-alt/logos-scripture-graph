"""v2 (mk_combine_v2.py): refuses an already joined list as input. Join the lists and logs of several batches of the one fix pass into one list and one log against the reviewed rows, so that check_fix_pass.py can compare first and last state, and the confirm reader sees every asked change once.
An item of a later batch on a row that batch 1 made (it does not exist among the reviewed rows) is added to the `should_stand` of the division that made the row. usage: combine_lists.py REVIEWED_ROWS OUT_LIST OUT_LOG LIST1 LOG1 [LIST2 LOG2 ...]"""
import hashlib, json, sys
from pathlib import Path
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); raw = Path(sys.argv[1]).read_bytes(); B = {json.loads(x)["decision_id"] for x in raw.decode("utf-8").split("\n") if x.strip()}; items, log, src = [], [], []
for k in range(4, len(sys.argv), 2):
    L, G = j(sys.argv[k]), {x["n"]: x for x in j(sys.argv[k + 1])["items"]}
    if L.get("batch") == "joined" or any("from" in x for x in L["items"]): raise SystemExit("REFUSED: %s is already a joined list; give each batch's own list (v2)" % sys.argv[k])
    src.append({"list": hashlib.sha256(Path(sys.argv[k]).read_bytes()).hexdigest(), "log": hashlib.sha256(Path(sys.argv[k + 1]).read_bytes()).hexdigest(), "items": len(L["items"])})
    for it in L["items"]:
        a = G[it["n"]]; new = [r for r in it["rows"] if r not in B]
        if new:
            if len(it["rows"]) != 1: raise SystemExit("REFUSED: batch %d item %d names a new row and another" % (k // 2 - 1, it["n"]))
            host = [x for x in items if new[0] in [q["decision_id"] for q in x.get("new_rows") or []]]
            if len(host) != 1 or a["status"] != "done": raise SystemExit("REFUSED: no single division made %s, or the item was not done" % new[0])
            host[0]["should_stand"] += " Also, in row %s: %s (%s)" % (new[0], it["should_stand"], it["evidence"]); host[0].setdefault("joined", []).append("batch %d item %d" % (k // 2 - 1, it["n"])); continue
        n = len(items) + 1; items.append({**it, "n": n, "from": "batch %d item %d" % (k // 2 - 1, it["n"])}); log.append({**a, "n": n})
out = lambda p, x: open(p, "xb").write((json.dumps(x, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))  # noqa: E731
out(sys.argv[2], {"schema": "m8_fix_list.v1", "book": "Matt", "batch": "joined", "sources": src, "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}); out(sys.argv[3], {"items": log}); print(len(items), "items from", [s["items"] for s in src])
