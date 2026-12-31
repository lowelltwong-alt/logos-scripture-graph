"""W10 measurements (rev_writer_W10_a1#e1). Read-only over pinned files; writes only into this work dir."""
import json, sys, re
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(BK / "tools"))
import rev_lib as R
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W10\work")
W = R.load_witnesses(); rp, sbl, web = W["rp"], W["sbl"], W["web"]
pm = R.load_pmarks()
plan = json.loads((BK / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
deps = json.loads((BK / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
csc = dinv["citation_sweep_constants"]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
span = [x for x in order if (21, 9) <= x <= (22, 21)]
k = lambda r: tuple(int(n) for n in r.split(".")[1:])
f = lambda x: "%d:%d" % x
res = {}
res["parents"] = [p for p in plan["parents"] if p["id"] in ("P35", "P36", "P37", "P38")]
res["part"] = [p for p in plan["parts"] if p["id"] == "W10"]
starts = sorted(k(r) for r in pm["rp_paragraph_starts"])
res["rp_starts_in_span"] = [f(x) for x in starts if x in span]
res["rp_mid_in_span"] = [r for r in pm["rp_paragraph_midverse_offsets"] if k(r) in span]
res["sign_verses_in_span"] = [f(x) for x in span if x in {k(r) for r in pm["sbl_variant_sites"]}]
res["diff_verses_in_span"] = [f(x) for x in span if x in {k(r) for r in pm["rp_sbl_differences"]}]
res["cal_no_onset_in_span"] = [v for v in plan["cal_no_onset"]["verses_web"] if k("Rev." + v.replace(":", ".")) in span] if isinstance(plan["cal_no_onset"]["verses_web"][0], str) else None
res["departures_in_span"] = [d["ref"] for d in deps["departure_list"] if k(d["ref"]) in span]
res["departure_count"] = deps["count"]
res["web_fn_in_span"] = [r for r in pm["web_footnote_verses"] if k(r) in span]
# family hits in span (RP pairs) and for the armed families, full pairs + patterns
fam_hits = {}
for fam in csc["family_role"]:
    hs = [f(tuple(x)) for x in csc[fam + "_PAIRS"] if tuple(x) in span]
    if hs:
        fam_hits[fam] = {"role": csc["family_role"][fam], "verses_in_span": hs}
res["family_hits_in_span"] = fam_hits
armed = ("ALPHA_OMEGA", "BEATITUDE", "EN_PNEUMATI", "GRACE_BENEDICTION", "KAGO_IOANNES", "VICTOR", "EPISTOLARY_FRAME")
res["armed_pairs_patterns"] = {fam: {"pairs": [f(tuple(x)) for x in csc[fam + "_PAIRS"]],
                                     "patterns": [p for mem in csc["family_members"][fam] for p in dinv["formulae"][mem]["pattern"]]}
                               for fam in armed}
for fam in ("TRUE_WORDS", "COMING_SOON", "DEURO_DEIXO", "DOXOLOGY", "AMEN", "SEAL_ERCHOU"):
    res.setdefault("other_patterns", {})[fam] = {"pairs": [f(tuple(x)) for x in csc[fam + "_PAIRS"]],
        "patterns": [p for mem in csc["family_members"][fam] for p in dinv["formulae"][mem]["pattern"]]}
# skeleton phrase searches on RP (all 404 verses)
def find_sk(phrase_words):
    q = phrase_words
    out = []
    for x in order:
        t = R.skeleton(rp[x]).split()
        for i in range(len(t) - len(q) + 1):
            if t[i:i + len(q)] == q:
                out.append(f(x)); break
    return out
def sk_slice(x, i, j):
    return R.skeleton(rp[x]).split()[i:j]
searches = {
  "edeixen_moi(22:1 first 3 sk)": sk_slice((22, 1), 1, 3),
  "kai_legei_moi(22:10 first 3)": sk_slice((22, 10), 0, 3),
  "erchomai_tachy(22:12 w1-2)": sk_slice((22, 12), 1, 3),
  "eis_tous_aionas_ton_aionon(22:5 last 5)": R.skeleton(rp[(22, 5)]).split()[-5:],
  "nyx_ouk_estai_ekei(22:5 w1-4)": sk_slice((22, 5), 1, 5),
  "ho_lalon_met_emou(21:15 w1-4)": sk_slice((21, 15), 1, 4),
  "elalesen_met_emou(21:9)": [w for w in R.skeleton(rp[(21, 9)]).split() if w in ("ελαλησεν",)] + ["μετ" if "μετ" in R.skeleton(rp[(21, 9)]).split() else "μετα"],
  "tous_logous_tes_propheteias_tou_bibliou_toutou(22:10 w4-10)": sk_slice((22, 10), 4, 10),
  "ouk_eidon(21:22 w2-4)": sk_slice((21, 22), 2, 4),
}
res["sk_searches"] = {name: {"query": q, "rp_verses": find_sk(q)} for name, q in searches.items()}
# marturo- stem verses (RP)
res["martyr_stem_rp_verses"] = [f(x) for x in order if any(w.startswith("μαρτυρ") for w in R.skeleton(rp[x]).split())]
# longest shared skeleton run between pairs of verses (RP)
def longest_shared(a, b):
    ta, tb = R.skeleton(rp[a]).split(), R.skeleton(rp[b]).split()
    best = 0
    for i in range(len(ta)):
        for j in range(len(tb)):
            n = 0
            while i + n < len(ta) and j + n < len(tb) and ta[i + n] == tb[j + n]:
                n += 1
            best = max(best, n)
    return best
res["shared_runs"] = {"17:1~21:9": longest_shared((17, 1), (21, 9)), "19:10~22:9": longest_shared((19, 10), (22, 9)),
                      "19:9~22:6": longest_shared((19, 9), (22, 6)), "1:1~22:6": longest_shared((1, 1), (22, 6)),
                      "22:7~22:12": longest_shared((22, 7), (22, 12)), "21:23~22:5": longest_shared((21, 23), (22, 5)),
                      "21:25~22:5": longest_shared((21, 25), (22, 5)), "22:6~22:9": longest_shared((22, 6), (22, 9)),
                      "22:9~22:10": longest_shared((22, 9), (22, 10)), "22:7~22:9": longest_shared((22, 7), (22, 9)),
                      "22:16~22:6": longest_shared((22, 16), (22, 6)), "1:8~22:13": longest_shared((1, 8), (22, 13)),
                      "21:6~22:13": longest_shared((21, 6), (22, 13)), "22:17~22:20": longest_shared((22, 17), (22, 20)),
                      "21:10~22:1": longest_shared((21, 10), (22, 1))}
# legein-form verses in span
leg = [f(x) for x in span if any(w.startswith(("λεγοντ", "λεγουσ")) or w == "λεγων" for w in R.skeleton(rp[x]).split())]
res["legein_form_in_span"] = leg
(OUT / "w10_measure.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
# word-indexed listing for quoting
lines = []
for x in [(21, 8)] + span:
    lines.append("RP %s: " % f(x) + " ".join("%d=%s" % (i, w) for i, w in enumerate(rp[x].split())))
for x in [(21, 9), (21, 10), (22, 5), (22, 6), (22, 14), (22, 20), (22, 21), (22, 13), (22, 12), (22, 18), (22, 19)]:
    lines.append("SBL %s: " % f(x) + " ".join("%d=%s" % (i, w) for i, w in enumerate(sbl[x].split())))
(OUT / "w10_words.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(res, ensure_ascii=False))
