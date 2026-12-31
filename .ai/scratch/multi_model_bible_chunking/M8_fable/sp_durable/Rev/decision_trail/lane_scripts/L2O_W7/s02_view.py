import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
def load(p):
    d = {}
    for l in open(p, encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
rp = load(SP + r"\Rev\Rev_rp.txt"); sb = load(SP + r"\Rev\Rev_sbl.txt"); we = load(SP + r"\Rev\Rev_web_clean.txt")
rows = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
skip = {"book", "model_id", "non_authorizing", "parent_collection", "writer_part", "writer_attempt_id"}
out = []
for r in rows:
    out.append("=" * 30 + " " + r["decision_id"])
    for k, v in r.items():
        if k in skip: continue
        out.append(f"[{k}] {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}")
open(W + r"\rows_view.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
wout = []
for c, a, b in ((13, 17, 18), (14, 1, 20), (15, 1, 8), (16, 1, 21), (17, 1, 1)):
    for v in range(a, b + 1):
        k = f"Rev.{c}.{v}"
        wout += [f"{k} RP  {rp.get(k)}", f"{k} SBL {sb.get(k)}", f"{k} WEB {we.get(k)}", ""]
open(W + r"\wit_view.txt", "w", encoding="utf-8", newline="\n").write("\n".join(wout) + "\n")
print(len(rp), len(sb), len(we), len(out), len(wout))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print({k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
d = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print(json.dumps(d, ensure_ascii=False)[:5400])
