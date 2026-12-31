"""Compare every end-review item with the breaks in the rows in force (R275 point 3 and 8). Reads only.
Usage: moved_items.py REVIEWED_ROWS FINAL_ROWS OUT.json"""
import json, sys, glob, re, hashlib, collections
sys.stdout.reconfigure(encoding="utf-8")
rd = lambda f: [json.loads(x) for x in open(f, encoding="utf-8") if x.strip()]
def spans(rows):
    o = {}
    for r in rows:
        o[r["decision_id"]] = r["span"]
    return o
def refs(s):
    v = re.findall(r"(\d+)[.:](\d+)", s)
    return (tuple(map(int, v[0])), tuple(map(int, v[-1])))
R0, R1 = [{k: refs(v) for k, v in spans(rd(f)).items()} for f in sys.argv[1:3]]
def breaks(R):
    L = sorted(R.values())
    return {(a[1], b[0]) for a, b in zip(L, L[1:])}
B0, B1 = breaks(R0), breaks(R1)
gone, new = B0 - B1, B1 - B0
moved_ids = {k for k in set(R0) | set(R1) if R0.get(k) != R1.get(k)}
f2 = lambda v: "%d:%d" % v
seam = lambda b: f2(b[0]) + "/" + f2(b[1])
print("breaks reviewed", len(B0), "in force", len(B1), "gone", sorted(map(seam, gone)), "new", sorted(map(seam, new)))
print("passages whose span moved, went or came:", len(moved_ids))
out = []; n = 0
for f in sorted(glob.glob("fable_end_review/*.jsonl")):
    if ".pre_" in f: continue
    for i, r in enumerate(rd(f), 1):
        n += 1
        t = " ".join(str(r.get(k, "")) for k in ("order", "question", "note", "verse"))
        why = []
        for tag, S in (("gone", gone), ("new", new)):
            for a, b in S:
                ea, eb = f2(a), f2(b)
                # a break named as a pair, as a stretch ending or starting there, or as a start or end
                pats = [re.escape(ea) + r"\s*(?:/|\||and|to|or)\s*(?:%s|%d)(?!\d)" % (re.escape(eb), b[1]),
                        r"(?<![\d:])" + re.escape(eb) + r"(?!\d)", r"(?<![\d:])" + re.escape(ea) + r"(?!\d)",
                        r"(?<!\d)%d:\d+-%d(?![\d:])" % (a[0], a[1])]
                k = [j for j, p in enumerate(pats) if re.search(p, t)]
                if k: why.append([tag, seam((a, b)), k])
        ids = [d for d in r.get("decision_ids", []) if d in moved_ids]
        nums = [x for x in re.findall(r"M8-Matt-\d{3}", t) if x in moved_ids]
        if why or ids or nums:
            out.append({"file": f[17:], "line": i, "id": r.get("id"), "status": r.get("status"), "named_breaks": why, "moved_passages": sorted(set(ids + nums)), "decision_ids": r.get("decision_ids"), "order": r.get("order"), "question": r.get("question"), "later_answer": r.get("later_answer")})
json.dump({"items_read": n, "gone": sorted(map(seam, gone)), "new": sorted(map(seam, new)), "candidates": out}, open(sys.argv[3], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("items read", n, "candidates", len(out), "that name a moved break or its verses", sum(1 for o in out if o["named_breaks"]))
print(collections.Counter(re.sub(r"[-\d]+$", "", str(o["id"])) for o in out))
