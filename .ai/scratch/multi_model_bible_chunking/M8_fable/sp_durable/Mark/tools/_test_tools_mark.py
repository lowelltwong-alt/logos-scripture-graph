#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Mark arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from Romans' _test_tools_rom.py (Rom/tools, sha256 ce6533ba260d) by _adapt_tools_mark.py with the extra spec of
lane T1 (mark_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)); Romans' test came from John's. Every
section keeps the source's number; every vector carries an 'L:' comment naming its source vector id ('ported',
re-pointed to Mark text where it quoted Greek or cited a predecessor ref) or saying 'created' (written for this port).
The check_marks and normalizer parts are deferred to the marks lane (DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (678 web:, 678 rp:, 673 sbl:), the zone predicates are
   true exactly at the offset map's zones that space prints (7:16, 9:44, 9:46, 11:26 and 15:28 on web: and rp:; none
   on sbl:, which prints none of them) and at no double-bracketed verse, the crosswalk moves no verse inside the book
   and is None outside it, and 16:21 is in no space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Mark has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible
   book is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Mark_rp.txt or Mark_sbl.txt and every WEB form from Mark_web_clean.txt at run time, never typed.
Writes only to a temporary directory (set TMP/TEMP/TMPDIR to keep it in a chosen place). Exit 1 on any failure.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
sys.path.insert(0, str(HERE))
from mark_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SIGLA, WEB_EMPTY, collate, greek_to_web,  # noqa: E402
                     load_pmarks, load_web_clean, sbl_prints, web_to_greek, DOUBLE_BRACKETS, SBL_BRACKET_VERSES)
import citation_sweep as cs  # noqa: E402

results = []
DEFERRED_TO_MARKS_LANE = ["CM_VECTORS (section 2)", "PUNCTA2_CM (4)", "T1_CM (5)", "T2_CM (6)", "R4II_CM (8)",
                          "T4_CM (9)", "E4_CM (9b)", "S10B_CM (10b)", "S10C_CM (10c)",
                          "normalize_greek_in_json.py vectors (3, 5, 6, 10b)"]


def check(name, ok, detail=None):
    entry = {"check": name, "ok": bool(ok)}
    if not ok and detail:
        entry["detail"] = detail
    results.append(entry)


def tsv(name):
    """verse key -> text, sliced byte-exact from a pinned witness file."""
    out = {}
    for line in (BOOK / name).read_text(encoding="utf-8").splitlines():
        k, t = line.split("\t", 1)
        c, v = k.split(".")[1:]
        out[(int(c), int(v))] = t
    return out


RP, SBL = tsv("Mark_rp.txt"), tsv("Mark_sbl.txt")
WEB = load_web_clean()   # Mark_web_clean.txt, '[fn]' markers kept; Mark has no empty WEB marker

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: the zone predicates are true exactly at the Mark zones
#    each space prints (mark_lib SBL_ABSENT | WEB_EMPTY, equal to the offset map's zones; WEB_EMPTY is empty in Mark)


def _kk(k):
    return tuple(int(x) for x in k.split(".")[1:])


ZONE = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": GREEK_LAST_VERSE}
WANT = {"web": 678, "rp": 678, "sbl": 673}
PAST = (16, LAST_VERSE[16] + 1)   # the verse after the book's last, built by code
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, %d:%d not a verse, the zone predicate true exactly at its %d zone verses"
          % ((kind, len(verses), len(space)) + PAST + (len(zoned),)),
          len(verses) == WANT[kind] and len(space) == 16 and not moved and zoned == ZONE & set(verses)
          and PAST not in verses and PAST == (16, 21), [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
_OUTSIDE = sorted({(c, v + d) for c, v in ZONE for d in (-1, 1)} - ZONE) + sorted(SBL_BRACKET_VERSES)
check("zone predicates: true on every pair of the one zone kind (absent_in_sbl: %s), false on pairs outside (each zone "
      "verse's neighbours and the double-bracketed verses %s), for each predicate" % (sorted(ZONE), sorted(SBL_BRACKET_VERSES)),
      bool(ZONE) and all(f([p]) for f in _PREDS for p in ZONE) and not any(f([p]) for f in _PREDS for p in _OUTSIDE)
      and not ZONE & set(SBL_BRACKET_VERSES), _OUTSIDE)
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {_kk(z["ref"]) for z in OMAP["zones"]}
check("offset map: %d zones, every one absent_in_sbl, offset 0 in each, equal to SBL_ABSENT | WEB_EMPTY; "
      "zero offset throughout and identity_throughout false" % len(OMAP["zones"]),
      len(OMAP["zones"]) == len(SBL_ABSENT) and {z["kind"] for z in OMAP["zones"]} == {"absent_in_sbl"}
      and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ABSENT is 7:16, 9:44, 9:46, 11:26 and 15:28; WEB_EMPTY is empty",
      set(SBL_ABSENT) == {(7, 16), (9, 44), (9, 46), (11, 26), (15, 28)} and not WEB_EMPTY)
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), PAST, (16, PAST[1] + 1)]
check("crosswalk is range-guarded: None outside the book and past the last verse; sbl_prints false there and at the "
      "five SBL_ABSENT verses, which WEB and RP map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and not any(sbl_prints(*p) for p in SBL_ABSENT) and all(web_to_greek(*p) == p for p in SBL_ABSENT))
check("witness facts: RP 678 and SBLGNT 673 verses, SBLGNT = RP less SBL_ABSENT, RP keys = WEB keys, 0 Hebrew letters",
      len(RP) == 678 and len(SBL) == 673 and set(SBL) == set(RP) - set(SBL_ABSENT) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
_PM = load_pmarks()
_PMD = _PM["sbl_double_brackets"]
check("double brackets (live in Mark): SBLGNT opens one in 16:8 and at 16:9 and closes one in 16:8 and at 16:20, at "
      "the pmarks offsets, equal to mark_lib SBL_BRACKET_VERSES; RP and WEB print none",
      [p for p, t in sorted(SBL.items()) if DOUBLE_BRACKETS[0] in t] == [(16, 8), (16, 9)]
      and [p for p, t in sorted(SBL.items()) if DOUBLE_BRACKETS[1] in t] == [(16, 8), (16, 20)]
      and {k: {"open": [i for i, ch in enumerate(SBL[_kk(k)]) if ch == DOUBLE_BRACKETS[0]],
               "close": [i for i, ch in enumerate(SBL[_kk(k)]) if ch == DOUBLE_BRACKETS[1]]} for k in _PMD} == _PMD
      and {_kk(k) for k in _PMD} == set(SBL_BRACKET_VERSES)
      and not any(ch in t for ch in DOUBLE_BRACKETS for t in list(RP.values()) + list(WEB.values())), _PMD)
check("pmarks: 38 WEB footnote verse keys, each a WEB verse, 16:8 and 16:9 among them",
      len(_PM["web_footnote_verses"]) == 38 and all(_kk(k) in WEB for k in _PM["web_footnote_verses"])
      and {"Mark.16.8", "Mark.16.9"} <= set(_PM["web_footnote_verses"]))


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse Mark lacks."""
    return "%s:Mark.%d.%d-Mark.%d.%d%s" % (kind, c, v, c, v, tail)


def _past(kind, d=1):
    """A ref d verses after the book's last verse (16:21 for d=1), built by code: no face prints it."""
    return ("%s:" % kind if kind else "") + "Mark.16.%d" % (LAST_VERSE[16] + d)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessor's created 1:19 fixtures, re-pointed | QV is 1:18, a verse in
#    rp_sbl_differences where RP and SBLGNT word the text differently and SBLGNT marks the difference with critical
#    signs inside the four-word span (measured: at Mark 1:19 the first sign stands at the span's edge, so its sign-free
#    copy is byte-true and would not exercise the sign-stripped path)
QV = (1, 18)
NV = (QV[0], QV[1] + 1)
RP118, SBL118 = RP[QV], SBL[QV]   # the predecessor's names kept for the ported vectors
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of the quote verse
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[NV])   # the predecessor's name for 'the next verse's opening words'
RP24 = RP19
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "\u0300\u0301\u0342"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # the longest word's root: a short word would leave fewer than three letters, below
#    a Greek run's three, and no run would be judged
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the predecessor's created zone fixtures, re-pointed | RP 7:16 (SBLGNT prints none of it), and two verses
#    where RP and SBLGNT differ (1:26, 2:4: rp_sbl_differences), each witness's opening words
RP716 = first3(RP[(7, 16)])
DIFF_A, DIFF_B = (1, 26), (2, 4)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {_kk(k) for k in load_pmarks()["rp_sbl_differences"]}
check("7:16 and differing-verse fixtures: tiers as the vectors need; the quote verse, 1:26 and 2:4 are rp_sbl_differences verses",
      [collate(RP716, RP[(7, 16)]), collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]), collate(SBLD, SBL[DIFF_A]),
       collate(SBLD, RP[DIFF_A]), collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and {DIFF_A, DIFF_B, QV} <= _DIFFS and (7, 16) not in SBL, [RP716, RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[QV].split()[:4]).rstrip(",.;:")   # the quote verse's WEB opening (the predecessor's name kept)
# L: ported=the predecessor's created transliteration fixtures, re-pointed | Aramaic words Mark prints in Greek
#    letters, sliced from RP: Talitha (5:41), Ephphatha (7:34), sabachthani (15:34) and Abba (14:36)


def _word(p, stem):
    return next(w for w in RP[p].split() if cs.fold_greek(w).startswith(stem)).rstrip(",.;·!\u037e")


TALITHA, EPHPHATHA = _word((5, 41), "ταλιθα"), _word((7, 34), "εφφαθα")
SABACH, ABBA = _word((15, 34), "σαβαχθανι"), _word((14, 36), "αββα")
TRANSLIT = ["Talitha", "Ephphatha", "Eloi", "Abba", TALITHA, EPHPHATHA, SABACH, ABBA]
check("Aramaic-word fixtures: WEB 5:41 and 7:34 carry Talitha and Ephphatha; RP carries the four words in Greek letters, "
      "byte-true; the quote verse's WEB opening carries no footnote marker",
      "Talitha" in WEB[(5, 41)] and "Ephphatha" in WEB[(7, 34)] and "[fn]" not in WEB118
      and all(collate(w, RP[p]) == "byte" for w, p in ((TALITHA, (5, 41)), (EPHPHATHA, (7, 34)), (SABACH, (15, 34)), (ABBA, (14, 36)))),
      [TALITHA, EPHPHATHA, SABACH, ABBA, WEB118])
# L: created | the ending, sliced from SBLGNT with mark_lib's DOUBLE_BRACKETS: 16:9 opens with the longer ending's double
#    bracket, the book's last verse closes with it, and the shorter ending stands between a pair of brackets inside
#    SBLGNT's 16:8 line; and the dotted signs U+2E04/U+2E05 at 8:35, their one SBLGNT site
_OB, _CB = DOUBLE_BRACKETS[0], DOUBLE_BRACKETS[1]
_s8 = SBL[(16, 8)]
SHORT_END = " ".join(_s8[_s8.index(_OB) + 1:_s8.index(_CB)].split()[:4]).rstrip(",.;·")
SBL169B = " ".join(SBL[(16, 9)].split()[:3]).rstrip(",.;·")     # with the opening bracket
SBL169 = SBL169B.replace(_OB, "")
SBL1620B = " ".join(SBL[(16, LAST_VERSE[16])].split()[-3:])    # with the closing bracket
_d = SBL[(8, 35)]
_i4, _i5 = _d.index("\u2e04"), _d.index("\u2e05")
DOT_Q = _d[_d.rindex(" ", 0, _i4 - 1) + 1:_d.index(" ", _i5 + 2)]
DOT_NOSIG = cs.SIGLA_RE.sub("", DOT_Q)
check("ending and dotted-sign fixtures: tiers as the vectors need; the shorter ending's words stand in no RP verse",
      [collate(SHORT_END, _s8), collate(SHORT_END, RP[(16, 8)]), collate(SBL169B, SBL[(16, 9)]), collate(SBL169, SBL[(16, 9)]),
       collate(SBL169, RP[(16, 9)]), collate(SBL169B, RP[(16, 9)]), collate(DOT_Q, _d), collate(DOT_NOSIG, _d)]
      == ["byte", "none", "byte", "byte", "byte", "skeleton", "byte", "skeleton"]
      and not [p for p, t in RP.items() if collate(SHORT_END, t) != "none"]
      and SBL169B.startswith(_OB) and SBL1620B.endswith(_CB) and "\u2e04" in DOT_Q and "\u2e05" in DOT_Q,
      [SHORT_END, SBL169B, SBL1620B, DOT_Q])
# L: ported=the predecessor's created device fixtures (the double amen, which Romans re-pointed to an armed family),
#    re-pointed to SON_OF_MAN, an armed Mark family: members and non-members, and its Greek formula sliced from RP. The
#    two members are picked by code: the first whose two preceding verses lie outside the pairs, and the next whose
#    following verse lies outside them
MG_RX = cs.DEVICE_CLAIM_RX["SON_OF_MAN"][0]   # the predecessor's names kept for the ported vectors
DA = sorted(cs.DEVICE_PAIRS["SON_OF_MAN"])


def _outside(p):
    return 1 <= p[1] <= LAST_VERSE.get(p[0], 0) and p not in DA


DA_IN = next(p for p in DA if _outside((p[0], p[1] - 1)) and _outside((p[0], p[1] - 2)))
DA2_IN = next(p for p in DA if p > DA_IN and _outside((p[0], p[1] + 1)))
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessor's name, kept for the ported vectors: here the formula
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside SON_OF_MAN_PAIRS; the formula slice is byte-true to RP",
      all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not MG_RX.search(MG_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "45"   # P45, a papyrus that carries Mark (re-pointed from the predecessor's P46)

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Mark: the claim stays RED
    ("cs_puncta_web_4_20_red", ["web:Mark.4.20-Mark.4.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Mark.8.12-Mark.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad
    ("cs_puncta_web_1_20_bad", ["web:Mark.1.21-Mark.1.21 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Mark.4.5-Mark.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Mark.4.1-Mark.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Mark.4.2-Mark.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Mark.6.1-Mark.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Mark.7.1-Mark.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Mark.7.1-Mark.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Mark.4.10-Mark.4.10 = rp:Mark.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Mark.4.10-Mark.4.10 = rp:Mark.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:Mark.15.3-Mark.15.3 = sbl:Mark.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Mark.15.3-Mark.15.3 = sbl:Mark.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Mark.11.2-Mark.11.2 = web:Mark.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Mark.11.2-Mark.11.2 = web:Mark.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the MT qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Mark.4.5-Mark.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:Mark.4.5-Mark.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Mark.4.5-Mark.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Mark.4.5-Mark.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Mark.4.5-Mark.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 16, GREEK_LAST_VERSE[16] + 1)], "out of range for SBL"),   # the last Mark chapter is 16
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Mark.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Mark.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Mark.10.1-%d" % (GREEK_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Mark.10.5-Mark.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Mark.1.1-Mark.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Mark.1.1-Mark.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:Mark.1.1-Mark.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Mark.1.1-Mark.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Mark.1.1-Mark.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Mark.1.1-Mark.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Mark.1.1-Mark.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:Mark.3.23-Mark.3.23 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:Mark.3.23-Mark.3.23 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:Mark.10.16-Mark.10.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Mark.15.12-Mark.15.12 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Mark.13.3-Mark.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Mark.13.3-Mark.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Mark.13.3-Mark.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Mark.13.3-Mark.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessor's created other-witness vectors (cs_p75, cs_p46, cs_p61, cs_bezae, cs_boernerianus,
    #    cs_marcion, cs_peshitta, cs_westcott), re-pointed to Mark: papyri that carry Mark, an uncial that ends the
    #    book at 16:8 (in place of a Pauline uncial), Marcion, a version and an edition
    ("cs_p75", ["web:Mark.1.1-Mark.1.1 per P75"], "cross-tradition material"),
    ("cs_p45", ["web:Mark.16.1-Mark.16.1 per P45"], "cross-tradition material"),
    ("cs_p84", ["rp:Mark.2.3-Mark.2.3 per P84"], "cross-tradition material"),
    ("cs_bezae", ["rp:Mark.4.9-Mark.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_vaticanus", ["rp:Mark.16.8-Mark.16.8 Vaticanus ends the book here"], "cross-tradition material"),
    ("cs_marcion", ["web:Mark.14.23-Mark.14.23 Marcion's text ends here"], "cross-tradition material"),
    ("cs_peshitta", ["web:Mark.1.1-Mark.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Mark.1.19-Mark.1.19 as Westcott and Hort print it"], "cross-tradition material"),
    # L: created (in place of the predecessor's doxology-placement vectors, which have no Mark instance) | claims about
    #    which witnesses end at 16:8 or carry the shorter ending or the Freer Logion name other witnesses
    ("cs_freer_logion", ["rp:Mark.16.14-Mark.16.14 (the Freer Logion follows here in W)"], "cross-tradition material"),
    ("cs_mss_end_16_8", ["web:Mark.16.8-Mark.16.8 the oldest manuscripts end here"], "cross-tradition material"),
    ("cs_shorter_ending_099", ["sbl:Mark.16.8-Mark.16.8 the shorter ending as 099 and 0112 carry it"], "cross-tradition material"),
    ("cs_bobiensis", ["web:Mark.16.8-Mark.16.8 Bobiensis has the shorter ending alone"], "cross-tradition material"),
    ("cs_eusebius", ["web:Mark.16.9-Mark.16.9 Eusebius says the accurate copies end before it"], "cross-tradition material"),
    # L: created | the book's own witnesses on the ending pass: SBLGNT brackets 16:9-20, RP prints it without brackets
    ("cs_own_witnesses_on_ending_ok", ["sbl:Mark.16.9-Mark.16.%d (SBLGNT encloses it in double brackets; RP prints it "
                                       "without them)" % LAST_VERSE[16]], None),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Mark.1.1-Mark.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Mark note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Mark.4.9-Mark.4.9 = web:Mark.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Mark.4.9-Mark.4.9 = web:Mark.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Mark.7.1-Mark.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Mark.7.1-Mark.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Mark.14.21-Mark.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessor's created sbl-absent vectors, re-pointed to 7:16 and 9:44 | SBLGNT prints none of
    #    SBL_ABSENT, so an sbl: ref there is RED as a ref, a range end or start, a dual cite and a qualifier; web: and
    #    rp: 7:16 are good (listed as zone refs when undisclosed)
    ("cs_7_16_sbl_red", ["sbl:Mark.7.16"], "SBLGNT prints no 7:16"),  # sbl-face fixture
    ("cs_7_16_sbl_xx_red", [xx("sbl", 7, 16)], "SBLGNT prints no 7:16"),
    ("cs_7_16_sbl_range_end_red", ["sbl:Mark.7.14-Mark.7.16"], "SBLGNT prints no 7:16"),
    ("cs_9_44_sbl_range_start_red", ["sbl:Mark.9.44-Mark.9.45"], "SBLGNT prints no 9:44"),  # sbl-face fixture
    ("cs_7_16_sbl_range_across_ok", ["sbl:Mark.7.15-Mark.7.17"], None),
    ("cs_7_16_web_ok", ["web:Mark.7.16"], None),
    ("cs_7_16_rp_ok", ["rp:Mark.7.16"], None),
    ("cs_7_16_dual_sbl_red", ["web:Mark.7.16-Mark.7.16 = sbl:Mark.7.16"], "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_7_16_dual_rp_ok", ["web:Mark.7.16-Mark.7.16 = rp:Mark.7.16"], None),
    ("cs_7_16_reverse_sbl_red", ["sbl:Mark.7.16 = web:Mark.7.16"], "SBLGNT prints no 7:16"),  # sbl-face fixture
    ("cs_7_16_sbl_qualifier_red", ["web:Mark.7.16-Mark.7.16 (SBL 7:16)"], "which SBLGNT does not print"),
    ("cs_7_16_rp_qualifier_ok", ["web:Mark.7.16-Mark.7.16 (RP 7:16)"], None),
    # L: created (the predecessor's 16:25 vectors, re-pointed) | no face prints a verse after the book's last, so 16:21
    #    (and 16:22) is no verse on any face; each ref is built by code from LAST_VERSE
    ("cs_16_21_web_red", [_past("web")], "out of range for WEB"),
    ("cs_16_21_rp_red", [_past("rp")], "out of range for RP"),
    ("cs_16_21_sbl_red", [_past("sbl")], "out of range for SBL"),
    ("cs_16_22_web_red", [_past("web", 2)], "out of range for WEB"),
    ("cs_16_21_bare_red", [_past("")], "non-Mark or malformed ref"),
    ("cs_16_21_range_end_red", ["web:Mark.16.19-%d" % PAST[1]], "range END out of range"),
    ("cs_16_21_dual_red", ["web:Mark.16.%d-Mark.16.%d = %s" % (PAST[1] - 1, PAST[1] - 1, _past("rp"))], "dual-cite arithmetic wrong"),
    ("cs_16_21_dual_sbl_red", ["web:Mark.16.%d-Mark.16.%d = %s" % (PAST[1] - 1, PAST[1] - 1, _past("sbl"))], "dual-cite arithmetic wrong"),
    ("cs_16_21_web_qualifier_red", ["rp:Mark.16.%d-Mark.16.%d (WEB 16:%d)" % (PAST[1] - 1, PAST[1] - 1, PAST[1])], "WEB qualifier wrong"),
    # L: ported=the predecessor's created zone vectors, re-pointed to the five SBL_ABSENT verses | a bare zone ref is
    #    listed (WARN), never RED; 7:15 is not a zone; a range across 7:16 is judged by its endpoints
    ("cs_zone_bare_web_9_44_warn", ["web:Mark.9.44"], None),
    ("cs_bare_web_7_15_ok", ["web:Mark.7.15"], None),
    ("cs_zone_bare_rp_15_28_warn", ["rp:Mark.15.28"], None),
    ("cs_zone_range_endpoints_ok", ["web:Mark.7.14-Mark.7.18"], None),
    # L: created | a verse SBLGNT prints inside its double brackets is no zone, on any face
    ("cs_bracketed_sbl_16_9_ok", ["sbl:Mark.16.9"], None),
    ("cs_bracketed_web_16_last_ok", [xx("web", 16, LAST_VERSE[16])], None),
    ("cs_bracketed_sbl_16_8_ok", ["sbl:Mark.16.8"], None),
    # L: ported=the predecessor's created transliteration vectors, re-pointed | Aramaic words in Mark: Talitha (5:41) and
    #    Ephphatha (7:34), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_talitha_ok", ["web:Mark.5.41-Mark.5.41 Talitha (Aramaic, transliterated)"], None),
    ("cs_translit_ephphatha_ok", ["web:Mark.7.34-Mark.7.34 Ephphatha (Aramaic, transliterated; WEB glosses it Be opened)"], None),
    ("cs_translit_greek_talitha_ok", ["rp:Mark.5.41-Mark.5.41 " + TALITHA], None),
    ("cs_translit_greek_ephphatha_ok", ["rp:Mark.7.34-Mark.7.34 " + EPHPHATHA], None),
    # L: created | Mark's synoptic rule: a Matt. or Luke. ref in boundary_evidence_refs is RED (the prose twin is below)
    ("cs_other_gospel_matt_red", ["rp:Mark.1.11-Mark.1.11 cf. Matt.3.17"], "other-gospel ref"),
    ("cs_other_gospel_luke_red", ["web:Mark.1.11-Mark.1.11 = Luke.3.22"], "other-gospel ref"),
    ("cs_other_gospel_bare_red", ["Luke.3.22"], "other-gospel ref"),
    ("cs_other_gospel_mark_ok", ["rp:Mark.1.11-Mark.1.11 (the voice from heaven)"], None),
]
ZONE_WARN = [("cs_zone_bare_web_9_44_warn", True), ("cs_bare_web_7_15_ok", False), ("cs_zone_bare_rp_15_28_warn", True),
             ("cs_zone_range_endpoints_ok", False), ("cs_7_16_web_ok", True), ("cs_7_16_rp_ok", True),
             ("cs_7_16_dual_rp_ok", False), ("cs_7_16_rp_qualifier_ok", False), ("cs_no_zone_bare_web_4_5_ok", False),
             ("cs_bracketed_sbl_16_9_ok", False), ("cs_bracketed_web_16_last_ok", False), ("cs_bracketed_sbl_16_8_ok", False)]
# L: created | the dual loop over every chapter's last verse (the source looped over its zones)
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Mark.%d.%d = rp:Mark.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Mark.%d.%d = sbl:Mark.%d.%d" % (c, last, c, last - 1)],
                       "dual-cite arithmetic wrong"))

ENV = dict(os.environ, PYTHONIOENCODING="utf-8")   # tools print Greek; the Windows console codec cannot
TD = tempfile.TemporaryDirectory()


def run(tool, rows_path):
    out = subprocess.run([sys.executable, "-B", str(HERE / tool), str(rows_path)],   # K2-D6: no __pycache__
                         capture_output=True, text=True, encoding="utf-8", env=ENV)
    return json.loads(out.stdout)


def sweep(rows, tag):
    """Run citation_sweep on rows written to the temporary directory (never on the frozen rows)."""
    p = Path(TD.name) / ("%s.jsonl" % tag)
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows), encoding="utf-8")
    return run("citation_sweep.py", p)


def expect_rows(rep, vectors, key="problems"):
    for did, _, expect in vectors:
        mine = [p for p in rep[key] if p.startswith(did + ":")]
        check("citation_sweep %s: %s" % (did, "no problem" if expect is None else repr(expect)),
              (not mine) if expect is None else any(expect in p for p in mine), mine)


rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in CS_VECTORS], "cs_vectors")
expect_rows(rep, CS_VECTORS)
# L: created | the zone-disclosure arm is a WARN: an undisclosed zone ref is listed under zone_ref_warns, never RED
for d, fires in ZONE_WARN:
    mine = [w for w in rep["zone_ref_warns"] if w.startswith(d + ":")]
    check("zone_ref_warns %s: %s" % (d, "listed" if fires else "not listed"), bool(mine) == fires, mine)
# L: created | prose-only cross-tradition names, ending-witness claims and other-gospel refs are metadata and pass
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P45 and the Vulgate agree; Vaticanus and "
              "Sinaiticus end at 16:8 and the Freer Logion stands after 16:14 in W; the LXX of Isaiah lies behind the "
              "quotation at 1:2 (Swete, reference-only)", "boundary_evidence_refs": ["rp:Mark.10.16"]},
             {"decision_id": "cs_other_gospel_prose_only_ok", "boundary_rationale": "the voice at web:Mark.1.11 has its "
              "counterparts at Matt.3.17 and Luke.3.22", "boundary_evidence_refs": ["web:Mark.1.11"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None), ("cs_other_gospel_prose_only_ok", None, None)])
# L: created | CROSS: a positive and a negative for each class of Mark's other witnesses
CROSS_CASES = [("per P45", "(RP 4:6)"), ("per P84", "per RP 84"), ("Codex Vaticanus ends here", "the Vatican's edition"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 03", "at 1:03"),
               ("Marcion's text", "a marching text"), ("Origen's commentary", "the origin of the commentary"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("the Freer Logion", "a free logic"),
               ("the oldest manuscripts", "the oldest witnesses' order"), ("as 099 prints it", "at 9:9"),
               ("as 0112 prints it", "at 1:12"), ("per Bobiensis", "per Bob"), ("Eusebius says", "Eusebeia"),
               ("Jerome's letter", "Jeroboam"), ("Irenaeus cites it", "an irenic reading"), ("the TR reads", "the tree reads"),
               ("the Diatessaron", "Robinson-Pierpont"), ("the MSS", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Mark.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["Mark.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Mark verse text or a Mark.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Mark.1.10"),
        ("SON_OF_MAN", MG_RX, "a huios tou anthropou", "a non-huios-tou-anthropou saying"),
        ("SON_OF_MAN Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("HEAVENLY_VOICE", cs.DEVICE_CLAIM_RX["HEAVENLY_VOICE"][0], "ho huios mou ho agapetos", "my beloved Son"),
        ("OTHER_GOSPEL", cs.OTHER_GOSPEL, "cf. Matt.3.17", "rp:Mark.3.17"),
        ("OTHER_GOSPEL Luke", cs.OTHER_GOSPEL, "= Luke.3.22", "Luke 3:22"),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Mark writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Mark.1.19", "web:Mark.1.19"),
        ("SIGLA_RE", cs.SIGLA_RE, SIG_Q, NOSIG_Q),
        ("HEB_RUN", cs.HEB_RUN, HEB3, RP_Q),
        ("MARK_WORD", cs.MARK_WORD, "a petuchah", "a paragraph"),
        ("KQ_WORD", cs.KQ_WORD, "a ketiv", "a variant"),  # fab
        ("PASEQ_WORD", cs.PASEQ_WORD, "a paseq", "a pause"),  # fab
        ("SELAH", cs.SELAH, "selah", "Sela's"),
        ("REVERSED_NUN", cs.REVERSED_NUN, "a reversed nun", "a reversed order"),
        ("LARGE_LETTER", cs.LARGE_LETTER, "a large letter", "a large majuscule"),
        ("SMALL_LETTER", cs.SMALL_LETTER, "a small nun", "a small minuscule"),
        ("PUNCTA", cs.PUNCTA, "puncta extraordinaria", "punctuation"),
        ("SINGLE_WITNESS", cs.SINGLE_WITNESS, "single witness", "two witnesses")):
    check("regex %s: positive %r matches, negative %r does not" % (name, pos[:20], neg[:20]),
          bool(rx.search(pos)) and not rx.search(neg))
check("the topic-marker arm is removed: citation_sweep defines no TOPIC_MARKER or TOPIC_MARKER_PAIRS",
      not hasattr(cs, "TOPIC_MARKER") and not hasattr(cs, "TOPIC_MARKER_PAIRS"))
# L: created | an Aramaic word (Talitha, Ephphatha, Eloi, Abba; and in Greek letters, sliced from RP) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS, cs.OTHER_GOSPEL) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT:
    check("Aramaic word %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the predecessor's created alternate-text-file check, re-pointed | citation_sweep reads only Mark files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names the predecessors' books or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)\brom\b|\brom_|\bromans\b|\bjohn|\.csv\b|_1cor|_dan", n.value) and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Mark.1.18) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Mark.1.19) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created 1:17 vectors, re-pointed | 1:18: each witness's word order, each quote at
    #    each witness
    ("cs_1_18_rp_quote_at_sbl_red", "“%s” (sbl:Mark.1.18)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_1_18_sbl_quote_at_sbl_ok", "“%s” (sbl:Mark.1.18)" % SBL_Q, None),
    ("cs_1_18_sbl_quote_at_rp_red", "“%s” (rp:Mark.1.18)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Mark.1.18)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Mark.1.18)" % NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Mark.1.18)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Mark.1.18)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Mark.1.18)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Mark.1.18)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Mark has no second-language text (its Aramaic words stand in Greek letters inside the Greek) and no note layer; the
    #    1:18 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Mark.1.18); then “%s” (rp:Mark.1.19)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Mark.1.18) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessor's created zone-quote vectors, re-pointed | 7:16: an sbl: binding cannot bind (SBLGNT prints
#    no 7:16); an rp: binding binds to RP's text there. 1:26 and 2:4 (rp_sbl_differences): each witness's words bind to
#    their own witness and fail the other. The Greek Talitha and Ephphatha; a WEB quote at the quote verse
ZP_VECTORS = [
    ("cs_q_7_16_at_sbl_red", "“%s” (sbl:Mark.7.16)" % RP716, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_7_16_at_rp_ok", "“%s” (rp:Mark.7.16)" % RP716, None),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Mark.1.26)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Mark.1.26)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Mark.1.26)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Mark.1.26)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Mark.2.4)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Mark.2.4)" % SBLD2, "tier skeleton"),
    ("cs_q_talitha_ok", "the address “%s” (rp:Mark.5.41)" % TALITHA, None),
    ("cs_q_ephphatha_ok", "the command “%s” (rp:Mark.7.34)" % EPHPHATHA, None),
    ("cs_q_web_quote_verse_ok", "“%s” (web:Mark.%d.%d)" % ((WEB118,) + QV), None),
    # L: ported=the predecessor's double-bracket vectors cs_q_pa_sbl_bracket_at_sbl_ok and cs_q_pa_sbl_nobracket_at_sbl_ok
    #    (disabled in the Romans port: no double bracket there), live again, re-pointed to 16:9
    ("cs_q_16_9_sbl_bracket_ok", "“%s” (sbl:Mark.16.9)" % SBL169B, None),
    ("cs_q_16_9_sbl_nobracket_ok", "“%s” (sbl:Mark.16.9)" % SBL169, None),
    # L: created | the same words with SBLGNT's bracket, bound to rp:, are judged on RP's words alone (no run includes a
    #    bracket); SBLGNT's last-verse tail with its closing bracket and a critical sign binds to sbl: at byte
    ("cs_q_16_9_bracket_at_rp_ok", "“%s” (rp:Mark.16.9)" % SBL169B, None),
    ("cs_q_16_last_sbl_close_bracket_ok", "“%s” (sbl:Mark.16.%d)" % (SBL1620B, LAST_VERSE[16]), None),
    # L: created | the shorter ending's words, as SBLGNT prints them on its 16:8 line: they bind to sbl: 16:8 at byte;
    #    RP prints no shorter ending, so at rp: 16:8 they reach no tier and are RED
    ("cs_q_short_ending_at_sbl_ok", "“%s” (sbl:Mark.16.8)" % SHORT_END, None),
    ("cs_q_short_ending_at_rp_red", "“%s” (rp:Mark.16.8)" % SHORT_END, "tier none"),
    # L: created | the dotted signs U+2E04/U+2E05 (SBLGNT 8:35): with them the quote is byte; without them it is listed
    ("cs_q_8_35_dotted_signs_ok", "“%s” (sbl:Mark.8.35)" % DOT_Q, None),
    ("cs_q_8_35_dotted_signs_stripped_listed", "“%s” (sbl:Mark.8.35)" % DOT_NOSIG, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
_LISTED = "cs_q_8_35_dotted_signs_stripped_listed:"
check("only the sign-free 8:35 quote is listed as sigla_stripped among these quotes",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_") and not x.startswith(_LISTED)]
      and any(x.startswith(_LISTED) for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("the double-bracket rule (live in Mark): no GREEK_QUOTE run includes a double bracket at any SBLGNT bracket "
      "verse, and a bare bracket pair holds no run",
      all(not any(ch in m.group(0) for ch in DOUBLE_BRACKETS) for p in SBL_BRACKET_VERSES for m in cs.GREEK_QUOTE.finditer(SBL[p]))
      and len(list(cs.GREEK_QUOTE.finditer(SBL[(16, 9)]))) > 0 and not cs.GREEK_QUOTE.search(DOUBLE_BRACKETS))
check("SBLGNT prints none of SBL_ABSENT, so no SBLGNT critical sign or quote can stand there",
      not any(p in SBL for p in SBL_ABSENT))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Mark.1.5-Mark.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Mark.8.10 (the predecessor's ref, numerals kept; 8:10 exists in Mark)
    ("cs_puncta_denied_true_ok", ["rp:Mark.8.10-Mark.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Mark.8.1-Mark.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Mark has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Mark.2.9-Mark.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Mark.1.2-Mark.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Mark.8.1-Mark.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Mark.8.10-Mark.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Mark.8.1-Mark.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Mark.8.1-Mark.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Mark.8.1-Mark.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Mark.8.1-Mark.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Mark.8.1-Mark.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Mark.5.2-Mark.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Mark.5.2-Mark.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:Mark.8.1-Mark.8.13 (puncta extraordinaria at 8:10 and 8:11, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Mark.8.1-Mark.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Mark.8.1-Mark.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Mark.8.1-Mark.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Mark.8.1-Mark.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Mark.8.1-Mark.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Mark.8.1-Mark.8.13 puncta extraordinaria (Mark.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Mark.8.1-Mark.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Mark.8.10-Mark.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Mark.8.1-Mark.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Mark.8.1-Mark.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Mark.8.1-Mark.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Mark.8.1-Mark.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:11, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Mark witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Mark.3.12-Mark.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Mark witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Mark.3.2-Mark.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Mark.1.18). Later, “%s” (rp:Mark.1.19)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Mark.1.18. Its next verse reads “%s” (rp:Mark.1.20)." % RP19, "bound to rp:Mark.1.20"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Mark.1.18), “%s” (rp:Mark.1.19)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Mark.1.18)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "mark_device_inventory.json").read_text(encoding="utf-8"))
CSC = INV["citation_sweep_constants"]
EV = CSC["claim_arm_evidence"]


def _pairs(key):
    return frozenset(tuple(p) for p in CSC[key])


PAIR_KEYS = sorted(k for k in CSC if k.endswith("_PAIRS"))
FAMS = sorted({k[:-len("_PAIRS")] for k in PAIR_KEYS if not k.endswith(("_SBL_ONLY_PAIRS", "_PA_PAIRS"))})
check("inventory: %d families, each with _PAIRS and _SBL_ONLY_PAIRS and no _PA_PAIRS (%d keys); DEVICE_FAMILIES = them"
      % (len(FAMS), len(PAIR_KEYS)),
      len(PAIR_KEYS) == 2 * len(FAMS) and tuple(FAMS) == cs.DEVICE_FAMILIES and set(FAMS) == set(EV)
      and all(f + "_SBL_ONLY_PAIRS" in CSC for f in FAMS) and not [k for k in PAIR_KEYS if k.endswith("_PA_PAIRS")]
      and not cs.DEVICE_PA_PAIRS, PAIR_KEYS)
for k in PAIR_KEYS:
    if k.endswith("_SBL_ONLY_PAIRS"):
        got = cs.DEVICE_SBL_ONLY_PAIRS.get(k[:-len("_SBL_ONLY_PAIRS")])
    else:
        got = cs.DEVICE_PAIRS.get(k[:-len("_PAIRS")])
    check("device constant %s == inventory (%d)" % (k, len(_pairs(k))), got == _pairs(k) == cs.PAIRSETS[k],
          sorted(got or []))
check("device counts equal the inventory's own claim_arm_evidence rp_pairs and sbl_only_pairs",
      all(len(_pairs(f + "_PAIRS")) == EV[f]["rp_pairs"] and len(_pairs(f + "_SBL_ONLY_PAIRS")) == EV[f]["sbl_only_pairs"]
          for f in FAMS), {f: (len(_pairs(f + "_PAIRS")), EV[f]["rp_pairs"]) for f in FAMS})
_SBL_ONLY = {f: sorted(_pairs(f + "_SBL_ONLY_PAIRS")) for f in FAMS if _pairs(f + "_SBL_ONLY_PAIRS")}
check("the non-empty _SBL_ONLY_PAIRS sets are exactly the inventory's (%s), and no armed family has one" % _SBL_ONLY,
      {f: sorted(v) for f, v in cs.DEVICE_SBL_ONLY_PAIRS.items() if v} == _SBL_ONLY
      and not set(_SBL_ONLY) & set(cs.DEVICE_CLAIM_FAMILIES))
_END = {(16, v) for v in range(9, LAST_VERSE[16] + 1)}   # 16:9 to the book's last verse: the longer ending
check("sbl_absent_hits and ending_hits are no *_PAIRS key; each family's sbl_absent_hits are its pairs in SBL_ABSENT and "
      "its ending_hits RP list its pairs in the longer ending, computed here; no family with an sbl_absent hit is armed",
      not {"sbl_absent_hits", "ending_hits"} & set(cs.PAIRSETS)
      and all({tuple(p) for p in CSC["sbl_absent_hits"][f]} == _pairs(f + "_PAIRS") & set(SBL_ABSENT) for f in FAMS)
      and all({tuple(p) for p in CSC["ending_hits"][f]["ending_16_9_20_rp"]} == _pairs(f + "_PAIRS") & _END for f in FAMS)
      and not {f for f in FAMS if CSC["sbl_absent_hits"][f]} & set(cs.DEVICE_CLAIM_FAMILIES),
      {f: (CSC["sbl_absent_hits"][f], CSC["ending_hits"][f]) for f in FAMS
       if CSC["sbl_absent_hits"][f] or any(CSC["ending_hits"][f].values()) or _pairs(f + "_PAIRS") & _END})
check("no armed family has a pair in the longer ending or a form in SBLGNT's 16:8 passage (ending_hits)",
      all(not any(CSC["ending_hits"][f].values()) and not _pairs(f + "_PAIRS") & _END for f in cs.DEVICE_CLAIM_FAMILIES))
check("DEVICE_NO_ONSET equals the inventory (%d verses; the statement says why)" % len(_pairs("DEVICE_NO_ONSET")),
      cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") and bool(CSC.get("DEVICE_NO_ONSET_statement")))
check("the predecessor's topic-marker, frame, double-amen and doxology keys, and its consumer key, are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS",
                                 "doxology_hits", "consumer_keys_absent_in_rom")))
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, none with a pair "
      "in SBL_ABSENT (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES)
      and all(EV[f]["closed_formula_clean"] and not _pairs(f + "_PAIRS") & set(SBL_ABSENT) for f in cs.DEVICE_CLAIM_FAMILIES),
      cs.DEVICE_CLAIM_FAMILIES)
check("the double-amen arm is removed (no Mark instance: amen amen stands in no Mark verse)",
      not hasattr(cs, "DOUBLE_AMEN") and "DOUBLE_AMEN" not in cs.DEVICE_CLAIM_RX)
_PRED8 = {"ME_GENOITO", "APOSTROPHE", "APPEAL", "OU_MONON_DE", "PRESCRIPT", "COMMENDATION", "GRACE_BENEDICTION",
          "PEACE_BENEDICTION"}   # the predecessor's eight armed families (lineage)
check("the predecessor's eight claim arms are removed: none is a Mark family or a claim arm, and the inventory lists each "
      "under consumer_keys_absent_in_mark",
      not _PRED8 & (set(FAMS) | set(cs.DEVICE_CLAIM_RX))
      and _PRED8 <= set(CSC["consumer_keys_absent_in_mark"]["Romans DEVICE_CLAIM_RX families"]))
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "mark_device_inventory.json").resolve())
# L: created | each armed trigger measured against the witnesses: its RP and SBLGNT verses equal the family's pairs,
#    and WEB (English) carries none
for fam in cs.DEVICE_CLAIM_FAMILIES:
    rx_ = cs.DEVICE_CLAIM_RX[fam][0]
    hit = {n: {p for p, t in s.items() if rx_.search(t)} for n, s in (("rp", RP), ("sbl", SBL), ("web", WEB))}
    check("%s trigger: RP %d and SBLGNT %d verses == %s_PAIRS (%d); WEB %d"
          % (fam, len(hit["rp"]), len(hit["sbl"]), fam, len(cs.DEVICE_PAIRS[fam]), len(hit["web"])),
          hit["rp"] == hit["sbl"] == set(cs.DEVICE_PAIRS[fam]) and not hit["web"], {n: sorted(v)[:5] for n, v in hit.items()})
_AA = cs.FoldRx(r"(?<!\w)αμην\W+αμην(?!\w)")
_PD = cs.FoldRx(r"(?<!\w)περι\W+δε(?!\w)")
_PDV = {p for p, t in RP.items() if _PD.search(t)}
check("the double amen stands in 0 RP and 0 SBLGNT verses of Mark; the topic marker peri de, which has no Mark family "
      "and no arm, stands in the same verses of RP and SBLGNT (%s)" % sorted(_PDV),
      not [p for s in (RP, SBL) for p, t in s.items() if _AA.search(t)] and bool(_PDV)
      and _PDV == {p for p, t in SBL.items() if _PD.search(t)})
PD_V = min(_PDV) if _PDV else QV
_pd = _PD.search(RP[PD_V])
PD_GK = RP[PD_V][_pd.start():_pd.end()] if _pd else RP_Q
_F = {"i": "%d:%d" % DA_IN, "o": "%d:%d" % DA_OUT, "i2": "%d:%d" % DA2_IN, "o2": "%d:%d" % DA2_OUT,
      "o3": "%d:%d" % DA_OUT2, "id": "%d.%d" % DA_IN, "od": "%d.%d" % DA_OUT, "i2d": "%d.%d" % DA2_IN,
      "o2d": "%d.%d" % DA2_OUT, "o3d": "%d.%d" % DA_OUT2}


def F(s):
    return s.format(**_F)


def FR(d, s, expect=None):
    return (d, {"boundary_rationale": F(s)}, None if expect is None else F(expect))


def FREF(d, r, expect=None):
    return (d, {"boundary_evidence_refs": [F(r)]}, None if expect is None else F(expect))


CAL_ROWS = [
    # L: ported=cal_onset_10_4_ok | a unit opening at a huios tou anthropou: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Mark.{id}-Mark.{id}"), "boundary_rationale": F("the onset is the huios tou anthropou at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Mark.{od}-Mark.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Mark.{o3d}-Mark.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Mark.{id}-Mark.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Mark.{i2d}-Mark.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after a huios tou anthropou
    ("cal_after_member_onset_ok", {"span": F("Mark.{o2d}-Mark.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a huios tou anthropou")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the huios tou anthropou at {o} opens the unit", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Mark.{od} is a huios tou anthropou", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "huios tou anthropou at {i}, {i2} and {o2}", "claims a huios tou anthropou at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a huios tou anthropou", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a huios tou anthropou, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-huios-tou-anthropou saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the huios tou anthropou at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the huios tou anthropou at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the book's structural huios-tou-anthropou test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Mark.{od}-Mark.{od} (huios tou anthropou; single-witness)", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Mark.{od}-Mark.{id} (huios tou anthropou at {o})", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Mark.{od}-Mark.{od} (disclosure: not a huios tou anthropou (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Mark.{i2d}-Mark.{i2d} (huios tou anthropou; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Mark.{od}-Mark.{id} (huios tou anthropou; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Mark.{od}-Mark.{od} (huios tou anthropou; single-witness)", "claims a huios tou anthropou at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside SON_OF_MAN_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Mark.{id}) is the huios tou anthropou at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a huios tou anthropou at {o}") % AMEN_GK},
     F("claims a huios tou anthropou at {o}")),
    FR("cal_amen_amen_inside_ok", "huios tou anthrōpou at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "huios tou anthrōpou at {o2} opens the discourse", "claims a huios tou anthropou at {o2}"),
    # L: created (in the predecessor's port) | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no
    #    arm (Mark has no topic-marker family)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Mark.16.11-Mark.16.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | live again (the predecessor had disabled it): peri de stands in RP and SBLGNT
    #    (section 7 measures where), but Mark has no topic-marker family, so its Greek, sliced from RP, meets no arm
    ("dev_peri_de_greek_ok", {"boundary_rationale": "“%s” (rp:Mark.%d.%d) is a topic marker opening the unit"
                                                    % ((PD_GK,) + PD_V)}, None),
    # L: created (in the predecessor's port) | the removed double-amen arm (amen amen: 0 RP / 0 SBLGNT in Mark): an
    #    English double-amen claim meets no arm, at a SON_OF_MAN member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Mark.{id}-Mark.{id} (double amen; single-witness)")]}, None),
    # L: created | a device claim inside the longer ending names a verse outside the armed family's pairs (no armed
    #    family has a pair there: ending_hits), so it is RED like any other; an sbl: ref at a verse SBLGNT does not print
    #    is RED as a ref before its claim is read
    FR("dev_claim_in_ending_red", "the huios tou anthropou at 16:14 closes the appearance", "claims a huios tou anthropou at 16:14"),
    FREF("dev_claim_sbl_absent_red", "sbl:Mark.9.44-Mark.9.44 (huios tou anthropou)", "SBLGNT prints no 9:44"),  # sbl-face fixture
    # L: created | the predecessor's removed arms: a 'me genoito' or 'o anthrope' claim meets no arm in Mark
    FR("dev_predecessor_arm_removed_ok", "the me genoito at {o} and the o anthrope at {o2} open nothing"),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a huios-tou-anthropou onset", "claims a huios tou anthropou at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the huios tou anthropou ({o}) opens the unit", "claims a huios tou anthropou at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a huios tou anthropou"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the huios tou anthropou at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the huios tou anthropou at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a huios tou anthropou would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the huios tou anthropou ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a huios tou anthropou at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the huios tou anthropou at {o} opens no new saying", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the huios tou anthropou at {o} but none of the other sayings", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the huios tou anthropou at {o} is missing its second word",
       "claims a huios tou anthropou at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a huios tou anthropou at {o} would be expected, though none stands",
       "claims a huios tou anthropou at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a huios tou anthropou stands at {o} but none stands at {o3}", "claims a huios tou anthropou at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the huios tou anthropou at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Mark.%d.%d-Mark.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
_NO = {"dev_onset_%d_%d" % p for p in cs.DEVICE_NO_ONSET}
check("device onset arm fires exactly at DEVICE_NO_ONSET (%d of %d onsets)" % (len(_NO), len(ONSETS)),
      len(ONSETS) == sum(LAST_VERSE.values()) == 678
      and {p.split(":")[0] for p in rep["problems"] if p.startswith("dev_onset_")} == _NO,
      [p for p in rep["problems"] if p.startswith("dev_onset_")][:3])

# L: created | each armed device family: its formula, sliced from RP at its first member verse, claimed there (GREEN)
#    and at a neighbouring verse outside its pairs (RED), in prose with its rp: ref
ARM_ROWS = []
for fam in cs.DEVICE_CLAIM_FAMILIES:
    rx_, label_ = cs.DEVICE_CLAIM_RX[fam]
    pin = sorted(cs.DEVICE_PAIRS[fam])[0]
    m_ = rx_.search(RP[pin])
    gk = RP[pin][m_.start():m_.end()]
    pout = next(p for p in ((pin[0], pin[1] + 1), (pin[0], pin[1] - 1))
                if 1 <= p[1] <= LAST_VERSE[p[0]] and p not in cs.DEVICE_PAIRS[fam])
    ARM_ROWS.append(("arm_%s_member_ok" % fam.lower(),
                     "“%s” is the formula at %d:%d (rp:Mark.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Mark.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Mark.1.18-Mark.1.18 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Mark.1.18-Mark.1.18 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Mark.1.18-Mark.1.18 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Mark.1.17-Mark.1.19 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Mark.1.18-Mark.1.18 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Mark.1.18-Mark.1.18 (cf. rp:Mark.1.19) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Mark.1.18-Mark.1.18 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Mark.1.18)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Mark.1.18)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Mark.1.18)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Mark.1.18)" % RP_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in S10B_CS_REFS]
            + [{"decision_id": d, "boundary_rationale": t} for d, t, _ in S10B_CS_PROSE], "tf2b_cs")
expect_rows(rep, S10B_CS_REFS + S10B_CS_PROSE)
check("cs_tf2b_s1_06_sign_free_in_ref: in sbl_sigla_stripped",
      any(x.startswith("cs_tf2b_s1_06_sign_free_in_ref:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
# L: ported=S10B_REG | every register vector verbatim: the register words are book-neutral prose
S10B_REG = [
    ("reg_tf2b_originally_drafted", {"strongest_rejected_alternative": "the span as originally drafted ran to 7:27"}, "author_wave_register_s1_05"),
    ("reg_tf2b_former_span", {"device_notes": "the former span held one refrain"}, "author_wave_register_s1_05"),
    ("reg_tf2b_prior_reading", {"device_notes": "keeping the prior paragraph reading"}, "author_wave_register_s1_05"),
    ("reg_tf2b_correction_earlier", {"device_notes": "a correction to an earlier grouping"}, "author_wave_register_s1_05"),
    ("reg_tf2b_next_row", {"boundary_rationale": "the onset of the next row's unit"}, "author_wave_register_s1_05"),
    ("reg_tf2b_row_after", {"boundary_rationale": "the row after this unit closes on the refrain"}, "author_wave_register_s1_05"),
    ("reg_tf2b_last_of_rows", {"device_notes": "the last of three rows"}, "author_wave_register_s1_05"),
    ("reg_tf2b_strategy_s", {"device_notes": "matches the strategy's own naming"}, "author_wave_register_s1_05"),
    ("reg_tf2b_order_s", {"device_notes": "rather than the order's own ceiling"}, "author_wave_register_s1_05"),
    ("reg_tf2b_posture", {"device_notes": "held under the flagged-region posture"}, "author_wave_register_s1_05"),
    ("reg_tf2b_officially_inventoried", {"device_notes": "a messenger formula, officially inventoried"}, "author_wave_register_s1_05"),
    ("reg_tf2b_ends_the_part", {"device_notes": "the utterance formula ends the part"}, "author_wave_register_s1_05"),
    ("reg_tf2b_the_part_s", {"device_notes": "the part's close"}, "author_wave_register_s1_05"),
    ("reg_tf2b_green_part_of_the_court_ok", {"boundary_rationale": "the measuring covers part of the court"}, None),
    ("reg_tf2b_green_order_of_the_gates_ok", {"boundary_rationale": "the order of the gates follows the court"}, None),
]
# 10c. TOOLFIX (register, second wave)
S10C_REG = [
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Mark (chapter 9 has 50 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | re-pointed: the predecessor's range 11.17-34 runs past Mark 11 (33 verses), so it ends at 11.33
    ("reg_e5_former_two_words_span", {"device_notes": "the former single 11.17-33 span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_last_of_underscored_rows
    ("reg_e5_last_of_underscored_rows", {"device_notes": "the last of three land_allotment rows"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_previously_held_as | re-pointed: an 18-verse row
    ("reg_e5_previously_held_as", {"device_notes": "ground previously held as one 18-verse row"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_green_* (five GREEN controls, verbatim)
    ("reg_e5_green_former_kings_ok", {"device_notes": "the former kings"}, None),
    ("reg_e5_green_last_of_the_gates_ok", {"device_notes": "the last of the gates"}, None),
    ("reg_e5_green_rows_of_chambers_ok", {"device_notes": "one of three rows of chambers"}, None),
    ("reg_e5_green_previously_held_by_ok", {"device_notes": "the land previously held by Judah"}, None),
    ("reg_e5_green_prior_verse_ok", {"device_notes": "the prior verse"}, None),
]
# L: ported=section 10c S10C_CS_PROSE (cs_e5_nc_*) | disabled: those vectors test a proclitic-stripped Hebrew label
#    against a Hebrew text; Mark has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Mark_web_clean.txt at run time
def web_words(p, n=6):
    return " ".join(WEB[p].split()[:n]).rstrip(",.;:")


PLAIN_P = next(p for p in sorted(WEB) if not re.search("[‘’“”]|\\[fn\\]", WEB[p]))
APOS_P = next(p for p in sorted(WEB) if "’" in WEB[p] and not re.search("[“”]|\\[fn\\]", WEB[p]))
WQ_PLAIN = web_words(PLAIN_P)
_aw = WEB[APOS_P].split()
_ai = next(i for i, w in enumerate(_aw) if "’" in w)
WQ_APOS = "“%s”" % " ".join(_aw[max(0, _ai - 2):_ai + 3]).rstrip(",.;:")
p = Path(TD.name) / "wq.jsonl"
p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in (
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Mark.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Mark.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Mark.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # in Mark every footnote key is a WEB verse (section 1)
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Mark.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Mark.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Mark.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in FNROWS], "fn_quotes")
for d, _, fires in FNROWS:
    mine = [w for w in rep["web_footnote_quote_warns"] if w.startswith(d + ":")]
    check("web footnote warn %s: %s" % (d, "fires" if fires else "silent"), bool(mine) == fires and not
          [x for x in rep["problems"] if x.startswith(d + ":")], [mine, rep["problems"]])
check("web footnote fixture: %d:%d is a footnote verse and %d:%d is not" % (FN_P + NOFN_P), FN_P in FN and NOFN_P not in FN)

TD.cleanup()
failed = [r for r in results if not r["ok"]]
print(json.dumps({"checks": len(results), "failed": len(failed), "failures": failed[:40],
                  "deferred_to_marks_lane": DEFERRED_TO_MARKS_LANE}, ensure_ascii=False, indent=1))
sys.exit(1 if failed else 0)
