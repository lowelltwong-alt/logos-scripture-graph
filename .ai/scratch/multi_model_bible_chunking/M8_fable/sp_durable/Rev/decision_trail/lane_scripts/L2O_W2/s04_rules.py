import json
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work"
o = []
for f, k in ((r"phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(SPR + "\\" + f, encoding="utf-8"))
    o.append("#### " + f + " :: " + k)
    v = d[k]
    if isinstance(v, list):
        for x in v: o.append("- " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
    else: o.append(json.dumps(v, ensure_ascii=False, indent=1))
p = json.load(open(SPR + r"\strategy_plan_Rev.json", encoding="utf-8"))
o.append("#### plan keys " + str(list(p)))
def walk(x, path=""):
    if isinstance(x, dict):
        s = json.dumps(x, ensure_ascii=False)
        if len(s) < 2500 and any(t in s for t in ('"P04"','"P05"','"P06"','"P07"','"P08"','"P09"','"P10"','"W2"')):
            o.append(path + " " + s); return
        for k, v in x.items(): walk(v, path + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, path + "[%d]" % i)
walk(p)
open(OUT + r"\rules.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print(len("\n".join(o)))
