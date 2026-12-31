#!/usr/bin/env python3
"""_test_marks_tools_matt.py - T3 (matt_p0_toolport_t3_a1#e1) test of the three Matthew ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Matt_rp.txt / Matt_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Matt.json and matt_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' with its line in the Romans test it is ported from (SRCR) and that test's own lineage for it (its line in the
John test, SRC0, the 1Cor test SRC1, the predecessor test DANTEST, or 'created' in John or in the Romans test), or
'created' (written for Matthew by this lane).

Usage: _test_marks_tools_matt.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). matt_lib, greek_lib and
               the Matthew data always come from this file's directory and its parent (PYTHONPATH), so a deliberately
               broken copy of a tool can be tested alone.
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
import matt_lib  # noqa: E402
from matt_lib import GREEK_RUN, LAST_VERSE, SIGLA, bounded_in, nfc, strip_accents  # noqa: E402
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
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test the Romans test was ported from (its T3)
SRCR = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the test this one is ported from (Matt T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Romans-T3 lineage, kept: a vector the Romans test carried from John's test (its line n there, SRC0)."""
    return "ported: %s line %d (John lineage: %s)" % (SRC0, n, prior)


def RL(n, prior):
    """Matt T3: a vector carried from the Romans test (its line n there, SRCR), with that test's own lineage for it."""
    return "ported: %s line %d (Romans lineage: %s)" % (SRCR, n, prior)

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Matt.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Matt, re-measured: the one, 1:6 at RP body offset 43, inside the genealogy): a mid-verse RP pilcrow is claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]


def key(c, v):
    return "Matt.%d.%d" % (c, v)


def nxt(c, v):
    return (c, v + 1) if v < LAST_VERSE[c] else ((c + 1, 1) if c + 1 in LAST_VERSE else None)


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
rp_int = first(lambda c, v: key(c, v) in RP and v >= 3 and v + 3 <= LAST_VERSE[c]
               and none_in(RP, c, v - 2, v - 1) and none_in(RP, c, v + 1, v + 3), "rp_interior")
web_int = first(lambda c, v: key(c, v) in WEBS and v >= 2 and v + 2 <= LAST_VERSE[c]
                and none_in(RP, c, v - 1, v + 2), "web_interior")
q_span = first(lambda c, v: v + 5 <= LAST_VERSE[c] and none_in(RP, c, v, v + 5), "quiet_span")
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
cmv("typed claims", RL(149, JL(144, PC(133))), "RP pilcrow at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv("typed claims", RL(150, JL(145, PC(134))), "WEB paragraph at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": True}, ref=key(*rp_only))
cmv("typed claims", RL(151, JL(146, PC(135))), "WEB paragraph at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv("typed claims", RL(152, JL(147, PC(136))), "RP pilcrow at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", RL(153, JL(148, PC(137))), "A pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", RL(154, JL(149, PC(138))), "SBL critical sign at %s." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv("W1 keying", RL(155, JL(150, PC(139))), "SBL critical sign at %s." % cv(sbl_w1), {"paragraph_mark_claim": True}, ref=key(*sbl_w1))
cmv("W1 keying", RL(156, JL(151, PC(140))), "RP pilcrow at %s." % cv(w1_start), {"paragraph_mark_claim": False}, ref=key(*w1_start))
cmv("typed claims", RL(157, JL(152, PC(141))), "RP pilcrow at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
mid = tuple(int(x) for x in pm["web_paragraph_midverse"][0].split(".")[1:])
cmv("typed claims", RL(159, JL(154, PC(143))), "WEB paragraph at %s (mid-verse)." % cv(mid), {"paragraph_mark_claim": False}, ref=key(*mid))
cmv("symmetry", RL(160, JL(155, PC(144))), "RP pilcrow at %s opens the second paragraph." % cv(rp_int),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_RP)
cmv("symmetry", RL(162, JL(157, PC(146))), "The argument turns here.", {"mark_symmetry_gap": True}, span=SPAN_RP)
cmv("typed absence", RL(163, JL(158, PC(147))), "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_RP)
cmv("typed absence", RL(164, JL(159, PC(148))), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_WEB)
cmv("typed absence", RL(166, JL(161, PC(150))), "No WEB paragraph stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_WEB)
cmv("typed absence", RL(167, JL(162, PC(151))), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_Q)
cmv("typed absence", RL(169, JL(164, PC(153))), "No petuchah or setumah stands in this span.",
    {"false_mark_absence_claim": False, "paragraph_mark_claim": False}, span=SPAN_Q)
q, qd = cv(quiet), cvd(quiet)
H = "Hebrew arms (empty in Matt)"
cmv(H, RL(173, JL(168, PC(157))), "A petuchah follows %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RL(174, JL(169, PC(158))), "A setumah stands here.", {"paragraph_mark_claim": True})
cmv(H, RL(175, JL(170, PC(159))), "The ketiv at %s differs from the qere." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RL(176, JL(171, PC(160))), "No K/Q touches this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
cmv(H, RL(177, JL(172, PC(161))), "The puncta extraordinaria sit at %s." % q, {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv(H, RL(178, JL(173, PC(162))), "No puncta stand in this span.", {"puncta_claim_in_ezek": False, "false_puncta_absence_claim": False},
    span=SPAN_Q)
cmv(H, RL(180, JL(175, PC(164))), "A small nun stands at %s." % q, {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv(H, RL(181, JL(176, PC(165))), "Selah closes the unit.", {"selah_claim_in_jer": True})
cmv(H, RL(182, JL(177, PC(166))), "An inverted nun stands at %s." % q, {"nonexistent_seg_claim_in_jer": True}, ref=key(*quiet))
cmv(H, RL(183, JL(178, PC(167))), "A paseq at %s divides the clause." % q, {"paseq_false_presence": True}, ref=key(*quiet))
P = "ported: " + DANTEST
cmv("ported §2", RL(185, JL(180, PD(169))) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Matt.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", RL(187, JL(182, PD(171))) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Matt.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", RL(189, JL(184, PD(173))) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", RL(190, JL(185, PD(174))) + " §2 lines 124-140 (mark type setumah; Matt has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", RL(192, JL(187, PD(176))) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", RL(196, JL(191, PD(180))) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", RL(198, JL(193, PD(182))) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Matt)",
    "the editorial note at %s records a ketiv/qere relative to BHS" % q, {"kq_claim": True}, ref=key(*quiet))
cmv("ported §4", RL(200, JL(195, PD(184))) + " §4 lines 244-275 (span_covers_no_site_red)", "The puncta in this span carry the point.",
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
cmv("ported §5", RL(202, JL(197, PD(186))) + " §5 lines 318-330 (t1_02)", "the puncta extraordinaria sit at %s in this span" % q,
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
# every site of every type, one row each (created): each type accepted at its own sites; RP never taken from WEB
for k in sorted(RP):
    cmv("every RP start", RL(206, JL(201, PC(190))), "RP pilcrow at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(WEB):
    cmv("every WEB start", RL(208, JL(203, PC(192))), "WEB paragraph at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(SBL):
    cmv("every SBL site", RL(210, JL(205, PC(194))), "SBL critical sign at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for c_, v_ in ALLV:
    if key(c_, v_) in WEBS and key(c_, v_) not in RP and ks(nxt(c_, v_)) not in RP:
        cmv("WEB-only start is no RP claim", RL(213, JL(208, PC(197))), "RP pilcrow at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))

# ---------------------------------------------------------------- T3 vectors created in John, ported here (fixtures chosen by code)
def pcv(k):
    return k.split(".", 1)[1].replace(".", ":")


for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", RL(222, JL(217, C)), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
mid_rp = [p for p in ALLV if key(*p) in RPM and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: an RP mid-verse pilcrow with no RP start before it (Matt: 1:6, inside the genealogy; the row ends at the "
      "mid-verse verse, and an RP start at its close seam, if any, is disclosed too)", mid_rp, sorted(RPM))
if mid_rp:
    m_ = mid_rp[0]
    SPAN_M = "%s-%s" % (key(m_[0], m_[1] - 1), key(*m_))
    FIXTURES["span_rp_midverse"] = SPAN_M
    seam_ = nxt(*m_)
    seam_txt = (" The next RP pilcrow, at %s, opens the next row." % cv(seam_)) if ks(seam_) in RP else ""
    RE_M = " (re-pointed: the span ends at the mid-verse verse; an RP start at its close seam, if any, is disclosed too)"
    cmv("symmetry (RP mid-verse)", RL(233, JL(225, C)) + RE_M, "The discourse turns here.", {"mark_symmetry_gap": True}, span=SPAN_M)
    cmv("symmetry (RP mid-verse)", RL(234, JL(226, C)) + RE_M,
        "RP pilcrow at %s (mid-verse) opens the next paragraph.%s" % (cv(m_), seam_txt),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M)
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", RL(238, JL(229, C)), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (John's lane, kept by the predecessor test and for Matt): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, RL(242, JL(233, C)), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = [p for p in ALLV if not matt_lib.sbl_prints(*p)]
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", RL(246, JL(237, C)), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
for p in SBL_GAP:
    cmv("SBLGNT does not print the verse", RL(249, JL(240, C)), "SBL critical sign at %s." % cv(p), {"paragraph_mark_claim": True},
        ref=key(*p))
    cmv("SBLGNT does not print the verse", RL(251, JL(242, C)), "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": False},
        ref=key(*p))
# Matt T3: the John section on its double-bracketed passage (John test lines 244-259), disabled by the Romans test, stays
# disabled: matt_lib defines DOUBLE_BRACKETS, but no Matthew witness carries one (checked below). Each vector is disabled.
PA_WHY = ("no Matthew instance: no Matthew witness carries a double bracket (U+27E6 or U+27E7; the test's own check "
          "'no double bracket in any Matthew witness')")
DISABLED_CM = [{"lineage": RL(rl_, JL(n_, C)), "what": w_, "reason": PA_WHY} for rl_, n_, w_ in (
    (258, 248, "check_marks: RP pilcrow at each RP start inside the double-bracketed passage (pass)"),
    (259, 252, "check_marks: RP pilcrow at a non-start inside that passage (RED)"),
    (260, 254, "check_marks: a sentence about SBLGNT's double brackets is no mark claim (pass)"),
    (261, 258, "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)"))]

# ---------------------------------------------------------------- Matt T3: the SBLGNT-absent verses and a number past the end
# (re-pointed from the Romans test's created zone vectors, SRCR lines 263-279: the predecessor's zone run and its empty
# WEB marker have no Matthew instance; Matthew's zones are three separate verses SBLGNT does not print, and WEB_EMPTY is
# empty, so a number past the book's last verse takes the no-verse vectors)
ABS = sorted(matt_lib.SBL_ABSENT)
EMPTY_ = sorted(matt_lib.WEB_EMPTY)
END = (28, LAST_VERSE[28] + 1)
check("fixture: SBL_ABSENT is three verses in three chapters, WEB_EMPTY is empty, and the number past chapter 28's "
      "last verse is 28:21", len(ABS) == 3 and len({c_ for c_, _v in ABS}) == 3 and EMPTY_ == [] and END == (28, 21),
      (ABS, EMPTY_, END))
FIXTURES["sbl_absent"] = ", ".join(key(*p) for p in ABS)
FIXTURES["past_end"] = key(*END)
Z = "Matt zones (SBLGNT-absent verses; a number past the end)"
RZ = " (re-pointed from the predecessor's zone verses to each SBLGNT-absent verse)"
for p in ABS:
    # W1 start keying: a claim at N is met by a start at N or N+1
    cmv(Z, RL(271, C) + RZ, "RP pilcrow at %s." % cv(p),
        {"paragraph_mark_claim": key(*p) not in RP and ks(nxt(*p)) not in RP}, ref=key(*p))
    cmv(Z, RL(273, C) + RZ, "WEB paragraph at %s." % cv(p),
        {"paragraph_mark_claim": key(*p) not in WEB and ks(nxt(*p)) not in WEB}, ref=key(*p))
    cmv(Z, RL(275, C) + RZ, "The SBLGNT critical sign at %s marks a variant." % cv(p),
        {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*p))
for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A pilcrow stands at %s."):
    cmv(Z, RL(278, C) + " (re-pointed from the empty WEB marker to a number past the book's last verse)", s_ % cv(END),
        {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*END))
TY = "typed claims (Matt)"
m0 = sorted(RPM)[0]
cmv(TY, RL(282, C), "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, RL(283, C), "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RL(284, C), "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, RL(285, C), "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RL(286, C), "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RL(287, C), "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RL(288, C), "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
SD = "symmetry and absence (Matt SBLGNT-absent spans)"
for p in ABS:
    sp_ = [(p[0], p[1] - 1), p, (p[0], p[1] + 1)]
    span_ = "%s-%s" % (key(*sp_[0]), key(*sp_[-1]))
    FIXTURES["span_sbl_absent_%d_%d" % p] = span_
    rel_ = sorted(key(*q) for q in sp_ + [nxt(*sp_[-1])] if q and key(*q) in RP)   # start keying: onset, interior, close seam
    cmv(SD, RL(296, C) + RZ, "The argument turns here.", {"mark_symmetry_gap": bool(rel_)}, span=span_)
    if rel_:
        cmv(SD, RL(297, C) + RZ, " ".join("The RP pilcrow at %s opens a paragraph." % pcv(k_) for k_ in rel_),
            {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=span_)
    cmv(SD, RL(299, C) + RZ, "No SBL sign stands in this span.",
        {"false_mark_absence_claim": any(key(*q) in SBL for q in sp_)}, span=span_)
cmv(H, RL(301, C), "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RL(302, C), "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RL(304, C), "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RL(305, C), "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)

# ---------------------------------------------------------------- Matt T3 check_marks vectors (created; fixtures chosen by code)
MC = "Matt T3 (created)"
c_rp = first(lambda c, v: c >= 20 and key(c, v) in RPS, "created rp start")
c_non = first(lambda c, v: c >= 20 and key(c, v) not in RP and ks(nxt(c, v)) not in RP, "created non-rp")
c_web = first(lambda c, v: c >= 20 and key(c, v) in WEBS and key(c, v) not in RP and ks(nxt(c, v)) not in RP,
              "created web-only")
c_sbl = first(lambda c, v: c >= 20 and key(c, v) in SBL, "created sbl site")
c_nsbl = first(lambda c, v: c >= 20 and key(c, v) not in SBL and matt_lib.sbl_prints(c, v), "created sbl non-site")
c_sym = first(lambda c, v: c >= 20 and key(c, v) in RPS and v >= 2 and v + 2 <= LAST_VERSE[c]
              and none_in(RP, c, v - 1, v - 1) and none_in(RP, c, v + 1, v + 2), "created symmetry")
A18 = (18, 11)
check("fixture: 18:11 is SBLGNT-absent and no RP pilcrow stands at it or at the verse after it",
      A18 in ABS and key(*A18) not in RP and ks(nxt(*A18)) not in RP, A18)
FIXTURES.update({"created_rp": key(*c_rp), "created_non_rp": key(*c_non), "created_web_only": key(*c_web),
                 "created_sbl_site": key(*c_sbl), "created_sbl_non_site": key(*c_nsbl)})
cmv(MC, C, "RP pilcrow at %s." % cv(c_rp), {"paragraph_mark_claim": False}, ref=key(*c_rp))
cmv(MC, C, "RP pilcrow at %s." % cv(c_non), {"paragraph_mark_claim": True}, ref=key(*c_non))
for k_ in sorted(RPM):
    cmv(MC, C, "The RP pilcrow inside %s stands mid-verse." % pcv(k_), {"paragraph_mark_claim": False}, ref=k_)
cmv(MC, C, "WEB paragraph at %s." % cv(c_web), {"paragraph_mark_claim": False}, ref=key(*c_web))
cmv(MC, C, "RP pilcrow at %s." % cv(c_web), {"paragraph_mark_claim": True}, ref=key(*c_web))
cmv(MC, C, "SBL critical sign at %s." % cv(c_sbl), {"paragraph_mark_claim": False}, ref=key(*c_sbl))
cmv(MC, C, "SBL critical sign at %s." % cv(c_nsbl), {"paragraph_mark_claim": True}, ref=key(*c_nsbl))
cmv(MC, C, "An SBLGNT critical sign stands at %s." % cv(A18),
    {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*A18))
for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A paragraph mark stands at %s."):
    cmv(MC, C, s_ % cv(END), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*END))
SPAN_C = "%s-%s" % (key(c_sym[0], c_sym[1] - 1), key(c_sym[0], c_sym[1] + 1))
FIXTURES["span_created_symmetry"] = SPAN_C
cmv(MC, C, "The unit turns on its second verse.", {"mark_symmetry_gap": True}, span=SPAN_C)
cmv(MC, C, "The RP pilcrow at %s opens the second paragraph." % cv(c_sym),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_C)
cmv(MC, C, "RP pilcrow at %s." % cv(A18), {"paragraph_mark_claim": True}, ref=key(*A18))
cmv(MC, C, "A petuchah stands at %s." % cv(c_non), {"paragraph_mark_claim": True}, ref=key(*c_non))
cmv(MC, C, "No petuchah stands at %s." % cv(c_non), {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    ref=key(*c_non))
cmv(MC, C, "The ketiv at %s reads otherwise than the qere." % cv(c_non), {"kq_claim": True}, ref=key(*c_non))
cmv(MC, C, "No ketiv stands at %s." % cv(c_non), {"kq_claim": False, "false_kq_absence_claim": False}, ref=key(*c_non))

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = matt_lib._read_tsv("Matt_rp.txt")
SBLV = matt_lib._read_tsv("Matt_sbl.txt")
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
    ("n01", "tiers", RL(398, JL(352, PC(291))), "Matt_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", RL(399, JL(353, PC(292))), "Matt_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", RL(400, JL(354, PD(293))) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Matt_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", RL(402, JL(356, PC(295))), "Matt_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", RL(404, JL(358, PC(297))), "Matt_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", RL(405, JL(359, PC(298))), "Matt_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", RL(407, JL(361, PD(300))) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Matt_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", RL(409, JL(363, PC(302))), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", RL(410, JL(364, PC(303))) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Matt_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + [
    {"lineage": RL(415, JL(369, PD(308))) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Matt has no K/Q layer; there is no Qere tier"},
    {"lineage": RL(416, JL(370, PD(309))) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": RL(417, JL(371, PD(310))) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in John, ported here (sliced by code)
BR = matt_lib.DOUBLE_BRACKETS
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


# Ported from the predecessor test (created there): the double-bracket fixtures (John test lines 394-414) have no
# Matthew instance either; the fixtures below are sliced by code, each from a verse other than its ported counterpart's
k_dox2, dox_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP if p != k_dox}, 3)
                        if nfd(w) != w and not bounded_in(w, sbl_j)), "rp_sbl_absent_verse")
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


NV2 = [
    ("n10", "tiers", RL(458, JL(417, C)), "Matt_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", RL(460, JL(419, C)), "Matt_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n12", "SBLGNT does not print the verse", RL(462, JL(421, C)), "Matt_rp.txt %d:%d" % k_dox, run_dox,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n13", "tiers", RL(464, JL(423, C)), "Matt_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n19", "SBLGNT-absent verse (RP alone)", RL(466, C) + RZ, "Matt_rp.txt %d:%d (SBLGNT prints no such verse)" % k_dox2,
     dox_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n20", "SBLGNT-absent verse (RP alone)", RL(468, C) + RZ, "Matt_rp.txt %d:%d, NFD" % k_dox2, nfd(dox_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n21", "differing verse", RL(470, C), "Matt_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RL(472, C), "Matt_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RL(474, C), "Matt_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RL(476, C), "Matt_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RL(477, C), "Matt_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RL(479, C), "Matt_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RL(481, C), "Matt_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RL(482, C), "Matt_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
]
# Matt T3 normalizer vectors (created; fixtures sliced by code from chapters 20-28, apart from the ported ones)
USED = {k_rp, k_sbl, k_uns, k_men, k_acc, k_cut, k_sbn, k_rpd, k_dox, k_sg, k_dox2, k_sbd, k_rpd2, k_rp2, k_sg2, k_uns2,
        k_men2}
k_c1, c1_run = pick(((k, w) for k, w in windows(RPV, 3) if k[0] >= 20 and k not in USED and nfd(w) != w and tone(w)),
                    "created rp run")
k_c2, c2_run = pick(((k, w) for k, w in _signed() if k[0] >= 20 and k not in USED), "created sbl signed")
k_c3, c3_run = pick(((k, w) for k, w in _unsigned() if k[0] >= 20 and k not in USED), "created sbl unsigned")
k_c4, c4_run = pick(((k, w) for k, w in windows(RPV, 3) if k[0] >= 20 and k in DIFF and k not in USED
                     and not bounded_in(w, sbl_j)), "created rp differing")
k_c5, c5_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP if p not in (k_dox, k_dox2)}, 3)
                     if nfd(w) != w), "created sbl-absent")
k_c6, c6_run = pick(((k, strip_accents(w)) for k, w in windows(RPV, 2)
                     if k[0] >= 20 and k not in USED and not tone(strip_accents(w)) and strip_accents(w) != w
                     and nowhere(strip_accents(w)) and bounded_in(strip_accents(w), rp_s) and one_run(strip_accents(w))),
                    "created mention")
MN = "Matt T3 (created)"
NV3 = [
    ("n29", MN, C, "Matt_rp.txt %d:%d" % k_c1, c1_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n30", MN, C, "Matt_rp.txt %d:%d, NFD" % k_c1, nfd(c1_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n31", MN, C, "Matt_sbl.txt %d:%d, with its critical sign" % k_c2, c2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n32", MN, C, "Matt_sbl.txt %d:%d, sign removed" % k_c3, c3_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n33", MN, C, "Matt_rp.txt %d:%d (an rp_sbl_differences verse, RP wording only)" % k_c4, c4_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n34", MN, C, "Matt_rp.txt %d:%d (SBLGNT prints no such verse)" % k_c5, c5_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n35", MN, C, "Matt_rp.txt %d:%d, NFD (SBLGNT prints no such verse)" % k_c5, nfd(c5_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n36", MN, C, "Matt_rp.txt %d:%d, accent-stripped" % k_c6, c6_run, {"mention": 1, "defect_count": 0}),
]
NV2 += NV3
for rl_, n_, w_ in ((484, 425, "n14: an SBLGNT run with the opening double bracket"), (484, 427, "n15: that run, bracket left out"),
                    (485, 429, "n16: an SBLGNT run with the closing double bracket"), (485, 431, "n17: that run, bracket left out"),
                    (486, 436, "n18: a run across a double bracket, bracket dropped")):
    DISABLED.append({"lineage": RL(rl_, JL(n_, C)), "what": "normalizer " + w_, "reason": PA_WHY})
NV += NV2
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
            if rule.startswith("note~"):   # (ported mechanism) a flag note must carry this text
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
    # Ported from the predecessor test (created there) and re-pointed: in a verse where RP and SBLGNT differ, and in an
    # SBLGNT-absent verse, --write supplies the bytes of the witness that carries the run: RP's for an RP-only run,
    # SBLGNT's for an SBLGNT-only one
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", dox_run)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": nfd(run_)}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the NFD run becomes the carrying witness's bytes" % wid_, b_[0]["quote"] == run_,
              b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    for arg in [BOOKDIR / w_ for w_ in ("Matt_rp.txt", "Matt_sbl.txt", "Matt_web_clean.txt")] + \
               [td / w_ for w_ in ("MATT_RP.TXT", "MATT_SBL.TXT", "matt_web_clean.TXT")]:
        p = run(NORM, arg)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer refuses witness argument %s" % arg.name, p.returncode == 2 and o.get("refused"), p.stdout[-200:])
    # Ported from the predecessor test (created there): a witness argument beside a real file refuses the whole run before anything is read or
    # written, and a bare witness name is refused before it is resolved or read
    good = td / "good.json"
    good.write_text(json.dumps([{"decision_id": "r02", "quote": nfd(rp_run)}], ensure_ascii=False), encoding="utf-8")
    before = good.read_bytes()
    for w_ in ("Matt_rp.txt", "Matt_sbl.txt", "Matt_web_clean.txt"):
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
    # Matt T3 (created): --write on an NFD run from an SBLGNT-absent verse supplies RP's bytes (RP alone carries it)
    wf6 = td / "write_case_w06.json"
    wf6.write_text(json.dumps([{"decision_id": "w06", "quote": nfd(c5_run)}], ensure_ascii=False), encoding="utf-8")
    run(NORM, "--write", wf6)
    b6 = json.loads(wf6.read_text(encoding="utf-8"))
    check("normalizer --write w06: an NFD run from an SBLGNT-absent verse becomes RP's bytes", b6[0]["quote"] == c5_run,
          b6[0]["quote"][:40])
    # Matt T3 (created): each witness named through tools/.. inside the book directory is refused before it is read
    for w_ in ("Matt_rp.txt", "Matt_sbl.txt", "Matt_web_clean.txt"):
        p = run(NORM, str(BOOKDIR / "tools" / ".." / w_))
        check("normalizer refuses %s named through tools/.. (r04)" % w_, p.returncode == 2 and '"refused"' in p.stdout,
              p.stdout[-200:])
VEC.append({"id": "w01", "section": "write path", "ref": "Matt_rp.txt %d:%d" % k_rp, "lineage": RL(598, JL(522, PC(383))),
            "text_source": "Matt_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": RL(601, JL(525, PC(385))) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Matt_sbl.txt %d:%d" % k_sbn, "lineage": RL(603, JL(527, C)),
            "text_source": "Matt_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, k_w, src_w in (("w03", k_rpd2, "Matt_rp.txt"), ("w04", k_sbd, "Matt_sbl.txt"), ("w05", k_dox2, "Matt_rp.txt")):
    VEC.append({"id": wid_, "section": "write path (Matt)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": RL(606, C),
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Matt)", "ref": "each witness beside a real file, with --write",
            "lineage": RL(609, C), "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Matt)", "ref": "each witness by bare relative name",
            "lineage": RL(611, C), "text_source": "name only (never read)", "tool": NORM})
VEC.append({"id": "w06", "section": "Matt T3 (created)", "ref": "Matt_rp.txt %d:%d" % k_c5, "lineage": C,
            "text_source": "Matt_rp.txt %d:%d, NFD (SBLGNT prints no such verse)" % k_c5, "tool": NORM})
VEC.append({"id": "r04", "section": "Matt T3 (created)", "ref": "each witness named through tools/..", "lineage": C,
            "text_source": "path only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the SBLGNT face (T3, Matt)
check("verse count 1071 over 28 chapters, chapter 28 ending at its 20th verse",
      sum(LAST_VERSE.values()) == 1071 and len(LAST_VERSE) == 28 and LAST_VERSE[28] == 20,
      (sum(LAST_VERSE.values()), len(LAST_VERSE)))
check("RP prints 1071 verses and SBLGNT 1068", (len(RPV), len(SBLV)) == (1071, 1068), (len(RPV), len(SBLV)))
bad_id = [p_ for p_ in ALLV if not (matt_lib.web_to_greek(*p_) == p_ and matt_lib.greek_to_web(*p_) == p_
                                    and matt_lib.mt_to_web_all(*p_) == [p_] and matt_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings over every WEB = RP verse (web_to_greek, greek_to_web, mt_to_web_all, web_to_mt)",
      not bad_id, bad_id[:5])
check("sbl_prints is False only at the verses SBLGNT omits (17:21, 18:11, 23:14, SBL_ABSENT), and matches Matt_sbl.txt at every verse",
      SBL_GAP == sorted(matt_lib.SBL_ABSENT) == [(17, 21), (18, 11), (23, 14)]
      and all(matt_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in ALLV), SBL_GAP)
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
bad_r = [p_ for p_ in ALLV if _cmm.readings(*p_) != [p_]]
check("check_marks.readings over all %d WEB = RP verses is the one direct pair" % len(ALLV), len(ALLV) == 1071 and not bad_r,
      bad_r[:5])
sbl_face = [p_ for p_ in ALLV if matt_lib.sbl_prints(*p_)]
check("the SBLGNT face: %d verses printed, each one in Matt_sbl.txt" % len(sbl_face),
      len(sbl_face) == 1068 and all(p_ in SBLV for p_ in sbl_face), len(sbl_face))
# Ported from the predecessor test (created there): readings per zone kind, exhaustively
bad_sf = [p_ for p_ in sbl_face if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ not in SBLV]
check("readings over the 1068 SBLGNT-printed verses: the one direct pair, printed by RP and by SBLGNT",
      len(sbl_face) == 1068 and not bad_sf, bad_sf[:5])
bad_gap = [p_ for p_ in SBL_GAP if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ in SBLV or matt_lib.sbl_prints(*p_)]
check("readings at each absent_in_sbl verse (17:21, 18:11, 23:14): the one RP pair; SBLGNT prints none of them",
      len(SBL_GAP) == 3 and not bad_gap, bad_gap)
PAST = [(28, LAST_VERSE[28] + 1)]
check("WEB_EMPTY is empty, and a number past chapter 28's last verse (28:21) names no verse: readings is empty, no "
      "face maps it, no witness prints it", EMPTY_ == [] and all(
          _cmm.readings(*p_) == [] and matt_lib.web_to_greek(*p_) is None and matt_lib.greek_to_web(*p_) is None
          and not matt_lib.sbl_prints(*p_) and p_ not in RPV and p_ not in SBLV and p_[1] > LAST_VERSE[p_[0]]
          for p_ in PAST), PAST)
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout, its identity_throughout flag false, 3 zones = SBL_ABSENT (absent_in_sbl), "
      "no web_empty_marker zone (WEB_EMPTY is empty)", OM.get("identity_throughout") is False
      and OM.get("ref_offset_zero_throughout") is True and len(OM.get("zones", [])) == 3
      and all(z_.get("offset") == 0 for z_ in OM["zones"]) and zk == {"absent_in_sbl": set(matt_lib.SBL_ABSENT)}
      and not matt_lib.WEB_EMPTY, zk)
check("language_of is Greek at every verse (no language zone)", {matt_lib.language_of(*p_) for p_ in ALLV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if ";" in t_)
check("the only non-NFC witness verses are the U+037E ones (%s), as the normalizer's letters_nfc states" % U37E,
      P_SINGLE == U37E and len(U37E) == 2, (P_SINGLE, U37E))
web_text = (BOOKDIR / "Matt_web_clean.txt").read_text(encoding="utf-8")
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search("[\u0590-\u05ff]", t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in matt_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Matthew witness (the predecessor's double-bracket arms are disabled)", not dbl, dbl)
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Matthew witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
check("WEB footnotes: 95 bare [fn] markers over the 87 web_footnote_verses entries (each entry counts its markers), the "
      "clean text carrying markers only, and no Hebrew device word in it (no WEB footnote is a K/Q note)",
      web_text.count("[fn]") == sum(pm["web_footnote_verses"].values()) == 95 and len(pm["web_footnote_verses"]) == 87
      and not DEVICE.search(web_text), web_text.count("[fn]"))
check("pmarks counts (RP 128 + 1 mid-verse, WEB 385 + 37 mid-verse entries on 36 verses, SBL 565, RP-SBL differences "
      "548, WEB footnote verses 87)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["rp_sbl_differences"]), len(pm["web_footnote_verses"])) == (128, 1, 385, 37, 36, 565, 548, 87),
      (len(RPS), len(RPM), len(WEBS), len(SBL)))
check("no RP mid-verse pilcrow is also an RP start", not (RPM & RPS), sorted(RPM & RPS))
check("the RP mid-verse pilcrow is 1:6, inside its verse (0 < offset 43 <= the RP body length), at no WEB paragraph "
      "verse, and neither 1:5 nor 1:7 is an RP start",
      pm["rp_paragraph_midverse"] == {"Matt.1.6": 43}
      and all(0 < off_ <= len(RPV[tuple(int(x) for x in k_.split(".")[1:])])
              for k_, off_ in pm["rp_paragraph_midverse"].items())
      and not (RPM & (WEBS | set(pm["web_paragraph_midverse"]))) and not ({"Matt.1.5", "Matt.1.7"} & RPS),
      pm["rp_paragraph_midverse"])

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling", re.I)
# Matt T3: the measured Matthew figures the tools may state (the counts 1071, 1068, 28, 128, 385, 37, 36, 565, 548, 87
# and 95, the zone verses 17:21, 18:11 and 23:14 and their neighbours, 28:20 and 28:21, the mid-verse 1:6 at offset 43
# of 104, and the U+037E verses 12:3 and 13:55)
MEASURED = {1071, 1068, 28, 128, 385, 37, 36, 565, 548, 87, 95, 43, 104, 17, 18, 23, 21, 11, 14, 20, 22, 10, 12, 13, 15,
            55}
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
            if node.module == "matt_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "matt_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(matt_lib, n))
    parity[tool] = {"matt_lib_names_used": sorted(used), "missing": missing}
    check("%s: every matt_lib name it uses exists" % tool, not missing, missing)
    check("%s: no dan_lib import" % tool, "dan_lib" not in imports, sorted(imports))
    check("%s: no rom_lib import (Matt T3, created)" % tool, "rom_lib" not in imports, sorted(imports))
    consts = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    read_by[tool] = sorted(s for s in consts if re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", s))
    lines = text.splitlines()
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.NUMBER:
            nums, emitted, where = [tok.string], False, "number"
        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # (ported) comments too (E-65: tokenize sees them)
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
            cls = "lineage" if LINEAGE_LINE.search(line) else ("matt_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "matt_measured": "keep: measured Matt figure"}.get(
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
# K2-D6: a Python child started without -B caches matt_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_matt.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Matthew port) is not installed yet.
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
read_by["matt_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "matt_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v[k] for k in ("id", "section", "ref", "lineage", "text_source", "tool")} for v in VEC],
        "disabled": DISABLED, "matt_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
