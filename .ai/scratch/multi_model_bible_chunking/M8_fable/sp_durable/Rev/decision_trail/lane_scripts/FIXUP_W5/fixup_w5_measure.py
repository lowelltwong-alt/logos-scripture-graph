"""fixup_w5_measure.py: the counts order FX-W5-01 asks the fix-up to re-measure.

Reads Rev_rp.txt, Rev_sbl.txt, rev_device_inventory.json and pmarks_Rev.json by exact path.
1. At each TRUMPET_PAIRS verse, in RP and in SBLGNT: the word after the article that opens the formula (the
   ordinal) and the word after it; is that word the noun (skeleton aggelos)?
2. The closing verb of 8:7: how often its word stands in the verse.
3. Shared word forms of 8:2 and 8:6; of 8:6 and 8:7.
4. RP pilcrows and SBLGNT signs at 8:5 to 8:8; device families at 8:6 and 8:7.
"""
import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
def load(p):
    d = {}
    for l in open(R + p, encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t", 1)
            d[a] = b
    return d
def skel(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if unicodedata.category(c).startswith("L"))
    return w.lower().replace("\u03c2", "\u03c3")
def words(t):
    return [w for w in (re.sub(r"[^\w\u0300-\u036f]", "", unicodedata.normalize("NFC", x)) for x in t.split()) if w]
rp, sbl = load("Rev_rp.txt"), load("Rev_sbl.txt")
inv = json.load(open(R + "rev_device_inventory.json", encoding="utf-8"))
pm = json.load(open(R + "pmarks_Rev.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
noun = skel(words(rp["Rev.8.8"])[3])  # the noun of the second sounding
res = {"noun_taken_from": "rp:Rev.8.8 word 4", "noun": noun, "trumpet": {}}
for face, t in (("rp", rp), ("sbl", sbl)):
    for c, v in csc["TRUMPET_PAIRS"]:
        w = words(t[f"Rev.{c}.{v}"])
        res["trumpet"].setdefault(f"{c}:{v}", {})[face] = {"ordinal": w[2], "next": w[3], "noun_next": skel(w[3]) == noun}
for face in ("rp", "sbl"):
    yes = [k for k, x in res["trumpet"].items() if x[face]["noun_next"]]
    no = [k for k, x in res["trumpet"].items() if not x[face]["noun_next"]]
    res[face + "_noun_after_ordinal"] = yes
    res[face + "_no_noun_after_ordinal"] = no
for face, t in (("rp", rp), ("sbl", sbl)):
    w = [skel(x) for x in words(t["Rev.8.7"])]
    res[face + "_8:7_last_word_count"] = [w[-1], w.count(w[-1]), len(w)]
def shared(a, b):
    A, B = [skel(x) for x in words(rp[a])], [skel(x) for x in words(rp[b])]
    return sorted(set(A) & set(B))
res["shared_8:2_8:6"] = shared("Rev.8.2", "Rev.8.6")
res["shared_8:6_8:7"] = shared("Rev.8.6", "Rev.8.7")
for v in (6, 7):
    res[f"families_8:{v}"] = [k for k, x in csc.items() if k.endswith("_PAIRS") and isinstance(x, list) and [8, v] in x]
res["rp_pilcrows_8:5-8:8"] = [x for x in pm["rp_paragraph_starts"] if x in ("Rev.8.5", "Rev.8.6", "Rev.8.7", "Rev.8.8")]
sv = pm["sbl_variant_sites"]
res["sbl_signs_8:5-8:8"] = [x for x in ("Rev.8.5", "Rev.8.6", "Rev.8.7", "Rev.8.8") if x in (sv if isinstance(sv, dict) else {y if isinstance(y, str) else json.dumps(y) for y in sv})]
res["rp_sbl_8:7_same_words"] = [skel(x) for x in words(rp["Rev.8.7"])] == [skel(x) for x in words(sbl["Rev.8.7"])]
dep = [x for x in json.load(open(R + "rev_web_departures.v1.json", encoding="utf-8"))["departure_list"] if x["ref"] == "Rev.8.7"]
res["departure_8:7"] = dep[0]["disclosure_line"]
print(json.dumps(res, ensure_ascii=False, indent=1))
