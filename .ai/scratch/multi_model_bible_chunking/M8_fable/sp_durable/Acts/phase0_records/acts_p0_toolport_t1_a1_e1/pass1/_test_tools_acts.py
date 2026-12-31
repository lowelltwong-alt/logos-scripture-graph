#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Romans arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from John's _test_tools_john.py by _adapt_tools_rom.py with the extra spec of lane T1 (rom_p0_toolport_t1_a1#e1,
claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's number; every vector carries an 'L:'
comment naming its source vector id ('ported', re-pointed to Romans text where it quoted Greek or cited a predecessor
ref) or saying 'created' (written for this port). The check_marks and normalizer parts are deferred to the marks lane
(DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (433 web:, 433 rp:, 430 sbl:), the zone predicates are
   true exactly at the offset map's zones that space prints (14:24-26 on web: and rp:; none on sbl:, which prints none
   of them), the crosswalk moves no verse inside the book and is None outside it, and 16:25 is in no space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Romans has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible
   book is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Rom_rp.txt or Rom_sbl.txt and every WEB form from Rom_web_clean.txt at run time, never typed.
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
from acts_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SIGLA, WEB_EMPTY, collate, greek_to_web,  # noqa: E402
                     load_pmarks, load_web_clean, sbl_prints, web_to_greek)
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
WEB = load_web_clean()   # Rom_web_clean.txt, '[fn]' markers kept; the empty 16:25 marker opens no verse

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: the zone predicates are true exactly at the Romans zones
#    each space prints (rom_lib SBL_ABSENT | WEB_EMPTY, equal to the offset map's zones)
ZONE = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": GREEK_LAST_VERSE}
WANT = {"web": 433, "rp": 433, "sbl": 430}
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, 16:25 not a verse, the zone predicate true exactly at its %d zone verses"
          % (kind, len(verses), len(space), len(zoned)),
          len(verses) == WANT[kind] and len(space) == 16 and not moved and zoned == ZONE & set(verses)
          and (16, 25) not in verses, [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
check("zone predicates: true on a pair inside each zone kind (absent_in_sbl 14:24 and 14:26, web_empty_marker 16:25), "
      "false on pairs outside (14:23, 15:1, 16:24), for each predicate",
      all(f([p]) for f in _PREDS for p in ((14, 24), (14, 26), (16, 25)))
      and not any(f([p]) for f in _PREDS for p in ((14, 23), (15, 1), (16, 24))))
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {tuple(int(x) for x in z["ref"].split(".")[1:]) for z in OMAP["zones"]}
check("offset map: 4 zones (3 absent_in_sbl, 1 web_empty_marker), offset 0 in each, equal to SBL_ABSENT | WEB_EMPTY; "
      "zero offset throughout and identity_throughout false",
      len(OMAP["zones"]) == 4 and sorted(z["kind"] for z in OMAP["zones"]) == ["absent_in_sbl"] * 3 + ["web_empty_marker"]
      and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ABSENT is 14:24-26; WEB_EMPTY is 16:25 alone",
      set(SBL_ABSENT) == {(14, 24), (14, 25), (14, 26)} and set(WEB_EMPTY) == {(16, 25)})
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), (16, LAST_VERSE[16] + 1), (16, 26), (16, 27)]
check("crosswalk is range-guarded: None outside the book and at 16:25-27; sbl_prints false there and at 14:24-26, "
      "which WEB and RP map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and not any(sbl_prints(*p) for p in SBL_ABSENT) and all(web_to_greek(*p) == p for p in SBL_ABSENT))
check("witness facts: RP 433 and SBLGNT 430 verses, SBLGNT = RP less 14:24-26, RP keys = WEB keys, 0 Hebrew letters",
      len(RP) == 433 and len(SBL) == 430 and set(SBL) == set(RP) - set(SBL_ABSENT) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
check("double brackets: none in any Romans witness (the predecessor's bracketed passage has no instance here)",
      not any("⟦" in t or "⟧" in t for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_PM = load_pmarks()
check("pmarks: 19 WEB footnote verse keys, one of them the empty 16:25 marker",
      len(_PM["web_footnote_verses"]) == 19 and "Acts.16.25" in _PM["web_footnote_verses"])


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse Romans lacks."""
    return "%s:Acts.%d.%d-Acts.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessor's created 1:18 fixtures, re-pointed | 1:19 (a verse in
# rp_sbl_differences): RP and SBLGNT order its words differently, and SBLGNT marks the transposition with critical signs
RP118, SBL118 = RP[(1, 19)], SBL[(1, 19)]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 1:19
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 1:19 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 1:19 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(1, 20)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # re-pointed: the longest word's root (the second word at 1:19 would leave
#    two letters, below a Greek run's three, and no run would be judged)
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the predecessor's created zone fixtures, re-pointed | RP 14:24 (the doxology; SBLGNT prints none),
#    and two verses where RP and SBLGNT differ (10:17, 11:2: rp_sbl_differences), each witness's opening words
RP1424 = first3(RP[(14, 24)])
DIFF_A, DIFF_B = (10, 17), (11, 2)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}
check("doxology and differing-verse fixtures: tiers as the vectors need; 1:19, 10:17 and 11:2 are rp_sbl_differences verses",
      [collate(RP1424, RP[(14, 24)]), collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]), collate(SBLD, SBL[DIFF_A]),
       collate(SBLD, RP[DIFF_A]), collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and {DIFF_A, DIFF_B, (1, 19)} <= _DIFFS and (14, 24) not in SBL, [RP1424, RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[(1, 19)].split()[:4]).rstrip(",.;:")   # the 1:19 WEB opening (the predecessor's name kept)
# L: ported=the predecessor's created transliteration fixtures, re-pointed | Semitic words in Romans, sliced from RP
ABBA = next(w for w in RP[(8, 15)].split() if cs.fold_greek(w).startswith("αββα")).rstrip(",.;·")
SABAOTH = next(w for w in RP[(9, 29)].split() if cs.fold_greek(w).startswith("σαβαωθ")).rstrip(",.;·")
TRANSLIT = ["Abba", "Sabaoth", ABBA, SABAOTH]
check("Semitic-word fixtures: WEB 8:15 carries Abba; RP 8:15 and 9:29 carry Abba and Sabaoth in Greek letters, byte-true",
      "Abba" in WEB[(8, 15)] and collate(ABBA, RP[(8, 15)]) == "byte" and collate(SABAOTH, RP[(9, 29)]) == "byte"
      and "[fn]" not in WEB118, [ABBA, SABAOTH, WEB118])
# L: ported=the predecessor's created double-amen fixtures, re-pointed to ME_GENOITO (an armed Romans family):
#    members and non-members, and its Greek formula sliced from RP
MG_RX = cs.DEVICE_CLAIM_RX["ME_GENOITO"][0]
DA = sorted(cs.DEVICE_PAIRS["ME_GENOITO"])
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessor's name, kept for the ported vectors: here the me genoito
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside ME_GENOITO_PAIRS; the formula slice is byte-true to RP",
      all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not MG_RX.search(MG_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "46"   # P46, a papyrus of Romans

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Romans: the claim stays RED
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
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Acts.6.1-Acts.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Acts.7.1-Acts.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Acts.7.1-Acts.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Acts.4.10-Acts.4.10 = rp:Acts.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Acts.4.10-Acts.4.10 = rp:Acts.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:Acts.15.3-Acts.15.3 = sbl:Acts.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Acts.15.3-Acts.15.3 = sbl:Acts.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Acts.11.2-Acts.11.2 = web:Acts.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Acts.11.2-Acts.11.2 = web:Acts.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the MT qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Acts.4.5-Acts.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:Acts.4.5-Acts.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Acts.4.5-Acts.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Acts.4.5-Acts.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Acts.4.5-Acts.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 16, GREEK_LAST_VERSE[16] + 1)], "out of range for SBL"),   # the last Romans chapter is 16
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Acts.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Acts.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Acts.10.1-%d" % (GREEK_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Acts.10.5-Acts.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Acts.1.1-Acts.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Acts.1.1-Acts.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:Acts.1.1-Acts.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Acts.1.1-Acts.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Acts.1.1-Acts.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Acts.1.1-Acts.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Acts.1.1-Acts.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:Acts.3.23-Acts.3.23 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:Acts.3.23-Acts.3.23 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:Acts.10.16-Acts.10.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Acts.15.12-Acts.15.12 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Acts.13.3-Acts.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Acts.13.3-Acts.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Acts.13.3-Acts.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Acts.13.3-Acts.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessor's created other-witness vectors (cs_p75, cs_bezae, cs_family_13, cs_peshitta,
    #    cs_westcott and its two placement vectors), re-pointed: Romans' papyri, a Pauline uncial, Marcion, a version,
    #    an edition, and placements of the doxology that the book's own witnesses do not print
    ("cs_p75", ["web:Acts.1.1-Acts.1.1 per P75"], "cross-tradition material"),
    ("cs_p46", ["web:Acts.16.1-Acts.16.1 per P46"], "cross-tradition material"),
    ("cs_p61", ["rp:Acts.16.23-Acts.16.23 per P61"], "cross-tradition material"),
    ("cs_bezae", ["rp:Acts.4.9-Acts.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_boernerianus", ["rp:Acts.14.23-Acts.14.23 Boernerianus leaves a gap here"], "cross-tradition material"),
    ("cs_marcion", ["web:Acts.14.23-Acts.14.23 Marcion's text ends here"], "cross-tradition material"),
    ("cs_peshitta", ["web:Acts.1.1-Acts.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Acts.1.19-Acts.1.19 as Westcott and Hort print it"], "cross-tradition material"),
    ("cs_dox_after_15_33", ["rp:Acts.14.24-Acts.14.26 (some witnesses put the doxology after Acts 15:33)"], "cross-tradition material"),
    ("cs_dox_at_end", ["web:Acts.14.26-Acts.14.26 placed at the end of the letter in some witnesses"], "cross-tradition material"),
    ("cs_dox_tr_16_25_27", ["web:Acts.14.24-Acts.14.26 (printed as 16:25-27 in the Textus Receptus)"], "cross-tradition material"),
    ("cs_short_form", ["web:Acts.14.23-Acts.14.23 the fourteen-chapter form ends here"], "cross-tradition material"),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Acts.1.1-Acts.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Romans note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Acts.4.9-Acts.4.9 = web:Acts.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Acts.4.9-Acts.4.9 = web:Acts.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Acts.7.1-Acts.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Acts.7.1-Acts.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Acts.14.21-Acts.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessor's created sbl-absent vectors, re-pointed to 14:24 | SBLGNT prints no 14:24-26, so an sbl: ref
    #    there is RED as a ref, a range end or start, a dual cite and a qualifier; web: and rp: 14:24 are good (listed
    #    as zone refs when undisclosed)
    ("cs_14_24_sbl_red", ["sbl:Acts.14.24"], "SBLGNT prints no 14:24"),  # sbl-face fixture
    ("cs_14_24_sbl_xx_red", [xx("sbl", 14, 24)], "SBLGNT prints no 14:24"),
    ("cs_14_24_sbl_range_end_red", ["sbl:Acts.14.20-Acts.14.24"], "SBLGNT prints no 14:24"),  # sbl-face fixture
    ("cs_14_26_sbl_range_start_red", ["sbl:Acts.14.26-Acts.15.2"], "SBLGNT prints no 14:26"),  # sbl-face fixture
    ("cs_14_24_sbl_range_across_ok", ["sbl:Acts.14.23-Acts.15.1"], None),
    ("cs_14_24_web_ok", ["web:Acts.14.24"], None),
    ("cs_14_24_rp_ok", ["rp:Acts.14.24"], None),
    ("cs_14_24_dual_sbl_red", ["web:Acts.14.24-Acts.14.24 = sbl:Acts.14.24"], "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_14_24_dual_rp_ok", ["web:Acts.14.24-Acts.14.24 = rp:Acts.14.24"], None),
    ("cs_14_24_reverse_sbl_red", ["sbl:Acts.14.24 = web:Acts.14.24"], "SBLGNT prints no 14:24"),  # sbl-face fixture
    ("cs_14_24_sbl_qualifier_red", ["web:Acts.14.24-Acts.14.24 (SBL 14:24)"], "which SBLGNT does not print"),
    ("cs_14_24_rp_qualifier_ok", ["web:Acts.14.24-Acts.14.24 (RP 14:24)"], None),
    # L: created | 16:25 is WEB's empty footnote marker and no verse on any face; 16:26 and 16:27 exist nowhere
    ("cs_16_25_web_red", ["web:Acts.16.25"], "out of range for WEB"),
    ("cs_16_25_rp_red", ["rp:Acts.16.25"], "out of range for RP"),
    ("cs_16_25_sbl_red", ["sbl:Acts.16.25"], "out of range for SBL"),
    ("cs_16_26_web_red", ["web:Acts.16.26"], "out of range for WEB"),
    ("cs_16_26_bare_red", ["Acts.16.26"], "non-Acts or malformed ref"),
    ("cs_16_25_range_end_red", ["web:Acts.16.20-Acts.16.25"], "range END out of range"),
    ("cs_16_25_dual_red", ["web:Acts.16.24-Acts.16.24 = rp:Acts.16.25"], "dual-cite arithmetic wrong"),
    ("cs_16_25_web_qualifier_red", ["rp:Acts.16.24-Acts.16.24 (WEB 16:25)"], "WEB qualifier wrong"),
    # L: ported=the predecessor's created zone vectors, re-pointed to the doxology | a bare zone ref is listed (WARN),
    #    never RED; 14:23 is not a zone; a range across the doxology is judged by its endpoints
    ("cs_dox_bare_web_14_25_warn", ["web:Acts.14.25"], None),
    ("cs_bare_web_14_23_ok", ["web:Acts.14.23"], None),
    ("cs_dox_bare_rp_14_26_warn", ["rp:Acts.14.26"], None),
    ("cs_dox_range_endpoints_ok", ["web:Acts.14.22-Acts.15.2"], None),
    # L: ported=the predecessor's created transliteration vectors, re-pointed | Semitic words in Romans: Abba (8:15) and
    #    Sabaoth (9:29), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_abba_ok", ["web:Acts.8.15-Acts.8.15 Abba (transliterated)"], None),
    ("cs_translit_sabaoth_ok", ["web:Acts.9.29-Acts.9.29 Sabaoth (transliterated; WEB renders it Lord of Armies)"], None),
    ("cs_translit_greek_abba_ok", ["rp:Acts.8.15-Acts.8.15 " + ABBA], None),
    ("cs_translit_greek_sabaoth_ok", ["rp:Acts.9.29-Acts.9.29 " + SABAOTH], None),
]
ZONE_WARN = [("cs_dox_bare_web_14_25_warn", True), ("cs_bare_web_14_23_ok", False), ("cs_dox_bare_rp_14_26_warn", True),
             ("cs_dox_range_endpoints_ok", False), ("cs_14_24_web_ok", True), ("cs_14_24_rp_ok", True),
             ("cs_14_24_dual_rp_ok", False), ("cs_14_24_rp_qualifier_ok", False), ("cs_no_zone_bare_web_4_5_ok", False)]
# L: created | the dual loop over every chapter's last verse (the source looped over its zones)
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Acts.%d.%d = rp:Acts.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Acts.%d.%d = sbl:Acts.%d.%d" % (c, last, c, last - 1)],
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
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P46 and the Vulgate agree; Marcion's text "
              "ends at 14:23 and some witnesses put the doxology after 15:33; the LXX of Isaiah lies behind the quotation "
              "(Swete, reference-only)", "boundary_evidence_refs": ["rp:Acts.10.16"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: created | CROSS: a positive and a negative for each class of Romans' other witnesses
CROSS_CASES = [("per P46", "(RP 4:6)"), ("per P61", "per RP 61"), ("Codex Claromontanus omits it", "Claro's edition"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 06", "at 1:06"),
               ("Marcion's text", "a marching text"), ("Origen's commentary", "the origin of the commentary"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("the doxology after 15:33", "the doxology after 14:23"),
               ("printed as 16:25-27", "web:Acts.16.24"), ("a 16:26", "Acts.16.24"),
               ("placed at the end of the letter", "placed in the court"),
               ("the fourteen-chapter form", "the fourteenth chapter"), ("the TR reads", "the tree reads"),
               ("the Diatessaron", "Robinson-Pierpont"), ("the Freer manuscript", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Acts.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["Acts.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Acts verse text or a Acts.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Acts.1.10"),
        ("ME_GENOITO", MG_RX, "a me genoito", "a non-me-genoito question"),
        ("ME_GENOITO Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Acts writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Acts.1.19", "web:Acts.1.19"),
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
# L: created | a Semitic word (Abba, Sabaoth; in Greek letters, sliced from RP) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT:
    check("Semitic word %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the predecessor's created alternate-text-file check, re-pointed | citation_sweep reads only Romans files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)[Jj]ohn|\.csv\b|_1cor|_dan", n.value) and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Acts.1.19) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Acts.1.20) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created 1:18 vectors, re-pointed | 1:19: each witness's word order, each quote at
    #    each witness
    ("cs_1_19_rp_quote_at_sbl_red", "“%s” (sbl:Acts.1.19)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_1_19_sbl_quote_at_sbl_ok", "“%s” (sbl:Acts.1.19)" % SBL_Q, None),
    ("cs_1_19_sbl_quote_at_rp_red", "“%s” (rp:Acts.1.19)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Acts.1.19)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Acts.1.19)" % NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Acts.1.19)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Acts.1.19)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Acts.1.19)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Acts.1.19)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Romans has no second-language text and no note layer; the
    #    1:19 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Acts.1.19); then “%s” (rp:Acts.1.20)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Acts.1.19) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessor's created zone-quote vectors, re-pointed | 14:24: an sbl: binding cannot bind (SBLGNT
#    prints no 14:24); an rp: binding binds to RP's doxology. 10:17 and 11:2 (rp_sbl_differences): each witness's words
#    bind to their own witness and fail the other. The predecessor's two double-bracket vectors are disabled: no Romans
#    witness prints a double bracket (section 1). The Greek Abba and Sabaoth; a WEB quote at 1:19
ZP_VECTORS = [
    ("cs_q_14_24_at_sbl_red", "“%s” (sbl:Acts.14.24)" % RP1424, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_14_24_at_rp_ok", "“%s” (rp:Acts.14.24)" % RP1424, None),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Acts.10.17)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Acts.10.17)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Acts.10.17)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Acts.10.17)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Acts.11.2)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Acts.11.2)" % SBLD2, "tier skeleton"),
    ("cs_q_abba_ok", "the address “%s” (rp:Acts.8.15)" % ABBA, None),
    ("cs_q_sabaoth_ok", "the title “%s” (rp:Acts.9.29)" % SABAOTH, None),
    ("cs_q_web_1_19_ok", "“%s” (web:Acts.1.19)" % WEB118, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no doxology or differing-verse quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_")], rep["sbl_sigla_stripped"])
_gq = list(cs.GREEK_QUOTE.finditer("⟦" + RP1424 + "⟧"))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Romans witness prints one)",
      _gq and not any("⟦" in m.group(0) or "⟧" in m.group(0) for m in _gq) and not cs.GREEK_QUOTE.search("⟦⟧"))
check("SBLGNT prints no 14:24-26, so no SBLGNT critical sign or quote can stand there",
      not any(p in SBL for p in SBL_ABSENT))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Acts.1.5-Acts.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Rom.8.10 (the predecessor's ref, numerals kept; 8:10 exists in Romans)
    ("cs_puncta_denied_true_ok", ["rp:Acts.8.10-Acts.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Acts.8.1-Acts.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Romans has no editorial note layer, so the claim is RED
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
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Romans witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Acts.3.12-Acts.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Romans witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Acts.3.2-Acts.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Acts.1.19). Later, “%s” (rp:Acts.1.20)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Acts.1.19. Its next verse reads “%s” (rp:Acts.1.21)." % RP19, "bound to rp:Acts.1.21"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Acts.1.19), “%s” (rp:Acts.1.20)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Acts.1.19)" % NFD_Q, None),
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
check("doxology_hits is no *_PAIRS key; every hit lies in 14:24-26 and in its family's pairs; DOXOLOGY and "
      "DOXOLOGY_AMEN carry 14:26 and are unarmed",
      "doxology_hits" not in cs.PAIRSETS
      and all({tuple(p) for p in v} <= set(SBL_ABSENT) & _pairs(f + "_PAIRS") for f, v in CSC["doxology_hits"].items())
      and all((14, 26) in _pairs(f + "_PAIRS") and f not in cs.DEVICE_CLAIM_FAMILIES for f in ("DOXOLOGY", "DOXOLOGY_AMEN")))
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker, frame and double-amen keys are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS")))
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, none with a pair "
      "in 14:24-26 (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES)
      and all(EV[f]["closed_formula_clean"] and not _pairs(f + "_PAIRS") & set(SBL_ABSENT) for f in cs.DEVICE_CLAIM_FAMILIES),
      cs.DEVICE_CLAIM_FAMILIES)
check("the double-amen arm is removed (no Romans instance)",
      not hasattr(cs, "DOUBLE_AMEN") and "DOUBLE_AMEN" not in cs.DEVICE_CLAIM_RX)
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "acts_device_inventory.json").resolve())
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
check("the double amen and the topic marker peri de stand in 0 RP and 0 SBLGNT verses of Romans",
      not [p for s in (RP, SBL) for p, t in s.items() if _AA.search(t) or _PD.search(t)])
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
    # L: ported=cal_onset_10_4_ok | a unit opening at a me genoito: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Acts.{id}-Acts.{id}"), "boundary_rationale": F("the onset is the me genoito at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Acts.{od}-Acts.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Acts.{o3d}-Acts.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Acts.{id}-Acts.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Acts.{i2d}-Acts.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after a me genoito
    ("cal_after_member_onset_ok", {"span": F("Acts.{o2d}-Acts.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a me genoito")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the me genoito at {o} opens the unit", "claims a me genoito at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Acts.{od} is a me genoito", "claims a me genoito at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "me genoito at {i}, {i2} and {o2}", "claims a me genoito at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a me genoito", "claims a me genoito at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a me genoito, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-me-genoito saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the me genoito at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the me genoito at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the letter's structural me-genoito test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Acts.{od}-Acts.{od} (me genoito; single-witness)", "claims a me genoito at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Acts.{od}-Acts.{id} (me genoito at {o})", "claims a me genoito at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Acts.{od}-Acts.{od} (disclosure: not a me genoito (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Acts.{i2d}-Acts.{i2d} (me genoito; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Acts.{od}-Acts.{id} (me genoito; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Acts.{od}-Acts.{od} (me genoito; single-witness)", "claims a me genoito at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside ME_GENOITO_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Acts.{id}) is the me genoito at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a me genoito at {o}") % AMEN_GK},
     F("claims a me genoito at {o}")),
    FR("cal_amen_amen_inside_ok", "mē genoito at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "mē genoito at {o2} opens the discourse", "claims a me genoito at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm (RP 16:11)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Acts.16.11-Acts.16.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | disabled: peri de stands in 0 RP and 0 SBLGNT verses of Romans (section 7
    #    asserts the 0), so no Greek slice exists. Created in its place: the removed double-amen arm (0 / 0 in
    #    Romans): an English double-amen claim meets no arm, at a ME_GENOITO member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Acts.{id}-Acts.{id} (double amen; single-witness)")]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a me-genoito onset", "claims a me genoito at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the me genoito ({o}) opens the unit", "claims a me genoito at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a me genoito"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the me genoito at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the me genoito at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a me genoito would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the me genoito ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a me genoito at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the me genoito at {o} opens no new saying", "claims a me genoito at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the me genoito at {o} but none of the other sayings", "claims a me genoito at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the me genoito at {o} is missing its second word",
       "claims a me genoito at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a me genoito at {o} would be expected, though none stands",
       "claims a me genoito at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a me genoito stands at {o} but none stands at {o3}", "claims a me genoito at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the me genoito at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Acts.%d.%d-Acts.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == sum(LAST_VERSE.values()) == 433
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
                if 1 <= p[1] <= LAST_VERSE[p[0]] and p not in cs.DEVICE_PAIRS[fam])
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
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Acts.1.19-Acts.1.19 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Acts.1.19-Acts.1.19 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Acts.1.19-Acts.1.19 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Acts.1.18-Acts.1.20 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Acts.1.19-Acts.1.19 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Acts.1.19-Acts.1.19 (cf. rp:Acts.1.20) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Acts.1.19-Acts.1.19 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Acts.1.19)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Acts.1.19)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Acts.1.19)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Acts.1.19)" % RP_Q, None),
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
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Romans (chapter 9 has 33 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | the predecessor's range 11.17-34 also exists in Romans (36 verses)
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
#    against a Hebrew text; Romans has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Rom_web_clean.txt at run time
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
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # 16:25 is a footnote key with no WEB verse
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
