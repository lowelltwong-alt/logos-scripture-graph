"""Lane C1 unit 4: quotation slices, strict shift test, named differences, sweeps. Writes unit_witness.json."""
import json, re, sys, difflib
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
R = {"unit": "witness", "script": "c1_s05_witness.py", "problems": []}
def prob(s): R["problems"].append(s)
def k(s): c, v = s.split(":"); return (int(c), int(v))
def ks(t): return "%d:%d" % t
W = al.load_witnesses(); RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
sk = al.skeleton
def wd(t): return sk(t).split()
md = rt("md"); mdl = md.split("\n")
# ---- 1. every «quotation» in the md
total_q = md.count("«"); R["md_guillemet_quotes"] = total_q
checked = []; bad = []
par_rows = mdl[236:277]
shift_rows = mdl[155:163]
for ln, l in enumerate(mdl, 1):
    if 156 <= ln <= 163:
        continue
    for m in re.finditer(r"«([^»]*)»", l):
        q = m.group(1); pre = l[:m.start()]
        mm = re.search(r"(RP|SBLGNT|WEB) (\d+:\d+)(?: ends| opens)? (?:RP \d+:\d+ )?$", pre)
        if mm:
            wit, ref = mm.group(1), k(mm.group(2))
        elif pre.endswith("Onset: RP ") and 237 <= ln <= 277:
            wit, ref = "RP", k(l.split("|")[2].strip().split("-")[0])
        else:
            bad.append([ln, "UNATTRIBUTED", q[:40]]); continue
        text = {"RP": RP, "SBLGNT": SBL, "WEB": WEB}[wit].get(ref)
        ok = text is not None and q in text
        checked.append([ln, wit, ks(ref), ok])
        if not ok: bad.append([ln, wit, ks(ref), q[:60]])
# shift table: RP end / next head, SBLGNT end / next head
for ln in range(156, 164):
    cells = [c.strip() for c in mdl[ln - 1].strip().strip("|").split("|")]
    a, b = [k(x) for x in cells[0].split("/")]
    for col, src in ((1, RP), (2, SBL)):
        qs = re.findall(r"«([^»]*)»", cells[col])
        e_ok = src[a].rstrip().endswith(qs[0]); h_ok = src[b].startswith(qs[1])
        checked.append([ln, "RP" if col == 1 else "SBLGNT", cells[0], e_ok and h_ok])
        if not (e_ok and h_ok): bad.append([ln, cells[0], col, qs])
R["quotes_checked"] = len(checked); R["quote_failures"] = bad
# ---- 2. strict shift test (the md's own definition): k>=2 words one witness ends a verse with and the other heads the next with
order = sorted(al.RP_VERSES); S = set(al.SBL_VERSES)
strict = []
for i in range(len(order) - 1):
    a, b = order[i], order[i + 1]
    if a not in S or b not in S: continue
    A, B, C, D = wd(RP[a]), wd(RP[b]), wd(SBL[a]), wd(SBL[b])
    best = (0, "")
    for n in range(2, 16):
        if len(A) >= n and len(D) >= n and A[-n:] == D[:n] and C[-n:] != A[-n:]:
            best = max(best, (n, "RP_end=SBL_next_head"))
        if len(C) >= n and len(B) >= n and C[-n:] == B[:n] and A[-n:] != C[-n:]:
            best = max(best, (n, "SBL_end=RP_next_head"))
    if best[0]: strict.append([ks(a) + "/" + ks(b), best[0], best[1]])
R["strict_shift_pairs"] = strict
# near-shifts: boundary-crossing runs that are not exact (report the md's eight and the two extra alignment hits)
def edge(v, n=8):
    return {"rp_end": " ".join(wd(RP[v[0]])[-n:]), "rp_next": " ".join(wd(RP[v[1]])[:n]), "sbl_end": " ".join(wd(SBL[v[0]])[-n:]), "sbl_next": " ".join(wd(SBL[v[1]])[:n])}
R["edges"] = {p: edge([k(x) for x in p.split("/")]) for p in ["25:7/25:8", "17:32/17:33", "21:5/21:6", "13:32/13:33", "24:18/24:19"]}
R["web_edges"] = {p: [WEB[k(p.split("/")[0])][-60:], WEB[k(p.split("/")[1])][:60]] for p in ["2:10/2:11", "2:47/3:1", "3:19/3:20", "5:39/5:40", "13:32/13:33", "13:38/13:39", "24:18/24:19", "25:7/25:8"]}
# ---- 3. named differences
pm = rj("pmarks"); DIFF = set(pm["rp_sbl_differences"]); SIG = pm["sbl_variant_sites"]
def ops(v):
    a, b = wd(RP[v]), wd(SBL.get(v, ""))
    out = []
    for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t != "equal": out.append([t, " ".join(a[i1:i2]), " ".join(b[j1:j2])])
    return out
named = ["4:25", "7:14", "7:16", "7:43", "9:7", "9:31", "12:25", "13:48", "15:17", "15:18", "16:6", "16:7", "17:26", "20:7", "20:28", "22:9", "23:30", "26:28", "27:14", "28:16", "15:20", "15:29", "21:25", "13:33"]
R["named_diffs"] = {v: {"in_pmarks_diff": ("Acts." + v.replace(":", ".")) in DIFF, "sign": ("Acts." + v.replace(":", ".")) in SIG, "ops": ops(k(v)),
                        "rp_words": len(wd(RP[k(v)])), "sbl_words": len(wd(SBL[k(v)]))} for v in named}
R["slices"] = {"rp_15_17": RP[(15, 17)], "sbl_15_17": SBL[(15, 17)], "rp_15_18": RP[(15, 18)], "sbl_15_18": SBL[(15, 18)],
               "rp_4_25_head": RP[(4, 25)][:70], "sbl_4_25_head": SBL[(4, 25)][:90], "rp_8_1": RP[(8, 1)], "rp_23_30_tail": RP[(23, 30)][-40:], "sbl_23_30_tail": SBL[(23, 30)][-40:],
               "rp_15_29_tail": RP[(15, 29)][-30:], "sbl_15_29_tail": SBL[(15, 29)][-30:], "rp_9_43_head": RP[(9, 43)][:30], "rp_28_31_tail": RP[(28, 31)][-25:],
               "rp_12_25": RP[(12, 25)], "sbl_12_25": SBL[(12, 25)], "rp_19_41": RP[(19, 41)], "sbl_19_40_tail": SBL[(19, 40)][-60:],
               "rp_24_6": RP[(24, 6)], "rp_24_7": RP[(24, 7)], "rp_24_8_head": RP[(24, 8)][:40], "sbl_24_6": SBL[(24, 6)], "sbl_24_8_head": SBL[(24, 8)][:40],
               "rp_8_36_tail": RP[(8, 36)][-40:], "rp_8_38_head": RP[(8, 38)][:40], "rp_15_33_tail": RP[(15, 33)][-40:], "rp_15_35_head": RP[(15, 35)][:30],
               "sbl_28_28_tail": SBL[(28, 28)][-30:], "sbl_28_30_head": SBL[(28, 30)][:30], "web_raw_markers": [l for l in rt("web").split("\n") if l.strip() in ("[v] 37 [fn]", "[v] 34 [fn]", "[v] 7 [fn]")]}
# ---- 4. sweeps
def verses_with(pred, src):
    return [ks(v) for v in sorted(src) if pred(wd(src[v]), sk(src[v]))]
sw = {}
sw["growth_logos_euxanen_rp"] = verses_with(lambda w, s: "λογοσ" in w and "ηυξανεν" in w, RP)
sw["growth_logos_euxanen_sbl"] = verses_with(lambda w, s: "λογοσ" in w and "ηυξανεν" in w, SBL)
sw["churches_men_oun_rp"] = verses_with(lambda w, s: " μεν ουν " in " " + s + " " and any(x.startswith("εκκλησι") for x in w) and ("αι μεν ουν εκκλησιαι" in s or "η μεν ουν εκκλησια" in s), RP)
sw["churches_men_oun_sbl"] = verses_with(lambda w, s: ("αι μεν ουν εκκλησιαι" in s or "η μεν ουν εκκλησια" in s), SBL)
sw["prospet_stem_rp"] = verses_with(lambda w, s: any(x.startswith("προσετ") for x in w), RP)
sw["eplethun_stem_rp"] = verses_with(lambda w, s: any(x.startswith("επληθυν") for x in w), RP)
sw["arithm_stem_rp"] = verses_with(lambda w, s: any(x.startswith("αριθμ") for x in w), RP)
sw["akousantes_de_rp"] = verses_with(lambda w, s: "ακουσαντεσ δε" in s, RP)
sw["lalounton_de_rp"] = verses_with(lambda w, s: "λαλουντων δε" in s, RP)
sw["eti_lalountos_rp"] = verses_with(lambda w, s: "ετι λαλουντοσ" in s, RP)
sw["ekouon_de_autou_rp"] = verses_with(lambda w, s: "ηκουον δε αυτου" in s, RP)
sw["apologoumenou_rp"] = verses_with(lambda w, s: "απολογουμενου" in w, RP)
sw["tauta_eipon_rp"] = verses_with(lambda w, s: "ταυτα ειπων" in s, RP)
sw["tauta_eipon_sbl"] = verses_with(lambda w, s: "ταυτα ειπων" in s, SBL)
sw["touto_eipon_rp"] = verses_with(lambda w, s: "τουτο ειπων" in s, RP)
sw["chairein_rp"] = verses_with(lambda w, s: "χαιρειν" in w, RP)
sw["errosth_rp"] = verses_with(lambda w, s: any(x.startswith("ερρωσ") for x in w), RP)
sw["errosth_sbl"] = verses_with(lambda w, s: any(x.startswith("ερρωσ") for x in w), SBL)
sw["judea_samaria_rp"] = verses_with(lambda w, s: any(x.startswith("ιουδαι") for x in w) and any(x.startswith("σαμαρ") for x in w), RP)
sw["judea_and_samaria_web"] = [ks(v) for v in sorted(WEB) if "Judea and Samaria" in WEB[v]]
sw["eschatou_tes_ges_rp"] = verses_with(lambda w, s: "εσχατου τησ γησ" in s, RP)
sw["end_of_the_earth_web"] = [ks(v) for v in sorted(WEB) if "end of the earth" in WEB[v] or "ends of the earth" in WEB[v]]
def chs(pred): return sorted({c for (c, v), t in RP.items() if pred(wd(t))})
sw["peter_chapters_rp"] = chs(lambda w: any(x.startswith("πετρ") for x in w))
sw["saul_chapters_rp"] = chs(lambda w: any(x.startswith("σαυλ") or x == "σαουλ" for x in w))
sw["paul_chapters_rp"] = chs(lambda w: any(x.startswith("παυλ") for x in w))
sw["peter_ch15_verses"] = [ks(v) for v in sorted(RP) if v[0] == 15 and any(x.startswith("πετρ") for x in wd(RP[v]))]
sw["diakoni_stem_rp"] = verses_with(lambda w, s: any(x.startswith("διακονι") for x in w), RP)
sw["diasoth_stem_rp"] = verses_with(lambda w, s: any(x.startswith("διασωθ") for x in w), RP)
sw["podas_ton_apostolon_rp"] = verses_with(lambda w, s: "ποδασ των αποστολων" in s, RP)
sw["akolutos_28_31_last_word"] = wd(RP[(28, 31)])[-1]
FP = re.compile(r"^(ημεισ|ημων|ημιν|ημασ)$|(ομεν|αμεν|ημεν|ωμεν|ομεθα|αμεθα|ημεθα|ωμεθα)$")
def fp(v): return [x for x in wd(RP[v]) if FP.search(x)]
sw["first_plural_rp_20_16_to_20_38"] = {ks(v): fp(v) for v in sorted(RP) if (20, 16) <= v <= (20, 38) and fp(v)}
sw["first_plural_rp_after_28_16"] = {ks(v): fp(v) for v in sorted(RP) if (28, 17) <= v <= (28, 31) and fp(v)}
sw["first_plural_rp_16_15"] = fp((16, 15)); sw["first_plural_rp_16_16"] = fp((16, 16))
sw["rp_20_7_ops"] = ops((20, 7))
R["sweeps"] = sw
print(json.dumps({"quotes": [R["md_guillemet_quotes"], R["quotes_checked"], R["quote_failures"]], "strict": strict}, ensure_ascii=False))
print(json.dumps(R["edges"], ensure_ascii=False))
print(json.dumps(R["web_edges"], ensure_ascii=False)[:1500])
for v, d in R["named_diffs"].items(): print("DIFF", v, d["in_pmarks_diff"], d["sign"], d["rp_words"], d["sbl_words"], json.dumps(d["ops"], ensure_ascii=False)[:300])
print(json.dumps(R["slices"], ensure_ascii=False)[:4500])
print(json.dumps(sw, ensure_ascii=False)[:4000])
print("sha", wjson("unit_witness.json", R))
