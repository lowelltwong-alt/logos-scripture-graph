import json, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
fn = sys.argv[1]; ids = sys.argv[2].split(","); skip = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else set()
for l in open(OUT + "\\" + fn, encoding="utf-8"):
    r = json.loads(l)
    if r["decision_id"] not in ids: continue
    print("=====", r["decision_id"])
    for k, v in r.items():
        if k in skip: continue
        if isinstance(v, list):
            print(f"[{k}]")
            for i, x in enumerate(v): print("  ", i, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))
        else:
            print(f"[{k}] {v!r}" if not isinstance(v, str) else f"[{k}] {v}")
