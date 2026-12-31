import json, sys, hashlib, collections
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as K
V = ["Acts/fix_pass/applied/two_row/disputes.pre_6516988e8fa0.json", "Acts/disputes.json.pre_40bb93870d48", "Acts/disputes.json.pre_a460a5db50cc", "Acts/disputes.json"]
D = [json.loads(Path(p).read_text(encoding="utf-8")) for p in V]; print([hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12] for p in V], [len(d["entries"]) for d in D])
for i in range(3):
    (o, _), (n, _) = K.leaves(D[i]), K.leaves(D[i + 1]); c = collections.defaultdict(set)
    for k in o.keys() | n.keys():
        if o.get(k, "\0") != n.get(k, "\0"): s = k.split("/"); c[s[1] if len(s) > 1 else "TOP " + s[0]].add(s[0][-3:])
    print("step", i + 1); [print("  ", f, len(u), " ".join(sorted(u))[:330]) for f, u in sorted(c.items())]
print(sorted(p.name for p in Path("Acts/decision_trail").iterdir())); print(sorted(p.name for p in Path("Acts/decision_trail/readers/K17").iterdir()))
