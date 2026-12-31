import json
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
out = []
for p, key in (("T1B/t1_ruling_t1b.json", "writer_brief_rules"), ("T3B/t3_ruling_t3b.json", "writer_brief_bindings"), ("FXB/fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(SP + "/Rev/phase0_landed/" + p, encoding="utf-8"))[key]
    out.append("#### " + p + " " + key + "\n" + json.dumps(d, ensure_ascii=False, indent=1))
open(W + "/rules.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print(len("\n".join(out)))
# extract shape
n = 0
types = {}
first = None
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    for l in f:
        o = json.loads(l)
        n += 1
        sig = tuple(sorted(o.keys()))
        if sig not in types:
            types[sig] = [0, {a: (json.dumps(b, ensure_ascii=False)[:260]) for a, b in o.items()}]
        types[sig][0] += 1
print("lines", n)
for s, (c, ex) in types.items():
    print("---", c)
    for a, b in ex.items():
        print("   ", a, "=", b)
