import json, collections
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W2_word_study.v1.jsonl"
words, lem = {}, {}
for i, l in enumerate(open(p, encoding="utf-8")):
    d = json.loads(l)
    if i == 0: continue
    if "id" in d: words[d["id"]] = d
    else: lem[d["key"]] = d
e = lem["G3528"]["lexicon"]["tbesg"]
print(type(e).__name__, json.dumps(e, ensure_ascii=False)[:900])
a = collections.Counter(k for w in words.values() if w["witness"] == "rp" for k in ((w["parse_decoded"].get("value") or {}) if isinstance(w["parse_decoded"].get("value"), dict) else {}))
b = collections.Counter(k for w in words.values() if w["witness"] == "sbl" for k in ((w["parse_decoded"].get("value") or {}) if isinstance(w["parse_decoded"].get("value"), dict) else {}))
print(a); print(b)
nt = [0, 0]; D = collections.Counter()
for w in words.values():
    t = (w.get("twin") or {}).get("value")
    if w["witness"] == "rp":
        if t in words:
            nt[0] += 1
            x, y = w["parse_decoded"].get("value") or {}, words[t]["parse_decoded"].get("value") or {}
            for f in ("person", "mood", "case", "number", "gender"):
                u, v = str(x.get(f, "")).lower(), str(y.get(f, "")).lower()
                if u != v: D[(f, u, v)] += 1
        else: nt[1] += 1
print("twins", nt, D.most_common(20))
