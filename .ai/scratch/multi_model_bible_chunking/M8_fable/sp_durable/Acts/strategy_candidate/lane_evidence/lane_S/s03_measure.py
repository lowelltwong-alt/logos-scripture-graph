"""s03: lane S measurements for the Acts strategy. Reads pinned files read-only by exact path; writes only s03_out.json
and prints a compact digest. Run: python -B s03_measure.py  (PYTHONUTF8=1)."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
A = SP / "Acts"
sys.path.insert(0, str(A / "tools"))
sys.path.insert(0, str(OUT))
import acts_lib as L  # noqa: E402
from plan_def import PARENTS, PANELS  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
W = L.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = L.load_pmarks()
DEV = json.loads((A / "acts_device_inventory.json").read_text(encoding="utf-8"))
ORDER = sorted(L.WEB_VERSES)
IDX = {cv: i for i, cv in enumerate(ORDER)}
res = {}


def k(r):
    _, c, v = r.split(":")[-1].split(".")
    return (int(c), int(v))


def p(s):
    c, v = s.split(":")
    return (int(c), int(v))


def f(cv):
    return "%d:%d" % cv


def head(t, n):
    w = t.split()
    s = " ".join(w[:n])
    assert s in t, ("head not verbatim", t[:40])
    return s


def tail(t, n):
    w = t.split()
    s = " ".join(w[-n:])
    assert s in t, ("tail not verbatim", t[-40:])
    return s


def sk(t):
    return L.skeleton(t)


def toks(t):
    return sk(t).split()


# ---- 1. fact checks on pmarks
rp_st = {k(r) for r in PM["rp_paragraph_starts"]}
rp_mid = {k(r) for r in PM["rp_paragraph_midverse"]}
web_st = {k(r) for r in PM["web_paragraph_starts"]}
web_st_printed = {cv for cv in web_st if cv in L.WEB_VERSES}
web_mid = {k(r) for r in PM["web_paragraph_midverse"]}
signs = {k(r) for r in PM["sbl_variant_sites"]}
diffs = {k(r) for r in PM["rp_sbl_differences"]}
fns = {k(r) for r in PM["web_footnote_verses"]}
res["facts"] = {
    "rp_pilcrow_starts": len(rp_st), "rp_midverse": len(rp_mid), "rp_midverse_list": sorted(f(x) for x in rp_mid),
    "web_starts": len(web_st), "web_starts_on_printed": len(web_st_printed),
    "web_starts_off_printed": sorted(f(x) for x in web_st - L.WEB_VERSES),
    "web_mid": len(web_mid), "sign_site_verses": len(signs), "diff_verses": len(diffs), "footnote_verses": len(fns),
    "footnote_on_empty": sorted(f(x) for x in fns - L.WEB_VERSES),
    "rp_and_web_starts": len(rp_st & web_st), "rp_and_web_starts_printed": len(rp_st & web_st_printed),
    "web_verses": len(L.WEB_VERSES), "rp_verses": len(L.RP_VERSES), "sbl_verses": len(L.SBL_VERSES),
    "chapters": len({c for c, _ in L.WEB_VERSES}),
    "rp_not_web": sorted(f(x) for x in L.RP_VERSES - L.WEB_VERSES),
    "web_not_sbl": sorted(f(x) for x in L.WEB_VERSES - L.SBL_VERSES),
    "sbl_not_web": sorted(f(x) for x in L.SBL_VERSES - L.WEB_VERSES),
    "none_prints": sorted(f(x) for x in L.NONE_PRINTS),
    "sign_not_diff": len(signs - diffs), "diff_not_sign": len(diffs - signs),
}

# ---- 2. parent seams: slices and mark coincidence
seams = []
for i, (pid, s, e, t) in enumerate(PARENTS):
    a = p(s)
    prev = ORDER[IDX[a] - 1] if IDX[a] > 0 else None
    seams.append({
        "id": pid, "start": s, "end": e,
        "web_open": head(WEB[a], 6), "rp_open": head(RP[a], 6),
        "prev": f(prev) if prev else None, "rp_prev_tail": tail(RP[prev], 6) if prev else None,
        "rp_pilcrow_at_start": a in rp_st, "web_start_at_start": a in web_st,
    })
res["seams"] = seams
nseam = len(PARENTS) - 1
res["seam_marks"] = {
    "parent_onsets_after_first": nseam,
    "with_rp_pilcrow": sum(1 for x in seams[1:] if x["rp_pilcrow_at_start"]),
    "with_web_start": sum(1 for x in seams[1:] if x["web_start_at_start"]),
    "without_rp_pilcrow": [x["start"] for x in seams[1:] if not x["rp_pilcrow_at_start"]],
    "without_web_start": [x["start"] for x in seams[1:] if not x["web_start_at_start"]],
    "rp_pilcrows_inside_parents": sum(1 for cv in rp_st if cv not in {p(x["start"]) for x in seams}),
}

# ---- 3. device families (CSC pairs) and parent onset / close coincidence
csc = DEV["citation_sweep_constants"]
fam = {}
for key, val in csc.items():
    if key.endswith("_PAIRS") and not key.endswith("_SBL_ONLY_PAIRS"):
        vs = set()
        for pr in val:
            if isinstance(pr, (list, tuple)) and len(pr) == 2 and all(isinstance(x, int) for x in pr):
                vs.add((pr[0], pr[1]))
                continue
            r = pr[0] if isinstance(pr, (list, tuple)) else (pr.get("verse") if isinstance(pr, dict) else pr)
            vs.add(k(r))
        fam[key[:-6]] = sorted(vs)
res["families"] = {n: [f(x) for x in v] for n, v in fam.items()}
res["family_pair_example"] = str(next(iter(csc["GROWTH_NOTICE_PAIRS"]), None))[:120]
starts = {p(s) for _, s, _, _ in PARENTS}
ends = {p(e) for _, _, e, _ in PARENTS}
res["family_vs_parents"] = {n: {"at_parent_start": [f(x) for x in v if x in starts],
                                "at_parent_end": [f(x) for x in v if x in ends]} for n, v in fam.items()}
res["DEVICE_NO_ONSET"] = csc.get("DEVICE_NO_ONSET")
res["family_role"] = csc.get("family_role")

# ---- 4. notices: sweep and slices
notice_pats = {"logos_euxanen": r"λογοσ .*ηυξανεν|ηυξανεν .*λογοσ", "prostith": r"\bπροσετ\w+",
               "plethyn": r"\bεπληθυν\w+", "ekklesiai_men_oun": r"\bαι μεν ουν εκκλησιαι|\bη μεν ουν εκκλησια",
               "arithmos": r"\bαριθμοσ\b", "kolytos": r"ακωλυτωσ"}
sweep = {}
for n, pat in notice_pats.items():
    sweep[n] = {"rp": [f(cv) for cv in ORDER if cv in RP and re.search(pat, sk(RP[cv]))],
                "sbl": [f(cv) for cv in sorted(SBL) if re.search(pat, sk(SBL[cv]))]}
res["notice_sweep"] = sweep
nv = ["2:41", "2:47", "4:4", "5:14", "6:7", "9:31", "11:21", "11:24", "12:24", "13:36", "16:5", "19:20", "28:30",
      "28:31"]
res["notice_slices"] = {v: {"rp": RP[p(v)][:150], "web": WEB[p(v)][:150]} for v in nv}

# ---- 5. protagonists per chapter
prot = {}
for c in range(1, 29):
    cnt = Counter()
    for cv in ORDER:
        if cv[0] != c:
            continue
        for t in toks(RP[cv]):
            if t.startswith("πετρ"):
                cnt["peter"] += 1
            elif t.startswith("παυλ"):
                cnt["paul"] += 1
            elif t.startswith("σαυλ") or t.startswith("σαουλ"):
                cnt["saul"] += 1
    prot[c] = dict(cnt)
res["protagonists"] = prot

# ---- 6. first-person plural sweep (RP), chapters 13-28
PRON = {"ημεισ", "ημων", "ημιν", "ημασ"}
fp = {}
for cv in ORDER:
    if cv[0] < 13:
        continue
    hits = [t for t in toks(RP[cv]) if t in PRON or (len(t) > 3 and (t.endswith("μεν") or t.endswith("μεθα")))]
    if hits:
        fp[f(cv)] = len(hits)
res["first_plural_rp"] = fp

# ---- 7. speech frames, interruptions, letters, links
pats = {
    "akousantes_de": r"\bακουσαντεσ δε\b", "eti_lalountos": r"\bετι λαλουντοσ\b",
    "lalounton_de": r"\bλαλουντων δε\b", "ekouon_de_autou": r"\bηκουον δε αυτου\b",
    "apologoumenou": r"\bαπολογουμενου\b", "tauta_eipon": r"\bταυτα ειπων\b", "touto_eipon": r"\bτουτο ειπων\b",
    "chairein": r"\bχαιρειν\b", "errosthe": r"\bερρωσθε\b|\bερρωσο\b",
    "podas_apostolon": r"παρα τουσ ποδασ των αποστολων", "diakoni": r"\bδιακονι\w*",
    "diasoth": r"\bδιασωθ\w*|\bδιασωθεντ\w*", "diasparentes": r"\bοι μεν ουν διασπαρεντεσ\b",
    "eschatou_ges": r"\bεσχατου τησ γησ\b", "ioudaia_samareia": r"\bιουδαια\w* και σαμαρει\w*",
    "egeneto_de_ego": r"^εγενετο δε\b", "kata_de_ton_kairon": r"\bκατ εκεινον δε τον καιρον|\bκατ εκεινον τον καιρον",
}
sw = {}
for n, pat in pats.items():
    sw[n] = {"rp": [f(cv) for cv in ORDER if re.search(pat, sk(RP[cv]))],
             "sbl": [f(cv) for cv in sorted(SBL) if re.search(pat, sk(SBL[cv]))]}
res["frame_sweep"] = sw

# ---- 8. zones and seam-text differences
def both(cv):
    return {"rp": RP.get(cv), "sbl": SBL.get(cv), "web": WEB.get(cv)}


raw_web = (A / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")
res["web_empty_lines"] = [ln for ln in raw_web if ln.strip() in ("[v] 37 [fn]", "[v] 34 [fn]", "[v] 7 [fn]")]
z = {}
z["8:36-38"] = {"rp_8_36_tail": tail(RP[(8, 36)], 6), "rp_8_38_head": head(RP[(8, 38)], 6),
                "rp_has_8_37": (8, 37) in RP, "sbl_has_8_37": (8, 37) in SBL, "web_has_8_37": (8, 37) in WEB}
z["15:33-35"] = {"rp_has": (15, 34) in RP, "sbl_has": (15, 34) in SBL, "web_has": (15, 34) in WEB,
                 "rp_15_33_tail": tail(RP[(15, 33)], 6), "rp_15_35_head": head(RP[(15, 35)], 5)}
z["19:40-41"] = {"rp_19_40_tail": tail(RP[(19, 40)], 6), "rp_19_41": RP[(19, 41)], "sbl_19_40_tail":
                 tail(SBL[(19, 40)], 8), "web_19_41": WEB[(19, 41)], "sbl_has_19_41": (19, 41) in SBL}
z["24:6-8"] = {"rp_24_6": RP[(24, 6)], "rp_24_7": RP[(24, 7)], "rp_24_8_head": head(RP[(24, 8)], 8),
               "sbl_24_6": SBL[(24, 6)], "sbl_24_8_head": head(SBL[(24, 8)], 8), "web_24_6": WEB[(24, 6)],
               "web_24_8_head": head(WEB[(24, 8)], 8), "sbl_has_24_7": (24, 7) in SBL}
z["28:29"] = {"rp": RP[(28, 29)], "web": WEB[(28, 29)], "sbl_has": (28, 29) in SBL,
              "sbl_28_28_tail": tail(SBL[(28, 28)], 5), "sbl_28_30_head": head(SBL[(28, 30)], 5)}
z["2:47/3:1"] = {"rp_2_47_tail": tail(RP[(2, 47)], 6), "rp_3_1_head": head(RP[(3, 1)], 6),
                 "sbl_2_47_tail": tail(SBL[(2, 47)], 6), "sbl_3_1_head": head(SBL[(3, 1)], 6)}
res["zones"] = z
res["rp_separate_note"] = PM["rp_separate_file"].get("note")
res["sbl_renumbered_entry"] = PM["sbl_renumbered"]


# ---- 9. crux verses: skeleton token differences RP vs SBL (multiset), bounded
def tokdiff(cv):
    a, b = Counter(toks(RP.get(cv, ""))), Counter(toks(SBL.get(cv, "")))
    return {"in_diff": cv in diffs, "sign_site": cv in signs,
            "rp_only": sorted((a - b).elements())[:10], "sbl_only": sorted((b - a).elements())[:10]}


cruxes = ["1:11", "2:38", "4:25", "7:14", "7:16", "7:43", "9:7", "22:9", "12:25", "13:33", "13:48", "15:17", "15:18",
          "15:20", "15:29", "21:25", "17:26", "19:2", "20:28", "26:28", "27:14", "28:16", "8:32", "8:33", "16:6",
          "16:7", "10:30", "2:47", "3:1"]
res["cruxes"] = {v: tokdiff(p(v)) for v in cruxes}

# ---- 10. WEB poetry (|q) lines per verse: translation formatting, measured for display only
qv = Counter()
ch = cur = None
for ln in raw_web:
    if ln.startswith("===== ACTS "):
        ch = int(ln.split()[2])
    elif ln.startswith("[v] "):
        cur = (ch, int(ln[4:].split(" ", 1)[0]))
    elif ln.startswith("|q") and cur:
        qv[cur] += 1
res["web_q_verses"] = [f(x) for x in sorted(qv)]

# ---- 11. citation formula verses and the verse after a quotation (RP heads)
cit = ["1:20", "2:16", "2:25", "2:34", "4:25", "7:42", "7:48", "8:32", "13:33", "13:34", "13:35", "13:40", "13:47",
       "15:15", "23:5", "28:25"]
res["citation_heads"] = {v: head(RP[p(v)], 7) for v in cit}
after = ["2:22", "2:29", "2:36", "4:27", "7:44", "7:51", "8:34", "13:36", "13:42", "13:48", "15:19", "28:28"]
res["resume_heads"] = {v: head(RP[p(v)], 6) for v in after}

# ---- 12. panel sizes and panel-closing notice follow-ups
res["panels"] = [{"id": i, "span": "%s-%s" % (s, e), "verses": IDX[p(e)] - IDX[p(s)] + 1} for i, s, e in PANELS]
res["after_notice_heads"] = {v: head(RP[p(v)], 6) for v in ["6:8", "9:32", "12:25", "13:1", "16:6", "19:21", "2:42",
                                                              "5:12", "5:17", "11:25", "11:22"]}

(OUT / "s03_out.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
for key in ("facts", "seam_marks", "notice_sweep", "protagonists", "frame_sweep", "zones", "cruxes", "panels",
            "family_pair_example", "DEVICE_NO_ONSET"):
    print("==", key, json.dumps(res[key], ensure_ascii=False))
print("== families", {n: len(v) for n, v in res["families"].items()})
print("== family_vs_parents", json.dumps(res["family_vs_parents"], ensure_ascii=False))
print("== first_plural_rp", " ".join("%s(%d)" % kv for kv in fp.items()))
print("== web_q_verses", " ".join(res["web_q_verses"]))
