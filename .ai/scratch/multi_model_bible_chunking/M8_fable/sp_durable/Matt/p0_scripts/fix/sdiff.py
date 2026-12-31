"""Changed sentences between two rows files. usage: sdiff.py BEFORE AFTER"""
import json, re, sys
r = lambda p: {x["decision_id"]: x for x in map(json.loads, filter(str.strip, open(p, encoding="utf-8")))}; A, B = r(sys.argv[1]), r(sys.argv[2])
sp = lambda v: [s for x in (v if isinstance(v, list) else [v]) for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(\"“])", x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))]
for k in B:
    for f in B[k]:
        if f == "chunk_index_in_book" or A.get(k, {}).get(f) == B[k][f]: continue
        a, b = sp(A[k].get(f)), sp(B[k][f]); print("%s %s %s" % (k[-3:], B[k]["span"].replace("Matt.", ""), f)); [print("  -", x) for x in a if x not in b]; [print("  +", x) for x in b if x not in a]
