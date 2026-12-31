"""Check a confirm share's verdicts.jsonl against its items_CRk.json and list every verdict compactly (Acts confirm, 2026-12-22).
Refuses (rc 1) unless: one line per item, in item order, with the item's id, row and field; verdict ACCEPT or FLAG for a CHANGE item, TRUE or UNTRUE for a
DESCRIPTION item; a non-empty reason; a non-empty sentence for FLAG and UNTRUE; LF bytes. Prints counts, the sha256, then one line per verdict (reason cut to W;
FLAG and UNTRUE whole). usage: check_verdicts.py VERDICTS.jsonl ITEMS.json [W]"""
import collections, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); b = Path(sys.argv[1]).read_bytes(); its = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
W = int(sys.argv[3]) if len(sys.argv) > 3 else 110; bad = []
if b"\r" in b: bad.append("CR bytes")
vs = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
if len(vs) != len(its): bad.append("%d verdicts for %d items" % (len(vs), len(its)))
for v, it in zip(vs, its):
    ok = {"CHANGE": ("ACCEPT", "FLAG"), "DESCRIPTION": ("TRUE", "UNTRUE")}[it["kind"]]
    if (v.get("item"), v.get("row"), v.get("field")) != (it["item"], it["row"], it["field"]): bad.append("%s: id, row or field differs: %s" % (it["item"], json.dumps({k: v.get(k) for k in ("item", "row", "field")}, ensure_ascii=False)))
    if v.get("verdict") not in ok: bad.append("%s: verdict %r" % (it["item"], v.get("verdict")))
    if not str(v.get("reason", "")).strip(): bad.append("%s: no reason" % it["item"])
    if v.get("verdict") in ("FLAG", "UNTRUE") and not str(v.get("sentence", "")).strip(): bad.append("%s: no sentence" % it["item"])
print(json.dumps({"verdicts": len(vs), "items": len(its), "counts": dict(collections.Counter(v.get("verdict") for v in vs)), "sha256": hashlib.sha256(b).hexdigest(), "problems": bad}, ensure_ascii=False))
for v in vs:
    full = v.get("verdict") in ("FLAG", "UNTRUE")
    print("%s %s %s %s | %s%s" % (v.get("item"), v.get("verdict"), v.get("row", "")[-3:], v.get("field"), v.get("reason", "") if full else v.get("reason", "")[:W], (" || SENTENCE: " + v.get("sentence", "")) if full else ""))
sys.exit(1 if bad else 0)
