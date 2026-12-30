#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Luke arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from Romans' _test_tools_rom.py (Romans had it from John's) by _adapt_tools_luke.py with the extra spec of lane T1
(luke_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's number; every
vector carries an 'L:' comment naming its source vector id ('ported', re-pointed to Luke text where it quoted Greek or
cited a predecessor ref) or saying 'created' (written for this port). The check_marks and normalizer parts are deferred
to the marks lane (DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (1150 web:, 1150 rp:, 1149 sbl:, luke_lib's explicit
   verse sets, never a walk to a chapter's last verse number), the zone predicates are true exactly at the zone verses
   that space prints (23:17 on web: and rp:; none on sbl:, which lacks 23:17), the crosswalk moves no verse and is None
   outside the book and at 17:36, and 17:36 (WEB's empty footnote marker) is in no space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Luke has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible book is
   its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from Luke_rp.txt or
   Luke_sbl.txt and every WEB form from Luke_web_clean.txt at run time, never typed.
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
from luke_lib import (GREEK_LAST_VERSE, GREEK_VERSES, LAST_VERSE, SBL_ABSENT, SIGLA, SQUARE_BRACKETS,  # noqa: E402
                     VERSES, WEB_EMPTY, collate, greek_to_web, load_pmarks, load_web_clean, sbl_prints, web_to_greek)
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


RP, SBL = tsv("Luke_rp.txt"), tsv("Luke_sbl.txt")
WEB = load_web_clean()   # Luke_web_clean.txt, '[fn]' markers kept; the empty 17:36 marker opens no verse
# each chapter's last verse NUMBER, read from the explicit verse sets (chapter 17 ends at 37 with 36 verses)
_LAST = {c: max(v for cc, v in VERSES if cc == c) for c in sorted({c for c, _ in VERSES})}
_GLAST = {c: max(v for cc, v in GREEK_VERSES if cc == c) for c in sorted({c for c, _ in GREEK_VERSES})}

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: the spaces are luke_lib's explicit verse sets (VERSES,
#    GREEK_VERSES, and GREEK_VERSES less the verse SBLGNT does not print), never a walk to a chapter's last verse number,
#    and the zone predicates are true exactly at the Luke zone verses each space prints (luke_lib SBL_ABSENT | WEB_EMPTY,
#    equal to the offset map's zones)
ZONE = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)
SPACES = {"web": VERSES, "rp": GREEK_VERSES, "sbl": frozenset(p for p in GREEK_VERSES if sbl_prints(*p))}
WANT = {"web": 1150, "rp": 1150, "sbl": 1149}
for kind, space in SPACES.items():
    verses = sorted(space)
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    nch = len({c for c, _ in verses})
    check("%s: %d verses in %d chapters, no verse moved, 17:36 not a verse, 23:17 a verse iff the face prints it, the "
          "zone predicate true exactly at its %d zone verses" % (kind, len(verses), nch, len(zoned)),
          len(verses) == WANT[kind] and nch == 24 and not moved and zoned == ZONE & set(verses)
          and (17, 36) not in verses and ((23, 17) in verses) == (kind != "sbl"),
          [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
check("citation_sweep's FACE_VERSES are these three sets (T1 logic change: its range guards read them)",
      cs.FACE_VERSES == SPACES)
check("chapter edges: chapter 17's last verse number is 37 and it holds 36 verses; every other chapter's last number is "
      "its count; _LAST and _GLAST equal luke_lib's last-number tables",
      _LAST[17] == 37 and len([p for p in VERSES if p[0] == 17]) == 36
      and all(len([p for p in VERSES if p[0] == c]) == _LAST[c] for c in _LAST if c != 17)
      and _LAST == dict(LAST_VERSE) and _GLAST == dict(GREEK_LAST_VERSE), [_LAST.get(17), len(_LAST)])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
check("zone predicates: true on the pair of each zone kind (absent_in_sbl 23:17, web_empty_marker 17:36), false on "
      "pairs outside (23:16, 23:18, 17:35, 17:37), for each predicate",
      all(f([p]) for f in _PREDS for p in ((23, 17), (17, 36)))
      and not any(f([p]) for f in _PREDS for p in ((23, 16), (23, 18), (17, 35), (17, 37))))
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {tuple(int(x) for x in z["ref"].split(".")[1:]) for z in OMAP["zones"]}
check("offset map: 2 zones (1 absent_in_sbl, 1 web_empty_marker), offset 0 in each, equal to SBL_ABSENT | WEB_EMPTY; "
      "zero offset throughout and identity_throughout false",
      len(OMAP["zones"]) == 2 and sorted(z["kind"] for z in OMAP["zones"]) == ["absent_in_sbl", "web_empty_marker"]
      and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ABSENT is 23:17 alone; WEB_EMPTY is 17:36 alone",
      set(SBL_ABSENT) == {(23, 17)} and set(WEB_EMPTY) == {(17, 36)})
outside = [(max(_LAST) + 1, 1), (1, 0), (1, _LAST[1] + 1), (24, _LAST[24] + 1), (17, 36), (17, _LAST[17] + 1)]
check("crosswalk is range-guarded: None outside the book, at 17:36 (WEB's empty marker) and past chapter 17's last "
      "number; sbl_prints false there and at 23:17, which WEB and RP map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and not any(sbl_prints(*p) for p in SBL_ABSENT) and all(web_to_greek(*p) == p for p in SBL_ABSENT))
check("witness facts: RP 1150 and SBLGNT 1149 verses, SBLGNT = RP less 23:17, RP keys = WEB keys, 0 Hebrew letters",
      len(RP) == 1150 and len(SBL) == 1149 and set(SBL) == set(RP) - set(SBL_ABSENT) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
check("double brackets: none in any Luke witness (the predecessor's bracketed passage has no instance here)",
      not any("⟦" in t or "⟧" in t for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_SQ = sorted(p for p, t in SBL.items() if any(b in t for b in SQUARE_BRACKETS))
check("square brackets: SBLGNT brackets words at exactly 22:19, 22:20, 24:40, 24:51 and 24:52; RP carries none",
      _SQ == [(22, 19), (22, 20), (24, 40), (24, 51), (24, 52)]
      and not any(b in t for b in SQUARE_BRACKETS for t in RP.values()), _SQ)
_PM = load_pmarks()
check("pmarks: 46 WEB footnote verse keys, one of them the empty 17:36 marker",
      len(_PM["web_footnote_verses"]) == 46 and "Luke.17.36" in _PM["web_footnote_verses"])


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse Luke lacks."""
    return "%s:Luke.%d.%d-Luke.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessor's 1:19 fixtures (its created 1:18 ones), re-pointed to 1:7,
#    a verse in rp_sbl_differences and the first Luke verse whose sliced forms give every tier the vectors need: RP
#    and SBLGNT differ there, and SBLGNT marks the reading with critical signs
RP118, SBL118 = RP[(1, 7)], SBL[(1, 7)]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 1:7
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 1:7 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 1:7 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(1, 8)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # re-pointed: the longest word's root (a short word, as the second at the predecessor's 1:19, would leave
#    two letters, below a Greek run's three, and no run would be judged)
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the predecessor's zone fixtures, re-pointed | RP 23:17 (SBLGNT prints none), and two verses where RP and
#    SBLGNT differ (1:14, 11:2: rp_sbl_differences), each witness's opening words
RP2317 = first3(RP[(23, 17)])
DIFF_A, DIFF_B = (1, 14), (11, 2)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}
check("23:17 and differing-verse fixtures: tiers as the vectors need; 1:7, 1:14 and 11:2 are rp_sbl_differences verses",
      [collate(RP2317, RP[(23, 17)]), collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]), collate(SBLD, SBL[DIFF_A]),
       collate(SBLD, RP[DIFF_A]), collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and {DIFF_A, DIFF_B, (1, 7)} <= _DIFFS and (23, 17) not in SBL, [RP2317, RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[(1, 7)].split()[:4]).rstrip(",.;:")   # the 1:7 WEB opening (the predecessor's name kept)
# L: ported=the predecessor's transliteration fixtures, re-pointed | Semitic words in Luke, sliced from RP: sikera (1:15),
#    mamona (16:9), Beelzeboul (11:15) and amen (4:24); WEB renders the first three strong drink, mammon and Beelzebul
_PUNCT = ",.;:··"


def _word(p, stem):
    return next(w for w in RP[p].split() if cs.fold_greek(w).startswith(stem)).rstrip(_PUNCT)


SIKERA, MAMONA, BEELZ, AMEN_W = (_word((1, 15), "σικερα"), _word((16, 9), "μαμων"), _word((11, 15), "βεελζεβουλ"),
                                 _word((4, 24), "αμην"))
TRANSLIT = ["sikera", "mammon", "Beelzebul", "amen", SIKERA, MAMONA, BEELZ, AMEN_W]
check("Semitic-word fixtures: WEB 1:15, 16:9 and 11:15 carry strong drink, mammon and Beelzebul; RP carries sikera, "
      "mamona, Beelzeboul and amen in Greek letters, byte-true",
      "strong drink" in WEB[(1, 15)] and "mammon" in WEB[(16, 9)] and "Beelzebul" in WEB[(11, 15)]
      and [collate(w, RP[p]) for w, p in ((SIKERA, (1, 15)), (MAMONA, (16, 9)), (BEELZ, (11, 15)), (AMEN_W, (4, 24)))]
      == ["byte"] * 4 and "[fn]" not in WEB118, [SIKERA, MAMONA, BEELZ, AMEN_W, WEB118])
# L: ported=the predecessor's ME_GENOITO fixtures (its double-amen ones), re-pointed to AMEN_LEGO (an armed Luke family):
#    members and non-members, and its Greek formula sliced from RP
MG_RX = cs.DEVICE_CLAIM_RX["AMEN_LEGO"][0]
DA = sorted(cs.DEVICE_PAIRS["AMEN_LEGO"])
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessor's name, kept for the ported vectors: here the amen lego
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside AMEN_LEGO_PAIRS; the formula slice is byte-true to RP",
      all(p not in DA and p in VERSES for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not MG_RX.search(MG_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK])
# L: created | the predecessor's me genoito formula, standing once in Luke (20:16) as ordinary speech, sliced from RP
_MG = cs.FoldRx(r"(?<!\w)μη\W+γενοιτο(?!\w)")
_m2016 = _MG.search(RP[(20, 16)])
MG2016 = RP[(20, 16)][_m2016.start():_m2016.end()]
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "75"   # P75, a papyrus of Luke

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Romans: the claim stays RED
    ("cs_puncta_web_4_20_red", ["web:Luke.4.20-Luke.4.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Luke.8.12-Luke.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad
    ("cs_puncta_web_1_20_bad", ["web:Luke.1.9-Luke.1.9 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Luke.4.5-Luke.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Luke.4.1-Luke.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Luke.4.2-Luke.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, _LAST[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, _LAST[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, _GLAST[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Luke.6.1-Luke.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, _GLAST[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, _LAST[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Luke.7.1-Luke.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, _LAST[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, _GLAST[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, _GLAST[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Luke.7.1-Luke.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Luke.4.10-Luke.4.10 = rp:Luke.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Luke.4.10-Luke.4.10 = rp:Luke.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:Luke.15.3-Luke.15.3 = sbl:Luke.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Luke.15.3-Luke.15.3 = sbl:Luke.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Luke.11.2-Luke.11.2 = web:Luke.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Luke.11.2-Luke.11.2 = web:Luke.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the MT qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Luke.4.5-Luke.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:Luke.4.5-Luke.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Luke.4.5-Luke.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Luke.4.5-Luke.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Luke.4.5-Luke.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, _GLAST[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 24, _GLAST[24] + 1)], "out of range for SBL"),   # the last Luke chapter is 24
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, _LAST[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Luke.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Luke.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Luke.10.1-%d" % (_GLAST[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Luke.10.5-Luke.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Luke.1.1-Luke.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Luke.1.1-Luke.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:Luke.1.1-Luke.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Luke.1.1-Luke.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Luke.1.1-Luke.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Luke.1.1-Luke.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Luke.1.1-Luke.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:Luke.3.23-Luke.3.23 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:Luke.3.23-Luke.3.23 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:Luke.10.16-Luke.10.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Luke.15.12-Luke.15.12 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Luke.13.3-Luke.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Luke.13.3-Luke.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Luke.13.3-Luke.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Luke.13.3-Luke.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessor's created other-witness vectors (cs_p75, cs_bezae, cs_family_13, cs_peshitta,
    # L: ported=the predecessor's other-witness vectors (cs_p75, cs_p46, cs_p61, cs_bezae, cs_boernerianus, cs_marcion,
    #    cs_peshitta, cs_westcott): papyri, uncials, Marcion, a version and an edition stay cross-tradition in Luke
    ("cs_p75", ["web:Luke.1.1-Luke.1.1 per P75"], "cross-tradition material"),
    ("cs_p46", ["web:Luke.16.1-Luke.16.1 per P46"], "cross-tradition material"),
    ("cs_p61", ["rp:Luke.16.23-Luke.16.23 per P61"], "cross-tradition material"),
    ("cs_bezae", ["rp:Luke.4.9-Luke.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_boernerianus", ["rp:Luke.14.23-Luke.14.23 Boernerianus leaves a gap here"], "cross-tradition material"),
    ("cs_marcion", ["web:Luke.14.23-Luke.14.23 Marcion's text ends here"], "cross-tradition material"),
    ("cs_peshitta", ["web:Luke.1.1-Luke.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Luke.1.7-Luke.1.7 as Westcott and Hort print it"], "cross-tradition material"),
    # L: ported=the predecessor's four placement vectors, now negatives: their patterns are dropped (T1 logic change),
    #    and the same words at Luke refs pass
    ("cs_after_16_23_ok", ["rp:Luke.16.24-Luke.16.24 (the scene turns after 16:23)"], None),
    ("cs_range_16_25_27_ok", ["web:Luke.16.25-Luke.16.27"], None),
    ("cs_end_of_letter_ok", ["web:Luke.24.53-Luke.24.53 placed at the end of the book"], None),
    ("cs_fourteen_chapter_ok", ["web:Luke.14.23-Luke.14.23 the fourteen-chapter stretch ends here"], None),
    # L: created | Luke's other witnesses: a Luke papyrus, Zacynthius, a Gregory-Aland number, the Western text and its
    #    non-interpolations, manuscripts as a class, a father, and the reading that gives the Magnificat to Elizabeth;
    #    a claim about RP or SBLGNT at the same verses is the book's own evidence and passes
    ("cs_p4", ["web:Luke.3.23-Luke.3.23 per P4"], "cross-tradition material"),
    ("cs_zacynthius", ["rp:Luke.1.1-Luke.1.1 Zacynthius reads otherwise"], "cross-tradition material"),
    ("cs_ga_0171", ["rp:Luke.22.44-Luke.22.44 per 0171"], "cross-tradition material"),
    ("cs_western_text", ["rp:Luke.22.19-Luke.22.20 (the Western text is shorter here)"], "cross-tradition material"),
    ("cs_non_interpolation", ["sbl:Luke.24.12-Luke.24.12 (a Western non-interpolation)"], "cross-tradition material"),
    ("cs_some_manuscripts", ["web:Luke.22.43-Luke.22.44 (some manuscripts lack these verses)"], "cross-tradition material"),
    ("cs_later_copies", ["web:Luke.23.34-Luke.23.34 (later copies differ)"], "cross-tradition material"),
    ("cs_tertullian", ["web:Luke.3.22-Luke.3.22 as Tertullian cites it"], "cross-tradition material"),
    ("cs_elizabeth_reading", ["web:Luke.1.46-Luke.1.46 (reads Elizabeth for Mary)"], "cross-tradition material"),
    ("cs_own_witnesses_22_43_ok", ["sbl:Luke.22.43-Luke.22.44 (RP and SBLGNT both print 22:43-44)"], None),
    ("cs_own_witness_23_34_ok", ["rp:Luke.23.34-Luke.23.34 (Byzantine Textform)"], None),
    # L: created | a refs entry naming another book is a non-Luke ref (RED); in prose such a token is metadata
    ("cs_cross_book_ref_red", ["web:Mark.4.2"], "non-Luke or malformed ref"),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Luke.1.1-Luke.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Luke note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Luke.4.9-Luke.4.9 = web:Luke.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Luke.4.9-Luke.4.9 = web:Luke.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Luke.7.1-Luke.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Luke.7.1-Luke.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Luke.14.21-Luke.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessor's sbl-absent vectors (its 14:24 ones), re-pointed to 23:17 | SBLGNT prints no 23:17, so an
    #    sbl: ref there is RED as a ref, a range end or start, a dual cite and a qualifier; web: and rp: 23:17 are good
    #    (listed as zone refs when undisclosed); an sbl: range across 23:17 is good
    ("cs_23_17_sbl_red", ["sbl:Luke.23.17"], "SBLGNT prints no 23:17"),  # sbl-face fixture
    ("cs_23_17_sbl_xx_red", [xx("sbl", 23, 17)], "SBLGNT prints no 23:17"),
    ("cs_23_17_sbl_range_end_red", ["sbl:Luke.23.13-Luke.23.17"], "SBLGNT prints no 23:17"),  # sbl-face fixture
    ("cs_23_17_sbl_range_start_red", ["sbl:Luke.23.17-Luke.23.20"], "SBLGNT prints no 23:17"),  # sbl-face fixture
    ("cs_23_17_sbl_range_across_ok", ["sbl:Luke.23.16-Luke.23.18"], None),
    ("cs_23_17_web_ok", ["web:Luke.23.17"], None),
    ("cs_23_17_rp_ok", ["rp:Luke.23.17"], None),
    ("cs_23_17_dual_sbl_red", ["web:Luke.23.17-Luke.23.17 = sbl:Luke.23.17"], "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_23_17_dual_rp_ok", ["web:Luke.23.17-Luke.23.17 = rp:Luke.23.17"], None),
    ("cs_23_17_reverse_sbl_red", ["sbl:Luke.23.17 = web:Luke.23.17"], "SBLGNT prints no 23:17"),  # sbl-face fixture
    ("cs_23_17_sbl_qualifier_red", ["web:Luke.23.17-Luke.23.17 (SBL 23:17)"], "which SBLGNT does not print"),
    ("cs_23_17_rp_qualifier_ok", ["web:Luke.23.17-Luke.23.17 (RP 23:17)"], None),
    # L: ported=the predecessor's WEB-empty-marker vectors (its 16:25 ones), re-pointed to 17:36 | 17:36 is WEB's empty
    #    footnote marker and no verse on any face, though chapter 17 runs to 37: a ref to it, a range starting or ending at
    #    it, a dual cite to it and a qualifier naming it are RED; 17:38 is past the chapter; a range across 17:36 is good
    ("cs_17_36_web_red", ["web:Luke.17.36"], "out of range for WEB"),
    ("cs_17_36_rp_red", ["rp:Luke.17.36"], "out of range for RP"),
    ("cs_17_36_sbl_red", ["sbl:Luke.17.36"], "out of range for SBL"),
    ("cs_17_38_web_red", ["web:Luke.17.38"], "out of range for WEB"),
    ("cs_17_36_bare_red", ["Luke.17.36"], "non-Luke or malformed ref"),
    ("cs_17_36_range_end_red", ["web:Luke.17.30-Luke.17.36"], "range END out of range"),
    ("cs_17_36_range_start_red", ["web:Luke.17.36-Luke.17.37"], "out of range for WEB"),
    ("cs_17_36_range_across_ok", ["web:Luke.17.35-Luke.17.37"], None),
    ("cs_17_36_dual_red", ["web:Luke.17.35-Luke.17.35 = rp:Luke.17.36"], "dual-cite arithmetic wrong"),
    ("cs_17_36_web_qualifier_red", ["rp:Luke.17.35-Luke.17.35 (WEB 17:36)"], "WEB qualifier wrong"),
    # L: ported=the predecessor's zone vectors, re-pointed to 23:17 | a zone ref, or a range starting or ending at it, is
    #    listed (WARN), never RED; 23:16 is not a zone; a range across 23:17 is judged by its endpoints
    ("cs_zone_web_23_16_17_warn", ["web:Luke.23.16-Luke.23.17"], None),
    ("cs_bare_web_23_16_ok", ["web:Luke.23.16"], None),
    ("cs_zone_rp_23_17_18_warn", ["rp:Luke.23.17-Luke.23.18"], None),
    ("cs_zone_range_endpoints_ok", ["web:Luke.23.16-Luke.23.18"], None),
    # L: ported=the predecessor's transliteration vectors, re-pointed | Semitic words in Luke: sikera (1:15), mamona (16:9)
    #    and Beelzeboul (11:15), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_sikera_ok", ["web:Luke.1.15-Luke.1.15 sikera (transliterated; WEB renders it strong drink)"], None),
    ("cs_translit_mammon_ok", ["web:Luke.16.9-Luke.16.9 mammon (transliterated)"], None),
    ("cs_translit_greek_sikera_ok", ["rp:Luke.1.15-Luke.1.15 " + SIKERA], None),
    ("cs_translit_greek_mamona_ok", ["rp:Luke.16.9-Luke.16.9 " + MAMONA], None),
    ("cs_translit_greek_beelz_ok", ["rp:Luke.11.15-Luke.11.15 " + BEELZ], None),
]
ZONE_WARN = [("cs_zone_web_23_16_17_warn", True), ("cs_bare_web_23_16_ok", False), ("cs_zone_rp_23_17_18_warn", True),
             ("cs_zone_range_endpoints_ok", False), ("cs_23_17_web_ok", True), ("cs_23_17_rp_ok", True),
             ("cs_23_17_dual_rp_ok", False), ("cs_23_17_rp_qualifier_ok", False), ("cs_no_zone_bare_web_4_5_ok", False),
             ("cs_23_17_sbl_range_across_ok", False), ("cs_17_36_range_across_ok", False)]
# L: ported=the predecessor's dual loop over every chapter's last verse
for c in _GLAST:
    last = _GLAST[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Luke.%d.%d = rp:Luke.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Luke.%d.%d = sbl:Luke.%d.%d" % (c, last, c, last - 1)],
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
# L: created | prose-only cross-tradition names are metadata and pass
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P75 and the Vulgate are cited; Marcion's "
              "text, the Western text and its non-interpolations, some manuscripts, 0171 and Tertullian are named for "
              "comparison only, as is the reading that gives the Magnificat to Elizabeth (Swete, reference-only; cf. "
              "Mark.4.2)", "boundary_evidence_refs": ["rp:Luke.10.16"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: created | CROSS: a positive and a negative for each class of Luke's other witnesses (the predecessor's cases kept
#    wherever the witness is neither RP nor SBLGNT)
CROSS_CASES = [("per P75", "(RP 4:6)"), ("per P4", "per RP 4"), ("Codex Bezae omits it", "Bez's edition"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 05", "at 1:05"),
               ("Marcion's text", "a marching text"), ("Origen's commentary", "the origin of the commentary"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("the Western text", "the western sky"),
               ("a Western non-interpolation", "an interpolated clause"), ("Zacynthius reads", "Zacchaeus reads"),
               ("per 0171", "per 171 verses"), ("Tertullian's text", "a tertiary text"), ("Irenaeus cites it", "Irene cites it"),
               ("Epiphanius cites it", "an epiphany"), ("some manuscripts omit it", "some men omit it"),
               ("the MSS differ", "the mass differs"), ("later copies add it", "later he adds it"),
               ("reads Elizabeth for Mary", "Elizabeth and Mary"), ("the Magnificat given to Elizabeth", "the Magnificat of Mary"),
               ("the TR reads", "the tree reads"), ("the Diatessaron", "Robinson-Pierpont"), ("the Freer manuscript", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
# L: ported=the predecessor's placement cases, now negatives: the dropped patterns no longer match (T1 logic change)
_DROPPED = ("the turn after 16:23", "printed as 16:25-27", "a 16:26", "placed at the end of the letter", "the fourteen-chapter form")  # dropped-pattern fixture
check("CROSS: the dropped placement patterns match none of the %d phrases" % len(_DROPPED),
      not [t for t in _DROPPED if cs.CROSS.search(t)], [t for t in _DROPPED if cs.CROSS.search(t)])
check("CROSS: no single Latin capital is a siglum here",
      not [ch for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if cs.CROSS.search("per %s here" % ch)])
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Luke.%d.%d" % ((k,) + p) for k, sp in SPACES.items() for p in sorted(sp)]
         + ["Luke.%d.%d" % p for p in sorted(VERSES)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Luke verse text or a Luke.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Luke.1.10"),
        ("AMEN_LEGO", MG_RX, "an amen lego", "a non-amen-lego saying"),
        ("AMEN_LEGO Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Luke writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Luke.1.7", "web:Luke.1.7"),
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
# L: ported=the predecessor's Semitic-word check, re-pointed | a Semitic word (sikera, mammon, Beelzebul, amen; in
#    Greek letters, sliced from RP) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT:
    check("Semitic word %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the predecessor's created alternate-text-file check, re-pointed | citation_sweep reads only Luke files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)[Jj]ohn|\.csv\b|_1cor|_dan|_rom\b|\brom_", n.value) and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Luke.1.7) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Luke.1.8) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's 1:19 vectors (its created 1:18 ones), re-pointed | 1:7: each witness's words, each quote at
    #    each witness
    ("cs_1_7_rp_quote_at_sbl_red", "“%s” (sbl:Luke.1.7)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_1_7_sbl_quote_at_sbl_ok", "“%s” (sbl:Luke.1.7)" % SBL_Q, None),
    ("cs_1_7_sbl_quote_at_rp_red", "“%s” (rp:Luke.1.7)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Luke.1.7)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Luke.1.7)" % NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Luke.1.7)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Luke.1.7)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Luke.1.7)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Luke.1.7)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Luke has no second-language text and no note layer; the
    #    1:7 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Luke.1.7); then “%s” (rp:Luke.1.8)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Luke.1.7) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessor's zone-quote vectors, re-pointed | 23:17: an sbl: binding cannot bind (SBLGNT prints no 23:17);
#    an rp: binding binds to RP's 23:17. 1:14 and 11:2 (rp_sbl_differences): each witness's words bind to their own
#    witness and fail the other. The predecessor's two double-bracket vectors stay disabled: no Luke witness prints a
#    double bracket (section 1). The Greek sikera and mamona; a WEB quote at 1:7.
#    L: created | 22:43, which SBLGNT opens with a critical sign: the quote with and without the sign; 24:51, where SBLGNT
#    brackets words: inside the brackets, with them, and bracket-free across the bracket edge (byte only against the
#    verse with its signs and brackets removed: listed, T1 logic change); a Greek quote whose only ref names another book;
#    the predecessor's me genoito at its one Luke verse
_s2243 = SBL[(22, 43)].split(" ")
Q2243_SIG = " ".join(_s2243[:4]).rstrip(_PUNCT)
Q2243_NOSIG = cs.SIGLA_RE.sub("", Q2243_SIG)
_s2451 = SBL[(24, 51)]
_bo, _bc = _s2451.index(SQUARE_BRACKETS[0]), _s2451.index(SQUARE_BRACKETS[1])
Q2451_IN = _s2451[_bo + 1:_bc]
Q2451_WITH = _s2451[_bo:_bc + 1]
Q2451_ACROSS = " ".join(cs.SIGLA_RE.sub("", _s2451[:_bo]).split()[-1:] + Q2451_IN.split()[:2])
_bare2451 = re.sub(" {2,}", " ", re.sub("[%s]" % re.escape(SQUARE_BRACKETS), "", cs.SIGLA_RE.sub("", _s2451)))
check("22:43 and 24:51 fixtures: tiers as the vectors need",
      [collate(Q2243_SIG, SBL[(22, 43)]), collate(Q2243_NOSIG, SBL[(22, 43)]), collate(Q2243_NOSIG, RP[(22, 43)]),
       collate(Q2451_IN, _s2451), collate(Q2451_IN, RP[(24, 51)]), collate(Q2451_ACROSS, _s2451) != "byte",
       collate(Q2451_ACROSS, _bare2451), collate(Q2451_ACROSS, RP[(24, 51)])]
      == ["byte", "byte", "skeleton", "byte", "byte", True, "byte", "skeleton"]
      and Q2243_SIG != Q2243_NOSIG, [Q2243_SIG, Q2451_IN, Q2451_ACROSS])
ZP_VECTORS = [
    ("cs_q_23_17_at_sbl_red", "“%s” (sbl:Luke.23.17)" % RP2317, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_23_17_at_rp_ok", "“%s” (rp:Luke.23.17)" % RP2317, None),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Luke.1.14)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Luke.1.14)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Luke.1.14)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Luke.1.14)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Luke.11.2)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Luke.11.2)" % SBLD2, "tier skeleton"),
    ("cs_q_sikera_ok", "the drink “%s” (rp:Luke.1.15)" % SIKERA, None),
    ("cs_q_mamona_ok", "the word “%s” (rp:Luke.16.9)" % MAMONA, None),
    ("cs_q_web_1_7_ok", "“%s” (web:Luke.1.7)" % WEB118, None),
    ("cs_q_22_43_sig_at_sbl_ok", "“%s” (sbl:Luke.22.43)" % Q2243_SIG, None),
    ("cs_q_22_43_nosig_at_sbl_ok", "“%s” (sbl:Luke.22.43)" % Q2243_NOSIG, None),
    ("cs_q_22_43_at_rp_red", "“%s” (rp:Luke.22.43)" % Q2243_NOSIG, "tier skeleton"),
    ("cs_b_24_51_in_at_sbl_ok", "“%s” (sbl:Luke.24.51)" % Q2451_IN, None),
    ("cs_b_24_51_in_at_rp_ok", "“%s” (rp:Luke.24.51)" % Q2451_IN, None),
    ("cs_b_24_51_with_at_sbl_ok", "“%s” (sbl:Luke.24.51)" % Q2451_WITH, None),
    ("cs_b_24_51_across_at_sbl_listed", "“%s” (sbl:Luke.24.51)" % Q2451_ACROSS, None),
    ("cs_b_24_51_across_at_rp_red", "“%s” (rp:Luke.24.51)" % Q2451_ACROSS, "tier skeleton"),
    ("cs_q_cross_book_only_red", "“%s” (cf. Mark.10.15)" % AMEN_GK, "has NO rp:/sbl: ref in its field"),
    ("cs_q_me_genoito_20_16_ok", "the reply “%s” (rp:Luke.20.16)" % MG2016, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no 23:17, differing-verse, Semitic-word or 22:43 quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_")], rep["sbl_sigla_stripped"])
_b = {d: any(x.startswith(d + ":") for x in rep["sbl_sigla_stripped"]) for d in
      ("cs_b_24_51_in_at_sbl_ok", "cs_b_24_51_with_at_sbl_ok", "cs_b_24_51_across_at_sbl_listed")}
check("24:51: only the bracket-free quote across the bracket edge is listed as sigla_stripped",
      _b == {"cs_b_24_51_in_at_sbl_ok": False, "cs_b_24_51_with_at_sbl_ok": False, "cs_b_24_51_across_at_sbl_listed": True}, _b)
_gq = list(cs.GREEK_QUOTE.finditer("⟦" + RP2317 + "⟧"))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Luke witness prints one)",
      _gq and not any("⟦" in m.group(0) or "⟧" in m.group(0) for m in _gq) and not cs.GREEK_QUOTE.search("⟦⟧"))
check("SBLGNT prints no 23:17, so no SBLGNT critical sign or quote can stand there",
      not any(p in SBL for p in SBL_ABSENT))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Luke.1.5-Luke.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Rom.8.10 (the predecessor's ref, numerals kept; 8:10 exists in Luke)
    ("cs_puncta_denied_true_ok", ["rp:Luke.8.10-Luke.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Luke.8.1-Luke.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Luke has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Luke.2.9-Luke.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Luke.1.2-Luke.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Luke.8.1-Luke.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Luke.8.10-Luke.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Luke.8.1-Luke.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Luke.8.1-Luke.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Luke.8.1-Luke.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Luke.8.1-Luke.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Luke.8.1-Luke.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Luke.5.2-Luke.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Luke.5.2-Luke.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:Luke.8.1-Luke.8.13 (puncta extraordinaria at 8:10 and 8:11, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Luke.8.1-Luke.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Luke.8.1-Luke.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Luke.8.1-Luke.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Luke.8.1-Luke.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Luke.8.1-Luke.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Luke.8.1-Luke.8.13 puncta extraordinaria (Luke.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Luke.8.1-Luke.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Luke.8.10-Luke.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Luke.8.1-Luke.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Luke.8.1-Luke.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Luke.8.1-Luke.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Luke.8.1-Luke.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:11, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Luke witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Luke.3.12-Luke.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Luke witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Luke.3.2-Luke.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Luke.1.7). Later, “%s” (rp:Luke.1.8)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Luke.1.7. Its next verse reads “%s” (rp:Luke.1.9)." % RP19, "bound to rp:Luke.1.9"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Luke.1.7), “%s” (rp:Luke.1.8)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Luke.1.7)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "luke_device_inventory.json").read_text(encoding="utf-8"))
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
check("no family has a pair at a zone verse (claim_arm_evidence pairs_in_23_17 empty; 17:36 is in no witness), and each "
      "_SBL_ONLY_PAIRS count equals the inventory's claim_arm_evidence sbl_only_pairs",
      all(len(_pairs(f + "_SBL_ONLY_PAIRS")) == EV[f]["sbl_only_pairs"] and not EV[f]["pairs_in_23_17"]
          and not _pairs(f + "_PAIRS") & ZONE for f in FAMS),
      {f: (len(_pairs(f + "_SBL_ONLY_PAIRS")), EV[f]["sbl_only_pairs"], EV[f]["pairs_in_23_17"]) for f in FAMS})
_SBL_ONLY = {f: sorted(_pairs(f + "_SBL_ONLY_PAIRS")) for f in FAMS if _pairs(f + "_SBL_ONLY_PAIRS")}
check("the non-empty _SBL_ONLY_PAIRS sets are exactly the inventory's (%s), and no armed family has one" % _SBL_ONLY,
      {f: sorted(v) for f, v in cs.DEVICE_SBL_ONLY_PAIRS.items() if v} == _SBL_ONLY
      and not set(_SBL_ONLY) & set(cs.DEVICE_CLAIM_FAMILIES))
check("the predecessor's doxology_hits and _PA_PAIRS keys have no Luke counterpart (consumer_keys_absent_in_luke)",
      "doxology_hits" not in CSC and "doxology_hits" not in cs.PAIRSETS
      and {"doxology_hits", "_PA_PAIRS"} <= set(CSC["consumer_keys_absent_in_luke"]))
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker, frame and double-amen keys are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS")))
_ARMED = ("AMEN_LEGO", "LEGO_DE_HYMIN", "FEAR_NOT", "OUAI_HYMIN")
_UNARMED_DISAGREE = ("NARRATIVE_TRANSITION", "PARABLE_INTRODUCTION", "JOURNEY", "KAI_IDOU")
check("the armed families are exactly %s: each has no RP/SBLGNT disagreement verse, no SBL-only pair and no pair in "
      "23:17; the inventory names no measured-clean candidate (its test also reads the WEB trigger, which no arm reads)"
      % (_ARMED,),
      cs.DEVICE_CLAIM_FAMILIES == _ARMED and set(cs.DEVICE_CLAIM_RX) == set(_ARMED)
      and CSC["claim_arm_candidates_measured_clean"] == []
      and all(not EV[f]["rp_sbl_disagreement_verses"] and EV[f]["sbl_only_pairs"] == 0 and not EV[f]["pairs_in_23_17"]
              and EV[f]["measured_clean"] is False for f in _ARMED), cs.DEVICE_CLAIM_FAMILIES)
check("the unarmed families: four carry an RP/SBLGNT disagreement verse; CITATION, GLORIFYING_GOD, GROWTH_NOTICE and "
      "MAKARIOI are left unarmed for their form",
      all(EV[f]["rp_sbl_disagreement_verses"] for f in _UNARMED_DISAGREE)
      and set(FAMS) - set(_ARMED) == set(_UNARMED_DISAGREE) | {"CITATION", "GLORIFYING_GOD", "GROWTH_NOTICE", "MAKARIOI"})
check("the double-amen arm is removed (no Luke instance)",
      not hasattr(cs, "DOUBLE_AMEN") and "DOUBLE_AMEN" not in cs.DEVICE_CLAIM_RX)
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "luke_device_inventory.json").resolve())
# L: ported=the predecessor's trigger measurement | each armed trigger measured against the witnesses: its RP and SBLGNT
#    verses equal the family's pairs, and WEB (English) carries none
for fam in cs.DEVICE_CLAIM_FAMILIES:
    rx_ = cs.DEVICE_CLAIM_RX[fam][0]
    hit = {n: {p for p, t in s.items() if rx_.search(t)} for n, s in (("rp", RP), ("sbl", SBL), ("web", WEB))}
    check("%s trigger: RP %d and SBLGNT %d verses == %s_PAIRS (%d); WEB %d"
          % (fam, len(hit["rp"]), len(hit["sbl"]), fam, len(cs.DEVICE_PAIRS[fam]), len(hit["web"])),
          hit["rp"] == hit["sbl"] == set(cs.DEVICE_PAIRS[fam]) and not hit["web"], {n: sorted(v)[:5] for n, v in hit.items()})
_AA = cs.FoldRx(r"(?<!\w)αμην\W+αμην(?!\w)")
_PD = cs.FoldRx(r"(?<!\w)περι\W+δε(?!\w)")
check("the double amen and the topic marker peri de stand in 0 RP and 0 SBLGNT verses of Luke",
      not [p for s in (RP, SBL) for p, t in s.items() if _AA.search(t) or _PD.search(t)])
check("the predecessor's me genoito formula stands in Luke only at 20:16, in RP and in SBLGNT; no armed trigger reads it "
      "or its transliteration",
      sorted(p for p, t in RP.items() if _MG.search(t)) == sorted(p for p, t in SBL.items() if _MG.search(t)) == [(20, 16)]
      and not any(rx.search(MG2016) or rx.search("me genoito") for rx, _ in cs.DEVICE_CLAIM_RX.values()))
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
    # L: ported=cal_onset_10_4_ok | a unit opening at an amen lego: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Luke.{id}-Luke.{id}"), "boundary_rationale": F("the onset is the amen lego at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Luke.{od}-Luke.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Luke.{o3d}-Luke.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Luke.{id}-Luke.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Luke.{i2d}-Luke.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after an amen lego
    ("cal_after_member_onset_ok", {"span": F("Luke.{o2d}-Luke.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not an amen lego")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the amen lego at {o} opens the unit", "claims a amen lego at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Luke.{od} is an amen lego", "claims a amen lego at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "amen lego at {i}, {i2} and {o2}", "claims a amen lego at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without an amen lego", "claims a amen lego at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not an amen lego, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-amen-lego saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the amen lego at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the amen lego at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the Gospel's structural amen-lego test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Luke.{od}-Luke.{od} (amen lego; single-witness)", "claims a amen lego at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Luke.{od}-Luke.{id} (amen lego at {o})", "claims a amen lego at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Luke.{od}-Luke.{od} (disclosure: not an amen lego (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Luke.{i2d}-Luke.{i2d} (amen lego; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Luke.{od}-Luke.{id} (amen lego; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Luke.{od}-Luke.{od} (amen lego; single-witness)", "claims a amen lego at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside AMEN_LEGO_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Luke.{id}) is the amen lego at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is an amen lego at {o}") % AMEN_GK},
     F("claims a amen lego at {o}")),
    FR("cal_amen_amen_inside_ok", "amēn legō at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "amēn legō at {o2} opens the discourse", "claims a amen lego at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm (RP 16:11)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Luke.16.11-Luke.16.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | disabled: peri de stands in 0 RP and 0 SBLGNT verses of Luke (section 7
    #    asserts the 0), so no Greek slice exists. Created in its place: the removed double-amen arm (0 / 0 in
    #    Luke): an English double-amen claim meets no arm, at an AMEN_LEGO member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Luke.{id}-Luke.{id} (double amen; single-witness)")]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a amen-lego onset", "claims a amen lego at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the amen lego ({o}) opens the unit", "claims a amen lego at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not an amen lego"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the amen lego at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the amen lego at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where an amen lego would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the amen lego ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "an amen lego at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the amen lego at {o} opens no new saying", "claims a amen lego at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the amen lego at {o} but none of the other sayings", "claims a amen lego at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the amen lego at {o} is missing its second word",
       "claims a amen lego at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "an amen lego at {o} would be expected, though none stands",
       "claims a amen lego at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "an amen lego stands at {o} but none stands at {o3}", "claims a amen lego at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the amen lego at {i} opens the unit but none stands at {o}"),
]
# L: created | Luke: a device claim naming a zone verse is RED for an armed family (no family has a member at 23:17
#    or 17:36); the predecessor's me genoito, standing once in Luke (20:16), meets no arm; the numerals of another
#    book's token are never read as a Luke claim number (T1 logic change)
LUKE_DEV = [
    ("dev_amen_lego_23_17_bad", {"boundary_rationale": "the amen lego at 23:17 opens the unit"},
     "claims a amen lego at 23:17"),
    ("dev_me_phobou_17_36_bad", {"boundary_rationale": "the me phobou at 17:36 opens the unit"},
     "claims a me phobou at 17:36"),
    ("dev_ouai_hymin_ref_23_17_bad", {"boundary_evidence_refs": ["rp:Luke.23.17-Luke.23.17 (ouai hymin; single-witness)"]},
     "claims a ouai hymin at 23:17"),
    ("dev_me_genoito_20_16_ok",
     {"boundary_rationale": "the reply “%s” (rp:Luke.20.16) is a me genoito at 20:16" % MG2016}, None),
    ("dev_cross_book_prose_ok",
     {"boundary_rationale": F("the amen lego at {i} (cf. Mark.9.1 and Matt 5:18) opens the unit")}, None),
    ("dev_cross_book_ref_ok", {"boundary_evidence_refs": [F("rp:Luke.{id}-Luke.{id} (amen lego; cf. Mark.10.15)")]}, None),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL + LUKE_DEV
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Luke.%d.%d-Luke.%d.%d" % (c, v, c, v)}, None)
          for c, v in sorted(VERSES)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == len(VERSES) == 1150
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
                if p in VERSES and p not in cs.DEVICE_PAIRS[fam])
    ARM_ROWS.append(("arm_%s_member_ok" % fam.lower(),
                     "“%s” is the formula at %d:%d (rp:Luke.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Luke.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Luke.1.7-Luke.1.7 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Luke.1.7-Luke.1.7 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Luke.1.7-Luke.1.7 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Luke.1.6-Luke.1.8 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Luke.1.7-Luke.1.7 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Luke.1.7-Luke.1.7 (cf. rp:Luke.1.8) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Luke.1.7-Luke.1.7 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Luke.1.7)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Luke.1.7)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Luke.1.7)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Luke.1.7)" % RP_Q, None),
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
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Luke (chapter 9 has 62 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | the predecessor's range 11.17-34 also exists in Luke (chapter 11 has 54 verses)
    ("reg_e5_former_two_words_span", {"device_notes": "the former single 11.17-34 span"}, "author_wave_register_s1_05"),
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
#    against a Hebrew text; Luke has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Luke_web_clean.txt at run time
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Luke.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Luke.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Luke.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: ported=the predecessor's WEB footnote quote WARN vectors (its note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # 17:36 is a footnote key with no WEB verse
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
# L: created | 1:20, a footnote verse whose words carry a curly apostrophe: quoted with it, and with a straight one
_FA_P = (1, 20)
_f20 = WEB[_FA_P].split()
_fi = next(i for i, w in enumerate(_f20) if "’" in w)
FN_APOS = " ".join(_f20[max(0, _fi - 2):_fi + 3]).rstrip(",.;:")
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Luke.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Luke.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Luke.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False),
          ("fn_quote_apostrophe_curly_warn", "“%s” (web:Luke.%d.%d)" % ((FN_APOS,) + _FA_P), True),
          ("fn_quote_apostrophe_straight_warn", "“%s” (web:Luke.%d.%d)" % ((FN_APOS.replace("’", "'"),) + _FA_P), True)]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in FNROWS], "fn_quotes")
for d, _, fires in FNROWS:
    mine = [w for w in rep["web_footnote_quote_warns"] if w.startswith(d + ":")]
    check("web footnote warn %s: %s" % (d, "fires" if fires else "silent"), bool(mine) == fires and not
          [x for x in rep["problems"] if x.startswith(d + ":")], [mine, rep["problems"]])
check("web footnote fixture: %d:%d is a footnote verse and %d:%d is not; 1:20 is one and the apostrophe window holds no "
      "footnote marker" % (FN_P + NOFN_P), FN_P in FN and NOFN_P not in FN and _FA_P in FN and "[fn]" not in FN_APOS)

TD.cleanup()
failed = [r for r in results if not r["ok"]]
print(json.dumps({"checks": len(results), "failed": len(failed), "failures": failed[:40],
                  "deferred_to_marks_lane": DEFERRED_TO_MARKS_LANE}, ensure_ascii=False, indent=1))
sys.exit(1 if failed else 0)
