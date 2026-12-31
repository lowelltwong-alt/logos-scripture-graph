import json, re
B = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
p = json.load(open(B+"strategy_plan_Rom.json", encoding="utf-8"))
print("keys:", list(p.keys()))
for x in p["parents"]:
    if x["id"] in ("P04","P05","P06","P07","P08","P09"): print(json.dumps(x, ensure_ascii=False)[:500])
print([x for x in p["parts"] if x["id"]=="W2"])
rx = re.compile(r"\b(2:(1[6-9]|2\d)|3:\d+|4:1)\b|P0[5-8]")
for kk in p:
    if kk in ("parents","parts"): continue
    s = json.dumps(p[kk], ensure_ascii=False)
    if isinstance(p[kk], list):
        for it in p[kk]:
            t = json.dumps(it, ensure_ascii=False)
            if rx.search(t) and kk not in ("cal_no_onset",): print("--", kk, ":", t[:700])
print("cal:", p["cal_no_onset"].get("verses_web"))
