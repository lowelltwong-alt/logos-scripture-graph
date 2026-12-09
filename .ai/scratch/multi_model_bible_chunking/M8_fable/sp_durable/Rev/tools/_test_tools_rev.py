#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Revelation arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from Romans' _test_tools_rom.py by _adapt_tools_rev.py with the extra spec of lane T1 (rev_p0_toolport_t1_a1#e1,
claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's number; every vector carries an 'L:'
comment naming its source vector id ('ported', re-pointed to Revelation text where it quoted Greek or cited a source
ref) or saying 'created' (written for this port). The check_marks and normalizer parts are deferred to the marks lane
(DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (404 web:, 404 rp:, 405 sbl:), the zone predicates are
   true exactly at the offset map's zones that space prints (13:1 on web: and rp:; 12:18 and 13:1 on sbl:), the
   crosswalk moves no verse inside the book and is None outside it and at 12:18, and 12:18 is a verse on sbl: only.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Revelation has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible
   book is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Rev_rp.txt or Rev_sbl.txt and every WEB form from Rev_web_clean.txt at run time, never typed.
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
from rev_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_LAST_VERSE, SBL_ONLY, SBL_SPLIT_REMAINDER, SIGLA,  # noqa: E402
                     collate, greek_to_web, load_pmarks, load_web_clean, sbl_prints, web_to_greek)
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


RP, SBL = tsv("Rev_rp.txt"), tsv("Rev_sbl.txt")
WEB = load_web_clean()   # Rev_web_clean.txt, '[fn]' markers kept; WEB prints no 12:18

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: the zone predicates are true exactly at the Revelation
#    zones each space prints (rev_lib SBL_ONLY | SBL_SPLIT_REMAINDER, equal to the offset map's zones)
ZONE = frozenset(SBL_ONLY) | frozenset(SBL_SPLIT_REMAINDER)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": SBL_LAST_VERSE}
WANT = {"web": 404, "rp": 404, "sbl": 405}
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if p not in SBL_ONLY and (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, 12:18 a verse on the sbl: face only, the zone predicate true "
          "exactly at its %d zone verses" % (kind, len(verses), len(space), len(zoned)),
          len(verses) == WANT[kind] and len(space) == 22 and not moved and zoned == ZONE & set(verses)
          and ((12, 18) in verses) == (kind == "sbl"), [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
check("zone predicates: true on a pair inside each zone kind (sbl_only_verse 12:18, sbl_split_remainder 13:1), false "
      "on pairs outside (12:17, 13:2, 22:21), for each predicate",
      all(f([p]) for f in _PREDS for p in ((12, 18), (13, 1)))
      and not any(f([p]) for f in _PREDS for p in ((12, 17), (13, 2), (22, 21))))
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {tuple(int(x) for x in z["ref"].split(".")[1:]) for z in OMAP["zones"]}
check("offset map: 2 zones (1 sbl_only_verse, 1 sbl_split_remainder), offset 0 in each, equal to SBL_ONLY | "
      "SBL_SPLIT_REMAINDER; zero offset throughout and identity_throughout false",
      len(OMAP["zones"]) == 2 and sorted(z["kind"] for z in OMAP["zones"]) == ["sbl_only_verse", "sbl_split_remainder"]
      and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ONLY is 12:18 alone; SBL_SPLIT_REMAINDER is 13:1 alone; citation_sweep's zone set is their union",
      set(SBL_ONLY) == {(12, 18)} and set(SBL_SPLIT_REMAINDER) == {(13, 1)} and cs.ZONE_PAIRS == ZONE)
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), (22, LAST_VERSE[22] + 1), (12, 18)]
check("crosswalk is range-guarded: None outside the book, at 22:22 and at 12:18; sbl_prints false outside the book and "
      "true at 12:18 and 13:1, which WEB and RP map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None for p in outside)
      and not any(sbl_prints(*p) for p in outside[:4]) and sbl_prints(12, 18) and sbl_prints(13, 1)
      and web_to_greek(13, 1) == (13, 1) == greek_to_web(13, 1))
check("witness facts: RP 404 and SBLGNT 405 verses, SBLGNT = RP plus 12:18, RP keys = WEB keys, 0 Hebrew letters",
      len(RP) == 404 and len(SBL) == 405 and set(SBL) == set(RP) | set(SBL_ONLY) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
_DB = chr(0x27e6) + chr(0x27e7)   # the double brackets, built by escape
check("double brackets: none in any Revelation witness (the predecessor's bracketed passage has no instance here)",
      not any(b in t for b in _DB for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_PM = load_pmarks()
check("pmarks: 49 WEB footnote verse keys, none of them 12:18; 65 RP verse-start pilcrows and 15 mid-verse pilcrows in "
      "11 verses (2:1 and 3:1 without a verse-start one); 128 WEB paragraph starts and 13 mid-verse; SBLGNT sign sites "
      "at 264 verses; 262 RP/SBLGNT differences; SBLGNT's own verse 12:18 and its split remainder 13:1",
      len(_PM["web_footnote_verses"]) == 49 and "Rev.12.18" not in _PM["web_footnote_verses"]
      and len(_PM["rp_paragraph_starts"]) == 65 and len(_PM["rp_paragraph_midverse_offsets"]) == 11
      and sum(len(v) for v in _PM["rp_paragraph_midverse_offsets"].values()) == 15
      and sorted(_PM["rp_paragraph_midverse_without_start"]) == ["Rev.2.1", "Rev.3.1"]
      and len(_PM["web_paragraph_starts"]) == 128 and len(_PM["web_paragraph_midverse"]) == 13
      and len(_PM["sbl_variant_sites"]) == 264 and len(_PM["rp_sbl_differences"]) == 262
      and _PM["sbl_only_verses"] == ["Rev.12.18"] and _PM["sbl_split_remainder"] == ["Rev.13.1"])


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse Revelation lacks."""
    return "%s:Rev.%d.%d-Rev.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the source's 1:19 fixtures, re-pointed | 1:13 (a verse in
# rp_sbl_differences, inside the WEB paragraph that opens at 1:12): RP and SBLGNT word it differently, and SBLGNT marks
# the variant with critical signs (a verse carrying an SBLGNT critical sign inside a quoted span)
Q = (1, 13)
RP118, SBL118 = RP[Q], SBL[Q]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 1:13
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 1:13 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 1:13 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(Q[0], Q[1] + 1)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # re-pointed: the longest word's root, as in the source (inside a word, so the run is
#    judged and fails at word bounds)
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the source's zone fixtures, re-pointed | the standing clause, sliced from each witness: RP 13:1's first 7
#    words (WEB and RP print the clause at the head of 13:1) and SBLGNT's 12:18 whole (it prints the clause as its own
#    verse); and two verses where RP and SBLGNT differ (2:4, 2:10: rp_sbl_differences), each witness's opening words
RP_CLAUSE = " ".join(RP[(13, 1)].split()[:7]).rstrip(",.;·")
SBL_CLAUSE = SBL[(12, 18)].rstrip(",.;·")
RP1424 = RP_CLAUSE   # the source's name for the zone quote, kept for the ported vectors
DIFF_A, DIFF_B = (2, 4), (2, 10)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}
check("standing-clause and differing-verse fixtures: tiers as the vectors need; 1:13, 2:4 and 2:10 are "
      "rp_sbl_differences verses; the clause is not byte-true to SBLGNT's 13:1, and 12:18 is no RP verse",
      [collate(RP_CLAUSE, RP[(13, 1)]), collate(SBL_CLAUSE, SBL[(12, 18)]), collate(RP_CLAUSE, SBL[(13, 1)]) != "byte",
       collate(SBL_CLAUSE, RP[(13, 1)]) != "byte", collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]),
       collate(SBLD, SBL[DIFF_A]), collate(SBLD, RP[DIFF_A]), collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "byte", True, True, "byte", "skeleton", "byte", "skeleton", "byte", "skeleton"]
      and {DIFF_A, DIFF_B, Q} <= _DIFFS and (12, 18) not in RP, [RP_CLAUSE, SBL_CLAUSE, RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[Q].split()[:4]).rstrip(",.;:")   # the 1:13 WEB opening (the source's name kept)
# L: ported=the source's transliteration fixtures, re-pointed | Semitic words in Revelation, sliced from RP: Abaddon
#    (9:11) and Harmagedon (16:16); the selectors are folded prefixes, the words themselves are sliced
ABBA = next(w for w in RP[(9, 11)].split() if cs.fold_greek(w).startswith(("αββαδ", "αβαδδ"))).rstrip(",.;·")
SABAOTH = next(w for w in RP[(16, 16)].split() if cs.fold_greek(w).startswith("αρμαγεδ")).rstrip(",.;·")
TRANSLIT = ["Abaddon", "Harmagedon", ABBA, SABAOTH]
check("Semitic-word fixtures: WEB 9:11 carries Abaddon; RP 9:11 and 16:16 carry Abaddon and Harmagedon in Greek "
      "letters, byte-true; WEB 1:13 sits inside the WEB paragraph opening at 1:12",
      "Abaddon" in WEB[(9, 11)] and collate(ABBA, RP[(9, 11)]) == "byte" and collate(SABAOTH, RP[(16, 16)]) == "byte"
      and "[fn]" not in WEB118 and "Rev.1.12" in _PM["web_paragraph_starts"]
      and "Rev.1.13" not in _PM["web_paragraph_starts"], [ABBA, SABAOTH, WEB118])
# L: ported=the source's device fixtures, re-pointed to TADE_LEGEI (an armed Revelation family, one member per
#    letter): members and non-members, and its Greek formula sliced from RP. The first member, 2:1, opens its chapter,
#    so the fixtures stand at the second and third members (2:8, 2:12)
MG_RX = cs.DEVICE_CLAIM_RX["TADE_LEGEI"][0]
DA = sorted(cs.DEVICE_PAIRS["TADE_LEGEI"])
DA_IN, DA2_IN = DA[1], DA[2]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the source's name, kept for the ported vectors: here the tade legei
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside TADE_LEGEI_PAIRS; the formula slice is byte-true to RP",
      all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not MG_RX.search(MG_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK])
# L: created | the letter opening with its mid-verse mark: RP 2:1 has no verse-start pilcrow and one mid-verse pilcrow,
#    before the tade legei; the quote is cut at word bounds from the mark's recorded offset (the mark itself is not in
#    the witness bytes). 7:5 carries two mid-verse pilcrows; its quote, cut from the first mark's offset, runs past the
#    second (the inventory's reading rule: the 7:5-8 offsets are pre-removal coordinates, so no raw offset is trusted
#    to a character: the cut snaps back to the start of the word the offset falls in, and the slice is collated)
_MO = _PM["rp_paragraph_midverse_offsets"]
_word_at = lambda t, off: t[t.rfind(" ", 0, off + 1) + 1:]   # from the start of the word the offset falls in
LETTER_Q = " ".join(_word_at(RP[(2, 1)], _MO["Rev.2.1"][0]).split()[:4]).rstrip(",.;·")
TRIBES_Q = " ".join(_word_at(RP[(7, 5)], _MO["Rev.7.5"][0]).split()[:7]).rstrip(",.;·")
# L: created | an SBLGNT-only device pair: VISION at 6:2 (SBLGNT's kai eidon, which RP does not print there), sliced
#    from SBLGNT with its critical signs
VISION_SBL = " ".join(SBL[(6, 2)].split()[:3]).rstrip(",.;·")
check("mark and SBLGNT-only fixtures: 2:1 has one mid-verse mark and no verse-start one, 7:5 two; each slice is byte-true "
      "to RP and the 2:1 slice opens with the tade legei; the VISION slice is byte-true to SBLGNT 6:2 and not to RP 6:2; "
      "6:2 is a VISION SBLGNT-only pair",
      len(_MO["Rev.2.1"]) == 1 and "Rev.2.1" in _PM["rp_paragraph_midverse_without_start"] and len(_MO["Rev.7.5"]) == 2
      and collate(LETTER_Q, RP[(2, 1)]) == "byte" and bool(MG_RX.search(LETTER_Q))
      and collate(TRIBES_Q, RP[(7, 5)]) == "byte" and collate(VISION_SBL, SBL[(6, 2)]) == "byte"
      and collate(VISION_SBL, RP[(6, 2)]) != "byte" and (6, 2) in cs.DEVICE_SBL_ONLY_PAIRS["VISION"],
      [LETTER_Q, TRIBES_Q, VISION_SBL])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "47"   # P47, a papyrus of Revelation

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | re-pointed to 4:10 (Revelation 4 has 11 verses); no puncta site in Revelation
    ("cs_puncta_web_4_10_red", ["web:Rev.4.10-Rev.4.10 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Rev.8.12-Rev.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad | re-pointed to 1:20 (Revelation 1 has 20 verses)
    ("cs_puncta_web_1_20_bad", ["web:Rev.1.20-Rev.1.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Rev.4.5-Rev.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Rev.4.1-Rev.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Rev.4.2-Rev.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Rev.6.1-Rev.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Rev.7.1-Rev.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Rev.7.1-Rev.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Rev.4.10-Rev.4.10 = rp:Rev.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Rev.4.10-Rev.4.10 = rp:Rev.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:Rev.15.3-Rev.15.3 = sbl:Rev.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Rev.15.3-Rev.15.3 = sbl:Rev.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Rev.11.2-Rev.11.2 = web:Rev.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Rev.11.2-Rev.11.2 = web:Rev.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the source's Hebrew-text qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Rev.4.5-Rev.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:Rev.4.5-Rev.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Rev.4.5-Rev.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Rev.4.5-Rev.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Rev.4.5-Rev.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 22, SBL_LAST_VERSE[22] + 1)], "out of range for SBL"),   # the last Revelation chapter is 22
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Rev.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Rev.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Rev.10.1-%d" % (SBL_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Rev.10.5-Rev.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Rev.1.1-Rev.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Rev.1.1-Rev.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:Rev.1.1-Rev.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Rev.1.1-Rev.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Rev.1.1-Rev.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Rev.1.1-Rev.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Rev.1.1-Rev.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version
    ("cs_version_vulgate", ["web:Rev.3.22-Rev.3.22 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition
    ("cs_edition_na28", ["web:Rev.3.22-Rev.3.22 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:Rev.10.6-Rev.10.6 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Rev.15.2-Rev.15.2 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Rev.13.3-Rev.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Rev.13.3-Rev.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Rev.13.3-Rev.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Rev.13.3-Rev.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the source's created other-witness vectors (cs_p75, cs_p46, cs_p61, cs_bezae, cs_boernerianus,
    #    cs_marcion, cs_peshitta, cs_westcott and its four placement vectors), re-pointed: the Apocalypse's papyri, a
    #    majuscule and a Gregory-Aland number, its commentators, an edition, a version. The source's Pauline witnesses
    #    and its placement and short-form vectors are disabled: Revelation has no such passage (CROSS drops them)
    ("cs_p75", ["web:Rev.1.1-Rev.1.1 per P75"], "cross-tradition material"),
    ("cs_p47", ["web:Rev.16.1-Rev.16.1 per P47"], "cross-tradition material"),
    ("cs_p115", ["rp:Rev.16.21-Rev.16.21 per P115"], "cross-tradition material"),
    ("cs_bezae", ["rp:Rev.4.9-Rev.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_alexandrinus", ["rp:Rev.14.20-Rev.14.20 Alexandrinus leaves a gap here"], "cross-tradition material"),
    ("cs_ga_046", ["sbl:Rev.13.3-Rev.13.3 omitted by 046"], "cross-tradition material"),
    ("cs_andreas", ["web:Rev.14.20-Rev.14.20 Andreas' commentary divides here"], "cross-tradition material"),
    ("cs_oecumenius", ["rp:Rev.20.4-Rev.20.4 per Oecumenius"], "cross-tradition material"),
    ("cs_erasmus", ["web:Rev.22.19-Rev.22.19 as Erasmus printed it"], "cross-tradition material"),
    ("cs_peshitta", ["web:Rev.1.1-Rev.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Rev.1.13-Rev.1.13 as Westcott and Hort print it"], "cross-tradition material"),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Rev.1.1-Rev.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Revelation note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Rev.4.9-Rev.4.9 = web:Rev.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Rev.4.9-Rev.4.9 = web:Rev.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Rev.7.1-Rev.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Rev.7.1-Rev.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Rev.14.20-Rev.14.20 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the source's created sbl-absent vectors, re-pointed to 12:18 | SBLGNT alone prints 12:18, so sbl: 12:18 is
    #    a verse (listed as a zone ref), and a web:, rp: or bare ref there names no verse: RED as a ref, a range end, a
    #    dual cite and a WEB qualifier. A range whose end names no verse is refused, never clamped
    ("cs_12_18_sbl_ok", ["sbl:Rev.12.18"], None),
    ("cs_12_18_sbl_xx_ok", [xx("sbl", 12, 18)], None),
    ("cs_12_18_web_red", ["web:Rev.12.18"], "out of range for WEB"),
    ("cs_12_18_rp_red", ["rp:Rev.12.18"], "out of range for RP"),
    ("cs_12_18_bare_red", ["Rev.12.18"], "non-Rev or malformed ref"),
    ("cs_12_18_rp_range_end_red", ["rp:Rev.12.13-Rev.12.18"], "range END out of range"),
    ("cs_12_18_web_range_end_red", ["web:Rev.12.13-Rev.12.18"], "range END out of range"),
    ("cs_12_18_sbl_range_end_ok", ["sbl:Rev.12.13-Rev.12.18"], None),
    ("cs_12_17_13_1_sbl_range_ok", ["sbl:Rev.12.17-Rev.13.1"], None),
    ("cs_12_17_13_1_rp_range_ok", ["rp:Rev.12.17-Rev.13.1"], None),
    ("cs_12_17_13_1_web_range_ok", ["web:Rev.12.17-Rev.13.1"], None),
    ("cs_12_18_reverse_web_red", ["sbl:Rev.12.18 = web:Rev.12.18"], "which has no WEB verse"),
    ("cs_12_18_web_qualifier_red", ["sbl:Rev.12.18 (WEB 12:18)"], "which has no WEB verse"),
    ("cs_12_18_dual_sbl_red", ["web:Rev.12.17-Rev.12.17 = sbl:Rev.12.18"], "dual-cite arithmetic wrong"),
    ("cs_12_18_dual_rp_red", ["web:Rev.12.17-Rev.12.17 = rp:Rev.12.18"], "dual-cite arithmetic wrong"),
    ("cs_12_18_sbl_qualifier_red", ["web:Rev.12.17-Rev.12.17 (SBL 12:18)"], "Greek qualifier wrong"),
    # L: created | 13:1 is a verse on every face (SBLGNT's lacks the standing clause): listed as a zone ref when
    #    undisclosed, not listed when a dual cite or qualifier discloses it
    ("cs_13_1_web_ok", ["web:Rev.13.1"], None),
    ("cs_13_1_rp_ok", ["rp:Rev.13.1"], None),
    ("cs_13_1_sbl_ok", ["sbl:Rev.13.1"], None),
    ("cs_13_1_dual_sbl_ok", ["web:Rev.13.1-Rev.13.1 = sbl:Rev.13.1"], None),
    ("cs_13_1_rp_qualifier_ok", ["web:Rev.13.1-Rev.13.1 (RP 13:1)"], None),
    ("cs_13_1_reverse_ok", ["sbl:Rev.13.1 = web:Rev.13.1"], None),
    # L: created | 22:21 is the book's last verse; 22:22 names no verse on any face; a range ending there is refused
    ("cs_22_21_web_ok", ["web:Rev.22.21"], None),
    ("cs_22_22_web_red", ["web:Rev.22.22"], "out of range for WEB"),
    ("cs_22_22_sbl_red", ["sbl:Rev.22.22"], "out of range for SBL"),
    ("cs_22_22_range_end_red", ["web:Rev.22.20-Rev.22.22"], "range END out of range"),
    ("cs_bare_web_12_17_ok", ["web:Rev.12.17"], None),
    ("cs_13_2_web_ok", ["web:Rev.13.2"], None),
    # L: ported=cs_dox_range_endpoints_ok | re-pointed: a range that crosses the zone with both endpoints outside it
    #    (12:17 and 13:2) is not listed: the zone predicates read a ref's start and end only
    ("cs_zone_range_endpoints_ok", ["web:Rev.12.17-Rev.13.2"], None),
    # L: created (the Fable T1B ruling on T1A1 D4) | the tail of a ref entry: a further ref must name a verse on its own
    #    face (a bare one on the entry's own face), and a range is joined by a plain hyphen only
    ("cs_tail_endash_end_red", ["web:Rev.12.13–Rev.12.18"], "names no verse on its own face"),
    ("cs_tail_list_member_red", ["web:Rev.12.16, Rev.12.17, Rev.12.18"], "names no verse on its own face"),
    ("cs_tail_and_rp_red", ["rp:Rev.12.17 and rp:Rev.12.18"], "names no verse on its own face"),
    ("cs_tail_endash_short_red", ["web:Rev.12.13–17"], "joined by a dash other than a plain hyphen"),
    ("cs_tail_list_ok", ["web:Rev.12.15, Rev.12.16, Rev.12.17"], None),
    ("cs_tail_sbl_bare_12_18_ok", ["sbl:Rev.12.17 and Rev.12.18"], None),
    # L: ported=the source's created transliteration vectors, re-pointed | Semitic words in Revelation: Abaddon (9:11)
    #    and Harmagedon (16:16), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_abba_ok", ["web:Rev.9.11-Rev.9.11 Abaddon (transliterated)"], None),
    ("cs_translit_sabaoth_ok", ["web:Rev.16.16-Rev.16.16 Harmagedon (transliterated)"], None),
    ("cs_translit_greek_abba_ok", ["rp:Rev.9.11-Rev.9.11 " + ABBA], None),
    ("cs_translit_greek_sabaoth_ok", ["rp:Rev.16.16-Rev.16.16 " + SABAOTH], None),
]
ZONE_WARN = [("cs_12_18_sbl_ok", True), ("cs_12_18_sbl_range_end_ok", True), ("cs_12_17_13_1_sbl_range_ok", True),
             ("cs_12_17_13_1_rp_range_ok", True), ("cs_12_17_13_1_web_range_ok", True), ("cs_13_1_web_ok", True),
             ("cs_13_1_rp_ok", True), ("cs_13_1_sbl_ok", True), ("cs_13_1_dual_sbl_ok", False),
             ("cs_13_1_rp_qualifier_ok", False), ("cs_13_1_reverse_ok", False), ("cs_bare_web_12_17_ok", False),
             ("cs_13_2_web_ok", False), ("cs_22_21_web_ok", False), ("cs_no_zone_bare_web_4_5_ok", False),
             ("cs_zone_range_endpoints_ok", False)]
# L: created | the dual loop over every chapter's last verse (the source looped over its zones)
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Rev.%d.%d = rp:Rev.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Rev.%d.%d = sbl:Rev.%d.%d" % (c, last, c, last - 1)],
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
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P47 and the Vulgate agree; Andreas' "
              "commentary divides the text here and Erasmus printed the close from the Latin; the LXX of Isaiah lies "
              "behind the allusion (Swete, reference-only)", "boundary_evidence_refs": ["rp:Rev.10.6"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: created (the Fable T1B ruling on T1A1 D5) | a Rev ref written in a prose field must name a verse on its own face,
#    quote-bound or not: a bare one is read on the WEB face, a range at both ends
PROSE_REF_ROWS = [("cs_prose_ref_web_12_18_red", "See web:Rev.12.18 for the standing clause.", "names no verse on its own face"),
                  ("cs_prose_ref_bare_12_18_red", "See Rev.12.18 for the standing clause.", "names no verse on its own face"),
                  ("cs_prose_ref_rp_range_end_red", "The unit rp:Rev.12.13-Rev.12.18 closes there.", "names no verse on its own face"),
                  ("cs_prose_ref_22_22_red", "The book ends at web:Rev.22.22.", "names no verse on its own face"),
                  ("cs_prose_ref_sbl_12_18_ok", "SBLGNT prints the standing clause as sbl:Rev.12.18.", None),
                  ("cs_prose_ref_sbl_range_ok", "The verses sbl:Rev.12.17-Rev.12.18 hold it in SBLGNT.", None),
                  ("cs_prose_ref_real_ok", "See web:Rev.12.17 and Rev.13.1, and rp:Rev.22.21.", None)]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in PROSE_REF_ROWS], "cs_prose_refs")
expect_rows(rep, PROSE_REF_ROWS)
# L: created | CROSS: a positive and a negative for each class of Revelation's other witnesses
CROSS_CASES = [("per P47", "(RP 4:7)"), ("per P115", "per RP 115"), ("Codex Alexandrinus omits it", "Alex's edition"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 046", "at 1:04"),
               ("Andreas' commentary", "Andrea's commentary"), ("Origen's commentary", "the origin of the commentary"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("Oecumenius reads", "the ecumenical reading"),
               ("as Erasmus printed it", "as the eras passed"), ("the Complutensian", "the complete text"),
               ("per Primasius", "the primary reading"), ("the TR reads", "the tree reads"),
               ("the Diatessaron", "Robinson-Pierpont"), ("the Freer manuscript", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Rev.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["Rev.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Rev verse text or a Rev.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Rev.1.10"),
        ("TADE_LEGEI", MG_RX, "a tade legei", "a non-tade-legei formula"),
        ("TADE_LEGEI Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Rev writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Rev.1.19", "web:Rev.1.19"),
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
# L: created | a Semitic word (Abaddon, Harmagedon; in Greek letters, sliced from RP) fires no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT:
    check("Semitic word %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the source's created alternate-text-file check, re-pointed | citation_sweep reads only Revelation files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)(?<![a-z])(?:rom|john|1cor|dan|ezek)(?:_|\.txt|\.json|/)|\.csv\b", n.value) and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Rev.1.13) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Rev.1.14) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created 1:18 vectors, re-pointed | 1:13: each witness's word order, each quote at
    #    each witness
    ("cs_1_13_rp_quote_at_sbl_red", "“%s” (sbl:Rev.1.13)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_1_13_sbl_quote_at_sbl_ok", "“%s” (sbl:Rev.1.13)" % SBL_Q, None),
    ("cs_1_13_sbl_quote_at_rp_red", "“%s” (rp:Rev.1.13)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Rev.1.13)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Rev.1.13)" % NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Rev.1.13)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Rev.1.13)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Rev.1.13)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Rev.1.13)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Revelation has no second-language text and no note layer; the
    #    1:13 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Rev.1.13); then “%s” (rp:Rev.1.14)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Rev.1.13) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the source's created zone-quote vectors, re-pointed to the standing clause | RP's form binds to rp: 13:1,
#    SBLGNT's to sbl: 12:18, never across: SBLGNT's 13:1 lacks the clause, and rp: 12:18 (or a range ending there)
#    names no verse and cannot bind. 2:4 and 2:10 (rp_sbl_differences): each witness's words bind to their own witness
#    and fail the other. The source's two double-bracket vectors are disabled: no Revelation witness prints a double
#    bracket (section 1). The Greek Abaddon and Harmagedon; a WEB quote at 1:13 (inside its WEB paragraph); the letter
#    opening with its mid-verse mark; 7:5 across its two mid-verse marks; VISION's SBLGNT-only 6:2
ZP_VECTORS = [
    ("cs_q_clause_rp_at_rp_13_1_ok", "“%s” (rp:Rev.13.1)" % RP_CLAUSE, None),
    ("cs_q_clause_sbl_at_sbl_12_18_ok", "“%s” (sbl:Rev.12.18)" % SBL_CLAUSE, None),
    ("cs_q_clause_rp_at_sbl_13_1_red", "“%s” (sbl:Rev.13.1)" % RP_CLAUSE, "does not collate against any nearby cited ref"),
    ("cs_q_clause_sbl_at_rp_13_1_red", "“%s” (rp:Rev.13.1)" % SBL_CLAUSE, "does not collate against any nearby cited ref"),
    ("cs_q_clause_rp_at_rp_12_18_red", "“%s” (rp:Rev.12.18)" % RP_CLAUSE, "which names no verse on its own face"),
    ("cs_q_clause_rp_range_end_red", "“%s” (rp:Rev.12.13-Rev.12.18)" % RP_CLAUSE, "which names no verse on its own face"),
    ("cs_q_clause_sbl_across_ok", "“%s” (sbl:Rev.12.17-Rev.13.1)" % SBL_CLAUSE, None),
    ("cs_q_clause_rp_across_ok", "“%s” (rp:Rev.12.17-Rev.13.1)" % RP_CLAUSE, None),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Rev.2.4)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Rev.2.4)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Rev.2.4)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Rev.2.4)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Rev.2.10)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Rev.2.10)" % SBLD2, "tier skeleton"),
    ("cs_q_abba_ok", "the name “%s” (rp:Rev.9.11)" % ABBA, None),
    ("cs_q_sabaoth_ok", "the place “%s” (rp:Rev.16.16)" % SABAOTH, None),
    ("cs_q_web_1_13_ok", "“%s” (web:Rev.1.13)" % WEB118, None),
    ("cs_q_letter_opening_mark_ok", "“%s” (rp:Rev.2.1) opens the letter after the mark" % LETTER_Q, None),
    ("cs_q_tribes_two_marks_ok", "“%s” (rp:Rev.7.5)" % TRIBES_Q, None),
    ("cs_q_vision_sbl_only_ok", "“%s” (sbl:Rev.6.2)" % VISION_SBL, None),
    ("cs_q_vision_sbl_only_at_rp_red", "“%s” (rp:Rev.6.2)" % VISION_SBL, "does not collate against any nearby cited ref"),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no standing-clause, differing-verse or mark quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_")], rep["sbl_sigla_stripped"])
_gq = list(cs.GREEK_QUOTE.finditer(_DB[0] + RP1424 + _DB[1]))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Revelation witness prints one)",
      _gq and not any(_DB[0] in m.group(0) or _DB[1] in m.group(0) for m in _gq) and not cs.GREEK_QUOTE.search(_DB))
check("SBLGNT prints every verse RP prints, and 12:18 besides, so every RP verse has its SBLGNT counterpart",
      all(p in SBL for p in RP) and (12, 18) in SBL)

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Rev.1.5-Rev.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Rev.8.10 (the source's ref, numerals kept; 8:10 exists in Revelation)
    ("cs_puncta_denied_true_ok", ["rp:Rev.8.10-Rev.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Rev.8.1-Rev.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Revelation has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Rev.2.9-Rev.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Rev.1.2-Rev.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Rev.8.1-Rev.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Rev.8.10-Rev.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Rev.8.1-Rev.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Rev.8.1-Rev.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Rev.8.1-Rev.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Rev.8.1-Rev.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Rev.8.1-Rev.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Rev.5.2-Rev.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Rev.5.2-Rev.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:Rev.8.1-Rev.8.13 (puncta extraordinaria at 8:10 and 8:12, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Rev.8.1-Rev.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Rev.8.1-Rev.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Rev.8.1-Rev.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Rev.8.1-Rev.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Rev.8.1-Rev.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Rev.8.1-Rev.8.13 puncta extraordinaria (Rev.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Rev.8.1-Rev.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Rev.8.10-Rev.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Rev.8.1-Rev.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Rev.8.1-Rev.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Rev.8.1-Rev.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Rev.8.1-Rev.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:12, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Revelation witness carries a Masoretic paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Rev.3.12-Rev.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Revelation witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Rev.3.2-Rev.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Rev.1.13). Later, “%s” (rp:Rev.1.14)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Rev.1.13. Its next verse reads “%s” (rp:Rev.1.15)." % RP19, "bound to rp:Rev.1.15"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Rev.1.13), “%s” (rp:Rev.1.14)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Rev.1.13)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "rev_device_inventory.json").read_text(encoding="utf-8"))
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
check("device counts equal the inventory's own claim_arm_evidence sbl_only_pairs, family by family",
      all(len(_pairs(f + "_SBL_ONLY_PAIRS")) == EV[f]["sbl_only_pairs"] for f in FAMS),
      {f: (len(_pairs(f + "_SBL_ONLY_PAIRS")), EV[f]["sbl_only_pairs"]) for f in FAMS})
_SBL_ONLY = {f: sorted(_pairs(f + "_SBL_ONLY_PAIRS")) for f in FAMS if _pairs(f + "_SBL_ONLY_PAIRS")}
check("the non-empty _SBL_ONLY_PAIRS sets are exactly the inventory's (%s), and no armed family has one" % _SBL_ONLY,
      {f: sorted(v) for f, v in cs.DEVICE_SBL_ONLY_PAIRS.items() if v} == _SBL_ONLY
      and not set(_SBL_ONLY) & set(cs.DEVICE_CLAIM_FAMILIES))
check("split_zone_hits is no *_PAIRS key and is EMPTY (no family formula stands in the standing clause); no armed "
      "family has a split-zone hit or a pair at 12:18 or 13:1",
      "split_zone_hits" not in cs.PAIRSETS and CSC["split_zone_hits"] == {} and cs.SPLIT_ZONE_HITS == {}
      and not any(EV[f]["split_zone_hit"] or cs.DEVICE_PAIRS[f] & ZONE for f in cs.DEVICE_CLAIM_FAMILIES))
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessors' topic-marker, frame and double-amen keys, and the source's closing-passage hit key, are absent "
      "from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS"))
      and not [k for k in CSC if k.endswith("_hits") and k != "split_zone_hits"])
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, none with an "
      "SBLGNT-only pair (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES) == set(cs.DEVICE_CLAIM_ARMED)
      and all(EV[f]["closed_formula_clean"] and EV[f]["sbl_only_pairs"] == 0 for f in cs.DEVICE_CLAIM_FAMILIES),
      cs.DEVICE_CLAIM_FAMILIES)
_SRCC = CSC["rom_claim_families_measured_on_rev"]
check("the source port's armed families carry no arm here: each stands in 0 RP and 0 SBLGNT verses of Revelation (the "
      "inventory's measurement); the shared name GRACE_BENEDICTION is armed on Revelation's own formula, not the source's",
      all(v["count_rp"] == 0 and v["count_sbl"] == 0 for v in _SRCC.values())
      and not (set(_SRCC) - {"GRACE_BENEDICTION"}) & set(cs.DEVICE_CLAIM_RX)
      and all(p not in cs.DEVICE_CLAIM_RX["GRACE_BENEDICTION"][0].pattern.replace("\\W+", " ")
              for p in _SRCC["GRACE_BENEDICTION"]["pattern"]))
check("the double-amen arm is removed (no instance in Revelation)",
      not hasattr(cs, "DOUBLE_AMEN") and "DOUBLE_AMEN" not in cs.DEVICE_CLAIM_RX)
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "rev_device_inventory.json").resolve())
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
check("the double amen and the topic marker peri de stand in 0 RP and 0 SBLGNT verses of Revelation",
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
    # L: ported=cal_onset_10_4_ok | a unit opening at a tade legei: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Rev.{id}-Rev.{id}"), "boundary_rationale": F("the onset is the tade legei at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Rev.{od}-Rev.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Rev.{o3d}-Rev.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Rev.{id}-Rev.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Rev.{i2d}-Rev.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after a tade legei
    ("cal_after_member_onset_ok", {"span": F("Rev.{o2d}-Rev.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a tade legei")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the tade legei at {o} opens the unit", "claims a tade legei at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Rev.{od} is a tade legei", "claims a tade legei at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "tade legei at {i}, {i2} and {o2}", "claims a tade legei at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a tade legei", "claims a tade legei at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a tade legei, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-tade-legei saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the tade legei at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the tade legei at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the letter's structural tade-legei test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Rev.{od}-Rev.{od} (tade legei; single-witness)", "claims a tade legei at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Rev.{od}-Rev.{id} (tade legei at {o})", "claims a tade legei at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Rev.{od}-Rev.{od} (disclosure: not a tade legei (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Rev.{i2d}-Rev.{i2d} (tade legei; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Rev.{od}-Rev.{id} (tade legei; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Rev.{od}-Rev.{od} (tade legei; single-witness)", "claims a tade legei at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside TADE_LEGEI_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Rev.{id}) is the tade legei at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a tade legei at {o}") % AMEN_GK},
     F("claims a tade legei at {o}")),
    FR("cal_amen_amen_inside_ok", "tadē legei at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "tadē legei at {o2} opens the discourse", "claims a tade legei at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm (16:11, an arbitrary verse)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Rev.16.11-Rev.16.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | disabled: peri de stands in 0 RP and 0 SBLGNT verses of Revelation (section 7
    #    asserts the 0), so no Greek slice exists. Created in its place: the removed double-amen arm (0 / 0 in
    #    Revelation): an English double-amen claim meets no arm, at a TADE_LEGEI member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Rev.{id}-Rev.{id} (double amen; single-witness)")]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a tade-legei onset", "claims a tade legei at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the tade legei ({o}) opens the unit", "claims a tade legei at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a tade legei"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the tade legei at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the tade legei at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a tade legei would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the tade legei ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a tade legei at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the tade legei at {o} opens no new saying", "claims a tade legei at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the tade legei at {o} but none of the other sayings", "claims a tade legei at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the tade legei at {o} is missing its second word",
       "claims a tade legei at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a tade legei at {o} would be expected, though none stands",
       "claims a tade legei at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a tade legei stands at {o} but none stands at {o3}", "claims a tade legei at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the tade legei at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Rev.%d.%d-Rev.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == sum(LAST_VERSE.values()) == 404
      and not [p for p in rep["problems"] if p.startswith("dev_onset_")],
      [p for p in rep["problems"] if p.startswith("dev_onset_")][:3])
# L: created | a row span whose start or end names no WEB verse, or whose end precedes its start, is refused, never
#    clamped (the Fable ruling on T2; check_tiling.py refuses the same spans); an sbl: span is not in X-X form
SPAN_ROWS = [("span_12_13_12_18_red", {"span": "Rev.12.13-Rev.12.18"}, "span END names no WEB verse"),
             ("span_22_20_22_22_red", {"span": "Rev.22.20-Rev.22.22"}, "span END names no WEB verse"),
             ("span_backwards_red", {"span": "Rev.13.2-Rev.13.1"}, "span END precedes its start"),
             ("span_12_17_13_1_ok", {"span": "Rev.12.17-Rev.13.1"}, None),
             ("span_sbl_face_red", {"span": "sbl:Rev.12.18-Rev.12.18"}, "span not in full X-X form")]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in SPAN_ROWS], "spans")
expect_rows(rep, SPAN_ROWS)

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
                     "“%s” is the formula at %d:%d (rp:Rev.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Rev.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Rev.1.13-Rev.1.13 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Rev.1.13-Rev.1.13 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Rev.1.13-Rev.1.13 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Rev.1.12-Rev.1.14 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Rev.1.13-Rev.1.13 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Rev.1.13-Rev.1.13 (cf. rp:Rev.1.14) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Rev.1.13-Rev.1.13 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Rev.1.13)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Rev.1.13)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Rev.1.13)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Rev.1.13)" % RP_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in S10B_CS_REFS]
            + [{"decision_id": d, "boundary_rationale": t} for d, t, _ in S10B_CS_PROSE], "tf2b_cs")
expect_rows(rep, S10B_CS_REFS + S10B_CS_PROSE)
check("cs_tf2b_s1_06_sign_free_in_ref: in sbl_sigla_stripped",
      any(x.startswith("cs_tf2b_s1_06_sign_free_in_ref:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
# L: ported=S10B_REG | every register vector verbatim: the register words are book-neutral prose
S10B_REG = [
    ("reg_tf2b_originally_drafted", {"strongest_rejected_alternative": "the span as originally drafted ran to 7:17"}, "author_wave_register_s1_05"),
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
    # L: ported=reg_e5_prior_range_reading | re-pointed to 9:14-16 (Revelation 9 has 21 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:14-16 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | re-pointed to the range 11.7-14 (Revelation 11 has 19 verses)
    ("reg_e5_former_two_words_span", {"device_notes": "the former single 11.7-14 span"}, "author_wave_register_s1_05"),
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
#    against a Hebrew text; Revelation has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Rev_web_clean.txt at run time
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Rev.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Rev.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Rev.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # a footnote marker well inside its verse
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Rev.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Rev.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Rev.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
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
