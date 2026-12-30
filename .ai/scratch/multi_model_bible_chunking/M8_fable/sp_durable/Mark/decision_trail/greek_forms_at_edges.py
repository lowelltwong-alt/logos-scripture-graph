import json, collections, difflib, re, sys, unicodedata
H = json.load(open("Heb/decision_trail/greek_disagreements.v1.json", encoding="utf-8"))["pairs"]; print([(p["verse"], p["differs_in"], {k: (v.get("word") if isinstance(v, dict) else str(v)[:60]) for k, v in p.items() if k not in ("verse", "differs_in")}) for p in H if not p.get("same_form")])
V = collections.defaultdict(lambda: {"rp": [], "sbl": []})
for l in open("Mark/lexical/mark_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); V[r["ref"]]["rp" if r["witness"] == "rp" else "sbl"].append(r)
val = lambda x: x.get("value") if isinstance(x, dict) else x
def st(r):
    s = val(r.get("strongs")) or []; s = s if isinstance(s, list) else [s]; return tuple(s) or (r["token"],)
def lem(r): return unicodedata.normalize("NFC", str(val(r.get("lemma")) or "")).lower()
nrm = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFD", s)).translate({c: None for c in range(0x300, 0x370)}).lower()
R = [json.loads(x) for x in open("Mark/review/r1/fix_out_v2/rows_fixed.jsonl", encoding="utf-8")]; c = lambda q: tuple(map(int, q.split(".")[1:])); F = {c(r["span"].split("-")[0]): r for r in R}; L = {c(r["span"].split("-")[-1]): r for r in R}
feat = ("person", "number", "case", "gender", "tense", "voice", "mood"); out = []
for ref, w in V.items():
    a, b = w["rp"], w["sbl"]; m = difflib.SequenceMatcher(None, [lem(x) for x in a], [lem(x) for x in b], autojunk=False)
    for i, j, n in m.get_matching_blocks():
        for k in range(n):
            x, y = a[i + k], b[j + k]
            if nrm(x["token"]) == nrm(y["token"]): continue
            p, q = val(x.get("parse_decoded")) or {}, val(y.get("parse_decoded")) or {}; g = lambda o, f: str(next((o[t] for t in o if t.lower() == f), "")).lower()  # noqa: E731
            df = [f for f in feat if g(p, f) != g(q, f)]
            if df: out.append((ref, x["token"], y["token"], df, "FIRST" if c(ref) in F else "LAST" if c(ref) in L else ""))
print(len(out), collections.Counter(o[4] for o in out)); print(collections.Counter(tuple(o[3]) for o in out).most_common(12)); [print(*o) for o in out if o[4]]
print("=====")
same = 0
for ref, w in V.items():
    a, b = w["rp"], w["sbl"]; m = difflib.SequenceMatcher(None, [nrm(x["token"]) for x in a], [nrm(x["token"]) for x in b], autojunk=False)
    for i, j, n in m.get_matching_blocks():
        for k in range(n):
            p, q = val(a[i + k].get("parse_decoded")) or {}, val(b[j + k].get("parse_decoded")) or {}; g = lambda o, f: str(next((o[t] for t in o if t.lower() == f), "")).lower()  # noqa: E731
            same += any(g(p, f) and g(q, f) and g(p, f) != g(q, f) for f in feat)
print("same letters, parsed differently:", same)
idx = {r["decision_id"]: i for i, r in enumerate(R)}; sent = lambda s: re.split(r"(?<=[.;?!])\s+(?=[A-Z])", s); n = 0
for ref, x, y, df, e in out:
    if not e or len(nrm(x)) < 4 and len(nrm(y)) < 4: continue
    i = idx[(F if e == "FIRST" else L)[c(ref)]["decision_id"]]; near = [R[i]] + ([R[i - 1]] if e == "FIRST" and i else []) + ([R[i + 1]] if e == "LAST" and i + 1 < len(R) else [])
    for r in near:
        t = " ".join(r[f] for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes")); rp = re.search(r"(?<!\w)" + re.escape(nrm(x)) + r"(?!\w)", nrm2 := re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", t)).lower()); sb = re.search(r"(?<!\w)" + re.escape(nrm(y)) + r"(?!\w)", nrm2)
        if rp and not sb: n += 1; print(ref, x, "/", y, ",".join(df), r["decision_id"], "|", [re.sub(r"\s*\([A-Z]{5,}[^)]*\)", "", s)[:230] for s in sent(t) if nrm(x) in re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", s)).lower()][:1])
print(n)
