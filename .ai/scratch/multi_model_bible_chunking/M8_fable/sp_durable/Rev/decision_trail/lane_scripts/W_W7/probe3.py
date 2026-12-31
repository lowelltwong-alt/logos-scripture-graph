from w7_lib import *
print(list(PLAN.keys())[:20])
for key in PLAN:
    v = PLAN[key]
    if isinstance(v, list) and v and isinstance(v[0], dict) and any("P24" in json.dumps(x) for x in v):
        print(key, [x for x in v if any(p in json.dumps(x) for p in ("P24","P25","P26","P27","P28"))][:6])
print(sorted(CSC["family_role"].items()))
