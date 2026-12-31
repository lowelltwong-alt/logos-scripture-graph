#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Acts arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from Romans' _test_tools_rom.py by _adapt_tools_acts.py with the extra spec of lane T1
(acts_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's number; every
vector carries an 'L:' comment naming its source vector id ('ported', re-pointed to Acts text where it quoted Greek or
cited a predecessor ref) or saying 'created' (written for this port, marked 'created (Acts)', or for an earlier one).
The check_marks and normalizer parts are deferred to the marks lane (DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (1004 web:, 1005 rp:, 1002 sbl:), each an explicit
   acts_lib verse set, the zone predicates are true exactly at the offset map's zone verses that space prints (24:6,
   24:8, 19:41 and 28:29 on web:; those and RP's separate-file 24:7 on rp:; 24:6, 24:8 and SBLGNT's host 19:40 on
   sbl:), the crosswalk moves no verse and is None outside the book and at the empty markers, 8:37 and 15:34 are in no
   space, 24:7 is in the RP space only, and 19:41 and 28:29 are not in the SBLGNT space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Acts has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible book
   is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Acts_rp.txt or Acts_sbl.txt and every WEB form from Acts_web_clean.txt at run time, never typed.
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
from acts_lib import (RP_SEPARATE_DIFFERS, RP_SEPARATE_ONLY, RP_VERSES, SBL_ABSENT, SBL_RENUMBERED,  # noqa: E402
                      SBL_VERSES, SIGLA, WEB_EMPTY, WEB_VERSES, collate, greek_to_web, load_pmarks, load_web_clean,
                      sbl_prints, sbl_ref, web_to_greek)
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


RP, SBL = tsv("Acts_rp.txt"), tsv("Acts_sbl.txt")
WEB = load_web_clean()   # Acts_web_clean.txt, '[fn]' markers kept; the empty 8:37, 15:34 and 24:7 markers open no verse
# Each face's highest verse NUMBER per chapter, from its explicit verse set: a bound for the edge and out-of-range
# vectors only, never membership (membership is asked of WEB_VERSES, RP_VERSES and SBL_VERSES)
WLAST = {c: max(v for cc, v in WEB_VERSES if cc == c) for c in sorted({c for c, _ in WEB_VERSES})}
GLAST = {c: max(v for cc, v in RP_VERSES if cc == c) for c in sorted({c for c, _ in RP_VERSES})}
SLAST = {c: max(v for cc, v in SBL_VERSES if cc == c) for c in sorted({c for c, _ in SBL_VERSES})}

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: Acts' three ref spaces are explicit verse sets (acts_lib
#    WEB_VERSES, RP_VERSES, SBL_VERSES), never a 1..last-number range (in chapters 8, 15 and 24 the WEB count is one less
#    than the last verse number), and the zone predicates are true exactly at the offset map's zone verses each space
#    prints (read here from the map itself, never from acts_lib or the sweep)
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_OZ = {}
for _z in OMAP["zones"]:
    _OZ.setdefault(_z["kind"], set()).add(tuple(int(x) for x in _z["ref"].split(".")[1:]))
_OZ_HOSTS = {tuple(int(x) for x in z["sbl_ref"].split(".")[1:]) for z in OMAP["zones"] if "sbl_ref" in z}
ZONE = frozenset(set().union(*_OZ.values()))
SPACES = {"web": WEB_VERSES, "rp": RP_VERSES, "sbl": SBL_VERSES}
WANT = {"web": 1004, "rp": 1005, "sbl": 1002}
ZONED = {"web": ZONE, "rp": ZONE, "sbl": ZONE | _OZ_HOSTS}
for kind, space in SPACES.items():
    verses = sorted(space)
    if kind == "web":
        zoned = {p for p in verses if cs.web_pairs_in_offset_zone([p])}
        moved, unmapped = [p for p in verses if web_to_greek(*p) != p], []
    else:
        zoned = {p for p in verses if cs.greek_pairs_in_offset_zone([p], kind)}
        moved = [p for p in verses if greek_to_web(*p) not in (p, None)]
        unmapped = [p for p in verses if greek_to_web(*p) is None]
    check("%s: %d verses in %d chapters, no verse moved, unmapped to WEB only at %s, 8:37 and 15:34 in no space, the zone "
          "predicate true exactly at its %d zone verses" % (kind, len(verses), len({c for c, _ in verses}), unmapped, len(zoned)),
          len(verses) == WANT[kind] and len({c for c, _ in verses}) == 28 and not moved
          and unmapped == ([(24, 7)] if kind == "rp" else []) and zoned == ZONED[kind] & set(verses)
          and (8, 37) not in space and (15, 34) not in space,
          [len(verses), moved[:3], unmapped, sorted(zoned ^ (ZONED[kind] & set(verses)))[:5]])
check("24:7 is in the RP space only; 19:41 and 28:29 are not in the SBLGNT space; SBLGNT's own verses map to themselves "
      "through sbl_ref, 19:41 maps to 19:40 and 28:29 to none",
      (24, 7) in RP_VERSES and (24, 7) not in WEB_VERSES and (24, 7) not in SBL_VERSES
      and (19, 41) not in SBL_VERSES and (28, 29) not in SBL_VERSES
      and all(sbl_ref(*p) == p for p in SBL_VERSES) and sbl_ref(19, 41) == (19, 40) and sbl_ref(28, 29) is None)
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone,
          lambda ps: cs.greek_pairs_in_offset_zone(ps, "sbl"))
_INSIDE = {k: sorted(v)[0] for k, v in _OZ.items()}   # one pair inside each zone kind
check("zone predicates: true on a pair inside each of the five zone kinds (%s), false on pairs outside (8:36, 8:38, "
      "15:33, 15:35, 24:5, 24:9, 19:39, 28:28, 28:30), for each predicate; SBLGNT's host 19:40 only for sbl:" % _INSIDE,
      len(_INSIDE) == 5 and all(f([p]) for f in _PREDS for p in _INSIDE.values())
      and not any(f([p]) for f in _PREDS for p in ((8, 36), (8, 38), (15, 33), (15, 35), (24, 5), (24, 9), (19, 39),
                                                       (28, 28), (28, 30)))
      and _PREDS[2]([(19, 40)]) and not _PREDS[0]([(19, 40)]) and not _PREDS[1]([(19, 40)]))
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web", "sbl_ref"} & set(f.__code__.co_names)) for f in _PREDS[:2]))
check("offset map: 9 zones of five kinds (3 web_empty_marker, 2 absent_in_sbl, 1 rp_separate_file_only, 2 "
      "rp_alternate_file_differs, 1 sbl_renumbered), offset 0 in each, each kind equal to its acts_lib set, the zone "
      "verses equal to the sweep's ZONE_PAIRS and the host to SBL_HOST_PAIRS; zero offset throughout and "
      "identity_throughout false",
      len(OMAP["zones"]) == 9 and {k: len(v) for k, v in _OZ.items()} == {"web_empty_marker": 3, "absent_in_sbl": 2,
          "rp_separate_file_only": 1, "rp_alternate_file_differs": 2, "sbl_renumbered": 1}
      and all(z["offset"] == 0 for z in OMAP["zones"])
      and _OZ["web_empty_marker"] == set(WEB_EMPTY) and _OZ["absent_in_sbl"] == set(SBL_ABSENT)
      and _OZ["rp_separate_file_only"] == set(RP_SEPARATE_ONLY)
      and _OZ["rp_alternate_file_differs"] == set(RP_SEPARATE_DIFFERS)
      and _OZ["sbl_renumbered"] == set(SBL_RENUMBERED) and _OZ_HOSTS == set(SBL_RENUMBERED.values())
      and ZONE == cs.ZONE_PAIRS and _OZ_HOSTS == cs.SBL_HOST_PAIRS
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(ZONE))
outside = [(len(GLAST) + 1, 1), (1, 0), (1, GLAST[1] + 1), (28, GLAST[28] + 1), (8, 37), (15, 34)]
check("crosswalk is range-guarded: None outside the book and at 8:37 and 15:34 (sbl_prints false there too); RP's 24:7 "
      "maps to no WEB verse and WEB's 24:7 to no RP verse; sbl_prints is false at 19:41, 24:7 and 28:29; WEB 19:41, "
      "28:29, 24:6 and 24:8 map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and web_to_greek(24, 7) is None and greek_to_web(24, 7) is None
      and not any(sbl_prints(*p) for p in ((19, 41), (24, 7), (28, 29)))
      and all(web_to_greek(*p) == p for p in ((19, 41), (28, 29), (24, 6), (24, 8))))
check("witness facts: RP 1005 and SBLGNT 1002 verses, SBLGNT = RP less 19:41, 24:7 and 28:29, WEB = RP less 24:7, "
      "0 Hebrew letters",
      len(RP) == 1005 and len(SBL) == 1002 and set(SBL) == set(RP) - {(19, 41), (24, 7), (28, 29)}
      and set(WEB) == set(RP) - {(24, 7)}
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
check("double brackets: none in any Acts witness (the predecessor's bracketed passage has no instance here)",
      not any(chr(0x27e6) in t or chr(0x27e7) in t for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_PM = load_pmarks()
check("pmarks: 60 WEB footnote verse keys, the three empty markers 8:37, 15:34 and 24:7 among them",
      len(_PM["web_footnote_verses"]) == 60
      and all("Acts.%d.%d" % p in _PM["web_footnote_verses"] for p in ((8, 37), (15, 34), (24, 7))))


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse a face lacks."""
    return "%s:Acts.%d.%d-Acts.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessor's 1:19 fixtures (ported there from created ones),
# re-pointed to 2:23 | a verse in rp_sbl_differences where SBLGNT marks its reading with critical signs and RP prints
# other words at the same index. The predecessor's verse number has no Acts counterpart: at Acts 1:19 the sliced RP
# words are byte-true in SBLGNT too, so the source's tiers fail there; this port's measurement chose 2:23, the first
# such verse with two verses after it where every tier below holds
RP118, SBL118 = RP[(2, 23)], SBL[(2, 23)]   # the predecessor's names, kept for the ported vectors
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 2:23
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 2:23 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 2:23 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(2, 24)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # the longest word's root (kept from the predecessor's re-pointing)
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the predecessor's created zone fixtures, re-pointed | RP 24:7 (merged from RP's separate file; WEB and
#    SBLGNT print none) and RP 28:29 (SBLGNT prints none), each witness's opening words; 19:41 in RP's words and in
#    SBLGNT's (the close of its 19:40, sliced by RP's word count); and two verses where RP and SBLGNT differ (1:10,
#    1:13: rp_sbl_differences)
RP1424 = first3(RP[(24, 7)])   # the predecessor's name, kept
RP247 = RP1424
RP2829 = first3(RP[(28, 29)])
RP1941 = RP[(19, 41)].rstrip(".")
SBL1941 = " ".join(SBL[(19, 40)].split()[-len(RP[(19, 41)].split()):]).rstrip(".")
DIFF_A, DIFF_B = (1, 10), (1, 13)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}
check("zone and differing-verse fixtures: tiers as the vectors need; 2:23, 1:10 and 1:13 are rp_sbl_differences verses; "
      "SBLGNT prints no 19:41, 24:7 or 28:29",
      [collate(RP247, RP[(24, 7)]), collate(RP2829, RP[(28, 29)]), collate(RP1941, RP[(19, 41)]),
       collate(SBL1941, SBL[(19, 40)]), collate(RP1941, SBL[(19, 40)]), collate(SBL1941, RP[(19, 41)]),
       collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]), collate(SBLD, SBL[DIFF_A]),
       collate(SBLD, RP[DIFF_A]), collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "byte", "byte", "byte", "skeleton", "skeleton", "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and {DIFF_A, DIFF_B, (2, 23)} <= _DIFFS and not {(24, 7), (28, 29), (19, 41)} & set(SBL),
      [RP247, RP2829, RP1941, SBL1941, RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[(2, 23)].split()[:4]).rstrip(",.;:")   # the 2:23 WEB opening (the predecessor's name kept)
# L: ported=the predecessor's created transliteration fixtures, re-pointed | Semitic words in Acts, sliced from RP:
#    the field's name at 1:19 (Akeldama) and the disciple's name at 9:36 (Tabitha)
AKEL = next(w for w in RP[(1, 19)].split() if cs.fold_greek(w).startswith("ακελδαμα")).rstrip(",.;·")
TABITHA = next(w for w in RP[(9, 36)].split() if cs.fold_greek(w).startswith("ταβ")).rstrip(",.;·")
TRANSLIT = ["Akeldama", "Tabitha", AKEL, TABITHA]
check("Semitic-word fixtures: WEB 1:19 carries Akeldama and WEB 9:36 Tabitha; RP 1:19 and 9:36 carry them in Greek "
      "letters, byte-true",
      "Akeldama" in WEB[(1, 19)] and "Tabitha" in WEB[(9, 36)] and collate(AKEL, RP[(1, 19)]) == "byte"
      and collate(TABITHA, RP[(9, 36)]) == "byte" and "[fn]" not in WEB118, [AKEL, TABITHA, WEB118])
# L: ported=the predecessor's device fixtures (its double-amen fixtures re-pointed to an armed family), re-pointed to
#    VISION, an armed Acts family: members and non-members, and its Greek formula sliced from RP; the same for
#    RESURRECTION_KERYGMA's first member
VIS_RX = cs.DEVICE_CLAIM_RX["VISION"][0]
DA = sorted(cs.DEVICE_PAIRS["VISION"])
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = VIS_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessor's name, kept for the ported vectors: here the en horamati
MG_OUT_GK = first3(RP[DA_OUT])
RK_RX = cs.DEVICE_CLAIM_RX["RESURRECTION_KERYGMA"][0]
_rkp = sorted(cs.DEVICE_PAIRS["RESURRECTION_KERYGMA"])[0]
_rkm = RK_RX.search(RP[_rkp])
RK_GK = RP[_rkp][_rkm.start():_rkm.end()]
RK_OUT_GK = first3(RP[(_rkp[0], _rkp[1] + 1)])
check("device fixtures: the outside verses are WEB verses outside VISION_PAIRS; the formula slices are byte-true to RP",
      all(p not in DA and p in WEB_VERSES for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not VIS_RX.search(MG_OUT_GK)
      and collate(RK_GK, RP[_rkp]) == "byte" and not RK_RX.search(RK_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK, RK_GK, RK_OUT_GK])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "74"   # P74, a papyrus of Acts

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Acts: the claim stays RED
    ("cs_puncta_web_4_20_red", ["web:Acts.4.20-Acts.4.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Acts.8.12-Acts.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad
    ("cs_puncta_web_1_20_bad", ["web:Acts.1.21-Acts.1.21 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Acts.4.5-Acts.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Acts.4.1-Acts.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Acts.4.2-Acts.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last WEB verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, WLAST[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last WEB verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, WLAST[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last SBLGNT verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, SLAST[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Acts.6.1-Acts.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, SLAST[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last WEB verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, WLAST[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Acts.7.1-Acts.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last WEB verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, WLAST[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last RP verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GLAST[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last SBLGNT verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, SLAST[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Acts.7.1-Acts.7.1"], None),
    # L: created (Acts) | each face's last verse where the faces differ (RP 19:41, SBLGNT 19:40 and 28:31) and the
    #    verses after the empty markers
    ("cs_edge_rp_19_last_ok", [xx("rp", 19, GLAST[19])], None),
    ("cs_edge_sbl_19_last_ok", [xx("sbl", 19, SLAST[19])], None),
    ("cs_edge_sbl_28_last_ok", [xx("sbl", 28, SLAST[28])], None),
    ("cs_edge_web_8_38_ok", ["web:Acts.8.38-Acts.8.38"], None),
    ("cs_edge_rp_15_35_ok", ["rp:Acts.15.35-Acts.15.35"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Acts.4.10-Acts.4.10 = rp:Acts.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Acts.4.10-Acts.4.10 = rp:Acts.4.9"], "dual-cite arithmetic wrong"),
    # L: ported=the predecessor's created sbl: and reverse dual forms
    ("cs_dual_sbl_ok", ["web:Acts.15.3-Acts.15.3 = sbl:Acts.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Acts.15.3-Acts.15.3 = sbl:Acts.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Acts.11.2-Acts.11.2 = web:Acts.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Acts.11.2-Acts.11.2 = web:Acts.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the Masoretic-text qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Acts.4.5-Acts.4.5 (RP 4:5)"], None),
    # L: ported=the predecessor's created qualifier vectors
    ("cs_sbl_qualifier_bad", ["web:Acts.4.5-Acts.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Acts.4.5-Acts.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Acts.4.5-Acts.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Acts.4.5-Acts.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GLAST[4] + 1)], "out of range for RP"),
    # L: ported=the predecessor's created sbl: vector | the last Acts chapter is 28
    ("cs_sbl_out_of_range", [xx("sbl", 28, SLAST[28] + 1)], "out of range for SBL"),
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, WLAST[3] + 1)], "out of range for WEB"),
    # L: ported=the predecessor's created guards | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Acts.%d.1" % (len(GLAST) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Acts.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Acts.10.1-%d" % (GLAST[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Acts.10.5-Acts.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Acts.1.1-Acts.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Acts.1.1-Acts.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=the predecessor's created denials | denials pass
    ("cs_small_letter_denied_ok", ["web:Acts.1.1-Acts.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Acts.1.1-Acts.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Acts.1.1-Acts.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Acts.1.1-Acts.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol, re-pointed to an Acts papyrus
    ("cs_papyrus_symbol", ["web:Acts.1.1-Acts.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:Acts.3.23-Acts.3.23 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:Acts.3.23-Acts.3.23 cf. NA28"], "cross-tradition material"),
    # L: ported=the predecessor's created vectors | the Septuagint (Swete is reference-only, OW-35), a majuscule number
    #    and symbol, a minuscule; the quotation refs re-pointed to Acts' Amos quotation (15:16-17)
    ("cs_lxx", ["web:Acts.15.16-Acts.15.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Acts.15.17-Acts.15.17 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Acts.13.3-Acts.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Acts.13.3-Acts.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Acts.13.3-Acts.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Acts.13.3-Acts.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessor's other-witness vectors (cs_p75, cs_p46, cs_p61, cs_bezae, cs_boernerianus, cs_marcion,
    #    cs_peshitta, cs_westcott), kept: each names a witness other than RP and SBLGNT
    ("cs_p75", ["web:Acts.1.1-Acts.1.1 per P75"], "cross-tradition material"),
    ("cs_p46", ["web:Acts.16.1-Acts.16.1 per P46"], "cross-tradition material"),
    ("cs_p61", ["rp:Acts.16.23-Acts.16.23 per P61"], "cross-tradition material"),
    ("cs_bezae", ["rp:Acts.4.9-Acts.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_boernerianus", ["rp:Acts.14.23-Acts.14.23 Boernerianus leaves a gap here"], "cross-tradition material"),
    ("cs_marcion", ["web:Acts.14.23-Acts.14.23 Marcion's text ends here"], "cross-tradition material"),
    ("cs_peshitta", ["web:Acts.1.1-Acts.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Acts.1.19-Acts.1.19 as Westcott and Hort print it"], "cross-tradition material"),
    # L: ported=the predecessor's four placement vectors (its closing passage after another verse, at the letter's end,
    #    in the Textus Receptus, and its chapter-form claim), re-pointed: claims about what other witnesses print at
    #    15:34, 28:29, 8:37 and 24:6b-8a
    ("cs_other_witnesses_15_34", ["rp:Acts.15.33-Acts.15.35 (some witnesses add 15:34 here)"], "cross-tradition material"),
    ("cs_alexandrian_28_29", ["web:Acts.28.28-Acts.28.30 (28:29 is omitted by the Alexandrian witnesses)"], "cross-tradition material"),
    ("cs_tr_8_37", ["web:Acts.8.36-Acts.8.38 (printed as 8:37 in the Textus Receptus)"], "cross-tradition material"),
    ("cs_western_24_6_8", ["web:Acts.24.6-Acts.24.8 the Western text's longer form of 24:6b-8a"], "cross-tradition material"),
    # L: created (Acts) | the names added to CROSS and the claims the brief names: an Acts papyrus, the Western text,
    #    Bezae's number, Laudianus, the Harclean margin, Boismard's edition, the eunuch's confession, the decree's
    #    golden-rule form, manuscripts in general
    ("cs_p74", ["rp:Acts.2.23-Acts.2.23 per P74"], "cross-tradition material"),
    ("cs_western_text", ["web:Acts.15.20-Acts.15.20 the Western text omits it"], "cross-tradition material"),
    ("cs_bezae_number", ["rp:Acts.15.29-Acts.15.29 omitted by 05"], "cross-tradition material"),
    ("cs_laudianus", ["rp:Acts.8.36-Acts.8.38 Laudianus prints the confession"], "cross-tradition material"),
    ("cs_harclean", ["web:Acts.15.29-Acts.15.29 per the Harclean margin"], "cross-tradition material"),
    ("cs_boismard", ["web:Acts.1.1-Acts.1.1 as Boismard and Lamouille print it"], "cross-tradition material"),
    ("cs_eunuch_confession", ["web:Acts.8.36-Acts.8.38 the eunuch's confession stands between these verses"], "cross-tradition material"),
    ("cs_golden_rule", ["rp:Acts.15.20-Acts.15.20 the decree with the golden rule"], "cross-tradition material"),
    ("cs_manuscripts", ["rp:Acts.28.29-Acts.28.29 some manuscripts lack it"], "cross-tradition material"),
    # L: created (Acts) | the dropped placement patterns no longer fire on Acts' own numbers and prose
    ("cs_16_26_annotation_ok", ["web:Acts.16.25-Acts.16.26 (the earthquake at 16:26)"], None),
    ("cs_end_of_letter_ok", ["rp:Acts.15.29-Acts.15.29 (placed at the end of the letter)"], None),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Acts.1.1-Acts.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Acts note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Acts.4.9-Acts.4.9 = web:Acts.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Acts.4.9-Acts.4.9 = web:Acts.4.9 (no ketiv/qere)"], None),  # fab
    # L: ported=the predecessor's created Hebrew-class vectors | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Acts.7.1-Acts.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Acts.7.1-Acts.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Acts.14.21-Acts.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessor's sbl-absent vectors, re-pointed to Acts' zones | SBLGNT prints no 19:41, 24:7 or 28:29,
    #    so an sbl: ref there is RED as a ref, a range end or start, a dual cite and a qualifier; rp: 24:7 is good (RP
    #    prints it from its separate file) and web: 24:7 is RED (WEB prints only an empty marker); web: and rp: 28:29
    #    and 19:41 are good (listed as zone refs when undisclosed)
    ("cs_24_7_sbl_red", ["sbl:Acts.24.7"], "SBLGNT prints no 24:7"),  # sbl-face fixture
    ("cs_24_7_sbl_xx_red", [xx("sbl", 24, 7)], "SBLGNT prints no 24:7"),
    ("cs_28_29_sbl_red", ["sbl:Acts.28.29"], "SBLGNT prints no 28:29"),  # sbl-face fixture
    ("cs_19_41_sbl_red", ["sbl:Acts.19.41"], "SBLGNT prints no 19:41"),  # sbl-face fixture
    ("cs_28_29_sbl_range_end_red", ["sbl:Acts.28.25-Acts.28.29"], "SBLGNT prints no 28:29"),
    ("cs_19_41_sbl_range_start_red", ["sbl:Acts.19.41-Acts.20.2"], "SBLGNT prints no 19:41"),  # sbl-face fixture
    ("cs_24_7_sbl_range_across_ok", ["sbl:Acts.24.6-Acts.24.8"], None),
    ("cs_24_7_web_red", ["web:Acts.24.7"], "out of range for WEB"),  # web-face fixture
    ("cs_24_7_rp_ok", ["rp:Acts.24.7"], None),
    ("cs_28_29_web_ok", ["web:Acts.28.29"], None),
    ("cs_28_29_dual_sbl_red", ["web:Acts.28.29-Acts.28.29 = sbl:Acts.28.29"], "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_28_29_dual_rp_ok", ["web:Acts.28.29-Acts.28.29 = rp:Acts.28.29"], None),
    ("cs_24_7_reverse_sbl_red", ["sbl:Acts.24.7 = web:Acts.24.7"], "SBLGNT prints no 24:7"),  # sbl-face fixture
    ("cs_28_29_sbl_qualifier_red", ["web:Acts.28.29-Acts.28.29 (SBL 28:29)"], "which SBLGNT does not print"),
    ("cs_28_29_rp_qualifier_ok", ["web:Acts.28.29-Acts.28.29 (RP 28:29)"], None),
    # L: created (Acts) | 19:41 against SBLGNT: its words close SBLGNT 19:40, so the dual cite and the (SBL n:m)
    #    qualifier of WEB 19:41 name 19:40 (acts_lib.sbl_ref) and naming 19:41 is RED; 24:7 against WEB and SBLGNT
    ("cs_19_41_dual_sbl_19_41_red", ["web:Acts.19.41-Acts.19.41 = sbl:Acts.19.41"], "dual-cite arithmetic wrong"),  # sbl-face fixture
    ("cs_19_41_dual_sbl_19_40_ok", ["web:Acts.19.41-Acts.19.41 = sbl:Acts.19.40"], None),
    ("cs_19_41_sbl_qualifier_ok", ["web:Acts.19.41-Acts.19.41 (SBL 19:40)"], None),
    ("cs_19_41_sbl_qualifier_red", ["web:Acts.19.41-Acts.19.41 (SBL 19:41)"], "Greek qualifier wrong"),
    ("cs_19_40_dual_sbl_ok", ["web:Acts.19.40-Acts.19.40 = sbl:Acts.19.40"], None),
    ("cs_24_7_dual_sbl_red", ["web:Acts.24.6-Acts.24.6 = sbl:Acts.24.7"], "dual-cite arithmetic wrong"),  # sbl-face fixture
    ("cs_24_7_rp_reverse_red", ["rp:Acts.24.7-Acts.24.7 = web:Acts.24.7"], "has no WEB verse"),  # web-face fixture
    ("cs_24_7_rp_web_qualifier_red", ["rp:Acts.24.7-Acts.24.7 (WEB 24:7)"], "WEB qualifier wrong"),
    # L: ported=the predecessor's created empty-marker vectors, re-pointed | 8:37 and 15:34 are WEB's empty footnote
    #    markers and no verse on any face: RED as a ref, a bare ref, a range start or end, a dual cite and a qualifier;
    #    a span across a marker is good
    ("cs_8_37_web_red", ["web:Acts.8.37"], "out of range for WEB"),  # empty-marker fixture
    ("cs_8_37_rp_red", ["rp:Acts.8.37"], "out of range for RP"),  # empty-marker fixture
    ("cs_8_37_sbl_red", ["sbl:Acts.8.37"], "out of range for SBL"),  # empty-marker fixture
    ("cs_15_34_web_red", ["web:Acts.15.34"], "out of range for WEB"),  # empty-marker fixture
    ("cs_15_34_rp_red", ["rp:Acts.15.34"], "out of range for RP"),  # empty-marker fixture
    ("cs_8_37_bare_red", ["Acts.8.37"], "non-Acts or malformed ref"),  # empty-marker fixture
    ("cs_8_37_range_end_red", ["web:Acts.8.30-Acts.8.37"], "range END out of range"),  # empty-marker fixture
    ("cs_8_37_range_start_red", ["web:Acts.8.37-Acts.8.38"], "out of range for WEB"),  # empty-marker fixture
    ("cs_8_36_38_span_ok", ["web:Acts.8.36-Acts.8.38"], None),
    ("cs_15_33_35_rp_span_ok", ["rp:Acts.15.33-Acts.15.35"], None),
    ("cs_8_37_dual_red", ["web:Acts.8.36-Acts.8.36 = rp:Acts.8.37"], "dual-cite arithmetic wrong"),  # empty-marker fixture
    ("cs_8_37_web_qualifier_red", ["rp:Acts.8.36-Acts.8.36 (WEB 8:37)"], "WEB qualifier wrong"),
    # L: ported=the predecessor's created zone vectors, re-pointed to Acts' zones | a bare zone ref is listed (WARN),
    #    never RED; 24:5 is not a zone; a range across the 24:6-8 zone is judged by its endpoints
    ("cs_zone_bare_web_24_6_warn", ["web:Acts.24.6"], None),
    ("cs_bare_web_24_5_ok", ["web:Acts.24.5"], None),
    ("cs_zone_bare_rp_19_41_warn", ["rp:Acts.19.41"], None),
    ("cs_zone_range_endpoints_ok", ["web:Acts.24.5-Acts.24.9"], None),
    ("cs_zone_bare_sbl_19_40_warn", ["sbl:Acts.19.40"], None),
    # L: ported=the predecessor's created transliteration vectors, re-pointed | Semitic words in Acts: Akeldama (1:19)
    #    and Tabitha (9:36), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_akeldama_ok", ["web:Acts.1.19-Acts.1.19 Akeldama (transliterated)"], None),
    ("cs_translit_tabitha_ok", ["web:Acts.9.36-Acts.9.36 Tabitha (transliterated)"], None),
    ("cs_translit_greek_akeldama_ok", ["rp:Acts.1.19-Acts.1.19 " + AKEL], None),
    ("cs_translit_greek_tabitha_ok", ["rp:Acts.9.36-Acts.9.36 " + TABITHA], None),
]
ZONE_WARN = [("cs_zone_bare_web_24_6_warn", True), ("cs_bare_web_24_5_ok", False), ("cs_zone_bare_rp_19_41_warn", True),
             ("cs_zone_range_endpoints_ok", False), ("cs_28_29_web_ok", True), ("cs_24_7_rp_ok", True),
             ("cs_28_29_dual_rp_ok", False), ("cs_28_29_rp_qualifier_ok", False), ("cs_no_zone_bare_web_4_5_ok", False),
             ("cs_zone_bare_sbl_19_40_warn", True), ("cs_24_7_sbl_range_across_ok", True), ("cs_8_36_38_span_ok", False),
             ("cs_19_41_dual_sbl_19_40_ok", False), ("cs_edge_rp_19_last_ok", True), ("cs_edge_sbl_19_last_ok", True)]
# L: ported=the predecessor's created dual loop over every chapter's last verse, re-pointed | the last WEB verse of each
#    chapter, paired with RP (right) and with SBLGNT at the previous WEB verse (wrong arithmetic, except in chapter 19,
#    where SBLGNT prints 19:41's words in its 19:40, so that pairing is right: acts_lib.sbl_ref)
for c in sorted(WLAST):
    last = WLAST[c]
    prev = max(p for p in WEB_VERSES if p < (c, last))
    right = sbl_ref(c, last) == prev
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Acts.%d.%d = rp:Acts.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_%s" % (c, "sbl_host_ok" if right else "bad"),
                       ["web:Acts.%d.%d = sbl:Acts.%d.%d" % ((c, last) + prev)],
                       None if right else "dual-cite arithmetic wrong"))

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
# L: ported=the predecessor's created prose-only vector, re-pointed | prose-only cross-tradition names are metadata and pass
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P74 and the Vulgate agree; the Western "
              "text and Codex Bezae expand the decree, some witnesses add the golden rule and some manuscripts print "
              "8:37; the LXX of Amos lies behind the quotation (Swete, reference-only)",
              "boundary_evidence_refs": ["rp:Acts.15.16"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: ported=the predecessor's created CROSS cases, re-pointed | a positive and a negative for each class of Acts' other
#    witnesses and claims
CROSS_CASES = [("per P46", "(RP 4:6)"), ("per P74", "per RP 74"), ("Codex Laudianus omits it", "the laud of the crowd"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 06", "at 1:06"),
               ("omitted by 08", "at 8:08"), ("Marcion's text", "a marching text"),
               ("Origen's commentary", "the origin of the commentary"), ("the Peshitta", "the parish"),
               ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"), ("per Swete", "a sweet wine"),
               ("the Western text", "the western sea"), ("the Alexandrian witnesses", "an Alexandrian by birth"),
               ("some witnesses add it", "some witnesses of the resurrection"),
               ("the eunuch's confession", "the eunuch's chariot"), ("the golden rule", "the golden calf"),
               ("as Boismard prints it", "as the board prints it"), ("the Harclean margin", "the harbor margin"),
               ("Irenaeus quotes it", "Iconium hears it"), ("Chrysostom's homily", "the chrysolite"),
               ("the TR reads", "the tree reads"), ("the Diatessaron", "Robinson-Pierpont"),
               ("the Freer manuscript", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
# L: created (Acts) | the predecessor's placement and chapter-form patterns are dropped: none of its forms fires here
check("CROSS: the predecessor's placement and chapter-form patterns are dropped (they fired on Acts' own numbers and prose)",
      not [s for s in ("the earthquake at 16:26", "after 15:33", "the fourteen-chapter form",
                       "placed at the end of the letter") if cs.CROSS.search(s)])
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Acts.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c, v in sorted(sp)]
         + ["Acts.%d.%d" % p for p in sorted(RP_VERSES)] + ["%d:%d" % p for p in sorted(RP_VERSES)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on an Acts verse text, an Acts.C.V ref or a bare C:V number (%d texts, %d refs)"
      % (len(_own), len(_refs)), not _hits, _hits[:5])
check("CROSS: no single Latin capital is a siglum",
      not [ch for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if cs.CROSS.search("per %s here" % ch)])
# L: ported=the predecessor's created regex list | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Acts.1.10"),
        ("VISION", VIS_RX, "an en horamati", "a non-en-horamati notice"),
        ("VISION Greek", VIS_RX, AMEN_GK, MG_OUT_GK),
        ("VISION English is no trigger", VIS_RX, AMEN_GK, "he saw in a vision"),
        ("RESURRECTION_KERYGMA Greek", RK_RX, RK_GK, RK_OUT_GK),
        ("RESURRECTION_KERYGMA English is no trigger", RK_RX, RK_GK, "God raised him up"),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Acts writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Acts.2.23", "web:Acts.2.23"),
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
# L: ported=the predecessor's created Semitic-word check | a Semitic word (Akeldama, Tabitha; in Greek letters, sliced
#    from RP) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT:
    check("Semitic word %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the predecessor's created alternate-text-file check, re-pointed | citation_sweep reads only Acts files: no
#    non-docstring string names another book's file or a .csv alternate text (RP's separate file for chapter 24 among
#    them: Acts_rp.txt already carries its merged 24:7), and the sweep uses no name for that file
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv) and never names RP's "
      "separate file",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)john|\.csv\b|_1cor|_dan|(?<![a-z])rom_|_rom\b", n.value) and id(n) not in _docs]
      and "RP_SEPARATE_FILE" not in {n.id for n in ast.walk(_tree) if isinstance(n, ast.Name)}
      and "RP_SEPARATE_FILE" not in {a.name for n in ast.walk(_tree) if isinstance(n, ast.ImportFrom) for a in n.names})

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Acts.2.23) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Acts.2.24) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's 1:19 vectors (from created 1:18 ones), re-pointed to 2:23 | each witness's words,
    #    each quote at each witness
    ("cs_2_23_rp_quote_at_sbl_red", "“%s” (sbl:Acts.2.23)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_2_23_sbl_quote_at_sbl_ok", "“%s” (sbl:Acts.2.23)" % SBL_Q, None),
    ("cs_2_23_sbl_quote_at_rp_red", "“%s” (rp:Acts.2.23)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Acts.2.23)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Acts.2.23)" % NOSIG_Q, None),
    # L: ported=the predecessor's created vector | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Acts.2.23)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created vectors | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Acts.2.23)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Acts.2.23)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Acts.2.23)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Acts has no second-language text and no note layer; the
    #    2:23 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Acts.2.23); then “%s” (rp:Acts.2.24)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Acts.2.23) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessor's created zone-quote vectors, re-pointed | 24:7 and 28:29: an sbl: binding cannot bind
#    (SBLGNT prints neither); an rp: binding binds to RP's text (24:7: the merged separate-file verse, also inside an
#    rp: range across 24:6-8). 19:41: SBLGNT's own form of the words binds to sbl: 19:40 at byte; RP's form reaches only
#    the skeleton tier there (RP opens the words with a capital and a comma after the participle and accents it acute;
#    SBLGNT prints them mid-verse, lower-case, without the comma, with a grave), so it is RED; an sbl: 19:41 binding
#    cannot bind. 1:10 and 1:13 (rp_sbl_differences): each witness's words bind to their own witness and fail the
#    other. The predecessor's two double-bracket vectors are disabled: no Acts witness prints a double bracket
#    (section 1). Akeldama and Tabitha in Greek; a WEB quote at 2:23
ZP_VECTORS = [
    ("cs_q_24_7_at_sbl_red", "“%s” (sbl:Acts.24.7)" % RP247, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_24_7_at_rp_ok", "“%s” (rp:Acts.24.7)" % RP247, None),
    ("cs_q_24_7_in_rp_range_ok", "“%s” (rp:Acts.24.6-Acts.24.8)" % RP247, None),
    ("cs_q_28_29_at_sbl_red", "“%s” (sbl:Acts.28.29)" % RP2829, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_28_29_at_rp_ok", "“%s” (rp:Acts.28.29)" % RP2829, None),
    ("cs_q_19_41_at_sbl_19_41_red", "“%s” (sbl:Acts.19.41)" % SBL1941, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_19_41_sbl_words_at_sbl_19_40_ok", "“%s” (sbl:Acts.19.40)" % SBL1941, None),
    ("cs_q_19_41_rp_words_at_sbl_19_40_red", "“%s” (sbl:Acts.19.40)" % RP1941, "tier skeleton"),
    ("cs_q_19_41_rp_words_at_rp_ok", "“%s” (rp:Acts.19.41)" % RP1941, None),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Acts.1.10)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Acts.1.10)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Acts.1.10)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Acts.1.10)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Acts.1.13)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Acts.1.13)" % SBLD2, "tier skeleton"),
    ("cs_q_akeldama_ok", "the name “%s” (rp:Acts.1.19)" % AKEL, None),
    ("cs_q_tabitha_ok", "the name “%s” (rp:Acts.9.36)" % TABITHA, None),
    ("cs_q_web_2_23_ok", "“%s” (web:Acts.2.23)" % WEB118, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no zone or differing-verse quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_")], rep["sbl_sigla_stripped"])
_gq = list(cs.GREEK_QUOTE.finditer(chr(0x27e6) + RP247 + chr(0x27e7)))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Acts witness prints one)",
      _gq and not any(chr(0x27e6) in m.group(0) or chr(0x27e7) in m.group(0) for m in _gq)
      and not cs.GREEK_QUOTE.search(chr(0x27e6) + chr(0x27e7)))
check("SBLGNT prints no 19:41, 24:7 or 28:29, so no SBLGNT critical sign or quote can stand there",
      not any(p in SBL for p in set(SBL_ABSENT) | set(SBL_RENUMBERED)))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Acts.1.5-Acts.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Acts.8.10 (the predecessor's ref, numerals kept; 8:10 exists in Acts)
    ("cs_puncta_denied_true_ok", ["rp:Acts.8.10-Acts.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Acts.8.1-Acts.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Acts has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Acts.2.9-Acts.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Acts.1.2-Acts.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Acts.8.1-Acts.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Acts.8.10-Acts.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Acts.8.1-Acts.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Acts.8.1-Acts.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Acts.8.1-Acts.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Acts.8.1-Acts.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Acts.8.1-Acts.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Acts.5.2-Acts.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Acts.5.2-Acts.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:Acts.8.1-Acts.8.13 (puncta extraordinaria at 8:10 and 8:11, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Acts.8.1-Acts.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Acts.8.1-Acts.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Acts.8.1-Acts.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Acts.8.1-Acts.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Acts.8.1-Acts.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Acts.8.1-Acts.8.13 puncta extraordinaria (Acts.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Acts.8.1-Acts.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Acts.8.10-Acts.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Acts.8.1-Acts.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Acts.8.1-Acts.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Acts.8.1-Acts.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Acts.8.1-Acts.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:11, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Acts witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Acts.3.12-Acts.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Acts witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Acts.3.2-Acts.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Acts.2.23). Later, “%s” (rp:Acts.2.24)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Acts.2.23. Its next verse reads “%s” (rp:Acts.2.25)." % RP19, "bound to rp:Acts.2.25"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Acts.2.23), “%s” (rp:Acts.2.24)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Acts.2.23)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "acts_device_inventory.json").read_text(encoding="utf-8"))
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
# L: ported=the predecessor's check of its closing-passage hits key, re-pointed | Acts' zone record is zone_hits (and
#    rp_separate_file_hits): no *_PAIRS key; every zone hit lies in its kind's zone verses and in its family's pairs;
#    no armed family has a zone hit or a separate-file hit
_ZK = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs", "sbl_renumbered")
check("zone_hits and rp_separate_file_hits are no *_PAIRS key; every zone hit lies in its kind's zone verses and in its "
      "family's pairs; no armed family has a zone hit or a separate-file hit",
      "zone_hits" not in cs.PAIRSETS and "rp_separate_file_hits" not in cs.PAIRSETS
      and all({tuple(int(x) for x in r.split(".")[1:]) for r in v["rp"][kz]} <= _OZ[kz] & _pairs(f + "_PAIRS")
              for f, v in CSC["zone_hits"].items() for kz in _ZK)
      and not any(CSC["zone_hits"][f]["rp"][kz] for f in cs.DEVICE_CLAIM_FAMILIES for kz in _ZK)
      and not any(CSC["rp_separate_file_hits"][f] for f in cs.DEVICE_CLAIM_FAMILIES))
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker, frame and double-amen keys, and every key the inventory lists as absent in Acts, "
      "are absent from the inventory and from the sweep",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS"))
      and not any(k in CSC or k in cs.PAIRSETS for k in CSC["consumer_keys_absent_in_acts"]))
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, none with a pair "
      "at a zone verse or SBLGNT's host verse (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES)
      and all(EV[f]["closed_formula_clean"] and not EV[f]["zone_pairs"] and not _pairs(f + "_PAIRS") & (ZONE | _OZ_HOSTS)
              for f in cs.DEVICE_CLAIM_FAMILIES), cs.DEVICE_CLAIM_FAMILIES)
check("the double-amen arm and the predecessor's claim arms are removed (no Acts instance)",
      not hasattr(cs, "DOUBLE_AMEN") and "DOUBLE_AMEN" not in cs.DEVICE_CLAIM_RX
      and not set(cs.DEVICE_CLAIM_RX) & {k[:-len("_PAIRS")] for k in CSC["consumer_keys_absent_in_acts"]
                                         if k.endswith("_PAIRS")})
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "acts_device_inventory.json").resolve())
check("every armed trigger is built from the inventory's own member patterns, none of which carries a constraint",
      all(INV["formulae"][m]["constraints"] is None for f in cs.DEVICE_CLAIM_FAMILIES for m in CSC["family_members"][f]))
# L: ported=the predecessor's created trigger check | each armed trigger measured against the witnesses: its RP and
#    SBLGNT verses equal the family's pairs, and WEB (English) carries none
for fam in cs.DEVICE_CLAIM_FAMILIES:
    rx_ = cs.DEVICE_CLAIM_RX[fam][0]
    hit = {n: {p for p, t in s.items() if rx_.search(t)} for n, s in (("rp", RP), ("sbl", SBL), ("web", WEB))}
    check("%s trigger: RP %d and SBLGNT %d verses == %s_PAIRS (%d); WEB %d"
          % (fam, len(hit["rp"]), len(hit["sbl"]), fam, len(cs.DEVICE_PAIRS[fam]), len(hit["web"])),
          hit["rp"] == hit["sbl"] == set(cs.DEVICE_PAIRS[fam]) and not hit["web"], {n: sorted(v)[:5] for n, v in hit.items()})
_AA = cs.FoldRx(r"(?<!\w)αμην\W+αμην(?!\w)")
_PD = cs.FoldRx(r"(?<!\w)περι\W+δε(?!\w)")
_PD_SITES = sorted({p for s in (RP, SBL) for p, t in s.items() if _PD.search(t)})
check("the double amen stands in 0 RP and 0 SBLGNT verses of Acts; the topic marker peri de stands only at 21:25 (in "
      "RP), and no arm is keyed on it",
      not [p for s in (RP, SBL) for p, t in s.items() if _AA.search(t)] and _PD_SITES == [(21, 25)]
      and bool(_PD.search(RP[(21, 25)])), _PD_SITES)
_pdm = _PD.search(RP[(21, 25)])
PERI_DE_GK = RP[(21, 25)][_pdm.start():_pdm.end()]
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
    # L: ported=cal_onset_10_4_ok | a unit opening at a en horamati: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Acts.{id}-Acts.{id}"), "boundary_rationale": F("the onset is the en horamati at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Acts.{od}-Acts.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Acts.{o3d}-Acts.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Acts.{id}-Acts.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Acts.{i2d}-Acts.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after an en horamati
    ("cal_after_member_onset_ok", {"span": F("Acts.{o2d}-Acts.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a en horamati")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the en horamati at {o} opens the unit", "claims a en horamati at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Acts.{od} is a en horamati", "claims a en horamati at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "en horamati at {i}, {i2} and {o2}", "claims a en horamati at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a en horamati", "claims a en horamati at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a en horamati, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-en-horamati saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the en horamati at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the en horamati at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the letter's structural en-horamati test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Acts.{od}-Acts.{od} (en horamati; single-witness)", "claims a en horamati at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Acts.{od}-Acts.{id} (en horamati at {o})", "claims a en horamati at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Acts.{od}-Acts.{od} (disclosure: not a en horamati (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Acts.{i2d}-Acts.{i2d} (en horamati; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Acts.{od}-Acts.{id} (en horamati; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Acts.{od}-Acts.{od} (en horamati; single-witness)", "claims a en horamati at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside VISION_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Acts.{id}) is the en horamati at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a en horamati at {o}") % AMEN_GK},
     F("claims a en horamati at {o}")),
    FR("cal_amen_amen_inside_ok", "en-horamati at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "en-horamati at {o2} opens the discourse", "claims a en horamati at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm; re-pointed to 21:25,
    #    the one Acts verse where the words stand (section 7 measures it)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 21:25 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Acts.21.25-Acts.21.25 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | restored for Acts: the predecessor disabled it (the words stood in no verse of its
    #    book); in Acts they stand at 21:25, so the Greek, sliced from RP, is claimed there as a topic marker and meets no
    #    arm (its quote binds at byte). The predecessor's created double-amen pair is kept: an English double-amen claim
    #    meets no arm (0 / 0 in Acts), at a VISION member and outside it
    ("dev_peri_de_greek_ok", {"boundary_rationale": "“%s” (rp:Acts.21.25) is a topic marker opening the unit" % PERI_DE_GK}, None),
    # L: created (Acts) | RESURRECTION_KERYGMA, the second armed family: its Greek formula (sliced from RP at the
    #    family's first member) claimed at that member passes and at the next verse is RED, in prose and in a ref; an
    #    English claim meets no arm (the arm reads only the inventory's Greek patterns, never an English word)
    ("dev_rk_greek_inside_ok", {"boundary_rationale": "the formula %s at %d:%d opens the proof (rp:Acts.%d.%d)"
                                % ((RK_GK,) + _rkp + _rkp)}, None),
    ("dev_rk_greek_outside_bad", {"boundary_rationale": "the formula %s at %d:%d opens the unit" % (RK_GK, _rkp[0], _rkp[1] + 1)},
     "claims a resurrection-kerygma formula at %d:%d" % (_rkp[0], _rkp[1] + 1)),
    ("dev_rk_ref_inside_ok", {"boundary_evidence_refs": ["rp:Acts.%d.%d-Acts.%d.%d (%s; single-witness)" % (_rkp + _rkp + (RK_GK,))]},
     None),
    ("dev_rk_ref_outside_bad", {"boundary_evidence_refs": ["rp:Acts.%d.%d-Acts.%d.%d (%s; single-witness)"
                                                           % ((_rkp[0], _rkp[1] + 1) * 2 + (RK_GK,))]},
     "not a RESURRECTION_KERYGMA_PAIRS verse"),
    ("dev_rk_english_no_arm_ok", {"boundary_rationale": "the resurrection-kerygma formula at %d:%d (God raised him up)"
                                  % (_rkp[0], _rkp[1] + 1)}, None),
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Acts.{id}-Acts.{id} (double amen; single-witness)")]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a en-horamati onset", "claims a en horamati at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the en horamati ({o}) opens the unit", "claims a en horamati at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a en horamati"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the en horamati at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the en horamati at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a en horamati would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the en horamati ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a en horamati at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the en horamati at {o} opens no new saying", "claims a en horamati at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the en horamati at {o} but none of the other sayings", "claims a en horamati at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the en horamati at {o} is missing its second word",
       "claims a en horamati at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a en horamati at {o} would be expected, though none stands",
       "claims a en horamati at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a en horamati stands at {o} but none stands at {o3}", "claims a en horamati at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the en horamati at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every WEB verse of the book (re-pointed: the explicit
#    WEB_VERSES set, never 1..a per-chapter number, which would open rows at the empty markers 8:37, 15:34 and 24:7)
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Acts.%d.%d-Acts.%d.%d" % (c, v, c, v)}, None) for c, v in sorted(WEB_VERSES)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == len(WEB_VERSES) == 1004
      and not [p for p in rep["problems"] if p.startswith("dev_onset_")],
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
                if p in WEB_VERSES and p not in cs.DEVICE_PAIRS[fam])   # T1: a WEB verse, never 1..a per-chapter number
    ARM_ROWS.append(("arm_%s_member_ok" % fam.lower(),
                     "“%s” is the formula at %d:%d (rp:Acts.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Acts.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Acts.2.23-Acts.2.23 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Acts.2.23-Acts.2.23 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Acts.2.23-Acts.2.23 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Acts.2.22-Acts.2.24 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Acts.2.23-Acts.2.23 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Acts.2.23-Acts.2.23 (cf. rp:Acts.2.24) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Acts.2.23-Acts.2.23 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Acts.2.23)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Acts.2.23)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Acts.2.23)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Acts.2.23)" % RP_Q, None),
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
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Acts (chapter 9 has 43 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | re-pointed: the predecessor's range 11.17-34 runs past Acts 11 (30
    #    verses), so the span is 11.17-30
    ("reg_e5_former_two_words_span", {"device_notes": "the former single 11.17-30 span"}, "author_wave_register_s1_05"),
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
#    against a Hebrew text; Acts has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Acts_web_clean.txt at run time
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Acts.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Acts.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Acts.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # 8:37, 15:34 and 24:7 are footnote keys with no WEB verse
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Acts.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Acts.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Acts.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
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
