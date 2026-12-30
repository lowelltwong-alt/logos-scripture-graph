"""Places of a word in Luke, by Strong's number or by a run of Greek words (accents ignored). usage: places.py LUKE_DIR ITEM ... (ITEM = G1234 | G1234:lo-hi | 'greek words')"""
import collections, json, sys, unicodedata
from pathlib import Path
key = lambda t: "".join(c for c in unicodedata.normalize("NFD", t).lower().replace("ς", "σ") if "\u0370" <= c <= "\u03ff" and not unicodedata.combining(c))
O = {"rp": collections.defaultdict(list), "sbl": collections.defaultdict(list)}; T = {"rp": {}, "sbl": {}}
for l in open(Path(sys.argv[1]) / "lexical/luke_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); v = tuple(map(int, r["ref"].split(".")[1:])); T[r["witness"]].setdefault(v, []).append(key(r["token"]))
    for g in r.get("lexeme_keys") or []: O[r["witness"]][g].append(v)
for a in sys.argv[2:]:
    for w in ("rp", "sbl"):
        if a[0] == "G": x = O[w][a]
        else: k = [key(t) for t in a.split()]; x = [v for v, t in sorted(T[w].items()) for i in range(len(t)) if t[i:i + len(k)] == k]
        x = ["%d:%d" % v for v in x]
        if w == "sbl" and x == p: print("   SBL same"); continue
        p = x; print(a if w == "rp" else "   SBL", len(x), " ".join(x[:70]))
