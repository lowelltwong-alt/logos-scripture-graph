#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_matt.py (book_strategy_Matt.md §10: each convention "needs a
check with a must-fail fixture before the writers run").

  python -B _test_validate_writer_part_matt.py --validator PATH --book-dir SP/Matt --out SCRATCH_DIR

WRITE SITES (E-67): ONLY under --out: one fixture file per case, <part>__<case>.jsonl, and harness_results.json. Run
it with PYTHONDONTWRITEBYTECODE=1 (each validator child runs with -B). Per part W01..W12 it builds a baseline of
whole-parent rows (the §6 largest parents P10, P12, P43, P47 and P51 split once, at a verse outside cal_no_onset and
outside every antithesis pair and quotation extent) carrying the disclosures the strategy requires, and asserts GREEN;
then it applies one mutation per rule and asserts RED with the expected tag in a problem, beside a passing fixture per
arm. Every Greek and English string in a fixture is sliced from the Matthew witnesses by matt_lib; no Greek is typed
(the E-01 fixture reverses the letters of a sliced RP word). Exit 0 only if every case behaves.

Ported 2026-12-09 from Rom/writer_lanes/_test_validate_writer_part_rom.py (lane matt_writer_tooling_w0_a1,
claude-opus-5-5, grader_fallback (OW-25)). Romans' cases for its own arms (C2 question-with-answer, C4 catena, C6
doxology zone, C7 16:25, C10 seam grade, the thesis and benediction units, and the V1 class-boss cases) are gone with
those arms; every case below tests a Matthew §10 arm, a §6 unit rule, a field rule or a tiling rule.
"""
import argparse
import copy
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--validator", required=True)
ap.add_argument("--book-dir", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
BK = Path(a.book_dir)
OUT = Path(a.out)
plan = json.loads((BK / "strategy_plan_Matt.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(BK / "tools"))
sys.dont_write_bytecode = True
import matt_lib as R  # noqa: E402

W = R.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = R.load_pmarks()
cvk = lambda r: tuple(int(n) for n in r.split(".")[1:])  # noqa: E731
DIFF = {cvk(r) for r in PM["rp_sbl_differences"]}
SIGNS = {cvk(r) for r in PM["sbl_variant_sites"]}
CAL = {tuple(int(n) for n in x.split(":")) for x in plan["cal_no_onset"]["verses_web"]}
INV = json.loads((BK / "matt_device_inventory.json").read_text(encoding="utf-8"))
ATTR, ATTR_EN = INV["attribution"]["greek"], INV["attribution"]["english"]   # read from the inventory, never typed
FULFIL = {cvk(x) for x in INV["formulae"]["fulfilment_to_rhethen_any"]["verses_rp"]}
ZONES = set(R.SBL_ABSENT)
PSTART = {tuple(int(n) for n in x["start"].split(":")): x["id"] for x in plan["parents"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
PARTS = [p["id"] for p in plan["parts"]]
BOUNDS = ["%s/%s" % (plan["parts"][i]["end"], plan["parts"][i + 1]["start"]) for i in range(len(PARTS) - 1)]
UT = {"P01": "genealogy", "P68": "resurrection_scene", "P69": "commissioning"}
SPLIT_AT = {"P10": (5, 21), "P12": (7, 1), "P43": (20, 1), "P47": (22, 1), "P51": (23, 37)}   # §6 largest parents
assert not set(SPLIT_AT.values()) & CAL, "a baseline split verse is in cal_no_onset"
PLAIN_RAT = "Onset at the parent's opening signal at the head of %d:%d (EXTRACTED)."


def prev(x):
    return ORDER[POS[x] - 1]


def vrange(s, e):
    return ORDER[POS[s]:POS[e] + 1]


def notes_for(s, e, fulfil=True, zone=True, c5=True):
    vs = vrange(s, e)
    out = []
    sg = [x for x in vs if x in SIGNS]
    if sg:
        out.append("SBLGNT sign verses in this span: %s (EXTRACTED)." % ", ".join("%d:%d" % x for x in sg))
    if fulfil:
        for f in [x for x in vs if x in FULFIL and x != vs[0]]:
            out.append("The formula quotation at %d:%d stays with the narrative verse %d:%d (INFERRED)." % (f + prev(f)))
    if zone:
        for z in [x for x in vs if x in ZONES]:
            out.append("SBLGNT prints no such verse at %d:%d (EXTRACTED)." % z)
    if c5 and (23, 13) in vs and (23, 14) in vs:
        out.append("Both 23:13 and 23:14 are held; SBLGNT prints the shut-the-kingdom woe under the reference 23:13 "
                   "and prints no widows'-houses woe (EXTRACTED).")
    return " ".join(out)


def row(part, n, s, e, pid, ut, rat=None, seams=()):
    vs = vrange(s, e)
    rat = rat if rat is not None else PLAIN_RAT % s
    for z in [x for x in vs if x in ZONES]:
        rat += " %d:%d stays with the speech that holds it (INFERRED)." % z
    notes = notes_for(s, e)
    for sm in seams:
        rat += " The part boundary %s stands on the text signal at its head (INFERRED)." % sm
        notes = (notes + " RP pilcrow and WEB paragraph marks at the part boundary %s are disclosed from this side "
                 "(EXTRACTED)." % sm).strip()
    return {"decision_id": "%s-%03d" % (part, n), "book": "Matt", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Matt.%d.%d-Matt.%d.%d" % (*s, *e), "boundary_rationale": rat,
            "boundary_evidence_refs": ["rp:Matt.%d.%d (onset signal) (EXTRACTED)" % s],
            "strongest_rejected_alternative": "none recorded (INFERRED)",
            "literature_type_guess": "Gospel narrative", "confidence": "medium",
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
            "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
            "parent_collection": pid + " test", "unit_type": ut, "writer_part": part,
            "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "matt_writer_%s_test" % part,
            "observed_substrate_signals": [], "device_notes": notes, "language": "G"}


def specs(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    out = []
    for x in [y for y in plan["parents"] if y["id"] in p["parents"]]:
        s, e = tuple(int(n) for n in x["start"].split(":")), tuple(int(n) for n in x["end"].split(":"))
        ut = UT.get(x["id"], "narrative_scene")
        if x["id"] in SPLIT_AT:
            at = SPLIT_AT[x["id"]]
            out += [[s, prev(at), x["id"], ut, None], [at, e, x["id"], ut, None]]
        else:
            out.append([s, e, x["id"], ut, None])
    return out


def build(part, sp):
    i = PARTS.index(part)
    rows = []
    for n, (s, e, pid, ut, rat) in enumerate(sp, 1):
        seams = [BOUNDS[i - 1]] if n == 1 and i > 0 else []
        if n == len(sp) and i < len(PARTS) - 1:
            seams.append(BOUNDS[i])
        rows.append(row(part, n, s, e, pid, ut, rat, seams))
    return rows


def baseline(part):
    return build(part, specs(part))


def split(part, at, rat=None, ut=None, sp=None):
    """Split the spec holding verse `at` so that a new row opens at `at`, then rebuild every row."""
    sp = sp or specs(part)
    for i, (s, e, pid, u, r_) in enumerate(sp):
        if POS[s] < POS[at] <= POS[e]:
            sp[i:i + 1] = [[s, prev(at), pid, u, r_], [at, e, pid, ut or u, rat]]
            return build(part, sp)
    raise KeyError(at)


def merge_at(part, x):
    """Merge the spec holding x with the spec before it."""
    sp = specs(part)
    i = next(i for i, q in enumerate(sp) if POS[q[0]] <= POS[x] <= POS[q[1]])
    sp[i - 1][1] = sp[i][1]
    del sp[i]
    return build(part, sp)


def holding(rows, x):
    for r in rows:
        if x in R.expand_ref_token(r["span"]):
            return r
    raise KeyError(x)


def run(part, rows, name):
    f = OUT / ("%s__%s.jsonl" % (part, name))
    f.write_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", a.validator, str(f), "--part", part, "--book-dir", str(BK)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        res = json.loads(p.stdout)
        if not name.startswith("K1"):   # the fixtures' plain reasons are stock on purpose; only K12-K14's cases test those
            res["problems"] = [x for x in res["problems"] if not re.search(r"\(K1[234]\)", x)]
            res["verdict"] = "RED" if res["problems"] else "GREEN"
        return res
    except ValueError:
        return {"verdict": "CRASH", "problems": [p.stderr[-600:]], "warnings": []}


fails, results = [], []


def expect(part, rows, name, verdict, tag=None, wtag=None, nwtag=None):
    res = run(part, rows, name)
    ok = (res["verdict"] == verdict and (tag is None or any(tag in p for p in res["problems"]))
          and (wtag is None or any(wtag in w for w in res["warnings"]))
          and (nwtag is None or not any(nwtag in w for w in res["warnings"])))
    print(("PASS " if ok else "FAIL ") + "%s %s -> %s%s" % (part, name, res["verdict"],
                                                            "" if ok else "  " + json.dumps(res["problems"],
                                                                                            ensure_ascii=False)[:700]))
    results.append({"part": part, "case": name, "want": verdict, "tag": tag, "wtag": wtag, "nwtag": nwtag,
                    "got": res["verdict"], "ok": ok, "problems": len(res.get("problems", [])),
                    "warnings": len(res.get("warnings", []))})
    if not ok:
        fails.append((part, name))


def edit(part, fn):
    rows = baseline(part)
    out = fn(rows)
    return out if out is not None else rows


def upd(r, **kw):
    r.update(kw)


OUT.mkdir(parents=True, exist_ok=True)
for p in PARTS:
    expect(p, baseline(p), "baseline", "GREEN")

# C1 device onsets (must-fail sites from §10: a row starting at 26:1, or at 2:23)
expect("W10", split("W10", (26, 1)), "C1_row_opens_26_1", "RED", "(C1)")
expect("W01", split("W01", (2, 23)), "C1_row_opens_2_23", "RED", "(C1)")
expect("W06", merge_at("W06", (16, 21)), "C1_turning_point_inside_row", "RED", "(C1)")
assert (2, 19) not in CAL
expect("W01", split("W01", (2, 19)), "C1_split_off_cal_ok", "GREEN")
expect("W06", baseline("W06"), "C1_turning_point_opens_ok", "GREEN")
# C2 voice extent (must-fail from §10: a rationale that says the WEB quotation closes at 5:48)
expect("W02", edit("W02", lambda r: upd(holding(r, (5, 48)), boundary_rationale=PLAIN_RAT % (5, 21)
                                        + " The WEB quotation closes at 5:48 (EXTRACTED).")),
       "C2_web_quotation_closes_5_48", "RED", "(C2)")
expect("W02", edit("W02", lambda r: upd(holding(r, (5, 48)), boundary_rationale=PLAIN_RAT % (5, 21)
                                        + " The red-letter markup ends at 5:48 (EXTRACTED).")),
       "C2_red_letter", "RED", "(C2)")
x2 = next(x for x in vrange((5, 21), (5, 48)) if x not in DIFF)
g2 = " ".join(RP[x2].split()[:2]).strip(" ,.·;")
assert g2 in RP[x2], g2
expect("W02", edit("W02", lambda r: upd(holding(r, (5, 48)), boundary_rationale=PLAIN_RAT % (5, 21) + " The speech verb "
                                        + g2 + " opens the turn, whatever the closing quote shows (INFERRED).",
                                        device_notes=holding(r, (5, 48))["device_notes"] + " " + ATTR)),
       "C2_greek_speech_signal_ok", "GREEN")
# C3 formula-quotation extent (must-fail from §10: a row 12:17-12:21)
expect("W04", split("W04", (12, 17)), "C3_row_12_17_12_21", "RED", "(C3)")
expect("W04", split("W04", (12, 19)), "C3_opens_inside_quotation_12_19", "RED", "(C3)")
expect("W03", edit("W03", lambda r: upd(holding(r, (8, 17)), device_notes=notes_for((8, 1), (8, 17), fulfil=False)
                                        + " RP pilcrow and WEB paragraph marks at the part boundary %s are disclosed "
                                        "from this side (EXTRACTED)." % BOUNDS[1])),
       "C3_narrative_not_named", "RED", "(C3)")
expect("W03", baseline("W03"), "C3_formula_with_narrative_ok", "GREEN")
# C4 SBLGNT-absent verses (must-fail from §10: an SBLGNT token on 18:11; a row holding 17:21 with no disclosure)
expect("W07", edit("W07", lambda r: holding(r, (18, 11))["boundary_evidence_refs"].append("sbl:Matt.18.11 (EXTRACTED)")),
       "C4_sbl_token_18_11", "RED", "(C4)")
expect("W09", edit("W09", lambda r: holding(r, (23, 14))["boundary_evidence_refs"].append("sbl:Matt.23.14 (EXTRACTED)")),
       "C4_sbl_token_23_14", "RED", "(C4)")
expect("W07", edit("W07", lambda r: upd(holding(r, (17, 21)), device_notes=notes_for((17, 14), (17, 27), zone=False))),
       "C4_17_21_no_disclosure", "RED", "(C4)")
expect("W07", edit("W07", lambda r: upd(holding(r, (17, 21)), boundary_rationale=PLAIN_RAT % (17, 14))),
       "C4_17_21_no_speech_signal", "RED", "(C4)")
expect("W07", baseline("W07"), "C4_17_21_and_18_11_ok", "GREEN")
expect("W09", baseline("W09"), "C4_23_14_ok", "GREEN")
# C5 23:13 displacement (must-fail from §10: a row 23:13-23:13; SBLGNT 23:13 presented as a variant of RP 23:13)
expect("W09", split("W09", (23, 14)), "C5_row_23_13_alone", "RED", "(C5)")
expect("W09", edit("W09", lambda r: upd(holding(r, (23, 13)), device_notes=holding(r, (23, 13))["device_notes"]
                                        + " SBLGNT reads a variant of RP 23:13 (sbl:Matt.23.13) (EXTRACTED).")),
       "C5_variant_presentation", "RED", "(C5)")
expect("W09", edit("W09", lambda r: upd(holding(r, (23, 13)), device_notes=notes_for((23, 13), (23, 36), c5=False))),
       "C5_no_displacement_statement", "RED", "(C5)")
expect("W09", baseline("W09"), "C5_23_13_14_ok", "GREEN")
# C6 witness-pair duties (must-fail from §10: a 6:13 row quoting the RP doxology with no disclosure)
expect("W01", edit("W01", lambda r: upd(r[0], device_notes="")), "C6a_sign_verse_unlisted", "RED", "rule 3a")
w613 = RP[(6, 13)].split()
dox = " ".join(w613[-7:-1]).strip(" ,.·;")          # the RP doxology words before the closing Amen
assert dox in RP[(6, 13)] and R.skeleton(dox) not in R.skeleton(SBL[(6, 13)]) and (6, 13) in DIFF, dox
DOX_NOTE = " The RP close of 6:13 reads “%s” (rp:Matt.6.13) (EXTRACTED). %s" % (dox, ATTR)
expect("W02", edit("W02", lambda r: upd(holding(r, (6, 13)), device_notes=holding(r, (6, 13))["device_notes"] + DOX_NOTE)),
       "C6b_6_13_doxology_undisclosed", "RED", "(C6, rule 3b)")
expect("W02", edit("W02", lambda r: (upd(holding(r, (6, 13)), device_notes=holding(r, (6, 13))["device_notes"] + DOX_NOTE),
                                     holding(r, (6, 13))["boundary_evidence_refs"].append(
                                         "sbl:Matt.6.13 (SBLGNT ends the verse at the last petition) (EXTRACTED)"))[0]),
       "C6b_6_13_doxology_disclosed_ok", "GREEN")
# C7 discourse closures (must-fail from §10: a row 26:1-26:5)
sp7 = specs("W10")
i58 = next(i for i, q in enumerate(sp7) if q[2] == "P58")
sp7[i58:i58 + 2] = [[sp7[i58][0], (25, 46), "P58", "narrative_scene", None], [(26, 1), (26, 5), "P58", "narrative_scene",
                                                                               None],
                    [(26, 6), sp7[i58 + 1][1], "P59", "narrative_scene", None]]
expect("W10", build("W10", sp7), "C7_row_26_1_26_5", "RED", "(C7)")
expect("W02", split("W02", (7, 29)), "C7_closure_cut_7_28", "RED", "(C7)")
expect("W02", split("W02", (7, 24), ut="discourse_closure"), "C7_closure_row_typed_ok", "GREEN")
# C8 synoptic metadata (must-fail from §10: a rationale that cites a Markan verse as support for a seam)
expect("W03", edit("W03", lambda r: upd(r[1], boundary_rationale=r[1]["boundary_rationale"]
                                        + " The Markan order at Mark 4:35 supports the seam (INFERRED).")),
       "C8_markan_verse_in_rationale", "RED", "(C8)")
expect("W03", edit("W03", lambda r: r[1]["boundary_evidence_refs"].append("Luke.8.22 (parallel) (EXTRACTED)")),
       "C8_luke_ref_in_refs", "RED", "(C8)")
expect("W03", edit("W03", lambda r: upd(r[1], device_notes=(r[1]["device_notes"] + " A counterpart in Mark exists; it is "
                                                            "metadata only (REPORTED).").strip())),
       "C8_counterpart_in_device_notes_ok", "GREEN")
# C9 unquoted run (must-fail from §10: four RP words copied into a rationale without quotation and attribution)
assert (1, 1) not in DIFF
g4 = " ".join(RP[(1, 1)].split()[:4]).strip(" ,.·;")
g6 = " ".join(RP[(1, 1)].split()[:6]).strip(" ,.·;")
alt = R.strip_accents(g6)
typed = RP[(1, 1)].split()[0].strip(" ,.·;")[::-1]
assert g4 in RP[(1, 1)] and g6 in RP[(1, 1)] and alt != g6 and typed not in RP[(1, 1)], (g4, alt, typed)
N0 = baseline("W01")[0]["device_notes"]
R0 = baseline("W01")[0]["boundary_rationale"]
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale=R0 + " The heading reads " + g4 + " (EXTRACTED).")),
       "C9_four_rp_words_unquoted", "RED", "(C9)")
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale=R0 + " The heading reads " + g4 + " (EXTRACTED).",
                                        device_notes=N0 + " " + ATTR)),
       "C9_four_rp_words_unquoted_attributed", "RED", "(C9)")
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale=R0 + " The heading reads “" + g4
                                        + "” (rp:Matt.1.1) (EXTRACTED).", device_notes=N0 + " " + ATTR)),
       "C9_four_rp_words_quoted_ok", "GREEN")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " " + alt + " (EXTRACTED). " + ATTR)),
       "C9_greek_not_byte_exact", "RED", "(C9)")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " " + typed + " (EXTRACTED). " + ATTR)),
       "E01_not_in_witness", "RED", "E-01")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " “" + g4 + "” (EXTRACTED).")),
       "A1_greek_without_attribution", "RED", "(A-1)")
ew = re.findall(r"[A-Za-z']+", R.norm_english(WEB[(1, 1)]))
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " The verse names " + " ".join(ew[1:7]) + " (INFERRED).")),
       "C9_six_web_words_unquoted", "RED", "(C9)")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " The verse names " + " ".join(ew[1:6]) + " (INFERRED).")),
       "C9_five_web_words_ok", "GREEN")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0 + " The verse names “" + " ".join(ew[1:7])
                                        + "” (web:Matt.1.1) (EXTRACTED).")),
       "C9_six_web_words_quoted_ok", "GREEN")
# C10 tier words (must-fail from §10: a rationale with no tier word)
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale="Onset at the book start.")), "C10_rationale_untiered",
       "RED", "(C10)")
expect("W01", edit("W01", lambda r: upd(r[0], strongest_rejected_alternative="none")), "C10_alternative_untiered",
       "RED", "(C10)")
expect("W01", edit("W01", lambda r: upd(r[0], boundary_evidence_refs=["rp:Matt.1.1 (onset signal)"])),
       "C10_refs_untiered", "RED", "(C10)")
expect("W01", edit("W01", lambda r: upd(r[0], device_notes=N0.replace(" (EXTRACTED)", ""))), "C10_device_notes_untiered",
       "RED", "(C10)")
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale="Onset at the book start (MEASURED: _s03_facts.py).")),
       "C10_tier_with_source_ok", "GREEN", nwtag="C10-MEASURED-SCRIPT")
expect("W01", edit("W01", lambda r: upd(r[0], boundary_rationale="Onset at the book start (MEASURED).")),
       "C10_measured_without_script_warn", "GREEN", wtag="C10-MEASURED-SCRIPT")
# C11 reception neutrality (must-fail from §10: a rationale calling one reading of 16:18 the correct one)
expect("W06", edit("W06", lambda r: upd(holding(r, (16, 18)), boundary_rationale=holding(r, (16, 18))["boundary_rationale"]
                                        + " One reading of 16:18 is the correct one (INFERRED).")),
       "C11_correct_one_16_18", "RED", "(C11)")
expect("W06", edit("W06", lambda r: upd(holding(r, (16, 18)), boundary_rationale=holding(r, (16, 18))["boundary_rationale"]
                                        + " This is the correct reading of 16:18 (INFERRED).")),
       "C11_correct_reading_literal", "RED", "(C11)")
expect("W06", edit("W06", lambda r: upd(holding(r, (16, 18)), device_notes=(holding(r, (16, 18))["device_notes"]
                                        + " Readings of 16:18 are divided; each is attributed to its tradition, and no "
                                        "reception source is staged (UNAVAILABLE).").strip())),
       "C11_attributed_ok", "GREEN", nwtag="C11-ATTRIBUTION")
expect("W06", baseline("W06"), "C11_unattributed_warn", "GREEN", wtag="C11-ATTRIBUTION")
# C12 seam pairs (must-fail from §10: a first row of W03 naming a different seam than the last row of W02)
expect("W03", edit("W03", lambda r: upd(r[0], boundary_rationale=r[0]["boundary_rationale"].replace(BOUNDS[1], "8:1/8:2"))),
       "C12_w03_first_row_other_seam", "RED", "(C12)")
expect("W02", edit("W02", lambda r: upd(r[-1], boundary_rationale=PLAIN_RAT % (7, 13))), "C12_w02_last_row_no_seam",
       "RED", "(C12)")
expect("W03", edit("W03", lambda r: upd(r[0], device_notes=notes_for((8, 1), (8, 17)))), "C12_no_mark_disclosure",
       "RED", "(C12)")
expect("W03", edit("W03", lambda r: upd(r[0], boundary_rationale=PLAIN_RAT % (8, 1) + " The part boundary %s is held "
                                        "here (INFERRED)." % BOUNDS[1])),
       "C12_no_text_signal_warn", "GREEN", wtag="states no text signal")
expect("W02", baseline("W02"), "C12_w02_last_row_ok", "GREEN")
# §6 unit types and granularity
expect("W01", edit("W01", lambda r: upd(holding(r, (2, 1)), unit_type="genealogy")), "unit_genealogy_outside", "RED",
       "(§6)")
expect("W10", edit("W10", lambda r: upd(holding(r, (25, 1)), unit_type="passion_scene")), "unit_passion_outside", "RED",
       "(§6)")
expect("W12", baseline("W12"), "unit_resurrection_and_commissioning_ok", "GREEN")
expect("W02", edit("W02", lambda r: upd(r[0], unit_type="discourse_closure")), "unit_discourse_closure_wrong", "RED",
       "discourse_closure row")
expect("W02", edit("W02", lambda r: upd(r[0], unit_type="diatribe_exchange")), "unit_type_romans", "RED",
       "closed vocabulary")
expect("W02", merge_at("W02", (5, 21)), "unit_under_split_P10", "RED", "under-split")
expect("W09", merge_at("W09", (23, 37)), "unit_under_split_P51", "RED", "under-split")
expect("W02", split("W02", (5, 22)), "unit_antithesis_split", "RED", "antithesis")
assert (9, 2) not in CAL
expect("W03", split("W03", (9, 2)), "unit_one_verse_warn", "GREEN", wtag="one-verse row")
sp6 = specs("W02")
for at in [(5, 4), (5, 5), (5, 6)]:
    rows_b = split("W02", at, sp=sp6)
expect("W02", rows_b, "unit_beatitudes_oversplit_warn", "GREEN", wtag="beatitude")
# schema
expect("W02", edit("W02", lambda r: (r[0].pop("device_notes"), None)[1]), "field_missing", "RED", "missing fields")
expect("W02", edit("W02", lambda r: upd(r[0], chunk_id="x")), "field_extra", "RED", "fields outside")
expect("W02", edit("W02", lambda r: upd(r[0], confidence="certain")), "field_confidence", "RED", "closed 4")
expect("W02", edit("W02", lambda r: upd(r[0], language="H")), "field_language", "RED", "language")
expect("W02", edit("W02", lambda r: upd(r[0], book="Rom")), "field_book", "RED", "book is")
expect("W02", edit("W02", lambda r: upd(r[0], model_id="M7_sol")), "field_model_id", "RED", "model_id is")
expect("W02", edit("W02", lambda r: upd(r[0], review_status="approved")), "field_review_status", "RED", "review_status is")
expect("W02", edit("W02", lambda r: upd(r[0], writer_part="W03")), "field_writer_part", "RED", "writer_part is")
expect("W02", edit("W02", lambda r: upd(r[0], non_authorizing=False)), "field_non_authorizing", "RED", "non_authorizing is")
expect("W02", edit("W02", lambda r: upd(r[0], decision_id="W02-009")), "field_decision_id", "RED", "decision_id is")
expect("W02", edit("W02", lambda r: upd(r[0], chunk_index_in_book=7)), "field_chunk_index", "RED", "chunk_index_in_book is")
# structure
expect("W02", edit("W02", lambda r: (r.pop(), None)[1]), "tiling_gap", "RED", "TILING GAP")
expect("W02", edit("W02", lambda r: (r.pop(), None)[1]), "tiling_gap_check_tiling", "RED", "check_tiling.py")
expect("W02", edit("W02", lambda r: upd(r[1], span="Matt.5.16-" + r[1]["span"].split("-")[1])), "tiling_overlap", "RED",
       "overlap")
expect("W02", edit("W02", lambda r: upd(r[-1], span=r[-1]["span"].split("-")[0] + "-Matt.8.1")), "tiling_overrun", "RED",
       "TILING OVERRUN")
expect("W02", edit("W02", lambda r: upd(r[0], span="Matt.5.1-Matt.5.20")), "straddle", "RED", "straddles")
expect("W02", edit("W02", lambda r: upd(r[0], parent_collection="P11 wrong")), "parent_collection", "RED",
       "parent_collection")
expect("W02", edit("W02", lambda r: (r.insert(0, r.pop(1)), None)[1]), "rows_out_of_order", "RED", "span order")
expect("W02", edit("W02", lambda r: upd(r[0], device_notes=r[0]["device_notes"] + " oshb:Gen.1.1")), "foreign_token",
       "RED", "oshb")
expect("W02", edit("W02", lambda r: upd(r[0], device_notes=r[0]["device_notes"] + " " + chr(0x05D0))), "hebrew_char",
       "RED", "Hebrew")
# K12, K13, K14 (Lowell's order on real reasons, 2026-12-14; ported from Luke): the rows here get real reasons first
def real(rows):
    """Give every row a rival verse, a reason of its own, and two or more WEB words of the verse before it."""
    for r in rows:
        m = re.match(r"Matt\.(\d+)\.(\d+)-", r["span"])
        s = (int(m[1]), int(m[2]))
        n = chr(97 + s[0] % 26) + chr(97 + s[1] % 26) + chr(97 + s[1] // 26)
        r["strongest_rejected_alternative"] = "A close at %d:%d, with the %s matter, was weighed and lost (INFERRED)." % (s + (n,))
        if s != (1, 1):
            q = " ".join(re.findall(r"[A-Za-z]+", WEB[prev(s)])[:2])
            r["boundary_rationale"] += ' The unit before holds "%s", and then the %s matter opens (INFERRED).' % (q, n)
    return rows


def add(r, t, f="boundary_rationale"):
    r[f] = (str(r.get(f) or "") + " " + t).strip()


SAME = "The crowd leaves and a new speaker enters the house (INFERRED)."
K = "W05"
expect(K, real(baseline(K)), "K1x_real_reasons_keep_every_other_check", "GREEN")
for f_, t_ in (("no_verse", "An earlier close was weighed and lost, since the scene runs on (INFERRED)."),
               ("none_recorded", "none recorded (INFERRED)")):
    expect(K, edit(K, lambda r: upd(real(r)[0], strongest_rejected_alternative=t_)), "K12_rival_" + f_, "RED", "(K12)")
expect(K, edit(K, lambda r: [add(x, SAME) for x in real(r)[:2]] and None), "K13_same_sentence_two_rows", "RED", "(K13)")
expect(K, edit(K, lambda r: (add(real(r)[0], SAME), add(r[1], SAME.upper().replace("INFERRED", "EXTRACTED"),
                                                        "strongest_rejected_alternative")) and None),
       "K13_other_case_tier_and_field", "RED", "(K13)")
expect(K, edit(K, lambda r: add(real(r)[0], SAME)), "K13_sentence_in_one_row_ok", "GREEN")
expect(K, edit(K, lambda r: [add(x, "The crowd of %s:%s leaves and a new speaker enters (INFERRED)." % tuple(
    re.match(r"Matt\.(\d+)\.(\d+)-", x["span"]).groups())) for x in real(r)[:2]] and None),
       "K13_only_verse_numbers_changed_warns", "GREEN", wtag="K13-FRAME")
rows_ = real(baseline(K))
rows_[1]["boundary_rationale"] = re.sub(r'holds "[^"]*"', "holds its own close", rows_[1]["boundary_rationale"])
expect(K, rows_, "K14_seam_not_quoted", "RED", "(K14)")
expect("W01", real(baseline("W01")), "K14_first_unit_of_the_book_excepted", "GREEN")

(OUT / "harness_results.json").write_bytes(json.dumps({"cases": len(results), "failed": len(fails),
                                                       "results": results}, ensure_ascii=False,
                                                      indent=1).encode("utf-8"))
print("CASES %d FAILED %d %s" % (len(results), len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
