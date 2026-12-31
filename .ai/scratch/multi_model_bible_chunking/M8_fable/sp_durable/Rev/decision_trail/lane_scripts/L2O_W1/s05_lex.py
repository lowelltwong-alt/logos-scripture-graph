import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
L = [json.loads(l) for l in open(R + r"\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8").read().split("\n") if l]
W = {w["id"]: w for w in L[1:] if "id" in w}
LM = {l["key"]: l for l in L[1:] if "id" not in l}
ids = {"gar": "rp:Rev.1.3:17", "kairos": "rp:Rev.1.3:18", "eggys": "rp:Rev.1.3:19", "tachos": "rp:Rev.1.1:16", "nai": "rp:Rev.1.7:23", "amen": "rp:Rev.1.7:24", "ekei": "rp:Rev.1.12:1", "hote": "rp:Rev.1.17:1", "erch": "rp:Rev.1.7:1", "erch2": "rp:Rev.1.8:18", "makarios": "rp:Rev.1.3:0", "legei": "rp:Rev.1.8:7", "legouses": "rp:Rev.1.11:0", "apok": "rp:Rev.1.1:0", "idou": "rp:Rev.1.7:0", "myst": "rp:Rev.1.20:1", "proph": "rp:Rev.1.3:9"}
strip = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t))
for n, i in ids.items():
    w = W[i]; tw = (w.get("twin") or {}).get("value")
    print("\n==", n, i, w["token"], w["parse_code"]["value"], w["lexeme_keys"], "twin", tw, W[tw]["parse_code"]["value"] if tw else None, W[tw]["lexeme_keys"] if tw else None)
    for k in w["lexeme_keys"]:
        l = LM.get(k)
        if not l: print("no lemma row", k); continue
        for src, ents in l["lexicon"].items():
            if isinstance(ents, dict): ents = [ents]
            for e in ents or []:
                if isinstance(e, dict) and "text" in e:
                    print("  ", src, e.get("tier"), e.get("key"), "|", strip(e["text"])[:330 if src != "lsj" else 160])
                elif isinstance(e, dict): print("  ", src, {a: str(b)[:200] for a, b in e.items()})
        if l.get("see_also"): print("   see_also", json.dumps(l["see_also"], ensure_ascii=False)[:150])
D = json.load(open(R + r"\rev_device_inventory.json", encoding="utf-8"))
t = json.dumps(D, ensure_ascii=False)
print("skeleton of legei kyrios in inventory", "λεγει κυρι" in t, "λέγει κύρ" in t)
print("verb persons keys", W["rp:Rev.1.7:1"]["parse_decoded"]["value"], W["sbl:Rev.1.7:1"]["parse_decoded"]["value"])
un = [(k, e.get("key")) for k, l in LM.items() for e in (l["lexicon"].get("abbott_smith") or []) if isinstance(e, dict) and "UNNUMBERED" in str(e.get("key"))]
print("AS unnumbered", un)
