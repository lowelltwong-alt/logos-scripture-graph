"""W09 measurements (matt_writer_W09_a1#e1), version 2: no typed Greek. Every search phrase is sliced by word index out
of the RP verse text that matt_lib loads; matches are skeleton-token runs over every RP and SBLGNT verse of Matthew.
Also the 23:13 word-set overlap and per-row mark sets. Writes w09_measure.json beside itself (OUT/work)."""
import json, sys, os, re, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
spec = importlib.util.spec_from_file_location("matt_lib", SP + r"\Matt\tools\matt_lib.py")
ml = importlib.util.module_from_spec(spec); sys.modules["matt_lib"] = ml; spec.loader.exec_module(ml)
W = ml.load_witnesses(); pm = ml.load_pmarks()
order = [(c, v) for c in sorted(ml.LAST_VERSE) for v in range(1, ml.LAST_VERSE[c] + 1)]
sk = lambda t: ml.skeleton(t).split()
def key(c, v, i, j): return " ".join(W["rp"][(c, v)].split()[i:j])
def find(phrase, wit):
    q = sk(phrase); out = []
    for k in order:
        t = sk(W[wit].get(k, ""))
        if any(t[i:i+len(q)] == q for i in range(len(t)-len(q)+1)): out.append("%d:%d" % k)
    return out
R = {}
a, b, c = set(sk(W["rp"][(23,13)])), set(sk(W["rp"][(23,14)])), set(sk(W["sbl"][(23,13)]))
R["jaccard_rp2313_sbl2313"] = round(len(a & c) / len(a | c), 2)
R["jaccard_rp2314_sbl2313"] = round(len(b & c) / len(b | c), 2)
P = {"epi_te_didache_autou": (22,33,5,9), "eulogemenos_ho_erchomenos": (23,39,12,18), "didaskale": (22,16,10,11),
     "hodegoi_typhloi": (23,16,2,4), "moroi_kai_typhloi": (23,17,0,3), "gram_phar_hypokritai": (23,13,3,7),
     "symboulion_elabon": (22,15,4,6), "ho_nomos_kai_hoi_prophetai": (22,40,6,11), "en_ekeine_te_hemera": (22,23,0,4),
     "tote_ho_iesous_elalesen": (23,1,0,4), "ti_hymin_dokei": (22,42,1,4), "ti_soi_dokei": (22,17,3,6),
     "exelthon_ho_iesous": (24,1,1,4), "kai_akousantes": (22,33,0,2), "genean_tauten": (23,36,8,11),
     "kathegetes": (23,10,8,9)}
R["phrases"] = {k: {"slice": "%d:%d[%d:%d]" % s, "rp": find(key(*s), "rp"), "sbl": find(key(*s), "sbl")} for k, s in P.items()}
rows = [((22,15),(22,22)),((22,23),(22,33)),((22,34),(22,40)),((22,41),(22,46)),((23,1),(23,7)),((23,8),(23,12)),
        ((23,13),(23,15)),((23,16),(23,22)),((23,23),(23,28)),((23,29),(23,36)),((23,37),(23,39))]
rpp, wpp, wmid = set(pm["rp_paragraph_starts"]), set(pm["web_paragraph_starts"]), set(pm["web_paragraph_midverse"])
signs, diffs, fns = pm["sbl_variant_sites"], set(pm["rp_sbl_differences"]), pm["web_footnote_verses"]
mk = lambda k: "Matt.%d.%d" % k
R["rows"] = []
for s, e in rows:
    vs = order[order.index(s):order.index(e)+1]; after = order[order.index(e)+1]
    R["rows"].append({"span": "%d:%d-%d:%d" % (s + e), "n": len(vs), "rp_open": mk(s) in rpp,
      "rp_inside": ["%d:%d" % k for k in vs[1:] if mk(k) in rpp], "rp_after": mk(after) in rpp,
      "web_open": mk(s) in wpp, "web_inside": ["%d:%d" % k for k in vs[1:] if mk(k) in wpp],
      "web_mid": ["%d:%d" % k for k in vs if mk(k) in wmid], "web_after": mk(after) in wpp,
      "signs": ["%d:%d" % k for k in vs if mk(k) in signs], "diffs": ["%d:%d" % k for k in vs if mk(k) in diffs],
      "fns": ["%d:%d" % k for k in vs if mk(k) in fns]})
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "w09_measure.json")
open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(R, ensure_ascii=False, indent=1))
print(R["jaccard_rp2313_sbl2313"], R["jaccard_rp2314_sbl2313"])
for k, v in R["phrases"].items(): print(k, v["slice"], "rp", v["rp"], "sbl", v["sbl"])
