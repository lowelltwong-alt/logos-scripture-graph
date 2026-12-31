import json, sys
for p in sys.argv[1:]:
    C = json.load(open(p, encoding="utf-8")); print("##", p[-26:], C.get("verdict"), {k: type(v).__name__ for k, v in C.items()} if "-k" in sys.argv else "")
    for r in C["rows"]:
        if r["verdict"] != "pass": print("FAIL", r["decision_id"][-3:], r.get("kind"), "|", r.get("note"))
    for i in C.get("items", []):
        if not i.get("settled"): print("NOT SETTLED", i["n"], "|", i.get("note"))
    for i in C.get("open_end_rulings", []): print("OPEN END", i)
