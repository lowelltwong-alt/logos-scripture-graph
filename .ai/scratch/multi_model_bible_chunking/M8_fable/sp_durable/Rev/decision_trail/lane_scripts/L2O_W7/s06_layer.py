import json, collections, unicodedata, re, sys
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W7_word_study.v1.jsonl"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
words = {}; lem = {}; fk = collections.Counter(); lk = collections.Counter()
with open(P, encoding="utf-8") as f:
    for i, l in enumerate(f):
        if i == 0: continue
        o = json.loads(l)
        if "id" in o: words[o["id"]] = o; fk.update((o["witness"], k) for k in o)
        else: lem[o["key"]] = o; lk.update(list(o))
print("word fields", dict(fk)); print("lemma fields", dict(lk))
def g(o, k): return (o.get(k) or {}).get("value")
def bare(t): return unicodedata.normalize("NFC", re.sub(r"[\W_]", "", unicodedata.normalize("NFD", t).translate({0x301: None, 0x300: None, 0x342: None}) if False else re.sub("[\u2e00-\u2e05,.;\u00b7\u0387\u2014\\-]", "", t))).lower()
cmpkeys = ("case", "gender", "number", "person", "mood")
dis = []; pairs = 0; keyset = collections.Counter()
for i, o in words.items():
    if o["witness"] != "rp": continue
    t = words.get(g(o, "twin") or "")
    if not t: continue
    pairs += 1
    a, b = g(o, "parse_decoded") or {}, g(t, "parse_decoded") or {}
    for k in a: keyset["rp:" + k] += 1
    for k in b: keyset["sbl:" + k] += 1
    d = {k: (a.get(k), b.get(k)) for k in cmpkeys if a.get(k) and b.get(k) and str(a[k]).lower() != str(b[k]).lower()}
    if d: dis.append((i, t["id"], o["token"], t["token"], g(o, "parse_code"), g(t, "parse_code"), d))
print("twin pairs", pairs, "decoded keys", dict(keyset))
for d in dis: print("DIS", d)
alt = [(i, o["token"], {k: o[k] for k in o if "alt" in k.lower() or "contest" in k.lower()}) for i, o in words.items() if any("alt" in k.lower() or "contest" in k.lower() for k in o)]
print("alt/contested rows", len(alt));
for a in alt: print("ALT", json.dumps(a, ensure_ascii=False)[:420])
asl = [k for k, o in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in (o.get("lexicon") or {}).get("abbott_smith", []))]
print("AS unnumbered lemma rows", asl)
