import json, collections, re
WK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work"
R = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
J = json.load(open(WK + r"\W1_rows_copy.jsonl.validator_report.json", encoding="utf-8"))
def shape(o, d=0, p=""):
    if d > 2: return
    if isinstance(o, dict):
        for k, v in o.items():
            print("  " * d + k, type(v).__name__, len(v) if hasattr(v, "__len__") else v);
            if k in ("checks", "results", "universals", "register", "per_check", "members"): shape(v, d + 1)
shape(J)
def find(o, name):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: yield v
            yield from find(v, name)
    elif isinstance(o, list):
        for v in o: yield from find(v, name)
for n in ("universals", "register"):
    for v in find(J, n):
        t = json.dumps(v, ensure_ascii=False)
        print("==", n, len(t), t[:1500])
        c = collections.Counter(re.findall(r'"(?:match|word|token|hit|term)": "([^"]+)"', t)); print(c.most_common(25))
        break
L = [json.loads(l) for l in open(R + r"\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8").read().split("\n") if l]
W = {w["id"]: w for w in L[1:] if "id" in w}
c = collections.defaultdict(list)
for w in W.values():
    if w["witness"] == "rp" and (w.get("twin") or {}).get("value") in W:
        s = W[w["twin"]["value"]]
        a = ((w.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech"); b = ((s.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech")
        if str(a).lower() != str(b).lower(): c[(a, b)].append(w["id"][3:])
for k, v in c.items(): print("POS", k, len(v), v[:6])
