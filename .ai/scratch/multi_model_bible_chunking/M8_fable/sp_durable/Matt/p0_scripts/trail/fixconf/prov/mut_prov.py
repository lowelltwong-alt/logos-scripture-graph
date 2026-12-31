"""Adversarial copies of disputes.json for the provenance check: m1 one byte changed in 006's confirm evidence; m2 'second' and 'first' swapped in 090's confirm tags; m3 'After it read the row' frame
of 001 replaced by 'It was not given this passage to check after it read our rows.'; m4 one shown place in 031 changed to a place no reader was shown. usage: mut_prov.py DISPUTES OUTDIR"""
import json, re, sys
from pathlib import Path
D = json.load(open(sys.argv[1], encoding="utf-8")); O = Path(sys.argv[2]); O.mkdir(exist_ok=False)
def conf(d, e): return [p for p in e["positions"] if str(p.get("who", "")).startswith("the confirm reader")][0]
def mut(name, d, f):
    X = json.loads(json.dumps(D)); e = [z for z in X["entries"] if z["decision_id"].endswith(d)][0]; p = conf(d, e); before = json.dumps(p, ensure_ascii=False); f(p); assert json.dumps(p, ensure_ascii=False) != before, name
    (O / (name + ".json")).open("x", encoding="utf-8").write(json.dumps(X, ensure_ascii=False)); print(name, "made")
mut("m1", "006", lambda p: p.update(evidence=p["evidence"].replace("supported", "supportd", 1)))
mut("m2", "090", lambda p: p.update(view=p["view"].replace("[the second confirm reader", "[the XX confirm reader").replace("[the first confirm reader", "[the second confirm reader").replace("[the XX confirm reader", "[the first confirm reader")))
mut("m3", "001", lambda p: p.update(view=re.sub(r"After it read the row: .*\.$", "It was not given this passage to check after it read our rows.", p["view"])))
mut("m4", "031", lambda p: p.update(view=re.sub(r"the break at \d+:\d+/\d+:\d+", "the break at 27:1/27:2", p["view"], count=1)))
