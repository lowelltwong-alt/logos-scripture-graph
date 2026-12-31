"""Facts for the one entry M8-Acts-048, made by the record's own generator (gen_disputes_acts.py, facts mode) with its count of 137 replaced by 1. usage: facts048.py GEN TRAIL.txt OUT.json"""
import sys, collections, json
from pathlib import Path
g, t, o = sys.argv[1:4]; s = Path(g).read_text(encoding="utf-8")
for a, b in (("== len(W) == 137", "== len(W) == 1"), ('if __name__ == "__main__":', 'if False:')): assert s.count(a) == 1, a; s = s.replace(a, b)
ns = {"__name__": "gen", "__file__": g}; exec(compile(s, g, "exec"), ns); ns["facts"](t, o)
D = json.load(open("Acts/disputes.json", encoding="utf-8")); print(collections.Counter(tuple(e) for e in D["entries"]).most_common(6)); print(json.dumps(json.load(open(o, encoding="utf-8"))["entries"][0], ensure_ascii=False, indent=0))
