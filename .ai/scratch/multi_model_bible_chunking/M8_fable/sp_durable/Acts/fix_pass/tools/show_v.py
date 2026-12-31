import json, sys
sys.stdout.reconfigure(encoding="utf-8")
for a in sys.argv[2:]:
    d = json.load(open(sys.argv[1] + "/A%s.json" % a, encoding="utf-8")); print("== part", a, len(d["read"]), "passages")
    for f in d["findings"]:
        print("%s %s %s %s\n  T: %s\n  R: %s\n  W: %s" % (f["id"], f["decision_id"], f["where"], f["kind"], f["text"][:350], f["record"][:350], f["why"][:300]))
        for x in f["fixes"]: print("  - %s\n  + %s" % (x["old"][:350], x["new"][:350]))
