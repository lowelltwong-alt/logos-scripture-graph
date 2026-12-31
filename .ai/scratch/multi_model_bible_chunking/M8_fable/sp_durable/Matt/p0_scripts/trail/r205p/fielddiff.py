"""Changed leaves between two records, grouped by decision-less field path (numbers folded), with how many units. usage (from SP): fielddiff.py A.json B.json"""
import collections, json, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
a, b = (CM.leaves(json.load(open(f, encoding="utf-8")))[0] for f in sys.argv[1:3]); d = [k for k in a.keys() | b.keys() if a.get(k) != b.get(k)]
c = collections.Counter(re.sub(r"/\d+", "/#", re.sub(r"^M8-Matt-\d{3}/", "", k)) for k in d); u = {k.split("/")[0] for k in d}
print(len(d), "leaves differ in", len(u), "units;", "new-entry units:", sorted(x for x in u if x.startswith("M8-") and not any(k.startswith(x + "/") for k in a))[:6]); print(dict(c.most_common(14)))
