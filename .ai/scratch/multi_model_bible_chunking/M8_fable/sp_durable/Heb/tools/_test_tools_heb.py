#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Hebrews arms of citation_sweep.py (and the register and WEB-quote checks).

Port lineage: ported from Romans' _test_tools_rom.py (itself from John's) by _adapt_tools_heb.py with the extra spec
of lane T1 (heb_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's
number; every vector carries an 'L:' comment naming its source vector id ('ported', re-pointed to Hebrews text where it
quoted Greek or cited a predecessor ref) or saying 'created' (written for this port). The check_marks and normalizer
parts are deferred to the marks lane (DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (303 web:, 303 rp:, 303 sbl:), the zone predicates are
   False everywhere (heb_lib's zone set is empty, as the offset map's 0 zones), the crosswalk moves no verse inside the
   book and is None outside it, and 13:26 and 14:1 are in no space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Hebrews has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible
   book is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Heb_rp.txt or Heb_sbl.txt and every WEB form from Heb_web_clean.txt at run time, never typed.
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
from heb_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SIGLA, WEB_EMPTY, collate, greek_to_web,  # noqa: E402
                     load_pmarks, load_web_clean, sbl_prints, skeleton, web_to_greek)
import citation_sweep as cs  # noqa: E402

results = []
DEFERRED_TO_MARKS_LANE = ["CM_VECTORS (section 2)", "PUNCTA2_CM (4)", "T1_CM (5)", "T2_CM (6)", "R4II_CM (8)",
                          "T4_CM (9)", "E4_CM (9b)", "S10B_CM (10b)", "S10C_CM (10c)",
                          "normalize_greek_in_json.py vectors (3, 5, 6, 10b)"]


SECTION = "0"   # Heb T1 (created): each check records the section it runs in; the summary counts them per section


def check(name, ok, detail=None):
    entry = {"check": name, "ok": bool(ok), "section": SECTION}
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


RP, SBL = tsv("Heb_rp.txt"), tsv("Heb_sbl.txt")
WEB = load_web_clean()   # Heb_web_clean.txt, '[fn]' markers kept; every footnote marker sits inside a verse

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: Hebrews has no zone (heb_lib SBL_ABSENT | WEB_EMPTY is
#    empty, as the offset map's 0 zones), so each zone predicate is False at every verse of every space; the crosswalk
#    moves no verse; 13:26 and 14:1 are in no space
SECTION = "1"
ZONE = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": GREEK_LAST_VERSE}
WANT = {"web": 303, "rp": 303, "sbl": 303}   # MEASURED: verse_inventory.json and web_greek_verse_check.json
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, 13:26 and 14:1 not verses, the zone predicate true at %d verses"
          % (kind, len(verses), len(space), len(zoned)),
          len(verses) == WANT[kind] and len(space) == 13 and not moved and not zoned and not ZONE
          and (13, 26) not in verses and (14, 1) not in verses, [len(verses), moved[:3], sorted(zoned)[:5]])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
check("zone predicates: False at the first and last verses, at every allocation-seam verse, and at 13:26 and 14:1, "
      "for each predicate",
      not any(f([p]) for f in _PREDS for p in ((1, 1), (1, 2), (3, 9), (3, 10), (12, 22), (12, 23), (13, 25), (13, 26),
                                                (14, 1))))
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
check("offset map: 0 zones, ref offset zero throughout and identity_throughout true; heb_lib's zone set and "
      "citation_sweep's ZONE_PAIRS are empty to match",
      OMAP["zones"] == [] and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is True
      and not ZONE and cs.ZONE_PAIRS == ZONE, OMAP.get("zones"))
check("SBL_ABSENT and WEB_EMPTY are empty (kept for parity)", not SBL_ABSENT and not WEB_EMPTY)
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), (13, LAST_VERSE[13] + 1), (13, 26), (14, 1)]
check("crosswalk is range-guarded: None outside the book (13:26, 14:1, verse 0, one past a chapter's end); sbl_prints "
      "false there and true at every verse of the book",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and all(sbl_prints(c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)))
check("witness facts: RP 303 and SBLGNT 303 verses, RP keys = SBLGNT keys = WEB keys, 0 Hebrew letters",
      len(RP) == 303 and len(SBL) == 303 and set(SBL) == set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t) for t in list(RP.values()) + list(SBL.values())))
check("double brackets: none in any Hebrews witness (the predecessor's bracketed passage has no instance here)",
      not any("⟦" in t or "⟧" in t for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_PM = load_pmarks()
check("pmarks: 23 RP paragraph starts, none mid-verse; 83 WEB paragraph starts and 3 mid-verse (1:5, 2:8, 10:16); "
      "115 SBLGNT sign-site verses; 119 RP/SBLGNT differing verses; 11 WEB footnote verses, each a WEB verse",
      len(_PM["rp_paragraph_starts"]) == 23 and not _PM["rp_paragraph_midverse"]
      and len(_PM["web_paragraph_starts"]) == 83 and _PM["web_paragraph_midverse"] == ["Heb.1.5", "Heb.2.8", "Heb.10.16"]
      and len(_PM["sbl_variant_sites"]) == 115 and len(_PM["rp_sbl_differences"]) == 119
      and len(_PM["web_footnote_verses"]) == 11
      and all(tuple(int(x) for x in k.split(".")[1:]) in WEB for k in _PM["web_footnote_verses"]))
# L: created | the allocation seams, read at run time from the device inventory; at 1:1|1:2 RP carries nine skeleton
#    words more than SBLGNT, and they are the words SBLGNT opens 1:2 with
_INV1 = json.loads((BOOK / "heb_device_inventory.json").read_text(encoding="utf-8"))
SEAMS = [tuple(tuple(int(x) for x in side.split(":")) for side in s.split("|")) for s in _INV1["totals"]["allocation_seams"]]
check("allocation seams: the inventory lists 1:1|1:2, 3:9|3:10 and 12:22|12:23, and citation_sweep reads the same; "
      "RP's 1:1 ends with the nine skeleton words that open SBLGNT's 1:2",
      SEAMS == [((1, 1), (1, 2)), ((3, 9), (3, 10)), ((12, 22), (12, 23))] and list(cs.ALLOCATION_SEAMS) == SEAMS
      and len(skeleton(RP[(1, 1)]).split()) - len(skeleton(SBL[(1, 1)]).split()) == 9
      and skeleton(RP[(1, 1)]).split()[-9:] == skeleton(SBL[(1, 2)]).split()[:9], SEAMS)


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built from a chapter's verse count (so no literal names a verse past a chapter's end)."""
    return "%s:Heb.%d.%d-Heb.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessor's created 1:19 fixtures, re-pointed | 3:3 (a verse in
# rp_sbl_differences): RP and SBLGNT order its words differently, and SBLGNT marks the site with critical signs
SECTION = "fixtures"
V = (3, 3)
RP118, SBL118 = RP[V], SBL[V]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 3:3
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 3:3 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 3:3 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(3, 4)])
RP24 = RP19   # the predecessor's name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # the longest word's root
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: ported=the predecessor's created zone fixtures, re-pointed | two verses where RP and SBLGNT differ (2:9 and 5:4,
#    rp_sbl_differences), each witness's opening words. The predecessor's unprinted-verse fixture has no Hebrews instance
#    (SBLGNT prints every verse); a ref past a chapter's end takes its place in the vectors
DIFF_A, DIFF_B = (2, 9), (5, 4)
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}
check("differing-verse fixtures: tiers as the vectors need; 3:3, 2:9 and 5:4 are rp_sbl_differences verses",
      [collate(RPD, RP[DIFF_A]), collate(RPD, SBL[DIFF_A]), collate(SBLD, SBL[DIFF_A]), collate(SBLD, RP[DIFF_A]),
       collate(SBLD2, SBL[DIFF_B]), collate(SBLD2, RP[DIFF_B])]
      == ["byte", "skeleton", "byte", "skeleton", "byte", "skeleton"] and {DIFF_A, DIFF_B, V} <= _DIFFS,
      [RPD, SBLD, SBLD2])
WEB118 = " ".join(WEB[V].split()[:4]).rstrip(",.;:")   # the 3:3 WEB opening (the predecessor's name kept)
# L: ported=the predecessor's created transliteration fixtures, re-pointed | Semitic names in Hebrews, sliced from RP;
#    and the book's own name
SALEM = next(w for w in RP[(7, 2)].split() if cs.fold_greek(w).startswith("σαλημ")).rstrip(",.;·")
SION = next(w for w in RP[(12, 22)].split() if cs.fold_greek(w).startswith("σιων")).rstrip(",.;·")
TRANSLIT = ["Salem", "Zion", SALEM, SION]
BOOK_NAMES = ["Hebrews", "the letter to the Hebrews", "The Epistle to the Hebrews"]
check("Semitic-name fixtures: WEB 7:2 carries Salem and WEB 12:22 Zion; RP 7:2 and 12:22 carry them in Greek letters, "
      "byte-true",
      "Salem" in WEB[(7, 2)] and "Zion" in WEB[(12, 22)] and collate(SALEM, RP[(7, 2)]) == "byte"
      and collate(SION, RP[(12, 22)]) == "byte" and "[fn]" not in WEB118, [SALEM, SION, WEB118])
# L: ported=the predecessor's created double-amen fixtures (re-pointed by Romans to ME_GENOITO), re-pointed to
#    ECHONTES_OUN (an armed Hebrews family): members and non-members, and its Greek formula sliced from RP
MG_RX = cs.DEVICE_CLAIM_RX["ECHONTES_OUN"][0]
DA = sorted(tuple(p) for p in _INV1["citation_sweep_constants"]["ECHONTES_OUN_PAIRS"])   # the pinned inventory, never the tool under test
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessor's name, kept for the ported vectors: here echontes oun
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside ECHONTES_OUN_PAIRS; the formula slice is byte-true to RP",
      all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and not MG_RX.search(MG_OUT_GK),
      [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, MG_OUT_GK])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "46"   # P46, a papyrus that carries the letter
# L: created | the allocation-seam fixtures, sliced by code (word counts and cross-witness tiers MEASURED): the words
#    one witness prints at the end of a seam's first verse and the other at the start of its second
SEAM_WORDS = {((1, 1), (1, 2)): ("rp_at_a", 9, "skeleton"), ((3, 9), (3, 10)): ("rp_at_a", 2, "none"),
              ((12, 22), (12, 23)): ("sbl_at_a", 1, "byte")}
SEAM_FIX = []
for (a, b), (side, n, cross_tier) in SEAM_WORDS.items():
    if side == "rp_at_a":
        SEAM_FIX.append(((a, b), " ".join(RP[a].split()[-n:]).rstrip(",.;·"), a, b,
                         " ".join(SBL[b].split()[:n]).rstrip(",.;·"), b, a, cross_tier))
    else:
        SEAM_FIX.append(((a, b), " ".join(RP[b].split()[:n]).rstrip(",.;·"), b, a,
                         " ".join(SBL[a].split()[-n:]).rstrip(",.;·"), a, b, cross_tier))
check("seam fixtures: the inventory's seams are the three measured; each witness's moved words are byte-true at its own "
      "verse and absent from the other, and RP's words reach the measured tier at the SBLGNT verse that holds them",
      set(SEAM_WORDS) == set(SEAMS)
      and all(collate(r, RP[ro]) == "byte" and collate(r, RP[rx]) == "none" and collate(s, SBL[so]) == "byte"
              and collate(s, SBL[sx]) == "none" and collate(r, SBL[so]) == ct for _, r, ro, rx, s, so, sx, ct in SEAM_FIX),
      [x[1] for x in SEAM_FIX])
# L: created | elision: RP prints the apostrophe as U+2019, SBLGNT as U+02BC (MEASURED over both files); 1:4 has one
EL_P = (1, 4)
_er, _es = RP[EL_P].split(), SBL[EL_P].split()
_ei = next(i for i, w in enumerate(_er) if "’" in w)
RP_EL, SBL_EL = " ".join(_er[_ei:_ei + 3]).rstrip(",.;·"), " ".join(_es[_ei:_ei + 3]).rstrip(",.;·")
_ap = {n: {ch for t in s.values() for ch in t if ch in "’ʼ᾽'"} for n, s in (("rp", RP), ("sbl", SBL))}
check("elision fixtures: RP's elision mark is U+2019 alone and SBLGNT's U+02BC alone; each 1:4 slice is byte-true to its "
      "witness and skeleton-tier to the other",
      _ap == {"rp": {"’"}, "sbl": {"ʼ"}}
      and [collate(RP_EL, RP[EL_P]), collate(SBL_EL, SBL[EL_P]), collate(RP_EL, SBL[EL_P]), collate(SBL_EL, RP[EL_P])]
      == ["byte", "byte", "skeleton", "skeleton"], [RP_EL, SBL_EL, _ap])

# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
SECTION = "2"
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Hebrews: the claim stays RED (re-pointed to 4:12)
    ("cs_puncta_web_4_12_red", ["web:Heb.4.12-Heb.4.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Heb.8.12-Heb.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad | re-pointed to 1:12
    ("cs_puncta_web_1_12_bad", ["web:Heb.1.12-Heb.1.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: Hebrews has no zone, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Heb.4.5-Heb.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Heb.4.1-Heb.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Heb.4.2-Heb.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Heb.6.1-Heb.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Heb.7.1-Heb.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Heb.7.1-Heb.7.1"], None),
    # L: ported=cs_dual_ok | the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Heb.4.10-Heb.4.10 = rp:Heb.4.10"], None),
    # L: ported=cs_dual_bad | an unequal pairing is wrong arithmetic
    ("cs_dual_bad", ["web:Heb.4.10-Heb.4.10 = rp:Heb.4.9"], "dual-cite arithmetic wrong"),
    # L: ported=the predecessor's created sbl: and reverse dual forms, re-pointed (15:3 to 13:3)
    ("cs_dual_sbl_ok", ["web:Heb.13.3-Heb.13.3 = sbl:Heb.13.3"], None),
    ("cs_dual_sbl_bad", ["web:Heb.13.3-Heb.13.3 = sbl:Heb.13.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Heb.11.2-Heb.11.2 = web:Heb.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Heb.11.2-Heb.11.2 = web:Heb.11.3"], "dual-cite arithmetic wrong"),
    # L: created | a dual cite at the 1:1|1:2 allocation seam: the refs agree there, so an unequal pairing is RED
    ("cs_dual_seam_unequal_red", ["rp:Heb.1.1-Heb.1.1 = web:Heb.1.2"], "dual-cite arithmetic wrong"),
    ("cs_dual_seam_equal_ok", ["web:Heb.1.2-Heb.1.2 = sbl:Heb.1.2"], None),
    # L: ported=cs_mt_qualifier_ok | the MT qualifier re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Heb.4.5-Heb.4.5 (RP 4:5)"], None),
    # L: ported=the predecessor's created qualifier vectors
    ("cs_sbl_qualifier_bad", ["web:Heb.4.5-Heb.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Heb.4.5-Heb.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Heb.4.5-Heb.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Heb.4.5-Heb.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: ported=the predecessor's created sbl: out-of-range vector | the last Hebrews chapter is 13
    ("cs_sbl_out_of_range", [xx("sbl", 13, GREEK_LAST_VERSE[13] + 1)], "out of range for SBL"),
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: ported=the predecessor's created guards | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Heb.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Heb.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Heb.10.1-%d" % (GREEK_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Heb.10.5-Heb.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Heb.1.1-Heb.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Heb.1.1-Heb.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=the predecessor's created denials | denials pass
    ("cs_small_letter_denied_ok", ["web:Heb.1.1-Heb.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Heb.1.1-Heb.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Heb.1.1-Heb.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Heb.1.1-Heb.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Heb.1.1-Heb.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version (re-pointed to 3:13)
    ("cs_version_vulgate", ["web:Heb.3.13-Heb.3.13 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition (re-pointed to 3:13)
    ("cs_edition_na28", ["web:Heb.3.13-Heb.3.13 cf. NA28"], "cross-tradition material"),
    # L: ported=the predecessor's created vectors | the Septuagint (Swete is reference-only, OW-35), a majuscule number
    #    and symbol, a minuscule (Swete re-pointed to 10:5, where the letter quotes a psalm)
    ("cs_lxx", ["web:Heb.10.16-Heb.10.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Heb.10.5-Heb.10.5 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Heb.13.3-Heb.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Heb.13.3-Heb.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Heb.13.3-Heb.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Heb.13.3-Heb.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessor's created other-witness vectors (cs_p75, cs_bezae, cs_family_13, cs_peshitta,
    #    cs_westcott, the papyrus and uncial vectors), re-pointed to Hebrews verses and the letter's own papyri
    ("cs_p75", ["web:Heb.1.1-Heb.1.1 per P75"], "cross-tradition material"),
    ("cs_p46", ["web:Heb.13.1-Heb.13.1 per P46"], "cross-tradition material"),
    ("cs_p13", ["rp:Heb.11.1-Heb.11.1 per P13"], "cross-tradition material"),
    ("cs_bezae", ["rp:Heb.4.9-Heb.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_boernerianus", ["rp:Heb.13.23-Heb.13.23 Boernerianus leaves a gap here"], "cross-tradition material"),
    ("cs_marcion", ["web:Heb.13.23-Heb.13.23 Marcion's text lacks the letter"], "cross-tradition material"),
    ("cs_peshitta", ["web:Heb.1.1-Heb.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Heb.3.3-Heb.3.3 as Westcott and Hort print it"], "cross-tradition material"),
    # L: created | the names added for Hebrews: a papyrus, an uncial by name and by number, the Hebrew Bible and MT
    ("cs_p126", ["rp:Heb.13.19-Heb.13.19 per P126"], "cross-tradition material"),
    ("cs_coislinianus", ["rp:Heb.1.3-Heb.1.3 per Coislinianus"], "cross-tradition material"),
    ("cs_ga_0243", ["web:Heb.13.21-Heb.13.21 per 0243"], "cross-tradition material"),
    ("cs_hebrew_bible", ["rp:Heb.10.5-Heb.10.5 the Hebrew Bible reads otherwise"], "cross-tradition material"),
    ("cs_mt_siglum", ["web:Heb.1.5-Heb.1.5 the MT of the psalm"], "cross-tradition material"),
    # L: ported=cs_dox_after_15_33, cs_dox_at_end, cs_dox_tr_16_25_27, cs_short_form | the predecessor's placement and
    #    short-form arms have no Hebrews instance and are dropped: their phrases now pass (negatives); the TR stays RED
    ("cs_placement_after_13_20_ok", ["rp:Heb.13.21-Heb.13.21 (the closing praise after 13:20)"], None),
    ("cs_placement_at_end_ok", ["web:Heb.13.21-Heb.13.21 placed at the end of the letter"], None),
    ("cs_tr_13_21", ["web:Heb.13.21-Heb.13.21 (printed as 13:21 in the Textus Receptus)"], "cross-tradition material"),
    ("cs_short_form_phrase_ok", ["web:Heb.13.25-Heb.13.25 the fourteen-chapter form ends here"], None),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Heb.1.1-Heb.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Hebrews note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Heb.4.9-Heb.4.9 = web:Heb.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Heb.4.9-Heb.4.9 = web:Heb.4.9 (no ketiv/qere)"], None),  # fab
    # L: ported=the predecessor's created vectors | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Heb.7.1-Heb.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Heb.7.1-Heb.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Heb.12.21-Heb.12.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessor's created sbl-absent vectors, re-pointed | SBLGNT prints every verse (SBL_ABSENT is
    #    empty), so each sbl: form at the last verse is GOOD (negatives of the predecessor's RED), and 13:25 is good on
    #    every face; a ref past it is RED
    ("cs_13_25_sbl_ok", ["sbl:Heb.13.25"], None),
    ("cs_13_25_sbl_xx_ok", [xx("sbl", 13, 25)], None),
    ("cs_13_26_sbl_range_end_red", ["sbl:Heb.13.20-Heb.13.26"], "range END out of range"),
    ("cs_13_25_sbl_range_start_ok", ["sbl:Heb.13.25-Heb.13.25"], None),
    ("cs_sbl_range_across_chapters_ok", ["sbl:Heb.12.29-Heb.13.1"], None),
    ("cs_13_25_web_ok", ["web:Heb.13.25"], None),
    ("cs_13_25_rp_ok", ["rp:Heb.13.25"], None),
    ("cs_13_25_dual_sbl_ok", ["web:Heb.13.25-Heb.13.25 = sbl:Heb.13.25"], None),
    ("cs_13_25_dual_rp_ok", ["web:Heb.13.25-Heb.13.25 = rp:Heb.13.25"], None),
    ("cs_13_25_reverse_sbl_ok", ["sbl:Heb.13.25 = web:Heb.13.25"], None),
    ("cs_13_25_sbl_qualifier_ok", ["web:Heb.13.25-Heb.13.25 (SBL 13:25)"], None),
    ("cs_13_25_rp_qualifier_ok", ["web:Heb.13.25-Heb.13.25 (RP 13:25)"], None),
    # L: ported=the predecessor's created 16:25-27 vectors, re-pointed | 13:26 and chapter 14 are no verse on any face
    ("cs_13_26_web_red", ["web:Heb.13.26"], "out of range for WEB"),
    ("cs_13_26_rp_red", ["rp:Heb.13.26"], "out of range for RP"),
    ("cs_13_26_sbl_red", ["sbl:Heb.13.26"], "out of range for SBL"),
    ("cs_14_1_web_red", ["web:Heb.14.1"], "chapter out of range"),
    ("cs_14_1_rp_red", ["rp:Heb.14.1"], "chapter out of range"),
    ("cs_14_1_sbl_red", ["sbl:Heb.14.1"], "chapter out of range"),
    ("cs_13_26_bare_red", ["Heb.13.26"], "non-Heb or malformed ref"),
    ("cs_13_26_range_end_red", ["web:Heb.13.20-Heb.13.26"], "range END out of range"),
    ("cs_13_26_dual_red", ["web:Heb.13.25-Heb.13.25 = rp:Heb.13.26"], "dual-cite arithmetic wrong"),
    ("cs_13_26_web_qualifier_red", ["rp:Heb.13.25-Heb.13.25 (WEB 13:26)"], "WEB qualifier wrong"),
    ("cs_13_26_sbl_qualifier_red", ["web:Heb.13.25-Heb.13.25 (SBL 13:26)"], "Greek qualifier wrong"),
    # L: ported=the predecessor's created zone vectors, re-pointed | no Hebrews ref is a zone ref: seam verses and a
    #    range across a seam are plain refs, never listed
    ("cs_seam_bare_web_1_1_not_zone_ok", ["web:Heb.1.1"], None),
    ("cs_seam_bare_rp_1_2_not_zone_ok", ["rp:Heb.1.2"], None),
    ("cs_seam_bare_sbl_12_23_not_zone_ok", ["sbl:Heb.12.23"], None),
    ("cs_seam_range_across_ok", ["web:Heb.1.1-Heb.1.3"], None),
    # L: ported=the predecessor's created transliteration vectors, re-pointed | Semitic names in Hebrews: Salem (7:2)
    #    and Zion (12:22), in English and as Greek in an rp: ref, fire no arm
    ("cs_translit_salem_ok", ["web:Heb.7.2-Heb.7.2 Salem (transliterated)"], None),
    ("cs_translit_zion_ok", ["web:Heb.12.22-Heb.12.22 Zion (transliterated; WEB renders it Mount Zion)"], None),
    ("cs_translit_greek_salem_ok", ["rp:Heb.7.2-Heb.7.2 " + SALEM], None),
    ("cs_translit_greek_zion_ok", ["rp:Heb.12.22-Heb.12.22 " + SION], None),
    # L: created | the book's own name fires no arm, and a name-prefixed token is no ref
    ("cs_book_name_ok", ["web:Heb.1.1-Heb.1.1 the letter to the Hebrews opens here"], None),
    ("cs_book_name_token_red", ["Hebrews.1.1"], "non-Heb or malformed ref"),
    ("cs_book_name_prefixed_red", ["web:Hebrews.1.1"], "non-Heb or malformed ref"),
    ("cs_xheb_red", ["rp:xHeb.1.1"], "non-Heb or malformed ref"),
]
ZONE_WARN = [("cs_seam_bare_web_1_1_not_zone_ok", False), ("cs_seam_bare_rp_1_2_not_zone_ok", False),
             ("cs_seam_bare_sbl_12_23_not_zone_ok", False), ("cs_seam_range_across_ok", False),
             ("cs_13_25_web_ok", False), ("cs_13_25_rp_ok", False), ("cs_13_25_sbl_ok", False),
             ("cs_13_25_dual_rp_ok", False), ("cs_no_zone_bare_web_4_5_ok", False)]
# L: ported=the predecessor's created dual loop over every chapter's last verse
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Heb.%d.%d = rp:Heb.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Heb.%d.%d = sbl:Heb.%d.%d" % (c, last, c, last - 1)],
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
# L: ported=the predecessor's created zone-warn check | the zone-disclosure arm is a WARN; in Hebrews it lists no ref
for d, fires in ZONE_WARN:
    mine = [w for w in rep["zone_ref_warns"] if w.startswith(d + ":")]
    check("zone_ref_warns %s: %s" % (d, "listed" if fires else "not listed"), bool(mine) == fires, mine)
check("zone_ref_warns: no Hebrews vector is listed (no zone)", rep["zone_ref_warn_count"] == 0, rep["zone_ref_warns"])
# L: ported=the predecessor's created prose-only vector | prose-only cross-tradition names are metadata and pass
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P46 and the Vulgate agree; the LXX of "
              "Psalm 40 lies behind the quotation at 10:5 (Swete, reference-only), where the Hebrew Bible and the MT "
              "read otherwise", "boundary_evidence_refs": ["rp:Heb.10.16"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: ported=the predecessor's created CROSS cases, re-pointed | a positive and a negative for each class of the
#    letter's other witnesses, the names added for Hebrews, and the book's own name as a negative
CROSS_CASES = [("per P46", "(RP 4:6)"), ("per P13", "per RP 13"), ("Codex Claromontanus omits it", "Claro's edition"),
               ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]), ("omitted by 06", "at 1:06"),
               ("Marcion's text", "a marching text"), ("Origen's commentary", "the origin of the commentary"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("Coislinianus reads", "the coins read"), ("per 0243", "Heb.10.24"),
               ("per P126", "per RP 126"), ("the Hebrew Bible", "the letter to the Hebrews"),
               ("the Masoretic Text", "Hebrews"), ("the MT reads", "the mount reads"),
               ("the TR reads", "the tree reads"), ("the Diatessaron", "Robinson-Pierpont"),
               ("the Freer manuscript", "SBLGNT")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
# L: created | the predecessor's placement and short-form arms are dropped (no Hebrews instance)
check("CROSS no longer reads the predecessor's placement or short-form phrases",
      not [s for s in ("the closing praise after 15:33", "placed at the end of the letter", "the fourteen-chapter form",
                       "printed as 16:25-27") if cs.CROSS.search(s)])
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values()) + BOOK_NAMES
_refs = (["%s:Heb.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["Heb.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Heb verse text, a Heb.C.V ref or the book's name (%d texts, %d refs)"
      % (len(_own), len(_refs)), not _hits, _hits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Heb.1.10"),
        ("ECHONTES_OUN", MG_RX, "an echontes oun", "a non-echontes-oun clause"),
        ("ECHONTES_OUN Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Heb writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Heb.3.3", "web:Heb.3.3"),
        ("GREEK_REF book name", cs.GREEK_REF, "sbl:Heb.3.3", "rp:Hebrews.3.3 or rp:xHeb.3.3"),
        ("REF_RE", cs.REF_RE, "web:Heb.13.25", "web:Hebrews.13.25"),
        ("WREF", cs.WREF, "web:Heb.13.25", "web:Hebrews.13.25 or web:xHeb.13.25"),
        ("CROSS Hebrew Bible", cs.CROSS, "the Hebrew text", "the Hebrews text"),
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
# L: ported=the predecessor's created transliteration check, re-pointed | a Semitic name (Salem, Zion; in Greek letters,
#    sliced from RP) and the book's own name fire no arm and are read as no ref
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT + BOOK_NAMES:
    check("Semitic name or book name %r fires no arm and is no ref" % w,
          not [rx.pattern[:20] for rx in _ARMS if rx.search(w)]
          and not (cs.GREEK_REF.search(w) or cs.REF_RE.match(w) or cs.WREF.search(w) or cs.PROSE_PAIR.search(w)))
check("a name-prefixed token is no ref: Hebrews.1.1 and xHeb.1.1 are read by no ref grammar",
      not [t for t in ("Hebrews.1.1", "xHeb.1.1", "rp:Hebrews.1.1", "sbl:xHeb.1.1", "web:Hebrews.1.1")
           if cs.GREEK_REF.search(t) or cs.REF_RE.match(t) or cs.WREF.search(t)])
# L: ported=the predecessor's created alternate-text-file check, re-pointed | citation_sweep reads only Hebrews files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)\bjohn|\.csv\b|_1cor|_dan\b|_ezek|_rom\b|\brom_", n.value) and id(n) not in _docs])

# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
SECTION = "3"
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Heb.3.3) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Heb.3.4) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created 1:19 vectors, re-pointed | 3:3: each witness's word order, each quote at
    #    each witness
    ("cs_3_3_rp_quote_at_sbl_red", "“%s” (sbl:Heb.3.3)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_3_3_sbl_quote_at_sbl_ok", "“%s” (sbl:Heb.3.3)" % SBL_Q, None),
    ("cs_3_3_sbl_quote_at_rp_red", "“%s” (rp:Heb.3.3)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Heb.3.3)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Heb.3.3)" % NOSIG_Q, None),
    # L: ported=the predecessor's created vector | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Heb.3.3)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessor's created vectors | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Heb.3.3)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Heb.3.3)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Heb.3.3)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Hebrews has no second-language text and no note layer; the
    #    3:3 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Heb.3.3); then “%s” (rp:Heb.3.4)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Heb.3.3) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessor's created zone-quote vectors, re-pointed | no Hebrews verse is unprinted, so the
#    predecessor's unprinted-verse quotes become quotes bound to a ref past a chapter's end (no verse, RED, on rp: and
#    sbl:). 2:9 and 5:4 (rp_sbl_differences): each witness's words bind to their own witness and fail the other. The
#    predecessor's two double-bracket vectors are disabled: no Hebrews witness prints a double bracket (section 1).
#    The Greek Salem and Zion; a WEB quote at 3:3
ZP_VECTORS = [
    ("cs_q_13_26_at_sbl_red", "“%s” (sbl:Heb.13.26)" % RP_Q, "which names no verse of Heb"),
    ("cs_q_14_1_at_rp_red", "“%s” (rp:Heb.14.1)" % RP_Q, "which names no verse of Heb"),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Heb.2.9)" % RPD, None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Heb.2.9)" % RPD, "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Heb.2.9)" % SBLD, None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Heb.2.9)" % SBLD, "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Heb.5.4)" % SBLD2, None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Heb.5.4)" % SBLD2, "tier skeleton"),
    ("cs_q_salem_ok", "the name “%s” (rp:Heb.7.2)" % SALEM, None),
    ("cs_q_zion_ok", "the mountain “%s” (rp:Heb.12.22)" % SION, None),
    ("cs_q_web_3_3_ok", "“%s” (web:Heb.3.3)" % WEB118, None),
    # L: created | elision: each witness's own bytes pass; the other witness's elision mark is skeleton tier, RED
    ("cs_q_elision_rp_at_rp_ok", "“%s” (rp:Heb.1.4)" % RP_EL, None),
    ("cs_q_elision_sbl_at_sbl_ok", "“%s” (sbl:Heb.1.4)" % SBL_EL, None),
    ("cs_q_elision_rp_at_sbl_red", "“%s” (sbl:Heb.1.4)" % RP_EL, "tier skeleton"),
    ("cs_q_elision_sbl_at_rp_red", "“%s” (rp:Heb.1.4)" % SBL_EL, "tier skeleton"),
]
# L: created | the allocation seams: each witness's moved words at its own verse (GREEN) and at its other verse (RED,
#    naming the seam); RP's words at the SBLGNT verse that holds them (the measured tier) and at the one that does not
for (a, b), r, ro, rx, s, so, sx, ct in SEAM_FIX:
    tag = "cs_seam_%d_%d" % a
    ZP_VECTORS += [
        (tag + "_rp_at_rp_own_ok", "“%s” (rp:Heb.%d.%d)" % ((r,) + ro), None),
        (tag + "_rp_at_rp_other_red", "“%s” (rp:Heb.%d.%d)" % ((r,) + rx), "allocation seam"),
        (tag + "_sbl_at_sbl_own_ok", "“%s” (sbl:Heb.%d.%d)" % ((s,) + so), None),
        (tag + "_sbl_at_sbl_other_red", "“%s” (sbl:Heb.%d.%d)" % ((s,) + sx), "allocation seam"),
        (tag + "_rp_at_sbl_holding", "“%s” (sbl:Heb.%d.%d)" % ((r,) + so), None if ct == "byte" else "tier " + ct),
        (tag + "_rp_at_sbl_other_red", "“%s” (sbl:Heb.%d.%d)" % ((r,) + sx), "does not collate"),
    ]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no differing-verse, name, elision or seam quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith(("cs_q_", "cs_seam_"))], rep["sbl_sigla_stripped"])
_gq = list(cs.GREEK_QUOTE.finditer("⟦" + RP_Q + "⟧"))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Hebrews witness prints one)",
      _gq and not any("⟦" in m.group(0) or "⟧" in m.group(0) for m in _gq) and not cs.GREEK_QUOTE.search("⟦⟧"))
check("SBLGNT prints every verse RP and WEB print (SBL_ABSENT is empty), so no quote is unbindable for want of a verse",
      set(SBL) == set(RP) == set(WEB) and not SBL_ABSENT)

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Heb.1.5-Heb.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Heb.8.10 (the predecessor's numerals kept; 8:10 exists in Hebrews)
    ("cs_puncta_denied_true_ok", ["rp:Heb.8.10-Heb.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Heb.8.1-Heb.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Hebrews has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Heb.2.9-Heb.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Heb.1.2-Heb.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Heb.8.1-Heb.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Heb.8.10-Heb.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Heb.8.1-Heb.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Heb.8.1-Heb.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Heb.8.1-Heb.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Heb.8.1-Heb.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Heb.8.1-Heb.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Heb.5.2-Heb.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Heb.5.2-Heb.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red
    ("cs_mixed_two_numbers_red", ["web:Heb.8.1-Heb.8.13 (puncta extraordinaria at 8:10 and 8:11, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Heb.8.1-Heb.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Heb.8.1-Heb.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Heb.8.1-Heb.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Heb.8.1-Heb.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Heb.8.1-Heb.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Heb.8.1-Heb.8.13 puncta extraordinaria (Heb.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Heb.8.1-Heb.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Heb.8.10-Heb.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Heb.8.1-Heb.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Heb.8.1-Heb.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Heb.8.1-Heb.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Heb.8.1-Heb.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:11, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Hebrews witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Heb.3.12-Heb.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Hebrews witness carries a paseq
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Heb.3.2-Heb.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
SECTION = "4,5,6,8,9,9b (ref entries)"
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
expect_rows(rep, REF_SETS)

# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
SECTION = "5/6 (prose binding)"
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Heb.3.3). Later, “%s” (rp:Heb.3.4)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Heb.3.3. Its next verse reads “%s” (rp:Heb.3.5)." % RP19, "bound to rp:Heb.3.5"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Heb.3.3), “%s” (rp:Heb.3.4)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Heb.3.3)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
SECTION = "7"
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "heb_device_inventory.json").read_text(encoding="utf-8"))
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
check("the one non-empty SBL-only set is NYNI_DE's, as the inventory holds it, and NYNI_DE carries no claim arm",
      set(_SBL_ONLY) == {"NYNI_DE"} and "NYNI_DE" not in cs.DEVICE_CLAIM_RX)
check("no doxology_hits key: Hebrews has no unprinted-verse zone (consumer_keys_absent_in_heb names the key); DOXOLOGY "
      "and DOXOLOGY_AMEN are ordinary families",
      "doxology_hits" not in CSC and "doxology_hits" in CSC["consumer_keys_absent_in_heb"]
      and "doxology_hits" not in cs.PAIRSETS and {"DOXOLOGY", "DOXOLOGY_AMEN"} <= set(cs.DEVICE_FAMILIES))
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker, frame and double-amen keys, and its ME_GENOITO, APOSTROPHE, OU_MONON_DE, "
      "PRESCRIPT and COMMENDATION keys, are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS",
                                 "ME_GENOITO_PAIRS", "APOSTROPHE_PAIRS", "OU_MONON_DE_PAIRS", "PRESCRIPT_PAIRS",
                                 "COMMENDATION_PAIRS")))
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, with no seam case "
      "and no pair at an allocation-seam verse (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES)
      and all(EV[f]["closed_formula_clean"] and not EV[f]["seam_cases"] and not EV[f]["pairs_at_an_allocation_seam_verse"]
              for f in cs.DEVICE_CLAIM_FAMILIES),
      cs.DEVICE_CLAIM_FAMILIES)
_PI = cs.FoldRx(r"(?<!\w)πιστει(?!\w)")
check("PISTEI is a measured-clean candidate left unarmed: its one-word formula also stands outside its pairs",
      "PISTEI" in CSC["claim_arm_candidates_measured_clean"] and "PISTEI" not in cs.DEVICE_CLAIM_RX
      and bool({p for p, t in RP.items() if _PI.search(t)} - _pairs("PISTEI_PAIRS")))
check("the double-amen arm and the predecessor's five arms with no Hebrews family are removed",
      not hasattr(cs, "DOUBLE_AMEN")
      and not {"DOUBLE_AMEN", "ME_GENOITO", "APOSTROPHE", "OU_MONON_DE", "PRESCRIPT", "COMMENDATION"} & set(cs.DEVICE_CLAIM_RX))
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "heb_device_inventory.json").resolve())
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
check("the double amen and the topic marker peri de stand in 0 RP and 0 SBLGNT verses of Hebrews",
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
    # L: ported=cal_onset_10_4_ok | a unit opening at a echontes oun: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Heb.{id}-Heb.{id}"), "boundary_rationale": F("the onset is the echontes oun at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Heb.{od}-Heb.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Heb.{o3d}-Heb.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Heb.{id}-Heb.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Heb.{i2d}-Heb.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after a echontes oun
    ("cal_after_member_onset_ok", {"span": F("Heb.{o2d}-Heb.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a echontes oun")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the echontes oun at {o} opens the unit", "claims a echontes oun at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Heb.{od} is a echontes oun", "claims a echontes oun at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "echontes oun at {i}, {i2} and {o2}", "claims a echontes oun at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a echontes oun", "claims a echontes oun at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a echontes oun, having a plain question"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-echontes-oun saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the echontes oun at {i2} opens the discourse"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the echontes oun at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the letter's structural echontes-oun test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Heb.{od}-Heb.{od} (echontes oun; single-witness)", "claims a echontes oun at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Heb.{od}-Heb.{id} (echontes oun at {o})", "claims a echontes oun at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Heb.{od}-Heb.{od} (disclosure: not a echontes oun (a plain question), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Heb.{i2d}-Heb.{i2d} (echontes oun; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Heb.{od}-Heb.{id} (echontes oun; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Heb.{od}-Heb.{od} (echontes oun; single-witness)", "claims a echontes oun at {o}"),
    # L: created | the Greek formula sliced from RP, inside and outside ECHONTES_OUN_PAIRS; the transliteration
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Heb.{id}) is the echontes oun at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula %s is a echontes oun at {o}") % AMEN_GK},
     F("claims a echontes oun at {o}")),
    FR("cal_amen_amen_inside_ok", "echontes-oun at {i2} opens the discourse"),
    FR("cal_amen_amen_outside_bad", "echontes-oun at {o2} opens the discourse", "claims a echontes oun at {o2}"),
    # L: created | the removed topic-marker arm: a 'peri de' or topic-marker claim meets no arm (re-pointed to 5:11)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 5:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Heb.5.11-Heb.5.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | disabled: peri de stands in 0 RP and 0 SBLGNT verses of Hebrews (section 7
    #    asserts the 0), so no Greek slice exists. Created in its place: the removed double-amen arm (0 / 0 in
    #    Hebrews): an English double-amen claim meets no arm, at a ECHONTES_OUN member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Heb.{id}-Heb.{id} (double amen; single-witness)")]}, None),
    # L: created | a me genoito claim is not a Hebrews device claim: the predecessor's arm is removed, so it meets no
    #    arm in prose or in a ref annotation, at an ECHONTES_OUN member or outside it
    ("dev_me_genoito_prose_ok", {"boundary_rationale": F("the me genoito at {o} opens the unit")}, None),
    ("dev_me_genoito_ref_ok", {"boundary_evidence_refs": [F("rp:Heb.{od}-Heb.{od} (me genoito; single-witness)")]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a echontes-oun onset", "claims a echontes oun at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the echontes oun ({o}) opens the unit", "claims a echontes oun at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a echontes oun"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the echontes oun at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the echontes oun at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a echontes oun would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the echontes oun ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a echontes oun at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the echontes oun at {o} opens no new saying", "claims a echontes oun at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the echontes oun at {o} but none of the other sayings", "claims a echontes oun at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the echontes oun at {o} is missing its second word",
       "claims a echontes oun at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a echontes oun at {o} would be expected, though none stands",
       "claims a echontes oun at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a echontes oun stands at {o} but none stands at {o3}", "claims a echontes oun at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the echontes oun at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Heb.%d.%d-Heb.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
SECTION = "7,8,9,9b (device rows)"
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
expect_rows(rep, DEV_ROWS)
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == sum(LAST_VERSE.values()) == INV["totals"]["verses"]["web"]
      and not [p for p in rep["problems"] if p.startswith("dev_onset_")],
      [p for p in rep["problems"] if p.startswith("dev_onset_")][:3])

# L: created | each armed device family: its formula, sliced from RP at its first member verse, claimed there (GREEN)
#    and at a neighbouring verse outside its pairs (RED), in prose with its rp: ref
SECTION = "7 (armed families)"
# L: created | member and non-member verses come from the pinned inventory, never from the tool under test
_INVP = {f: {tuple(p) for p in CSC[f + "_PAIRS"]} for f in cs.DEVICE_CLAIM_FAMILIES}
ARM_ROWS = []
for fam in cs.DEVICE_CLAIM_FAMILIES:
    rx_, label_ = cs.DEVICE_CLAIM_RX[fam]
    pin = sorted(_INVP[fam])[0]
    m_ = rx_.search(RP[pin])
    gk = RP[pin][m_.start():m_.end()]
    pout = next(p for p in ((pin[0], pin[1] + 1), (pin[0], pin[1] - 1))
                if 1 <= p[1] <= LAST_VERSE[p[0]] and p not in _INVP[fam])
    ARM_ROWS.append(("arm_%s_member_ok" % fam.lower(),
                     "“%s” is the formula at %d:%d (rp:Heb.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Heb.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
SECTION = "10b"
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Heb.3.3-Heb.3.3 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Heb.3.3-Heb.3.3 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Heb.3.3-Heb.3.3 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Heb.3.2-Heb.3.4 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Heb.3.3-Heb.3.3 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Heb.3.3-Heb.3.3 (cf. rp:Heb.3.4) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Heb.3.3-Heb.3.3 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Heb.3.3)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Heb.3.3)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Heb.3.3)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Heb.3.3)" % RP_Q, None),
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
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Hebrews (chapter 9 has 28 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | the predecessor's range 11.17-34 also exists in Hebrews (chapter 11 has 40)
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
#    against a Hebrew text; no Hebrews witness carries Hebrew text, and the word-bound Greek vectors of 10b cover the seam
SECTION = "10b,10c (register)"
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Heb_web_clean.txt at run time
SECTION = "10b (WEB quotes)"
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Heb.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Heb.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Heb.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
SECTION = "fn (created)"
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # the first footnote verse whose marker stands past 40 chars
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Heb.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Heb.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Heb.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in FNROWS], "fn_quotes")
for d, _, fires in FNROWS:
    mine = [w for w in rep["web_footnote_quote_warns"] if w.startswith(d + ":")]
    check("web footnote warn %s: %s" % (d, "fires" if fires else "silent"), bool(mine) == fires and not
          [x for x in rep["problems"] if x.startswith(d + ":")], [mine, rep["problems"]])
check("web footnote fixture: %d:%d is a footnote verse and %d:%d is not" % (FN_P + NOFN_P), FN_P in FN and NOFN_P not in FN)

TD.cleanup()
failed = [r for r in results if not r["ok"]]
by_section = {}
for r in results:
    s = by_section.setdefault(r["section"], {"checks": 0, "ok": 0, "failed": 0})
    s["checks"] += 1
    s["ok" if r["ok"] else "failed"] += 1
print(json.dumps({"checks": len(results), "failed": len(failed), "failures": failed[:40], "by_section": by_section,
                  "deferred_to_marks_lane": DEFERRED_TO_MARKS_LANE}, ensure_ascii=False, indent=1))
sys.exit(1 if failed else 0)
