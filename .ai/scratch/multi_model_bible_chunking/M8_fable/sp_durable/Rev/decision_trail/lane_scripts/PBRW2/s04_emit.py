"""Append one step's records to items.jsonl, resolving Greek placeholders by slicing.
usage: s04_emit.py <input.json> <next-cursor>
placeholder: {{rp:Rev.2.12:0-7}} = words 0..7 (whitespace split) of that verse line, trailing , . ; and ano teleia stripped.
"""
import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2\work"
def lines(f):
    d = {}
    for ln in open(SP + "\\Rev\\" + f, encoding="utf-8", newline="").read().split("\n"):
        if "\t" in ln:
            k, v = ln.split("\t", 1)
            d[k] = v
    return d
W = {"rp": lines("Rev_rp.txt"), "sbl": lines("Rev_sbl.txt")}
PH = re.compile(r"\{\{(rp|sbl):(Rev\.\d+\.\d+):(\d+)-(\d+)\}\}")
seen = {}
def sub(m):
    w, ref, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
    line = W[w][ref]
    spans = [(x.start(), x.end()) for x in re.finditer(r"\S+", line)]
    s = line[spans[a][0]:spans[b][1]].rstrip(",.;\u00b7\u0387")
    assert s and s in line
    seen[m.group(0)] = s
    return s
def res(o):
    if isinstance(o, dict):
        return {k: res(v) for k, v in o.items()}
    if isinstance(o, list):
        return [res(v) for v in o]
    if isinstance(o, str):
        return PH.sub(sub, o)
    return o
recs = res(json.load(open(sys.argv[1], encoding="utf-8")))
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
for r in recs:
    assert "kind" in r
with open(OUT + r"\items.jsonl", "ab") as f:
    for r in recs:
        f.write((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8"))
n = sum(1 for x in open(OUT + r"\items.jsonl", "rb").read().split(b"\n") if x.strip())
open(OUT + r"\cursor.json", "wb").write((json.dumps({"next": sys.argv[2], "saved": n}) + "\n").encode("utf-8"))
for k, v in seen.items():
    print(k, "=>", v)
print("appended", len(recs), "total", n, "next", sys.argv[2])
