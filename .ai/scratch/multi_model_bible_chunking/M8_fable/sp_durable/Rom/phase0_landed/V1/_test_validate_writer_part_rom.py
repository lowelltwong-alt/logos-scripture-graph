#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_rom.py (book_strategy_Rom.md §10: each convention "must be
installed and shown to fail on its must-fail case before the writers run").

  python -B _test_validate_writer_part_rom.py --validator PATH --book-dir SP/Rom --out SCRATCH_DIR

WRITE SITES (E-67): ONLY under --out: one fixture file per case, <part>__<case>.jsonl, and harness_results.json. Run
it with PYTHONDONTWRITEBYTECODE=1 (each validator child runs with -B). Per part W1..W9 it builds a baseline of
whole-parent rows (P20 and P21 split once, as §6 requires) carrying the disclosures the strategy requires and asserts
GREEN; then it applies one mutation per rule and asserts RED with the expected tag in a problem, beside a passing
fixture per arm. Every Greek and English string in a fixture is sliced from the Romans witnesses by rom_lib; no Greek
is typed (the E-01 fixture reverses the letters of a sliced RP word). Exit 0 only if every case behaves.

V1 (2026-12-09, attempt rom_review_tooling_v1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)) extends this harness for
the validator's V1 arms, which implement the class boss TB's rulings (claude-fable-5-2; Rom/review/landed/
ruling_TB_BOOK.json, classes C1, S6, T, R and A; N is not implemented, so it has no case). expect() gains nwtag (a
warning text that must be ABSENT). Old cases changed, each with its reason:
  - baseline: a row opening at a cal_no_onset verse that is a plan parent start now carries the C1-R1 declared form
    (DECL_RAT: the parent id, "plan", "seam", "no listed closure") instead of CLOSE_RAT, because TB's C1 (2) judges such
    a row on the declared form only, and CLOSE_RAT claims closures the ruling forbids a row to claim when absent;
    P38 is split at 16:20 with a one-verse benediction row, because TB's S6-e makes a closing_appeal row holding 16:20
    a problem (section 7's expected 16:20 row);
  - C1_closure_named_ok: split at 11:7, not 11:2, because the 11:2 split leaves a one-verse argument row at 11:1 that
    TB's S6-c now makes a problem; 11:7 is asserted on cal_no_onset, in W6 and no parent start;
  - C3_balanced_quotation_ok, C5_3_28_sbl_token_ok and C5_3_28_sbl_reads_ok: the rationale they write is prefixed with
    the declared form of the row's own parent start (decl()), because the rows they edit open at a cal_no_onset parent
    start and would otherwise fail C1 (2), which is not what these cases test.
New cases (V1_*): one must-fail case per new problem check (C1 negated closure list, C1 parent start without the
declared form, C1-R5, C1-ROW-NO-CLOSURE refused at high confidence, S6-C, S6-E, R-5, A-1 short line and A-1 twice) and
one case per new WARNING (C1-PLAN-SEAM, C1-ROW-NO-CLOSURE, C8-READING-TIER, R-1, S6-F), each beside a passing case.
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
plan = json.loads((BK / "strategy_plan_Rom.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(BK / "tools"))
sys.dont_write_bytecode = True
import rom_lib as R  # noqa: E402

W = R.load_witnesses()
RP, WEB = W["rp"], W["web"]
PM = R.load_pmarks()
DIFF = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_sbl_differences"]}
SIGNS = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["sbl_variant_sites"]}
CAL = {tuple(int(n) for n in x.split(":")) for x in plan["cal_no_onset"]["verses_web"]}
ATTR_ALL = json.loads((BK / "rom_device_inventory.json").read_text(encoding="utf-8"))["attribution"]
ATTR, ATTR_EN = ATTR_ALL["greek"], ATTR_ALL["english"]          # V1: both lines read from the inventory, never typed
PSTART = {tuple(int(n) for n in x["start"].split(":")): x["id"] for x in plan["parents"]}   # V1: parent starts
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
UT = {"P01": "prescript", "P02": "thanksgiving", "P19": "personal_statement", "P25": "doxology",
      "P27": "maxim_series", "P32": "doxology", "P34": "apostolic_statement", "P35": "travel_notice",
      "P36": "commendation", "P37": "greeting_list", "P38": "closing_appeal", "P39": "greeting_list"}
SPLIT_AT = {"P20": (9, 14), "P21": (10, 1), "P38": (16, 20)}   # §6: a single-row reading of 9:6-29 or 9:30-10:21 is a defect; V1: S6-e
BASE_UT = {(16, 20): "benediction"}               # V1 (TB S6-e): 16:20 is its own benediction row
CLOSE_RAT = ("Onset at the head of the verse; the row before closes on a doxology, amen, benediction, citation end, "
             "me genoito answer or addressee change (INFERRED).")
PLAIN_RAT = "Onset at the parent's opening signal (EXTRACTED)."
DECL_RAT = ("Onset at the plan's parent seam of %s, a hard row boundary by section 8 rule 1 (EXTRACTED); no listed "
            "closure stands in the verse before (INFERRED).")   # V1: TB C1-R1, the declared form at a parent start


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def vrange(s, e):
    return ORDER[ORDER.index(s):ORDER.index(e) + 1]


def sign_note(s, e):
    vs = [x for x in vrange(s, e) if x in SIGNS]
    return ("SBLGNT sign verses in this span: %s (EXTRACTED)." % ", ".join("%d:%d" % x for x in vs)) if vs else ""


def row(part, n, s, e, pid, ut="argument", rat=None, refs=None, notes=None):
    if rat is None:
        rat = (DECL_RAT % PSTART[s]) if (s in CAL and s in PSTART) else (CLOSE_RAT if s in CAL else PLAIN_RAT)
    if refs is None:
        refs = ["rp:Rom.%d.%d (onset signal) (EXTRACTED)" % s]
        if s in DIFF:
            refs.append("sbl:Rom.%d.%d (SBLGNT reading disclosed) (EXTRACTED)" % s)
    if notes is None:
        notes = sign_note(s, e)
        if (14, 24) <= s and e <= (14, 26):
            notes = (notes + " SBLGNT prints no such verse at this place (EXTRACTED).").strip()
    return {"decision_id": "%s-%03d" % (part, n), "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Rom.%d.%d-Rom.%d.%d" % (*s, *e), "boundary_rationale": rat,
            "boundary_evidence_refs": refs, "strongest_rejected_alternative": "none recorded (INFERRED)",
            "literature_type_guess": "Pauline letter", "confidence": "medium",
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
            "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
            "parent_collection": pid + " test", "unit_type": ut, "writer_part": part,
            "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "rom_writer_%s_test" % part,
            "observed_substrate_signals": [], "device_notes": notes, "language": "G"}


def baseline(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    spans = []
    for x in [y for y in plan["parents"] if y["id"] in p["parents"]]:
        s, e = cv(x["start"]), cv(x["end"])
        if x["id"] in SPLIT_AT:
            at = SPLIT_AT[x["id"]]
            prev = ORDER[ORDER.index(at) - 1]
            spans += [(s, prev, x["id"]), (at, e, x["id"])]
        else:
            spans.append((s, e, x["id"]))
    return [row(part, n, s, e, pid, BASE_UT.get(s, UT.get(pid, "argument"))) for n, (s, e, pid) in enumerate(spans, 1)]


def decl(r):
    """V1: the declared form for a row opening at a cal_no_onset parent start, else nothing."""
    s = ends(r)[0]
    return (DECL_RAT % PSTART[s] + " ") if (s in CAL and s in PSTART) else ""


def renumber(rows, part):
    for n, r in enumerate(rows, 1):
        r["decision_id"] = r["writer_decision_id"] = "%s-%03d" % (part, n)
        r["chunk_index_in_book"] = n
    return rows


def ends(r):
    s = tuple(int(x) for x in r["span"].split("-")[0].split(".")[1:])
    e = tuple(int(x) for x in r["span"].split("-")[1].split(".")[1:])
    return s, e


def split(rows, part, at, rat=None, ut=None):
    """Split the row holding verse `at` so that a new row opens at `at`."""
    out = []
    for r in rows:
        s, e = ends(r)
        if ORDER.index(s) < ORDER.index(at) <= ORDER.index(e):
            prev = ORDER[ORDER.index(at) - 1]
            r1, r2 = copy.deepcopy(r), copy.deepcopy(r)
            r1["span"] = "Rom.%d.%d-Rom.%d.%d" % (*s, *prev)
            r2["span"] = "Rom.%d.%d-Rom.%d.%d" % (*at, *e)
            r2["boundary_rationale"] = rat if rat is not None else (CLOSE_RAT if at in CAL else PLAIN_RAT)
            if ut is not None:
                r2["unit_type"] = ut
            out += [r1, r2]
        else:
            out.append(r)
    return renumber(out, part)


def holding(rows, x):
    for r in rows:
        if x in R.expand_ref_token(r["span"]):
            return r
    raise KeyError(x)


def merge_at(rows, part, x):
    """Merge the row holding x with the row before it."""
    i = rows.index(holding(rows, x))
    rows[i - 1]["span"] = rows[i - 1]["span"].split("-")[0] + "-" + rows[i]["span"].split("-")[1]
    del rows[i]
    return renumber(rows, part)


def run(part, rows, name):
    f = OUT / ("%s__%s.jsonl" % (part, name))
    f.write_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", a.validator, str(f), "--part", part, "--book-dir", str(BK)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"verdict": "CRASH", "problems": [p.stderr[-600:]], "warnings": []}


fails, results = [], []


def expect(part, rows, name, verdict, tag=None, wtag=None, nwtag=None):
    res = run(part, rows, name)
    ok = (res["verdict"] == verdict and (tag is None or any(tag in p for p in res["problems"]))
          and (wtag is None or any(wtag in w for w in res["warnings"]))
          and (nwtag is None or not any(nwtag in w for w in res["warnings"])))   # V1: nwtag must be absent
    print(("PASS " if ok else "FAIL ") + "%s %s -> %s%s" % (part, name, res["verdict"],
                                                            "" if ok else "  " + json.dumps(res["problems"],
                                                                                            ensure_ascii=False)[:700]))
    results.append({"part": part, "case": name, "want": verdict, "tag": tag, "wtag": wtag, "got": res["verdict"],
                    "ok": ok, "problems": len(res.get("problems", [])), "warnings": len(res.get("warnings", []))})
    if not ok:
        fails.append((part, name))


def edit(part, fn):
    rows = baseline(part)
    out = fn(rows)
    return out if out is not None else rows


def upd(r, **kw):
    r.update(kw)


OUT.mkdir(parents=True, exist_ok=True)
for p in ["W%d" % i for i in range(1, 10)]:
    expect(p, baseline(p), "baseline", "GREEN", wtag="C2-PLAN-CONFLICT" if p == "W2" else None)

# C1 device onset
expect("W5", edit("W5", lambda r: upd(holding(r, (9, 14)), boundary_rationale="The question opens the row (EXTRACTED).")),
       "C1_9_14_question_only", "RED", "(C1")
expect("W6", edit("W6", lambda r: split(r, "W6", (11, 2), rat="The question opens the row (EXTRACTED).")),
       "C1_11_2_question_only", "RED", "(C1")
assert (11, 7) in CAL and (11, 7) not in PSTART, "V1 fixture site 11:7 moved"   # V1: 11:2 left a one-verse 11:1 row (S6-c)
expect("W6", edit("W6", lambda r: split(r, "W6", (11, 7), rat="The me genoito answer completes the row before (INFERRED).")),
       "C1_closure_named_ok", "GREEN")
# C2 question-with-answer
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 2))), "C2_row_ends_6_1", "RED", "(C2")
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 4))), "C2_row_ends_3_3_sweep_list", "RED", "(C2")
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 3))), "C2_row_ends_6_2_ok", "GREEN")
# C3 voice extent
expect("W2", edit("W2", lambda r: upd(r[1], boundary_rationale="The WEB closing quotation mark ends the speech (EXTRACTED).")),
       "C3_quote_mark_words", "RED", "(C3")
expect("W2", edit("W2", lambda r: r[1]["boundary_evidence_refs"].append("web:Rom.3.1 (WEB paragraph start) (EXTRACTED)")),
       "C3_web_paragraph", "RED", "(C3")
expect("W2", edit("W2", lambda r: upd(r[1], boundary_rationale="The seam falls at the ” that closes the speech (INFERRED).")),
       "C3_lone_curly_mark", "RED", "(C3")
expect("W2", edit("W2", lambda r: upd(r[1], boundary_rationale=decl(r[1]) + CLOSE_RAT + " Onset at “the interlocutor's summary” of the charge (INFERRED).")),
       "C3_balanced_quotation_ok", "GREEN")
# C4 catena with frame
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 13))), "C4_seam_3_12_3_13", "RED", "(C4")
expect("W8", edit("W8", lambda r: split(r, "W8", (15, 11))), "C4_seam_15_10_15_11", "RED", "(C4")
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 13), rat="Here the argument's voice resumes (INFERRED).")),
       "C4_resumption_named_ok", "GREEN")
# C5 witness-difference disclosure
assert (3, 28) in DIFF and (1, 1) in SIGNS, "fixture sites moved"
C5_RAT = "The row before closes on a citation end; the inferential connective at 3:28 concludes the argument (INFERRED)."
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 28)), boundary_rationale=C5_RAT)), "C5_3_28_undisclosed", "RED", "(C5")
expect("W2", edit("W2", lambda r: (upd(holding(r, (3, 28)), boundary_rationale=decl(holding(r, (3, 28))) + C5_RAT),
                                   holding(r, (3, 28))["boundary_evidence_refs"].append(
                                       "sbl:Rom.3.28 (SBLGNT reads another connective) (EXTRACTED)"))[0]),
       "C5_3_28_sbl_token_ok", "GREEN")
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 28)), boundary_rationale=decl(holding(r, (3, 28))) + C5_RAT[:-1]
                                      + "; SBLGNT reads another connective at 3:28 (EXTRACTED).")), "C5_3_28_sbl_reads_ok", "GREEN")
g28 = " ".join(RP[(3, 28)].split()[:3])               # three RP words of 3:28 whose skeleton SBLGNT lacks
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 28)), boundary_rationale=g28 + " concludes after a citation end (EXTRACTED).",
                                      device_notes=holding(r, (3, 28))["device_notes"] + " " + ATTR)),
       "C5_rp_run_undisclosed", "RED", "(C5")
expect("W1", edit("W1", lambda r: upd(holding(r, (1, 19)), device_notes="")), "C5b_sign_verse_unlisted", "RED", "rule 3a")
# C6 doxology zone
expect("W8", edit("W8", lambda r: (upd(holding(r, (14, 23)), span="Rom.14.13-Rom.14.22"),
                                   upd(holding(r, (14, 24)), span="Rom.14.23-Rom.14.26"))[0]),
       "C6_row_14_23_14_26", "RED", "(C6")
expect("W8", edit("W8", lambda r: upd(holding(r, (14, 24)), device_notes="A doxology row (INFERRED).")),
       "C6_no_absence", "RED", "(C6")
expect("W8", edit("W8", lambda r: holding(r, (14, 24))["boundary_evidence_refs"].append("sbl:Rom.14.25 (EXTRACTED)")),
       "C6_sbl_token", "RED", "(C6")
expect("W8", edit("W8", lambda r: split(r, "W8", (14, 26), ut="doxology")), "C6_split_inside_P32_ok", "GREEN")
# C7 not-a-verse
expect("W9", edit("W9", lambda r: upd(r[-1], span="Rom.16.21-Rom.16.25")), "C7_span_16_25", "RED", "(C7")
expect("W9", edit("W9", lambda r: r[-1]["boundary_evidence_refs"].append("rp:Rom.16.25 (EXTRACTED)")),
       "C7_token_16_25", "RED", "(C7")
expect("W9", edit("W9", lambda r: upd(r[-1], device_notes=r[-1]["device_notes"] + " The TR places these verses as "
                                      "16:25-27 (REPORTED).")), "C7_citation_16_25_27", "RED", "(C7")
expect("W9", edit("W9", lambda r: upd(r[-1], device_notes=r[-1]["device_notes"] + " WEB prints an empty marker after "
                                      "16:24 (EXTRACTED).")), "C7_marker_named_without_ref_ok", "GREEN")
# C8 tier form
expect("W1", edit("W1", lambda r: upd(r[0], boundary_rationale="Onset at the book start.")), "C8_rationale_untiered",
       "RED", "(C8")
expect("W1", edit("W1", lambda r: upd(r[0], strongest_rejected_alternative="none")), "C8_alternative_untiered",
       "RED", "(C8")
P812 = " An RP pilcrow stands at 8:12"
expect("W4", edit("W4", lambda r: upd(holding(r, (8, 12)), device_notes=holding(r, (8, 12))["device_notes"] + P812 + ".")),
       "C8_pilcrow_no_tier", "RED", "(C8")
expect("W4", edit("W4", lambda r: upd(holding(r, (8, 12)), device_notes=holding(r, (8, 12))["device_notes"] + P812
                                      + " (MEASURED).")), "C8_pilcrow_measured", "RED", "(C8")
expect("W4", edit("W4", lambda r: upd(holding(r, (8, 12)), device_notes=holding(r, (8, 12))["device_notes"] + P812
                                      + " (EXTRACTED).")), "C8_pilcrow_extracted_ok", "GREEN")
# C9 and E-01: Greek
g = " ".join(RP[(1, 1)].split()[:6]).rstrip(",.")    # six words of 1:1, byte-exact
alt = R.strip_accents(g)                              # same skeleton, not byte-exact
typed = RP[(1, 1)].split()[0].rstrip(",.")[::-1]      # letters of a sliced RP word, reversed: in no witness
assert alt != g and g in RP[(1, 1)] and typed not in RP[(1, 1)], (g, alt, typed)
N0 = baseline("W1")[0]["device_notes"]
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + ATTR)), "greek_exact_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED).")), "greek_no_attr", "RED", "attribution")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + alt + " (EXTRACTED). " + ATTR)), "C9_greek_unquoted_run",
       "RED", "(C9")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + typed + " (EXTRACTED). " + ATTR)), "E01_not_in_witness",
       "RED", "E-01")
# C9: English
ew = re.findall(r"[A-Za-z']+", R.norm_english(WEB[(1, 1)]))
phrase = " ".join(ew[1:6])                            # five WEB words of 1:1
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " The verse names " + phrase + " (INFERRED).")),
       "C9_english_unquoted_run", "RED", "(C9")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " The verse names “" + phrase + "” (web:Rom.1.1) "
                                      "(EXTRACTED).")), "C9_english_quoted_ok", "GREEN")
# C10 seam-grade ceiling
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 9)), confidence="high")), "C10_high_on_C_opening", "RED", "(C10")
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 1)), confidence="high")), "C10_high_on_C_closing", "RED", "(C10")
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 21)), confidence="high")), "C10_high_on_A_seams_ok", "GREEN")
# §6 unit types and granularity
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 16), ut="thesis")), "unit_thesis_1_16_17_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(holding(r, (1, 20)), unit_type="thesis")), "unit_thesis_elsewhere", "RED", "thesis")
expect("W9", edit("W9", lambda r: upd(holding(r, (16, 18)), unit_type="benediction")), "unit_benediction_4v", "RED",
       "benediction")
expect("W9", edit("W9", lambda r: split(r, "W9", (16, 20), ut="benediction")), "unit_benediction_1v_ok", "GREEN")
expect("W5", edit("W5", lambda r: merge_at(r, "W5", (9, 14))), "unit_under_split_9_6_29", "RED", "under-split")
expect("W6", edit("W6", lambda r: merge_at(r, "W6", (10, 1))), "unit_under_split_9_30_10_21", "RED", "under-split")
expect("W2", edit("W2", lambda r: upd(r[0], unit_type="narrative_scene")), "unit_type_john", "RED", "closed 17")
# schema
expect("W2", edit("W2", lambda r: (r[0].pop("device_notes"), None)[1]), "field_missing", "RED", "missing fields")
expect("W2", edit("W2", lambda r: upd(r[0], chunk_id="x")), "field_extra", "RED", "fields outside")
expect("W2", edit("W2", lambda r: upd(r[0], confidence="certain")), "field_confidence", "RED", "closed 4")
expect("W2", edit("W2", lambda r: upd(r[0], language="H")), "field_language", "RED", "language")
expect("W2", edit("W2", lambda r: upd(r[0], book="John")), "field_book", "RED", "book is")
expect("W2", edit("W2", lambda r: upd(r[0], decision_id="W2-009")), "field_decision_id", "RED", "decision_id")
# structure
expect("W2", edit("W2", lambda r: (r.pop(), None)[1]), "tiling_gap", "RED", "TILING GAP")
expect("W2", edit("W2", lambda r: (r.pop(), None)[1]), "tiling_gap_check_tiling", "RED", "check_tiling.py")
expect("W2", edit("W2", lambda r: upd(r[1], span="Rom.2.29-" + r[1]["span"].split("-")[1])), "tiling_overlap", "RED",
       "overlap")
expect("W2", edit("W2", lambda r: upd(r[0], span="Rom.2.17-Rom.3.2")), "straddle", "RED", "straddles")
expect("W2", edit("W2", lambda r: upd(r[0], parent_collection="P09 wrong")), "parent_collection", "RED", "parent_collection")
expect("W2", edit("W2", lambda r: upd(r[0], device_notes=r[0]["device_notes"] + " oshb:Gen.1.1")), "foreign_token",
       "RED", "oshb")
expect("W2", edit("W2", lambda r: upd(r[0], device_notes=r[0]["device_notes"] + " " + chr(0x05D0))), "hebrew_char",
       "RED", "Hebrew")
# ---------------- V1: TB's class rulings (ruling_TB_BOOK.json), in TB's order: C1, S6, T, R, A (N not implemented) ------
SHORT = ";".join(ATTR.split(";")[:2])        # the template's shortened line, cut from the inventory's line (A-4)
assert SHORT != ATTR and ATTR.startswith(SHORT), SHORT
NEG_RAT = ("No doxology, amen, benediction, citation end, catena end, me genoito answer or change of addressee stands "
           "before this verse (INFERRED).")                    # names every closure kind only to deny it
NOCL_RAT = ("No listed closure stands before this verse (INFERRED); the seam stands on a change of subject after it "
            "(INFERRED).")


def at_11_7(rat, **kw):
    def f(r):
        rr = split(r, "W6", (11, 7), rat=rat)
        upd(holding(rr, (11, 7)), **kw)
        return rr
    return f


# C1 (1): a negated closure list (adversarial must-fail) and its old-predicate pass
expect("W6", edit("W6", at_11_7(NEG_RAT)), "V1_C1_negated_closure_list", "RED", "(C1)")
expect("W6", edit("W6", at_11_7("The row before closes on a doxology (INFERRED); no objection follows (INFERRED).")),
       "V1_C1_closure_with_negated_other_clause_ok", "GREEN")
# C1 (2): a plan parent start on cal_no_onset: the declared form passes as a WARNING; a bare closure claim fails
assert (3, 1) in CAL and (3, 1) in PSTART, "V1 fixture site 3:1 moved"
expect("W2", baseline("W2"), "V1_C1_plan_seam_declared_warn", "GREEN", wtag="C1-PLAN-SEAM")
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 1)), boundary_rationale=CLOSE_RAT)),
       "V1_C1_parent_start_undeclared", "RED", "(C1)")
expect("W2", edit("W2", lambda r: upd(holding(r, (3, 1)), boundary_rationale="Onset at the plan's seam (EXTRACTED); "
                                      "no listed closure stands in the verse before (INFERRED).")),
       "V1_C1_parent_start_no_parent_id", "RED", "(C1)")
# C1 (3): no closure inside a parent: a WARNING when disclosed, frontier set and not high; a problem at high
expect("W6", edit("W6", at_11_7(NOCL_RAT, frontier_flag_considered=True)), "V1_C1_row_no_closure_warn", "GREEN",
       wtag="C1-ROW-NO-CLOSURE")
expect("W6", edit("W6", at_11_7(NOCL_RAT, frontier_flag_considered=True, confidence="high")),
       "V1_C1_row_no_closure_high", "RED", "(C1)")
expect("W6", edit("W6", at_11_7(NOCL_RAT)), "V1_C1_row_no_closure_no_frontier", "RED", "(C1)")
# C1 (4) = C1-R5: a false plan seam claim
expect("W6", edit("W6", at_11_7(CLOSE_RAT[:-1] + "; this is the plan's own seam (EXTRACTED).")),
       "V1_C1_R5_false_plan_seam", "RED", "C1-R5")
expect("W6", edit("W6", at_11_7(CLOSE_RAT[:-1] + "; this is not the plan's seam (INFERRED).")),
       "V1_C1_R5_negated_ok", "GREEN")
# S6-c: a one-verse argument row is a problem
expect("W6", edit("W6", lambda r: split(r, "W6", (11, 2), rat=CLOSE_RAT)), "V1_S6C_one_verse_argument", "RED", "S6-C")
# S6-e: closing_appeal holding 16:20
expect("W9", edit("W9", lambda r: merge_at(r, "W9", (16, 20))), "V1_S6E_closing_appeal_holds_16_20", "RED", "S6-E")
expect("W9", edit("W9", lambda r: (merge_at(r, "W9", (16, 20)),
                                   upd(holding(r, (16, 20)), device_notes=(holding(r, (16, 20))["device_notes"]
                                       + " RP 16:20 holds two sentences (MEASURED).").strip()))[0]),
       "V1_S6E_measured_statement_ok", "GREEN")
# S6-f: a row ending on the citation verse 4:3, the next row opening on its wording
assert (4, 3) in {tuple(x) for x in json.loads((BK / "rom_device_inventory.json").read_text(encoding="utf-8"))
                  ["citation_sweep_constants"]["CITATION_PAIRS"]}, "V1 fixture site 4:3 moved"
expect("W3", edit("W3", lambda r: split(r, "W3", (4, 4))), "V1_S6F_citation_then_exposition_warn", "GREEN", wtag="S6-F")
expect("W3", baseline("W3"), "V1_S6F_citation_inside_row_ok", "GREEN", nwtag="ends on citation verse 4:3")
# T: C8-READING-TIER
expect("W1", edit("W1", lambda r: upd(r[0], strongest_rejected_alternative="The rival row ends one verse later "
                                      "(MEASURED).")), "V1_T_reading_tier_warn", "GREEN", wtag="C8-READING-TIER")
expect("W1", edit("W1", lambda r: upd(r[0], strongest_rejected_alternative="The rival row ends one verse later "
                                      "(INFERRED).")), "V1_T_reading_inferred_ok", "GREEN", nwtag="C8-READING-TIER")
# R (1) = R-5
N0 = baseline("W1")[0]["device_notes"]
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=(N0 + " The readings are attributed to their traditions "
                                                           "(REPORTED).").strip())), "V1_R5_unperformed_attribution",
       "RED", "R-5")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=(N0 + " The readings are attributed to their traditions; the "
                                                           "traditions are not named, because no reception source is "
                                                           "staged (UNAVAILABLE).").strip())), "V1_R5_unavailable_ok",
       "GREEN")
# R (2) = R-1: a row holding 1:26 (section 8 rule 7) with no 'divided' and no (UNAVAILABLE) in device_notes
R1_ID = holding(baseline("W1"), (1, 26))["decision_id"]
expect("W1", baseline("W1"), "V1_R1_rule7_undisclosed_warn", "GREEN", wtag=R1_ID + ": the span holds")
expect("W1", edit("W1", lambda r: upd(holding(r, (1, 26)), device_notes=(holding(r, (1, 26))["device_notes"] + " The "
                                      "strategy lists this passage as carrying divided reception (EXTRACTED).").strip())),
       "V1_R1_rule7_disclosed_ok", "GREEN", nwtag=R1_ID + ": the span holds")
# A (1) = A-1: the exact inventory line exactly once
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + SHORT)), "V1_A1_short_line",
       "RED", "A-1")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + ATTR + " " + ATTR)),
       "V1_A1_line_twice", "RED", "A-1")
# A (2): C8 reads the field with both exact lines removed
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + ATTR + " " + ATTR_EN)),
       "V1_A2_lines_raise_no_tier_warning", "GREEN", nwtag="a clause of device_notes has no tier word")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=ATTR)), "V1_A2_device_notes_only_the_line_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + SHORT)),
       "V1_A2_short_line_still_warns", "RED", "A-1", wtag="a clause of device_notes has no tier word")
(OUT / "harness_results.json").write_bytes(json.dumps({"cases": len(results), "failed": len(fails),
                                                       "results": results}, ensure_ascii=False,
                                                      indent=1).encode("utf-8"))
print("CASES %d FAILED %d %s" % (len(results), len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
