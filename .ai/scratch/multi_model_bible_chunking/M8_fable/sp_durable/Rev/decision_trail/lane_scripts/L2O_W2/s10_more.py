import json, re, sys
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as L
W = L.load_witnesses()
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W2_word_study.v1.jsonl"
words, lem = {}, {}
for i, l in enumerate(open(p, encoding="utf-8")):
    d = json.loads(l)
    if i == 0: continue
    if "id" in d: words[d["id"]] = d
    else: lem[d["key"]] = d
x = lem["G0891"]["lexicon"]
print("lexicon type", type(x).__name__, list(x) if isinstance(x, dict) else len(x))
print(json.dumps(x, ensure_ascii=False)[:1500])
for k in ("G0792", "G3087", "G2347", "G4823", "G3958", "G3441", "G1538"):
    d = lem.get(k)
    print(k, d and (d["headwords"]["value"], re.findall(r'"gloss": "[^"]*"', json.dumps(d["lexicon"], ensure_ascii=False))[:2], d["book_occurrences"]["rp"]["refs"], d["book_occurrences"]["sbl"]["refs"]))
sk = lambda s: L.skeleton(s)
for lab, stem in (("aster", "αστερ"), ("lychnia", "λυχνι"), ("thlips", "θλιψ"), ("dexia", "δεξι")):
    for w in ("rp", "sbl"):
        print(lab, w, ["%d:%d" % k for k in sorted(W[w]) if (1, 10) <= k <= (2, 29) and any(t.startswith(stem) for t in sk(W[w][k]).split())])
pl = [(i, w["token"], w["parse_code"]["value"]) for i, w in words.items() if w["witness"] == "rp" and w["ref"] in ("Rev.2.18","Rev.2.19","Rev.2.20","Rev.2.21","Rev.2.22","Rev.2.23","Rev.2.24","Rev.2.25","Rev.2.26") and re.search(r"P-2|-2[SP]$", w["parse_code"]["value"] or "")]
print("2nd person tokens 2:18-2:26:", pl)
ten = [(i, w["token"], w["parse_code"]["value"]) for i, w in words.items() if w["witness"] == "rp" and w["ref"] in ("Rev.2.9","Rev.2.10") and re.search(r"P-2|-2[SP]$", w["parse_code"]["value"] or "")]
print("2nd person tokens 2:9-2:10:", ten)
idou = [(i, w["token"], w["parse_code"]["value"], words[w["twin"]["value"]]["parse_code"]["value"]) for i, w in words.items() if w["witness"] == "rp" and (w.get("twin") or {}).get("value") in words and "Verb" == ((w.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech") and "particle" == words[w["twin"]["value"]]["parse_decoded"]["value"].get("part_of_speech")]
print("verb/particle", idou)
ach = [(i, w["token"]) for i, w in words.items() if w["witness"] == "rp" and ((w.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech") == "Adverb" and (w.get("twin") or {}).get("value") in words and words[w["twin"]["value"]]["parse_decoded"]["value"].get("part_of_speech") == "preposition"]
print("adv/prep", ach)
d = json.load(open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work\part.out", encoding="utf-8"))
print({k: (len(v) if isinstance(v, list) else v) for k, v in d.items()})
for k, v in d.items():
    if isinstance(v, list): print(k, [str(z)[:170] for z in v][:6])
print("1:17", W["rp"][(1, 17)]); print("2:16 sbl", W["sbl"][(2, 16)][:60])
