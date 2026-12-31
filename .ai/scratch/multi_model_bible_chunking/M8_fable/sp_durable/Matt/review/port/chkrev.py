import json, sys, importlib.util
j = json.load(open(sys.argv[1], encoding="utf-8")); sys.stdout.reconfigure(encoding="utf-8")
print(list(j)); print(j["counts"]); print({k: (v if not isinstance(v, (list, dict)) else (len(v))) for k, v in j["own_seams"].items()}); print("coverage", j["coverage"]); print("open ends", j["open_end_rulings"]); print("end_review", j["end_review"])
for r in j["rows"]:
    if r["verdict"] != "keep" or r["closeness"] != "clear": print(r["decision_id"], r["verdict"], r.get("kind"), r["closeness"], r.get("proposed"), "| first:", r["my_reading_first"])
print("join_readings", json.dumps(j.get("join_readings"), ensure_ascii=False)[:700])
