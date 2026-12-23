#!/usr/bin/env python3
"""_test_marks_tools_mark.py - T3 (mark_p0_toolport_t3_a1#e1) test of the three Mark ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Mark_rp.txt / Mark_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Mark.json and mark_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' (with its line in the Romans test it is ported from, SRC_ROM, and that test's own lineage for it: John's
test SRC0, the 1Cor test SRC1, the predecessor test DANTEST, or created in Romans) or 'created' (written for Mark by
this lane). A vector the Romans port disabled for want of an instance and Mark restores keeps both lines.

Usage: _test_marks_tools_mark.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). mark_lib, greek_lib and the
               Mark data always come from this file's directory and its parent (PYTHONPATH), so a deliberately broken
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
import mark_lib  # noqa: E402
from mark_lib import GREEK_RUN, LAST_VERSE, SIGLA, bounded_in, nfc, strip_accents  # noqa: E402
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
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test the Romans test was ported from (Rom T3)
SRC_ROM = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the test this one is ported from (Mark T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Rom T3 (lineage): a vector carried from John's test (its line n there), with John's own lineage for it."""
    return "ported: %s line %d (John lineage: %s)" % (SRC0, n, prior)


def RJ(rn, n, prior):
    """Mark T3: a vector carried from the Romans test (its line rn there), which carried it from John's (line n)."""
    return "ported: %s line %d (Romans lineage: %s)" % (SRC_ROM, rn, JL(n, prior))


def RC(rn, how=""):
    """Mark T3: a vector the Romans lane created (its line rn in the Romans test), carried here and re-pointed by code."""
    return "ported: %s line %d (created in Romans)%s" % (SRC_ROM, rn, how)

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Mark.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Mark, re-measured: the two, 3:19 and 6:6): a mid-verse RP pilcrow is claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]


def key(c, v):
    return "Mark.%d.%d" % (c, v)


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
cmv("typed claims", RJ(149, 144, PC(133)), "RP pilcrow at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv("typed claims", RJ(150, 145, PC(134)), "WEB paragraph at %s opens the unit." % cv(rp_only), {"paragraph_mark_claim": True}, ref=key(*rp_only))
cmv("typed claims", RJ(151, 146, PC(135)), "WEB paragraph at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv("typed claims", RJ(152, 147, PC(136)), "RP pilcrow at %s opens the unit." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", RJ(153, 148, PC(137)), "A pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv("typed claims", RJ(154, 149, PC(138)), "SBL critical sign at %s." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv("W1 keying", RJ(155, 150, PC(139)), "SBL critical sign at %s." % cv(sbl_w1), {"paragraph_mark_claim": True}, ref=key(*sbl_w1))
cmv("W1 keying", RJ(156, 151, PC(140)), "RP pilcrow at %s." % cv(w1_start), {"paragraph_mark_claim": False}, ref=key(*w1_start))
cmv("typed claims", RJ(157, 152, PC(141)), "RP pilcrow at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
mid = tuple(int(x) for x in pm["web_paragraph_midverse"][0].split(".")[1:])
cmv("typed claims", RJ(159, 154, PC(143)), "WEB paragraph at %s (mid-verse)." % cv(mid), {"paragraph_mark_claim": False}, ref=key(*mid))
cmv("symmetry", RJ(160, 155, PC(144)), "RP pilcrow at %s opens the second paragraph." % cv(rp_int),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_RP)
cmv("symmetry", RJ(162, 157, PC(146)), "The argument turns here.", {"mark_symmetry_gap": True}, span=SPAN_RP)
cmv("typed absence", RJ(163, 158, PC(147)), "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_RP)
cmv("typed absence", RJ(164, 159, PC(148)), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_WEB)
cmv("typed absence", RJ(166, 161, PC(150)), "No WEB paragraph stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_WEB)
cmv("typed absence", RJ(167, 162, PC(151)), "No pilcrow stands in this span.",
    {"false_mark_absence_claim": False, "mark_symmetry_gap": False}, span=SPAN_Q)
cmv("typed absence", RJ(169, 164, PC(153)), "No petuchah or setumah stands in this span.",
    {"false_mark_absence_claim": False, "paragraph_mark_claim": False}, span=SPAN_Q)
q, qd = cv(quiet), cvd(quiet)
H = "Hebrew arms (empty in Mark)"
cmv(H, RJ(173, 168, PC(157)), "A petuchah follows %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RJ(174, 169, PC(158)), "A setumah stands here.", {"paragraph_mark_claim": True})
cmv(H, RJ(175, 170, PC(159)), "The ketiv at %s differs from the qere." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RJ(176, 171, PC(160)), "No K/Q touches this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
cmv(H, RJ(177, 172, PC(161)), "The puncta extraordinaria sit at %s." % q, {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv(H, RJ(178, 173, PC(162)), "No puncta stand in this span.", {"puncta_claim_in_ezek": False, "false_puncta_absence_claim": False},
    span=SPAN_Q)
cmv(H, RJ(180, 175, PC(164)), "A small nun stands at %s." % q, {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv(H, RJ(181, 176, PC(165)), "Selah closes the unit.", {"selah_claim_in_jer": True})
cmv(H, RJ(182, 177, PC(166)), "An inverted nun stands at %s." % q, {"nonexistent_seg_claim_in_jer": True}, ref=key(*quiet))
cmv(H, RJ(183, 178, PC(167)), "A paseq at %s divides the clause." % q, {"paseq_false_presence": True}, ref=key(*quiet))
P = "ported: " + DANTEST
cmv("ported §2", RJ(185, 180, PD(169)) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Mark.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", RJ(187, 182, PD(171)) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Mark.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", RJ(189, 184, PD(173)) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", RJ(190, 185, PD(174)) + " §2 lines 124-140 (mark type setumah; Mark has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", RJ(192, 187, PD(176)) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", RJ(196, 191, PD(180)) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", RJ(198, 193, PD(182)) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Mark)",
    "the editorial note at %s records a ketiv/qere relative to BHS" % q, {"kq_claim": True}, ref=key(*quiet))
cmv("ported §4", RJ(200, 195, PD(184)) + " §4 lines 244-275 (span_covers_no_site_red)", "The puncta in this span carry the point.",
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
cmv("ported §5", RJ(202, 197, PD(186)) + " §5 lines 318-330 (t1_02)", "the puncta extraordinaria sit at %s in this span" % q,
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
# every site of every type, one row each (created): each type accepted at its own sites; RP never taken from WEB
for k in sorted(RP):
    cmv("every RP start", RJ(206, 201, PC(190)), "RP pilcrow at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(WEB):
    cmv("every WEB start", RJ(208, 203, PC(192)), "WEB paragraph at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(SBL):
    cmv("every SBL site", RJ(210, 205, PC(194)), "SBL critical sign at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for c_, v_ in ALLV:
    if key(c_, v_) in WEBS and key(c_, v_) not in RP and ks(nxt(c_, v_)) not in RP:
        cmv("WEB-only start is no RP claim", RJ(213, 208, PC(197)), "RP pilcrow at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))

# ---------------------------------------------------------------- T3 vectors created in John, ported here (fixtures chosen by code)
def pcv(k):
    return k.split(".", 1)[1].replace(".", ":")


for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", RJ(222, 217, C), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
mid_rp = [p for p in ALLV if key(*p) in RPM and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: an RP mid-verse pilcrow with no RP start before it (Mark: 3:19 and 6:6; 3:20 is no RP start and 6:7 "
      "is one, so a row ending at 6:6 discloses its close seam too)", mid_rp, sorted(RPM))
if mid_rp:
    m_ = mid_rp[0]
    SPAN_M = "%s-%s" % (key(m_[0], m_[1] - 1), key(*m_))
    FIXTURES["span_rp_midverse"] = SPAN_M
    seam_ = nxt(*m_)
    seam_txt = (" The next RP pilcrow, at %s, opens the next row." % cv(seam_)) if ks(seam_) in RP else ""
    RE_M = " (re-pointed: the span ends at the mid-verse verse, and an RP start at its close seam is disclosed too)"
    cmv("symmetry (RP mid-verse)", RJ(233, 225, C) + RE_M, "The discourse turns here.", {"mark_symmetry_gap": True}, span=SPAN_M)
    cmv("symmetry (RP mid-verse)", RJ(234, 226, C) + RE_M,
        "RP pilcrow at %s (mid-verse) opens the next paragraph.%s" % (cv(m_), seam_txt),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M)
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", RJ(238, 229, C), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (John's lane, kept for Rom): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, RJ(242, 233, C), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = [p for p in ALLV if not mark_lib.sbl_prints(*p)]
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", RJ(246, 237, C), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
for p in SBL_GAP:
    cmv("SBLGNT does not print the verse", RJ(249, 240, C), "SBL critical sign at %s." % cv(p), {"paragraph_mark_claim": True},
        ref=key(*p))
    cmv("SBLGNT does not print the verse", RJ(251, 242, C), "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": False},
        ref=key(*p))
# Mark T3: John's section on its double-bracketed passage (John test lines 244-259), disabled by the Romans port for
# want of an instance (Romans test lines 253-261), is restored and re-pointed at SBLGNT's double brackets in Mark: the
# shorter ending inside 16:8 and the longer ending 16:9-20 (mark_lib.SBL_BRACKET_VERSES)
DB_V = sorted(mark_lib.SBL_BRACKET_VERSES)
DB_SPAN = [(DB_V[0][0], v_) for v_ in range(DB_V[0][1], DB_V[-1][1] + 1)]
FIXTURES["double_brackets"] = [key(*p) for p in DB_V]
DBK = "double brackets (restored)"
RESTORED = " (disabled by the Romans port; restored and re-pointed)"
for p in DB_SPAN:
    if key(*p) in RPS:
        cmv(DBK, RJ(258, 248, C) + RESTORED, "RP pilcrow at %s." % cv(p), {"paragraph_mark_claim": False}, ref=key(*p))
db_non = first(lambda c, v: (c, v) in DB_SPAN and key(c, v) not in RP and ks(nxt(c, v)) not in RP, "db_non_rp")
cmv(DBK, RJ(259, 252, C) + RESTORED, "RP pilcrow at %s." % cv(db_non), {"paragraph_mark_claim": True}, ref=key(*db_non))
cmv(DBK, RJ(260, 254, C) + RESTORED + "; in Mark the sentence is a double-bracket claim naming no verse, left to rules 2 and 3",
    "SBLGNT's double brackets enclose the longer ending.", {"paragraph_mark_claim": False})
DB_NON_SIGN = [p for p in DB_V if key(*p) not in SBL]
check("measured: every double-bracket verse is also an SBLGNT sign site, so the restored vector 'an SBL sign claim at "
      "a bracket verse that is no sign site' has no Mark instance", DB_NON_SIGN == [], DB_NON_SIGN)
DISABLED_CM = [{"lineage": RJ(261, 258, C), "what": "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)",
                "reason": ("no Mark instance: every bracket verse (16:8, 16:9 and the last verse) is an SBLGNT sign site "
                           "(MEASURED, checked above); its mirror, a double-bracket claim at a sign site that is no bracket "
                           "verse, is created below")}]

# ---------------------------------------------------------------- vectors the Romans lane created, ported (fixtures chosen by code)
GAP = sorted(mark_lib.SBL_ABSENT)
END_ = (16, LAST_VERSE[16] + 1)
FIXTURES["sbl_absent"] = [key(*p) for p in GAP]
FIXTURES["past_the_end"] = key(*END_)
Z = "Mark zones (SBLGNT print gap; past the last verse)"
for p in GAP:
    # W1 start keying: a claim at N is met by a start at N or N+1
    cmv(Z, RC(271, ", re-pointed at each SBL_ABSENT verse"), "RP pilcrow at %s." % cv(p),
        {"paragraph_mark_claim": key(*p) not in RP and ks(nxt(*p)) not in RP}, ref=key(*p))
    cmv(Z, RC(273, ", re-pointed at each SBL_ABSENT verse"), "WEB paragraph at %s." % cv(p),
        {"paragraph_mark_claim": key(*p) not in WEB and ks(nxt(*p)) not in WEB}, ref=key(*p))
    cmv(Z, RC(275, ", re-pointed at each SBL_ABSENT verse"), "The SBLGNT critical sign at %s marks a variant." % cv(p),
        {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*p))
for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A pilcrow stands at %s."):
    cmv(Z, RC(278, ", re-pointed from WEB's empty footnote marker, which Mark lacks, at the number past the last verse"),
        s_ % cv(END_), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*END_))
TY = "typed claims (Mark)"
m0 = sorted(RPM)[0]
cmv(TY, RC(282), "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, RC(283), "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RC(284), "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, RC(285), "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RC(286), "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RC(287), "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RC(288), "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
dox_span = [(GAP[0][0], v_) for v_ in range(GAP[0][1] - 2, GAP[0][1] + 1)]
SPAN_D = "%s-%s" % (key(*dox_span[0]), key(*dox_span[-1]))
FIXTURES["span_sbl_absent"] = SPAN_D
rel_rp = sorted(key(*p) for p in dox_span + [nxt(*dox_span[-1])] if p and key(*p) in RP)
FIXTURES["span_sbl_absent_rp_starts"] = rel_rp
SD = "symmetry and absence (Mark span closing at an SBL_ABSENT verse)"
cmv(SD, RC(296, ", re-pointed: the expectation follows the RP starts read by code"), "The argument closes here.",
    {"mark_symmetry_gap": bool(rel_rp)}, span=SPAN_D)
cmv(SD, RC(297, ", re-pointed: each RP start at the span's seams and interior is named"),
    " ".join("The RP pilcrow at %s opens a paragraph." % pcv(k_) for k_ in rel_rp) or "The argument closes here.",
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_D)
cmv(SD, RC(299), "No SBL sign stands in this span.", {"false_mark_absence_claim": any(key(*p) in SBL for p in dox_span)},
    span=SPAN_D)
cmv(H, RC(301), "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RC(302), "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RC(304), "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RC(305), "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)

# ---------------------------------------------------------------- Mark T3 check_marks vectors (created; fixtures chosen by code)
MC = "Mark claims (created)"
rp_first = min(RPS, key=lambda k_: tuple(int(x) for x in k_.split(".")[1:]))
cmv(MC, C, "RP pilcrow at %s." % pcv(rp_first), {"paragraph_mark_claim": False}, ref=rp_first)
cmv(MC, C, "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
for k in sorted(RPM):
    cmv(MC, C, "The Robinson-Pierpont pilcrow inside %s opens a paragraph mid-verse." % pcv(k),
        {"paragraph_mark_claim": False}, ref=k)
cmv(MC, C, "WEB paragraph at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(MC, C, "RP pilcrow at %s." % cv(web_only), {"paragraph_mark_claim": True, "note~mark TYPE mismatch": True},
    ref=key(*web_only))
cmv(MC, C, "SBL critical sign at %s." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
sbl_non = first(lambda c, v: key(c, v) not in SBL and mark_lib.sbl_prints(c, v) and (c, v) < DB_V[0], "sbl_non_site")
cmv(MC, C, "SBL critical sign at %s." % cv(sbl_non), {"paragraph_mark_claim": True, "has~sbl_double_brackets": False},
    ref=key(*sbl_non))
cmv(MC, C, "SBL critical sign at %s." % cv(GAP[0]),
    {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*GAP[0]))
DBC = "double-bracket claims (created)"
DBG = mark_lib.DOUBLE_BRACKETS
S_DB = mark_lib._read_tsv("Mark_sbl.txt")
db_10 = (DB_V[1][0], DB_V[1][1] + 1)
FIXTURES["db_non_site"] = key(*db_10)
for p in DB_V:
    cmv(DBC, C, "The SBLGNT double bracket at %s marks the ending." % cv(p), {"paragraph_mark_claim": False}, ref=key(*p))
cmv(DBC, C, "The SBLGNT double bracket at %s marks the ending." % cv(db_10),
    {"paragraph_mark_claim": True, "note~no mark at the cited verse": True}, ref=key(*db_10))
cmv(DBC, C, "The RP double bracket at %s opens the longer ending." % cv(DB_V[1]),
    {"paragraph_mark_claim": True, "note~RP and WEB carry no double bracket": True}, ref=key(*DB_V[1]))
cmv(DBC, C, "A WEB double bracket closes %s." % cv(DB_V[2]),
    {"paragraph_mark_claim": True, "note~RP and WEB carry no double bracket": True}, ref=key(*DB_V[2]))
cmv(DBC, C, "RP pilcrow at %s." % cv(DB_V[1]),
    {"paragraph_mark_claim": key(*DB_V[1]) not in RP and ks(nxt(*DB_V[1])) not in RP}, ref=key(*DB_V[1]))
sign_not_db = first(lambda c, v: key(c, v) in SBL and (c, v) not in mark_lib.SBL_BRACKET_VERSES, "sign_not_db")
cmv(DBC, C, "A double bracket stands at %s." % cv(sign_not_db),
    {"paragraph_mark_claim": True, "note~mark TYPE mismatch": True}, ref=key(*sign_not_db))
cmv(DBC, C, "The SBL critical sign at %s is disclosed." % cv(db_10),
    {"paragraph_mark_claim": True, "has~sbl_double_brackets": True}, ref=key(*db_10))
cmv(DBC, C, "The %s at %s opens the longer ending." % (DBG[0], cv(DB_V[1])), {"paragraph_mark_claim": False},
    ref=key(*DB_V[1]))
cmv(DBC, C, "The %s at %s opens the longer ending." % (DBG[0], cv(db_10)), {"paragraph_mark_claim": True}, ref=key(*db_10))
cmv(DBC, C, "SBLGNT reads %s at %s." % (S_DB[DB_V[1]][:9], cv(db_10)), {"paragraph_mark_claim": False}, ref=key(*db_10))
cmv(DBC, C, "SBLGNT reads %s at %s." % (S_DB[DB_V[2]][-9:], cv(db_10)), {"paragraph_mark_claim": False}, ref=key(*db_10))
cmv(DBC, C, "No double bracket stands in this span.", {"false_mark_absence_claim": True},
    span="%s-%s" % (key(*DB_V[1]), key(DB_V[1][0], DB_V[1][1] + 3)))
cmv(DBC, C, "No double bracket stands in this span.", {"false_mark_absence_claim": False}, span=SPAN_Q)
cmv(DBC, C, "No SBLGNT double bracket stands at %s." % cv(GAP[0]),
    {"false_mark_absence_claim": False, "paragraph_mark_claim": False}, ref=key(*GAP[0]))
cmv(DBC, C, "No RP double bracket stands at %s." % cv(DB_V[1]),
    {"false_mark_absence_claim": False, "paragraph_mark_claim": False}, ref=key(*DB_V[1]))
for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "The SBLGNT double bracket at %s.",
           "The RP double bracket at %s.", "A pilcrow stands at %s."):
    cmv("past the last verse (created)", C, s_ % cv(END_), {"paragraph_mark_claim": True, "note~no verse on any face": True},
        ref=key(*END_))
SM = "symmetry (Mark mid-verse, created)"
m2_ = tuple(int(x) for x in sorted(RPM)[-1].split(".")[1:])
SPAN_M2 = "%s-%s" % (key(m2_[0], m2_[1] - 1), key(*m2_))
FIXTURES["span_rp_midverse_2"] = SPAN_M2
seam2 = nxt(*m2_)
seam2_txt = (" The next RP pilcrow, at %s, opens the next row." % cv(seam2)) if ks(seam2) in RP else ""
cmv(SM, C, "The account turns here.", {"mark_symmetry_gap": True}, span=SPAN_M2)
cmv(SM, C, "RP pilcrow at %s (mid-verse) opens the next paragraph.%s" % (cv(m2_), seam2_txt),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M2)
cmv(H, C, "A petuchah stands after %s." % cv(m2_), {"paragraph_mark_claim": True}, ref=key(*m2_))
cmv(H, C, "No petuchah stands at %s." % cv(m2_), {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    ref=key(*m2_))
cmv(H, C, "The ketiv at %s differs from the qere." % cv(GAP[0]), {"kq_claim": True}, ref=key(*GAP[0]))
cmv(H, C, "No ketiv stands at %s." % cv(GAP[0]), {"kq_claim": False, "false_kq_absence_claim": False}, ref=key(*GAP[0]))

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = mark_lib._read_tsv("Mark_rp.txt")
SBLV = mark_lib._read_tsv("Mark_sbl.txt")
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
    ("n01", "tiers", RJ(398, 352, PC(291)), "Mark_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", RJ(399, 353, PC(292)), "Mark_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", RJ(400, 354, PD(293)) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Mark_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", RJ(402, 356, PC(295)), "Mark_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", RJ(404, 358, PC(297)), "Mark_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", RJ(405, 359, PC(298)), "Mark_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", RJ(407, 361, PD(300)) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Mark_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", RJ(409, 363, PC(302)), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", RJ(410, 364, PC(303)) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Mark_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + [
    {"lineage": RJ(415, 369, PD(308)) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Mark has no K/Q layer; there is no Qere tier"},
    {"lineage": RJ(416, 370, PD(309)) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": RJ(417, 371, PD(310)) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in John, ported here (sliced by code)
BR = mark_lib.DOUBLE_BRACKETS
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


# Romans T3 (created) lineage: the Romans fixtures below were sliced by code, each from a verse other than its ported
# counterpart's; Mark keeps them, re-pointed (the double-bracket fixtures are restored below)
k_dox2, dox_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP if p != k_dox}, 3)
                        if nfd(w) != w and not bounded_in(w, sbl_j)), "rp_sbl_absent_created")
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
    ("n10", "tiers", RJ(458, 417, C), "Mark_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", RJ(460, 419, C), "Mark_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n12", "SBLGNT does not print the verse", RJ(462, 421, C), "Mark_rp.txt %d:%d" % k_dox, run_dox,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n13", "tiers", RJ(464, 423, C), "Mark_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n19", "SBLGNT does not print the verse (RP alone)", RC(466, ", re-pointed to a verse SBLGNT does not print"),
     "Mark_rp.txt %d:%d (SBLGNT prints none)" % k_dox2, dox_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n20", "SBLGNT does not print the verse (RP alone)", RC(468, ", re-pointed"), "Mark_rp.txt %d:%d, NFD" % k_dox2,
     nfd(dox_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n21", "differing verse", RC(470), "Mark_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RC(472), "Mark_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RC(474), "Mark_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RC(476), "Mark_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RC(477), "Mark_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RC(479), "Mark_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RC(481), "Mark_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RC(482), "Mark_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
]
# Mark T3: John's double-bracket normalizer vectors (John test lines 425-436), disabled by the Romans port (Romans
# test lines 484-487), are restored and re-pointed at SBLGNT's brackets in Mark; every fixture is sliced by code
S16_8, S16_9, S16_20 = SBLV[DB_V[0]], SBLV[DB_V[1]], SBLV[DB_V[2]]
BO, BC = BR[0], BR[1]
DBP_ = pm["sbl_double_brackets"]
o9 = DBP_[key(*DB_V[1])]["open"][0]
c20 = DBP_[key(*DB_V[2])]["close"][0]
o8, c8 = DBP_[key(*DB_V[0])]["open"][0], DBP_[key(*DB_V[0])]["close"][0]
open_run = " ".join(S16_9[o9:].split(" ")[:3])             # the opening bracket and the words after it
open_bare = open_run[1:]                                    # the bracket left out
close_run = " ".join(S16_20[:c20 + 1].split(" ")[-2:])      # the last two words and the closing bracket
close_bare = close_run[:-1]
SIGN_ = re.compile("[" + SIGLA + "]")
across = " ".join(SIGN_.sub("", S16_8[:o8]).split()[-2:] + S16_8[o8 + 1:].split(" ")[:2])   # signs and bracket dropped
check("fixture: the restored bracket runs carry the brackets they test, and the run across the bracket drops them",
      open_run[0] == BO and close_run[-1] == BC and BO not in across and BC not in across and open_bare[0] != BO,
      (open_run, close_run, across))
RS_ = " (disabled by the Romans port; restored and re-pointed)"
NV_DB = [
    ("n14", "double brackets", RJ(484, 425, C) + RS_, "Mark_sbl.txt %d:%d, with the opening double bracket" % DB_V[1],
     open_run, {"ok": 1, "fixed": 0, "sbl_unsigned": 0, "defect_count": 0}),
    ("n15", "double brackets", RJ(484, 427, C) + RS_, "Mark_sbl.txt %d:%d, the bracket left out" % DB_V[1],
     open_bare, {"ok": 1, "fixed": 0, "sbl_unsigned": 0, "defect_count": 0}),
    ("n16", "double brackets", RJ(485, 429, C) + RS_, "Mark_sbl.txt %d:%d, with the closing double bracket" % DB_V[2],
     close_run, {"fixed": 0, "sbl_unsigned": 0, "defect_count": 0}),
    ("n17", "double brackets", RJ(485, 431, C) + RS_, "Mark_sbl.txt %d:%d, the bracket left out" % DB_V[2],
     close_bare, {"fixed": 0, "sbl_unsigned": 0, "defect_count": 0}),
    ("n18", "double brackets", RJ(486, 436, C) + RS_,
     "Mark_sbl.txt %d:%d, across the shorter ending's opening bracket, signs and bracket dropped" % DB_V[0],
     across, {"ok": 0, "defect_count": 1, "kind": "in_neither_witness"}),
]
# Mark T3 normalizer vectors (created; sliced by code)
LE_ = {p: RPV[p] for p in DB_SPAN[1:]}                      # the longer ending, 16:9 to the end, as RP prints it
k_le, le_run = pick(((k, w) for k, w in windows(LE_, 3) if nfd(w) != w and tone(w)), "rp_longer_ending")
k_led, led_run = pick(((k, w) for k, w in windows({p: SBLV[p] for p in DB_SPAN[1:] if p in DIFF}, 2)
                       if nfd(w) != w and not bounded_in(w, rp_j) and bounded_in(w, sbl_j)), "sbl_longer_ending_differing")
short_ = S16_8[o8 + 1:c8]                                    # the shorter ending, which SBLGNT alone prints
k_sh, sh_run = pick(((DB_V[0], w) for _k, w in windows({DB_V[0]: short_}, 3)
                     if nfd(w) != w and not bounded_in(w, rp_j) and bounded_in(w, sbl_j)), "shorter_ending")
sh_with = BO + " ".join(short_.split(" ")[:3])
k_716, run_716 = pick(((k, w) for k, w in windows({GAP[0]: RPV[GAP[0]]}, 3) if nfd(w) != w and not bounded_in(w, sbl_j)),
                      "rp_only_sbl_absent")
k_sg3, sg3_run = pick(((k, w) for k, w in _signed() if k not in (k_sg, k_sg2)), "sbl_signed_mark")
k_un3, un3_run = pick(((k, w) for k, w in _unsigned() if k not in (k_uns, k_uns2)), "sbl_unsigned_mark")
k_men3, men3_run = pick(((k, strip_accents(w)) for k, w in windows(LE_, 2)
                         if not tone(strip_accents(w)) and strip_accents(w) != w and nowhere(strip_accents(w))
                         and bounded_in(strip_accents(w), rp_s) and one_run(strip_accents(w))), "mention_longer_ending")
check("fixture: the shorter ending's head, with its bracket, is SBLGNT-only wording",
      not bounded_in(sh_with[1:], rp_j) and bounded_in(sh_with[1:], sbl_j), sh_with)
M_ = "Mark (created)"
NV_MARK = [
    ("m01", M_, C, "Mark_rp.txt %d:%d (the longer ending as RP prints it), byte-exact" % k_le, le_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("m02", M_, C, "Mark_rp.txt %d:%d, NFD" % k_le, nfd(le_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("m03", M_, C, "Mark_sbl.txt %d:%d, with its critical sign" % k_sg3, sg3_run, {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("m04", M_, C, "Mark_sbl.txt %d:%d, sign removed" % k_un3, un3_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("m05", M_, C, "Mark_sbl.txt %d:%d (an rp_sbl_differences verse of the longer ending, SBLGNT wording)" % k_led, led_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("m06", M_, C, "Mark_sbl.txt %d:%d, NFD" % k_led, nfd(led_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("m07", M_, C, "Mark_rp.txt %d:%d (a verse SBLGNT does not print; RP alone)" % k_716, run_716,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("m08", M_, C, "Mark_rp.txt %d:%d, NFD" % k_716, nfd(run_716), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("m09", M_, C, "Mark_sbl.txt %d:%d (the shorter ending, SBLGNT only), byte-exact" % k_sh, sh_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.sbl": 1}),
    ("m10", M_, C, "Mark_sbl.txt %d:%d (the shorter ending), NFD" % k_sh, nfd(sh_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("m11", M_, C, "Mark_sbl.txt %d:%d (the shorter ending's head with its opening double bracket)" % k_sh, sh_with,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.sbl": 1}),
    ("m12", M_, C, "Mark_rp.txt %d:%d (the longer ending), accent-stripped" % k_men3, men3_run, {"mention": 1, "defect_count": 0}),
]
NV += NV2 + NV_DB + NV_MARK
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
            if rule.startswith("has~"):   # Mark T3 (created): a flag must carry this key
                keys_ = sorted({k_ for f in flags if f.get("decision_id") == v["id"] for k_ in f})
                check("check_marks %s [%s] %s: a flag carries the key %r" % (v["id"], v["section"], v["ref"], rule[4:]),
                      (rule[4:] in keys_) == fires, keys_)
                continue
            if rule.startswith("note~"):   # Mark T3 (ported from Romans): a flag note must carry this text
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
    # Romans T3 (created), ported and re-pointed; Mark T3 (created) adds w06-w08: in a verse where RP and SBLGNT differ,
    # at a verse SBLGNT does not print and in the shorter ending, --write supplies the bytes of the witness that carries
    # the run: RP's for an RP-only run, SBLGNT's for an SBLGNT-only one
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", dox_run), ("w06", run_716), ("w07", sh_run),
                       ("w08", led_run)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": nfd(run_)}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the NFD run becomes the carrying witness's bytes" % wid_, b_[0]["quote"] == run_,
              b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    for arg in [BOOKDIR / w_ for w_ in ("Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt")] + \
               [td / w_ for w_ in ("MARK_RP.TXT", "MARK_SBL.TXT", "mark_web_clean.TXT")]:
        p = run(NORM, arg)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer refuses witness argument %s" % arg.name, p.returncode == 2 and o.get("refused"), p.stdout[-200:])
    # Rom T3 (created): a witness argument beside a real file refuses the whole run before anything is read or
    # written, and a bare witness name is refused before it is resolved or read
    good = td / "good.json"
    good.write_text(json.dumps([{"decision_id": "r02", "quote": nfd(rp_run)}], ensure_ascii=False), encoding="utf-8")
    before = good.read_bytes()
    for w_ in ("Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt"):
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
    # Mark T3 (created): each witness named through a dotted relative path, from the tools directory, is refused too
    for w_ in ("Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt"):
        p = run(NORM, Path("..") / w_, cwd=HERE)
        check("normalizer refuses ..%s%s from the tools directory (never read)" % (os.sep, w_),
              p.returncode == 2 and '"refused"' in p.stdout, p.stdout[-200:])
VEC.append({"id": "w01", "section": "write path", "ref": "Mark_rp.txt %d:%d" % k_rp, "lineage": RJ(598, 522, PC(383)),
            "text_source": "Mark_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": RJ(601, 525, PC(385)) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Mark_sbl.txt %d:%d" % k_sbn, "lineage": RJ(603, 527, C),
            "text_source": "Mark_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, k_w, src_w, lin_ in (("w03", k_rpd2, "Mark_rp.txt", RC(606)), ("w04", k_sbd, "Mark_sbl.txt", RC(606)),
                               ("w05", k_dox2, "Mark_rp.txt", RC(606)), ("w06", k_716, "Mark_rp.txt", C),
                               ("w07", k_sh, "Mark_sbl.txt", C), ("w08", k_led, "Mark_sbl.txt", C)):
    VEC.append({"id": wid_, "section": "write path (Mark)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": lin_,
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Mark)", "ref": "each witness beside a real file, with --write",
            "lineage": RC(608), "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Mark)", "ref": "each witness by bare relative name",
            "lineage": RC(610), "text_source": "name only (never read)", "tool": NORM})
VEC.append({"id": "r04", "section": "witness refusal (Mark)", "ref": "each witness through a dotted relative path",
            "lineage": C, "text_source": "path only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the SBLGNT face (T3, Mark; re-pointed from the Romans section)
check("verse count 678 in sixteen chapters", sum(LAST_VERSE.values()) == 678 and len(LAST_VERSE) == 16,
      (sum(LAST_VERSE.values()), len(LAST_VERSE)))
check("RP prints 678 verses and SBLGNT 673", (len(RPV), len(SBLV)) == (678, 673), (len(RPV), len(SBLV)))
bad_id = [p_ for p_ in ALLV if not (mark_lib.web_to_greek(*p_) == p_ and mark_lib.greek_to_web(*p_) == p_
                                    and mark_lib.mt_to_web_all(*p_) == [p_] and mark_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings over every WEB = RP verse (web_to_greek, greek_to_web, mt_to_web_all, web_to_mt)",
      not bad_id, bad_id[:5])
check("sbl_prints is False only at the five verses SBLGNT omits (SBL_ABSENT), and matches Mark_sbl.txt at every verse",
      SBL_GAP == sorted(mark_lib.SBL_ABSENT) == [(7, 16), (9, 44), (9, 46), (11, 26), (15, 28)]
      and all(mark_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in ALLV), SBL_GAP)
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
_nspec = importlib.util.spec_from_file_location("normalizer_under_test", TOOLS / NORM)
_nmm = importlib.util.module_from_spec(_nspec)
_nspec.loader.exec_module(_nmm)
bad_r = [p_ for p_ in ALLV if _cmm.readings(*p_) != [p_]]
check("check_marks.readings over all %d WEB = RP verses is the one direct pair" % len(ALLV), len(ALLV) == 678 and not bad_r,
      bad_r[:5])
sbl_face = [p_ for p_ in ALLV if mark_lib.sbl_prints(*p_)]
check("the SBLGNT face: %d verses printed, each one in Mark_sbl.txt" % len(sbl_face),
      len(sbl_face) == 673 and all(p_ in SBLV for p_ in sbl_face), len(sbl_face))
# readings per zone kind, exhaustively (created in Romans; Mark re-points them and adds the bracket and end cases)
bad_sf = [p_ for p_ in sbl_face if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ not in SBLV]
check("readings over the 673 SBLGNT-printed verses: the one direct pair, printed by RP and by SBLGNT",
      len(sbl_face) == 673 and not bad_sf, bad_sf[:5])
bad_gap = [p_ for p_ in SBL_GAP if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ in SBLV or mark_lib.sbl_prints(*p_)]
check("readings at each absent_in_sbl verse: the one RP pair; SBLGNT prints none of the five", len(SBL_GAP) == 5 and not bad_gap,
      bad_gap)
check("past the last verse (16:21): readings is empty, no face maps it, no witness prints it, and a range is clamped before it",
      END_ == (16, 21) and _cmm.readings(*END_) == [] and mark_lib.web_to_greek(*END_) is None
      and mark_lib.greek_to_web(*END_) is None and not mark_lib.sbl_prints(*END_) and END_ not in RPV and END_ not in SBLV
      and mark_lib.expand_ref_token("Mark.16.19-30") == [(16, 19), (16, 20)], END_)
bad_db = [p_ for p_ in DB_V if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ not in SBLV or not mark_lib.sbl_prints(*p_)]
check("the bracket verses (sbl_double_brackets): readings is the one direct pair, and RP and SBLGNT print each",
      DB_V == [(16, 8), (16, 9), (16, LAST_VERSE[16])] and not bad_db, bad_db)
check("WEB_EMPTY is empty: Mark has no WEB empty marker", not mark_lib.WEB_EMPTY and not pm["web_empty_verse_markers"])
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout but no identity on the SBLGNT face, 5 zones, every one absent_in_sbl = SBL_ABSENT",
      OM.get("identity_throughout") is False and OM.get("ref_offset_zero_throughout") is True
      and len(OM.get("zones", [])) == 5 and all(z_.get("offset") == 0 for z_ in OM["zones"])
      and zk == {"absent_in_sbl": set(mark_lib.SBL_ABSENT)}, zk)
check("language_of is Greek at every verse (no language zone)", {mark_lib.language_of(*p_) for p_ in ALLV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if ";" in t_)
check("the only non-NFC witness verses are the U+037E ones (%s), as the normalizer's letters_nfc states" % U37E,
      P_SINGLE == U37E == ["sbl 14:60", "sbl 7:19"], (P_SINGLE, U37E))
web_text = (BOOKDIR / "Mark_web_clean.txt").read_text(encoding="utf-8")
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search("[֐-׿]", t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in mark_lib.DOUBLE_BRACKETS)]
check("double brackets stand in SBLGNT only (the DB arms are live; RP and WEB carry none)", dbl == ["sbl"], dbl)
dbl_sites = sorted((tuple(int(x) for x in k_.split(".")[1:]), kind_, off_) for k_, d_ in pm["sbl_double_brackets"].items()
                   for kind_ in ("open", "close") for off_ in d_.get(kind_, []))
check("pmarks sbl_double_brackets: each offset holds its bracket in the SBLGNT body, 2 open and 2 close, at "
      "SBL_BRACKET_VERSES only",
      all(SBLV[k_][off_] == mark_lib.DOUBLE_BRACKETS[0 if kind_ == "open" else 1] for k_, kind_, off_ in dbl_sites)
      and len(dbl_sites) == 4 and sum(t_.count(ch_) for t_ in SBLV.values() for ch_ in mark_lib.DOUBLE_BRACKETS) == 4
      and {k_ for k_, _, _ in dbl_sites} == set(mark_lib.SBL_BRACKET_VERSES), dbl_sites)
SIGNS = sorted({ch for t_ in SBLV.values() for ch in t_ if "⸀" <= ch <= "⹿"})
check("every SBLGNT sign character is in mark_lib.SIGLA (all six, U+2E04 and U+2E05 included), check_marks' SIGN_GLYPH "
      "and the normalizer's SIGN_RE cover each, and SIGN_RE leaves the double brackets in place",
      SIGNS == sorted(SIGLA) and all(_cmm.SIGN_GLYPH.fullmatch(ch) and _nmm.SIGN_RE.fullmatch(ch) for ch in SIGLA)
      and not any(_nmm.SIGN_RE.fullmatch(ch) for ch in mark_lib.DOUBLE_BRACKETS), ["U+%04X" % ord(c_) for c_ in SIGNS])
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Mark witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
FN = pm["web_footnote_verses"]
check("WEB footnotes: the clean text carries bare [fn] markers only, as many as web_footnote_verses counts, on 38 verses",
      web_text.count("[fn]") == sum(FN.values()) and len(FN) == 38, (web_text.count("[fn]"), sum(FN.values()), len(FN)))
check("pmarks counts (RP 84 + 2 mid-verse, WEB 255 + 25 mid-verse entries on 24 verses, SBL 508, double brackets 3, "
      "RP-SBL differences 501, WEB footnotes 38, RP and WEB agree on 71 starts)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["sbl_double_brackets"]), len(pm["rp_sbl_differences"]), len(FN), len(RPS & WEBS))
      == (84, 2, 255, 25, 24, 508, 3, 501, 38, 71), (len(RPS), len(RPM), len(WEBS), len(SBL)))
check("no RP mid-verse pilcrow is also an RP start", not (RPM & RPS), sorted(RPM & RPS))
check("each RP mid-verse pilcrow stands inside its verse (0 < offset <= the RP body length), at a WEB mid-verse verse: "
      "3:19 at 47 and 6:6 at 38",
      all(0 < off_ <= len(RPV[tuple(int(x) for x in k_.split(".")[1:])]) for k_, off_ in pm["rp_paragraph_midverse"].items())
      and set(pm["rp_paragraph_midverse"]) <= set(pm["web_paragraph_midverse"])
      and pm["rp_paragraph_midverse"] == {key(3, 19): 47, key(6, 6): 38}, pm["rp_paragraph_midverse"])
check("re-measured W1 neighbours of the RP mid-verse pilcrows: 3:20 is no RP start and 6:7 is one",
      key(3, 20) not in RPS and key(6, 7) in RPS)

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling|\bRom\b|Romans|\bJohn\b", re.I)
# Mark T3: the measured Mark figures the tools may state (the counts 678, 673, 84, 255, 25, 24, 508, 501, 38, 41 and 71;
# the zone verses 7:16, 9:44, 9:46, 11:26 and 15:28; the mid-verse pilcrows 3:19 at offset 47 and 6:6 at offset 38; the
# bracket verses 16:8, 16:9 and chapter 16's last verse, 20; 16:21; the U+037E verses 7:19 and 14:60; U+2E04/U+2E05 at 8:35)
MEASURED = {678, 673, 16, 84, 255, 25, 24, 508, 501, 38, 41, 71, 47, 44, 46, 11, 26, 15, 28, 19, 20, 21, 14, 60, 35}
PRED_TOTALS = {357, 437, 879, 878, 433, 430}   # lineage: predecessor verse totals (Dan 357, 1Cor 437, John 879/878, Romans 433/430); no string may carry one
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
            if node.module == "mark_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "mark_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(mark_lib, n))
    parity[tool] = {"mark_lib_names_used": sorted(used), "missing": missing}
    check("%s: every mark_lib name it uses exists" % tool, not missing, missing)
    check("%s: no dan_lib import" % tool, "dan_lib" not in imports, sorted(imports))
    consts = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    read_by[tool] = sorted(s for s in consts if re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", s))
    lines = text.splitlines()
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.NUMBER:
            nums, emitted, where = [tok.string], False, "number"
        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # Rom T3: comments too (E-65: tokenize sees them)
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
            cls = "lineage" if LINEAGE_LINE.search(line) else ("mark_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "mark_measured": "keep: measured Mark figure"}.get(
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
# K2-D6: a Python child started without -B caches mark_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_mark.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Mark port) is not installed yet.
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
read_by["mark_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "mark_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v[k] for k in ("id", "section", "ref", "lineage", "text_source", "tool")} for v in VEC],
        "disabled": DISABLED, "mark_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
