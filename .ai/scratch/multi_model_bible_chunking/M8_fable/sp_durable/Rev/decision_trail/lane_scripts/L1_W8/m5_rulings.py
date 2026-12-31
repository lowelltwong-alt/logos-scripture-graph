import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\phase0_landed"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"
out = []
for path, key in ((SP + r"\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                  (SP + r"\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                  (SP + r"\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(path, encoding="utf-8-sig"))
    v = d.get(key)
    out.append("##### " + path.split("\\")[-1] + " :: " + key)
    if isinstance(v, list):
        for i, x in enumerate(v):
            out.append("[%d] " % i + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
    elif isinstance(v, dict):
        for k, x in v.items():
            out.append("[%s] " % k + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
    else:
        out.append(json.dumps(v, ensure_ascii=False))
with open(W + r"\rulings_view.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("wrote", len(out), "lines,", sum(len(x) for x in out), "chars")
