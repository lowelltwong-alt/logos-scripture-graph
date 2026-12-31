"""Step c (T7): for each word located by t7_locate.py, every sentence of the row's matched fields that holds the word (its letters), its
Strong's number or its word id; for a word in a row's first or last verse, also the row's boundary_rationale in full. Writes OUT.txt.
usage: t7_sentences.py LOCATE.json PARSE_V1.json ROWS.jsonl OUT.txt"""
import json, re, sys, unicodedata
lp, pp, rp, op = sys.argv[1:5]
Lc = json.load(open(lp, encoding="utf-8")); P = json.load(open(pp, encoding="utf-8"))["entries"]
R = {json.loads(l)["decision_id"]: json.loads(l) for l in open(rp, encoding="utf-8") if l.strip()}
sk = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if c.isalpha()).lower()  # noqa: E731


def get(o, path):
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        o = o[int(part[1:-1])] if part.startswith("[") else o[part]
    return o


out = []
for y, x in zip(Lc, P):
    assert y["verse"] == x["verse"]
    r = R[y["decision_id"]]; keys = {sk(w) for w in (x["rp_word"], x["sbl_word"])} | set(x.get("strongs", []))
    out.append(f"=== {y['verse']} {y['decision_id']} {y['span']} {y['position']} | rp {x['rp_word']} {x['rp_parse']} | sbl {x['sbl_word']} {x['sbl_parse']} | differs {json.dumps(x['differs_in'], ensure_ascii=False)}")
    for h in y["row_hits"]:
        t = get(r, h["field"])
        for s in re.split(r"(?<=[.;])\s+", t):
            toks = {sk(z) for z in re.findall(r"[^\s«»“”\"'()\[\],.;:·]+", s)}
            if any(k in toks or k in s for k in keys): out.append(f"  [{h['field']}] {s}")
    if y["position"] != "inside": out.append(f"  [boundary_rationale] {r.get('boundary_rationale')}")
open(op, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), sum(len(z) for z in out))
