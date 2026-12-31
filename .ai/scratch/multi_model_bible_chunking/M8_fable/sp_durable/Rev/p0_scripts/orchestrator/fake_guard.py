import json, sys
a = sys.argv; b, t = a[a.index("--book")+1], a[a.index("--target")+1]
if b == "Matt" and t.endswith("CYCLE_STATE.md"): print(json.dumps({"verdict": "PINNED"})); sys.exit(1)
if b == "Heb" and t.endswith("TOOLKIT.md"): print("not json"); sys.exit(0)
print(json.dumps({"verdict": "CLEAR"}))
