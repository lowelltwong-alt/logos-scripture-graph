#!/usr/bin/env python3
"""_test_marks_tools_rev.py - T3 (rev_p0_toolport_t3_a1#e1) test of the three Revelation ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Rev_rp.txt / Rev_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Rev.json and rev_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' (carried from the Romans test SRCR, with Romans' own lineage for it: John's test SRC0, the 1Cor test SRC1, the
predecessor test DANTEST, or 'created' there) or 'created' (written for Revelation by this lane).

Usage: _test_marks_tools_rev.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). rev_lib, greek_lib and the
               Revelation data always come from this file's directory and its parent (PYTHONPATH), so a deliberately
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
import rev_lib  # noqa: E402
from rev_lib import GREEK_RUN, LAST_VERSE, SIGLA, bounded_in, nfc, strip_accents  # noqa: E402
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
SRCR = "Rom/tools/_test_marks_tools_rom.py"     # lineage: the test this one is ported from (Rev T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Rev T3: a vector carried from the Romans test, which carried it from John's test (its line n there) with John's
    own lineage for it."""
    return "ported: %s (Romans lineage: ported: %s line %d (John lineage: %s))" % (SRCR, SRC0, n, prior)


RC = "ported: %s (created there for Romans)" % SRCR   # Rev T3: a vector the Romans lane created, carried here
NEW = "created"                                        # Rev T3: written for Revelation by this lane
POST: list = []                                        # Rev T3: (vector id, what, predicate over its flags)

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Rev.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Rev, re-measured: 11 mid-verse verses, 9 of them also starts): a mid-verse RP pilcrow is claimable at its own verse
WEBS = set(pm["web_paragraph_starts"])
WEBM = set(pm["web_paragraph_midverse"])
WEB = WEBS | WEBM
SBL = set(pm["sbl_variant_sites"])
ALLV = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]


def key(c, v):
    return "Rev.%d.%d" % (c, v)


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
w1_start = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) in RPS, "w1_start")   # Rev T3: W1's next verse is a start's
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
    return vid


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
H = "Hebrew arms (empty in Rev)"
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
cmv("ported §2", JL(180, PD(169)) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Rev.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", JL(182, PD(171)) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Rev.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", JL(184, PD(173)) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", JL(185, PD(174)) + " §2 lines 124-140 (mark type setumah; Rev has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", JL(187, PD(176)) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", JL(191, PD(180)) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", JL(193, PD(182)) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Rev)",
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
for k in sorted(SBL):   # Rev T3: SBLGNT's own 12:18 is claimed on its face (sbl:); a bare 12:18 names no verse (below)
    z_ = tuple(int(x) for x in k.split(".")[1:]) in rev_lib.SBL_ONLY
    cmv("every SBL site", JL(205, PC(194)), "SBL critical sign at %s." % (("sbl:" + k) if z_ else k.split(".", 1)[1].replace(".", ":")),
        {"paragraph_mark_claim": False}, ref=("sbl:" + k) if z_ else k)
for c_, v_ in ALLV:
    if key(c_, v_) in WEBS and key(c_, v_) not in RP and ks(nxt(c_, v_)) not in RP:
        cmv("WEB-only start is no RP claim", JL(208, PC(197)), "RP pilcrow at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))

# ---------------------------------------------------------------- T3 vectors created in John, ported here (fixtures chosen by code)
def pcv(k):
    return k.split(".", 1)[1].replace(".", ":")


for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", JL(217, C), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
mid_rp = [p for p in ALLV if key(*p) in RPM and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: an RP mid-verse pilcrow with no RP start before it (Rev: the first such verse, chosen by code; the row "
      "ends at the mid-verse verse, and an RP start at its close seam is disclosed too)", mid_rp, sorted(RPM))
if mid_rp:
    m_ = mid_rp[0]
    SPAN_M = "%s-%s" % (key(m_[0], m_[1] - 1), key(*m_))
    FIXTURES["span_rp_midverse"] = SPAN_M
    seam_ = nxt(*m_)
    seam_txt = (" The next RP pilcrow, at %s, opens the next row." % cv(seam_)) if ks(seam_) in RPS else ""
    RE_M = " (re-pointed: the span ends at the mid-verse verse, and an RP start at its close seam is disclosed too)"
    cmv("symmetry (RP mid-verse)", JL(225, C) + RE_M, "The discourse turns here.", {"mark_symmetry_gap": True}, span=SPAN_M)
    cmv("symmetry (RP mid-verse)", JL(226, C) + RE_M,
        "RP pilcrow at %s (mid-verse) opens the next paragraph.%s" % (cv(m_), seam_txt),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M)
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", JL(229, C), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (John's lane, kept by the Romans and Revelation ports): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, JL(233, C), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = [p for p in ALLV if not rev_lib.sbl_prints(*p)]   # Rev: empty, SBLGNT prints every WEB verse (checked below)
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", JL(237, C), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
# Rev T3 (re-pointed): the predecessor's verses that SBLGNT omits become the verse WEB and RP do not number, SBLGNT's
# 12:18 (rev_lib.SBL_ONLY): a bare claim or denial there names no verse on its face; on SBLGNT's face it is a real verse
Z18 = sorted(rev_lib.SBL_ONLY)[0]
Z131 = sorted(rev_lib.SBL_SPLIT_REMAINDER)[0]
RE_Z = " (re-pointed: from a verse SBLGNT omits to the bare 12:18, which names no verse on its face)"
cmv("12:18 on a face that does not print it", JL(240, C) + RE_Z, "SBL critical sign at %s." % cv(Z18),
    {"paragraph_mark_claim": True, "note~no verse on its face": True}, ref=key(*Z18))
# Rev FX (the Fable ruling T3B, item I11): flipped - a bare 12:18 names no verse on its face, so the named absence is
# flagged with the no-verse note (it asserted the pass)
cmv("12:18 on a face that does not print it", JL(242, C) + RE_Z, "No SBL sign stands at %s." % cv(Z18),
    {"false_mark_absence_claim": True, "note~no verse on its face": True}, ref=key(*Z18))
# Rev T3 (carried): the John section on its double-bracketed passage (John test lines 244-259) has no Revelation
# instance: rev_lib names no double-bracketed passage and no Revelation witness carries one. Each vector is disabled.
PA_WHY = ("no Revelation instance: rev_lib names no double-bracketed passage and no Revelation witness carries a double "
          "bracket (the test's own check 'no double bracket in any Revelation witness')")
DISABLED_CM = [{"lineage": JL(n_, C), "what": w_, "reason": PA_WHY} for n_, w_ in (
    (248, "check_marks: RP pilcrow at each RP start inside the double-bracketed passage (pass)"),
    (252, "check_marks: RP pilcrow at a non-start inside that passage (RED)"),
    (254, "check_marks: a sentence about SBLGNT's double brackets is no mark claim (pass)"),
    (258, "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)"))]

# ---------------------------------------------------------------- Rev T3 vectors (fixtures chosen by code from rev_lib and pmarks_Rev.json)
FIXTURES["sbl_only"] = "sbl:" + key(*Z18)
FIXTURES["split_remainder"] = key(*Z131)
Z = "Rev zones (12:18 printed by SBLGNT alone, 13:1 on every face)"
z18d = cvd(Z18)
SZ = "sbl:" + key(*Z18)
cmv(Z, NEW, "SBL critical sign at sbl:Rev.%s." % z18d, {"paragraph_mark_claim": key(*Z18) not in SBL}, ref=SZ)
cmv(Z, NEW, "The SBLGNT variant site (sbl:Rev.%s) is disclosed." % z18d, {"paragraph_mark_claim": key(*Z18) not in SBL}, ref=SZ)
cmv(Z, NEW, "No SBL sign stands at sbl:Rev.%s." % z18d, {"false_mark_absence_claim": key(*Z18) in SBL}, ref=SZ)
for face_ in ("web:", "rp:"):
    cmv(Z, NEW, "SBL critical sign at %sRev.%s." % (face_, z18d),
        {"paragraph_mark_claim": True, "note~no verse on its face": True}, ref=face_ + key(*Z18))
    # Rev FX (T3B I11): flipped - a web: or rp: 12:18 names no verse on its face, so the named absence is flagged
    cmv(Z, NEW, "No SBL sign stands at %sRev.%s." % (face_, z18d),
        {"false_mark_absence_claim": True, "note~no verse on its face": True}, ref=face_ + key(*Z18))
for face_ in ("", "web:", "rp:", "sbl:"):
    w_ = ("%sRev.%s" % (face_, z18d)) if face_ else cv(Z18)
    for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "A pilcrow stands at %s."):
        cmv(Z, NEW, s_ % w_, {"paragraph_mark_claim": True, "note~no verse on its face": True}, ref=face_ + key(*Z18))
# 13:1 is a verse on every face (its RP and WEB text opens with the standing clause; SBLGNT's lacks it)
for face_ in ("", "web:", "rp:", "sbl:"):
    w_ = ("%sRev.%s" % (face_, cvd(Z131))) if face_ else cv(Z131)
    cmv(Z, NEW, "RP pilcrow at %s." % w_, {"paragraph_mark_claim": key(*Z131) not in RP and ks(nxt(*Z131)) not in RPS},
        ref=face_ + key(*Z131))
    cmv(Z, NEW, "WEB paragraph at %s." % w_, {"paragraph_mark_claim": key(*Z131) not in WEB and ks(nxt(*Z131)) not in WEBS},
        ref=face_ + key(*Z131))
    cmv(Z, NEW, "SBL critical sign at %s." % w_, {"paragraph_mark_claim": key(*Z131) not in SBL}, ref=face_ + key(*Z131))
# a number past the book's last verse names no verse on any face
LC = max(LAST_VERSE)
PAST = (LC, LAST_VERSE[LC] + 1)
for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A pilcrow stands at %s.",
           "SBL critical sign at sbl:Rev.%s."):
    cmv(Z, NEW, s_ % (cvd(PAST) if "sbl:" in s_ else cv(PAST)),
        {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*PAST))
# a span written at 12:18 names no WEB verse: it is dropped, and the tool still answers (no crash)
B18 = (Z18[0], Z18[1] - 1)
cmv(Z, NEW, "RP pilcrow at %s closes the unit." % cv(B18),
    {"paragraph_mark_claim": key(*B18) not in RP and ks(nxt(*B18)) not in RPS, "mark_symmetry_gap": False}, span=key(*Z18))
# Rev FX (the Fable ruling T3B, item I11): a named absence at a number with no reading on the claim's own face is
# flagged with the no-verse note; an sbl: absence is read at SBLGNT's own 12:18; a chapter-scoped SBLGNT absence over
# chapter 12 reads SBLGNT's 12:18, and a chapter scope never makes 12:18 a no-verse number (fixtures chosen by code)
FX = "Rev FX: named absences at the seam and past the book (T3B I11)"
for face_ in ("", "web:", "rp:", "sbl:"):
    w_ = ("%sRev.%s" % (face_, z18d)) if face_ else cv(Z18)
    for s_ in ("No pilcrow stands at %s.", "No WEB paragraph stands at %s."):
        cmv(FX, NEW, s_ % w_, {"false_mark_absence_claim": True, "note~no verse on its face": True},
            ref=face_ + key(*Z18))
for s_ in ("No pilcrow stands at %s.", "No WEB paragraph stands at %s.", "No SBL sign stands at %s.",
           "No SBL sign stands at sbl:Rev.%s."):
    cmv(FX, NEW, s_ % (cvd(PAST) if "sbl:" in s_ else cv(PAST)),
        {"false_mark_absence_claim": True, "note~no verse on any face": True}, ref=key(*PAST))
check("fixture: SBLGNT's own %s carries a critical sign (pmarks_Rev.json sbl_variant_sites)" % cv(Z18),
      key(*Z18) in SBL, sorted(SBL)[:3])
fx_sbl = cmv(FX, NEW, "No SBL sign stands at sbl:Rev.%s." % z18d,
             {"false_mark_absence_claim": key(*Z18) in SBL, "note~no verse": False}, ref=SZ)
POST.append((fx_sbl, "the sbl: absence is read at SBLGNT's own %s, not as a no-verse number" % cv(Z18),
             lambda fl: any(key(*Z18) in (f.get("span_relevant_marks_mt_keys") or {}) and not f.get("no_verse_numbers")
                            for f in fl) == (key(*Z18) in SBL)))
CH_Z = "chapter %d" % Z18[0]
CH_SBL = any(int(k.split(".")[1]) == Z18[0] for k in SBL)
fx_ch = cmv(FX, NEW, "No SBL sign stands in %s." % CH_Z, {"false_mark_absence_claim": CH_SBL, "note~no verse": False})
POST.append((fx_ch, "a chapter-scoped SBLGNT absence over %s reads SBLGNT's %s" % (CH_Z, cv(Z18)),
             lambda fl: any(key(*Z18) in (f.get("span_relevant_marks_mt_keys") or {}) for f in fl) == (key(*Z18) in SBL)))
CH_RP = any(int(k.split(".")[1]) == Z18[0] for k in RP)
fx_chr = cmv(FX, NEW, "No pilcrow stands in %s." % CH_Z, {"false_mark_absence_claim": CH_RP, "note~no verse": False})
POST.append((fx_chr, "a chapter-scoped RP absence over %s never reads %s (SBLGNT's alone) and names no no-verse number"
             % (CH_Z, cv(Z18)),
             lambda fl: not any(key(*Z18) in (f.get("span_relevant_marks_mt_keys") or {}) or f.get("no_verse_numbers")
                                for f in fl)))
# Rev FXB (the Fable BOSS ruling on lane FX, item D1): the written END of a range is a named number too. A named
# absence whose range ends at a number with no reading on the claim's own face is flagged with the no-verse note; an
# sbl: range ending at SBLGNT's own 12:18 is read there; a real range is read as before (fixtures chosen by code)
FXB = "Rev FXB: a named absence whose range ends at a no-verse number (FX ruling D1)"
RZ = "%s-%d" % (cv(B18), Z18[1])
for s_ in ("No pilcrow stands at %s.", "No WEB paragraph stands at %s.", "No SBL sign stands at %s.",
           "No SBL sign stands at %s (see the seam).", "No SBL sign stands here (%s)."):
    cmv(FXB, NEW, s_ % RZ, {"false_mark_absence_claim": True, "note~no verse on its face": True}, ref=key(*Z18))
cmv(FXB, NEW, "No pilcrow stands at %s-%s." % (cv(B18), cv(Z18)),
    {"false_mark_absence_claim": True, "note~no verse on its face": True}, ref=key(*Z18))
fxb_sbl = cmv(FXB, NEW, "No SBL sign stands at sbl:Rev.%s-%d." % (cvd(B18), Z18[1]),
              {"false_mark_absence_claim": key(*Z18) in SBL or key(*B18) in SBL, "note~no verse": False}, ref=SZ)
POST.append((fxb_sbl, "an sbl: range ending at SBLGNT's own %s is read there, not as a no-verse number" % cv(Z18),
             lambda fl: any(key(*Z18) in (f.get("span_relevant_marks_mt_keys") or {}) and not f.get("no_verse_numbers")
                            for f in fl) == (key(*Z18) in SBL)))
fxb_past = cmv(FXB, NEW, "No SBL sign stands at %s-%d." % (cv((LC, LAST_VERSE[LC] - 2)), PAST[1]),
               {"false_mark_absence_claim": True, "note~no verse on any face": True}, ref=key(*PAST))
POST.append((fxb_past, "a range end past the book's last verse is listed as a no-verse number",
             lambda fl: any(any(n_.get("verse_cited") == key(*PAST) for n_ in f.get("no_verse_numbers") or [])
                            for f in fl)))
cmv(FXB, NEW, "No pilcrow stands at %s-%d." % (cv(q_span), q_span[1] + 4),
    {"false_mark_absence_claim": False, "note~no verse": False}, ref=SPAN_Q)
# a chapter's first verse: no RP verse-start pilcrow stands on one; a claim there is met only by a mid-verse pilcrow in
# that verse (2:1, 3:1) or, by W1, by an RP start at the chapter's second verse
CF = "chapter's first verse (RP)"
CH1 = [(c_, 1) for c_ in sorted(LAST_VERSE)]
check("no RP verse-start pilcrow falls on a chapter's first verse (0 of %d chapters)" % len(CH1),
      not [p for p in CH1 if key(*p) in RPS], [key(*p) for p in CH1 if key(*p) in RPS])
for p in CH1:
    cmv(CF, NEW, "RP pilcrow at %s opens the chapter." % cv(p),
        {"paragraph_mark_claim": key(*p) not in RP and ks(nxt(*p)) not in RPS}, ref=key(*p))
# the RP mid-verse pilcrows: the seven letter openings and 7:5-8
LT = "letter openings and 7:5-8 (RP mid-verse)"
OFFS = pm["rp_paragraph_midverse_offsets"]
LETTERS = [p for p in ALLV if key(*p) in RPM and key(*p) in WEBM]
TRIBES = [p for p in ALLV if len(OFFS.get(key(*p), [])) == 2]
check("the RP mid-verse pilcrows: 7 letter openings (each also a WEB mid-verse paragraph, one pilcrow each) and 4 "
      "verses with two each (7:5-8, each also an RP start), 15 in all; 2:1 and 3:1 carry no RP start",
      len(LETTERS) == 7 and all(len(OFFS[key(*p)]) == 1 for p in LETTERS)
      and TRIBES == [(7, v_) for v_ in range(5, 9)] and all(key(*p) in RPS for p in TRIBES)
      and sorted(RPM - RPS) == sorted(pm["rp_paragraph_midverse_without_start"]) == ["Rev.2.1", "Rev.3.1"]
      and sum(len(x) for x in OFFS.values()) == 15, (LETTERS, TRIBES))
for p in [q_ for q_ in ALLV if key(*q_) in RPM - RPS]:
    pv = (p[0] - 1, LAST_VERSE[p[0] - 1]) if p[1] == 1 else (p[0], p[1] - 1)
    cmv(LT, NEW, "RP pilcrow at %s (inside the letter's opening)." % cv(p), {"paragraph_mark_claim": False}, ref=key(*p))
    # W1's next verse never reaches a mid-verse-only pilcrow
    cmv(LT, NEW, "RP pilcrow at %s." % cv(pv), {"paragraph_mark_claim": key(*pv) not in RP}, ref=key(*pv))
    v1 = cmv(LT, NEW, "The vision closes.", {"mark_symmetry_gap": key(*pv) in RPS}, span="%s-%s" % (key(*pv), key(*pv)))
    POST.append((v1, "the row before %s owes no disclosure for its mid-verse pilcrow" % cv(p),
                 lambda fl, k=key(*p): not any(f.get("undisclosed_mt_key") == k for f in fl)))
    sp_ = "%s-%s" % (key(*p), key(p[0], p[1] + 1))
    v2 = cmv(LT, NEW, "The letter opens.", {"mark_symmetry_gap": True}, span=sp_)
    POST.append((v2, "the undisclosed mid-verse pilcrow at %s is interior, not the onset seam" % cv(p),
                 lambda fl, k=key(*p): any(f.get("undisclosed_mt_key") == k and f.get("direction") == "interior" for f in fl)))
    v3 = cmv(LT, NEW, "The RP pilcrow inside %s (mid-verse) opens the letter." % cv(p), {"paragraph_mark_claim": False}, span=sp_)
    POST.append((v3, "a disclosed mid-verse pilcrow at %s raises no gap" % cv(p),
                 lambda fl, k=key(*p): not any(f.get("undisclosed_mt_key") == k for f in fl)))
    cmv(LT, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=sp_)
SP7 = "%s-%s" % (key(*TRIBES[0]), key(*TRIBES[-1]))
FIXTURES["span_tribes"] = SP7
v4 = cmv(LT, NEW, "The sealing list runs on.", {"mark_symmetry_gap": True}, span=SP7)
POST.append((v4, "every verse of 7:5-8 is owed a disclosure", lambda fl: {key(*p) for p in TRIBES}
             <= {f.get("undisclosed_mt_key") for f in fl}))
for p in TRIBES:
    cmv(LT, NEW, "RP pilcrow at %s (two mid-verse)." % cv(p), {"paragraph_mark_claim": False}, ref=key(*p))
cmv(LT, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span="%s-%s" % (key(*TRIBES[0]), key(*TRIBES[0])))
cmv("typed absence", RC + " (re-pointed: the span-scoped SBL absence, from the zone span of the test this one is ported from to 7:5-8)", "No SBL sign stands in this span.", {"false_mark_absence_claim": any(key(*p) in SBL for p in TRIBES)}, span=SP7)
cmv("symmetry", C + " (T3B ruling on T3A1 D1: the span field of a row discloses nothing by itself)", "A pilcrow opens the next unit.", {"mark_symmetry_gap": True}, span="%s-%s" % (key(*rp_int), key(rp_int[0], rp_int[1] + 2)))
cmv("symmetry", C + " (T3B ruling on T3A1 D1: the control, the onset start named in prose)", "RP pilcrow at %s opens the unit." % cv(rp_int), {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span="%s-%s" % (key(*rp_int), key(rp_int[0], rp_int[1] + 2)))
# WEB mid-verse paragraphs at no WEB start (1:17, 22:20): claimable at their verse, never by W1 from the verse before
for p in [q_ for q_ in ALLV if key(*q_) in WEBM - WEBS]:
    pv = (p[0] - 1, LAST_VERSE[p[0] - 1]) if p[1] == 1 else (p[0], p[1] - 1)
    cmv(LT, NEW, "WEB paragraph at %s (mid-verse)." % cv(p), {"paragraph_mark_claim": False}, ref=key(*p))
    cmv(LT, NEW, "WEB paragraph at %s." % cv(pv), {"paragraph_mark_claim": key(*pv) not in WEB}, ref=key(*pv))
# an SBLGNT critical-sign site of each code point class
SG = "SBLGNT sign classes"
SBLV0 = rev_lib._read_tsv("Rev_sbl.txt")
SIGN_N = {cp: sum(t_.count(chr(cp)) for t_ in SBLV0.values()) for cp in range(0x2E00, 0x2E06)}
check("SBLGNT critical signs by code point: U+2E00 339, U+2E01 1, U+2E02 101, U+2E03 101 (542), none of U+2E04-U+2E05",
      SIGN_N == {0x2E00: 339, 0x2E01: 1, 0x2E02: 101, 0x2E03: 101, 0x2E04: 0, 0x2E05: 0}, SIGN_N)
for cp in range(0x2E00, 0x2E04):
    p = first(lambda c, v, cp=cp: chr(cp) in SBLV0.get((c, v), ""), "U+%04X" % cp)
    cmv(SG, NEW, "SBL critical sign at %s (U+%04X)." % (cv(p), cp), {"paragraph_mark_claim": key(*p) not in SBL}, ref=key(*p))
TY = "typed claims (Rev)"
m0 = sorted(RPM)[0]
cmv(TY, RC, "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, RC, "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RC, "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, RC, "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RC, "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RC, "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RC, "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RC, "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RC, "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RC, "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RC, "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
# Rev T3 (created): each remaining Hebrew-only class, a positive claim flagged and a denial passing
cmv(H, NEW, "A large letter stands at %s." % q, {"large_letter_claim_in_jer": True}, ref=key(*quiet))
cmv(H, NEW, "No large letter stands in this span.", {"large_letter_claim_in_jer": False}, span=SPAN_Q)
cmv(H, NEW, "No small nun stands at %s." % q, {"small_letter_claim_in_jer": False}, ref=key(*quiet))
cmv(H, NEW, "No selah closes this unit.", {"selah_claim_in_jer": False})
cmv(H, NEW, "No inverted nun stands in this span.", {"nonexistent_seg_claim_in_jer": False}, span=SPAN_Q)
cmv(H, NEW, "No setumah follows %s." % q, {"paragraph_mark_claim": False, "false_mark_absence_claim": False}, ref=key(*quiet))
cmv(H, NEW, "The puncta are absent.", {"puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = rev_lib._read_tsv("Rev_rp.txt")
SBLV = rev_lib._read_tsv("Rev_sbl.txt")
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
    ("n01", "tiers", JL(352, PC(291)), "Rev_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", JL(353, PC(292)), "Rev_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", JL(354, PD(293)) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Rev_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", JL(356, PC(295)), "Rev_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", JL(358, PC(297)), "Rev_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", JL(359, PC(298)), "Rev_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", JL(361, PD(300)) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Rev_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", JL(363, PC(302)), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", JL(364, PC(303)) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Rev_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + [
    {"lineage": JL(369, PD(308)) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Rev has no K/Q layer; there is no Qere tier"},
    {"lineage": JL(370, PD(309)) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": JL(371, PD(310)) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in John, ported here (sliced by code)
BR = rev_lib.DOUBLE_BRACKETS
DIFF = {tuple(int(x) for x in k_.split(".")[1:]) for k_ in pm["rp_sbl_differences"]}
k_sbn, sbn_run = pick(((k, w) for k, w in windows(SBLV, 2) if nfd(w) != w and not bounded_in(w, rp_j)), "sbl_only_nfd")
k_rpd, rpd_run = pick(((k, w) for k, w in windows(RPV, 3) if k in DIFF and not bounded_in(w, sbl_j)), "rp_differing")
# Rev T3 (re-pointed): the predecessor's zone verse is one SBLGNT omits; Revelation's is the standing clause, which RP
# prints in the first person at the head of its 13:1 and SBLGNT alone, in the third person, as its 12:18
k_rpz, rpz_run = pick(((k, w) for k, w in windows({Z131: RPV[Z131]}, 5)
                       if not bounded_in(w, sbl_j) and not bounded_in(w, sbl_u)), "rp_standing_clause")


def _signed():
    pat = re.compile(r"[^\s" + SIGLA + r",.;·:·]+ [" + SIGLA + r"][^\s" + SIGLA + r",.;·:·]+")
    for k in sorted(SBLV):
        for m in pat.finditer(SBLV[k]):
            sides = [x.strip() for x in re.split("[" + SIGLA + "]", m.group(0))]
            if all(len(x) >= 2 and pure(x) and one_run(x) and bounded_in(x, sbl_j) for x in sides):
                yield k, m.group(0)


k_sg, sg_run = pick(_signed(), "sbl_signed")


# Rev T3 (carried): the predecessor's double-bracket fixtures (John test lines 394-414) have no Revelation instance; the
# fixtures below are sliced by code, each from a verse other than its ported counterpart's. The standing clause's
# SBLGNT side is SBLGNT's 12:18, which RP does not number (re-pointed from a verse SBLGNT omits)
k_sbz, sbz_run = pick(((k, w) for k, w in windows({Z18: SBLV[Z18]}, 5)
                        if not bounded_in(w, rp_j) and bounded_in(w, sbl_j)), "sbl_standing_clause")
HYB = rpz_run.split()[0] + " " + sbz_run   # RP's first word joined to SBLGNT's wording: printed by neither witness
check("fixture: the standing clause binds by its own bytes, RP's form to RP 13:1 and SBLGNT's to SBLGNT 12:18, never "
      "across; a run joining RP's first word to SBLGNT's wording stands in neither witness",
      not bounded_in(rpz_run, sbl_u) and not bounded_in(sbz_run, rp_j) and Z18 not in RPV
      and not any(bounded_in(HYB, x_) for x_ in (rp_j, sbl_j, sbl_u)), (rpz_run, sbz_run))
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
    ("n10", "tiers", JL(417, C), "Rev_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", JL(419, C), "Rev_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n12", "standing clause (RP 13:1)", JL(421, C) + " (re-pointed: from RP alone at a verse SBLGNT omits to RP's "
     "first-person standing clause at the head of its 13:1, which SBLGNT does not print there)",
     "Rev_rp.txt %d:%d (RP's form of the standing clause)" % k_rpz, rpz_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1, "src.sbl": 0}),
    ("n13", "tiers", JL(423, C), "Rev_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n19", "standing clause (SBLGNT 12:18)", RC + " (re-pointed: from RP alone at a verse SBLGNT omits to SBLGNT alone "
     "at the verse RP does not number)", "Rev_sbl.txt %d:%d (SBLGNT's form; RP has no 12:18)" % k_sbz, sbz_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.sbl": 1, "src.rp": 0}),
    ("n20", "standing clause (SBLGNT 12:18)", RC + " (re-pointed as n19)", "Rev_sbl.txt %d:%d, NFD" % k_sbz, nfd(sbz_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1, "src.fixed_from_rp": 0}),
    ("n21", "differing verse", RC, "Rev_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RC, "Rev_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RC, "Rev_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RC, "Rev_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RC, "Rev_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RC, "Rev_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RC, "Rev_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RC, "Rev_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
    ("n29", "standing clause (RP 13:1)", NEW, "Rev_rp.txt %d:%d, NFD" % k_rpz, nfd(rpz_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1, "src.fixed_from_sbl": 0}),
    ("n30", "standing clause, never across", NEW, "Rev_rp.txt %d:%d first word + Rev_sbl.txt %d:%d run" % (k_rpz + k_sbz),
     HYB, {"ok": 0, "fixed": 0, "sbl_unsigned": 0, "mention": 0, "defect_count": 1}),
]
for n_, w_ in ((425, "n14: an SBLGNT run with the opening double bracket"), (427, "n15: that run, bracket left out"),
               (429, "n16: an SBLGNT run with the closing double bracket"), (431, "n17: that run, bracket left out"),
               (436, "n18: a run across a double bracket, bracket dropped")):
    DISABLED.append({"lineage": JL(n_, C), "what": "normalizer " + w_, "reason": PA_WHY})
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
            if rule.startswith("note~"):   # T3 (carried): a flag note must carry this text
                notes_ = [f.get("note", "") for f in flags if f.get("decision_id") == v["id"]]
                check("check_marks %s [%s] %s: a flag note carries %r" % (v["id"], v["section"], v["ref"], rule[5:]),
                      any(rule[5:] in n_ for n_ in notes_) == fires, notes_)
                continue
            got = rule in by.get(v["id"], set())
            check("check_marks %s [%s] %s: %s %s" % (v["id"], v["section"], v["ref"], rule,
                                                      "fires" if fires else "silent"),
                  got == fires, sorted(by.get(v["id"], set())))
    for vid_, what_, pred_ in POST:   # Rev T3: per-flag predicates (key, direction) on chosen vectors
        fl_ = [f for f in flags if f.get("decision_id") == vid_]
        check("check_marks %s: %s" % (vid_, what_), pred_(fl_),
              [{k_: f.get(k_) for k_ in ("rule", "undisclosed_mt_key", "direction")} for f in fl_][:6])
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
    # Rev T3 (carried; re-pointed): in a verse where RP and SBLGNT differ, and on each side of the standing clause,
    # --write supplies the bytes of the witness that carries the run: RP's for an RP-only run, SBLGNT's for an
    # SBLGNT-only one (w05: SBLGNT's 12:18, w06: RP's 13:1)
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", sbz_run), ("w06", rpz_run)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": nfd(run_)}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the NFD run becomes the carrying witness's bytes" % wid_, b_[0]["quote"] == run_,
              b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    for arg in [BOOKDIR / w_ for w_ in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt")] + \
               [td / w_ for w_ in ("REV_RP.TXT", "REV_SBL.TXT", "rev_web_clean.TXT")]:
        p = run(NORM, arg)
        try:
            o = json.loads(p.stdout)
        except json.JSONDecodeError:
            o = {}
        check("normalizer refuses witness argument %s" % arg.name, p.returncode == 2 and o.get("refused"), p.stdout[-200:])
    # T3 (carried, created for the predecessor port): a witness argument beside a real file refuses the whole run before anything is read or
    # written, and a bare witness name is refused before it is resolved or read
    good = td / "good.json"
    good.write_text(json.dumps([{"decision_id": "r02", "quote": nfd(rp_run)}], ensure_ascii=False), encoding="utf-8")
    before = good.read_bytes()
    for w_ in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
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
VEC.append({"id": "w01", "section": "write path", "ref": "Rev_rp.txt %d:%d" % k_rp, "lineage": JL(522, PC(383)),
            "text_source": "Rev_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": JL(525, PC(385)) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Rev_sbl.txt %d:%d" % k_sbn, "lineage": JL(527, C),
            "text_source": "Rev_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, k_w, src_w in (("w03", k_rpd2, "Rev_rp.txt"), ("w04", k_sbd, "Rev_sbl.txt"), ("w05", k_sbz, "Rev_sbl.txt"),
                         ("w06", k_rpz, "Rev_rp.txt")):
    VEC.append({"id": wid_, "section": "write path (Rev)", "ref": "%s %d:%d" % (src_w, *k_w),
                "lineage": NEW if wid_ == "w06" else RC + (" (re-pointed to SBLGNT's 12:18)" if wid_ == "w05" else ""),
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Rev)", "ref": "each witness beside a real file, with --write",
            "lineage": RC, "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Rev)", "ref": "each witness by bare relative name",
            "lineage": RC, "text_source": "name only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the SBLGNT face (Rev T3)
check("verse count 404 over 22 chapters", sum(LAST_VERSE.values()) == 404 and len(LAST_VERSE) == 22,
      (sum(LAST_VERSE.values()), len(LAST_VERSE)))
check("RP prints 404 verses and SBLGNT 405: SBLGNT alone prints 12:18", (len(RPV), len(SBLV)) == (404, 405)
      and set(SBLV) - set(RPV) == {Z18} and not set(RPV) - set(SBLV), (len(RPV), len(SBLV)))
bad_id = [p_ for p_ in ALLV if not (rev_lib.web_to_greek(*p_) == p_ and rev_lib.greek_to_web(*p_) == p_
                                    and rev_lib.mt_to_web_all(*p_) == [p_] and rev_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings over every WEB = RP verse (web_to_greek, greek_to_web, mt_to_web_all, web_to_mt): each holds "
      "at all 404, 13:1 included", not bad_id and len(ALLV) == 404, bad_id[:5])
check("each of those readings breaks at 12:18, which is no WEB or RP verse: None, None, [] and None",
      rev_lib.web_to_greek(*Z18) is None and rev_lib.greek_to_web(*Z18) is None
      and list(rev_lib.mt_to_web_all(*Z18)) == [] and rev_lib.web_to_mt(*Z18) is None)
check("sbl_prints is True at every WEB verse and at 12:18 (SBL_ONLY), and matches Rev_sbl.txt at each of them",
      SBL_GAP == [] and all(rev_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in ALLV + [Z18, PAST]), SBL_GAP)
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
bad_r = [p_ for p_ in ALLV if _cmm.readings(*p_) != [p_]]
check("check_marks.readings over all %d WEB = RP verses is the one direct pair" % len(ALLV), len(ALLV) == 404 and not bad_r,
      bad_r[:5])
sbl_face = [p_ for p_ in ALLV + [Z18] if rev_lib.sbl_prints(*p_)]
check("the SBLGNT face: %d verses printed, each one in Rev_sbl.txt" % len(sbl_face),
      len(sbl_face) == 405 and all(p_ in SBLV for p_ in sbl_face), len(sbl_face))
check("readings at 12:18 (sbl_only_verse): empty on the WEB = RP face; claim_readings reads it only for an SBL claim "
      "written on SBLGNT's face", _cmm.readings(*Z18) == [] and _cmm.claim_readings(*Z18, "SBL", True) == [Z18]
      and _cmm.claim_readings(*Z18, "SBL", False) == [] and _cmm.claim_readings(*Z18, "RP", True) == []
      and _cmm.claim_readings(*Z18, "WEB", True) == [])
SK = rev_lib.skeleton
s18, r131, s131 = SK(SBLV[Z18]).split(), SK(RPV[Z131]).split(), SK(SBLV[Z131]).split()
check("readings at 13:1 (sbl_split_remainder): the one pair, printed by RP and SBLGNT; RP's 13:1 opens with the standing "
      "clause, which SBLGNT prints as 12:18 with its verb in another person, and SBLGNT's 13:1 lacks it (rev_lib.skeleton)",
      _cmm.readings(*Z131) == [Z131] and Z131 in RPV and Z131 in SBLV and s18[0] == r131[0] and s18[1] != r131[1]
      and s18[2:] == r131[2:len(s18)] and s131[:len(s18)] != r131[:len(s18)], (len(s18), len(r131)))
check("a number past the book's last verse names no verse on any face", _cmm.readings(*PAST) == []
      and not rev_lib.sbl_prints(*PAST) and rev_lib.web_to_mt(*PAST) is None)
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout, declared not one-to-one, 2 zones = SBL_ONLY (sbl_only_verse) + "
      "SBL_SPLIT_REMAINDER (sbl_split_remainder)", OM.get("identity_throughout") is False
      and OM.get("ref_offset_zero_throughout") is True and len(OM.get("zones", [])) == 2
      and all(z_.get("offset") == 0 for z_ in OM["zones"])
      and zk == {"sbl_only_verse": set(rev_lib.SBL_ONLY), "sbl_split_remainder": set(rev_lib.SBL_SPLIT_REMAINDER)}, zk)
check("language_of is Greek at every WEB verse (no language zone), and names none at 12:18",
      {rev_lib.language_of(*p_) for p_ in ALLV} == {"Greek"} and rev_lib.language_of(*Z18) is None)
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if ";" in t_)
check("the only non-NFC witness verse is the U+037E one (%s), as the normalizer's letters_nfc states" % U37E,
      P_SINGLE == U37E == ["sbl 15:4"], (P_SINGLE, U37E))
web_text = (BOOKDIR / "Rev_web_clean.txt").read_text(encoding="utf-8")
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search("[%s-%s]" % (chr(0x590), chr(0x5FF)), t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in rev_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Revelation witness (the predecessor's double-bracket arms are disabled)", not dbl, dbl)
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b|K/Q", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Revelation witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
FN = pm["web_footnote_verses"]
check("WEB footnotes: 55 bare [fn] markers on the 49 web_footnote_verses, whose counts sum to 55; the clean text carries "
      "no note text, so no footnote can be a K/Q note and the note route stays closed",
      web_text.count("[fn]") == sum(FN.values()) == 55 and len(FN) == 49 and not re.search(r"\bNU\b", web_text),
      (web_text.count("[fn]"), len(FN)))
check("pmarks counts (RP 65 starts + 11 mid-verse verses holding 15 pilcrows, WEB 128 + 13 mid-verse entries on 12 "
      "verses, SBL 264, RP-SBL differences 262, WEB footnotes 49)",
      (len(RPS), len(RPM), sum(len(x) for x in OFFS.values()), len(WEBS), len(pm["web_paragraph_midverse"]), len(WEBM),
       len(SBL), len(pm["rp_sbl_differences"]), len(FN)) == (65, 11, 15, 128, 13, 12, 264, 262, 49),
      (len(RPS), len(RPM), len(WEBS), len(SBL)))
check("every RP mid-verse pilcrow offset stands inside its verse body (0 < offset < body length + 3)",
      all(0 < off_ < len(RPV[tuple(int(x) for x in k_.split(".")[1:])]) + 3 for k_, o_ in OFFS.items() for off_ in o_), OFFS)
check("the letter openings are RP mid-verse pilcrows and WEB mid-verse paragraphs alike; 7:5-8 are RP only; WEB's 1:17 "
      "and 22:20 are WEB mid-verse paragraphs at no WEB start",
      RPM & WEBM == {key(*p) for p in LETTERS} and RPM - WEBM == {key(*p) for p in TRIBES}
      and sorted(WEBM - WEBS) == ["Rev.1.17", "Rev.22.20"], sorted(WEBM - WEBS))

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling", re.I)
# Rev T3: the measured Revelation figures the tools may state (404/405 verses, 22 chapters, 65/11/15/128/13/12 marks,
# 264/262/49/55, the sign classes 339/101, the zone verses 12:18 and 13:1, the last verses 12:17 and 22:21, 1:20, 2:29, 15:4)
MEASURED = {404, 405, 22, 65, 11, 15, 128, 13, 12, 264, 262, 49, 55, 339, 101, 18, 17, 21, 20, 29, 14}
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
            if node.module == "rev_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "rev_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(rev_lib, n))
    parity[tool] = {"rev_lib_names_used": sorted(used), "missing": missing}
    check("%s: every rev_lib name it uses exists" % tool, not missing, missing)
    check("%s: no dan_lib import" % tool, "dan_lib" not in imports, sorted(imports))
    check("%s: uses neither SBL_ABSENT nor WEB_EMPTY (empty in rev_lib, no Revelation meaning)" % tool,
          not used & {"SBL_ABSENT", "WEB_EMPTY"}, sorted(used & {"SBL_ABSENT", "WEB_EMPTY"}))
    consts = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    read_by[tool] = sorted(s for s in consts if re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", s))
    lines = text.splitlines()
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.NUMBER:
            nums, emitted, where = [tok.string], False, "number"
        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # T3 (carried): comments too (E-65: tokenize sees them)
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
            cls = "lineage" if LINEAGE_LINE.search(line) else ("rev_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "rev_measured": "keep: measured Rev figure"}.get(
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
# K2-D6: a Python child started without -B caches rev_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_rev.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Revelation port) is not installed yet.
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
read_by["rev_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "rev_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v.get(k) for k in ("id", "section", "ref", "lineage", "text_source", "tool", "expect")} for v in VEC],
        "disabled": DISABLED, "rev_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
