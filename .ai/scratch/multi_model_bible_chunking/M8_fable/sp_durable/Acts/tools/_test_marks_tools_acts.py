#!/usr/bin/env python3
"""_test_marks_tools_acts.py - T3 (acts_p0_toolport_t3_a1#e1) test of the three Acts ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Acts_rp.txt / Acts_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Acts.json and acts_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' (from Romans' test, Rom/tools/_test_marks_tools_rom.py, with Romans' own lineage for it: John's test SRC0,
the 1Cor test SRC1, the predecessor test DANTEST, or 'created' in Romans or in John) or 'created' (written for Acts by
this lane). The marks sections that the citation_sweep lane's test defers live here.

Usage: _test_marks_tools_acts.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). acts_lib, greek_lib and the
               Acts data always come from this file's directory and its parent (PYTHONPATH), so a deliberately broken
               copy of a tool can be tested alone.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import tokenize
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
BOOKDIR = HERE.parent
sys.path.insert(0, str(HERE))
import acts_lib  # noqa: E402
from acts_lib import GREEK_RUN, RP_VERSES, SBL_VERSES, SIGLA, WEB_VERSES, bounded_in, nfc, strip_accents  # noqa: E402
from greek_lib import TONE  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tools-dir", default=None)
ap.add_argument("--manifest", default=None)
A = ap.parse_args()
TOOLS = Path(A.tools_dir).resolve() if A.tools_dir else HERE
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONPATH=str(HERE))
CM, NORM, SUITE = "check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py"
DANTEST = "Dan/tools/_test_zone_tools_dan.py"
SRC1 = "1Cor/tools/_test_marks_tools_1cor.py"   # lineage: the test John's test was ported from
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test Romans' test was ported from
SRC_ROM = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the test this one is ported from (Acts T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Acts T3: a vector carried from Romans' test, which carried it from John's test (its line n there), with John's
    own lineage for it."""
    return "ported: %s (Romans lineage: ported: %s line %d (John lineage: %s))" % (SRC_ROM, SRC0, n, prior)


RC = "ported: %s (Romans lineage: created)" % SRC_ROM   # Acts T3: a vector Romans' lane created, carried here
NEW = "created"   # Acts T3: a vector written for Acts by this lane

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Acts.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Acts, re-measured: 10 mid-verse pilcrows, 24:10 also a start): a mid-verse RP pilcrow is claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = sorted(WEB_VERSES)   # Acts T3 logic change: the WEB face (1004 verses; never 8:37, 15:34 or 24:7), not 1..highest number


def key(c, v):
    return "Acts.%d.%d" % (c, v)


def nxt(c, v):
    # Acts T3 logic change: the next WEB verse, past an empty marker; None after the book's end
    return min((p for p in WEB_VERSES if p > (c, v)), default=None)


def ks(p):
    return key(*p) if p else None


def cv(p):
    return "%d:%d" % p


def cvd(p):
    return "%d.%d" % p


def first(pred, what):
    for p in ALLV:
        if pred(*p):
            return p
    raise SystemExit(json.dumps({"status": "ERROR", "error": "no fixture verse for " + what}))


def none_in(s, c, lo, hi):
    return all(key(c, v) not in s for v in range(lo, hi + 1))


rp_only = first(lambda c, v: key(c, v) in RP and key(c, v) not in WEB and ks(nxt(c, v)) not in WEB, "rp_only")
web_only = first(lambda c, v: key(c, v) in WEBS and key(c, v) not in RP and ks(nxt(c, v)) not in RP, "web_only")
quiet = first(lambda c, v: all(x not in RP | WEB | SBL for x in (key(c, v), ks(nxt(c, v)))), "quiet")
w1_start = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) in RP, "w1_start")
sbl_site = first(lambda c, v: key(c, v) in SBL, "sbl_site")
sbl_w1 = first(lambda c, v: key(c, v) not in SBL and ks(nxt(c, v)) in SBL, "sbl_w1")
rp_int = first(lambda c, v: key(c, v) in RP and all((c, x) in WEB_VERSES for x in range(v - 2, v + 4))
               and none_in(RP, c, v - 2, v - 1) and none_in(RP, c, v + 1, v + 3), "rp_interior")
web_int = first(lambda c, v: key(c, v) in WEBS and all((c, x) in WEB_VERSES for x in range(v - 1, v + 3))
                and none_in(RP, c, v - 1, v + 2), "web_interior")
q_span = first(lambda c, v: all((c, x) in WEB_VERSES for x in range(v, v + 6)) and none_in(RP, c, v, v + 5), "quiet_span")
SPAN_RP = "%s-%s" % (key(rp_int[0], rp_int[1] - 2), key(rp_int[0], rp_int[1] + 2))
SPAN_WEB = "%s-%s" % (key(web_int[0], web_int[1] - 1), key(web_int[0], web_int[1] + 1))
SPAN_Q = "%s-%s" % (key(*q_span), key(q_span[0], q_span[1] + 4))
FIXTURES = {"rp_only": key(*rp_only), "web_only": key(*web_only), "quiet": key(*quiet), "w1_start": key(*w1_start),
            "sbl_site": key(*sbl_site), "sbl_w1": key(*sbl_w1), "span_rp_interior": SPAN_RP,
            "span_web_interior": SPAN_WEB, "span_quiet": SPAN_Q}

# ---------------------------------------------------------------- check_marks vectors
VEC: list[dict] = []


def cmv(section, lineage, text, expect, span=None, ref=None):
    vid = "t3cm_%03d" % (len(VEC) + 1)
    row = {"decision_id": vid, "boundary_rationale": text}
    if span:
        row["span"] = span
    VEC.append({"id": vid, "section": section, "ref": ref or span or "", "lineage": lineage,
                "text_source": "synthetic prose (no witness text)", "tool": CM, "row": row, "expect": expect})


C = "created"
cmv("typed claims", JL(144, PC(133)), "RP pilcrow at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv("typed claims", JL(145, PC(134)), "WEB paragraph at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": True}, ref=key(*rp_only))
cmv("typed claims", JL(146, PC(135)), "WEB paragraph at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv("typed claims", JL(147, PC(136)), "RP pilcrow at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", JL(148, PC(137)), "A pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", JL(149, PC(138)), "SBL critical sign at %s." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv("W1 keying", JL(150, PC(139)), "SBL critical sign at %s." % cv(sbl_w1), {"paragraph_mark_claim": True}, ref=key(*sbl_w1))
cmv("W1 keying", JL(151, PC(140)), "RP pilcrow at %s." % cv(w1_start), {"paragraph_mark_claim": False}, ref=key(*w1_start))
cmv("typed claims", JL(152, PC(141)), "RP pilcrow at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
mid = tuple(int(x) for x in pm["web_paragraph_midverse"][0].split(".")[1:])
cmv("typed claims", JL(154, PC(143)), "WEB paragraph at %s (mid-verse)." % cv(mid), {"paragraph_mark_claim": False}, ref=key(*mid))
cmv("symmetry", JL(155, PC(144)), "RP pilcrow at %s opens the second paragraph." % cv(rp_int),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_RP)
cmv("symmetry", JL(157, PC(146)), "The argument turns here.", {"mark_symmetry_gap": True}, span=SPAN_RP)
cmv("typed absence", JL(158, PC(147)), "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_RP)
cmv("typed absence", JL(159, PC(148)), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_WEB)
cmv("typed absence", JL(161, PC(150)), "No WEB paragraph stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_WEB)
cmv("typed absence", JL(162, PC(151)), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_Q)
cmv("typed absence", JL(164, PC(153)), "No petuchah or setumah stands in this span.",
    {"false_mark_absence_claim": False, "paragraph_mark_claim": False}, span=SPAN_Q)
q, qd = cv(quiet), cvd(quiet)
H = "Hebrew arms (empty in Acts)"
cmv(H, JL(168, PC(157)), "A petuchah follows %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, JL(169, PC(158)), "A setumah stands here.", {"paragraph_mark_claim": True})
cmv(H, JL(170, PC(159)), "The ketiv at %s differs from the qere." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, JL(171, PC(160)), "No K/Q touches this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
cmv(H, JL(172, PC(161)), "The puncta extraordinaria sit at %s." % q, {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv(H, JL(173, PC(162)), "No puncta stand in this span.", {"puncta_claim_in_ezek": False, "false_puncta_absence_claim": False},
    span=SPAN_Q)
cmv(H, JL(175, PC(164)), "A small nun stands at %s." % q, {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv(H, JL(176, PC(165)), "Selah closes the unit.", {"selah_claim_in_jer": True})
cmv(H, JL(177, PC(166)), "An inverted nun stands at %s." % q, {"nonexistent_seg_claim_in_jer": True}, ref=key(*quiet))
cmv(H, JL(178, PC(167)), "A paseq at %s divides the clause." % q, {"paseq_false_presence": True}, ref=key(*quiet))
P = "ported: " + DANTEST
cmv("ported §2", JL(180, PD(169)) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Acts.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", JL(182, PD(171)) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Acts.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", JL(184, PD(173)) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", JL(185, PD(174)) + " §2 lines 124-140 (mark type setumah; Acts has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", JL(187, PD(176)) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", JL(191, PD(180)) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", JL(193, PD(182)) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Acts)",
    "the editorial note at %s records a ketiv/qere relative to BHS" % q, {"kq_claim": True}, ref=key(*quiet))
cmv("ported §4", JL(195, PD(184)) + " §4 lines 244-275 (span_covers_no_site_red)", "The puncta in this span carry the point.",
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
cmv("ported §5", JL(197, PD(186)) + " §5 lines 318-330 (t1_02)", "the puncta extraordinaria sit at %s in this span" % q,
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
# every site of every type, one row each (created): each type accepted at its own sites; RP never taken from WEB
for k in sorted(RP):
    cmv("every RP start", JL(201, PC(190)), "RP pilcrow at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(WEB):
    # Acts T3: tested as pmarks_Acts.json holds the set; its start at 8:37 (WEB's empty marker) names no verse, so a
    # claim there is RED (whether that start belongs to 8:38 is for the end review)
    k_on = tuple(int(x) for x in k.split(".")[1:]) in WEB_VERSES
    cmv("every WEB start", JL(203, PC(192)), "WEB paragraph at %s." % k.split(".", 1)[1].replace(".", ":"),
        dict({"paragraph_mark_claim": not k_on}, **({} if k_on else {"note~no verse on any face": True})), ref=k)
for k in sorted(SBL):
    cmv("every SBL site", JL(205, PC(194)), "SBL critical sign at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for c_, v_ in ALLV:
    if key(c_, v_) in WEBS and key(c_, v_) not in RP and ks(nxt(c_, v_)) not in RP:
        cmv("WEB-only start is no RP claim", JL(208, PC(197)), "RP pilcrow at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))

# ---------------------------------------------------------------- T3 vectors created in John, ported here (fixtures chosen by code)
def pcv(k):
    return k.split(".", 1)[1].replace(".", ":")


for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", JL(217, C), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
# Acts T3F (created): an exact-verse vector for each RP start whose next RP-face verse also carries an RP mark (a start
# or a mid-verse pilcrow). W1 lets that neighbour meet a positive claim at N, so "every RP start" cannot see N dropped
# from what check_marks.py reads. A numbered absence claim with no span and no 'after' word reads N alone (readings(N);
# an absence claim never takes W1), so each vector below fires only while N is in the RP set check_marks.py reads.


def _f3_pair(k):
    return tuple(int(x) for x in k.split(".")[1:])


def _f3_next(p):
    return min((q for q in sorted(RP_VERSES) if q > p), default=None)


ADJ_RP = sorted((f3_k for f3_k in RPS if _f3_next(_f3_pair(f3_k)) and "Acts.%d.%d" % _f3_next(_f3_pair(f3_k)) in RP),
                key=_f3_pair)
check("Acts T3F: the RP starts whose next RP-face verse carries an RP mark, measured by code: %d (%s)"
      % (len(ADJ_RP), ", ".join(pcv(f3_k) for f3_k in ADJ_RP)), len(ADJ_RP) == 9, ADJ_RP)
for f3_k in ADJ_RP:
    cmv("exact-verse RP start (W1 out of play)", "created", "No pilcrow stands at %s." % pcv(f3_k),
        {"false_mark_absence_claim": True}, ref=f3_k)
mid_rp = [p for p in ALLV if key(*p) in RPM and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: the RP mid-verse pilcrows with no RP start before them (Acts: 7 of the 10; 15:7, 15:13 and 20:18 "
      "follow an RP start)", len(mid_rp) == 7, mid_rp)
if mid_rp:
    m_ = mid_rp[0]
    SPAN_M = "%s-%s" % (key(m_[0], m_[1] - 1), key(*m_))
    FIXTURES["span_rp_midverse"] = SPAN_M
    seam_ = nxt(*m_)
    seam_txt = (" The next RP pilcrow, at %s, opens the next row." % cv(seam_)) if ks(seam_) in RP else ""
    RE_M = " (re-pointed: the span ends at the mid-verse verse, and an RP start at its close seam is disclosed too)"
    cmv("symmetry (RP mid-verse)", JL(225, C) + RE_M, "The discourse turns here.", {"mark_symmetry_gap": True}, span=SPAN_M)
    cmv("symmetry (RP mid-verse)", JL(226, C) + RE_M,
        "RP pilcrow at %s (mid-verse) opens the next paragraph.%s" % (cv(m_), seam_txt),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M)
# Acts T3 (created, logic change): a mid-verse RP pilcrow at a row's FIRST verse stands inside the row: a span-scoped or
# verse-named absence claim there is false, and the pilcrow still takes the symmetry duty
MD = "mid-verse pilcrow at the first verse (Acts)"
for k in sorted(RPM, key=lambda s: tuple(int(x) for x in s.split(".")[1:])):
    p_ = tuple(int(x) for x in k.split(".")[1:])
    span_ = "%s-%s" % (key(*p_), key(*nxt(*p_)))
    cmv(MD, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=span_)
    cmv(MD, NEW, "No pilcrow stands at %s." % cv(p_), {"false_mark_absence_claim": True}, span=span_)
    cmv(MD, NEW, "The argument turns here.", {"mark_symmetry_gap": True}, span=span_)
# control: a verse-start RP pilcrow at a row's first verse is its onset seam, outside a span-scoped absence claim and
# dropped from a verse-named one (the inherited seam rule)
vs_ = first(lambda c, v: key(c, v) in RPS and key(c, v) not in RPM and nxt(c, v) is not None
            and ks(nxt(c, v)) not in RP and ks(nxt(*nxt(c, v))) not in RP, "rp_start_first_verse")
SPAN_VS = "%s-%s" % (key(*vs_), key(*nxt(*vs_)))
FIXTURES["span_rp_start_first_verse"] = SPAN_VS
cmv(MD, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": False}, span=SPAN_VS)
cmv(MD, NEW, "No pilcrow stands at %s." % cv(vs_), {"false_mark_absence_claim": False}, span=SPAN_VS)
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", JL(229, C), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (John's lane, kept for Romans and Acts): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, JL(233, C), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = sorted(RP_VERSES - SBL_VERSES)   # Acts T3 logic change: every RP verse SBLGNT does not print (19:41, 24:7, 28:29), not the WEB face only
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", JL(237, C), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
for p in SBL_GAP:
    cmv("SBLGNT does not print the verse", JL(240, C), "SBL critical sign at %s." % cv(p),
        {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*p))
    cmv("SBLGNT does not print the verse", JL(242, C), "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": False},
        ref=key(*p))
# Acts T3: the John section on its double-bracketed passage (John test lines 244-259, carried disabled by Romans) has
# no Acts instance: acts_lib names no such passage and no Acts witness carries a double bracket (checked below). Each
# vector stays disabled.
PA_WHY = ("no Acts instance: acts_lib names no double-bracketed passage and no Acts witness carries a double bracket "
          "(MEASURED over Acts_rp.txt, Acts_sbl.txt and Acts_web_clean.txt; the test's own check 'no double bracket in "
          "any Acts witness')")
DISABLED_CM = [{"lineage": JL(n_, C), "what": w_, "reason": PA_WHY} for n_, w_ in (
    (248, "check_marks: RP pilcrow at each RP start inside the double-bracketed passage (pass)"),
    (252, "check_marks: RP pilcrow at a non-start inside that passage (RED)"),
    (254, "check_marks: a sentence about SBLGNT's double brackets is no mark claim (pass)"),
    (258, "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)"))]

# ---------------------------------------------------------------- Acts T3 zone vectors (fixtures chosen by code)
# Romans T3 (created there, ported here), re-pointed at Acts' zone verses: its doxology (absent_in_sbl) and empty-marker
# vectors become the Acts absent_in_sbl (24:7, 28:29) and web_empty_marker (8:37, 15:34, 24:7) ones; the zone kinds
# Romans lacked (sbl_renumbered 19:41 with its host 19:40; rp_alternate_file_differs 24:6 and 24:8) are created here
EMPTY_ = sorted(acts_lib.WEB_EMPTY)
ZV = sorted(set(EMPTY_) | acts_lib.SBL_ABSENT | set(acts_lib.SBL_RENUMBERED) | set(acts_lib.SBL_RENUMBERED.values())
            | acts_lib.RP_SEPARATE_DIFFERS)
FIXTURES["zone_verses"] = [key(*p) for p in ZV]
FIXTURES["web_empty"] = [key(*p) for p in EMPTY_]
Z = "Acts zones (empty WEB markers, RP's separate-file verse, SBLGNT gaps and its renumbered 19:41)"
RC_Z = RC + " (re-pointed at an Acts zone verse)"


def _rp_next(p):
    return min((x for x in RP_VERSES if x > p), default=None)


for p in ZV:
    lin_ = RC_Z if p in acts_lib.WEB_EMPTY | acts_lib.SBL_ABSENT else NEW
    # W1 start keying on the claim's own face: a claim at N is met by a start at N or at that face's next verse
    rp_ok = p in RP_VERSES and (key(*p) in RP or ks(_rp_next(p)) in RP)
    web_ok = p in WEB_VERSES and (key(*p) in WEB or ks(nxt(*p)) in WEB)
    sbl_ok = p in SBL_VERSES and key(*p) in SBL
    none_ = {"note~no verse on any face": True} if p in acts_lib.NONE_PRINTS else {}
    cmv(Z, lin_, "RP pilcrow at %s." % cv(p), dict({"paragraph_mark_claim": not rp_ok}, **none_), ref=key(*p))
    cmv(Z, lin_, "A pilcrow stands at %s." % cv(p), dict({"paragraph_mark_claim": not rp_ok}, **none_), ref=key(*p))
    cmv(Z, lin_, "WEB paragraph at %s." % cv(p), dict({"paragraph_mark_claim": not web_ok}, **(
        none_ or ({"note~no verse on the WEB face": True} if p not in WEB_VERSES else {}))), ref=key(*p))
    cmv(Z, lin_, "SBL critical sign at %s." % cv(p), dict({"paragraph_mark_claim": not sbl_ok}, **(
        none_ or ({"note~SBLGNT does not print this verse": True} if p not in SBL_VERSES else {}))), ref=key(*p))
    cmv(Z, NEW, "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": p in SBL_VERSES and key(*p) in SBL},
        ref=key(*p))
# a one-verse span on a number WEB does not print is read without a crash (Acts T3 logic change in the absence arm)
for p in ((24, 7), (8, 37)):
    cmv(Z, NEW, "No pilcrow stands at %s." % cv(p), {"false_mark_absence_claim": False}, span=key(*p))
# the WEB start pmarks_Acts.json keys at the empty marker 8:37 (tested as the set holds it; whether it belongs to 8:38 is
# for the end review): no claim reaches it - a claim at 8:37 names no verse, and W1 from 8:36 steps to 8:38
cmv(Z, NEW, "WEB paragraph after %s." % cv((8, 36)),
    {"paragraph_mark_claim": not (key(8, 36) in WEB or key(8, 38) in WEB)}, ref=key(8, 36))
cmv(Z, NEW, "WEB paragraph at %s." % cv((8, 38)),
    {"paragraph_mark_claim": not (key(8, 38) in WEB or ks(nxt(8, 38)) in WEB)}, ref=key(8, 38))
TY = "typed claims (Acts)"
m0 = sorted(RPM)[0]
cmv(TY, RC, "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, RC, "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RC, "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, RC, "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RC, "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RC, "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RC, "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
z29 = sorted(acts_lib.SBL_ABSENT & WEB_VERSES)[0]   # 28:29, which WEB and RP print and SBLGNT does not
dox_span = sorted(p for p in WEB_VERSES if p[0] == z29[0] and z29[1] - 2 <= p[1] <= z29[1])
SPAN_D = "%s-%s" % (key(*dox_span[0]), key(*dox_span[-1]))
FIXTURES["span_sbl_absent"] = SPAN_D
rel_rp = sorted(key(*p) for p in dox_span + [nxt(*dox_span[-1])] if p and key(*p) in RP)
FIXTURES["span_sbl_absent_rp_starts"] = rel_rp
SD = "symmetry and absence (Acts span closing at 28:29, which SBLGNT does not print)"
cmv(SD, RC_Z, "The argument closes here.", {"mark_symmetry_gap": bool(rel_rp)}, span=SPAN_D)
if rel_rp:
    cmv(SD, RC_Z, " ".join("The RP pilcrow at %s opens the next paragraph." % pcv(k_) for k_ in rel_rp),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_D)
cmv(SD, RC_Z, "No SBL sign stands in this span.", {"false_mark_absence_claim": any(key(*p) in SBL for p in dox_span)},
    span=SPAN_D)
cmv(H, RC, "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RC, "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RC, "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RC, "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
# Acts T3 (created): the K/Q note route stays closed at a WEB footnote verse (re-measured: bare [fn] markers only)
fn0 = sorted(tuple(int(x) for x in k_.split(".")[1:]) for k_ in pm["web_footnote_verses"]
             if tuple(int(x) for x in k_.split(".")[1:]) in WEB_VERSES)[0]
FIXTURES["web_footnote_verse"] = key(*fn0)
cmv(H, NEW, "The editorial note at %s records a ketiv/qere." % cv(fn0), {"kq_claim": True}, ref=key(*fn0))
cmv(H, NEW, "No K/Q note stands at %s." % cv(fn0), {"kq_claim": False, "false_kq_absence_claim": False}, ref=key(*fn0))

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = acts_lib._read_tsv("Acts_rp.txt")
SBLV = acts_lib._read_tsv("Acts_sbl.txt")
rp_j = " ".join(RPV[k] for k in sorted(RPV))
sbl_j = " ".join(SBLV[k] for k in sorted(SBLV))
sbl_u = re.sub(r" {2,}", " ", re.sub("[" + SIGLA + "]", "", sbl_j))
rp_s, sbl_s = strip_accents(rp_j), strip_accents(sbl_u)
WORD = re.compile(r"[^\s,.;·:·()\[\]" + SIGLA + "]+")


def nfd(s):
    return unicodedata.normalize("NFD", s)


def tone(s):
    return any(ch in TONE for ch in nfd(s))


def pure(s):
    return all(ch == " " or ch.isalpha() or unicodedata.category(ch) == "Mn" for ch in s)


def one_run(s):
    ms = list(GREEK_RUN.finditer(s))
    return len(ms) == 1 and ms[0].group(0) == s


def windows(verses, n):
    for k in sorted(verses):
        ws = WORD.findall(verses[k])
        for i in range(len(ws) - n + 1):
            cand = " ".join(ws[i:i + n])
            if cand in verses[k] and pure(cand) and one_run(cand):
                yield k, cand


def pick(gen, what):
    for k, s in gen:
        return k, s
    raise SystemExit(json.dumps({"status": "ERROR", "error": "no witness fixture for " + what}))


def nowhere(s):
    return not (bounded_in(s, rp_j) or bounded_in(s, sbl_j) or bounded_in(s, sbl_u))


k_rp, rp_run = pick(((k, w) for k, w in windows(RPV, 3) if nfd(w) != w and tone(w)), "rp_run")
k_sbl, sbl_run = pick(((k, w) for k, w in windows(SBLV, 2) if not bounded_in(w, rp_j) and bounded_in(w, sbl_j)), "sbl_run")


def _unsigned():
    pat = re.compile(r"([^\s" + SIGLA + r",.;·:·]+)\s*[" + SIGLA + r"]+\s*([^\s" + SIGLA + r",.;·:·]+)")
    for k in sorted(SBLV):
        for m in pat.finditer(SBLV[k]):
            cand = m.group(1) + " " + m.group(2)
            if pure(cand) and one_run(cand) and nfc(cand) == cand and not bounded_in(cand, rp_j) \
                    and not bounded_in(cand, sbl_j) and bounded_in(cand, sbl_u):
                yield k, cand


k_uns, uns_run = pick(_unsigned(), "sbl_unsigned")
check("fixture: the sbl_unsigned run has an NFD form that differs from it (K2-D9 vector n09)", nfd(uns_run) != uns_run,
      uns_run)
k_men, men_run = pick(((k, strip_accents(w)) for k, w in windows(RPV, 2)
                       if not tone(strip_accents(w)) and strip_accents(w) != w and nowhere(strip_accents(w))
                       and bounded_in(strip_accents(w), rp_s) and one_run(strip_accents(w))), "mention")


def _accent():
    for k, w in windows(RPV, 2):
        d = nfd(w)
        if "́" in d:
            m = nfc(d.replace("́", "̀", 1))
            if tone(m) and nowhere(m) and bounded_in(strip_accents(m), rp_s) and one_run(m):
                yield k, m


k_acc, acc_run = pick(_accent(), "accent_mismatch")


def _cut():
    for k, w in windows(RPV, 1):
        c_ = w[1:]
        if len(w) >= 6 and tone(c_) and one_run(c_) and nowhere(c_) and not bounded_in(strip_accents(c_), rp_s) \
                and not bounded_in(strip_accents(c_), sbl_s) and c_ in rp_j:
            yield k, c_


k_cut, cut_run = pick(_cut(), "cut")
NEITHER = "ξυζξυζ ψωψω"
NV = [  # (id, section, lineage, text_source, value, expect)
    ("n01", "tiers", JL(352, PC(291)), "Acts_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", JL(353, PC(292)), "Acts_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", JL(354, PD(293)) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Acts_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", JL(356, PC(295)), "Acts_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", JL(358, PC(297)), "Acts_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", JL(359, PC(298)), "Acts_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", JL(361, PD(300)) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Acts_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", JL(363, PC(302)), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", JL(364, PC(303)) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Acts_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + [
    {"lineage": JL(369, PD(308)) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Acts has no K/Q layer; there is no Qere tier"},
    {"lineage": JL(370, PD(309)) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": JL(371, PD(310)) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in John, ported here (sliced by code)
BR = acts_lib.DOUBLE_BRACKETS
DIFF = {tuple(int(x) for x in k_.split(".")[1:]) for k_ in pm["rp_sbl_differences"]}
k_sbn, sbn_run = pick(((k, w) for k, w in windows(SBLV, 2) if nfd(w) != w and not bounded_in(w, rp_j)), "sbl_only_nfd")
k_rpd, rpd_run = pick(((k, w) for k, w in windows(RPV, 3) if k in DIFF and not bounded_in(w, sbl_j)), "rp_differing")
k_dox, run_dox = pick(windows({p: RPV[p] for p in SBL_GAP}, 3), "rp_verse_sblgnt_omits")


def _signed():
    pat = re.compile(r"[^\s" + SIGLA + r",.;·:·]+ [" + SIGLA + r"][^\s" + SIGLA + r",.;·:·]+")
    for k in sorted(SBLV):
        for m in pat.finditer(SBLV[k]):
            sides = [x.strip() for x in re.split("[" + SIGLA + "]", m.group(0))]
            if all(len(x) >= 2 and pure(x) and one_run(x) and bounded_in(x, sbl_j) for x in sides):
                yield k, m.group(0)


k_sg, sg_run = pick(_signed(), "sbl_signed")


# Romans T3 (created there, ported here): the predecessor's double-bracket fixtures (John test lines 394-414) have no
# Acts instance; the fixtures below are sliced by code, each from a verse other than its ported counterpart's
k_dox2, dox_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP if p != k_dox}, 3)
                        if nfd(w) != w and not bounded_in(w, sbl_j)), "rp_sbl_absent_ported")
k_sbd, sbd_run = pick(((k, w) for k, w in windows(SBLV, 2) if k in DIFF and nfd(w) != w and not bounded_in(w, rp_j)
                       and bounded_in(w, sbl_j)), "sbl_differing")
k_rpd2, rpd2_run = pick(((k, w) for k, w in windows(RPV, 3) if k in DIFF and k != k_rpd and nfd(w) != w
                         and not bounded_in(w, sbl_j)), "rp_differing_nfd")
k_rp2, rp2_run = pick(((k, w) for k, w in windows(RPV, 3) if k != k_rp and nfd(w) != w and tone(w)), "rp_run_created")
k_sg2, sg2_run = pick(((k, w) for k, w in _signed() if k != k_sg), "sbl_signed_created")
k_uns2, uns2_run = pick(((k, w) for k, w in _unsigned() if k != k_uns), "sbl_unsigned_created")
k_men2, men2_run = pick(((k, strip_accents(w)) for k, w in windows(RPV, 2)
                         if k != k_men and not tone(strip_accents(w)) and strip_accents(w) != w
                         and nowhere(strip_accents(w)) and bounded_in(strip_accents(w), rp_s)
                         and one_run(strip_accents(w))), "mention_created")
# Acts T3 (created): RP's 24:7 (from its separate file; SBLGNT prints none) binds to RP alone, and the words RP numbers
# 19:41 stand in SBLGNT at the end of its 19:40, in SBLGNT's own wording (every run sliced by code)


def _from(kv, n, pred):
    ws = WORD.findall(kv[1])
    for i in range(len(ws) - n + 1):
        cand = " ".join(ws[i:i + n])
        if cand in kv[1] and pure(cand) and one_run(cand) and pred(cand):
            yield kv[0], cand


R247 = sorted(acts_lib.RP_SEPARATE_ONLY)[0]
k_247, r247_run = pick(_from((R247, RPV[R247]), 3, lambda w: nfd(w) != w and not bounded_in(w, sbl_j)), "rp_24_7")
R1941, H1940 = sorted(acts_lib.SBL_RENUMBERED.items())[0]
n1941 = len(WORD.findall(RPV[R1941]))
tail1940 = " ".join(WORD.findall(SBLV[H1940])[-n1941:])
k_s40, s1940_run = pick(((H1940, w) for _k, w in _from((H1940, tail1940), 2, lambda w: True)
                         if w in SBLV[H1940] and nfd(w) != w and not bounded_in(w, rp_j) and bounded_in(w, sbl_j)),
                        "sbl_19_40_tail")
k_r41, r1941_run = pick(_from((R1941, RPV[R1941]), 2, lambda w: bounded_in(w, SBLV[H1940])), "rp_19_41_in_sbl_19_40")
check("fixture: 19:41's words close SBLGNT 19:40 (the SBLGNT-worded run stands in no RP verse; the RP run stands in "
      "SBLGNT 19:40 too)", bounded_in(s1940_run, SBLV[H1940]) and not bounded_in(s1940_run, rp_j)
      and bounded_in(r1941_run, RPV[R1941]) and bounded_in(r1941_run, SBLV[H1940]), (k_s40, k_r41))
NV3 = [
    ("n29", "RP's separate-file verse (RP alone)", NEW, "Acts_rp.txt %d:%d (RP's separate-file verse; SBLGNT prints none)"
     % k_247, r247_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n30", "RP's separate-file verse (RP alone)", NEW, "Acts_rp.txt %d:%d, NFD" % k_247, nfd(r247_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n31", "19:41 inside SBLGNT 19:40", NEW, "Acts_sbl.txt %d:%d (the words RP numbers 19:41, SBLGNT wording)" % k_s40,
     s1940_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n32", "19:41 inside SBLGNT 19:40", NEW, "Acts_sbl.txt %d:%d, NFD" % k_s40, nfd(s1940_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n33", "19:41 inside SBLGNT 19:40", NEW, "Acts_rp.txt %d:%d (a run SBLGNT also prints in its 19:40)" % k_r41,
     r1941_run, {"ok": 1, "defect_count": 0, "src.rp": 1}),
]


NV2 = [
    ("n10", "tiers", JL(417, C), "Acts_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", JL(419, C), "Acts_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n12", "SBLGNT does not print the verse", JL(421, C), "Acts_rp.txt %d:%d" % k_dox, run_dox,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n13", "tiers", JL(423, C), "Acts_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n19", "SBLGNT-absent verse (RP alone)", RC, "Acts_rp.txt %d:%d (SBLGNT prints none)" % k_dox2, dox_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n20", "SBLGNT-absent verse (RP alone)", RC, "Acts_rp.txt %d:%d, NFD" % k_dox2, nfd(dox_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n21", "differing verse", RC, "Acts_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RC, "Acts_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RC, "Acts_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RC, "Acts_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RC, "Acts_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RC, "Acts_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RC, "Acts_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RC, "Acts_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
]
for n_, w_ in ((425, "n14: an SBLGNT run with the opening double bracket"), (427, "n15: that run, bracket left out"),
               (429, "n16: an SBLGNT run with the closing double bracket"), (431, "n17: that run, bracket left out"),
               (436, "n18: a run across a double bracket, bracket dropped")):
    DISABLED.append({"lineage": JL(n_, C), "what": "normalizer " + w_, "reason": PA_WHY})
NV += NV2 + NV3
for vid, sec, lin, src, val, exp in NV:
    VEC.append({"id": vid, "section": sec, "ref": src, "lineage": lin, "text_source": src, "tool": NORM,
                "row": {"decision_id": vid, "quote": val}, "expect": exp})

# ---------------------------------------------------------------- run the tools
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    cm_rows = td / "cm_vectors.jsonl"
    cm_rows.write_text("\n".join(json.dumps(v["row"], ensure_ascii=False) for v in VEC if v["tool"] == CM) + "\n",
                       encoding="utf-8")
    p = run(CM, cm_rows)
    try:
        rep = json.loads(p.stdout)
    except json.JSONDecodeError:
        rep = None
    check("check_marks: one JSON object", isinstance(rep, dict), (p.stdout[-300:], p.stderr[-300:]))
    flags = rep.get("flags", []) if isinstance(rep, dict) else []
    by = {}
    for f in flags:
        by.setdefault(f.get("decision_id"), set()).add(f.get("rule"))
    for v in VEC:
        if v["tool"] != CM:
            continue
        for rule, fires in v["expect"].items():
            if rule.startswith("note~"):   # Romans T3 (created there, ported here): a flag note must carry this text
                notes_ = [f.get("note", "") for f in flags if f.get("decision_id") == v["id"]]
                check("check_marks %s [%s] %s: a flag note carries %r" % (v["id"], v["section"], v["ref"], rule[5:]),
                      any(rule[5:] in n_ for n_ in notes_) == fires, notes_)
                continue
            got = rule in by.get(v["id"], set())
            check("check_marks %s [%s] %s: %s %s" % (v["id"], v["section"], v["ref"], rule,
                                                      "fires" if fires else "silent"),
                  got == fires, sorted(by.get(v["id"], set())))
    files = []
    for vid, *_rest in NV:
        f = td / (vid + ".json")
        f.write_text(json.dumps([next(v["row"] for v in VEC if v["id"] == vid)], ensure_ascii=False), encoding="utf-8")
        files.append(f)
    p = run(NORM, *files)
    outs = {}
    for line in p.stdout.splitlines():
        try:
            o = json.loads(line)
            outs[o.get("file")] = o
        except json.JSONDecodeError:
            pass
    check("normalizer: one JSON line per file", len(outs) == len(files), (p.stdout[-300:], p.stderr[-300:]))
    for vid, sec, lin, src, val, exp in NV:
        o = outs.get(vid + ".json", {})
        for k_, want in exp.items():
            if k_ == "kind":
                got = bool(o.get("defects")) and o["defects"][0].startswith(want + " ")
                check("normalizer %s [%s]: defect kind %s" % (vid, src, want), got, o.get("defects"))
            elif k_.startswith("src."):
                check("normalizer %s [%s]: ok_sources.%s == %s" % (vid, src, k_[4:], want),
                      o.get("ok_sources", {}).get(k_[4:]) == want, o.get("ok_sources"))
            else:
                check("normalizer %s [%s]: %s == %s" % (vid, src, k_, want), o.get(k_) == want, o)
    # --write: only the fixed run changes
    wf = td / "write_case.json"
    wf.write_text(json.dumps([{"decision_id": "w01", "quote": nfd(rp_run), "note": "kept as written"}],
                             ensure_ascii=False), encoding="utf-8")
    p = run(NORM, "--write", wf)
    back = json.loads(wf.read_text(encoding="utf-8"))
    check("normalizer --write: the NFD run becomes the RP bytes", back[0]["quote"] == rp_run, back[0]["quote"][:40])
    check("normalizer --write: LF line ends only, no CR byte (K2-D5, E-73)", b"\r" not in wf.read_bytes())
    check("normalizer --write: other fields untouched", back[0]["note"] == "kept as written"
          and back[0]["decision_id"] == "w01", back[0])
    # John's T3 --write case (ported): an SBLGNT-only NFD run becomes the SBL bytes (fixed_from_sbl)
    wf2 = td / "write_case_sbl.json"
    wf2.write_text(json.dumps([{"decision_id": "w02", "quote": nfd(sbn_run)}], ensure_ascii=False), encoding="utf-8")
    p = run(NORM, "--write", wf2)
    back2 = json.loads(wf2.read_text(encoding="utf-8"))
    check("normalizer --write: an SBLGNT-only NFD run becomes the SBL bytes", back2[0]["quote"] == sbn_run,
          back2[0]["quote"][:40])
    # Romans T3 (created there, ported here) and Acts T3 (w06, w07, created): in a verse where RP and SBLGNT differ, in
    # a verse SBLGNT does not print (RP's 24:7) and at 19:41's words inside SBLGNT 19:40, --write supplies the bytes of
    # the witness that carries the run: RP's for an RP-only run, SBLGNT's for an SBLGNT-only one
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", dox_run), ("w06", r247_run), ("w07", s1940_run)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": nfd(run_)}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the NFD run becomes the carrying witness's bytes" % wid_, b_[0]["quote"] == run_,
              b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    # Acts T3 (created): the WEB source file Acts_web.usfm is refused too
    for arg in [BOOKDIR / w_ for w_ in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm")] + \
               [td / w_ for w_ in ("ACTS_RP.TXT", "ACTS_SBL.TXT", "acts_web_clean.TXT", "ACTS_WEB.USFM")]:
        p = run(NORM, arg)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer refuses witness argument %s" % arg.name, p.returncode == 2 and o.get("refused"), p.stdout[-200:])
    # Romans T3 (created there, ported here): a witness argument beside a real file refuses the whole run before anything is read or
    # written, and a bare witness name is refused before it is resolved or read
    good = td / "good.json"
    good.write_text(json.dumps([{"decision_id": "r02", "quote": nfd(rp_run)}], ensure_ascii=False), encoding="utf-8")
    before = good.read_bytes()
    for w_ in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm"):
        p = run(NORM, "--write", good, BOOKDIR / w_)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer --write refuses %s beside a real file and writes nothing" % w_,
              p.returncode == 2 and o.get("refused") and good.read_bytes() == before, p.stdout[-200:])
        p = run(NORM, w_, cwd=td)
        check("normalizer refuses the bare name %s (relative, never read)" % w_,
              p.returncode == 2 and '"refused"' in p.stdout, p.stdout[-200:])
VEC.append({"id": "w01", "section": "write path", "ref": "Acts_rp.txt %d:%d" % k_rp, "lineage": JL(522, PC(383)),
            "text_source": "Acts_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": JL(525, PC(385)) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Acts_sbl.txt %d:%d" % k_sbn, "lineage": JL(527, C),
            "text_source": "Acts_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, k_w, src_w, lin_w in (("w03", k_rpd2, "Acts_rp.txt", RC), ("w04", k_sbd, "Acts_sbl.txt", RC),
                                ("w05", k_dox2, "Acts_rp.txt", RC), ("w06", k_247, "Acts_rp.txt", NEW),
                                ("w07", k_s40, "Acts_sbl.txt", NEW)):
    VEC.append({"id": wid_, "section": "write path (Acts)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": lin_w,
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Acts)", "ref": "each witness beside a real file, with --write",
            "lineage": RC + " (extended to Acts_web.usfm)", "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Acts)", "ref": "each witness by bare relative name",
            "lineage": RC + " (extended to Acts_web.usfm)", "text_source": "name only (never read)", "tool": NORM})
VEC.append({"id": "r04", "section": "witness refusal (Acts)", "ref": "Acts_web.usfm by path and by case-folded name",
            "lineage": NEW, "text_source": "path only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the SBLGNT face (T3, Acts)
WV, RV, SV = sorted(WEB_VERSES), sorted(RP_VERSES), sorted(SBL_VERSES)
check("verse counts: 1004 WEB verses over 28 chapters (verse_inventory counts), 1005 RP, 1002 SBLGNT",
      (len(WV), len(RV), len(SV), len(acts_lib.VERSE_COUNT), sum(acts_lib.VERSE_COUNT.values())) == (1004, 1005, 1002, 28, 1004)
      and (len(RPV), len(SBLV)) == (1005, 1002), (len(WV), len(RV), len(SV)))
cnt_ne = {c: (acts_lib.VERSE_COUNT[c], max(v for cc, v in WV if cc == c)) for c in acts_lib.VERSE_COUNT
          if acts_lib.VERSE_COUNT[c] != max(v for cc, v in WV if cc == c)}
check("a count is not a last verse: chapters 8, 15 and 24 count 39, 40 and 26 WEB verses numbered to 40, 41 and 27",
      cnt_ne == {8: (39, 40), 15: (40, 41), 24: (26, 27)}, cnt_ne)
check("the faces: RP minus WEB is 24:7; WEB minus SBLGNT is 19:41 and 28:29; SBLGNT prints nothing RP lacks",
      sorted(RP_VERSES - WEB_VERSES) == [(24, 7)] and sorted(WEB_VERSES - SBL_VERSES) == [(19, 41), (28, 29)]
      and not (SBL_VERSES - RP_VERSES) and set(RPV) == RP_VERSES and set(SBLV) == SBL_VERSES)
bad_id = [p_ for p_ in WV if not (acts_lib.web_to_greek(*p_) == p_ and acts_lib.greek_to_web(*p_) == p_
                                  and acts_lib.mt_to_web_all(*p_) == [p_] and acts_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings hold over every WEB verse (1004: web_to_greek, greek_to_web, mt_to_web_all, web_to_mt)",
      len(WV) == 1004 and not bad_id, bad_id[:5])
brk = [p_ for p_ in RV if not (acts_lib.web_to_greek(*p_) == p_ and acts_lib.greek_to_web(*p_) == p_
                               and acts_lib.mt_to_web_all(*p_) == [p_])]
check("over the 1005 RP verses those equalities break only at 24:7 (no WEB verse: each mapping is None or [])",
      brk == [(24, 7)] and acts_lib.web_to_greek(24, 7) is None and acts_lib.greek_to_web(24, 7) is None
      and acts_lib.mt_to_web_all(24, 7) == [], brk)
check("sbl_prints is False only at 19:41, 24:7 and 28:29 over the RP face, and matches Acts_sbl.txt at every verse",
      SBL_GAP == [(19, 41), (24, 7), (28, 29)]
      and all(acts_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in RV + sorted(acts_lib.WEB_EMPTY)), SBL_GAP)
check("sbl_ref: 19:41 -> 19:40 (its words close SBLGNT 19:40), itself on the SBLGNT face, None at 24:7, 28:29, 8:37, 15:34",
      acts_lib.sbl_ref(19, 41) == (19, 40) and all(acts_lib.sbl_ref(*p_) == p_ for p_ in SV)
      and all(acts_lib.sbl_ref(*p_) is None for p_ in ((24, 7), (28, 29), (8, 37), (15, 34))))
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
# Acts T3F (created): the loaded mark sets, entry by entry. build_marks is fed each pmarks_Acts.json list ALONE, so no
# set can mask a drop from another (24:10 is an RP start and an RP mid-verse pilcrow; a WEB start and a WEB mid-verse
# mark can share a key): each must come back as exactly its own entries under exactly its own type. Then the module's
# own load path (its load_pmarks, then build_marks) is compared per type both ways, and MIDVERSE per face.
for f3_name, f3_field, f3_t in (("RP verse-start pilcrows", "rp_paragraph_starts", "RP"),
                                ("RP mid-verse pilcrows", "rp_paragraph_midverse", "RP"),
                                ("WEB paragraph starts", "web_paragraph_starts", "WEB"),
                                ("WEB mid-verse starts", "web_paragraph_midverse", "WEB"),
                                ("SBLGNT sign sites", "sbl_variant_sites", "SBL")):
    f3_want = set(pm[f3_field])
    f3_lm = _cmm.build_marks({f3_field: pm[f3_field]})
    f3_got = {k_ for k_, ts_ in f3_lm.items() if f3_t in ts_}
    f3_odd = {k_: ts_ for k_, ts_ in f3_lm.items() if ts_ != [f3_t]}
    check("Acts T3F loaded set, %s: build_marks reads each of the %d %s entries as %s and nothing else, entry by entry"
          % (f3_name, len(f3_want), f3_field, f3_t), f3_got == f3_want and not f3_odd,
          {"missing": sorted(f3_want - f3_got)[:12], "extra": sorted(f3_got - f3_want)[:12], "odd": sorted(f3_odd.items())[:6]})
F3_LM = _cmm.build_marks(_cmm.load_pmarks())
for f3_t, f3_want in (("RP", RPS | RPM), ("WEB", WEB), ("SBL", SBL)):
    f3_got = {k_ for k_, ts_ in F3_LM.items() if f3_t in ts_}
    check("Acts T3F loaded set on the module's own load path (load_pmarks, build_marks), %s: equal to pmarks_Acts.json "
          "both ways, entry by entry (%d)" % (f3_t, len(f3_want)), f3_got == f3_want,
          {"missing": sorted(f3_want - f3_got)[:12], "extra": sorted(f3_got - f3_want)[:12]})
check("Acts T3F loaded set: the module's load carries the types RP, WEB and SBL and no other",
      {x_ for ts_ in F3_LM.values() for x_ in ts_} == {"RP", "WEB", "SBL"}, sorted({x_ for ts_ in F3_LM.values() for x_ in ts_}))
for f3_t, f3_field in (("RP", "rp_paragraph_midverse"), ("WEB", "web_paragraph_midverse")):
    check("Acts T3F loaded set: MIDVERSE[%s] equals %s, entry by entry (%d)" % (f3_t, f3_field, len(set(pm[f3_field]))),
          set(_cmm.MIDVERSE[f3_t]) == set(pm[f3_field]), sorted(set(_cmm.MIDVERSE[f3_t]) ^ set(pm[f3_field]))[:12])
for face_, vs_ in (("WEB", WV), ("RP", RV), ("SBLGNT", SV)):
    bad_r = [p_ for p_ in vs_ if _cmm.readings(*p_) != [p_]]
    check("check_marks.readings over all %d %s verses is the one direct pair" % (len(vs_), face_),
          len(vs_) == {"WEB": 1004, "RP": 1005, "SBLGNT": 1002}[face_] and not bad_r, bad_r[:5])
# Acts T3 (created): readings per zone kind, exhaustively
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout, identity_throughout false, 9 zones of five kinds matching acts_lib",
      OM.get("identity_throughout") is False and OM.get("ref_offset_zero_throughout") is True
      and len(OM.get("zones", [])) == 9 and all(z_.get("offset") == 0 for z_ in OM["zones"])
      and zk == {"web_empty_marker": set(acts_lib.WEB_EMPTY), "absent_in_sbl": set(acts_lib.SBL_ABSENT),
                 "rp_separate_file_only": set(acts_lib.RP_SEPARATE_ONLY),
                 "rp_alternate_file_differs": set(acts_lib.RP_SEPARATE_DIFFERS),
                 "sbl_renumbered": set(acts_lib.SBL_RENUMBERED)}, {k_: sorted(v_) for k_, v_ in zk.items()})
ZEXP = {(8, 37): [], (15, 34): [], (24, 7): [(24, 7)], (28, 29): [(28, 29)], (24, 6): [(24, 6)], (24, 8): [(24, 8)],
        (19, 41): [(19, 41)], (19, 40): [(19, 40)]}
check("readings per zone kind: web_empty_marker 8:37 and 15:34 -> []; 24:7 (web_empty_marker, absent_in_sbl, "
      "rp_separate_file_only) -> its RP pair; 28:29 (absent_in_sbl), 24:6 and 24:8 (rp_alternate_file_differs), 19:41 "
      "(sbl_renumbered) and its SBLGNT host 19:40 -> the one pair",
      all(_cmm.readings(*p_) == e_ for p_, e_ in ZEXP.items()), {cv(p_): _cmm.readings(*p_) for p_ in ZEXP})
check("the zone verses on each face: 8:37 and 15:34 on none; 24:7 on RP only; 19:41 and 28:29 on WEB and RP, not SBLGNT",
      all(p_ not in RP_VERSES | WEB_VERSES | SBL_VERSES for p_ in ((8, 37), (15, 34)))
      and (24, 7) in RP_VERSES and (24, 7) not in WEB_VERSES and (24, 7) not in SBL_VERSES
      and all(p_ in WEB_VERSES and p_ in RP_VERSES and p_ not in SBL_VERSES for p_ in ((19, 41), (28, 29))))
check("the web_empty_markers (8:37, 15:34, 24:7): no WEB verse maps them, SBLGNT prints none, RP prints only 24:7 (its "
      "separate file), and the inventory does not count them", EMPTY_ == [(8, 37), (15, 34), (24, 7)] and all(
          acts_lib.web_to_greek(*p_) is None and not acts_lib.sbl_prints(*p_) and p_ not in SBLV
          and (p_ in RPV) == (p_ in acts_lib.RP_SEPARATE_ONLY) for p_ in EMPTY_)
      and sum(acts_lib.VERSE_COUNT.values()) == len(WV), EMPTY_)
check("language_of is Greek at every WEB verse (no language zone)", {acts_lib.language_of(*p_) for p_ in WV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U387 = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if chr(0x0387) in t_)
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if chr(0x037E) in t_)
check("the only non-NFC witness verse is the GREEK ANO TELEIA one (%s), as the normalizer's letters_nfc states; no "
      "witness carries GREEK QUESTION MARK" % U387, P_SINGLE == U387 and len(U387) == 1 and not U37E, (P_SINGLE, U387, U37E))
web_text = (BOOKDIR / "Acts_web_clean.txt").read_text(encoding="utf-8")
HEB_RANGE = "[" + chr(0x0590) + "-" + chr(0x05FF) + "]"
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search(HEB_RANGE, t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in acts_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Acts witness (the predecessor's double-bracket arms stay disabled)", not dbl, dbl)
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Acts witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
check("WEB footnotes: 62 bare [fn] markers on the 60 web_footnote_verses entries (9:29 and 27:28 carry two), the clean "
      "text carrying markers only; each empty marker is a line '[v] N [fn]' and a footnote verse",
      web_text.count("[fn]") == sum(pm["web_footnote_verses"].values()) == 62 and len(pm["web_footnote_verses"]) == 60
      and all("[v] %d [fn]" % p_[1] in web_text.splitlines() and key(*p_) in pm["web_footnote_verses"] for p_ in EMPTY_),
      web_text.count("[fn]"))
check("pmarks counts (RP 100 + 10 mid-verse, WEB 271 + 22 mid-verse, SBL 677, RP-SBL differences 689, WEB footnotes 60, "
      "81 starts shared by RP and WEB)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["rp_sbl_differences"]), len(pm["web_footnote_verses"]), len(RPS & WEBS))
      == (100, 10, 271, 22, 22, 677, 689, 60, 81), (len(RPS), len(RPM), len(WEBS), len(SBL)))
off_web = sorted(k_ for k_ in WEBS if tuple(int(x) for x in k_.split(".")[1:]) not in WEB_VERSES)
check("one WEB start stands off the WEB face, at the empty marker 8:37 (kept as pmarks_Acts.json holds it; 270 on "
      "printed verses)", off_web == [key(8, 37)] and len(WEBS) - len(off_web) == 270, off_web)
check("every RP key stands on the WEB face (no RP mark at 24:7) and every SBL key on the SBLGNT face",
      all(tuple(int(x) for x in k_.split(".")[1:]) in WEB_VERSES for k_ in RP)
      and all(acts_lib.sbl_prints(*tuple(int(x) for x in k_.split(".")[1:])) for k_ in SBL))
check("the one RP mid-verse pilcrow that is also an RP start is 24:10", sorted(RPM & RPS) == [key(24, 10)], sorted(RPM & RPS))
check("every RP mid-verse pilcrow stands strictly inside its RP body (0 < offset < body length); RP and WEB share the "
      "mid-verse verses 9:19 and 10:23 only",
      all(0 < off_ < len(RPV[tuple(int(x) for x in k_.split(".")[1:])]) for k_, off_ in pm["rp_paragraph_midverse"].items())
      and sorted(set(pm["rp_paragraph_midverse"]) & set(pm["web_paragraph_midverse"])) == sorted([key(9, 19), key(10, 23)]),
      pm["rp_paragraph_midverse"])

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling|\bRom\b|Romans|rom_lib|\bJohn\b", re.I)
# Acts T3: the measured Acts figures the tools may state - the counts (1004 WEB, 1005 RP and 1002 SBLGNT verses; 28
# chapters; 100 RP starts and 10 mid-verse; 271 WEB starts, 270 on printed verses, and 22 mid-verse; 677 SBLGNT sign
# verses; 689 RP-SBLGNT differences; 60 footnote verses with 62 markers; 81 shared starts), the zone verse numbers
# (8:36-38, 15:34, 19:40-41, 24:6-8, 28:29), the chapter counts and last numbers (8: 39/40, 15: 40/41, 24: 26/27,
# chapter 1 ends at 26), the mid-verse pilcrow verses (7:2, 9:19, 10:23, 10:34, 13:16, 15:7, 15:13, 20:18, 24:2,
# 24:10) and the U+037E verse (SBLGNT 3:25)
MEASURED = {1004, 1005, 1002, 28, 100, 10, 271, 270, 22, 677, 689, 60, 62, 81, 36, 37, 38, 15, 34, 19, 40, 41, 24, 29,
            39, 26, 27, 23, 13, 16, 20, 18, 25}
PRED_TOTALS = {357, 437, 879, 878, 433, 430}   # lineage: the predecessor verse totals (Dan 357, 1Cor 437, John 879/878, Romans 433/430); no string may carry one
parity, read_by, figures, sha = {}, {}, [], {}
for tool in (CM, NORM, SUITE):
    src = (TOOLS / tool).read_bytes()
    sha[tool] = hashlib.sha256(src).hexdigest()
    text = src.decode("utf-8")
    tree = ast.parse(text)
    used = set()
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module)
            if node.module == "acts_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "acts_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(acts_lib, n))
    parity[tool] = {"acts_lib_names_used": sorted(used), "missing": missing}
    check("%s: every acts_lib name it uses exists" % tool, not missing, missing)
    check("%s: no dan_lib import" % tool, "dan_lib" not in imports, sorted(imports))
    consts = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    read_by[tool] = sorted(s for s in consts if re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", s))
    lines = text.splitlines()
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.NUMBER:
            nums, emitted, where = [tok.string], False, "number"
        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # Romans T3 (created there, ported here): comments too (E-65: tokenize sees them)
            nums = re.findall(r"(?<![\w.])\d{2,}(?![\w])", tok.string)
            emitted, where = tok.type == tokenize.STRING, ("string" if tok.type == tokenize.STRING else "comment")
        else:
            continue
        for s in nums:
            try:
                n = int(s)
            except ValueError:
                continue
            if n < 10:
                continue
            line = lines[tok.start[0] - 1]
            cls = "lineage" if LINEAGE_LINE.search(line) else ("acts_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "acts_measured": "keep: measured Acts figure"}.get(
                cls, {"number": "keep: code constant (window/limit), not a book figure", "string": "review",
                      "comment": "review (a comment, never emitted)"}[where])
            figures.append({"tool": tool, "line": tok.start[0], "number": n, "class": cls, "emitted": emitted,
                            "where": where, "action": action})
    check("%s: no predecessor verse total in any string" % tool,
          not any(f["number"] in PRED_TOTALS and f["emitted"] and f["tool"] == tool for f in figures))
suite_consts = {n.value for n in ast.walk(ast.parse((TOOLS / SUITE).read_text(encoding="utf-8")))
                if isinstance(n, ast.Constant) and isinstance(n.value, str)}
check("suite runs normalize_greek_in_json.py, not the Hebrew normalizer",
      "normalize_greek_in_json.py" in suite_consts and "normalize_hebrew_in_json.py" not in suite_consts)
check("suite has no language_zones member", "check_language_zones.py" not in suite_consts)
check("suite sums the Greek tier keys", {"sbl_unsigned", "mention", "fixed", "defect_count"} <= suite_consts)
# K2-D6: a Python child started without -B caches acts_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_acts.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Acts port) is not installed yet.
no_b = [f.name for f in [TOOLS / t for t in (CM, NORM, SUITE)] + [HERE / t for t in INSTALLED]
        if re.search(r"sys\.executable,\s*str\(", f.read_text(encoding="utf-8"))]
check("no tool starts a Python child without -B (K2-D6)", not no_b, no_b)
# K2-D3: the brief checker must discover every member the suite registers, by run( or run_each(
# The brief checker is an installed tool (INSTALLED) and reads the suite that sits beside it, so both sides
# of this pair come from HERE, whatever --tools-dir names (a separate --tools-dir holds no brief checker).
suite_members = {k.value for d in ast.walk(ast.parse((HERE / SUITE).read_text(encoding="utf-8")))
                 if isinstance(d, ast.Dict) for k, v in zip(d.keys, d.values)
                 if isinstance(k, ast.Constant) and isinstance(v, ast.Call)
                 and getattr(v.func, "id", "") in ("run", "run_each")}
with tempfile.TemporaryDirectory() as td2:
    no_duty = Path(td2) / "no_duty.md"
    no_duty.write_bytes(b"a brief that names no duty\n")
    p = subprocess.run([sys.executable, "-B", str(HERE / "check_brief_vs_suite.py"), str(no_duty)],
                       capture_output=True, text=True, encoding="utf-8", env=ENV)
listed = set(re.findall(r"^  .{14} (\w+)", p.stdout, re.M))
check("brief checker lists every suite member (K2-D3)", suite_members and suite_members <= listed,
      sorted(suite_members - listed))
check("brief checker maps greek_normalize_dryrun to a duty (K2-D3)",
      re.search(r"^  DUTY MISSING\s+greek_normalize_dryrun ", p.stdout, re.M), p.stdout[-400:])
read_by["acts_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "acts_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v[k] for k in ("id", "section", "ref", "lineage", "text_source", "tool")} for v in VEC],
        "disabled": DISABLED, "acts_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
