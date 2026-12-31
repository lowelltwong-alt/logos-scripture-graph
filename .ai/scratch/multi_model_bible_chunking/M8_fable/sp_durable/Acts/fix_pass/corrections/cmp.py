"""usage: cmp.py OLD NEW RULED.json ENTRY109.json: every changed field between two drafts must be a ruled change, entry 109, or K33-01."""
import json, sys
J = lambda p: json.load(open(p, encoding="utf-8")); a, b = J(sys.argv[1]), J(sys.argv[2]); r = J(sys.argv[3]); r = r.get("changes", r)
want = {(c["decision_id"], c["field"]) for c in r} | {("M8-Acts-048", "story")}
A, B = ({e["decision_id"]: e for e in d["entries"]} for d in (a, b)); got = set(); bad = []
print("entries only in the new draft:", sorted(set(B) - set(A)), "only in the old:", sorted(set(A) - set(B)), "| order kept:", [u for u in B if u in A] == list(A), "| top fields differing:", [k for k in b if k != "entries" and a.get(k) != b[k]])
print("109 as staged:", B["M8-Acts-109"] == J(sys.argv[4]).get("entry", J(sys.argv[4])))
for u in A:
    for k in sorted(set(A[u]) | set(B[u])):
        x, y = A[u].get(k), B[u].get(k)
        if x == y: continue
        got.add((u, k))
        if (u, k) not in want: bad.append((u, k))
        if isinstance(y, list) and (x or []) != y[:len(x or [])]: bad.append((u, k, "not only added at the end"))
print("changed fields:", len(got), "not wanted:", bad, "wanted and not changed:", sorted((u[8:], k) for u, k in want - got))
