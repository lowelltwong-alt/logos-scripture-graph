"""Every item the two book reviews raise against a row: a verdict other than keep, a claim marked wrong, or a note. Writes them whole to OUT.json; prints one short line each.
usage: reader_items.py REVIEW_S.json REVIEW_F.json OUT.json"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); out = []
for who, p in (("S", sys.argv[1]), ("F", sys.argv[2])):
    for r in json.loads(Path(p).read_text(encoding="utf-8"))["rows"]:
        cw, note = r.get("claims_wrong") or [], (r.get("note") or "").strip()
        if r.get("verdict") != "keep" or cw or note:
            out.append({"reader": who, "decision_id": r["decision_id"], "span": r["span"], "verdict": r.get("verdict"), "boundary": r.get("boundary"), "claims_wrong": cw, "note": note,
                        "proposed": {k: r[k] for k in r if k.startswith("proposed") or k in ("change", "new_span", "new_spans")}})
Path(sys.argv[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for x in out:
    cw = "; ".join((c.get("claim") or c.get("what") or json.dumps(c, ensure_ascii=False))[:110] if isinstance(c, dict) else str(c)[:110] for c in x["claims_wrong"])
    print("%s %s %s %s | wrong: %s | note: %s" % (x["reader"], x["decision_id"][-3:], x["verdict"], x["span"].replace("Acts.", ""), cw[:230], x["note"][:150]))
print(json.dumps({"items": len(out), "by_reader": {w: sum(1 for x in out if x["reader"] == w) for w in "SF"}}))
