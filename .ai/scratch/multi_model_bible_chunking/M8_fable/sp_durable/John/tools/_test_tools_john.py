#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the John arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from the predecessor book's test by _adapt_tools_john.py with the extra spec of lane T1
(john_p0_toolport_t1_a1#e1). Every section keeps the predecessor's number; every vector carries an 'L:' comment naming
its source vector id ('ported') or saying 'created' (written for John). The check_marks and normalizer parts are
deferred to the marks lane (DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (879 web:, 879 rp:, 878 sbl:), the zone predicates are
   true exactly at the offset map's 12 zones (SBLGNT lacks 5:4; RP ships an alternate PA text at 7:53, 8:1-7 and
   8:9-11), the crosswalk moves no verse inside the book and is None outside it.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. John has no Hebrew device of any class, so a ported vector whose claim was TRUE in the source book is
   its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from John_rp.txt
   or John_sbl.txt and every WEB form from John_web_clean.txt at run time, never typed.
Writes only to a temporary directory. Exit 1 on any failure.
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
from john_lib import (GREEK_LAST_VERSE, LAST_VERSE, PA_ALTERNATE, SBL_ABSENT, SIGLA, collate, greek_to_web,  # noqa: E402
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


RP, SBL = tsv("John_rp.txt"), tsv("John_sbl.txt")
WEB = load_web_clean()   # John_web_clean.txt, '[fn]' markers kept

# 1. PROPERTY (exhaustive). L: ported=section 1 | the zone predicates are real now: true exactly at the 12 zones
ZONE = frozenset(SBL_ABSENT) | frozenset(PA_ALTERNATE)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": GREEK_LAST_VERSE}
WANT = {"web": 879, "rp": 879, "sbl": 878}
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, the zone predicate true exactly at its %d zone verses"
          % (kind, len(verses), len(space), len(zoned)),
          len(verses) == WANT[kind] and len(space) == 21 and not moved and zoned == ZONE & set(verses),
          [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names))
          for f in (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {tuple(int(x) for x in z["ref"].split(".")[1:]) for z in OMAP["zones"]}
check("offset map: 12 zones, offset 0 in each, equal to SBL_ABSENT | PA_ALTERNATE; zero offset throughout",
      len(OMAP["zones"]) == 12 and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ABSENT is 5:4 alone; PA_ALTERNATE is 7:53, 8:1-7 and 8:9-11 (8:8 is not a zone)",
      set(SBL_ABSENT) == {(5, 4)} and set(PA_ALTERNATE) == {(7, 53)} | {(8, v) for v in range(1, 12) if v != 8})
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), (21, LAST_VERSE[21] + 1)]
check("crosswalk is range-guarded: None outside the book", all(web_to_greek(*p) is None and greek_to_web(*p) is None
                                                               for p in outside))
check("witness facts: RP 879 and SBLGNT 878 verses, SBLGNT = RP less 5:4, RP keys = WEB keys, 0 Hebrew letters",
      len(RP) == 879 and len(SBL) == 878 and set(SBL) == set(RP) - set(SBL_ABSENT) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
check("SBLGNT double brackets: the opening one only at 7:53, the closing one only at 8:11",
      [p for p, t in sorted(SBL.items()) if "⟦" in t] == [(7, 53)]
      and [p for p, t in sorted(SBL.items()) if "⟧" in t] == [(8, 11)])
check("pmarks: 44 WEB footnote verses", len(load_pmarks()["web_footnote_verses"]) == 44)


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse John lacks."""
    return "%s:John.%d.%d-John.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: created | 1:18: RP reads 'the only begotten Son', SBLGNT 'only begotten God'
RP118, SBL118 = RP[(1, 18)], SBL[(1, 18)]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 1:18
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 1:18 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 1:18 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(1, 19)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # RP_Q opens with a one-letter word, so the cut is made in the second word
ROOT_IN = _w[1][1:-1]
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: created | 5:4 and PA fixtures: RP 5:4 (SBLGNT prints none), RP and SBLGNT 7:53 and 8:3
RP754 = first3(RP[(5, 4)])
RP753, SBL753B = first3(RP[(7, 53)]), first3(SBL[(7, 53)])
SBL753 = SBL753B.replace("⟦", "")
SBL83 = first3(SBL[(8, 3)])
check("PA and 5:4 fixtures: tiers as the vectors need; the SBLGNT 7:53 slice carries the opening double bracket",
      [collate(RP754, RP[(5, 4)]), collate(RP753, RP[(7, 53)]), collate(RP753, SBL[(7, 53)]),
       collate(SBL753, SBL[(7, 53)]), collate(SBL753, RP[(7, 53)]), collate(SBL83, SBL[(8, 3)]),
       collate(SBL83, RP[(8, 3)])] == ["byte", "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and SBL753B.startswith("⟦"), [RP754, RP753, SBL753B, SBL83])
WEB118 = " ".join(WEB[(1, 18)].split()[:4]).rstrip(",.;:")
RABBI = next(w for w in RP[(1, 38)].split() if unicodedata.normalize("NFD", w)[0] == "Ρ").rstrip(",.;·")
TRANSLIT = ["Rabbi", "Cephas", "Golgotha", RABBI]
check("transliteration fixtures: WEB 1:38 Rabbi, 1:42 Cephas, 19:17 Golgotha; RP 1:38 carries the Greek Rabbi",
      "Rabbi" in WEB[(1, 38)] and "Cephas" in WEB[(1, 42)] and "Golgotha" in WEB[(19, 17)]
      and collate(RABBI, RP[(1, 38)]) == "byte" and "[fn]" not in WEB118, [RABBI, WEB118])
# L: created | device fixtures: DOUBLE_AMEN members and non-members, the Greek formula, and a peri de from RP 16:11
DA = sorted(cs.DEVICE_PAIRS["DOUBLE_AMEN"])
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
AMEN_GK = cs.DOUBLE_AMEN.search(RP[DA_IN]).group(0)
PERI_DE = " ".join(RP[(16, 11)].split()[:2])
check("device fixtures: the outside verses exist and lie outside DOUBLE_AMEN_PAIRS; RP 16:11 opens with peri de",
      all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and unicodedata.normalize("NFC", "".join(ch for ch in unicodedata.normalize("NFD", PERI_DE)
                                               if not unicodedata.combining(ch))) == "περι δε",
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, PERI_DE])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "66"

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in John: the claim stays RED
    ("cs_puncta_web_4_20_red", ["web:John.4.20-John.4.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:John.8.12-John.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad
    ("cs_puncta_web_1_20_bad", ["web:John.1.20-John.1.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:John.4.5-John.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:John.4.1-John.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:John.4.2-John.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:John.6.1-John.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:John.7.1-John.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:John.7.1-John.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:John.4.10-John.4.10 = rp:John.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:John.4.10-John.4.10 = rp:John.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:John.15.3-John.15.3 = sbl:John.15.3"], None),
    ("cs_dual_sbl_bad", ["web:John.15.3-John.15.3 = sbl:John.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:John.11.2-John.11.2 = web:John.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:John.11.2-John.11.2 = web:John.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the MT qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:John.4.5-John.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:John.4.5-John.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:John.4.5-John.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:John.4.5-John.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:John.4.5-John.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 21, GREEK_LAST_VERSE[21] + 1)], "out of range for SBL"),
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:John.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:John.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:John.10.1-%d" % (GREEK_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:John.10.5-John.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:John.1.1-John.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:John.1.1-John.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:John.1.1-John.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:John.1.1-John.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:John.1.1-John.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:John.1.1-John.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:John.1.1-John.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:John.3.23-John.3.23 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:John.3.23-John.3.23 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:John.12.38-John.12.38 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:John.19.24-John.19.24 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:John.13.3-John.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:John.13.3-John.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:John.13.3-John.13.3 per minuscule 565"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:John.13.3-John.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: created | John's own other witnesses: P75, an uncial by name, a family, a version, an edition, PA placements
    ("cs_p75", ["web:John.1.1-John.1.1 per P75"], "cross-tradition material"),
    ("cs_bezae", ["rp:John.4.9-John.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_family_13", ["web:John.7.52-John.7.52 f13 places the passage elsewhere"], "cross-tradition material"),
    ("cs_peshitta", ["web:John.1.1-John.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:John.1.18-John.1.18 as Westcott and Hort print it"], "cross-tradition material"),
    ("cs_pa_after_7_36", ["rp:John.7.52-John.7.52 (some witnesses put the passage after John 7:36)"], "cross-tradition material"),
    ("cs_pa_after_luke", ["web:John.21.25-John.21.25 placed after Luke 21:38 in some witnesses"], "cross-tradition material"),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:John.1.1-John.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no John note layer); its denial passes
    ("cs_kq_dual_red", ["rp:John.4.9-John.4.9 = web:John.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:John.4.9-John.4.9 = web:John.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:John.7.1-John.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:John.7.1-John.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:John.14.21-John.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: created | 5:4: SBLGNT prints no 5:4, so an sbl: ref there is RED as a ref, a range end, a dual cite and a
    #    qualifier; web: and rp: 5:4 are good (listed as zone refs when undisclosed)
    ("cs_5_4_sbl_red", ["sbl:John.5.4"], "SBLGNT prints no 5:4"),  # sbl-face fixture
    ("cs_5_4_sbl_xx_red", [xx("sbl", 5, 4)], "SBLGNT prints no 5:4"),
    ("cs_5_4_sbl_range_end_red", ["sbl:John.5.1-John.5.4"], "SBLGNT prints no 5:4"),  # sbl-face fixture
    ("cs_5_4_sbl_range_across_ok", ["sbl:John.5.3-John.5.5"], None),
    ("cs_5_4_web_ok", ["web:John.5.4"], None),
    ("cs_5_4_rp_ok", ["rp:John.5.4"], None),
    ("cs_5_4_dual_sbl_red", ["web:John.5.4-John.5.4 = sbl:John.5.4"], "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_5_4_dual_rp_ok", ["web:John.5.4-John.5.4 = rp:John.5.4"], None),
    ("cs_5_4_reverse_sbl_red", ["sbl:John.5.4 = web:John.5.4"], "SBLGNT prints no 5:4"),  # sbl-face fixture
    ("cs_5_4_sbl_qualifier_red", ["web:John.5.4-John.5.4 (SBL 5:4)"], "which SBLGNT does not print"),
    ("cs_5_4_rp_qualifier_ok", ["web:John.5.4-John.5.4 (RP 5:4)"], None),
    # L: created | the PA: a bare zone ref is listed (WARN), never RED; 8:8 is not a zone; a range across the PA is
    #    judged by its endpoints
    ("cs_pa_bare_web_8_3_warn", ["web:John.8.3"], None),
    ("cs_pa_bare_web_8_8_ok", ["web:John.8.8"], None),
    ("cs_pa_bare_sbl_7_53_warn", ["sbl:John.7.53"], None),
    ("cs_pa_range_endpoints_ok", ["web:John.7.52-John.8.12"], None),
    # L: created | transliterated Semitic words fire no arm, in WEB refs and as Greek in an rp: ref
    ("cs_translit_rabbi_ok", ["web:John.1.38-John.1.38 Rabbi (transliterated)"], None),
    ("cs_translit_cephas_ok", ["web:John.1.42-John.1.42 Cephas (transliterated)"], None),
    ("cs_translit_golgotha_ok", ["web:John.19.17-John.19.17 Golgotha (transliterated)"], None),
    ("cs_translit_greek_rabbi_ok", ["rp:John.1.38-John.1.38 " + RABBI], None),
]
ZONE_WARN = [("cs_pa_bare_web_8_3_warn", True), ("cs_pa_bare_web_8_8_ok", False), ("cs_pa_bare_sbl_7_53_warn", True),
             ("cs_pa_range_endpoints_ok", False), ("cs_5_4_web_ok", True), ("cs_5_4_rp_ok", True),
             ("cs_5_4_dual_rp_ok", False), ("cs_5_4_rp_qualifier_ok", False), ("cs_no_zone_bare_web_4_5_ok", False)]
# L: created | the dual loop over every chapter's last verse (the source looped over its zones)
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:John.%d.%d = rp:John.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:John.%d.%d = sbl:John.%d.%d" % (c, last, c, last - 1)],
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
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P66 and the Vulgate agree; family 13 places "
              "the passage after Luke 21:38; the LXX of Isaiah lies behind the quotation (Swete, reference-only)",
              "boundary_evidence_refs": ["rp:John.12.38"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: created | CROSS: a positive and a negative for each class of John's other witnesses
CROSS_CASES = [("per P66", "(RP 7:5)"), ("per P75", "per RP 75"), ("Codex Bezae omits it", "Beza's edition"),
               ("ℵ reads", "N reads"), ("Θ reads", RP118.split()[0]), ("omitted by 05", "at 1:05"),
               ("f1 reads", "f2 reads"), ("family 13 reads", "family 12 reads"), ("the Peshitta", "the parish"),
               ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"), ("per Swete", "a sweet wine"),
               ("placed after Luke 21:38", "after Luke wrote"), ("after John 7:36", "after John.7.36"),
               ("placed at the end of the gospel", "placed in the court"),
               ("the Diatessaron", "Robinson-Pierpont"), ("the Freer gospels", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:John.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["John.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a John verse text or a John.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:John.1.10"),
        ("DOUBLE_AMEN", cs.DOUBLE_AMEN, "a double amen", "a non-double-amen saying"),
        ("DOUBLE_AMEN Greek", cs.DOUBLE_AMEN, AMEN_GK, PERI_DE),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "John writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:John.1.18", "web:John.1.18"),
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
# L: created | a transliterated Semitic word (Rabbi, Cephas, Golgotha; the Greek Rabbi) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS, cs.DOUBLE_AMEN)
for w in TRANSLIT:
    check("transliteration %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: created | the rp: witness is the RP running text: no non-docstring string of citation_sweep names PA.csv
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no PA.csv (no non-docstring string names it)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and "PA.csv" in n.value and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:John.1.18) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:John.1.19) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: created | 1:18: RP reads the Son, SBLGNT reads God inside its signs; each quote at each witness
    ("cs_118_rp_quote_at_sbl_red", "“%s” (sbl:John.1.18)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_118_sbl_quote_at_sbl_ok", "“%s” (sbl:John.1.18)" % SBL_Q, None),
    ("cs_118_sbl_quote_at_rp_red", "“%s” (rp:John.1.18)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:John.1.18)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:John.1.18)" % NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:John.1.18)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:John.1.18)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:John.1.18)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:John.1.18)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: John has no Aramaic text and no Qere; the 1:18 vectors above
    #    take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:John.1.18); then “%s” (rp:John.1.19)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:John.1.18) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: created | 5:4 and the PA: an sbl: binding at 5:4 cannot bind; a PA quote at rp: binds to the RP running text
#    only; an SBLGNT PA quote binds with and without its double bracket; the 1:18 WEB quote; the Greek Rabbi
ZP_VECTORS = [
    ("cs_q_5_4_at_sbl_red", "“%s” (sbl:John.5.4)" % RP754, "which SBLGNT does not print"),  # sbl-face fixture
    ("cs_q_5_4_at_rp_ok", "“%s” (rp:John.5.4)" % RP754, None),
    ("cs_q_pa_rp_at_rp_ok", "“%s” (rp:John.7.53)" % RP753, None),
    ("cs_q_pa_rp_at_sbl_red", "“%s” (sbl:John.7.53)" % RP753, "tier skeleton"),
    ("cs_q_pa_sbl_bracket_at_sbl_ok", "“%s” (sbl:John.7.53)" % SBL753B, None),
    ("cs_q_pa_sbl_nobracket_at_sbl_ok", "“%s” (sbl:John.7.53)" % SBL753, None),
    ("cs_q_pa_sbl_at_rp_red", "“%s” (rp:John.7.53)" % SBL753, "tier skeleton"),
    ("cs_q_pa_sbl_8_3_ok", "“%s” (sbl:John.8.3)" % SBL83, None),
    ("cs_q_pa_sbl_8_3_at_rp_red", "“%s” (rp:John.8.3)" % SBL83, "tier skeleton"),
    ("cs_q_rabbi_ok", "the address “%s” (rp:John.1.38)" % RABBI, None),
    ("cs_q_web_1_18_ok", "“%s” (web:John.1.18)" % WEB118, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no PA quote is listed as sigla_stripped", not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_pa_")],
      rep["sbl_sigla_stripped"])
_gq = cs.GREEK_QUOTE.search(SBL753B)
check("GREEK_QUOTE excludes the double brackets", _gq is not None and "⟦" not in _gq.group(0)
      and not cs.GREEK_QUOTE.search("⟦⟧"))
check("no PA verse carries an SBLGNT critical sign", not any(cs.SIGLA_RE.search(SBL[p]) for p in PA_ALTERNATE))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:John.1.5-John.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:John.8.10
    ("cs_puncta_denied_true_ok", ["rp:John.8.10-John.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:John.8.1-John.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: John has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:John.2.9-John.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:John.1.2-John.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:John.8.1-John.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:John.8.10-John.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:John.8.1-John.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:John.8.1-John.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:John.8.1-John.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:John.8.1-John.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:John.8.1-John.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:John.5.2-John.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:John.5.2-John.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:John.8.1-John.8.13 (puncta extraordinaria at 8:10 and 8:11, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:John.8.1-John.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:John.8.1-John.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:John.8.1-John.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:John.8.1-John.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:John.8.1-John.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:John.8.1-John.8.13 puncta extraordinaria (John.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:John.8.1-John.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:John.8.10-John.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:John.8.1-John.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:John.8.1-John.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:John.8.1-John.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:John.8.1-John.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:11, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no John witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:John.3.12-John.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no John witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:John.3.2-John.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:John.1.18). Later, “%s” (rp:John.1.19)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | John binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:John.1.18. Its next verse reads “%s” (rp:John.1.20)." % RP19, "bound to rp:John.1.20"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:John.1.18), “%s” (rp:John.1.19)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:John.1.18)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, with counts.
INV = json.loads((BOOK / "john_device_inventory.json").read_text(encoding="utf-8"))
CSC = INV["citation_sweep_constants"]


def _pairs(key):
    return frozenset(tuple(p) for p in CSC[key])


PAIR_KEYS = sorted(k for k in CSC if k.endswith("_PAIRS"))
FAMS = sorted({k[:-len("_PAIRS")] for k in PAIR_KEYS if not k.endswith(("_SBL_ONLY_PAIRS", "_PA_PAIRS"))})
check("inventory: 36 *_PAIRS keys = 12 families x (_PAIRS, _SBL_ONLY_PAIRS, _PA_PAIRS); DEVICE_FAMILIES = the 12",
      len(PAIR_KEYS) == 36 and len(FAMS) == 12 and tuple(FAMS) == cs.DEVICE_FAMILIES
      and all(f + s in CSC for f in FAMS for s in ("_PAIRS", "_SBL_ONLY_PAIRS", "_PA_PAIRS")), PAIR_KEYS)
for k in PAIR_KEYS:
    if k.endswith("_SBL_ONLY_PAIRS"):
        got = cs.DEVICE_SBL_ONLY_PAIRS.get(k[:-len("_SBL_ONLY_PAIRS")])
    elif k.endswith("_PA_PAIRS"):
        got = cs.DEVICE_PA_PAIRS.get(k[:-len("_PA_PAIRS")])
    else:
        got = cs.DEVICE_PAIRS.get(k[:-len("_PAIRS")])
    check("device constant %s == inventory (%d)" % (k, len(_pairs(k))), got == _pairs(k) == cs.PAIRSETS[k],
          sorted(got or []))
COUNTS = {"TRANSITION": 12, "FESTIVAL": 8, "DAY_SEQUENCE": 6, "DOUBLE_AMEN": 25, "SIGN_COUNT": 2,
          "EGO_EIMI_PREDICATE": 13, "EGO_EIMI_ABSOLUTE": 10, "FULFILMENT": 9, "BELOVED_DISCIPLE": 5,
          "PLACE_CLOSING": 3, "SPEECH_CLOSING": 12, "CLOSING_STATEMENT": 4}
check("device counts at the port; every _SBL_ONLY_PAIRS and _PA_PAIRS set is EMPTY",
      set(COUNTS) == set(FAMS) and all(len(_pairs(f + "_PAIRS")) == n for f, n in COUNTS.items())
      and all(not CSC[k] for k in PAIR_KEYS if k.endswith(("_SBL_ONLY_PAIRS", "_PA_PAIRS"))),
      {k: len(_pairs(k)) for k in PAIR_KEYS})
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker and frame keys are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges")))
check("only DOUBLE_AMEN carries a claim arm", cs.DEVICE_CLAIM_FAMILIES == ("DOUBLE_AMEN",)
      and set(cs.DEVICE_CLAIM_RX) == {"DOUBLE_AMEN"})
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "john_device_inventory.json").resolve())
_da = {name: {p for p, t in src.items() if cs.DOUBLE_AMEN.search(t)} for name, src in (("rp", RP), ("sbl", SBL), ("web", WEB))}
check("DOUBLE_AMEN formula verses: RP %d and SBLGNT %d, each == DOUBLE_AMEN_PAIRS (%d); WEB %d"
      % (len(_da["rp"]), len(_da["sbl"]), len(DA), len(_da["web"])),
      _da["rp"] == _da["sbl"] == set(DA) and len(DA) == 25 and not _da["web"])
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
    # L: ported=cal_onset_10_4_ok | a unit opening at a double amen: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("John.{id}-John.{id}"), "boundary_rationale": F("the onset is the double amen at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("John.{od}-John.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("John.{o3d}-John.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:John.{id}-John.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("John.{i2d}-John.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after a double amen
    ("cal_after_member_onset_ok", {"span": F("John.{o2d}-John.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a double amen")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the double amen at {o} opens the unit", "claims a double amen at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "John.{od} is a double amen", "claims a double amen at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "double amens at {i}, {i2} and {o2}", "claims a double amen at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a double amen", "claims a double amen at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a double amen, having a single amen"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-double-amen saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the double amen at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the double amen at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the gospel's structural double-amen test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:John.{od}-John.{od} (double amen; single-witness)", "claims a double amen at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:John.{od}-John.{id} (double amen at {o})", "claims a double amen at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:John.{od}-John.{od} (disclosure: not a double amen (a single amen), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:John.{i2d}-John.{i2d} (double amen; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:John.{od}-John.{id} (double amen; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:John.{od}-John.{od} (double amen; single-witness)", "claims a double amen at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside DOUBLE_AMEN_PAIRS; the English 'amen amen'
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:John.{id}) is the double amen at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a double amen at {o}") % AMEN_GK},
     F("claims a double amen at {o}")),
    FR("cal_amen_amen_inside_ok", "amen amen at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "amen amen at {o2} opens the discourse", "claims a double amen at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm (RP 16:11)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:John.16.11-John.16.11 (topic marker: peri de)"]}, None),
    ("dev_peri_de_greek_ok", {"boundary_rationale": "“%s” (rp:John.16.11) is a topic marker" % PERI_DE}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a double-amen onset", "claims a double amen at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the double amen ({o}) opens the unit", "claims a double amen at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a double amen"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the double amen at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the double amen at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a double amen would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the double amen ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a double amen at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the double amen at {o} opens no new saying", "claims a double amen at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the double amen at {o} but none of the other sayings", "claims a double amen at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the double amen at {o} is missing its second word",
       "claims a double amen at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a double amen at {o} would be expected, though none stands",
       "claims a double amen at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a double amen stands at {o} but none stands at {o3}", "claims a double amen at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the double amen at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "John.%d.%d-John.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == 879
      and not [p for p in rep["problems"] if p.startswith("dev_onset_")],
      [p for p in rep["problems"] if p.startswith("dev_onset_")][:3])

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:John.1.18-John.1.18 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:John.1.18-John.1.18 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:John.1.18-John.1.18 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:John.1.17-John.1.19 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:John.1.18-John.1.18 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:John.1.18-John.1.18 (cf. rp:John.1.19) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:John.1.18-John.1.18 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:John.1.18)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:John.1.18)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:John.1.18)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:John.1.18)" % RP_Q, None),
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
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in John
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | re-pointed to a John range (11.17-34)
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
#    against a Hebrew text; John has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from John_web_clean.txt at run time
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:John.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:John.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:John.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB[p].find("[fn]") > 40)
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:John.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:John.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:John.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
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
