import json, sys
sys.stdout.reconfigure(encoding="utf-8"); o = json.load(open(sys.argv[1], encoding="utf-8"))
print("verdicts_differ", json.dumps(o["verdicts_differ"], ensure_ascii=False))
print("closeness", o["closeness_table"]); v = o["very_close"]; print("very close: sonnet", v["sonnet"], "fable", v["fable"], "both", len(v["both"]), v["both"]); print("sonnet only", v["sonnet_only"]); print("fable only", v["fable_only"])
print("very close for one, clear for other", o["very_close_for_one_clear_for_the_other"])
d = o["own_divisions"]
for k, x in d.items(): print(k, json.dumps(x, ensure_ascii=False))
