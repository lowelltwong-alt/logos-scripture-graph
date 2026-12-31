"""Run text tests on final entries: each test = n, decision, fields (| separated top-level keys), regex, meaning. Prints PASS/FAIL and the matched words (60 chars around). usage: open_tests.py DISPUTES TESTS.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); E = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[1], encoding="utf-8"))["entries"]}
for n, d, f, rx, why in json.load(open(sys.argv[2], encoding="utf-8")):
    t = " ".join(json.dumps(E[d].get(k), ensure_ascii=False) for k in f.split("|")); m = re.search(rx, t, re.S)
    print("#%s %s %s | %s | %s" % (n, d, "PASS" if m else "FAIL", why[:60], t[max(0, m.start() - 40):m.end() + 40].replace("\n", " ") if m else ""))
