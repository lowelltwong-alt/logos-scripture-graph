"""Every figure the writer brief's layer section states about Acts, measured from the layer's own files. usage: LEX_DIR"""
import collections, hashlib, json, sys
from pathlib import Path
D = Path(sys.argv[1])
rd = lambda n: [json.loads(x) for x in (D / n).read_text(encoding="utf-8").splitlines() if x.strip()]  # noqa: E731
W, L = rd("acts_words.v1.jsonl"), rd("acts_lemmas.v1.jsonl")
con = [r for r in L if r["book_occurrences"]["sbl"]["contested"]["count"]]
def walk(o, p=""):
    if isinstance(o, dict):
        yield p, o
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for v in o: yield from walk(v, p + "[]")
amb, letters, keys = 0, collections.Counter(), collections.Counter()
for r in L:
    for p, o in walk(r):
        if o.get("ambiguous_by_letter") is True: amb += 1
        if "aug_relation" in o and isinstance(o["aug_relation"], str): letters[o["aug_relation"]] += 1
        if isinstance(o.get("key"), str) and o["key"].startswith("K_"): keys[o["key"]] += 1
und = [w for w in W if w["parse_decoded"]["tier"] == "UNRESOLVED"]
g = lambda k: next(({"rp": r["book_occurrences"]["rp"]["count"], "sbl": r["book_occurrences"]["sbl"]["count"], "contested": r["book_occurrences"]["sbl"]["contested"]["count"]} for r in L if r["key"] == k), None)  # noqa: E731
print(json.dumps({"words_sha256": hashlib.sha256((D / "acts_words.v1.jsonl").read_bytes()).hexdigest(),
 "lemmas_sha256": hashlib.sha256((D / "acts_lemmas.v1.jsonl").read_bytes()).hexdigest(),
 "assumed_vocatives": collections.Counter(w["witness"] for w in W if (w["parse_decoded"].get("assumed_elements") or {}).get("case")),
 "lemmas_with_contested_sbl": len(con), "zero_sbl_most_contested": sorted(((r["book_occurrences"]["sbl"]["contested"]["count"], r["key"], r["book_occurrences"]["rp"]["count"]) for r in con if r["book_occurrences"]["sbl"]["count"] == 0), reverse=True)[:4],
 "undecoded": len(und), "undecoded_where": collections.Counter((w["witness"], w["ref"], str((w.get("parse_code") or {}).get("value"))) for w in und).most_common(6).__repr__(),
 "ambiguous_by_letter": amb, "aug_relation": letters, "keys": keys, "G1096": g("G1096"), "G2400": g("G2400"), "G2411": g("G2411")}, ensure_ascii=False, indent=1))
