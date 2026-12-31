import json, collections
d = json.load(open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
print(list(d))
def walk(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): walk(v, p + "/" + str(k))
    elif isinstance(x, list) and x:
        print(p, len(x), json.dumps(x[0], ensure_ascii=False)[:260])
        if isinstance(x[0], dict):
            for f in ("rule","arm","kind","term","word","class"):
                if f in x[0]: print("   by", f, collections.Counter(str(y.get(f)) for y in x).most_common(15))
walk(d)
