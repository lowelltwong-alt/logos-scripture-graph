import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8\work"
o = json.load(open(W + r"\analyze_out.json", encoding="utf-8"))
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
for key in sys.argv[1].split(","):
    print("==", key)
    v = o[key]
    if isinstance(v, list):
        for x in v: print(json.dumps(x, ensure_ascii=False)[:600])
    elif isinstance(v, dict):
        for kk, x in v.items(): print(kk, json.dumps(x, ensure_ascii=False)[:700])
    else:
        print(json.dumps(v, ensure_ascii=False)[:lim])
