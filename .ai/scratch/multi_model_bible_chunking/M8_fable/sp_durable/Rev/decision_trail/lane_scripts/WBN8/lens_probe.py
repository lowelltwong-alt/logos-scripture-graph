# Compact look at the landed lens files: what a rows_checked entry holds (to explain the packets' text counts)
# and the verdicts of the layer_recheck entries the packets point at. Small output only.
import json, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def leaves(o, p=""):
    if isinstance(o, str):
        yield p, o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(v, p + "." + k if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, "%s[%d]" % (p, i))
for n in ("lens_L1F_W8.json", "lens_L2_W8.json", "lens_L2O_W8.json"):
    d = json.load(io.open(SP + "\\Rev\\review\\landed\\" + n, encoding="utf-8"))
    rc = d["rows_checked"]
    print(n, "rows_checked:", len(rc), "| findings:", len(d["findings"]), "| entry keys:", list(rc[0])[:14])
    e = rc[0]
    lv = list(leaves(e))
    print("  row0 string leaves:", len(lv), "| paths:", [p for p, _ in lv][:24])
    for e in rc:
        rid = e.get("row_id") or e.get("decision_id") or e.get("id")
        lr = e.get("layer_recheck") or []
        for j, x in enumerate(lr):
            if isinstance(x, dict):
                print("   %s layer_recheck[%d] keys=%s verdict=%s tokens=%s | claim=%s" % (rid, j, list(x)[:8], x.get("verdict") or x.get("result") or x.get("status"), json.dumps(x.get("tokens"), ensure_ascii=True)[:110], json.dumps((x.get("claim") or {}).get("field") if isinstance(x.get("claim"), dict) else None)))
    if "end_review" in d:
        print("  end_review:", json.dumps(d["end_review"], ensure_ascii=False)[:600])
