"""W2 lane measurements (read-only on SP; writes only work/measure_out.json). MEASURED values for the W2 rows."""
import importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W2\work\measure_out.json")
spec = importlib.util.spec_from_file_location("heb_lib", SPH / "tools" / "heb_lib.py")
H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
w = H.load_witnesses()
order = [(c, v) for c in sorted(H.LAST_VERSE) for v in range(1, H.LAST_VERSE[c] + 1)]
def rng(a, b):
    return order[order.index(a):order.index(b) + 1]
WIN = rng((2, 16), (4, 16))
BOOK = order
def sk(x, wit="rp"):
    return H.skeleton(w[wit].get(x, "")).split()
res = {}
# 1. stems over the window and over the whole book (RP skeleton, word-initial)
STEMS = {"blep": "βλεπ", "apist": "απιστ", "apeith": "απειθ", "katapau": "καταπαυ", "katepau": "κατεπαυ",
         "eiselth": "εισελθ", "eiserch": "εισερχ", "semeron": "σημερον", "sklerun": "σκληρυν", "kardi": "καρδι",
         "akou": "ακου", "parapikr": "παραπικρ", "parepikr": "παρεπικρ", "oik": "οικ", "pist": "πιστ",
         "mwus": "μωυσ", "ergon": "εργ", "apoleip": "απολειπ", "logos": "λογ", "metoch": "μετοχ",
         "archier": "αρχιερ", "homolog": "ομολογ", "parrhes": "παρρησ", "kataschom": "κατασχωμ", "ept": "επεσ",
         "pes": "πεσ", "prosochth": "προσωχθ", "omos": "ωμοσ", "phob": "φοβ", "spoud": "σπουδ", "theos": "θε",
         "zon": "ζω", "hyposta": "υποστασ", "elpi": "ελπι", "kaych": "καυχ", "therap": "θεραπ", "hyi": "υι",
         "christ": "χριστ", "iesou": "ιησου", "pneum": "πνευμ", "ophthalm": "οφθαλμ", "hemer": "ημερ"}
for k, st in STEMS.items():
    for wit in ("rp", "sbl"):
        hits = ["%d:%d" % x for x in WIN if any(t.startswith(st) for t in sk(x, wit))]
        book = ["%d:%d" % x for x in BOOK if any(t.startswith(st) for t in sk(x, wit))]
        res.setdefault("stems", {})["%s_%s" % (k, wit)] = {"window": hits, "book_count": len(book),
                                                         "book": book if len(book) <= 30 else book[:30] + ["..."]}
# 2. shared skeleton n-grams between verse pairs (RP and SBLGNT separately)
PAIRS = [((3, 2), (3, 5)), ((3, 6), (3, 14)), ((3, 12), (3, 19)), ((4, 1), (4, 11)), ((4, 3), (4, 5)),
         ((4, 4), (4, 10)), ((4, 6), (4, 9)), ((3, 7), (3, 15)), ((3, 8), (3, 15)), ((3, 7), (4, 7)), ((3, 8), (4, 7)),
         ((3, 11), (4, 3)), ((3, 11), (4, 5)), ((3, 1), (4, 14)), ((3, 6), (4, 16)), ((3, 18), (4, 1)),
         ((3, 19), (4, 1)), ((3, 11), (3, 18)), ((3, 17), (3, 10)), ((3, 16), (3, 8)), ((4, 2), (4, 3)),
         ((4, 10), (4, 11)), ((4, 11), (3, 18)), ((4, 11), (4, 6)), ((4, 12), (3, 7)), ((4, 13), (4, 12)),
         ((2, 17), (3, 1)), ((2, 17), (3, 2)), ((2, 18), (3, 1)), ((3, 13), (3, 7)), ((3, 13), (3, 8)), ((4, 5), (4, 6))]
def ngrams(t, n):
    return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}
for a, b in PAIRS:
    for wit in ("rp", "sbl"):
        ta, tb = sk(a, wit), sk(b, wit)
        best = []
        for n in range(6, 0, -1):
            g = ngrams(ta, n) & ngrams(tb, n)
            if g and n >= 2:
                best.append({"n": n, "grams": [" ".join(x) for x in sorted(g)][:6]})
                break
        common = sorted(set(ta) & set(tb) - {"και", "ο", "η", "το", "τον", "την", "της", "του", "των", "τοισ", "τω", "τη", "εν", "εισ", "δε", "γαρ", "αυτου", "μου", "υμων", "ωσ", "μη", "ουκ", "τισ", "ου", "τουσ", "τασ", "τα", "οι", "απο", "αλλα", "οτι", "επι", "τησ", "τοισ"})
        res.setdefault("pairs", {})["%d:%d~%d:%d_%s" % (a + b + (wit,))] = {"longest_shared": best, "content_words_shared": common}
# 3. head position of chosen words (index among the first three skeleton words), RP and SBLGNT
HEADS = {(3, 1): "οθεν", (3, 7): "διο", (3, 12): "βλεπετε", (3, 15): "λεγεσθαι", (3, 16): "τινεσ", (4, 1): "φοβηθωμεν",
         (4, 3): "εισερχομεθα", (4, 4): "ειρηκεν", (4, 6): "επει", (4, 8): "ει", (4, 9): "αρα", (4, 11): "σπουδασωμεν",
         (4, 12): "ζων", (4, 14): "εχοντεσ", (3, 19): "βλεπομεν", (3, 17): "τισιν", (3, 18): "τισιν", (4, 2): "γαρ",
         (3, 3): "γαρ", (3, 4): "γαρ", (3, 5): "μεν", (3, 6): "δε", (3, 14): "γαρ", (4, 10): "γαρ", (4, 13): "ουκ"}
for x, wd in HEADS.items():
    for wit in ("rp", "sbl"):
        t = sk(x, wit)
        res.setdefault("heads", {})["%d:%d_%s" % (x + (wit,))] = {"word": wd, "index": t.index(wd) if wd in t else None,
                                                               "first3": t[:3]}
# 4. RP/SBLGNT skeleton equality per verse in the window, and byte equality
res["verse_compare"] = {"%d:%d" % x: {"skeleton_equal": sk(x) == sk(x, "sbl"), "bytes_equal": w["rp"][x] == w["sbl"].get(x)}
                        for x in WIN}
# 5. question marks (U+003B) per verse in the window
res["qmarks"] = {"%d:%d" % x: {"rp": w["rp"][x].count(";"), "sbl": w["sbl"].get(x, "").count(";")} for x in WIN}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
# compact print
for k, v in res["stems"].items():
    if v["window"]:
        print("STEM", k, v["window"], "book", v["book_count"])
for k, v in res["pairs"].items():
    print("PAIR", k, v["longest_shared"], v["content_words_shared"][:10])
for k, v in res["heads"].items():
    print("HEAD", k, v["word"], v["index"], v["first3"])
print("QMARKS", {k: v for k, v in res["qmarks"].items() if v["rp"] or v["sbl"]})
print("SKEL_DIFF", [k for k, v in res["verse_compare"].items() if not v["skeleton_equal"]])
