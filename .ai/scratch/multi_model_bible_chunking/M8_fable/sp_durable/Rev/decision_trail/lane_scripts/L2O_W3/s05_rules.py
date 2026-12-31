import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
st = open(R + "book_strategy_Rev.md", encoding="utf-8").read().split("\n")
print("### STRATEGY 34-96")
for i in range(34, 97):
    print("[%d] %s" % (i, st[i - 1][:1700]))
print("### STRATEGY 98-130 (section 3)")
for i in range(98, 131):
    print("[%d] %s" % (i, st[i - 1][:600]))
print("### 152-158, 225-232")
for i in list(range(150, 158)) + list(range(225, 234)):
    print("[%d] %s" % (i, st[i - 1][:1200]))
for f, k in ((r"phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(R + f, encoding="utf-8"))[k]
    print("###", f, k)
    if isinstance(v, list):
        for i, x in enumerate(v):
            print(" -", i, json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x)
    else:
        print(json.dumps(v, ensure_ascii=False, indent=1))
