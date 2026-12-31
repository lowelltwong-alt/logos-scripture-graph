import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10\work"
res = json.load(open(W + r"\layer_hits.json", encoding="utf-8"))
out = []
for k, hits in res.items():
    for b in hits:
        t = b.get("twin_row") or {}
        out.append("%s | %s %s [%s] %s %s | %s %s %s %s" % (
            k, b["id"], b["parse"][0], b["dec"][0], b["lemma"][0], ",".join(b["lex"] or []),
            t.get("id"), t.get("tok"), (t.get("parse") or [None])[0], (t.get("lemma") or [None])[0]))
open(W + r"\layer_compact.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out))
