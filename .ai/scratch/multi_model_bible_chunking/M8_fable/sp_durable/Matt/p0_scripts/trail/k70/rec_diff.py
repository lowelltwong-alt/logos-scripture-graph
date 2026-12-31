"""Which values differ between two disputes records (check_minimum_trail.leaves). usage (from SP): rec_diff.py A.json B.json"""
import json, sys
sys.dont_write_bytecode = True; sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
(a, _), (b, _) = (C.leaves(json.load(open(p, encoding="utf-8"))) for p in sys.argv[1:3])
d = sorted(k for k in a.keys() | b.keys() if a.get(k, "<absent>") != b.get(k, "<absent>")); print(len(d), "differ:", d[:12])
