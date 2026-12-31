#!/usr/bin/env python3
"""_test_marks_tools_luke.py - T3 (luke_p0_toolport_t3_a1#e1) test of the three Luke ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Luke_rp.txt / Luke_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Luke.json and luke_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' (carried from the source test SRC_SOURCE, with that test's own lineage for it) or 'created' (written for Luke
by this lane, LC).
Luke T3 (created): every RP start, RP mid-verse verse, WEB start and SBLGNT sign site carries an exact-verse absence
vector, which takes no W1 neighbour, and every mark set check_marks reads (loaded_sets) is compared with
pmarks_Luke.json entry by entry, so a dropped mark can never go unseen.

Usage: _test_marks_tools_luke.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). luke_lib, greek_lib and the
               Luke data always come from this file's directory and its parent (PYTHONPATH), so a deliberately broken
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
import luke_lib  # noqa: E402
from luke_lib import GREEK_RUN, LAST_VERSE, SIGLA, bounded_in, nfc, strip_accents  # noqa: E402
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
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test the source test was ported from
SRC_SOURCE = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the source test this one is ported from (Luke T3)
LC = "created (Luke T3)"


def RL(prior):
    """Luke T3: the lineage of a vector carried from the source test, with that test's own lineage for it."""
    return prior if prior.startswith(LC) else "ported: %s (source lineage: %s)" % (SRC_SOURCE, prior)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """The source lane's helper: a vector carried from John's test (its line n there), with its lineage there."""
    return "ported: %s line %d (John lineage: %s)" % (SRC0, n, prior)

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Luke.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Luke, re-measured: 5 mid-verse, 3 of them RP starts too): a mid-verse RP pilcrow is claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = sorted(luke_lib.VERSES)   # Luke T3 logic change: the WEB verse set (1150), never a walk to a last NUMBER
_NXT = dict(zip(ALLV, ALLV[1:]))   # Luke T3: the next WEB verse, so 17:35 -> 17:37


def key(c, v):
    return "Luke.%d.%d" % (c, v)


def nxt(c, v):
    return _NXT.get((c, v))   # Luke T3 logic change: the next verse of luke_lib.VERSES (None after 24:53)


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


def inside(c, lo, hi):
    # Luke T3 logic change: every verse of the window is a verse of luke_lib.VERSES (no 17:36, no chapter overrun)
    return lo >= 1 and all((c, v) in luke_lib.VERSES for v in range(lo, hi + 1))


rp_only = first(lambda c, v: key(c, v) in RP and key(c, v) not in WEB and ks(nxt(c, v)) not in WEB, "rp_only")
web_only = first(lambda c, v: key(c, v) in WEBS and key(c, v) not in RP and ks(nxt(c, v)) not in RP, "web_only")
quiet = first(lambda c, v: all(x not in RP | WEB | SBL for x in (key(c, v), ks(nxt(c, v)))), "quiet")
w1_start = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) in RP, "w1_start")
sbl_site = first(lambda c, v: key(c, v) in SBL, "sbl_site")
sbl_w1 = first(lambda c, v: key(c, v) not in SBL and ks(nxt(c, v)) in SBL, "sbl_w1")
rp_int = first(lambda c, v: key(c, v) in RP and v >= 3 and inside(c, v - 2, v + 3)
               and none_in(RP, c, v - 2, v - 1) and none_in(RP, c, v + 1, v + 3), "rp_interior")
web_int = first(lambda c, v: key(c, v) in WEBS and v >= 2 and inside(c, v - 1, v + 2)
                and none_in(RP, c, v - 1, v + 2), "web_interior")
q_span = first(lambda c, v: inside(c, v, v + 5) and none_in(RP, c, v, v + 5), "quiet_span")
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
H = "Hebrew arms (empty in Luke)"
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
cmv("ported §2", JL(180, PD(169)) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Luke.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", JL(182, PD(171)) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Luke.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", JL(184, PD(173)) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", JL(185, PD(174)) + " §2 lines 124-140 (mark type setumah; Luke has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", JL(187, PD(176)) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", JL(191, PD(180)) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", JL(193, PD(182)) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Luke)",
    "the editorial note at %s records a ketiv/qere relative to BHS" % q, {"kq_claim": True}, ref=key(*quiet))
cmv("ported §4", JL(195, PD(184)) + " §4 lines 244-275 (span_covers_no_site_red)", "The puncta in this span carry the point.",
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
cmv("ported §5", JL(197, PD(186)) + " §5 lines 318-330 (t1_02)", "the puncta extraordinaria sit at %s in this span" % q,
    {"puncta_claim_in_ezek": True}, span=SPAN_Q)
# every site of every type, one row each (created): each type accepted at its own sites; RP never taken from WEB
for k in sorted(RP):
    cmv("every RP start", JL(201, PC(190)), "RP pilcrow at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(WEB):
    cmv("every WEB start", JL(203, PC(192)), "WEB paragraph at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for k in sorted(SBL):
    cmv("every SBL site", JL(205, PC(194)), "SBL critical sign at %s." % k.split(".", 1)[1].replace(".", ":"), {"paragraph_mark_claim": False}, ref=k)
for c_, v_ in ALLV:
    if key(c_, v_) in WEBS and key(c_, v_) not in RP and ks(nxt(c_, v_)) not in RP:
        cmv("WEB-only start is no RP claim", JL(208, PC(197)), "RP pilcrow at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))

# ---------------------------------------------------------------- T3 vectors created in an earlier port, carried here (fixtures chosen by code)
def pcv(k):
    return k.split(".", 1)[1].replace(".", ":")


for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", JL(217, C), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
mid_rp = [p for p in ALLV if key(*p) in RPM and key(*p) not in RPS and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: an RP mid-verse pilcrow that is no RP start, with no RP start before it (Luke T3: %s; 6:20, 6:21 "
      "and 6:25 also open with an RP pilcrow, so the mid-verse key is tested alone at 9:43 or 19:38)" % mid_rp,
      mid_rp, sorted(RPM))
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
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", JL(229, C), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (kept from the earlier ports): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, JL(233, C), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = [p for p in ALLV if not luke_lib.sbl_prints(*p)]
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", JL(237, C), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
for p in SBL_GAP:
    cmv("SBLGNT does not print the verse", JL(240, C), "SBL critical sign at %s." % cv(p), {"paragraph_mark_claim": True},
        ref=key(*p))
    cmv("SBLGNT does not print the verse", JL(242, C), "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": False},
        ref=key(*p))
# Luke T3 (re-measured): the double-bracket section the source test disabled has no Luke instance either: luke_lib
# names no such passage and no Luke witness carries a double bracket (MEASURED 0; checked below). Each stays disabled.
PA_WHY = ("no Luke instance: luke_lib names no double-bracketed passage and no Luke witness carries a double "
          "bracket (the test's own check 'no double bracket in any Luke witness')")
DISABLED_CM = [{"lineage": JL(n_, C), "what": w_, "reason": PA_WHY} for n_, w_ in (
    (248, "check_marks: RP pilcrow at each RP start inside the double-bracketed passage (pass)"),
    (252, "check_marks: RP pilcrow at a non-start inside that passage (RED)"),
    (254, "check_marks: a sentence about SBLGNT's double brackets is no mark claim (pass)"),
    (258, "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)"))]

# ---------------------------------------------------------------- Luke zone vectors (carried from the source test's zone section; fixtures chosen by code)
DOX = sorted(luke_lib.SBL_ABSENT)   # Luke: [(23, 17)], the absent_in_sbl verse (the source test's name DOX is kept)
EMPTY_ = sorted(luke_lib.WEB_EMPTY)
FIXTURES["sbl_absent"] = key(*DOX[0])
FIXTURES["web_empty"] = key(*EMPTY_[0])
Z = "Luke zones (23:17 absent in SBLGNT, the empty WEB marker 17:36)"
for p in DOX:
    # W1 start keying: a claim at N is met by a start at N or at the next verse
    cmv(Z, C, "RP pilcrow at %s." % cv(p), {"paragraph_mark_claim": key(*p) not in RP and ks(nxt(*p)) not in RP},
        ref=key(*p))
    cmv(Z, C, "WEB paragraph at %s." % cv(p), {"paragraph_mark_claim": key(*p) not in WEB and ks(nxt(*p)) not in WEB},
        ref=key(*p))
    cmv(Z, LC, "No WEB paragraph stands at %s." % cv(p), {"false_mark_absence_claim": key(*p) in WEB}, ref=key(*p))
cmv(Z, C, "The SBLGNT critical sign at %s marks a variant." % cv(DOX[0]),
    {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*DOX[0]))
for p in EMPTY_:
    for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A pilcrow stands at %s."):
        cmv(Z, C, s_ % cv(p), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*p))
    cmv(Z, LC, "No RP pilcrow stands at %s." % cv(p), {"false_mark_absence_claim": False}, ref=key(*p))
    cmv(Z, LC, "RP pilcrow at %s." % cv((p[0], p[1] - 1)),
        {"paragraph_mark_claim": key(p[0], p[1] - 1) not in RP and ks(nxt(p[0], p[1] - 1)) not in RP}, ref=key(p[0], p[1] - 1))
TY = "typed claims (Luke)"
m0 = sorted(RPM)[0]
cmv(TY, C, "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, C, "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, C, "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, C, "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, C, "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, C, "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, C, "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
# Luke T3 (re-pointed from the source test's SBLGNT-gap span): the span runs from the verse before the last RP start
# at or before 23:17 in chapter 23 through 23:17, so that start is interior; every RP key at its seams and interior is
# measured by code, and the disclosure vector names each one
r23 = max(p for p in ALLV if p[0] == DOX[0][0] and 2 <= p[1] <= DOX[0][1] and key(*p) in RP)
dox_span = [p for p in ALLV if p[0] == r23[0] and r23[1] - 1 <= p[1] <= DOX[-1][1]]
SPAN_D = "%s-%s" % (key(*dox_span[0]), key(*dox_span[-1]))
FIXTURES["span_sbl_absent"] = SPAN_D
rel_rp = sorted(key(*p) for p in dox_span + [nxt(*dox_span[-1])] if p and key(*p) in RP)
check("fixture: the 23:17 span %s holds RP keys at its seams or interior, measured by code: %s" % (SPAN_D, rel_rp),
      key(*r23) in rel_rp, rel_rp)
SD = "symmetry and absence (Luke 23:17 span)"
cmv(SD, C, "The argument closes here.", {"mark_symmetry_gap": True}, span=SPAN_D)
cmv(SD, C, " ".join("The RP pilcrow at %s opens a paragraph." % pcv(k_) for k_ in rel_rp),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_D)
cmv(SD, C, "No SBL sign stands in this span.", {"false_mark_absence_claim": any(key(*p) in SBL for p in dox_span)},
    span=SPAN_D)
cmv(H, C, "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, C, "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, C, "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, C, "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)

H2 = "Hebrew arms: denials (Luke T3, created)"
cmv(H2, LC, "No selah stands in this span.", {"selah_claim_in_jer": True}, span=SPAN_Q)
cmv(H2, LC, "No small nun stands in this span.", {"small_letter_claim_in_jer": True}, span=SPAN_Q)
cmv(H2, LC, "No inverted nun stands in this span.", {"nonexistent_seg_claim_in_jer": True}, span=SPAN_Q)
cmv(H2, LC, "No large letter stands in this span.", {"large_letter_claim_in_jer": True}, span=SPAN_Q)
cmv(H2, LC, "There is no paseq in this span.", {"paseq_false_presence": False}, span=SPAN_Q)
cmv(H2, LC, "No setumah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)

# ---------------------------------------------------------------- Luke T3 (created): a dropped mark never goes unseen
# (lineage: the Acts T3 fix-up round, OW-40). Every entry of every mark set check_marks reads gets an exact-verse
# ABSENCE vector, which takes no W1 neighbour, so a missing entry silences its flag; the loaded sets themselves are
# compared entry by entry with pmarks_Luke.json below (loaded_sets), which also sees a mid-verse entry whose verse is
# an RP start too (6:20, 6:21, 6:25), where the merged key cannot show the loss.
EX = "exact verse (no W1)"
for k in sorted(RP):
    cmv(EX, LC, "No RP pilcrow stands at %s." % pcv(k), {"false_mark_absence_claim": True}, ref=k)
for k in sorted(WEB):
    cmv(EX, LC, "No WEB paragraph stands at %s." % pcv(k), {"false_mark_absence_claim": True}, ref=k)
for k in sorted(SBL):
    cmv(EX, LC, "No SBL sign stands at %s." % pcv(k), {"false_mark_absence_claim": True}, ref=k)
ADJ = sorted(k for k in RPS if ks(nxt(*[int(x) for x in k.split(".")[1:]])) in RP)
FIXTURES["adjacent_rp_starts"] = ADJ
check("adjacent RP starts measured by code (an RP start whose next verse carries an RP mark): %d %s" % (len(ADJ), ADJ),
      len(ADJ) == 11, ADJ)
for k in ADJ:
    cmv("adjacent RP start (exact verse)", LC, "There is no RP pilcrow at %s." % pcv(k), {"false_mark_absence_claim": True},
        ref=k)

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = luke_lib._read_tsv("Luke_rp.txt")
SBLV = luke_lib._read_tsv("Luke_sbl.txt")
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
    ("n01", "tiers", JL(352, PC(291)), "Luke_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", JL(353, PC(292)), "Luke_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", JL(354, PD(293)) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Luke_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", JL(356, PC(295)), "Luke_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", JL(358, PC(297)), "Luke_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", JL(359, PC(298)), "Luke_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", JL(361, PD(300)) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Luke_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", JL(363, PC(302)), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", JL(364, PC(303)) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Luke_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + [
    {"lineage": JL(369, PD(308)) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Luke has no K/Q layer; there is no Qere tier"},
    {"lineage": JL(370, PD(309)) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": JL(371, PD(310)) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in an earlier port, carried here (sliced by code)
BR = luke_lib.DOUBLE_BRACKETS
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


# Luke T3 (re-pointed): the predecessor's double-bracket fixtures have no Luke instance either. Luke has ONE
# SBLGNT-absent verse (23:17), so the second 23:17 fixture is another window of that verse, not another verse
k_dox2, dox_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP}, 3)
                        if w != run_dox and nfd(w) != w and not bounded_in(w, sbl_j)), "rp_sbl_absent_created")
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
    ("n10", "tiers", JL(417, C), "Luke_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", JL(419, C), "Luke_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n12", "SBLGNT does not print the verse", JL(421, C), "Luke_rp.txt %d:%d" % k_dox, run_dox,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n13", "tiers", JL(423, C), "Luke_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n19", "23:17 (RP alone)", C, "Luke_rp.txt %d:%d (23:17; SBLGNT prints none)" % k_dox2, dox_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n20", "23:17 (RP alone)", C, "Luke_rp.txt %d:%d, NFD" % k_dox2, nfd(dox_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n21", "differing verse", C, "Luke_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", C, "Luke_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", C, "Luke_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", C, "Luke_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", C, "Luke_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", C, "Luke_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", C, "Luke_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", C, "Luke_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
]
for n_, w_ in ((425, "n14: an SBLGNT run with the opening double bracket"), (427, "n15: that run, bracket left out"),
               (429, "n16: an SBLGNT run with the closing double bracket"), (431, "n17: that run, bracket left out"),
               (436, "n18: a run across a double bracket, bracket dropped")):
    DISABLED.append({"lineage": JL(n_, C), "what": "normalizer " + w_, "reason": PA_WHY})
NV += NV2


# Luke T3 (created): SBLGNT's square brackets, sliced by code. GREEK_RUN splits at a bracket, so a quote that keeps
# it is judged side by side; a quote that drops it is one run, ok from RP where RP prints those words, else a defect
BRK = re.compile(r"([^\s\[\]" + SIGLA + r"]+)\s*[" + SIGLA + r"]*[\[\]][" + SIGLA + r"\[\]]*\s*([^\s\[\]" + SIGLA + r"]+)")


def _brackets():
    for m in BRK.finditer(sbl_j):
        cand = m.group(1) + " " + m.group(2)
        if one_run(cand) and GREEK_RUN.search(m.group(1)) and GREEK_RUN.search(m.group(2)):
            yield m.group(0), cand


BRV = list(_brackets())
brk_keep = next((raw for raw, cand in BRV), None)
brk_rp = next((cand for raw, cand in BRV if bounded_in(cand, rp_j)), None)
brk_none = next((cand for raw, cand in BRV
                 if not (bounded_in(cand, rp_j) or bounded_in(cand, sbl_j) or bounded_in(cand, sbl_u))), None)
check("fixture: SBLGNT square-bracket runs sliced by code (kept %r; dropped, RP prints it %r; dropped, in neither %r)"
      % (brk_keep, brk_rp, brk_none), brk_keep and brk_rp and brk_none)
NV += [
    ("n29", "square bracket", LC, "Luke_sbl.txt, a run with its square bracket and sign: %r" % brk_keep, brk_keep or "",
     {"defect_count": 0, "fixed": 0, "sbl_unsigned": 0}),
    ("n30", "square bracket", LC, "Luke_sbl.txt, bracket and sign dropped, RP prints the words: %r" % brk_rp, brk_rp or "",
     {"defect_count": 0, "src.rp": 1}),
    ("n31", "square bracket", LC, "Luke_sbl.txt, bracket and sign dropped, in neither witness: %r" % brk_none,
     brk_none or "", {"defect_count": 1, "kind": "in_neither_witness"}),
]
for vid, sec, lin, src, val, exp in NV:
    VEC.append({"id": vid, "section": sec, "ref": src, "lineage": lin, "text_source": src, "tool": NORM,
                "row": {"decision_id": vid, "quote": val}, "expect": exp})

import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)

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
            if rule.startswith("note~"):   # a flag note must carry this text (source test)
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
    # an earlier port's T3 --write case (ported): an SBLGNT-only NFD run becomes the SBL bytes (fixed_from_sbl)
    wf2 = td / "write_case_sbl.json"
    wf2.write_text(json.dumps([{"decision_id": "w02", "quote": nfd(sbn_run)}], ensure_ascii=False), encoding="utf-8")
    p = run(NORM, "--write", wf2)
    back2 = json.loads(wf2.read_text(encoding="utf-8"))
    check("normalizer --write: an SBLGNT-only NFD run becomes the SBL bytes", back2[0]["quote"] == sbn_run,
          back2[0]["quote"][:40])
    # (source test, created there): in a verse where RP and SBLGNT differ, and at 23:17, --write supplies the bytes of the
    # witness that carries the run: RP's for an RP-only run, SBLGNT's for an SBLGNT-only one
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", dox_run)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": nfd(run_)}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the NFD run becomes the carrying witness's bytes" % wid_, b_[0]["quote"] == run_,
              b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    for arg in [BOOKDIR / w_ for w_ in ("Luke_rp.txt", "Luke_sbl.txt", "Luke_web_clean.txt", "Luke_web.usfm")] + \
               [td / w_ for w_ in ("LUKE_RP.TXT", "LUKE_SBL.TXT", "luke_web_clean.TXT", "LUKE_WEB.USFM")]:
        p = run(NORM, arg)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer refuses witness argument %s" % arg.name, p.returncode == 2 and o.get("refused"), p.stdout[-200:])
    # (source test, created there; Luke T3 adds Luke_web.usfm): a witness argument beside a real file refuses the whole run before anything is read or
    # written, and a bare witness name is refused before it is resolved or read
    good = td / "good.json"
    good.write_text(json.dumps([{"decision_id": "r02", "quote": nfd(rp_run)}], ensure_ascii=False), encoding="utf-8")
    before = good.read_bytes()
    for w_ in ("Luke_rp.txt", "Luke_sbl.txt", "Luke_web_clean.txt", "Luke_web.usfm"):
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
VEC.append({"id": "w01", "section": "write path", "ref": "Luke_rp.txt %d:%d" % k_rp, "lineage": JL(522, PC(383)),
            "text_source": "Luke_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": JL(525, PC(385)) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Luke_sbl.txt %d:%d" % k_sbn, "lineage": JL(527, C),
            "text_source": "Luke_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, k_w, src_w in (("w03", k_rpd2, "Luke_rp.txt"), ("w04", k_sbd, "Luke_sbl.txt"), ("w05", k_dox2, "Luke_rp.txt")):
    VEC.append({"id": wid_, "section": "write path (Luke)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": C,
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Luke)", "ref": "each witness beside a real file, with --write",
            "lineage": C, "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Luke)", "ref": "each witness by bare relative name",
            "lineage": C, "text_source": "name only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the SBLGNT face (T3, Luke)
check("WEB verse set: 1150 verses in 24 chapters; chapter 17 counts 36 (VERSE_COUNT) and ends at 37 (a count is not "
      "a last verse)", len(ALLV) == 1150 and len({c for c, _ in ALLV}) == 24 and luke_lib.VERSE_COUNT[17] == 36
      and max(v for c, v in ALLV if c == 17) == 37 and sum(luke_lib.VERSE_COUNT.values()) == 1150,
      (len(ALLV), luke_lib.VERSE_COUNT.get(17)))
check("RP prints 1150 verses and SBLGNT 1149; RP = WEB verse for verse", (len(RPV), len(SBLV)) == (1150, 1149)
      and set(RPV) == set(ALLV) == set(luke_lib.GREEK_VERSES), (len(RPV), len(SBLV)))
bad_id = [p_ for p_ in ALLV if not (luke_lib.web_to_greek(*p_) == p_ and luke_lib.greek_to_web(*p_) == p_
                                    and luke_lib.mt_to_web_all(*p_) == [p_] and luke_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings over every WEB = RP verse (web_to_greek, greek_to_web, mt_to_web_all, web_to_mt): the "
      "source test's equality holds at all 1150", not bad_id, bad_id[:5])
check("sbl_prints is False only at 23:17 (SBL_ABSENT), and matches Luke_sbl.txt at every verse",
      SBL_GAP == sorted(luke_lib.SBL_ABSENT) == [(23, 17)]
      and all(luke_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in ALLV), SBL_GAP)
bad_r = [p_ for p_ in ALLV if _cmm.readings(*p_) != [p_]]
check("check_marks.readings over all %d WEB verses is the one direct pair" % len(ALLV), len(ALLV) == 1150 and not bad_r,
      bad_r[:5])
greek_face = sorted(luke_lib.GREEK_VERSES)
bad_g = [p_ for p_ in greek_face if _cmm.readings(*p_) != [p_] or p_ not in RPV]
check("readings over all %d RP verses (GREEK_VERSES): the one direct pair, each printed by RP" % len(greek_face),
      len(greek_face) == 1150 and not bad_g, bad_g[:5])
sbl_face = [p_ for p_ in ALLV if luke_lib.sbl_prints(*p_)]
bad_sf = [p_ for p_ in sbl_face if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ not in SBLV]
check("readings over the 1149 SBLGNT-printed verses: the one direct pair, printed by RP and by SBLGNT",
      len(sbl_face) == 1149 and not bad_sf, bad_sf[:5])
bad_gap = [p_ for p_ in SBL_GAP if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ in SBLV or luke_lib.sbl_prints(*p_)]
check("readings at the absent_in_sbl verse (23:17): the one RP pair; SBLGNT does not print it",
      len(SBL_GAP) == 1 and not bad_gap, bad_gap)
check("the web_empty_marker (17:36): readings is empty, no face maps it, no witness prints it, the inventory does not "
      "count it, and it sits INSIDE chapter 17 (17:37 follows it)", EMPTY_ == [(17, 36)] and all(
          _cmm.readings(*p_) == [] and luke_lib.web_to_greek(*p_) is None and luke_lib.greek_to_web(*p_) is None
          and not luke_lib.sbl_prints(*p_) and p_ not in RPV and p_ not in SBLV and p_ not in luke_lib.VERSES
          and (p_[0], p_[1] + 1) in luke_lib.VERSES for p_ in EMPTY_), EMPTY_)
check("the walks step over 17:36: before_readings(17, 35, RP) reads 17:35 and 17:37, and a range 17:35-37 names "
      "17:35 and 17:37", _cmm.before_readings(17, 35, "RP") == [(17, 35), (17, 37)]
      and _cmm._range_items("17:35-37", 0, 8) == [[(17, 35), (17, 37)]], _cmm.before_readings(17, 35, "RP"))
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout, NOT the identity, 2 zones = SBL_ABSENT (absent_in_sbl) + WEB_EMPTY "
      "(web_empty_marker)", OM.get("identity_throughout") is False and OM.get("ref_offset_zero_throughout") is True
      and len(OM.get("zones", [])) == 2 and all(z_.get("offset") == 0 for z_ in OM["zones"])
      and zk == {"absent_in_sbl": set(luke_lib.SBL_ABSENT), "web_empty_marker": set(luke_lib.WEB_EMPTY)}, zk)
check("language_of is Greek at every verse (no language zone)", {luke_lib.language_of(*p_) for p_ in ALLV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if chr(0x37E) in t_)
check("the only non-NFC witness verses are the U+037E ones (%s), as the normalizer's letters_nfc states" % U37E,
      P_SINGLE == U37E == ["sbl 12:49", "sbl 6:3"], (P_SINGLE, U37E))
web_text = (BOOKDIR / "Luke_web_clean.txt").read_text(encoding="utf-8")
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search("[" + chr(0x590) + "-" + chr(0x5FF) + "]", t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in luke_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Luke witness (the predecessor's double-bracket arms stay disabled)", not dbl, dbl)
SQV = [(22, 19), (22, 20), (24, 40), (24, 51), (24, 52)]
check("SBLGNT's square brackets stand at 22:19, 22:20, 24:40, 24:51 and 24:52 only, each verse also a sign site; RP "
      "prints none", sorted(p_ for p_, t_ in SBLV.items() if "[" in t_ or "]" in t_) == SQV
      and all(key(*p_) in SBL for p_ in SQV) and not any("[" in t_ or "]" in t_ for t_ in RPV.values()))
DEVICE = re.compile(r"\b(?:keti[bv]|qere|K/Q|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Luke witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
FN = pm["web_footnote_verses"]
check("WEB footnotes: 49 bare [fn] markers on 46 footnote verses (their counts sum to 49), the clean text carrying "
      "markers only; 17:36 and 23:17 are among them, and the 17:36 marker is the line '[v] 36 [fn]'",
      web_text.count("[fn]") == sum(FN.values()) == 49 and len(FN) == 46 and "Luke.17.36" in FN and "Luke.23.17" in FN
      and "[v] 36 [fn]" in web_text.splitlines(), (web_text.count("[fn]"), len(FN)))
check("pmarks counts (RP 144 + 5 mid-verse, WEB 394 + 34 mid-verse, SBL 723, RP-SBL differences 733, WEB footnote "
      "verses 46, RP-WEB agreeing starts 124)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["rp_sbl_differences"]), len(FN), len(RPS & WEBS)) == (144, 5, 394, 34, 34, 723, 733, 46, 124),
      (len(RPS), len(RPM), len(WEBS), len(SBL)))
check("RP mid-verse pilcrows: 6:20, 6:21 and 6:25 are also RP starts (149 pilcrows in 146 keyed verses); 9:43 is also "
      "a WEB mid-verse start", sorted(RPM & RPS) == ["Luke.6.20", "Luke.6.21", "Luke.6.25"] and len(RPS | RPM) == 146
      and set(pm["rp_paragraph_midverse"]) & set(pm["web_paragraph_midverse"]) == {"Luke.9.43"}, sorted(RPM & RPS))
# Luke T3 (created): a mid-verse offset is a code-point index into the RP verse text BEFORE pilcrow removal (lane D):
# in the stored text the word that opens the paragraph starts at the offset less the pilcrows standing before it in
# the verse (one where the verse also opens with a pilcrow)
off_bad = []
for k_, off_ in pm["rp_paragraph_midverse"].items():
    t_ = RPV[tuple(int(x) for x in k_.split(".")[1:])]
    at_ = off_ - (1 if k_ in RPS else 0)
    if not (0 < at_ < len(t_) and t_[at_].isalpha() and t_[at_ - 1] == " "):
        off_bad.append(k_)
check("each RP mid-verse offset points at a word start once the earlier pilcrows are counted (pre-removal index)",
      not off_bad, off_bad)
check("WEB starts a paragraph at 23:17 and none at 17:36; no RP mark stands at 17:35, 17:37 or 23:17",
      "Luke.23.17" in WEBS and "Luke.17.36" not in WEB and not ({"Luke.17.35", "Luke.17.37", "Luke.23.17"} & RP))
LS = _cmm.loaded_sets(_cmm.load_pmarks()) if hasattr(_cmm, "loaded_sets") else None
check("check_marks exposes loaded_sets (the mark sets it reads)", isinstance(LS, dict))
FILE_SETS = {"rp_paragraph_starts": set(pm["rp_paragraph_starts"]), "rp_paragraph_midverse": dict(pm["rp_paragraph_midverse"]),
             "web_paragraph_starts": set(pm["web_paragraph_starts"]),
             "web_paragraph_midverse": set(pm["web_paragraph_midverse"]), "sbl_variant_sites": set(pm["sbl_variant_sites"])}
for name_, want_ in FILE_SETS.items():
    got_ = (LS or {}).get(name_)
    if isinstance(want_, dict):
        miss_ = sorted(k_ for k_ in want_ if not isinstance(got_, dict) or got_.get(k_) != want_[k_])
        extra_ = sorted(k_ for k_ in (got_ or {}) if k_ not in want_)
    else:
        miss_ = sorted(want_ - set(got_ or ()))
        extra_ = sorted(set(got_ or ()) - want_)
    check("loaded set %s equals pmarks_Luke.json entry by entry (%d entries)" % (name_, len(want_)),
          not miss_ and not extra_, {"missing": miss_[:5], "extra": extra_[:5]})
BM = _cmm.build_marks(_cmm.load_pmarks())
check("build_marks keys every RP, WEB and SBL entry under its own type, and nothing else",
      {k_ for k_, t_ in BM.items() if "RP" in t_} == RP and {k_ for k_, t_ in BM.items() if "WEB" in t_} == WEB
      and {k_ for k_, t_ in BM.items() if "SBL" in t_} == SBL, len(BM))

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling", re.I)
# Luke T3: the measured Luke figures the tools may state (verse totals and counts, the zone verses 17:36 and 23:17,
# the mid-verse verses 6:20, 6:21, 6:25, 9:43 and 19:38 with offsets 70, 47, 45, 53 and 10, the bracket verses 22:19-20,
# 24:40 and 24:51-52, the sign pair 22:43-44, the U+037E verses 6:3 and 12:49, chapter ends 1:80 and 8:56, the
# parenthesis verses 2:2, 2:36-37 and 7:29-30, the span 23:13-25 and the adjacent RP starts)
MEASURED = {1150, 1149, 24, 144, 394, 34, 723, 733, 46, 49, 124, 146, 149, 17, 36, 37, 23, 20, 21, 25, 43, 19, 38, 70,
            47, 45, 53, 10, 22, 40, 51, 52, 44, 12, 56, 80, 35, 18, 29, 30, 13, 15, 16, 11, 26, 27, 28, 32, 33, 24}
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
            if node.module == "luke_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "luke_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(luke_lib, n))
    parity[tool] = {"luke_lib_names_used": sorted(used), "missing": missing}
    check("%s: every luke_lib name it uses exists" % tool, not missing, missing)
    check("%s: no dan_lib import" % tool, "dan_lib" not in imports, sorted(imports))
    consts = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    read_by[tool] = sorted(s for s in consts if re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", s))
    lines = text.splitlines()
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.NUMBER:
            nums, emitted, where = [tok.string], False, "number"
        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # (source test): comments too (E-65: tokenize sees them)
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
            cls = "lineage" if LINEAGE_LINE.search(line) else ("luke_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "luke_measured": "keep: measured Luke figure"}.get(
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
# K2-D6: a Python child started without -B caches luke_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_luke.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Luke port) is not installed yet.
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
read_by["luke_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "luke_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

for v_ in VEC:   # Luke T3: every vector carried from the source test is labelled ported, with its lineage there
    v_["lineage"] = RL(v_["lineage"])
for d_ in DISABLED:
    d_["lineage"] = RL(d_["lineage"])
passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v[k] for k in ("id", "section", "ref", "lineage", "text_source", "tool")} for v in VEC],
        "disabled": DISABLED, "luke_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
