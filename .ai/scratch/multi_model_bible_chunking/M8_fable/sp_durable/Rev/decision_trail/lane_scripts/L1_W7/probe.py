import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
strat = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
print("== strategy windows")
for i, line in enumerate(strat, 1):
    for m in re.finditer(r"one-verse", line):
        s = max(0, m.start() - 300); e = min(len(line), m.end() + 300)
        print(f"L{i}@{m.start()}: ...{line[s:e]}...")
    if re.match(r"\| P2[3-9] \|", line):
        print(f"L{i}: {line[:700]}")
print("== device inventory structure")
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("top keys:", list(dev.keys())[:40])
for k, v in dev.items():
    if isinstance(v, dict):
        print(k, "dict keys:", list(v.keys())[:12])
    elif isinstance(v, list):
        print(k, "list len", len(v), "first:", json.dumps(v[0], ensure_ascii=False)[:400] if v else None)
print("== pmarks keys")
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
for k, v in pm.items():
    print(k, type(v).__name__, (len(v) if hasattr(v, "__len__") else v), json.dumps(v, ensure_ascii=False)[:160])
print("== web departures keys")
wd = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print(list(wd.keys()) if isinstance(wd, dict) else type(wd))
s = json.dumps(wd, ensure_ascii=False)
for m in re.finditer(r"Rev\.1[456]\.\d+|1[456]:\d+", s):
    print("dep hit", m.group(0), s[max(0, m.start()-150):m.end()+250].replace("\n", " "))
