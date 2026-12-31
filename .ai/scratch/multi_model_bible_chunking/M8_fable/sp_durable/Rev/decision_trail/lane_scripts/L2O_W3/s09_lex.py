import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
P = SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8")][1:]
WD = {r["id"]: r for r in rows if "id" in r}
L = {r["key"]: r for r in rows if "key" in r}
def clean(t): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))
for key, pats in (("G3752", None), ("G0281", None), ("G2112", None), ("G5613", ["Re ", "vision"]), ("G0936", None)):
    r = L.get(key)
    if not r: print(key, "ABSENT"); continue
    print("\n###", key, r["headwords"]["value"], "book", r["book_occurrences"]["rp"]["count"], r["book_occurrences"]["rp"]["refs"][:40])
    for lx, es in r["lexicon"].items():
        for e in es if isinstance(es, list) else [es]:
            if not isinstance(e, dict): print(lx, e); continue
            t = clean(str(e.get("text") or e.get("value") or e))
            print(" --", lx, e.get("tier"), e.get("key"), e.get("src"), "len", len(t))
            print("    ", t[:1500 if key == "G3752" else 350])
            for m in re.finditer(r"Re(?:v)?\.? ?(?:4|5)[:.]\d+", t): print("     REV-HIT", t[max(0, m.start() - 160):m.end() + 60])
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
c = inv["citation_sweep_constants"]
fam = {k: v for k, v in c.items() if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")}
print("\nfamilies", len(fam))
for v in [(4, n) for n in range(1, 12)] + [(5, n) for n in range(1, 15)] + [(3, 22), (6, 1)]:
    print(v, [k[:-6] for k, p in fam.items() if list(v) in [list(x) for x in p]])
print([k for k in c if not k.endswith("_PAIRS")][:40])
s = json.dumps(inv, ensure_ascii=False)
print("role words", {w: s.count(w) for w in ("onset_candidate", "closing_candidate")})
for k, v in c.items():
    if "role" in k.lower() or "family" in k.lower(): print(k, json.dumps(v, ensure_ascii=False)[:2500])
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
sec = ""
for i, l in enumerate(st, 1):
    if l.startswith("## "): sec = l[:30]
    for m in re.finditer("straddl", l): print("STRADDLE", i, sec, l[max(0, m.start() - 80):m.end() + 60])
print("\nPOS-class twin differences")
n = 0
M = {"preposition": "preposition", "conjunction": "conjunction", "adverb": "adverb", "verb": "verb", "noun": "noun", "adjective": "adjective"}
for r in WD.values():
    if r["witness"] != "rp" or not isinstance(r.get("twin"), dict): continue
    t = r["twin"].get("value")
    if not t or t not in WD: continue
    a = (r["parse_decoded"].get("value") or {}).get("part_of_speech"); b = (WD[t]["parse_decoded"].get("value") or {}).get("part_of_speech")
    if a and b and a.lower() != b.lower():
        n += 1
        if a.lower() in M and b.lower() in ("particle", "verb", "noun", "adjective"): print("  ", r["id"], r["token"], a, "|", b)
print("n POS label differences", n)
print(json.dumps(WD["sbl:Rev.5.10:10"], ensure_ascii=False)[:1200])
print(json.dumps(WD["rp:Rev.5.14:6"], ensure_ascii=False)[:900])
