#!/usr/bin/env python3
"""_test_marks_tools_heb.py - T3 (heb_p0_toolport_t3_a1#e1) test of the three Hebrews ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Heb_rp.txt / Heb_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Heb.json, heb_device_inventory.json and heb_lib by code, so nothing Greek and no site is typed here. Each
vector is labelled 'ported' (with its line in the Romans test it is ported from, SRCR, and the Romans label for it,
which carries the John, 1Cor and predecessor lineage) or 'created' (written for Hebrews by this lane). A Romans vector
with no Hebrews instance is listed in the manifest's 'disabled' with its Romans line and the measured reason.

Usage: _test_marks_tools_heb.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). heb_lib, greek_lib and the
               Hebrews data always come from this file's directory and its parent (PYTHONPATH), so a deliberately broken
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
import heb_lib  # noqa: E402
from heb_lib import GREEK_RUN, LAST_VERSE, SIGLA, bounded_in, nfc, strip_accents  # noqa: E402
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
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test the Romans test was ported from
SRCR = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the test this one is ported from (Heb T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Lineage helper kept from the Romans test: a vector it carried from John's test (its line n there)."""
    return "ported: %s line %d (John lineage: %s)" % (SRC0, n, prior)


def RL(n, prior):
    """Heb T3: a vector carried from the Romans test (its line n there, SRCR), with the Romans label for it."""
    return "ported: %s line %d (Romans lineage: %s)" % (SRCR, n, prior)

RESULTS: list[dict] = []


def check(name, ok, detail=None):
    RESULTS.append({"name": name, "ok": bool(ok), **({} if ok else {"detail": str(detail)[:300]})})


def run(tool, *args, cwd=None):
    return subprocess.run([sys.executable, "-B", str(TOOLS / tool), *map(str, args)], capture_output=True,
                          text=True, encoding="utf-8", env=ENV, cwd=cwd)


# ---------------------------------------------------------------- data and fixture verses (chosen by code)
pm = json.loads((BOOKDIR / "pmarks_Heb.json").read_text(encoding="utf-8"))
RPS = set(pm["rp_paragraph_starts"])
RPM = set(pm["rp_paragraph_midverse"])
RP = RPS | RPM   # T3 (Heb, re-measured: RPM is EMPTY, so RP is RPS): a mid-verse RP pilcrow would be claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]


def key(c, v):
    return "Heb.%d.%d" % (c, v)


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


rp_only = next((p for p in ALLV if key(*p) in RP and key(*p) not in WEB and ks(nxt(*p)) not in WEB), None)
# Heb T3: rp_only has no Hebrews instance (every RP start has a WEB start at it or the next verse; checked below)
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
FIXTURES = {"rp_only": rp_only and key(*rp_only), "web_only": key(*web_only), "quiet": key(*quiet), "w1_start": key(*w1_start),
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
# Heb T3: no Hebrews verse carries an RP start without a WEB start at it or the next verse (MEASURED), so the two
# typed-claim vectors at an RP-only verse are disabled; the conflation they guard is still tested from the WEB side
# (web_only, below) and by the created vectors
check("fixture: no RP-only verse in Hebrews (every RP start has a WEB start at it or the next verse)", rp_only is None,
      rp_only)
RPONLY_WHY = "no Hebrews instance: every RP start (23) has a WEB start at the same verse or the next (MEASURED)"
DISABLED_RPONLY = [
    {"lineage": RL(149, JL(144, PC(133))), "what": "check_marks: RP pilcrow claim at an RP-only verse (pass)",
     "reason": RPONLY_WHY},
    {"lineage": RL(150, JL(145, PC(134))), "what": "check_marks: WEB paragraph claim at an RP-only verse (RED)",
     "reason": RPONLY_WHY}]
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
H = "Hebrew arms (empty in Heb)"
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
cmv("ported §2", RL(185, JL(180, PD(169))) + " §2 lines 124-140 (cm_puncta_oshb_*_red)", "The puncta at rp:Heb.%s mark the verse." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §2", RL(187, JL(182, PD(171))) + " §2 lines 124-140 (cm_small_letter)", "a small nun at rp:Heb.%s" % qd,
    {"small_letter_claim_in_jer": True}, ref=key(*quiet))
cmv("ported §2", RL(189, JL(184, PD(173))) + " §2 lines 124-140 (cm_selah)", "The selah here closes the unit.", {"selah_claim_in_jer": True})
cmv("ported §2", RL(190, JL(185, PD(174))) + " §2 lines 124-140 (mark type setumah; Heb has no PE/SAMEKH layer, so RED)",
    "a setumah follows %s" % qd, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv("ported §4", RL(192, JL(187, PD(176))) + " §4 lines 244-275 (negated_ok)",
    "No K/Q, no paseq, no puncta and no zone-dual issue touches this span.",
    {"kq_claim": False, "false_kq_absence_claim": False, "paseq_false_presence": False,
     "puncta_claim_in_ezek": False, "false_puncta_absence_claim": False}, span=SPAN_Q)
cmv("ported §4", RL(196, JL(191, PD(180))) + " §4 lines 244-275 (dotted_number_red)", "MT %s carries seven U+05C4 marks." % qd,
    {"puncta_claim_in_ezek": True}, ref=key(*quiet))
cmv("ported §4", RL(198, JL(193, PD(182))) + " §4 lines 244-275 (kq_editorial_note_ok; polarity flipped: the note route is closed in Heb)",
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


# Heb T3: rp_paragraph_midverse is EMPTY in Hebrews (MEASURED, checked below), so the Romans RP mid-verse vectors
# (Romans test lines 221-236) have no instance: the loop runs over the empty set and the span vectors are disabled
for k in sorted(RPM):
    cmv("RP mid-verse pilcrow", RL(222, JL(217, C)), "RP pilcrow at %s (mid-verse)." % pcv(k), {"paragraph_mark_claim": False}, ref=k)
check("fixture: RP has no mid-verse pilcrow in Hebrews (rp_paragraph_midverse == {})", RPM == set(), sorted(RPM))
MIDV_WHY = "no Hebrews instance: rp_paragraph_midverse is EMPTY in pmarks_Heb.json (MEASURED; tally 0)"
DISABLED_MIDV = [
    {"lineage": RL(222, JL(217, C)), "what": "check_marks: an RP pilcrow claim at each RP mid-verse pilcrow (pass); the "
     "loop above runs over the empty set", "reason": MIDV_WHY},
    {"lineage": "ported: %s line 224 (fixture check)" % SRCR, "what": "the fixture check for an RP mid-verse pilcrow with "
     "no RP start before it; replaced by the emptiness check above", "reason": MIDV_WHY},
    {"lineage": RL(233, JL(225, C)), "what": "check_marks: symmetry gap at an undisclosed RP mid-verse pilcrow (RED)",
     "reason": MIDV_WHY},
    {"lineage": RL(234, JL(226, C)), "what": "check_marks: the same row with it disclosed (pass)", "reason": MIDV_WHY},
]
non_rp = first(lambda c, v: key(c, v) not in RP and ks(nxt(c, v)) not in RP, "non_rp")
cmv("RP pilcrow at a non-pilcrow verse", RL(238, JL(229, C)), "RP pilcrow at %s." % cv(non_rp), {"paragraph_mark_claim": True},
    ref=key(*non_rp))
# T3 (John's lane, kept for Rom): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, RL(242, JL(233, C)), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = [p for p in ALLV if not heb_lib.sbl_prints(*p)]
for c_, v_ in ALLV:
    if key(c_, v_) not in SBL:
        cmv("SBL sign at a non-site", RL(246, JL(237, C)), "SBL critical sign at %d:%d." % (c_, v_), {"paragraph_mark_claim": True},
            ref=key(c_, v_))
# Heb T3 (re-pointed): SBL_GAP is EMPTY in Hebrews (SBLGNT prints all 303 verses, checked below), so the Romans
# vectors over it are re-pointed to the numbers past a chapter's end, which no face prints (PAST)
PAST = [(13, LAST_VERSE[13] + 1), (max(LAST_VERSE) + 1, 1)]
check("fixture: SBL_GAP is empty and PAST is 13:26 and 14:1", SBL_GAP == [] and PAST == [(13, 26), (14, 1)], (SBL_GAP, PAST))
for p in PAST:
    cmv("no face prints the verse (re-pointed from the SBLGNT print gap)", RL(249, JL(240, C)),
        "SBL critical sign at %s." % cv(p), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*p))
    cmv("no face prints the verse (re-pointed from the SBLGNT print gap)", RL(251, JL(242, C)),
        "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": False}, ref=key(*p))
# Heb T3: the John section on its double-bracketed passage (John test lines 244-259), disabled by the Romans port
# (Romans test lines 253-261), stays disabled: heb_lib names no such passage and no Hebrews witness carries a double
# bracket (checked below)
PA_WHY = ("no Hebrews instance: heb_lib names no double-bracketed passage and no Hebrews witness carries a double "
          "bracket (the test's own check 'no double bracket in any Hebrews witness')")
DISABLED_CM = [{"lineage": RL(l_, JL(n_, C)), "what": w_, "reason": PA_WHY} for l_, n_, w_ in (
    (258, 248, "check_marks: RP pilcrow at each RP start inside the double-bracketed passage (pass)"),
    (259, 252, "check_marks: RP pilcrow at a non-start inside that passage (RED)"),
    (260, 254, "check_marks: a sentence about SBLGNT's double brackets is no mark claim (pass)"),
    (261, 258, "check_marks: an SBL sign claim at a bracket verse that is no sign site (RED)"))]

# ---------------------------------------------------------------- Romans T3 vectors (created there): re-pointed or disabled
# Heb T3: SBL_ABSENT and WEB_EMPTY are EMPTY in Hebrews (heb_lib, MEASURED), so the Romans zone vectors have no instance.
# The W1 vectors at the zone verses (Romans test lines 269-274) are re-pointed to the allocation-seam verses, where RP
# and SBLGNT put words on different sides of a seam; the claims at the empty WEB marker (Romans lines 277-279) are
# re-pointed to PAST; the print-gap SBL claim (Romans line 275), the RP mid-verse claim (284) and the span section of
# Romans lines 289-300 are disabled or replaced as each entry says.
SEAMS = [tuple(tuple(int(x) for x in s_.split(":")) for s_ in pair_.split("|")) for pair_ in
         json.loads((BOOKDIR / "heb_device_inventory.json").read_text(encoding="utf-8"))["totals"]["allocation_seams"]]
FIXTURES["allocation_seams"] = ["%s|%s" % (key(*a_), key(*b_)) for a_, b_ in SEAMS]
FIXTURES["past_chapter_end"] = [key(*p) for p in PAST]
Z = "allocation seams (re-pointed from the Romans zones)"
for p in sorted({x for pair_ in SEAMS for x in pair_}):
    # W1 start keying: a claim at N is met by a start at N or N+1
    cmv(Z, RL(271, C), "RP pilcrow at %s." % cv(p), {"paragraph_mark_claim": key(*p) not in RP and ks(nxt(*p)) not in RP},
        ref=key(*p))
    cmv(Z, RL(273, C), "WEB paragraph at %s." % cv(p), {"paragraph_mark_claim": key(*p) not in WEB and ks(nxt(*p)) not in WEB},
        ref=key(*p))
    cmv(Z, C, "SBL critical sign at %s." % cv(p), {"paragraph_mark_claim": key(*p) not in SBL}, ref=key(*p))
ZP = "past a chapter's end (re-pointed from the Romans empty WEB marker)"
for p in PAST:
    for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBL critical sign at %s.", "A pilcrow stands at %s."):
        cmv(ZP, RL(279, C), s_ % cv(p), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*p))
DISABLED_ZONE = [
    {"lineage": RL(275, C), "what": "check_marks: an SBLGNT sign claim at a verse SBLGNT does not print is RED with the "
     "note 'SBLGNT does not print this verse'", "reason": "no Hebrews instance: SBLGNT prints all 303 verses (SBL_GAP is "
     "empty, MEASURED); that note arm is disabled in check_marks, and an SBL claim past a chapter's end is RED with the "
     "'no verse on any face' note (the PAST vectors)"},
    {"lineage": RL(284, C), "what": "check_marks: a pilcrow-sign claim inside the RP mid-verse pilcrow's verse (pass)",
     "reason": MIDV_WHY + "; the created mid-verse vectors below cover the claim"},
    {"lineage": "ported: %s lines 289-294 (fixture check)" % SRCR, "what": "the Romans closing span's only RP start is its "
     "first verse", "reason": "no Hebrews instance (SBL_ABSENT is empty); replaced by the onset-span fixture check below"},
]
TY = "typed claims (Heb)"
DISABLED_ZONE.append({"lineage": RL(282, C), "what": "check_marks: a typed RP claim ('Byzantine pilcrow') at an RP-only "
                      "verse (pass)", "reason": RPONLY_WHY})
cmv(TY, RL(283, C), "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RL(285, C), "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RL(286, C), "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RL(287, C), "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RL(288, C), "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
# Heb T3 (re-pointed from the Romans closing-span section, lines 289-300): a span whose only RP start is its FIRST verse
# (the onset seam under start keying), chosen by code; the SBLGNT absence claim is judged on a span holding a sign site
# and on one holding none
onset = first(lambda c, v: key(c, v) in RP and v + 3 <= LAST_VERSE[c] and none_in(RP, c, v + 1, v + 3), "rp_onset")
d_span = [(onset[0], onset[1] + i_) for i_ in range(3)]
SPAN_D = "%s-%s" % (key(*d_span[0]), key(*d_span[-1]))
FIXTURES["span_rp_onset"] = SPAN_D
rel_rp = sorted(key(*p) for p in d_span + [nxt(*d_span[-1])] if p and key(*p) in RP)
check("fixture: the only RP start the onset span's seams and interior hold is its first verse (the onset seam)",
      rel_rp == [key(*onset)], rel_rp)
SD = "symmetry and absence (Heb onset span, re-pointed from the Romans closing span)"
cmv(SD, RL(296, C), "The argument opens here.", {"mark_symmetry_gap": True}, span=SPAN_D)
cmv(SD, RL(297, C), "The RP pilcrow at %s opens the unit." % cv(onset),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_D)
s_int = first(lambda c, v: v + 3 <= LAST_VERSE[c] and key(c, v + 1) in SBL and none_in(RP, c, v, v + 3), "sbl_interior")
SPAN_S = "%s-%s" % (key(*s_int), key(s_int[0], s_int[1] + 2))
s_none = first(lambda c, v: v + 3 <= LAST_VERSE[c] and none_in(SBL, c, v, v + 2) and none_in(RP, c, v, v + 3), "sbl_quiet")
SPAN_SQ = "%s-%s" % (key(*s_none), key(s_none[0], s_none[1] + 2))
FIXTURES["span_sbl_site"], FIXTURES["span_sbl_quiet"] = SPAN_S, SPAN_SQ
cmv(SD, RL(299, C), "No SBL sign stands in this span.", {"false_mark_absence_claim": True}, span=SPAN_S)
cmv(SD, RL(299, C), "No SBL sign stands in this span.", {"false_mark_absence_claim": False}, span=SPAN_SQ)

# ---------------------------------------------------------------- Heb T3 brief vectors (created; fixtures chosen by code)
B = "Heb T3 brief vectors (created)"


def _kp(k_):
    return tuple(int(x) for x in k_.split(".")[1:])


p_rp = _kp(sorted(RP, key=_kp)[-1])
cmv(B, C, "RP pilcrow at %s." % cv(p_rp), {"paragraph_mark_claim": False}, ref=key(*p_rp))
p_norp = [p for p in ALLV if key(*p) not in RP and ks(nxt(*p)) not in RP][-1]
cmv(B, C, "RP pilcrow at %s." % cv(p_norp), {"paragraph_mark_claim": True}, ref=key(*p_norp))
cmv(B, C, "An RP pilcrow stands inside %s, mid-verse." % cv(p_norp), {"paragraph_mark_claim": True}, ref=key(*p_norp))
# a documented limit (named for the end review): the mid-verse qualifier is not read, so a mid-verse RP claim at an RP
# START verse binds to that start and passes, though RP has no mid-verse pilcrow in Hebrews
cmv(B, C, "An RP pilcrow stands inside %s, mid-verse." % cv(p_rp), {"paragraph_mark_claim": False}, ref=key(*p_rp))
web_only2 = [p for p in ALLV if key(*p) in WEBS and key(*p) not in RP and ks(nxt(*p)) not in RP][-1]
cmv(B, C, "WEB paragraph at %s." % cv(web_only2), {"paragraph_mark_claim": False}, ref=key(*web_only2))
cmv(B, C, "RP pilcrow at %s." % cv(web_only2), {"paragraph_mark_claim": True}, ref=key(*web_only2))
for k_ in pm["web_paragraph_midverse"]:
    p = _kp(k_)
    cmv(B, C, "WEB paragraph at %s (mid-verse)." % cv(p), {"paragraph_mark_claim": False}, ref=k_)
    cmv(B, C, "RP pilcrow at %s (mid-verse)." % cv(p), {"paragraph_mark_claim": k_ not in RP and ks(nxt(*p)) not in RP}, ref=k_)
p_sbl = _kp(sorted(SBL, key=_kp)[-1])
cmv(B, C, "SBLGNT critical sign at %s." % cv(p_sbl), {"paragraph_mark_claim": False}, ref=key(*p_sbl))
p_nosbl = [p for p in ALLV if key(*p) not in SBL][-1]
cmv(B, C, "SBLGNT critical sign at %s." % cv(p_nosbl), {"paragraph_mark_claim": True}, ref=key(*p_nosbl))
for p in PAST:
    for s_ in ("RP pilcrow at %s.", "WEB paragraph at %s.", "SBLGNT critical sign at %s.", "A ¶ stands at %s.",
               "A pilcrow after %s opens the next unit."):
        cmv(B, C, s_ % cv(p), {"paragraph_mark_claim": True, "note~no verse on any face": True}, ref=key(*p))
    cmv(B, C, "RP pilcrow at %s." % cvd(p), {"paragraph_mark_claim": True}, ref=key(*p))
# a row whose span itself names no verse (13:26): check_marks must not crash (the _seam guard), and its claim is RED
cmv(B, C, "No pilcrow stands at %s. RP pilcrow at %s." % (cv((13, LAST_VERSE[13])), cv(PAST[0])),
    {"paragraph_mark_claim": True}, span=key(*PAST[0]))
rp_int2 = [p for p in ALLV if key(*p) in RP and p[1] >= 3 and p[1] + 3 <= LAST_VERSE[p[0]]
           and none_in(RP, p[0], p[1] - 2, p[1] - 1) and none_in(RP, p[0], p[1] + 1, p[1] + 3)][-1]
SPAN_RP2 = "%s-%s" % (key(rp_int2[0], rp_int2[1] - 2), key(rp_int2[0], rp_int2[1] + 2))
FIXTURES["span_rp_interior_created"] = SPAN_RP2
cmv(B, C, "The argument turns here.", {"mark_symmetry_gap": True}, span=SPAN_RP2)
cmv(B, C, "RP pilcrow at %s opens the second paragraph." % cv(rp_int2),
    {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_RP2)
q2 = [p for p in ALLV if all(x not in RP | WEB | SBL for x in (key(*p), ks(nxt(*p))))][-1]
cmv(B, C, "A petuchah stands at %s." % cv(q2), {"paragraph_mark_claim": True}, ref=key(*q2))
cmv(B, C, "No petuchah stands at %s." % cv(q2), {"paragraph_mark_claim": False, "false_mark_absence_claim": False}, ref=key(*q2))
cmv(B, C, "The ketiv at %s is read." % cv(q2), {"kq_claim": True}, ref=key(*q2))
cmv(B, C, "There is no ketiv at %s." % cv(q2), {"kq_claim": False, "false_kq_absence_claim": False}, ref=key(*q2))
HEB_RULES = ("selah_claim_in_jer", "nonexistent_seg_claim_in_jer", "large_letter_claim_in_jer", "small_letter_claim_in_jer",
             "puncta_claim_in_ezek", "false_puncta_absence_claim", "paragraph_mark_claim", "false_mark_absence_claim",
             "mark_symmetry_gap", "paseq_false_presence", "kq_claim", "false_kq_absence_claim")
for s_ in ("The letter to the Hebrews argues from the Hebrew scriptures here.",
           "Hebrews 1:1 opens; HEBREWS, Hebrew and hebrews name the book or the language, never a mark."):
    cmv(B, C, s_, {r_: False for r_ in HEB_RULES}, span=SPAN_Q)
cmv(H, RL(301, C), "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RL(302, C), "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RL(304, C), "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RL(305, C), "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)

# ---------------------------------------------------------------- normalizer fixtures (sliced by code)
RPV = heb_lib._read_tsv("Heb_rp.txt")
SBLV = heb_lib._read_tsv("Heb_sbl.txt")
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
    ("n01", "tiers", RL(398, JL(352, PC(291))), "Heb_rp.txt %d:%d" % k_rp, rp_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n02", "tiers", RL(399, JL(353, PC(292))), "Heb_sbl.txt %d:%d" % k_sbl, sbl_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n03", "tiers", RL(400, JL(354, PD(293))) + " §6 lines 452-460 (D3, NFD half; the Qere half is disabled)",
     "Heb_rp.txt %d:%d, NFD" % k_rp, nfd(rp_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n04", "tiers", RL(402, JL(356, PC(295))), "Heb_sbl.txt %d:%d, sign removed" % k_uns, uns_run,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n05", "tiers", RL(404, JL(358, PC(297))), "Heb_rp.txt %d:%d, accent-stripped" % k_men, men_run, {"mention": 1, "defect_count": 0}),
    ("n06", "defects", RL(405, JL(359, PC(298))), "Heb_rp.txt %d:%d, acute made grave" % k_acc, acc_run,
     {"defect_count": 1, "kind": "accent_mismatch"}),
    ("n07", "defects", RL(407, JL(361, PD(300))) + " §10b lines 877-886 (S1-07 word-bounded presence)", "Heb_rp.txt %d:%d, first letter cut" % k_cut,
     cut_run, {"defect_count": 1, "kind": "cut_inside_a_witness_word"}),
    ("n08", "defects", RL(409, JL(363, PC(302))), "synthetic", NEITHER, {"defect_count": 1, "kind": "in_neither_witness"}),
    ("n09", "defects", RL(410, JL(364, PC(303))) + " (K2-D9: an NFD copy across a critical sign is E-01, not the counted tier)",
     "Heb_sbl.txt %d:%d, sign removed, NFD" % k_uns, nfd(uns_run),
     {"sbl_unsigned": 0, "defect_count": 1, "kind": "nfd_across_a_critical_sign"}),
]
DISABLED = DISABLED_CM + DISABLED_MIDV + DISABLED_ZONE + DISABLED_RPONLY + [
    {"lineage": RL(415, JL(369, PD(308))) + " §3 lines 217-226", "what": "Qere accepted / pointed-run tier", "reason": "Heb has no K/Q layer; there is no Qere tier"},
    {"lineage": RL(416, JL(370, PD(309))) + " §5 lines 366-372", "what": "Qere across a verse boundary", "reason": "no Qere tier"},
    {"lineage": RL(417, JL(371, PD(310))) + " §6 lines 452-460", "what": "raw-byte Qere (D3 Qere half)", "reason": "no Qere tier; the NFD half is ported as n03"},
]

# ---------------------------------------------------------------- T3 normalizer vectors created in John, ported here (sliced by code)
BR = heb_lib.DOUBLE_BRACKETS
DIFF = {tuple(int(x) for x in k_.split(".")[1:]) for k_ in pm["rp_sbl_differences"]}
k_sbn, sbn_run = pick(((k, w) for k, w in windows(SBLV, 2) if nfd(w) != w and not bounded_in(w, rp_j)), "sbl_only_nfd")
k_rpd, rpd_run = pick(((k, w) for k, w in windows(RPV, 3) if k in DIFF and not bounded_in(w, sbl_j)), "rp_differing")


def _signed():
    pat = re.compile(r"[^\s" + SIGLA + r",.;·:·]+ [" + SIGLA + r"][^\s" + SIGLA + r",.;·:·]+")
    for k in sorted(SBLV):
        for m in pat.finditer(SBLV[k]):
            sides = [x.strip() for x in re.split("[" + SIGLA + "]", m.group(0))]
            if all(len(x) >= 2 and pure(x) and one_run(x) and bounded_in(x, sbl_j) for x in sides):
                yield k, m.group(0)


k_sg, sg_run = pick(_signed(), "sbl_signed")


# Romans T3 (created there; ported): the predecessor's double-bracket fixtures (John test lines 394-414) had no Romans
# instance and have no Hebrews one; the fixtures below are sliced by code, each from a verse other than its ported
# counterpart's. Heb T3: the Romans fixtures k_dox and k_dox2 (a verse RP prints and SBLGNT does not) have no Hebrews
# instance (SBL_GAP is empty) and are disabled with their vectors n12, n19, n20 and w05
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
    ("n10", "tiers", RL(458, JL(417, C)), "Heb_sbl.txt %d:%d, NFD (SBLGNT only)" % k_sbn, nfd(sbn_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n11", "differing verse", RL(460, JL(419, C)), "Heb_rp.txt %d:%d (an rp_sbl_differences verse)" % k_rpd, rpd_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("n13", "tiers", RL(464, JL(423, C)), "Heb_sbl.txt %d:%d, with its critical sign" % k_sg, sg_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n21", "differing verse", RL(470, C), "Heb_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RL(472, C), "Heb_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RL(474, C), "Heb_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RL(476, C), "Heb_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RL(477, C), "Heb_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RL(479, C), "Heb_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RL(481, C), "Heb_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RL(482, C), "Heb_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),
]
for l_, n_, w_ in ((484, 425, "n14: an SBLGNT run with the opening double bracket"), (484, 427, "n15: that run, bracket left out"),
                   (485, 429, "n16: an SBLGNT run with the closing double bracket"), (485, 431, "n17: that run, bracket left out"),
                   (486, 436, "n18: a run across a double bracket, bracket dropped")):
    DISABLED.append({"lineage": RL(l_, JL(n_, C)), "what": "normalizer " + w_, "reason": PA_WHY})
GAP_WHY = ("no Hebrews instance: SBL_ABSENT is empty and SBLGNT prints all 303 verses (MEASURED), so no verse is printed "
           "by RP alone")
for l_, w_ in ((425, "fixture k_dox: an RP run from a verse SBLGNT does not print"), (462, "n12: that run is ok from RP"),
               (442, "fixture k_dox2: an RP-only NFD-bearing run from such a verse"), (466, "n19: that run is ok from RP"),
               (468, "n20: its NFD copy is fixed from RP"), (566, "w05: --write supplies RP's bytes for its NFD copy")):
    DISABLED.append({"lineage": "ported: %s line %d (created in the Romans test)" % (SRCR, l_), "what": "normalizer " + w_,
                     "reason": GAP_WHY})

# ---------------------------------------------------------------- Heb T3 normalizer vectors (created; sliced by code)
k_rp3, rp3_run = pick(((k, w) for k, w in windows(RPV, 3) if k not in (k_rp, k_rp2) and k not in DIFF
                       and nfd(w) != w and tone(w)), "rp_run_heb")


def _uns_pair():
    pat = re.compile(r"([^\s" + SIGLA + r",.;·:·]+)(\s*[" + SIGLA + r"]+\s*)([^\s" + SIGLA + r",.;·:·]+)")
    for k in sorted(SBLV):
        for m in pat.finditer(SBLV[k]):
            plain = m.group(1) + " " + m.group(3)
            if k not in (k_uns, k_uns2) and all(len(x) >= 2 and pure(x) for x in (m.group(1), m.group(3))) \
                    and one_run(plain) and nfc(plain) == plain and not bounded_in(plain, rp_j) \
                    and not bounded_in(plain, sbl_j) and bounded_in(plain, sbl_u):
                yield k, (m.group(0), plain)


k_up, (up_signed, up_plain) = pick(_uns_pair(), "sbl_sign_pair_heb")
k_rpd3, rpd3_run = pick(((k, w) for k, w in windows(RPV, 3) if k in DIFF and k not in (k_rpd, k_rpd2)
                         and not bounded_in(w, sbl_j)), "rp_differing_heb")
k_sbd3, sbd3_run = pick(((k, w) for k, w in windows(SBLV, 2) if k in DIFF and k != k_sbd and nfd(w) != w
                         and not bounded_in(w, rp_j) and bounded_in(w, sbl_j)), "sbl_differing_heb")
S11, S12 = SEAMS[0]
seam_n = len(heb_lib.skeleton(RPV[S11]).split()) - len(heb_lib.skeleton(SBLV[S11]).split())
rp_moved = " ".join(RPV[S11].split()[-seam_n:]).rstrip(",.;·")
sbl_moved = " ".join(SBLV[S12].split()[:seam_n]).rstrip(",.;·")
free_moved = " ".join(rp_moved.split()[1:])


def _elided(same):
    for k in sorted(RPV):
        ws = RPV[k].split()
        for i in range(len(ws) - 1):
            cand = (ws[i] + " " + ws[i + 1]).rstrip(",.;·")
            if "\u2019" not in cand or not pure(cand.replace("\u2019", "")) or not one_run(cand) \
                    or not bounded_in(cand, rp_j):
                continue
            alt = cand.replace("\u2019", "\u02bc")
            if same and k not in DIFF and nfd(cand) != cand and bounded_in(alt, sbl_j):
                yield k, cand
            if not same and not bounded_in(alt, sbl_j) and not bounded_in(cand, sbl_j):
                yield k, cand


k_el1, el1 = pick(_elided(True), "elided_same_wording")
k_el2, el2 = pick(_elided(False), "elided_rp_only")
el1s, el2s = el1.replace("\u2019", "\u02bc"), el2.replace("\u2019", "\u02bc")
k_men3, men3_run = pick(((k, strip_accents(w)) for k, w in windows(RPV, 2)
                         if k not in (k_men, k_men2) and not tone(strip_accents(w)) and strip_accents(w) != w
                         and nowhere(strip_accents(w)) and bounded_in(strip_accents(w), rp_s)
                         and one_run(strip_accents(w))), "mention_heb")
SM = "allocation seam %d:%d|%d:%d" % (S11 + S12)
NV3 = [
    ("h01", "tiers (Heb)", C, "Heb_rp.txt %d:%d" % k_rp3, rp3_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("h02", "tiers (Heb)", C, "Heb_rp.txt %d:%d, NFD" % k_rp3, nfd(rp3_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("h03", "tiers (Heb)", C, "Heb_sbl.txt %d:%d, with its critical sign" % k_up, up_signed,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("h04", "tiers (Heb)", C, "Heb_sbl.txt %d:%d, the same words, sign removed" % k_up, up_plain,
     {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("h05", "differing verse (Heb)", C, "Heb_rp.txt %d:%d (rp_sbl_differences, RP wording)" % k_rpd3, rpd3_run,
     {"ok": 1, "defect_count": 0, "src.rp": 1}),
    ("h06", "differing verse (Heb)", C, "Heb_sbl.txt %d:%d (rp_sbl_differences, SBLGNT wording)" % k_sbd3, sbd3_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("h07", "differing verse (Heb)", C, "Heb_sbl.txt %d:%d, NFD" % k_sbd3, nfd(sbd3_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("h08", SM, C, "Heb_rp.txt %d:%d, its last %d words (RP apostrophe)" % (S11 + (seam_n,)), rp_moved,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("h09", SM, C, "Heb_sbl.txt %d:%d, its first %d words (SBLGNT apostrophe)" % (S12 + (seam_n,)), sbl_moved,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.sbl": 1}),
    ("h10", SM, C, "Heb_rp.txt %d:%d tail = Heb_sbl.txt %d:%d head, after the elided word" % (S11 + S12), free_moved,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("h11", "elision", C, "Heb_rp.txt %d:%d (RP apostrophe U+2019)" % k_el1, el1,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("h12", "elision", C, "Heb_rp.txt %d:%d written with SBLGNT's U+02BC (SBLGNT carries the wording)" % k_el1, el1s,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.sbl": 1}),
    ("h13", "elision", C, "Heb_rp.txt %d:%d (RP-only wording, RP apostrophe)" % k_el2, el2,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("h14", "elision", C, "Heb_rp.txt %d:%d, RP-only wording written with SBLGNT's U+02BC" % k_el2, el2s,
     {"ok": 0, "fixed": 0, "defect_count": 1, "kind": "in_neither_witness"}),
    ("h15", "elision", C, "Heb_rp.txt %d:%d with U+02BC, NFD" % k_el1, nfd(el1s),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("h16", "tiers (Heb)", C, "Heb_rp.txt %d:%d, accent-stripped" % k_men3, men3_run, {"mention": 1, "defect_count": 0}),
]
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
            if rule.startswith("note~"):   # Rom T3: a flag note must carry this text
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
    # Romans T3 (created there; ported): in a verse where RP and SBLGNT differ, --write supplies the bytes of the
    # witness that carries the run: RP's for an RP-only run, SBLGNT's for an SBLGNT-only one (w05, its RP-only verse
    # case, is disabled: no Hebrews instance). Heb T3 (created): w07 a third differing verse, w08 the seam's SBLGNT
    # words (NFD), and w06 the elided RP-only run in SBLGNT's apostrophe, a defect, which --write leaves as written
    for wid_, val_, want_ in (("w03", nfd(rpd2_run), rpd2_run), ("w04", nfd(sbd_run), sbd_run), ("w06", el2s, el2s),
                              ("w07", nfd(sbd3_run), sbd3_run), ("w08", nfd(sbl_moved), sbl_moved)):
        wf_ = td / ("write_case_%s.json" % wid_)
        wf_.write_text(json.dumps([{"decision_id": wid_, "quote": val_}], ensure_ascii=False), encoding="utf-8")
        run(NORM, "--write", wf_)
        b_ = json.loads(wf_.read_text(encoding="utf-8"))
        check("normalizer --write %s: the quote becomes %s" % (wid_, "the carrying witness's bytes" if val_ != want_
              else "nothing new (a defect is never rewritten)"), b_[0]["quote"] == want_, b_[0]["quote"][:40])
    # witness refusal, by resolved path and by case-folded name
    for arg in [BOOKDIR / w_ for w_ in ("Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt")] + \
               [td / w_ for w_ in ("HEB_RP.TXT", "HEB_SBL.TXT", "heb_web_clean.TXT")]:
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
    for w_ in ("Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt"):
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
VEC.append({"id": "w01", "section": "write path", "ref": "Heb_rp.txt %d:%d" % k_rp, "lineage": RL(598, JL(522, PC(383))),
            "text_source": "Heb_rp.txt %d:%d, NFD" % k_rp, "tool": NORM})
VEC.append({"id": "r01", "section": "witness refusal", "ref": "the three witnesses, by path and by case-folded name",
            "lineage": RL(601, JL(525, PC(385))) + " (extended to all three witnesses)",
            "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "w02", "section": "write path", "ref": "Heb_sbl.txt %d:%d" % k_sbn, "lineage": RL(603, JL(527, C)),
            "text_source": "Heb_sbl.txt %d:%d, NFD" % k_sbn, "tool": NORM})
for wid_, l_, k_w, src_w in (("w03", 566, k_rpd2, "Heb_rp.txt"), ("w04", 566, k_sbd, "Heb_sbl.txt")):
    VEC.append({"id": wid_, "section": "write path (Heb)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": RL(l_, C),
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
for wid_, k_w, src_w, how_ in (("w06", k_el2, "Heb_rp.txt", "RP-only elided run written with U+02BC (a defect)"),
                               ("w07", k_sbd3, "Heb_sbl.txt", "NFD"), ("w08", S12, "Heb_sbl.txt", "the seam's first words, NFD")):
    VEC.append({"id": wid_, "section": "write path (Heb, created)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": C,
                "text_source": "%s %d:%d, %s" % (src_w, *k_w, how_), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Heb)", "ref": "each witness beside a real file, with --write",
            "lineage": RL(584, C), "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Heb)", "ref": "each witness by bare relative name",
            "lineage": RL(595, C), "text_source": "name only (never read)", "tool": NORM})

# ---------------------------------------------------------------- data, readings and the three faces (T3, Heb)
# Heb T3: every Romans check of this section (Romans test lines 613-683) is kept and re-measured on Hebrews; a Romans
# zone check with no Hebrews instance is re-pointed to its Hebrews counterpart, as each label says.
WEBV = heb_lib.load_web_clean()
check("verse count 303 over 13 chapters", sum(LAST_VERSE.values()) == 303 and len(LAST_VERSE) == 13,
      (sum(LAST_VERSE.values()), len(LAST_VERSE)))
check("RP, SBLGNT and WEB each print 303 verses, the same refs", (len(RPV), len(SBLV), len(WEBV)) == (303, 303, 303)
      and set(RPV) == set(SBLV) == set(WEBV) == set(ALLV), (len(RPV), len(SBLV), len(WEBV)))
bad_id = [p_ for p_ in ALLV if not (heb_lib.web_to_greek(*p_) == p_ and heb_lib.greek_to_web(*p_) == p_
                                    and heb_lib.mt_to_web_all(*p_) == [p_] and heb_lib.web_to_mt(*p_) == p_
                                    and heb_lib.mt_to_web(*p_) == p_)]
check("same-numeral readings over every verse (web_to_greek, greek_to_web, mt_to_web_all, web_to_mt, mt_to_web)",
      not bad_id, bad_id[:5])
check("sbl_prints is True at every verse and matches Heb_sbl.txt (SBL_ABSENT is empty)",
      SBL_GAP == [] and sorted(heb_lib.SBL_ABSENT) == [] and all(heb_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in ALLV),
      SBL_GAP)
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
# Heb T3 (created): the exhaustive readings property, over the 303 verses of each face and the numbers no face prints
for face_, verses_ in (("web", WEBV), ("rp", RPV), ("sbl", SBLV)):
    bad_f = [p_ for p_ in sorted(verses_) if _cmm.readings(*p_) != [p_] or p_ not in RPV or p_ not in SBLV
             or p_ not in WEBV]
    check("readings over the %d verses of the %s face: the one direct pair, printed on all three faces"
          % (len(verses_), face_), len(verses_) == 303 and not bad_f, bad_f[:5])
for p_ in PAST:
    check("past a chapter's end, %d:%d: readings is empty, no map names it, no face prints it" % p_,
          _cmm.readings(*p_) == [] and heb_lib.web_to_greek(*p_) is None and heb_lib.greek_to_web(*p_) is None
          and heb_lib.web_to_mt(*p_) is None and heb_lib.mt_to_web_all(*p_) == [] and not heb_lib.sbl_prints(*p_)
          and p_ not in RPV and p_ not in SBLV and p_ not in WEBV, p_)
check("WEB_EMPTY is empty (re-pointed from the Romans web_empty_marker check)", sorted(heb_lib.WEB_EMPTY) == [])
check("no ref grammar reads a word as a ref: check_marks.VERSE_NEAR and heb_lib.REF find nothing in 'Hebrews.1.1', "
      "'Hebrew 1.1', 'HEBREWS 1.1' or 'xHeb.1.1', check_marks.RANGE nothing in 'Hebrews.1.1'; 'Heb.1.1' is a ref",
      not any(r_.search(s_) for r_ in (_cmm.VERSE_NEAR, heb_lib.REF) for s_ in ("Hebrews.1.1", "Hebrew 1.1", "HEBREWS 1.1"))
      and _cmm.RANGE.search("Hebrews.1.1") is None and heb_lib.REF.search("xHeb.1.1") is None
      and heb_lib.REF.search("Heb.1.1") is not None)
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
check("the offset map: identity_throughout and ref_offset_zero_throughout true, 0 zones (re-pointed from the Romans "
      "check: offset zero with 4 zones)", OM.get("identity_throughout") is True
      and OM.get("ref_offset_zero_throughout") is True and OM.get("zones") == [], OM.get("zones"))
check("language_of is Greek at every verse (no language zone)", {heb_lib.language_of(*p_) for p_ in ALLV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if "\u037e" in t_)
check("witness letters and marks are NFC (RP, SBL) and no verse carries U+037E (letters_nfc's tolerance is inert; "
      "re-pointed from the Romans three U+037E verses)", P_SINGLE == [] and U37E == [], (P_SINGLE, U37E))
web_text = (BOOKDIR / "Heb_web_clean.txt").read_text(encoding="utf-8")
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search("[\u0590-\u05ff]", t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in heb_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Hebrews witness (the predecessor's double-bracket arms stay disabled)", not dbl, dbl)
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Hebrews witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
check("WEB footnotes: one bare [fn] marker per web_footnote_verses entry (11), with no device word in the clean text, so "
      "the note route stays closed",
      web_text.count("[fn]") == len(pm["web_footnote_verses"]) == sum(pm["web_footnote_verses"].values()) == 11,
      web_text.count("[fn]"))
check("pmarks counts (RP 23 + 0 mid-verse, WEB 83 + 3 mid-verse entries on 3 verses, SBL 115, RP-SBL differences 119, "
      "WEB footnotes 11)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["rp_sbl_differences"]), len(pm["web_footnote_verses"])) == (23, 0, 83, 3, 3, 115, 119, 11),
      (len(RPS), len(RPM), len(WEBS), len(SBL)))
check("no RP mid-verse pilcrow is also an RP start", not (RPM & RPS), sorted(RPM & RPS))
check("re-pointed from the Romans mid-verse pairing (one verse, RP and WEB alike): RP has no mid-verse pilcrow, and the "
      "WEB's three mid-verse entries stand as pmarks_Heb.json holds them (an open question for Fable, gap G1)",
      pm["rp_paragraph_midverse"] == {} and pm["web_paragraph_midverse"] == ["Heb.1.5", "Heb.2.8", "Heb.10.16"],
      pm["web_paragraph_midverse"])
check("the elision apostrophes: RP U+2019 64 and U+02BC 0, SBLGNT U+02BC 66 and U+2019 0",
      (rp_j.count("\u2019"), rp_j.count("\u02bc"), sbl_j.count("\u02bc"), sbl_j.count("\u2019")) == (64, 0, 66, 0),
      (rp_j.count("\u2019"), sbl_j.count("\u02bc")))
check("the %d:%d|%d:%d seam: RP's %d:%d ends with %d words that SBLGNT prints at the start of its %d:%d, the same bytes "
      "apart from the apostrophe" % (S11 + S12 + S11 + (seam_n,) + S12),
      seam_n == 9 and rp_moved.replace("\u2019", "\u02bc") == sbl_moved and bounded_in(free_moved, RPV[S11])
      and bounded_in(free_moved, SBLV[S12]) and not bounded_in(free_moved, RPV[S12])
      and not bounded_in(free_moved, SBLV[S11]), (seam_n, rp_moved[:30], sbl_moved[:30]))

# ---------------------------------------------------------------- static scans of the tools
LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling", re.I)
# Heb T3: the measured Hebrews figures the tools may state (303 verses in 13 chapters; pmarks counts 23, 83, 115, 119
# and 11; the apostrophe counts 64 and 66; the seam verses and their 9 moved words; the WEB mid-verse entries 1:5, 2:8
# and 10:16; 13:25 the last verse, 13:26 and 14:1 past a chapter's end; 4:12-4:14 examples)
MEASURED = {303, 13, 23, 83, 115, 119, 11, 64, 66, 10, 12, 16, 22, 25, 26, 14}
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
            if node.module == "heb_lib":
                used |= {a.name for a in node.names}
        elif isinstance(node, ast.Import):
            imports |= {a.name for a in node.names}
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "heb_lib":
            used.add(node.attr)
    missing = sorted(n for n in used if not hasattr(heb_lib, n))
    parity[tool] = {"heb_lib_names_used": sorted(used), "missing": missing}
    check("%s: every heb_lib name it uses exists" % tool, not missing, missing)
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
            cls = "lineage" if LINEAGE_LINE.search(line) else ("heb_measured" if n in MEASURED else "neither")
            action = {"lineage": "keep: ruling id or history", "heb_measured": "keep: measured Heb figure"}.get(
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
# K2-D6: a Python child started without -B caches heb_lib's bytecode inside SP
check("suite starts every member with -B (K2-D6)", "-B" in suite_consts)
INSTALLED = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
             "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "_test_marks_tools_heb.py")
# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Hebrews port) is not installed yet.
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
read_by["heb_lib.py (shared)"] = sorted({n.value for n in ast.walk(ast.parse((HERE / "heb_lib.py").read_text(encoding="utf-8")))
                                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                                        and re.fullmatch(r"[\w%.-]+\.(?:json|jsonl|txt|tsv)", n.value)})

passed = sum(r["ok"] for r in RESULTS)
failed = [r for r in RESULTS if not r["ok"]]
if A.manifest:
    Path(A.manifest).write_text(json.dumps({
        "tools_dir": str(TOOLS), "tool_sha256": sha, "fixtures": FIXTURES,
        "vectors": [{k: v[k] for k in ("id", "section", "ref", "lineage", "text_source", "tool")} for v in VEC],
        "disabled": DISABLED, "heb_lib_parity": parity, "files_read_by_tool": read_by,
        "predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps({"tools_dir": str(TOOLS), "checks": len(RESULTS), "passed": passed, "failed": len(failed),
                  "vectors": len(VEC), "ported": sum(v["lineage"].startswith("ported") for v in VEC),
                  "failures": failed[:40]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
