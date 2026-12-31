import json, re, sys, collections
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W2_word_study.v1.jsonl"
words, lem = {}, {}
for i, l in enumerate(open(p, encoding="utf-8")):
    d = json.loads(l)
    if i == 0: continue
    if "id" in d: words[d["id"]] = d
    else: lem[d["key"]] = d
def val(x):
    return x.get("value") if isinstance(x, dict) else x
for k in ["G0235","G0891","G3340","G3528","G1125","G3062","G4632","G4937","G5100","G1437","G2400","G0281","G5035","G2064","G1492","G3004","G1161","G0191","G2983","G4771"]:
    d = lem.get(k)
    if not d: print(k, "ABSENT"); continue
    out = []
    for f, v in d.items():
        if f in ("nt_occurrences", "book_occurrences", "key", "kind"): continue
        s = json.dumps(v, ensure_ascii=False)
        m = re.search(r'"gloss"[^}]{0,160}', s)
        if f in ("tbesg", "lexicon", "entries") or m:
            out.append((f, v.get("tier") if isinstance(v, dict) else "", (m.group(0)[:150] if m else s[:160])))
    print(k, val(d.get("headwords")), "| fields:", [f for f in d if f not in ("key","kind")], "|", out[:3])
t = collections.Counter()
for wid, w in words.items():
    if w["witness"] != "rp": continue
    tw = (w.get("twin") or {}).get("value")
    if tw in words:
        a = ((w.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech"); b = ((words[tw].get("parse_decoded") or {}).get("value") or {}).get("part_of_speech")
        if str(a).lower() != str(b).lower(): t[(str(a), str(b))] += 1
print(t.most_common(40))
for x in ("rp:Rev.3.4:11", "sbl:Rev.3.4:11"):
    print(json.dumps(words[x], ensure_ascii=False)[:1300])
print([ (k, lem[k]["kind"]) for k in lem if "UNNUMBERED" in json.dumps(lem[k])][:20])
