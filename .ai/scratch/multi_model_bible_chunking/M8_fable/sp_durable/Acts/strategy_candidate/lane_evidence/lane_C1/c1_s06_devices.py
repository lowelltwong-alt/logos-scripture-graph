"""Lane C1 unit 5: device table, edges, same-parent check, D1, D3, mark tallies. Writes unit_devices.json."""
import json, re, sys
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
R = {"unit": "devices", "script": "c1_s06_devices.py", "problems": []}
def prob(s): R["problems"].append(s)
def k(s): c, v = s.split(":"); return (int(c), int(v))
def ks(t): return "%d:%d" % t
def n(r): return r.replace("Acts.", "").replace(".", ":")
W = al.load_witnesses(); RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
inv = rj("devinv"); csc = inv["citation_sweep_constants"]; pm = rj("pmarks")
md = rt("md"); mdl = md.split("\n")
# 1. family table lines 49-58 vs *_PAIRS
def pairs(fam):
    v = csc.get(fam + "_PAIRS", [])
    out = []
    for x in v:
        if isinstance(x, list) and len(x) == 2 and all(isinstance(y, int) for y in x):
            out.append("%d:%d" % tuple(x))
        else:
            out.append(n(x[0] if isinstance(x, list) else x))
    return out
R["pairs_example"] = csc["GROWTH_NOTICE_PAIRS"][:2]
tab = {}
for l in mdl[48:58]:
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    tab[c[0]] = (c[1].split(), int(c[2]))
R["family_table"] = {f: {"md_count": tab[f][1], "md_n": len(tab[f][0]), "inv_n": len(pairs(f)), "equal": sorted(tab[f][0], key=k) == sorted(pairs(f), key=k)} for f in tab}
R["sbl_only_pairs"] = {f: csc.get(f + "_SBL_ONLY_PAIRS") for f in tab if csc.get(f + "_SBL_ONLY_PAIRS")}
R["inv_total_formulae"] = inv["totals"]["formulae"]; R["inv_formulae_len"] = len(inv["formulae"])
# 2. parents (from md) and edges claim line 101
pars = []
for l in mdl[236:277]:
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    a, b = c[1].split("-"); pars.append((c[0], a, b))
starts = [p[1] for p in pars]; ends = [p[2] for p in pars]
edges = {}
for f in ("SPEECH_ADDRESS", "GROWTH_NOTICE", "SUMMARY_NOTICE", "NARRATIVE_TRANSITION"):
    P = pairs(f)
    edges[f] = {"start": [v for v in P if v in starts], "end": [v for v in P if v in ends]}
R["edges_measured"] = edges
R["edges_md_line"] = mdl[100]
# 3. same-parent check line 279
def parent_of(v):
    for pid, a, b in pars:
        if k(a) <= k(v) <= k(b): return pid
pairs12 = re.findall(r"(\d+:\d+)/(\d+:\d+)", mdl[278].split("; 8 of 8")[0])
spans8 = re.findall(r"(\d+:\d+)-(\d+:\d+)", mdl[278].split("; 8 of 8")[1])
R["same_parent_pairs"] = [[a, b, parent_of(a) == parent_of(b)] for a, b in pairs12]
R["same_parent_spans"] = [[a, b, parent_of(a) == parent_of(b)] for a, b in spans8]
# 4. named device memberships in section 5
NT = pairs("NARRATIVE_TRANSITION")
R["nt_claims"] = {v: v in NT for v in ["1:6", "6:1", "8:4", "8:25", "9:32", "9:43", "14:1", "16:16", "19:41", "22:30", "23:11", "28:17"]}
R["speech_address_claims"] = {v: v in pairs("SPEECH_ADDRESS") for v in ["1:16", "28:17"]}
va = {f: inv["formulae"][f]["verses_rp"] for f in inv["formulae"] if inv["formulae"][f]["family"].startswith("vision_angel")}
R["vision_angel_formulae_rp"] = va
R["angel_8_26_in_vision_angel_control"] = any("Acts.8.26" in v for f, v in va.items() if "control" in inv["formulae"][f]["family"])
R["rp_9_43_starts_egeneto_de"] = RP[(9, 43)].startswith("Ἐγένετο δὲ")
R["rp_28_22"] = RP[(28, 22)][:90]
R["web_24_18"] = WEB[(24, 18)]
# 5. D1: SUMMARY_NOTICE family rule
strs = []
def walk(o, path):
    if isinstance(o, dict):
        for kk, vv in o.items(): walk(vv, path + "/" + str(kk))
    elif isinstance(o, list):
        for i, vv in enumerate(o): walk(vv, path + "[%d]" % i)
    elif isinstance(o, str):
        if re.search(r"(?i)summary|13[.:]36|2[.:]47", o) and not path.startswith("/formulae/"):
            strs.append([path, o[:420]])
walk(inv, "")
R["inv_summary_strings"] = strs
sm = csc["family_members"]["SUMMARY_NOTICE"]
R["summary_member_patterns"] = {f: inv["formulae"][f]["pattern"] for f in sm}
R["rp_2_47_tail"] = RP[(2, 47)][-60:]; R["rp_13_36"] = RP[(13, 36)]
R["2_47_words_prosetith"] = [w for w in al.skeleton(RP[(2, 47)]).split() if w.startswith("προσετ")]
R["2_47_matches_any_member"] = any(p in al.skeleton(RP[(2, 47)]) for f in sm for p in inv["formulae"][f]["pattern"])
R["13_36_matches"] = [f for f in sm if any(p in al.skeleton(RP[(13, 36)]).split() for p in inv["formulae"][f]["pattern"])]
# 6. D3 and pilcrow tallies
rps = pm["rp_paragraph_starts"]; rpm = pm["rp_paragraph_midverse"]
R["rp_starts_at_verse_1"] = [x for x in rps if x.endswith(".1")]
R["rp_mid_at_verse_1"] = [x for x in rpm if x.endswith(".1")]
R["pilcrow_chars_in_Acts_rp_txt"] = rt("rp").count("¶")
R["chapter_first_verse_count"] = len({c for c, v in al.WEB_VERSES})
R["tally_pmarks"] = pm["tally"]
WPS = pm["web_paragraph_starts"]
R["rp_starts"] = len(rps); R["rp_mid"] = sorted(rpm.keys(), key=lambda r: k(n(r))); R["rp_mid_n"] = len(rpm)
R["web_starts"] = len(WPS); R["web_starts_on_printed"] = len([x for x in WPS if k(n(x)) in al.WEB_VERSES]); R["web_starts_off"] = [x for x in WPS if k(n(x)) not in al.WEB_VERSES]
R["web_mid"] = len(pm["web_paragraph_midverse"])
R["overlap"] = len(set(rps) & set(WPS)); R["rp_only"] = len(set(rps) - set(WPS)); R["web_only_printed"] = len({x for x in WPS if k(n(x)) in al.WEB_VERSES} - set(rps))
SIG = set(pm["sbl_variant_sites"]); DIF = set(pm["rp_sbl_differences"])
R["sign_verses"] = len(SIG); R["diff_verses"] = len(DIF); R["sign_no_diff"] = len(SIG - DIF); R["diff_no_sign"] = len(DIF - SIG)
R["fn_verses"] = len(pm["web_footnote_verses"]); R["fn_on_empty"] = [x for x in pm["web_footnote_verses"] if x in pm["web_empty_verse_markers"]]
pmk = inv["paragraph_marks"]
R["inv_paragraph_marks"] = {kk: (pmk[kk]["count"] if isinstance(pmk[kk], dict) and "count" in pmk[kk] else pmk[kk]) for kk in ("rp_pilcrow", "web_paragraph_start", "overlap", "rp_only", "web_only", "web_paragraph_midverse")}
# 7. we-sections vs inventory overlay
R["we_overlay"] = [[x["range"], x.get("verses") if not isinstance(x.get("verses"), list) else len(x["verses"])] for x in inv["we_section_overlay"]]
# 8. speech address at parent starts
R["speech_address_at_parent_start"] = [v for v in pairs("SPEECH_ADDRESS") if v in starts]
print(json.dumps({kk: vv for kk, vv in R.items() if kk not in ("inv_summary_strings",)}, ensure_ascii=False)[:7000])
for p, s in strs[:14]: print("STR", p, "|", s[:300])
print("sha", wjson("unit_devices.json", R))
