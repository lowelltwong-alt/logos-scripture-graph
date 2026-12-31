"""apply the follow-up's 85 changes, in its order, to t_patched.jsonl; compare with t_patched2.jsonl; list fields touched and Greek words changed."""
import collections, json, re
from pathlib import Path
S = Path(__file__).resolve().parents[1]; rd = lambda p: {r["decision_id"]: r for r in map(json.loads, (S / p).read_text(encoding="utf-8").splitlines())}; A = rd("lane_WBC/work/t_patched.jsonl"); Z = rd("lane_WBC/work/t_patched2.jsonl"); O = rd("lane_WBC/work/t_patched.jsonl"); d = json.loads((S / "lane_WBC/ruling_WBC_followup.json").read_text(encoding="utf-8")); bad = []
for c in d["changes"]:
    r = A[c["row_id"]]; m = re.match(r"(\w+)(?:\[(\d+)\])?$", c["field"]); v = r[m[1]]
    if m[2] is not None: i = int(m[2]); n = v[i].count(c["old"]); v[i] = v[i].replace(c["old"], c["new"]) if n == 1 else v[i]
    elif isinstance(v, str): n = v.count(c["old"]); r[m[1]] = v.replace(c["old"], c["new"]) if n == 1 else v
    else: h = [i for i, e in enumerate(v) if c["old"] in e]; n = len(h); v[h[0]] = v[h[0]].replace(c["old"], c["new"]) if n == 1 else v[h[0]]
    if n != 1: bad.append((c["n"], c["row_id"], n))
print(len(d["changes"]), "changes; not once:", bad, "| same book:", A == Z, "| fields", dict(collections.Counter(f for k in O for f in O[k] if O[k][f] != Z[k][f])), "| by question", dict(collections.Counter(c["question"] for c in d["changes"])))
G = lambda r: collections.Counter(re.findall("[\u0370-\u03ff\u1f00-\u1fff]+", json.dumps(r, ensure_ascii=False))); print("Greek words changed in", [k for k in O if G(O[k]) != G(Z[k])])
print(json.dumps(d["q1"], ensure_ascii=False)[:1100]); print(str(d["q2"]["why"])[:700]); print("CANNOT", d["q2"]["cannot_tell"]); [print("DOUBT", x["what"][:420]) for x in d["unresolved_uncertainty"]]; print(d["for_the_next_strategy"])
