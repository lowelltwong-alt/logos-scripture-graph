#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_acts.py (book_strategy_Acts.md §10 C1-C15, the schema, tiling and
every zone of web_greek_offset_map.json).

  python -B _test_validate_writer_part_acts.py --validator PATH --book-dir SP/Acts --out SCRATCH_DIR

WRITE SITES (E-67): ONLY under --out: one fixture file per case, <part>__<case>.jsonl, and harness_results.json. Run it
with PYTHONDONTWRITEBYTECODE=1 (each validator child runs with -B). Ported 2026-12-10 from
Rom/writer_lanes/_test_validate_writer_part_rom.py (OW-48; lane acts_writer_tooling_w0_a1#e2, claude-opus-5-5,
grader_fallback (OW-25)). Per part W01..W12 it builds a baseline of parent rows (the eight §6 long parents split once)
whose disclosures are generated from the Acts artifacts, and asserts GREEN; these baselines are the passing fixture of
every schema, field and tiling rule. It then applies one mutation per rule and asserts RED with the expected tag in a
problem, beside a passing fixture per arm (and a warning case per advisory). Every Greek and English string in a
fixture is sliced from the Acts witnesses by acts_lib (Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt); no Greek is
typed (the E-01 fixture reverses the letters of a sliced RP word). Exit 0 only if every case behaves.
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
sys.dont_write_bytecode = True
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402

plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
STRAT = (BK / "book_strategy_Acts.md").read_text(encoding="utf-8")
W = A.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = A.load_pmarks()
STRIP = " ,.·;·’ʼ;:"


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def kref(r):
    return cv(r) if ":" in r else tuple(int(n) for n in r.split(".")[1:3])


DIFF = {kref(r) for r in PM["rp_sbl_differences"]}
SIGNS = {kref(r) for r in PM["sbl_variant_sites"]}
RPM = {kref(r) for r in PM["rp_paragraph_starts"]} | {kref(r) for r in PM["rp_paragraph_midverse"]}
ATTR = json.loads((BK / "acts_device_inventory.json").read_text(encoding="utf-8"))["attribution"]["greek"]
ORDER = sorted(A.WEB_VERSES)
IDX = {x: i for i, x in enumerate(ORDER)}
PSTART = {cv(p["start"]): p["id"] for p in plan["parents"]}
C2 = {cv(x) for x in ["2:41", "2:47", "4:4", "5:14", "11:21", "11:24"]}
C3 = {cv(x) for x in ["4:1", "10:44", "22:22", "26:24", "2:37", "7:54", "13:42", "17:32"]}
R4 = [tuple(cv(y) for y in x.strip().split("/")) for x in
      re.search(r"stands in the verse before the address \(([^)]*)\)", STRAT).group(1).split(",")]
C4TXT = STRAT[STRAT.index("- **C4,"):STRAT.index("- **C5,")]
NOSRC = {cv(x) for x in re.findall(r"(\d+:\d+) names no source", C4TXT)}
C4SRC = {cv(v): q.strip(STRIP) for v, q in re.findall("RP (\\d+:\\d+) «([^»]+)»", C4TXT)
         if cv(v) not in NOSRC}
S3 = STRAT[STRAT.index("**Verse-division shifts.**"):STRAT.index("Two of the pairs bear")]
SHIFTS = [(cv(p), cv(q)) for p, q in re.findall(r"^\| (\d+:\d+)/(\d+:\d+) \|", S3, re.M)]
RETOLD = [((11, 4), (11, 17), "10:1-10:48"), ((22, 6), (22, 16), "9:1-9:19"), ((26, 12), (26, 18), "9:1-9:19")]
SPLIT_AT = {"P03": (2, 14), "P04": (4, 1), "P08": (7, 54), "P13": (10, 44), "P34": (22, 22), "P37": (25, 1),
            "P38": (26, 24), "P39": (27, 21)}     # §6: each long parent is a set of rows, never one row
assert set(SPLIT_AT) == set(re.search(r"The long parents are ((?:P\d\d, )+P\d\d) and (P\d\d)\.", STRAT).group(1)
                            .split(", ")) | {"P39"}, "the §6 long-parent list moved"
assert len(SHIFTS) == 8 and C4SRC and len(R4) == 4, (SHIFTS, C4SRC, R4)


def vr(s, e):
    return ORDER[IDX[s]:IDX[e] + 1]


def sl(text, k, tail=False):
    """k words sliced from a witness verse, byte-exact (asserted)."""
    w = text.split()
    out = " ".join(w[-k:] if tail else w[:k]).strip(STRIP)
    assert out and out in text, (out, text[:40])
    return out


def row(part, n, s, e, pid, ut=None, skip=()):
    vs = vr(s, e)
    q = sl(RP[s], 3)
    rat = ["Onset at %d:%d on a change of time, place or cast [INFERRED]: RP %d:%d «%s» [EXTRACTED]."
           % (*s, *s, q)]
    refs = ["rp:Acts.%d.%d (onset) [EXTRACTED]" % s]
    notes = []
    if s in DIFF and s in A.SBL_VERSES and "sbl_onset" not in skip:
        refs.append("sbl:Acts.%d.%d (SBLGNT reading disclosed) [EXTRACTED]" % s)
    if "c3" not in skip:
        rat += ["The rival at %d:%d, where the verse closes the speech row or opens the next, is weighed [INFERRED]."
                % x for x in sorted(C3 & set(vs))]
    for p, q2 in R4:
        if s in (p, q2) and "r4" not in skip:
            rat.append("The other verse of the speech-opening pair, %d:%d, is weighed [INFERRED]." % (q2 if s == p else p))
    sg = [x for x in vs if x in SIGNS]
    if sg and "signs" not in skip:
        notes.append("SBLGNT sign verses in this span: %s [EXTRACTED]." % ", ".join("%d:%d" % x for x in sg))
    notes += ["The source named at %d:%d: RP %d:%d «%s» [EXTRACTED]." % (*x, *x, src)
              for x, src in sorted(C4SRC.items()) if x in vs and "c4src" not in skip]
    utype = ut or ("prologue" if s == ORDER[0] else "narrative_episode")
    xref = []
    for a_, b_, acc in RETOLD:
        if set(vs) & set(vr(a_, b_)):
            xref.append(acc)
            utype = ut or "retold_account"
    for x, o in (((9, 7), "22:9"), ((22, 9), "9:7")):
        if x in vs and "c5pair" not in skip:
            notes.append("The other telling of this hearing stands at %s [INFERRED]." % o)
    if (23, 30) in vs and "c6" not in skip:
        refs.append("sbl:Acts.23.30 (SBLGNT reading of the farewell disclosed) [EXTRACTED]")
    if (19, 41) in vs and "z1941" not in skip:
        notes.append("SBLGNT prints the words of 19:41 at the end of its 19:40 [EXTRACTED].")
    if ((24, 6) in vs or (24, 8) in vs) and "z246" not in skip:
        notes.append("RP's separate file ACT24.csv prints its own 24:6 and 24:8, not staged here [UNAVAILABLE].")
    if vs[0] < (24, 7) < vs[-1]:
        if "rp247" not in skip:
            notes.append("RP 24:7 «%s» comes from the separate file merged into RP [EXTRACTED]." % sl(RP[(24, 7)], 3))
        if "abs247" not in skip:
            notes.append("SBLGNT prints no 24:7 [EXTRACTED].")
    if (28, 29) in vs and "abs2829" not in skip:
        notes.append("SBLGNT prints no 28:29 [EXTRACTED].")
    for p, q2 in SHIFTS:
        if (p in vs or q2 in vs) and "shift" not in skip:
            notes.append("Shift pair %d:%d and %d:%d: RP %d:%d «%s» [EXTRACTED]; SBLGNT %d:%d «%s» "
                         "[EXTRACTED]." % (*p, *q2, *p, sl(RP[p], 2, True), *p, sl(SBL[p], 2, True)))
    return {"decision_id": "%s-%03d" % (part, n), "book": "Acts", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Acts.%d.%d-Acts.%d.%d" % (*s, *e), "boundary_rationale": " ".join(rat),
            "boundary_evidence_refs": refs, "strongest_rejected_alternative": "A seam one verse later [INFERRED].",
            "literature_type_guess": "narrative", "confidence": "medium", "strong_or_hebrew_tags_used": [],
            "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
            "review_status": "pending", "parent_collection": pid + " (test)", "unit_type": utype,
            "writer_part": part, "writer_decision_id": "%s-%03d" % (part, n),
            "writer_attempt_id": "acts_writer_%s_test" % part, "observed_substrate_signals": [],
            "device_notes": " ".join(notes + [ATTR]),
            "language": "G", "counterevidence": "The verse before closes the scene less firmly [INFERRED].",
            "cross_reference": xref, "notice_scope": {"%d:%d" % x: "closes_preceding" for x in sorted(C2 & set(vs))},
            "provenance": [], "secondary_unit_type": None}


def spans_of(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    out = []
    for x in [y for y in plan["parents"] if y["id"] in p["parents"]]:
        s, e = cv(x["start"]), cv(x["end"])
        at = SPLIT_AT.get(x["id"])
        out += [(s, ORDER[IDX[at] - 1], x["id"]), (at, e, x["id"])] if at else [(s, e, x["id"])]
    return out


def build(part, spans, ut=None, skip=None):
    ut, skip = ut or {}, skip or {}
    return [row(part, n, s, e, pid, ut.get(s), skip.get(s, ())) for n, (s, e, pid) in enumerate(spans, 1)]


def split_at(spans, at):
    out = []
    for s, e, pid in spans:
        out += [(s, ORDER[IDX[at] - 1], pid), (at, e, pid)] if IDX[s] < IDX[at] <= IDX[e] else [(s, e, pid)]
    return out


def base(part, split=None, skip=None, ut=None):
    sp = spans_of(part)
    for x in split or []:
        sp = split_at(sp, x)
    return build(part, sp, ut=ut, skip=skip)


def holding(rows, x):
    for r in rows:
        if x in A.expand_ref_token(r["span"]):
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


def expect(arm, part, rows, name, verdict, tag=None, wtag=None, nwtag=None, ntag=None):
    res = run(part, rows, name)
    ok = (verdict in (None, res["verdict"]) and (ntag is None or not any(ntag in p for p in res["problems"])) and (tag is None or any(tag in p for p in res["problems"]))
          and (wtag is None or any(wtag in w for w in res["warnings"]))
          and (nwtag is None or not any(nwtag in w for w in res["warnings"])))
    print(("PASS " if ok else "FAIL ") + "%s %s %s -> %s%s" % (arm, part, name, res["verdict"], "" if ok else "  " +
                                                             json.dumps(res["problems"], ensure_ascii=False)[:900]))
    results.append({"arm": arm, "part": part, "case": name, "want": verdict, "tag": tag, "wtag": wtag, "nwtag": nwtag,
                    "got": res["verdict"], "ok": ok, "problems": len(res.get("problems", [])),
                    "warnings": len(res.get("warnings", []))})
    if not ok:
        fails.append((part, name))


def ed(rows, fn):
    out = fn(rows)
    return out if isinstance(out, list) else rows


def upd(r, **kw):
    r.update(kw)


def add(r, f, text):
    if isinstance(r[f], list):
        r[f].append(text)
    else:
        r[f] = r[f] + " " + text


OUT.mkdir(parents=True, exist_ok=True)
for p in ["W%02d" % i for i in range(1, 13)]:
    expect("baseline", p, base(p), "baseline", "GREEN")
# C1 device onsets
Q61 = sl(RP[(6, 1)], 3)
expect("C1", "W03", ed(base("W03"), lambda r: upd(r[0], boundary_rationale="Onset at 6:1 [INFERRED]: RP 6:1 «%s» "
                                                "[EXTRACTED]." % Q61)), "C1_no_frame_kind", "RED", "(C1)")
expect("C1", "W03", ed(base("W03"), lambda r: upd(r[0], boundary_rationale="No change of time or place stands here "
                                                "[INFERRED]; RP 6:1 «%s» [EXTRACTED]." % Q61)),
       "C1_negated_frame_kind", "RED", "(C1)")
expect("C1", "W03", ed(base("W03"), lambda r: upd(r[0], boundary_rationale="Onset at 6:1 on a change of time "
                                                "[INFERRED].")), "C1_no_rp_quote", "RED", "(C1)")
expect("C1", "W03", ed(base("W03"), lambda r: upd(r[0], boundary_rationale=r[0]["boundary_rationale"].replace(
    "time, place or cast", "audience"))), "C1_audience_ok", "GREEN")
# C2 notice scope
expect("C2", "W01", ed(base("W01"), lambda r: upd(holding(r, (2, 41)), notice_scope={})), "C2_scope_missing", "RED", "(C2)")
expect("C2", "W01", ed(base("W01"), lambda r: holding(r, (2, 41))["notice_scope"].update({"2:41": "closes"})),
       "C2_scope_bad_value", "RED", "(C2)")
expect("C2", "W01", ed(base("W01"), lambda r: holding(r, (2, 41))["notice_scope"].update({"2:40": "stands_alone"})),
       "C2_scope_extra_key", "RED", "(C2)")
expect("C2", "W01", ed(base("W01"), lambda r: holding(r, (2, 41))["notice_scope"].update({"2:41": "stands_alone"})),
       "C2_scope_stands_alone_ok", "GREEN")
# C3 a speech and its frame
UNNAMED_41 = lambda r: upd(holding(r, (4, 1)), boundary_rationale="Onset on a change of time, place or cast "  # noqa
                           "[INFERRED]: RP «%s» [EXTRACTED]." % sl(RP[(4, 1)], 3))
expect("C3", "W02", ed(base("W02", skip={(4, 1): ("c3",)}), UNNAMED_41), "C3_default_unnamed", "RED", "(C3)")
expect("C3", "W02", ed(ed(base("W02", skip={(4, 1): ("c3",)}), UNNAMED_41), lambda r: upd(holding(r, (4, 1)),
       strongest_rejected_alternative="The rival at 4:1: the verse closes the speech row [INFERRED].")),
       "C3_default_named_in_rival_ok", "GREEN")
expect("C3", "W01", base("W01", skip={(2, 14): ("c3",)}), "C3_departure_unnamed", "RED", "(C3)")
expect("C3", "W03", base("W03", split=[(7, 2)], skip={(7, 2): ("r4",)}), "C3_rule4_pair_unnamed", "RED", "(C3)")
expect("C3", "W03", base("W03", split=[(7, 2)]), "C3_rule4_pair_named_ok", "GREEN")
# C4 quotation extent
expect("C4", "W01", base("W01", split=[(2, 19)]), "C4_seam_inside_2_16_21", "RED", "(C4)")
expect("C4", "W01", ed(base("W01", split=[(2, 19)]), lambda r: add(holding(r, (2, 19)), "boundary_rationale",
       "The row departs from the default and cuts the quotation 2:16-2:21 at its own signal [INFERRED].")),
       "C4_departure_stated_ok", "GREEN")
expect("C4", "W01", base("W01", skip={(2, 14): ("c4src",)}), "C4_source_slice_missing", "RED", "source it names")
# C5 retold accounts
expect("C5", "W05", ed(base("W05"), lambda r: upd(holding(r, (11, 4)), unit_type="narrative_episode")),
       "C5_not_speech_type", "RED", "(C5)")
expect("C5", "W05", ed(base("W05"), lambda r: upd(holding(r, (11, 4)), cross_reference=[])), "C5_no_cross_reference",
       "RED", "(C5)")
expect("C5", "W05", ed(base("W05"), lambda r: upd(holding(r, (11, 4)), unit_type="hearing_scene",
                                                  secondary_unit_type="speech_with_frame")), "C5_combined_type_ok", "GREEN")
expect("C5", "W04", base("W04", skip={(9, 1): ("c5pair",)}), "C5_9_7_other_telling_unnamed", "RED", "(C5)")
expect("C5", "W10", base("W10", skip={(21, 27): ("c5pair",)}), "C5_22_9_other_telling_unnamed", "RED", "(C5)")
# C6 embedded letters
expect("C6", "W07", base("W07", split=[(15, 26)]), "C6_seam_inside_letter", "RED", "(C6)")
expect("C6", "W10", base("W10", skip={(23, 12): ("c6",)}), "C6_farewell_undisclosed", "RED", "(C6)")
expect("C6", "W10", ed(base("W10", skip={(23, 12): ("c6",)}), lambda r: upd(holding(r, (23, 30)),
       counterevidence="SBLGNT reads no farewell at 23:30 [EXTRACTED].")), "C6_farewell_sbl_reads_ok", "GREEN")
# C7 witness-difference disclosure
assert any(x in SIGNS for x in vr((1, 1), (1, 14))), "no sign verse in 1:1-1:14"
expect("C7", "W01", base("W01", skip={(1, 1): ("signs",)}), "C7a_sign_verse_unnamed", "RED", "rule 3a")
Q931 = sl(RP[(9, 31)], 4)
assert (9, 31) in DIFF and A.skeleton(Q931) not in A.skeleton(SBL[(9, 31)]), Q931


def add931(r, token=False):
    add(holding(r, (9, 31)), "boundary_rationale", "The close at 9:31 [INFERRED]: RP 9:31 «%s» [EXTRACTED]." % Q931)
    if token:
        add(holding(r, (9, 31)), "boundary_evidence_refs", "sbl:Acts.9.31 (SBLGNT reads another number) [EXTRACTED]")


expect("C7", "W04", ed(base("W04"), add931), "C7b_rp_quote_undisclosed", "RED", "rule 3b")
expect("C7", "W04", ed(base("W04"), lambda r: add931(r, True)), "C7b_sbl_token_ok", "GREEN")
# C8 zone references: every zone of the offset map (kind: verse), one failing and one passing fixture each
ZONES = {(z["kind"], kref(z["ref"])) for z in json.loads((BK / "web_greek_offset_map.json").read_text(
    encoding="utf-8"))["zones"]}
COVERED = {("web_empty_marker", (8, 37)), ("web_empty_marker", (15, 34)), ("web_empty_marker", (24, 7)),
           ("absent_in_sbl", (24, 7)), ("absent_in_sbl", (28, 29)), ("rp_separate_file_only", (24, 7)),
           ("rp_alternate_file_differs", (24, 6)), ("rp_alternate_file_differs", (24, 8)), ("sbl_renumbered", (19, 41))}
assert ZONES == COVERED, "the offset map's zones moved: %s" % sorted(ZONES ^ COVERED)
ref_ = lambda x, t: (lambda r: add(holding(r, x), "boundary_evidence_refs", t))     # noqa: E731
expect("C8:web_empty_marker 8:37", "W04", ed(base("W04"), ref_((8, 36), "rp:Acts.8.37 (marker) [EXTRACTED]")),
       "Z_8_37_rp_token", "RED", "(C8)")
expect("C8:web_empty_marker 8:37", "W04", ed(base("W04"), lambda r: add(holding(r, (8, 36)), "device_notes",
       "The marker 8:37 carries a footnote only [EXTRACTED].")), "Z_8_37_bare_ref", "RED", "(C8)")
expect("C8:web_empty_marker 8:37", "W04", ed(base("W04"), ref_((8, 36), "web:Acts.8.36-Acts.8.38 (the span runs "
       "across the empty marker) [EXTRACTED]")), "Z_8_37_range_across_ok", "GREEN")
expect("C8:web_empty_marker 8:37", "W04", ed(base("W04"), lambda r: upd(holding(r, (8, 38)), span="Acts.8.37-Acts.8.40")),
       "Z_8_37_span_starts_on_marker", "RED", "not a WEB range")
expect("C8:web_empty_marker 15:34", "W07", ed(base("W07"), ref_((15, 33), "web:Acts.15.34 [EXTRACTED]")),
       "Z_15_34_web_token", "RED", "(C8)")
expect("C8:web_empty_marker 15:34", "W07", ed(base("W07"), ref_((15, 33), "web:Acts.15.33-Acts.15.35 (across the "
       "marker) [EXTRACTED]")), "Z_15_34_range_across_ok", "GREEN")
expect("C8:web_empty_marker 24:7", "W11", ed(base("W11"), ref_((24, 6), "web:Acts.24.7 [EXTRACTED]")),
       "Z_24_7_web_token", "RED", "(C8)")
expect("C8:web_empty_marker 24:7", "W11", ed(base("W11"), ref_((24, 6), "rp:Acts.24.7 (RP's separate file) "
       "[EXTRACTED]")), "Z_24_7_rp_token_ok", "GREEN")
expect("C8:absent_in_sbl 24:7", "W11", ed(base("W11"), ref_((24, 6), "sbl:Acts.24.7 [EXTRACTED]")),
       "Z_24_7_sbl_token", "RED", "(C8)")
expect("C8:absent_in_sbl 24:7", "W11", base("W11", skip={(24, 1): ("abs247",)}), "Z_24_7_absence_undisclosed", "RED",
       "absence")
expect("C8:absent_in_sbl 24:7", "W11", base("W11"), "Z_24_7_absence_disclosed_ok", "GREEN")
expect("C8:rp_separate_file_only 24:7", "W11", base("W11", skip={(24, 1): ("rp247",)}), "Z_24_7_rp_quote_missing",
       "RED", "separate file (C8)")
expect("C8:rp_separate_file_only 24:7", "W11", ed(base("W11"), ref_((24, 6), "rp:Acts.24.6-Acts.24.8 (two RP files "
       "joined) [EXTRACTED]")), "Z_24_7_rp_range_ok", "GREEN")
for zv in ((24, 6), (24, 8)):
    expect("C8:rp_alternate_file_differs %d:%d" % zv, "W11", base("W11", skip={(24, 1): ("z246",)}),
           "Z_%d_%d_unavailable_missing" % zv, "RED", "holds %d:%d without disclosing" % zv)
    expect("C8:rp_alternate_file_differs %d:%d" % zv, "W11", base("W11"), "Z_%d_%d_unavailable_ok" % zv, "GREEN")
expect("C8:absent_in_sbl 28:29", "W12", ed(base("W12"), ref_((28, 29), "sbl:Acts.28.29 [EXTRACTED]")),
       "Z_28_29_sbl_token", "RED", "(C8)")
expect("C8:absent_in_sbl 28:29", "W12", base("W12", skip={(28, 17): ("abs2829",)}), "Z_28_29_absence_undisclosed",
       "RED", "absence")
expect("C8:absent_in_sbl 28:29", "W12", ed(base("W12"), ref_((28, 29), "rp:Acts.28.29 (RP prints it) [EXTRACTED]")),
       "Z_28_29_rp_token_ok", "GREEN")
expect("C8:sbl_renumbered 19:41", "W08", ed(base("W08"), ref_((19, 41), "sbl:Acts.19.41 [EXTRACTED]")),
       "Z_19_41_sbl_token", "RED", "(C8)")
expect("C8:sbl_renumbered 19:41", "W08", base("W08", skip={(19, 21): ("z1941",)}), "Z_19_41_undisclosed", "RED",
       "where SBLGNT prints")
expect("C8:sbl_renumbered 19:41", "W08", base("W08", split=[(19, 41)]), "Z_19_40_row_end", "RED", "share one row")
expect("C8:sbl_renumbered 19:41", "W08", ed(base("W08"), ref_((19, 41), "sbl:Acts.19.40 (SBLGNT prints 19:41's words "
       "here) [EXTRACTED]")), "Z_19_41_sbl_host_token_ok", "GREEN")
# C9 verse-division shifts; §8 rule 7
expect("C9", "W01", base("W01", skip={(2, 14): ("shift",)}), "C9_edge_2_47_undisclosed", "RED", "(C9)")
expect("C9", "W02", base("W02", skip={(3, 1): ("shift",)}), "C9_edge_3_1_undisclosed", "RED", "(C9)")
expect("C9", "W02", base("W02", skip={(5, 17): ("shift",)}), "C9_interior_5_39_warn", "GREEN", wtag="(S8-R7)")
expect("C9", "W02", base("W02"), "C9_disclosed_ok", "GREEN", nwtag="(S8-R7)")
# C10 tier form
expect("C10", "W02", ed(base("W02"), lambda r: upd(r[0], boundary_rationale=re.sub(r" \[[A-Z]+\]", "",
       r[0]["boundary_rationale"]))), "C10_rationale_untiered", "RED", "carries no [TIER]")
expect("C10", "W02", ed(base("W02"), lambda r: upd(r[0], counterevidence="The verse before closes the scene less "
       "firmly.")), "C10_counterevidence_untiered", "RED", "carries no [TIER]")
expect("C10", "W02", ed(base("W02"), lambda r: upd(r[0], strongest_rejected_alternative="A seam one verse later "
       "(INFERRED).")), "C10_paren_form", "RED", "in parentheses")
expect("C10", "W03", ed(base("W03"), lambda r: add(r[1], "device_notes", "An RP pilcrow stands at 6:8 [MEASURED].")),
       "C10_mark_measured", "RED", "mark claim")
expect("C10", "W03", ed(base("W03"), lambda r: add(r[1], "device_notes", "An RP pilcrow stands at 6:8.")),
       "C10_mark_untiered", "RED", "mark claim")
expect("C10", "W03", ed(base("W03"), lambda r: add(r[1], "device_notes", "A language zone covers this span "
       "[INFERRED].")), "C10_language_zone", "RED", "language-zone")
expect("C10", "W03", ed(base("W03"), lambda r: add(r[1], "device_notes", "Acts has no language zone [EXTRACTED].")),
       "C10_language_zone_negated_ok", "GREEN")
expect("C10", "W03", ed(base("W03"), lambda r: add(r[1], "device_notes", "Counted by pmarks_Acts.json [EXTRACTED].")),
       "C10_file_name_in_prose", "RED", "file name")
expect("C10", "W03", ed(base("W03"), lambda r: upd(r[1], provenance=["pmarks_Acts.json"])), "C10_provenance_ok", "GREEN")
# C11 placeholders
expect("C11", "W03", ed(base("W03"), lambda r: upd(r[0], counterevidence="TBD [INFERRED].")), "C11_TBD", "RED", "(C11)")
expect("C11", "W03", ed(base("W03"), lambda r: upd(r[0], strongest_rejected_alternative="<rival seam> [INFERRED].")),
       "C11_angle", "RED", "(C11)")
expect("C11", "W03", ed(base("W03"), lambda r: add(r[0], "boundary_evidence_refs", "…")), "C11_bare_ellipsis",
       "RED", "(C11)")
expect("C11", "W03", ed(base("W03"), lambda r: add(r[0], "device_notes", "{evidence} [INFERRED].")), "C11_brace",
       "RED", "(C11)")
W67 = RP[(6, 7)].split()
expect("C11", "W03", ed(base("W03"), lambda r: add(r[0], "device_notes", "The notice pairs «%s» … "
       "«%s» [EXTRACTED]." % (W67[0].strip(STRIP), W67[2].strip(STRIP)))), "C11_mid_ellipsis_ok", "GREEN")
# C12 unquoted runs (Greek 4 skeleton words, English 6 words; both ASSUMED by §10)
expect("C12", "W02", ed(base("W02"), lambda r: add(r[0], "boundary_rationale", "Here %s opens [INFERRED]."
       % sl(RP[(3, 1)], 5))), "C12_greek_unquoted_5", "RED", "(C12)")
expect("C12", "W02", ed(base("W02"), lambda r: add(r[0], "boundary_rationale", "Here %s opens [INFERRED]."
       % sl(RP[(3, 1)], 3))), "C12_greek_unquoted_3_ok", "GREEN")
EW = re.sub(r"[^\w\s'-]", " ", A.norm_english(WEB[(3, 1)])).split()
expect("C12", "W02", ed(base("W02"), lambda r: add(r[0], "device_notes", "The verse says %s [INFERRED]."
       % " ".join(EW[:6]))), "C12_english_unquoted_6", "RED", "(C12)")
expect("C12", "W02", ed(base("W02"), lambda r: add(r[0], "device_notes", "The verse says %s [INFERRED]."
       % " ".join(EW[:5]))), "C12_english_unquoted_5_ok", "GREEN")
expect("C12", "W02", ed(base("W02"), lambda r: add(r[0], "device_notes", "WEB 3:1 reads “%s” [EXTRACTED]."
       % " ".join(EW[:6]))), "C12_english_quoted_ok", "GREEN")
# C13 mark direction (RP pilcrow at 6:8 and mid-verse 7:2; none at 6:1, 6:7, 6:9)
R1V = vr((6, 8), (7, 53))      # W03's second baseline row; its marks are read from pmarks, never assumed
OBO = next(z for z in R1V[1:-1] if z not in RPM and (ORDER[IDX[z] - 1] in RPM or ORDER[IDX[z] + 1] in RPM))
FW = next(z for z in R1V[1:] if z in RPM)
assert (6, 8) in RPM, sorted(x for x in RPM if x[0] in (6, 7))
for name, i, text, verdict, tag in [
        ("C13_front_ok", 1, "An RP pilcrow stands at 6:8, the front seam [EXTRACTED].", "GREEN", None),
        ("C13_end_ok", 0, "The end seam carries an RP pilcrow at 6:8 [EXTRACTED].", "GREEN", None),
        ("C13_off_by_one", 1, "An RP pilcrow stands at %d:%d [EXTRACTED]." % OBO, "RED", "off-by-one"),
        ("C13_front_wrong_verse", 1, "The front seam: an RP pilcrow at %d:%d [EXTRACTED]." % FW, "RED", "front-seam"),
        ("C13_end_wrong_verse", 0, "The end seam carries an RP pilcrow at 6:7 [EXTRACTED].", "RED", "end-seam"),
        ("C13_false_absence", 1, "No RP pilcrow stands at 6:8 [EXTRACTED].", "RED", "denies"),
        ("C13_span_absence", 1, "No RP pilcrow stands in this span [MEASURED].", "RED", "denies")]:
    expect("C13", "W03", ed(base("W03"), lambda r, i=i, text=text: add(r[i], "device_notes", text)), name, verdict, tag)
# C14 the silent pilcrow layer (6:1 opens W03)
expect("C14", "W03", ed(base("W03"), lambda r: add(r[0], "boundary_rationale", "No RP pilcrow stands at 6:1 "
       "[EXTRACTED].")), "C14_absence_cited", "RED", "(C14)")
expect("C14", "W03", ed(base("W03"), lambda r: add(r[0], "boundary_rationale", "The RP layer has no pilcrow at a "
       "chapter's first verse, so its silence here is no evidence [EXTRACTED].")), "C14_no_evidence_ok", "GREEN")
# C15 no church's, tradition's or school's teaching (R40, R41; warnings only: reviewer reading)
expect("C15", "W01", base("W01"), "C15_review_warn", "GREEN", wtag="C15-REVIEW")
expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", "One tradition reads this as a commission "
       "[INFERRED].")), "C15_tradition_warn", "GREEN", wtag="C15-TEACHING")
expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", "A tradition reading here is unattributed "
       "[INFERRED].")), "C15_unattributed_still_warns", "GREEN", wtag="C15-TEACHING")
for n_, t_ in (("named_church_reported", "Catholic readers take the gift another way [REPORTED]."),
               ("what_churches_hold", "Many churches hold another view of this verse [ASSUMED].")):
    expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", t_)), "C15_teaching_" + n_, "GREEN", wtag="C15-TEACHING")
expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", "The words «" + sl(RP[(2, 38)], 2) + "» of 2:38 can be read "
       "as cause or as purpose, and the churches of 9:31 are the subject there [INFERRED].")), "C15_words_read_two_ways_ok", "GREEN",
       nwtag="C15-TEACHING")
# SCHEMA and fields (each baseline above is the passing fixture of every fixed-value and type rule)
for name, fn, tag in [
        ("F_missing_rom_field", lambda r: r[0].pop("device_notes"), "missing fields"),
        ("F_missing_added_field", lambda r: r[0].pop("notice_scope"), "missing fields"),
        ("F_extra_field", lambda r: upd(r[0], chunk_id="x"), "fields outside"),
        ("F_confidence", lambda r: upd(r[0], confidence="certain"), "closed 4"),
        ("F_language", lambda r: upd(r[0], language="H"), "language is"),
        ("F_book", lambda r: upd(r[0], book="Rom"), "book is"),
        ("F_model_id", lambda r: upd(r[0], model_id="M7_sol"), "model_id is"),
        ("F_review_status", lambda r: upd(r[0], review_status="accepted"), "review_status is"),
        ("F_non_authorizing", lambda r: upd(r[0], non_authorizing=False), "non_authorizing is"),
        ("F_writer_part", lambda r: upd(r[0], writer_part="W03"), "writer_part is"),
        ("F_decision_id", lambda r: upd(r[0], decision_id="W02-009"), "decision_id is"),
        ("F_chunk_index", lambda r: upd(r[0], chunk_index_in_book=7), "chunk_index_in_book is"),
        ("F_unit_type_romans", lambda r: upd(r[0], unit_type="argument"), "closed 14"),
        ("F_secondary_same", lambda r: upd(r[0], secondary_unit_type=r[0]["unit_type"]), "secondary_unit_type"),
        ("F_secondary_unknown", lambda r: upd(r[0], secondary_unit_type="diatribe_exchange"), "secondary_unit_type"),
        ("F_notice_scope_type", lambda r: upd(r[0], notice_scope=[]), "field type"),
        ("F_cross_reference_type", lambda r: upd(r[0], cross_reference="9:1-9:19"), "field type"),
        ("F_counterevidence_type", lambda r: upd(r[0], counterevidence=["x [INFERRED]"]), "field type"),
        ("F_provenance_type", lambda r: upd(r[0], provenance="pmarks"), "field type"),
        ("F_prologue_elsewhere", lambda r: upd(r[0], unit_type="prologue"), "prologue"),
        ("F_catalogue_without_list", lambda r: upd(r[0], unit_type="catalogue"), "catalogue"),
        ("F_under_split_P04", lambda r: (upd(r[0], span="Acts.3.1-Acts.4.22"), r.pop(1)), "under-split"),
        ("T_gap", lambda r: r.pop(), "TILING GAP"),
        ("T_gap_check_tiling", lambda r: r.pop(), "check_tiling.py"),
        ("T_overlap", lambda r: upd(r[1], span="Acts.3.26-" + r[1]["span"].split("-")[1]), "overlap"),
        ("T_straddle", lambda r: upd(r[1], span="Acts.4.1-Acts.4.23"), "straddles"),
        ("T_parent_collection", lambda r: upd(r[0], parent_collection="P09 (wrong)"), "parent_collection"),
        ("T_order", lambda r: r.insert(0, r.pop(1)), "span order"),
        ("G_typed_greek", lambda r: add(r[0], "device_notes", "%s [EXTRACTED]." % sl(RP[(3, 1)], 1)[::-1]), "E-01"),
        ("G_attribution_missing", lambda r: upd(r[0], device_notes=r[0]["device_notes"].replace(ATTR, "")),
         "attribution.greek"),
        ("G_attribution_twice", lambda r: add(r[0], "device_notes", ATTR), "attribution.greek"),
        ("G_hebrew", lambda r: add(r[0], "device_notes", chr(0x05D0)), "Hebrew"),
        ("G_foreign_token", lambda r: add(r[0], "device_notes", "oshb:Gen.1.1"), "oshb")]:
    expect("schema" if name[0] == "F" else ("tiling" if name[0] == "T" else "greek"), "W02", ed(base("W02"), fn),
           name, "RED", tag)
expect("schema", "W01", base("W01", split=[(1, 12)], ut={(1, 12): "catalogue"}), "F_catalogue_1_13_ok", "GREEN")
expect("schema", "W03", base("W03", split=[(6, 7)]), "F_one_verse_row_warn", "GREEN", wtag="one-verse")
expect("E-65", "W02", ed(base("W02"), lambda r: add(r[0], "device_notes", "Daniel [INFERRED].")), "E65_warn", "GREEN",
       wtag="(E-65)")
# K12, K13, K14 (the owner's order on real reasons, 2026-12-14; ported from Matthew): the rows here get real reasons first
def real(rows, greek=False):
    """Give every row a rival verse, a reason of its own, and words of the verse before it (WEB's, or RP's)."""
    for r in rows:
        m = re.match(r"Acts\.(\d+)\.(\d+)-", r["span"])
        s = (int(m[1]), int(m[2]))
        n = chr(97 + s[0] % 26) + chr(97 + s[1] % 26) + chr(97 + s[1] // 26)
        r["strongest_rejected_alternative"] = "A close at %d:%d, with the %s matter, was weighed and lost [INFERRED]." % (s + (n,))
        r["boundary_rationale"] = re.sub(r"^Onset at", "The %s matter opens the onset at" % n, r["boundary_rationale"])
        r["boundary_rationale"] = re.sub(r"where the verse closes the speech row", "where the %s matter closes the speech row" % n, r["boundary_rationale"])
        if s != ORDER[0]:
            b = ORDER[IDX[s] - 1]
            q = "rp:Acts.%d.%d «%s»" % (*b, sl(RP[b], 3)) if greek else '"%s"' % " ".join(re.findall(r"[A-Za-z]+", WEB[b])[:2])
            r["boundary_rationale"] += " The unit before holds %s, and then the %s matter opens [INFERRED]." % (q, n)
    return rows


SAME = "The crowd leaves and a new speaker enters the house [INFERRED]."
K = "W05"
expect("K12-14", K, real(base(K)), "K1x_real_reasons_keep_every_other_check", "GREEN")
expect("K12-14", K, real(base(K), greek=True), "K14_greek_seam_quotation_accepted", None, ntag="(K14)")
for f_, t_ in (("no_verse", "An earlier close was weighed and lost, since the scene runs on [INFERRED]."), ("none_recorded", "none recorded [INFERRED]")):
    expect("K12-14", K, ed(real(base(K)), lambda r: upd(r[0], strongest_rejected_alternative=t_)), "K12_rival_" + f_, "RED", "(K12)")
expect("K12-14", K, ed(real(base(K)), lambda r: [add(x, "boundary_rationale", SAME) for x in r[:2]] and None), "K13_same_sentence_two_rows", "RED", "(K13)")
expect("K12-14", K, ed(real(base(K)), lambda r: (add(r[0], "boundary_rationale", SAME), add(r[1], "strongest_rejected_alternative",
       SAME.upper().replace("INFERRED", "EXTRACTED"))) and None), "K13_other_case_tier_and_field", "RED", "(K13)")
expect("K12-14", K, ed(real(base(K)), lambda r: add(r[0], "boundary_rationale", SAME)), "K13_sentence_in_one_row_ok", "GREEN")
expect("K12-14", K, ed(real(base(K)), lambda r: [add(x, "boundary_rationale", "The crowd of %s:%s leaves and a new speaker enters [INFERRED]." % tuple(
       re.match(r"Acts\.(\d+)\.(\d+)-", x["span"]).groups())) for x in r[:2]] and None), "K13_only_verse_numbers_changed_warns", "GREEN", wtag="K13-FRAME")
expect("K12-14", K, ed(real(base(K)), lambda r: upd(r[1], boundary_rationale=re.sub(r'holds "[^"]*"', "holds its own close", r[1]["boundary_rationale"]))),
       "K14_seam_not_quoted", "RED", "(K14)")
expect("K12-14", "W01", real(base("W01")), "K14_first_unit_of_the_book_excepted", "GREEN")
P247 = next(x["id"] for x in plan["parts"] if cv(x["start"]) <= (24, 8) <= cv(x["end"]))
expect("K12-14", P247, ed(real(base(P247, split=[(24, 8)])), lambda r: upd(holding(r, (24, 8)), boundary_rationale=re.sub(r'holds "[^"]*"',
       "holds, in RP's separate file, rp:Acts.24.7 «" + sl(RP[(24, 7)], 3) + "»", holding(r, (24, 8))["boundary_rationale"]))),
       "K14_rp_only_verse_24_7_quoted", None, ntag="(K14)")

(OUT / "harness_results.json").write_bytes(json.dumps({"cases": len(results), "failed": len(fails),
                                                       "arms": sorted({x["arm"] for x in results}),
                                                       "results": results}, ensure_ascii=False,
                                                      indent=1).encode("utf-8"))
print("CASES %d FAILED %d %s" % (len(results), len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
