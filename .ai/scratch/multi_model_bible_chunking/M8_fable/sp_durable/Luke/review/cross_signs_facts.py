import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); G = {}
for w, f in (("RP", "Luke_rp"), ("SBL", "Luke_sbl")):
    for l in open("Luke/%s.txt" % f, encoding="utf-8").read().split("\n"):
        m = re.match(r"Luke\.(\d+\.\d+)\t(.*)", l)
        if m: G[w, m[1].replace(".", ":")] = m[2]
sg = lambda v: re.findall(r"[⸀⸁⸂⸃⸄⸅\[\]⟦⟧]\S*", G["SBL", v])  # noqa: E731
for a, b in ((14, 23), (39, 46)): print({("22:%d" % n): sg("22:%d" % n) for n in range(a, b + 1)})
for v, x in (("22:14", "οἱ δώδεκα ἀπόστολοι"), ("22:20", "Ὡσαύτως καὶ τὸ ποτήριον"), ("22:44", "Ἐγένετο δὲ ὁ ἱδρὼς")): print(v, x in G["RP", v])
print("RP signs or brackets in the four verses:", [v for v in ("22:19", "22:20", "22:43", "22:44") if re.search(r"[⸀⸁⸂⸃⸄⸅\[\]⟦⟧]", G["RP", v])]); print("22:39 SBL", G["SBL", "22:39"]); print("22:47 RP", G["RP", "22:47"][:40])
R = [json.loads(l) for l in open("Luke/close/rows_final.v5.jsonl", encoding="utf-8") if l.strip()]
for r in R:
    if r["decision_id"] in ("M8-Luke-127", "M8-Luke-131"): continue
    def walk(o, p):
        if isinstance(o, str):
            for s in re.split(r"(?<=[.;])\s+", o):
                if re.search(r"22[:.](19|20|43|44)\b", s) and re.search(r"sign|bracket|enclos", s): print(r["decision_id"], p, "|", s)
        elif isinstance(o, dict): [walk(x, k) for k, x in o.items()]
        elif isinstance(o, list): [walk(x, p) for x in o]
    walk(r, "")
W = json.load(open("Luke/review/r1/sign_labels/words.v5.json", encoding="utf-8"))
def find(o, p=""):
    if isinstance(o, dict):
        for k, x in o.items():
            if re.fullmatch(r"(Luke\.)?22[:.](19|20|43|44)", str(k)): print("script's list", k, json.dumps(x, ensure_ascii=False)[:420])
            else: find(x, p)
    elif isinstance(o, list): [find(x, p) for x in o]
find(W); D = json.load(open("Luke/decision_trail/disputes.as_read.v1.json", encoding="utf-8"))
for e in D["entries"]:
    for s in re.split(r"(?<=[.;])\s+", json.dumps(e, ensure_ascii=False)):
        if re.search(r"22:(19|20|43|44)\b", s) and re.search(r"\bsign|bracket|enclos", s): print("record", e["decision_id"], "|", s[:330])
