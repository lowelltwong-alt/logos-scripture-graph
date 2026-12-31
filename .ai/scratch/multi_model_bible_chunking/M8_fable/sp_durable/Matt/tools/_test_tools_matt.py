#!/usr/bin/env python3
"""Exhaustive and adversarial tests for the Matthew arms of citation_sweep.py (and the register and WEB-quote checks).

Ported from Romans' _test_tools_rom.py (itself ported from John's) by _adapt_tools_matt.py with the extra spec of lane
T1 (matt_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Every section keeps the source's number (the
source reuses 8 and 9: its R4 (ii) and T4 ref sets at source lines 533 and 548, and its CAL-1 and T4 device rows at
743 and 756; each check records its section with that source line); every vector carries an 'L:' comment naming its
source vector id ('ported', re-pointed to Matthew text where it quoted Greek or cited a predecessor ref) or saying
'created' (written for this port). The check_marks and normalizer parts are deferred to the marks lane
(DEFERRED_TO_MARKS_LANE below).
1. PROPERTY (exhaustive): over every verse of the three spaces (1071 web:, 1071 rp:, 1068 sbl:), the zone predicates
   are true exactly at the offset map's zones that space prints (17:21, 18:11 and 23:14 on web: and rp:; none on sbl:,
   which prints none of them), the crosswalk moves no verse inside the book and is None outside it, and 28:21 is in no
   space.
2. VECTORS: one fixture row per behaviour, run through the tool as a subprocess exactly as the suite runs it, matched by
   decision_id. Matthew has no Hebrew device of any class, so a ported vector whose claim was TRUE in a Hebrew Bible
   book is its negative here (RED), and a ported denial is a true denial (GREEN). Every Greek form is sliced from
   Matt_rp.txt or Matt_sbl.txt and every WEB form from Matt_web_clean.txt at run time, never typed.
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
from matt_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SIGLA, WEB_EMPTY, collate, greek_to_web,  # noqa: E402
                     load_pmarks, load_web_clean, sbl_prints, web_to_greek)
import citation_sweep as cs  # noqa: E402

results = []
DEFERRED_TO_MARKS_LANE = ["CM_VECTORS (section 2)", "PUNCTA2_CM (4)", "T1_CM (5)", "T2_CM (6)", "R4II_CM (8)",
                          "T4_CM (9)", "E4_CM (9b)", "S10B_CM (10b)", "S10C_CM (10c)",
                          "normalize_greek_in_json.py vectors (3, 5, 6, 10b)"]


SECTION = "1"   # T1 (created): each check records its section (by source line where the source reuses a number)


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


RP, SBL = tsv("Matt_rp.txt"), tsv("Matt_sbl.txt")
WEB = load_web_clean()   # Matt_web_clean.txt, '[fn]' markers kept; WEB prints every verse (no empty marker)

# 1. PROPERTY (exhaustive). L: ported=section 1 | re-pointed: the zone predicates are true exactly at the Matthew zones
#    each space prints (matt_lib SBL_ABSENT | WEB_EMPTY, equal to the offset map's zones; WEB_EMPTY is empty)
ZONE = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)
SPACES = {"web": LAST_VERSE, "rp": GREEK_LAST_VERSE, "sbl": GREEK_LAST_VERSE}
WANT = {"web": 1071, "rp": 1071, "sbl": 1068}   # measured on the pinned witnesses (T1)
END = (28, LAST_VERSE[28] + 1)   # 28:21, built by code: the first ref past the book's last verse
for kind, space in SPACES.items():
    verses = [(c, v) for c in space for v in range(1, space[c] + 1) if kind != "sbl" or sbl_prints(c, v)]
    pred = cs.web_pairs_in_offset_zone if kind == "web" else cs.greek_pairs_in_offset_zone
    moved = [p for p in verses if (web_to_greek(*p) if kind == "web" else greek_to_web(*p)) != p]
    zoned = {p for p in verses if pred([p])}
    check("%s: %d verses in %d chapters, no verse moved, 28:21 not a verse, the zone predicate true exactly at its %d "
          "zone verses" % (kind, len(verses), len(space), len(zoned)),
          len(verses) == WANT[kind] and len(space) == 28 and not moved and zoned == ZONE & set(verses)
          and END not in verses and END == (28, 21), [len(verses), moved[:3], sorted(zoned ^ (ZONE & set(verses)))[:5]])
_PREDS = (cs.web_pairs_in_offset_zone, cs.greek_pairs_in_offset_zone)
_IN = ((17, 21), (18, 11), (23, 14))
_OUT = ((17, 20), (17, 22), (18, 10), (18, 12), (23, 13), (23, 15), (28, 20))
check("zone predicates: true on a pair inside each of the three zone verses (17:21, 18:11, 23:14; one kind, "
      "absent_in_sbl), false on pairs outside (each zone's neighbours and 28:20), for each predicate; WEB_EMPTY is empty",
      all(f([p]) for f in _PREDS for p in _IN) and not any(f([p]) for f in _PREDS for p in _OUT) and not WEB_EMPTY)
check("zone predicates test set membership only (no crosswalk call)",
      all(not ({"web_to_greek", "greek_to_web"} & set(f.__code__.co_names)) for f in _PREDS))
OMAP = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
_oz = {tuple(int(x) for x in z["ref"].split(".")[1:]) for z in OMAP["zones"]}
check("offset map: 3 zones, all absent_in_sbl, offset 0 in each, equal to SBL_ABSENT | WEB_EMPTY; zero offset "
      "throughout, and the map's identity_throughout flag is false",
      len(OMAP["zones"]) == 3 and sorted(z["kind"] for z in OMAP["zones"]) == ["absent_in_sbl"] * 3
      and all(z["offset"] == 0 for z in OMAP["zones"]) and _oz == ZONE
      and OMAP["ref_offset_zero_throughout"] is True and OMAP["identity_throughout"] is False, sorted(_oz))
check("SBL_ABSENT is 17:21, 18:11 and 23:14 (three separate verses); WEB_EMPTY is empty",
      set(SBL_ABSENT) == set(_IN) and set(WEB_EMPTY) == set())
outside = [(len(LAST_VERSE) + 1, 1), (1, 0), (1, LAST_VERSE[1] + 1), END, (17, LAST_VERSE[17] + 1)]
check("crosswalk is range-guarded: None outside the book and at 28:21; sbl_prints false there and at 17:21, 18:11 "
      "and 23:14, which WEB and RP map to themselves",
      all(web_to_greek(*p) is None and greek_to_web(*p) is None and not sbl_prints(*p) for p in outside)
      and not any(sbl_prints(*p) for p in SBL_ABSENT) and all(web_to_greek(*p) == p for p in SBL_ABSENT))
check("witness facts: RP 1071 and SBLGNT 1068 verses, SBLGNT = RP less 17:21, 18:11 and 23:14, RP keys = WEB keys, "
      "0 Hebrew letters in any witness",
      len(RP) == 1071 and len(SBL) == 1068 and set(SBL) == set(RP) - set(SBL_ABSENT) and set(RP) == set(WEB)
      and not any(re.search("[%s-%s]" % (chr(0x590), chr(0x5ff)), t)
                  for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
check("double brackets: none in any Matthew witness (the predecessors' bracketed passage has no instance here)",
      not any("⟦" in t or "⟧" in t for t in list(RP.values()) + list(SBL.values()) + list(WEB.values())))
_PM = load_pmarks()


def _k2p(k):
    return tuple(int(x) for x in re.findall(r"\d+", str(k))[-2:])


check("pmarks: 87 WEB footnote verse keys, every one a WEB verse (no empty marker); its SBLGNT-absent verses are "
      "SBL_ABSENT", len(_PM["web_footnote_verses"]) == 87 and all(_k2p(k) in WEB for k in _PM["web_footnote_verses"])
      and {_k2p(k) for k in _PM["sbl_absent_verses"]} == set(SBL_ABSENT))


def xx(kind, c, v, tail=""):
    """A single-verse X-X ref, built where a literal would name a verse Matthew lacks."""
    return "%s:Matt.%d.%d-Matt.%d.%d%s" % (kind, c, v, c, v, tail)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


# Greek fixtures, sliced by code. L: ported=the predecessors' created 1:18 fixtures (the predecessor re-pointed them to
#    1:19), re-pointed | 2:8 (an rp_sbl_differences verse, measured): RP and SBLGNT word it differently, and SBLGNT
#    marks the place with a critical sign inside the sliced run. The predecessor's verse number, 1:19, was measured
#    first in Matthew and does not serve: SBLGNT's only sign there opens the run, so the run without it is a plain
#    substring (byte), not a skeleton match; the created 1:19 vectors of section 3 keep that case
RP118, SBL118 = RP[(2, 8)], SBL[(2, 8)]
_sw = SBL118.split(" ")
_k = next(i for i, w in enumerate(_sw) if cs.SIGLA_RE.search(w))   # the first SBLGNT critical sign of 2:8
RP_Q = " ".join(RP118.split()[_k:_k + 3]).rstrip(",.;·")           # RP 2:8 at the same word index
SBL_Q = " ".join(_sw[_k:_k + 2]).rstrip(",.;·")                    # SBLGNT 2:8 inside its signs
SIG_Q = " ".join(_sw[_k:_k + 4]).rstrip(",.;·")                    # a span with the critical signs inside it
NOSIG_Q = cs.SIGLA_RE.sub("", SIG_Q)
RP19 = first3(RP[(2, 9)])
RP24 = RP19   # the predecessors' name for 'the next verse's opening words', kept for the ported vectors
NFD_Q = unicodedata.normalize("NFD", RP_Q)
ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "̀́͂"))   # accents only
SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
_w = RP_Q.split(" ")
CUT_END = " ".join(_w[:2] + [_w[2][:-1]])
CUT_START = _w[1][1:] + " " + _w[2]   # the cut is made in the second word, as in the source
ROOT_IN = max(_w, key=len)[1:-1]   # re-pointed: the longest word's root
check("fixtures: tiers of the sliced Greek forms are as the vectors need",
      [collate(RP_Q, RP118), collate(RP_Q, SBL118), collate(SBL_Q, SBL118), collate(SBL_Q, RP118),
       collate(SIG_Q, SBL118), collate(NOSIG_Q, SBL118), collate(NFD_Q, RP118), collate(ACC_Q, RP118),
       collate(SKEL_Q, RP118), collate(CUT_END, RP118), collate(CUT_START, RP118), collate(ROOT_IN, RP118)]
      == ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"],
      [RP_Q, SBL_Q, SIG_Q])
# L: created | 1:19: SBLGNT's only critical sign opens the sliced run, so the run without it is a plain substring
_l19 = SBL[(1, 19)].split(" ")
_k19 = next(i for i, w in enumerate(_l19) if cs.SIGLA_RE.search(w))
LEAD_SIG_Q = " ".join(_l19[_k19:_k19 + 3]).rstrip(",.;·")
LEAD_NOSIG_Q = cs.SIGLA_RE.sub("", LEAD_SIG_Q)
check("leading-sign fixture: SBLGNT 1:19's run opens with its only sign; with and without it the run is byte-true",
      bool(cs.SIGLA_RE.match(LEAD_SIG_Q)) and len(cs.SIGLA_RE.findall(LEAD_SIG_Q)) == 1
      and collate(LEAD_SIG_Q, SBL[(1, 19)]) == "byte" and collate(LEAD_NOSIG_Q, SBL[(1, 19)]) == "byte", [LEAD_SIG_Q])
# L: ported=the predecessors' created zone fixtures, re-pointed | RP 17:21, 18:11 and 23:14 (SBLGNT prints none of
#    them); and two verses where RP and SBLGNT differ, chosen by code: the first rp_sbl_differences verses whose
#    opening words meet the other witness at skeleton only, even with SBLGNT's signs removed (as bind reads sbl:)
RPZ = {p: first3(RP[p]) for p in sorted(SBL_ABSENT)}
RP1424 = RPZ[(18, 11)]   # the predecessor's name, kept for the ported vectors: here RP's opening words at 18:11
_DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["rp_sbl_differences"]}


def _strip(t):
    return re.sub(" {2,}", " ", cs.SIGLA_RE.sub("", t))


def _diff_ok(p):
    r, s = first3(RP[p]), first3(SBL[p])
    return (collate(r, RP[p]) == "byte" and collate(r, SBL[p]) == "skeleton" and collate(r, _strip(SBL[p])) != "byte"
            and collate(s, SBL[p]) == "byte" and collate(s, RP[p]) == "skeleton")


DIFF_A, DIFF_B = [p for p in sorted(_DIFFS) if p in SBL and _diff_ok(p)][:2]
RPD, SBLD = first3(RP[DIFF_A]), first3(SBL[DIFF_A])
SBLD2 = first3(SBL[DIFF_B])
check("zone and differing-verse fixtures (%d:%d and %d:%d): RP's zone openings are byte-true; 2:8 and both are "
      "rp_sbl_differences verses; SBLGNT prints none of the zone verses" % (DIFF_A + DIFF_B),
      [collate(RPZ[p], RP[p]) for p in sorted(RPZ)] == ["byte"] * 3 and {DIFF_A, DIFF_B, (2, 8)} <= _DIFFS
      and not set(RPZ) & set(SBL), [RPZ, RPD, SBLD, SBLD2])
# L: created | 6:13, an rp_sbl_differences verse: RP prints a closing clause SBLGNT lacks, and SBLGNT's last words
#    carry a critical sign
_r613, _s613 = RP[(6, 13)].split(), SBL[(6, 13)].split()
Q613_RP = " ".join(_r613[len(_s613):][:4]).rstrip(",.;·")   # the opening of the clause only RP prints
Q613_SBL = " ".join(_s613[-3:]).rstrip(",.;·")              # SBLGNT's last words, with their sign
check("6:13 fixtures: RP's clause is byte in RP and none in SBLGNT; SBLGNT's signed close is byte in SBLGNT and "
      "skeleton in RP; 6:13 is an rp_sbl_differences verse",
      [collate(Q613_RP, RP[(6, 13)]), collate(Q613_RP, SBL[(6, 13)]), collate(Q613_SBL, SBL[(6, 13)]),
       collate(Q613_SBL, RP[(6, 13)])] == ["byte", "none", "byte", "skeleton"] and (6, 13) in _DIFFS
      and bool(cs.SIGLA_RE.search(Q613_SBL)), [Q613_RP, Q613_SBL])
WEB118 = " ".join(WEB[(2, 8)].split()[:4]).rstrip(",.;:")   # the 2:8 WEB opening (the predecessors' name kept)
# L: ported=the predecessors' created transliteration fixtures, re-pointed | Semitic words in Matthew, sliced from RP
#    and WEB: Emmanuel (1:23), Raca (5:22), Hosanna (21:9), korbanas (27:6, which WEB translates) and sabachthani (27:46)


def _gk(p, pre):
    return next(w for w in RP[p].split() if cs.fold_greek(w).startswith(pre)).rstrip(",.;·")


def _en(p, word):
    w = next(w for w in WEB[p].split() if w.strip(",.;:?!“”‘’").startswith(word))
    return w.split("[")[0].strip(",.;:?!“”‘’")


SEMITIC = {(1, 23): (_gk((1, 23), "εμμανουηλ"), _en((1, 23), "Immanuel")),
           (5, 22): (_gk((5, 22), "ρακα"), _en((5, 22), "Raca")),
           (21, 9): (_gk((21, 9), "ωσαννα"), _en((21, 9), "Hosanna")),
           (27, 6): (_gk((27, 6), "κορβαν"), None),
           (27, 46): (_gk((27, 46), "σαβαχθανι"), _en((27, 46), "sabachthani"))}
TRANSLIT = [w for pair in SEMITIC.values() for w in pair if w]
check("Semitic-word fixtures: each Greek form is byte-true to RP at its verse, each English form stands in WEB",
      all(collate(g, RP[p]) == "byte" and (e is None or e in WEB[p]) for p, (g, e) in SEMITIC.items())
      and "[fn]" not in WEB118, SEMITIC)
# L: created | 5:18 speaks of the iota and the keraia of the Law: RP's words from the iota to the keraia, and WEB's
#    'smallest letter' and 'tiny pen stroke', each sliced from the verse
_r518 = RP[(5, 18)].split()
_i0 = next(i for i, w in enumerate(_r518) if cs.fold_greek(w).startswith("ιωτα"))
_i1 = next(i for i, w in enumerate(_r518) if cs.fold_greek(w).startswith("κεραια"))
IOTA_Q = " ".join(_r518[_i0:_i1 + 1]).rstrip(",.;·")
_w518 = WEB[(5, 18)]
W518_A = _w518[_w518.index("smallest letter"):_w518.index("smallest letter") + len("smallest letter")]
W518_B = _w518[_w518.index("tiny pen stroke"):_w518.index("tiny pen stroke") + len("tiny pen stroke")]
check("5:18 fixtures: the iota-to-keraia run is byte-true to RP; WEB carries both phrases",
      collate(IOTA_Q, RP[(5, 18)]) == "byte" and bool(W518_A and W518_B), [IOTA_Q])
# L: ported=the predecessors' created double-amen fixtures (the predecessor re-pointed them to its me genoito arm),
#    re-pointed to EARS, an armed Matthew family with three members: members and non-members, and its Greek formula
#    sliced from RP at the first member and from SBLGNT at the second
CAL_FAM = "EARS"
MG_RX, MG_LABEL = cs.DEVICE_CLAIM_RX[CAL_FAM]
DA = sorted(cs.DEVICE_PAIRS[CAL_FAM])
DA_IN, DA2_IN = DA[0], DA[1]
DA_OUT, DA_OUT2, DA2_OUT = (DA_IN[0], DA_IN[1] - 1), (DA_IN[0], DA_IN[1] - 2), (DA2_IN[0], DA2_IN[1] + 1)
_mg = MG_RX.search(RP[DA_IN])
AMEN_GK = RP[DA_IN][_mg.start():_mg.end()]   # the predecessors' name, kept for the ported vectors: here the EARS formula
_mg2 = MG_RX.search(SBL[DA2_IN])
AMEN_GK2 = SBL[DA2_IN][_mg2.start():_mg2.end()]
MG_OUT_GK = first3(RP[DA_OUT])
check("device fixtures: the outside verses exist and lie outside EARS_PAIRS; the formula slices are byte-true to RP "
      "and SBLGNT", all(p not in DA and 1 <= p[1] <= LAST_VERSE[p[0]] for p in (DA_OUT, DA_OUT2, DA2_OUT))
      and collate(AMEN_GK, RP[DA_IN]) == "byte" and collate(AMEN_GK2, SBL[DA2_IN]) == "byte"
      and not MG_RX.search(MG_OUT_GK), [DA_IN, DA_OUT, DA2_IN, DA2_OUT, AMEN_GK, AMEN_GK2, MG_OUT_GK])
HEB3 = chr(0x5d3) + chr(0x5d1) + chr(0x5e8)   # a three-letter Hebrew word built by escape (no aleph: aleph is also a manuscript siglum)
PAPYRUS = "\U0001d513" + "1"   # P1, a papyrus of Matthew

SECTION = "2"
# 2. VECTORS (decision_id, boundary_evidence_refs, expected problem substring or None for "no problem at all")
CS_VECTORS = [
    # L: ported=cs_puncta_web_4_20_red | no puncta site in Matthew: the claim stays RED
    ("cs_puncta_web_4_20_red", ["web:Matt.4.20-Matt.4.20 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_oshb_8_22_red | re-pointed to the rp: space, 8:12
    ("cs_puncta_rp_8_12_red", ["rp:Matt.8.12-Matt.8.12 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_puncta_web_1_20_bad
    ("cs_puncta_web_1_20_bad", ["web:Matt.1.21-Matt.1.21 puncta extraordinaria (single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_zone_bare_web_4_5 | negative: 4:5 is not a zone verse, so a bare ref is not listed
    ("cs_no_zone_bare_web_4_5_ok", ["web:Matt.4.5-Matt.4.5"], None),
    # L: ported=cs_zone_bare_web_4_1 | negative
    ("cs_no_zone_bare_web_4_1_ok", ["web:Matt.4.1-Matt.4.1"], None),
    # L: ported=cs_zone_bare_mt_4_2 | negative, re-pointed to rp:
    ("cs_no_zone_bare_rp_4_2_ok", ["rp:Matt.4.2-Matt.4.2"], None),
    # L: ported=cs_dan_zone_bare_web_5_31 | negative; the chapter's last verse, built by code
    ("cs_no_zone_bare_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_zone_bare_web_6_28 | negative; the chapter's last verse
    ("cs_no_zone_bare_web_6_last_ok", [xx("web", 6, LAST_VERSE[6])], None),
    # L: ported=cs_dan_zone_bare_mt_3_31 | negative, sbl:; the chapter's last verse
    ("cs_no_zone_bare_sbl_3_last_ok", [xx("sbl", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_zone_bare_mt_6_1 | negative, rp:
    ("cs_no_zone_bare_rp_6_1_ok", ["rp:Matt.6.1-Matt.6.1"], None),
    # L: ported=cs_dan_zone_bare_mt_6_29 | negative, sbl:
    ("cs_no_zone_bare_sbl_6_last_ok", [xx("sbl", 6, GREEK_LAST_VERSE[6])], None),
    # L: ported=cs_edge_web_3_30_ok | the chapter's last verse
    ("cs_edge_web_3_last_ok", [xx("web", 3, LAST_VERSE[3])], None),
    # L: ported=cs_edge_web_7_1_ok
    ("cs_edge_web_7_1_ok", ["web:Matt.7.1-Matt.7.1"], None),
    # L: ported=cs_dan_edge_web_5_30_ok | the chapter's last verse
    ("cs_edge_web_5_last_ok", [xx("web", 5, LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_3_30_ok | rp:, the chapter's last verse
    ("cs_edge_rp_3_last_ok", [xx("rp", 3, GREEK_LAST_VERSE[3])], None),
    # L: ported=cs_dan_edge_mt_5_30_ok | sbl:, the chapter's last verse
    ("cs_edge_sbl_5_last_ok", [xx("sbl", 5, GREEK_LAST_VERSE[5])], None),
    # L: ported=cs_dan_edge_mt_7_1_ok | rp:
    ("cs_edge_rp_7_1_ok", ["rp:Matt.7.1-Matt.7.1"], None),
    # L: ported=cs_dual_ok | offset zero: the right pairing is the verse of the same number
    ("cs_dual_ok", ["web:Matt.4.10-Matt.4.10 = rp:Matt.4.10"], None),
    # L: ported=cs_dual_bad | the source book's zone pairing is wrong arithmetic here
    ("cs_dual_bad", ["web:Matt.4.10-Matt.4.10 = rp:Matt.4.9"], "dual-cite arithmetic wrong"),
    # L: created | the sbl: and the reverse dual forms
    ("cs_dual_sbl_ok", ["web:Matt.15.3-Matt.15.3 = sbl:Matt.15.3"], None),
    ("cs_dual_sbl_bad", ["web:Matt.15.3-Matt.15.3 = sbl:Matt.15.4"], "dual-cite arithmetic wrong"),
    ("cs_dual_reverse_ok", ["rp:Matt.11.2-Matt.11.2 = web:Matt.11.2"], None),
    ("cs_dual_reverse_bad", ["sbl:Matt.11.2-Matt.11.2 = web:Matt.11.3"], "dual-cite arithmetic wrong"),
    # L: ported=cs_mt_qualifier_ok | the predecessor's Hebrew-witness qualifier, re-pointed to RP and SBL
    ("cs_rp_qualifier_ok", ["web:Matt.4.5-Matt.4.5 (RP 4:5)"], None),
    # L: created
    ("cs_sbl_qualifier_bad", ["web:Matt.4.5-Matt.4.5 (SBL 4:6)"], "Greek qualifier wrong"),
    ("cs_web_qualifier_ok", ["rp:Matt.4.5-Matt.4.5 (WEB 4:5)"], None),
    ("cs_web_qualifier_bad", ["sbl:Matt.4.5-Matt.4.5 (WEB 4.4)"], "WEB qualifier wrong"),
    ("cs_greek_qualifier_on_rp_bad", ["rp:Matt.4.5-Matt.4.5 (SBL 4:5)"], "Greek qualifier on a non-web ref"),
    # L: ported=cs_oshb_4_35_out_of_range | rp: space
    ("cs_rp_out_of_range", [xx("rp", 4, GREEK_LAST_VERSE[4] + 1)], "out of range for RP"),
    # L: created
    ("cs_sbl_out_of_range", [xx("sbl", 28, GREEK_LAST_VERSE[28] + 1)], "out of range for SBL"),   # the last Matthew chapter is 28
    # L: ported=cs_dan_web_3_31_out_of_range
    ("cs_web_3_out_of_range", [xx("web", 3, LAST_VERSE[3] + 1)], "out of range for WEB"),
    # L: created | chapter, verse 0 and range END guards in each space
    ("cs_chapter_past_last_bad", ["rp:Matt.%d.1" % (len(GREEK_LAST_VERSE) + 1)], "chapter out of range"),
    ("cs_verse_0_bad", ["web:Matt.%d.%d" % (1, 0)], "always invalid"),
    ("cs_range_end_bad", ["sbl:Matt.10.1-%d" % (GREEK_LAST_VERSE[10] + 1)], "range END out of range"),
    ("cs_range_backwards_bad", ["web:Matt.10.5-Matt.10.2"], "range END precedes start"),
    # L: ported=cs_small_letter | fabrication class
    ("cs_small_letter", ["web:Matt.1.1-Matt.1.1 small nun (single-witness)"], "NO special-letter segs of any class"),
    # L: ported=cs_large_letter | fabrication class
    ("cs_large_letter", ["web:Matt.1.1-Matt.1.1 large letter (single-witness)"], "NO special-letter segs of any class"),
    # L: created | denials pass
    ("cs_small_letter_denied_ok", ["web:Matt.1.1-Matt.1.1 (no small letter)"], None),
    ("cs_selah_denied_ok", ["rp:Matt.1.1-Matt.1.1 (no selah)"], None),
    # L: ported=cs_qumran_siglum | cross-tradition: a papyrus by number
    ("cs_papyrus_number", ["web:Matt.1.1-Matt.1.1 per P66"], "cross-tradition material"),
    # L: ported=cs_masada_siglum | a majuscule by name
    ("cs_majuscule_name", ["rp:Matt.1.1-Matt.1.1 per Codex Sinaiticus"], "cross-tradition material"),
    # L: ported=cs_dan_papyrus_siglum | the papyrus symbol
    ("cs_papyrus_symbol", ["web:Matt.1.1-Matt.1.1 per " + PAPYRUS], "cross-tradition material"),
    # L: ported=cs_dan_theodotion | a version; re-pointed from 3:23 (Matthew 3 ends at 3:17) to 3:15
    ("cs_version_vulgate", ["web:Matt.3.15-Matt.3.15 per the Vulgate"], "cross-tradition material"),
    # L: ported=cs_dan_greek_addition | another critical edition; re-pointed to 3:15 likewise
    ("cs_edition_na28", ["web:Matt.3.15-Matt.3.15 cf. NA28"], "cross-tradition material"),
    # L: created | the Septuagint (Swete is reference-only, OW-35), a majuscule number and symbol, a minuscule
    ("cs_lxx", ["web:Matt.10.16-Matt.10.16 the LXX wording"], "cross-tradition material"),
    ("cs_swete", ["rp:Matt.15.12-Matt.15.12 per Swete"], "cross-tradition material"),
    ("cs_ga_number", ["sbl:Matt.13.3-Matt.13.4 omitted by 03"], "cross-tradition material"),
    ("cs_aleph_symbol", ["sbl:Matt.13.3-Matt.13.3 ℵ reads otherwise"], "cross-tradition material"),
    ("cs_minuscule", ["rp:Matt.13.3-Matt.13.3 per minuscule 1739"], "cross-tradition material"),
    ("cs_own_witness_ok", ["rp:Matt.13.3-Matt.13.3 (Byzantine Textform; SBLGNT differs)"], None),
    # L: ported=the predecessors' created other-witness vectors (cs_p75, cs_bezae, cs_family_13, cs_peshitta,
    #    cs_westcott, and the predecessor's P46, P61, Boernerianus and Marcion vectors), re-pointed to Matthew's
    #    witnesses: its papyri and uncials, a minuscule family, the fathers who report on its text, and claims about what
    #    other witnesses read at 6:13, 17:21, 18:11 and 23:14
    ("cs_p75", ["web:Matt.1.1-Matt.1.1 per P75"], "cross-tradition material"),
    ("cs_p1", ["web:Matt.1.1-Matt.1.1 per P1"], "cross-tradition material"),
    ("cs_p64", ["rp:Matt.26.23-Matt.26.23 per P64 with P67"], "cross-tradition material"),
    ("cs_p104", ["rp:Matt.21.34-Matt.21.34 per P104"], "cross-tradition material"),
    ("cs_bezae", ["rp:Matt.4.9-Matt.4.9 Bezae reads otherwise"], "cross-tradition material"),
    ("cs_washingtonianus", ["rp:Matt.14.23-Matt.14.23 Washingtonianus leaves a gap here"], "cross-tradition material"),
    ("cs_koridethi", ["rp:Matt.13.3-Matt.13.3 Koridethi reads otherwise"], "cross-tradition material"),
    ("cs_family_13", ["web:Matt.13.3-Matt.13.3 per f13"], "cross-tradition material"),
    ("cs_papias", ["web:Matt.1.1-Matt.1.1 Papias reports the sayings in the Hebrew dialect"], "cross-tradition material"),
    ("cs_shem_tob", ["web:Matt.18.11-Matt.18.11 per Shem Tob's Hebrew text"], "cross-tradition material"),
    ("cs_old_syriac", ["web:Matt.1.16-Matt.1.16 per the Old Syriac"], "cross-tradition material"),
    ("cs_peshitta", ["web:Matt.1.1-Matt.1.1 per the Peshitta"], "cross-tradition material"),
    ("cs_westcott", ["sbl:Matt.1.19-Matt.1.19 as Westcott and Hort print it"], "cross-tradition material"),
    ("cs_6_13_others", ["rp:Matt.6.13-Matt.6.13 (omitted by Vaticanus)"], "cross-tradition material"),
    ("cs_17_21_manuscripts", ["web:Matt.17.21-Matt.17.21 (absent from the earliest manuscripts)"], "cross-tradition material"),
    ("cs_18_11_na28", ["rp:Matt.18.11-Matt.18.11 (NA28 omits it)"], "cross-tradition material"),
    ("cs_23_14_placed_before", ["rp:Matt.23.14-Matt.23.14 (23:14 stands before 23:13 in other witnesses)"],
     "cross-tradition material"),
    ("cs_23_14_tr", ["web:Matt.23.14-Matt.23.14 (the TR order)"], "cross-tradition material"),
    # L: ported=the predecessor's closing-verse placement and short-form vectors | disabled: Matthew prints no such
    #    passage and those patterns are dropped; the 23:14 placement vector above takes their place. Kept as a negative:
    #    a fourteen-chapter-form claim is no Matthew cross-tradition pattern
    ("cs_short_form_dropped_ok", ["web:Matt.14.23-Matt.14.23 the fourteen-chapter form ends here"], None),
    # L: ported=cs_selah | fabrication class
    ("cs_selah", ["web:Matt.1.1-Matt.1.1 selah"], "NO selah exists"),
    # L: ported=cs_kq_in_zone_ok | the claim is RED (no Matthew note layer); its denial passes
    ("cs_kq_dual_red", ["rp:Matt.4.9-Matt.4.9 = web:Matt.4.9 ketiv/qere"], "claims ketiv/qere"),  # fab
    ("cs_kq_dual_denied_ok", ["rp:Matt.4.9-Matt.4.9 = web:Matt.4.9 (no ketiv/qere)"], None),  # fab
    # L: created | a petuchah claim and its denial; a Hebrew run in a ref
    ("cs_petuchah_red", ["rp:Matt.7.1-Matt.7.1 petuchah before the verse"], "claims petuchah"),
    ("cs_petuchah_denied_ok", ["rp:Matt.7.1-Matt.7.1 (no petuchah precedes the verse)"], None),
    ("cs_hebrew_in_ref_red", ["rp:Matt.14.21-Matt.14.21 " + HEB3], "Hebrew run in ref entry"),
    # L: ported=the predecessors' created sbl-absent vectors, re-pointed to Matthew's three zone verses | SBLGNT prints
    #    no 17:21, 18:11 or 23:14, so an sbl: ref at any of them is RED as a ref, a range end or start, a dual cite and
    #    a qualifier; web: and rp: refs there are good (listed as zone refs when undisclosed)
    ("cs_17_21_sbl_red", ["sbl:Matt.17.21"], "SBLGNT prints no 17:21"),
    ("cs_18_11_sbl_xx_red", [xx("sbl", 18, 11)], "SBLGNT prints no 18:11"),
    ("cs_23_14_sbl_red", ["sbl:Matt.23.14"], "SBLGNT prints no 23:14"),
    ("cs_18_11_sbl_range_end_red", ["sbl:Matt.18.8-Matt.18.11"], "SBLGNT prints no 18:11"),
    ("cs_23_14_sbl_range_start_red", ["sbl:Matt.23.14-Matt.23.16"], "SBLGNT prints no 23:14"),
    ("cs_17_21_sbl_range_across_ok", ["sbl:Matt.17.20-Matt.17.22"], None),
    ("cs_17_21_web_ok", ["web:Matt.17.21"], None),
    ("cs_18_11_rp_ok", ["rp:Matt.18.11"], None),
    ("cs_23_14_rp_ok", ["rp:Matt.23.14"], None),
    ("cs_18_11_dual_sbl_red", ["web:Matt.18.11-Matt.18.11 = sbl:Matt.18.11"], "which SBLGNT does not print"),
    ("cs_18_11_dual_rp_ok", ["web:Matt.18.11-Matt.18.11 = rp:Matt.18.11"], None),
    ("cs_18_11_reverse_sbl_red", ["sbl:Matt.18.11 = web:Matt.18.11"], "SBLGNT prints no 18:11"),
    ("cs_18_11_sbl_qualifier_red", ["web:Matt.18.11-Matt.18.11 (SBL 18:11)"], "which SBLGNT does not print"),
    ("cs_18_11_rp_qualifier_ok", ["web:Matt.18.11-Matt.18.11 (RP 18:11)"], None),
    # L: created (re-pointed from the predecessor's empty-marker vectors) | 28:21 names no verse on any face, nor does
    #    a chapter 29; a dual cite or qualifier naming 28:21 is wrong arithmetic
    ("cs_28_21_web_red", ["web:Matt.28.21"], "out of range for WEB"),
    ("cs_28_21_rp_red", ["rp:Matt.28.21"], "out of range for RP"),
    ("cs_28_21_sbl_red", ["sbl:Matt.28.21"], "out of range for SBL"),
    ("cs_29_1_bare_red", ["Matt.29.1"], "non-Matt or malformed ref"),
    ("cs_29_1_rp_red", ["rp:Matt.29.1"], "chapter out of range"),
    ("cs_28_21_range_end_red", ["web:Matt.28.16-Matt.28.21"], "range END out of range"),
    ("cs_28_21_dual_red", ["web:Matt.28.20-Matt.28.20 = rp:Matt.28.21"], "dual-cite arithmetic wrong"),
    ("cs_28_21_web_qualifier_red", ["rp:Matt.28.20-Matt.28.20 (WEB 28:21)"], "WEB qualifier wrong"),
    # L: ported=the predecessors' created zone vectors, re-pointed | a bare zone ref is listed (WARN), never RED; 18:12
    #    is not a zone; a range across 18:11 is judged by its endpoints
    ("cs_zone_bare_web_18_11_warn", ["web:Matt.18.11"], None),
    ("cs_bare_web_18_12_ok", ["web:Matt.18.12"], None),
    ("cs_zone_bare_rp_23_14_warn", ["rp:Matt.23.14-Matt.23.14"], None),
    ("cs_zone_range_endpoints_ok", ["web:Matt.18.10-Matt.18.12"], None),
    # L: ported=the predecessors' created transliteration vectors, re-pointed | Semitic words in Matthew, in English
    #    and as Greek in an rp: ref, fire no arm
    *[("cs_translit_en_%d_%d_ok" % p, [xx("web", p[0], p[1], " %s (transliterated)" % e)], None)
      for p, (g, e) in SEMITIC.items() if e],
    *[("cs_translit_greek_%d_%d_ok" % p, [xx("rp", p[0], p[1], " " + g)], None) for p, (g, e) in SEMITIC.items()],
    # L: created | a row on 5:18 (the iota and the keraia), in WEB's words and in RP's, fires no arm
    ("cs_5_18_web_ok", [xx("web", 5, 18, " the %s and the %s of the law (iota and keraia)" % (W518_A, W518_B))], None),
    ("cs_5_18_rp_ok", [xx("rp", 5, 18, " " + IOTA_Q)], None),
    # L: created | a synoptic parallel is metadata, never boundary evidence: a Mark or Luke ref as an entry or inside an
    #    entry's annotation is RED (the same parallel named in prose passes, below)
    ("cs_synoptic_mark_ref_red", ["Mark.1.4"], "synoptic parallel"),
    ("cs_synoptic_luke_ref_red", ["rp:Luke.3.3"], "synoptic parallel"),
    ("cs_synoptic_in_tail_red", ["web:Matt.3.1-Matt.3.1 (cf. Mark.1.4)"], "synoptic parallel"),
    ("cs_synoptic_word_red", ["rp:Matt.3.1-Matt.3.1 (the Markan parallel opens here)"], "synoptic parallel"),
    # L: created | a predecessor's device claim is no Matthew device claim (its arms are removed)
    ("cs_predecessor_device_claim_ok", ["rp:Matt.5.21-Matt.5.21 (me genoito; single-witness)"], None),
]
ZONE_WARN = [("cs_zone_bare_web_18_11_warn", True), ("cs_bare_web_18_12_ok", False), ("cs_zone_bare_rp_23_14_warn", True),
             ("cs_zone_range_endpoints_ok", False), ("cs_17_21_web_ok", True), ("cs_18_11_rp_ok", True),
             ("cs_23_14_rp_ok", True), ("cs_18_11_dual_rp_ok", False), ("cs_18_11_rp_qualifier_ok", False),
             ("cs_no_zone_bare_web_4_5_ok", False)]
# L: created | the dual loop over every chapter's last verse (the source looped over its zones)
for c in GREEK_LAST_VERSE:
    last = GREEK_LAST_VERSE[c]
    CS_VECTORS.append(("cs_dual_last_%d_ok" % c, ["web:Matt.%d.%d = rp:Matt.%d.%d" % (c, last, c, last)], None))
    CS_VECTORS.append(("cs_dual_last_%d_bad" % c, ["web:Matt.%d.%d = sbl:Matt.%d.%d" % (c, last, c, last - 1)],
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
# L: created | prose-only cross-tradition names and synoptic parallels are metadata and pass
rep = sweep([{"decision_id": "cs_cross_prose_only_ok", "boundary_rationale": "P1 and the Old Syriac agree; Papias "
              "reports a Hebrew Matthew and some manuscripts lack 17:21; the LXX of Isaiah lies behind the quotation "
              "(Swete, reference-only); the Markan parallel at Mark.1.4 and Luke.3.3 is synoptic metadata",
              "boundary_evidence_refs": ["rp:Matt.10.16"]}], "cs_cross_prose")
expect_rows(rep, [("cs_cross_prose_only_ok", None, None)])
# L: created | CROSS: a positive and a negative for each class of Matthew's other witnesses
CROSS_CASES = [("per P1", "(RP 1:1)"), ("per P64", "per RP 64"), ("P104 reads", "P10-004 reads"),
               ("Codex Koridethi omits it", "Kori's edition"), ("ℵ reads", "N reads"), ("Ψ reads", RP118.split()[0]),
               ("omitted by 032", "at 1:032"), ("Papias reports it", "a papaya reports it"),
               ("Origen's commentary", "the origin of the commentary"), ("the Old Syriac", "the old syrup"),
               ("the Peshitta", "the parish"), ("Westcott and Hort", "the west coast"), ("the LXX", "the luxury"),
               ("per Swete", "a sweet wine"), ("Shem Tob's text", "Shem's son"), ("a Hebrew Matthew", "a Hebrew word"),
               ("the Gospel of the Hebrews", "the letter to the Hebrews"),
               ("the earliest manuscripts", "the earliest witnesses"),
               ("23:14 stands before 23:13", "the unit closes before 23:13"), ("the TR reads", "the tree reads"),
               ("the Diatessaron", "Robinson-Pierpont"), ("the Freer manuscript", "SBLGNT"), ("f13 reads", "f 3 reads"),
               ("the NU text", "the movable nu")]
for pos, neg in CROSS_CASES:
    check("CROSS: %r matches, %r does not" % (pos, neg), bool(cs.CROSS.search(pos)) and not cs.CROSS.search(neg))
_own = list(WEB.values()) + list(RP.values()) + list(SBL.values())
_refs = (["%s:Matt.%d.%d" % (k, c, v) for k, sp in SPACES.items() for c in sp for v in range(1, sp[c] + 1)]
         + ["Matt.%d.%d" % (c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)])
_hits = [t[:40] for t in _own + _refs if cs.CROSS.search(t)]
check("CROSS never fires on a Matt verse text or a Matt.C.V ref (%d texts, %d refs)" % (len(_own), len(_refs)),
      not _hits, _hits[:5])
_shits = [t[:40] for t in _own + _refs if cs.SYNOPTIC.search(t)]
check("SYNOPTIC never fires on a Matt verse text or a Matt.C.V ref", not _shits, _shits[:5])
# L: created | each regex on a positive and a negative
for name, rx, pos, neg in (
        ("CROSS", cs.CROSS, "per Codex Vaticanus", "per the Robinson-Pierpont Byzantine Textform"),
        ("CROSS number", cs.CROSS, "order of 05", "rp:Matt.1.10"),
        ("SYNOPTIC ref", cs.SYNOPTIC, "cf. Mark.1.4", "cf. Matt.1.4"),
        ("SYNOPTIC Luke", cs.SYNOPTIC, "Luke 3:3", "a lukewarm 3:3"),
        ("SYNOPTIC word", cs.SYNOPTIC, "the Lukan form", "the paragraph mark 4:5"),
        ("EARS", MG_RX, "a ho echon ota", "a non-ho-echon-ota refrain"),
        ("EARS Greek", MG_RX, AMEN_GK, MG_OUT_GK),
        ("GREEK_QUOTE", cs.GREEK_QUOTE, RP_Q, "Matt writes"),
        ("GREEK_REF", cs.GREEK_REF, "rp:Matt.1.19", "web:Matt.1.19"),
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
# L: created | a Semitic word (in Greek letters, sliced from RP, and in English, sliced from WEB) and the 5:18 words
#    fire no arm
_ARMS = (cs.MARK_WORD, cs.KQ_WORD, cs.PASEQ_WORD, cs.SELAH, cs.REVERSED_NUN, cs.LARGE_LETTER, cs.SMALL_LETTER,  # fab
         cs.PUNCTA, cs.HEB_RUN, cs.CROSS, cs.SYNOPTIC) + tuple(rx for rx, _ in cs.DEVICE_CLAIM_RX.values())
for w in TRANSLIT + [IOTA_Q, W518_A, W518_B]:
    check("Semitic word or 5:18 phrase %r fires no arm" % w, not [rx.pattern[:20] for rx in _ARMS if rx.search(w)])
# L: ported=the predecessors' alternate-text-file check, re-pointed | citation_sweep reads only Matthew files: no
#    non-docstring string names another book's file or a .csv alternate text
import ast  # noqa: E402
_tree = ast.parse((HERE / "citation_sweep.py").read_text(encoding="utf-8"))
_docs = {id(n.body[0].value) for n in ast.walk(_tree)
         if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)
         and isinstance(n.body[0].value, ast.Constant)}
check("citation_sweep reads no other book's file (no non-docstring string names one, or a .csv)",
      not [n.value for n in ast.walk(_tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
           and re.search(r"(?i)\b(?:john|rom|1cor|dan|ezek|mark|luke)_\w|_(?:john|rom|1cor|dan|ezek)\b|\.csv\b", n.value)
           and id(n) not in _docs])

SECTION = "3"
# 3. QUOTE TIER (the source's note-layer tier, re-pointed to the Greek quote binding). Prose fields.
HEB_VECTORS = [
    # L: ported=cs_verse_quote_ok | a Greek quote at byte tier at its rp: ref
    ("cs_verse_quote_ok", "“%s” (rp:Matt.2.8) opens the unit" % RP_Q, None),
    # L: ported=cs_dan_mixed_2_4_words_at_wrong_verse | the same quote at a wrong verse
    ("cs_words_at_wrong_verse", "“%s” (rp:Matt.2.9) opens the unit" % RP_Q, "does not collate against any nearby cited ref"),
    # L: ported=the predecessors' created 1:18 vectors, re-pointed | 2:8: each witness's words, each quote at each
    #    witness
    ("cs_2_8_rp_quote_at_sbl_red", "“%s” (sbl:Matt.2.8)" % RP_Q, "does not collate against any nearby cited ref"),
    ("cs_2_8_sbl_quote_at_sbl_ok", "“%s” (sbl:Matt.2.8)" % SBL_Q, None),
    ("cs_2_8_sbl_quote_at_rp_red", "“%s” (rp:Matt.2.8)" % SBL_Q, "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_disclosed_ok | re-pointed: an SBLGNT quote that carries its critical signs
    ("cs_sbl_with_sigla_ok", "“%s” (sbl:Matt.2.8)" % SIG_Q, None),
    # L: ported=cs_qere_undisclosed | re-pointed: the same quote without its signs passes and is listed
    ("cs_sbl_without_sigla_listed", "“%s” (sbl:Matt.2.8)" % NOSIG_Q, None),
    # L: created | 1:19: an SBLGNT quote whose only sign opens it, with and without the sign: both byte, neither listed
    ("cs_1_19_leading_sign_with_ok", "“%s” (sbl:Matt.1.19)" % LEAD_SIG_Q, None),
    ("cs_1_19_leading_sign_without_ok", "“%s” (sbl:Matt.1.19)" % LEAD_NOSIG_Q, None),
    # L: created | a quote with SBLGNT signs bound to rp: is RED
    ("cs_sigla_at_rp_red", "“%s” (rp:Matt.2.8)" % SIG_Q, "does not collate against any nearby cited ref"),
    # L: created | the overclaim tiers are RED; a web: ref never binds
    ("cs_accent_stripped_red", "“%s” (rp:Matt.2.8)" % ACC_Q, "tier accent_stripped"),
    ("cs_skeleton_red", "“%s” (rp:Matt.2.8)" % SKEL_Q, "tier skeleton"),
    ("cs_greek_with_web_ref_only_red", "“%s” (web:Matt.2.8)" % RP_Q, "has NO rp:/sbl: ref in its field"),
    # L: ported=cs_dan_aramaic_qere_disclosed_ok | disabled: Matthew has no second-language text and no note layer; the
    #    2:8 and 1:19 vectors above take its place
    # L: ported=cs_dan_aramaic_qere_undisclosed | disabled for the same reason
    # L: ported=cs_dan_mixed_2_4_hebrew_words_ok | re-pointed: two quotes in one field, each at its own ref
    ("cs_two_quotes_own_refs_ok", "“%s” (rp:Matt.2.8); then “%s” (rp:Matt.2.9)" % (RP_Q, RP19), None),
    # L: ported=cs_dan_mixed_2_4_aramaic_words_ok | re-pointed to the sbl: witness
    ("cs_sbl_quote_ok", "“%s” (sbl:Matt.2.8) closes it" % SBL_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in HEB_VECTORS], "quote_tier")
expect_rows(rep, HEB_VECTORS)
check("cs_sbl_without_sigla_listed: in sbl_sigla_stripped",
      any(x.startswith("cs_sbl_without_sigla_listed:") for x in rep["sbl_sigla_stripped"]), rep["sbl_sigla_stripped"])
check("cs_sbl_with_sigla_ok: not in sbl_sigla_stripped",
      not any(x.startswith("cs_sbl_with_sigla_ok:") for x in rep["sbl_sigla_stripped"]))
check("cs_1_19_leading_sign_without_ok: byte as a plain substring, not in sbl_sigla_stripped",
      not any(x.startswith("cs_1_19_leading_sign_") for x in rep["sbl_sigla_stripped"]))
# L: ported=the predecessors' created zone-quote vectors, re-pointed | 17:21, 18:11 and 23:14: an sbl: binding cannot
#    bind (SBLGNT prints none of them); an rp: binding binds to RP's text there. 28:21 names no verse: tier none. The
#    two differing verses chosen above: each witness's words bind to their own witness and fail the other; 6:13
#    (created): RP's closing clause binds to RP only, SBLGNT's signed close to SBLGNT only. The predecessors' two
#    double-bracket vectors are disabled: no Matthew witness prints a double bracket (section 1). The Semitic words
#    and the 5:18 words in Greek; a WEB quote at 2:8
ZP_VECTORS = [
    *[("cs_q_%d_%d_at_sbl_red" % p, "“%s” (sbl:Matt.%d.%d)" % ((RPZ[p],) + p), "which SBLGNT does not print")
      for p in sorted(RPZ)],
    *[("cs_q_%d_%d_at_rp_ok" % p, "“%s” (rp:Matt.%d.%d)" % ((RPZ[p],) + p), None) for p in sorted(RPZ)],
    ("cs_q_28_21_at_rp_red", "“%s” (%s)" % (first3(RP[(28, 20)]), "rp:Matt.%d.%d" % END), "tier none"),
    ("cs_q_diff_rp_at_rp_ok", "“%s” (rp:Matt.%d.%d)" % ((RPD,) + DIFF_A), None),
    ("cs_q_diff_rp_at_sbl_red", "“%s” (sbl:Matt.%d.%d)" % ((RPD,) + DIFF_A), "tier skeleton"),
    ("cs_q_diff_sbl_at_sbl_ok", "“%s” (sbl:Matt.%d.%d)" % ((SBLD,) + DIFF_A), None),
    ("cs_q_diff_sbl_at_rp_red", "“%s” (rp:Matt.%d.%d)" % ((SBLD,) + DIFF_A), "tier skeleton"),
    ("cs_q_diff2_sbl_ok", "“%s” (sbl:Matt.%d.%d)" % ((SBLD2,) + DIFF_B), None),
    ("cs_q_diff2_sbl_at_rp_red", "“%s” (rp:Matt.%d.%d)" % ((SBLD2,) + DIFF_B), "tier skeleton"),
    ("cs_q_6_13_rp_at_rp_ok", "“%s” (rp:Matt.6.13)" % Q613_RP, None),
    ("cs_q_6_13_rp_at_sbl_red", "“%s” (sbl:Matt.6.13)" % Q613_RP, "tier none"),
    ("cs_q_6_13_sbl_at_sbl_ok", "“%s” (sbl:Matt.6.13)" % Q613_SBL, None),
    ("cs_q_6_13_sbl_at_rp_red", "“%s” (rp:Matt.6.13)" % Q613_SBL, "tier skeleton"),
    *[("cs_q_semitic_%d_%d_ok" % p, "the word “%s” (rp:Matt.%d.%d)" % ((g,) + p), None) for p, (g, e) in SEMITIC.items()],
    ("cs_q_5_18_ok", "the iota and the keraia “%s” (rp:Matt.5.18)" % IOTA_Q, None),
    ("cs_q_web_2_8_ok", "“%s” (web:Matt.2.8)" % WEB118, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ZP_VECTORS], "zone_quotes")
expect_rows(rep, ZP_VECTORS)
check("no zone, differing-verse or 6:13 quote is listed as sigla_stripped",
      not [x for x in rep["sbl_sigla_stripped"] if x.startswith("cs_q_")], rep["sbl_sigla_stripped"])
_gq = list(cs.GREEK_QUOTE.finditer("⟦" + RP1424 + "⟧"))
check("GREEK_QUOTE leaves double brackets out of a run (lineage; no Matthew witness prints one)",
      _gq and not any("⟦" in m.group(0) or "⟧" in m.group(0) for m in _gq) and not cs.GREEK_QUOTE.search("⟦⟧"))
check("SBLGNT prints no 17:21, 18:11 or 23:14, so no SBLGNT critical sign or quote can stand there",
      not any(p in SBL for p in SBL_ABSENT))

# 4. REGRESSION (puncta and the note layer)
PUNCTA2_CS = [
    # L: ported=cs_puncta_negated_ok
    ("cs_puncta_negated_ok", ["web:Matt.1.5-Matt.1.5 (no puncta here)"], None),
    # L: ported=cs_puncta_denied_true_ok | rp:Matt.8.10 (the predecessor's ref, numerals kept; 8:10 exists in Matthew)
    ("cs_puncta_denied_true_ok", ["rp:Matt.8.10-Matt.8.10 (no puncta)"], None),
    # L: ported=cs_puncta_range_red | 8:1-13, 8:10
    ("cs_puncta_range_red", ["web:Matt.8.1-Matt.8.13 (puncta at 8:10, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_kq_editorial_note_ok | negative: Matthew has no editorial note layer, so the claim is RED
    ("cs_kq_editorial_note_red", ["rp:Matt.2.9-Matt.2.9 (editorial note, single-witness: a ketiv/qere read)"], "claims ketiv/qere"),  # fab
    # L: ported=cs_kq_none_bad
    ("cs_kq_none_bad", ["rp:Matt.1.2-Matt.1.2 (ketiv/qere, single-witness)"], "claims ketiv/qere"),  # fab
]
# 5. T1 REVIEW REGRESSIONS
T1_CS = [
    # L: ported=cs_t1_01_wrong_number_in_covering_range
    ("cs_t1_01_wrong_number_in_covering_range", ["web:Matt.8.1-Matt.8.13 (puncta at 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t1_03_double_negation_asserts_presence_red
    ("cs_t1_03_double_negation_asserts_presence_red", ["rp:Matt.8.10-Matt.8.10 (not without puncta, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_negation_naming_a_verse_ok
    ("cs_negation_naming_a_verse_ok", ["web:Matt.8.1-Matt.8.13 (no puncta at 8:10)"], None),
]
# 6. T2 REVIEW REGRESSIONS
T2_CS = [
    # L: ported=cs_t2_01_decoy_site_number
    ("cs_t2_01_decoy_site_number", ["web:Matt.8.1-Matt.8.13 (cf. 8:10; but the true puncta claim here is verse 8:5, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_claim_near_other_number_red
    ("cs_t2_02_claim_near_other_number_red", ["web:Matt.8.1-Matt.8.13 (8:9 nearby; puncta extraordinaria stand at 8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_02_range_red
    ("cs_t2_02_range_red", ["web:Matt.8.1-Matt.8.13 (puncta extraordinaria across 8:8-8:10, single-witness)"],
     "claims puncta extraordinaria"),
    # L: ported=cs_t2_03_distant_negation_true_ok
    ("cs_t2_03_distant_negation_true_ok",
     ["web:Matt.8.1-Matt.8.13 (the text absolutely does not under any reading carry puncta extraordinaria at 8:10, single-witness)"], None),
    # L: ported=cs_t2_05_mt_phrase_puncta_red | the phrase re-pointed to 'RP 8.12'
    ("cs_t2_05_rp_phrase_puncta_red", ["web:Matt.5.2-Matt.5.2 (RP 8.12 puncta extraordinaria, single-witness)"], "claims puncta extraordinaria"),
    # L: ported=cs_dan_t2_05_mt_phrase_is_not_a_qualifier_ok
    ("cs_t2_05_rp_phrase_is_not_a_qualifier_ok", ["web:Matt.5.2-Matt.5.2 (RP 8.12 is cited for comparison only)"], None),
    # L: ported=cs_mixed_two_numbers_red | re-pointed: the second number is 8:12 (the source's next verse is a number
    #    the port's scan refuses as a predecessor fact pattern; both are non-sites, so the vector is unchanged)
    ("cs_mixed_two_numbers_red", ["web:Matt.8.1-Matt.8.13 (puncta extraordinaria at 8:10 and 8:12, single-witness)"], "claims puncta extraordinaria"),
]
# 8. R4 (ii)
R4II_CS = [
    # L: ported=cs_r4ii_novel_a_paren_nonsite
    ("cs_r4ii_novel_a_paren_nonsite", ["web:Matt.8.1-Matt.8.13 puncta extraordinaria (8:5)"], "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_novel_a2_distant_nonsite
    ("cs_r4ii_novel_a2_distant_nonsite",
     ["web:Matt.8.1-Matt.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:5"],
     "claims puncta extraordinaria"),
    # L: ported=cs_r4ii_paren_number_red
    ("cs_r4ii_paren_number_red", ["web:Matt.8.1-Matt.8.13 puncta extraordinaria (8:10, single-witness)"], "names a verse that carries none"),
    # L: ported=cs_r4ii_distant_number_red
    ("cs_r4ii_distant_number_red",
     ["web:Matt.8.1-Matt.8.13 puncta extraordinaria are recorded in this measured span by the single witness, standing at verse 8:10"],
     "names a verse that carries none"),
]
# 9. T4 FINDINGS
T4_CS = [
    # L: ported=cs_t4_01_decoy_letter_id_red
    ("cs_t4_01_decoy_letter_id_red",
     ["web:Matt.8.1-Matt.8.13 puncta extraordinaria (cross-referenced at row R4.5 in the ledger), single-witness"], "the ref covers no site"),
    # L: ported=cs_t4_01_dotted_dan_ref_still_binds
    ("cs_t4_01_dotted_ref_still_binds", ["web:Matt.8.1-Matt.8.13 puncta extraordinaria (Matt.8.5, single-witness)"],
     "names a verse that carries none"),
    # L: ported=cs_t4_03_puncta_denial_after_nonsite_ok
    ("cs_t4_03_puncta_denial_after_nonsite_ok",
     ["web:Matt.8.1-Matt.8.10 puncta extraordinaria would be expected at 8:5 but none stands"], None),
    # L: ported=cs_t4_03_puncta_denial_after_true_ok
    ("cs_t4_03_puncta_denial_after_true_ok",
     ["rp:Matt.8.10-Matt.8.10 puncta extraordinaria would be expected here but none stands"], None),
    # L: ported=cs_t4_04_number_without_disclosure_red
    ("cs_t4_04_number_without_disclosure_red", ["web:Matt.8.1-Matt.8.13 puncta extraordinaria (8:10)"], "claims puncta extraordinaria"),
    # L: ported=cs_t4_04_spaced_single_witness_red
    ("cs_t4_04_spaced_single_witness_red", ["web:Matt.8.1-Matt.8.13 puncta extraordinaria at 8:10, single witness"], "claims puncta extraordinaria"),
]
# 9b. E4
E4_CS = [
    # L: ported=cs_e4_a2_positive_then_denial_nonsite_red
    ("cs_e4_a2_positive_then_denial_nonsite_red",
     ["web:Matt.8.1-Matt.8.13 puncta extraordinaria stand at 8:5 but none is present in ch 9, single-witness"], "claims puncta extraordinaria"),
    # L: ported=cs_e4_a2_positive_then_denial_red | re-pointed: the denied verse is 8:12 (as in section 6)
    ("cs_e4_a2_positive_then_denial_red",
     ["web:Matt.8.1-Matt.8.13 puncta extraordinaria stand at 8:10 but none is present at 8:12, single-witness"], "names a verse that carries none"),
    # L: ported=cs_e4_a3_mark_spaced_single_witness_ok | negative: no Matthew witness carries a paragraph mark
    ("cs_e4_a3_mark_spaced_single_witness_red", ["rp:Matt.3.12-Matt.3.12 samekh (single witness)"], "claims samekh"),  # fab
    # L: ported=cs_e4_a3_paseq_spaced_single_witness_ok | negative: no Matthew witness carries one
    ("cs_e4_a3_paseq_spaced_single_witness_red", ["rp:Matt.3.2-Matt.3.2 paseq (count-only, single witness)"], "claims paseq"),  # fab
]
REF_SETS = PUNCTA2_CS + T1_CS + T2_CS + R4II_CS + T4_CS + E4_CS
rep = sweep([{"decision_id": d, "boundary_evidence_refs": r} for d, r, _ in REF_SETS], "ref_sets")
for SECTION, _vs in (("4", PUNCTA2_CS), ("5", T1_CS), ("6", T2_CS), ("8 (src 533)", R4II_CS), ("9 (src 548)", T4_CS),
                     ("9b (src 567)", E4_CS)):
    expect_rows(rep, _vs)

SECTION = "5/6 (src 584)"
# 5/6 (the note-layer binding regressions, re-pointed to the Greek binding). Prose fields.
T1_HEB = [
    # L: ported=cs_t1_04_second_qere_rides_on_distant_disclosure | re-pointed: the second quote binds to its own ref
    ("cs_t1_04_second_quote_binds_own_ref", "“%s” (rp:Matt.2.8). Later, “%s” (rp:Matt.2.9)." % (RP_Q, RP_Q),
     "does not collate against any nearby cited ref"),
    # L: ported=cs_qere_cited_at_wrong_verse_refused | this tool binds to the ONE nearest ref, so a right ref further off
    #    in another sentence does not rescue it
    ("cs_quote_cited_at_wrong_verse_refused",
     "The unit turns at rp:Matt.2.8. Its next verse reads “%s” (rp:Matt.2.10)." % RP19, "bound to rp:Matt.2.10"),
]
T2_HEB = [
    # L: ported=cs_t2_04_short_gap_second_qere | two quotes a short gap apart, each at its own ref
    ("cs_t2_04_short_gap_second_quote", "“%s” (rp:Matt.2.8), “%s” (rp:Matt.2.9)" % (RP_Q, RP19), None),
    # L: ported=cs_d3_raw_noncanonical_qere_ok | an NFD copy is copy degradation, not a problem
    ("cs_d3_nfd_quote_degraded", "“%s” (rp:Matt.2.8)" % NFD_Q, None),
]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in T1_HEB + T2_HEB], "heb_regressions")
expect_rows(rep, T1_HEB + T2_HEB)
check("cs_d3_nfd_quote_degraded: in nfd_degraded",
      any(x.startswith("cs_d3_nfd_quote_degraded:") for x in rep["nfd_degraded"]), rep["nfd_degraded"])

SECTION = "7"
# 7. DEVICES (the source's calendar section, re-pointed). Every constant against the pinned inventory, read at run
#    time; every count is the inventory's own (claim_arm_evidence), never a number typed here.
INV = json.loads((BOOK / "matt_device_inventory.json").read_text(encoding="utf-8"))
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


def _n(x):
    return len(x) if isinstance(x, (list, dict)) else x


# T1 logic change: Matthew's claim_arm_evidence carries sbl_only_pairs as a list, not a count, so both are read by _n
check("device counts equal the inventory's own claim_arm_evidence rp_pairs and sbl_only_pairs",
      all(len(_pairs(f + "_PAIRS")) == _n(EV[f]["rp_pairs"]) and len(_pairs(f + "_SBL_ONLY_PAIRS")) == _n(EV[f]["sbl_only_pairs"])
          for f in FAMS), {f: (len(_pairs(f + "_PAIRS")), EV[f]["rp_pairs"]) for f in FAMS})
_SBL_ONLY = {f: sorted(_pairs(f + "_SBL_ONLY_PAIRS")) for f in FAMS}
check("every _SBL_ONLY_PAIRS set is read exactly as the inventory holds it (%d non-empty), and no armed family has one"
      % sum(1 for v in _SBL_ONLY.values() if v),
      {f: sorted(v) for f, v in cs.DEVICE_SBL_ONLY_PAIRS.items()} == _SBL_ONLY
      and not [f for f in cs.DEVICE_CLAIM_FAMILIES if _SBL_ONLY[f]], {f: v for f, v in _SBL_ONLY.items() if v})
_HITS = CSC["in_sbl_absent_hits"]
check("in_sbl_absent_hits is no *_PAIRS key; for every family it equals that family's pairs inside SBL_ABSENT; each "
      "non-empty entry belongs to an unarmed family (%s)" % sorted(f for f, v in _HITS.items() if v),
      "in_sbl_absent_hits" not in cs.PAIRSETS and set(_HITS) <= set(FAMS)
      and all({tuple(p) for p in _HITS.get(f, [])} == _pairs(f + "_PAIRS") & set(SBL_ABSENT) for f in FAMS)
      and not [f for f, v in _HITS.items() if v and f in cs.DEVICE_CLAIM_FAMILIES])
check("the predecessor's hits key is absent from the inventory; Matthew's in_sbl_absent_hits stands in its place",
      "doxology_hits" not in CSC and "in_sbl_absent_hits" in CSC)
check("DEVICE_NO_ONSET is EMPTY (count 0) and equals the inventory", cs.DEVICE_NO_ONSET == _pairs("DEVICE_NO_ONSET") == set())
check("the predecessor's topic-marker, frame and double-amen keys are absent from the inventory",
      not any(k in CSC for k in ("TOPIC_MARKER_PAIRS", "FRAME_IN_BODY_PAIRS", "FRAME_edges", "DOUBLE_AMEN_PAIRS")))
check("the armed families are the inventory's measured-clean candidates, each closed_formula_clean, none with a pair "
      "in 17:21, 18:11 or 23:14 (%d armed)" % len(cs.DEVICE_CLAIM_FAMILIES),
      set(cs.DEVICE_CLAIM_FAMILIES) <= set(CSC["claim_arm_candidates_measured_clean"])
      and set(cs.DEVICE_CLAIM_RX) == set(cs.DEVICE_CLAIM_FAMILIES)
      and all(EV[f]["closed_formula_clean"] and not _pairs(f + "_PAIRS") & set(SBL_ABSENT) for f in cs.DEVICE_CLAIM_FAMILIES),
      cs.DEVICE_CLAIM_FAMILIES)
check("every measured-clean candidate is armed (the decision covers the whole clean set)",
      set(CSC["claim_arm_candidates_measured_clean"]) == set(cs.DEVICE_CLAIM_FAMILIES))
_PRED_ARMS = ("ME_GENOITO", "APOSTROPHE", "APPEAL", "OU_MONON_DE", "PRESCRIPT", "COMMENDATION", "GRACE_BENEDICTION",
              "PEACE_BENEDICTION", "DOUBLE_AMEN")
check("the predecessors' arms are removed (none of their families is a Matthew family)",
      not [f for f in _PRED_ARMS if f in cs.DEVICE_CLAIM_RX or f in FAMS] and not hasattr(cs, "DOUBLE_AMEN"))
check("the constants are read at run time from the pinned inventory",
      cs.INVENTORY.resolve() == (BOOK / "matt_device_inventory.json").resolve())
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
_PD_RP = sorted(p for p, t in RP.items() if _PD.search(t))
check("the double amen stands in 0 RP and 0 SBLGNT verses of Matthew; peri de stands in the same %d verses of each "
      "witness and keys no family" % len(_PD_RP),
      not [p for s in (RP, SBL) for p, t in s.items() if _AA.search(t)]
      and _PD_RP == sorted(p for p, t in SBL.items() if _PD.search(t)) and "TOPIC_MARKER_PAIRS" not in CSC, _PD_RP)
_pd = _PD.search(RP[_PD_RP[0]])
PD_GK = RP[_PD_RP[0]][_pd.start():_pd.end()]
_F = {"i": "%d:%d" % DA_IN, "o": "%d:%d" % DA_OUT, "i2": "%d:%d" % DA2_IN, "o2": "%d:%d" % DA2_OUT,
      "o3": "%d:%d" % DA_OUT2, "id": "%d.%d" % DA_IN, "od": "%d.%d" % DA_OUT, "i2d": "%d.%d" % DA2_IN,
      "o2d": "%d.%d" % DA2_OUT, "o3d": "%d.%d" % DA_OUT2, "lab": MG_LABEL}


def F(s):
    return s.format(**_F)


def FR(d, s, expect=None):
    return (d, {"boundary_rationale": F(s)}, None if expect is None else F(expect))


def FREF(d, r, expect=None):
    return (d, {"boundary_evidence_refs": [F(r)]}, None if expect is None else F(expect))


CAL_ROWS = [
    # L: ported=cal_onset_10_4_ok | a unit opening at an EARS refrain: the onset arm never fires (DEVICE_NO_ONSET empty)
    ("cal_onset_in_ok", {"span": F("Matt.{id}-Matt.{id}"), "boundary_rationale": F("the onset is the {lab} at {i}")}, None),
    # L: ported=cal_onset_10_5_ok
    ("cal_onset_out_ok", {"span": F("Matt.{od}-Matt.{id}")}, None),
    # L: ported=cal_onset_10_4_no_formula_ok
    ("cal_onset_no_formula_ok", {"span": F("Matt.{o3d}-Matt.{od}")}, None),
    # L: ported=cal_onset_web_10_4_ok
    ("cal_onset_web_ok", {"span": F("web:Matt.{id}-Matt.{id}")}, None),
    # L: ported=cal_onset_10_4_single_ok
    ("cal_onset_single_ok", {"span": F("Matt.{i2d}-Matt.{i2d}")}, None),
    # L: ported=cal_dan_calendar_date_onset_ok | re-pointed: a unit opening just after an EARS refrain
    ("cal_after_member_onset_ok", {"span": F("Matt.{o2d}-Matt.{o2d}"),
                                   "boundary_rationale": F("the unit opens at {o2}, not a {lab}")}, None),
    # L: ported=cal_prose_claim_10_4_bad
    FR("cal_prose_claim_bad", "the {lab} at {o} opens the unit", "claims a {lab} at {o}"),
    # L: ported=cal_prose_number_first_bad
    FR("cal_prose_number_first_bad", "Matt.{od} is a {lab}", "claims a {lab} at {o}"),
    # L: ported=cal_prose_list_bad
    FR("cal_prose_list_bad", "{lab} at {i}, {i2} and {o2}", "claims a {lab} at {o2}"),
    # L: ported=cal_prose_double_negation_bad
    FR("cal_prose_double_negation_bad", "{o} is not without a {lab}", "claims a {lab} at {o}"),
    # L: ported=cal_prose_negated_ok
    FR("cal_prose_negated_ok", "{o} is not a {lab}, having a plain saying"),
    # L: ported=cal_prose_non_dateline_ok
    FR("cal_prose_non_double_amen_ok", "the non-ho-echon-ota saying at {od}"),
    # L: ported=cal_prose_real_dateline_ok
    FR("cal_prose_real_double_amen_ok", "the {lab} at {i2} closes the parable"),
    # L: ported=cal_prose_other_clause_ok
    FR("cal_prose_other_clause_ok", "unlike the {lab} at {i}, the saying at {o} carries no formula"),
    # L: ported=cal_prose_unnumbered_ok
    FR("cal_prose_unnumbered_ok", "the saying fails the book's structural ho-echon-ota test"),
    # L: ported=cal_ref_bare_claim_bad
    FREF("cal_ref_bare_claim_bad", "rp:Matt.{od}-Matt.{od} ({lab}; single-witness)", "claims a {lab} at {o}"),
    # L: ported=cal_ref_numbered_claim_bad
    FREF("cal_ref_numbered_claim_bad", "web:Matt.{od}-Matt.{id} ({lab} at {o})", "claims a {lab} at {o}"),
    # L: ported=cal_ref_denial_ok
    FREF("cal_ref_denial_ok", "rp:Matt.{od}-Matt.{od} (disclosure: not a {lab} (a plain saying), single-witness)"),
    # L: ported=cal_ref_real_dateline_ok
    FREF("cal_ref_real_double_amen_ok", "sbl:Matt.{i2d}-Matt.{i2d} ({lab}; single-witness)"),
    # L: ported=cal_dan_ref_covers_dateline_and_date_ok
    FREF("cal_ref_covers_member_and_other_ok", "web:Matt.{od}-Matt.{id} ({lab}; single-witness)"),
    # L: ported=cal_dan_ref_web_face_bad
    FREF("cal_ref_web_face_bad", "web:Matt.{od}-Matt.{od} ({lab}; single-witness)", "claims a {lab} at {o}"),
    # L: ported=the predecessor's created Greek-formula vectors | the formula sliced from RP (first member) and from
    #    SBLGNT (second member), inside and outside EARS_PAIRS; the transliteration with long-vowel marks
    ("cal_greek_formula_inside_ok", {"boundary_rationale": F("“%s” (rp:Matt.{id}) is the {lab} at {i}") % AMEN_GK}, None),
    ("cal_greek_formula_outside_bad", {"boundary_rationale": F("the formula “%s” (rp:Matt.{id}) is a {lab} at {o}") % AMEN_GK},
     F("claims a {lab} at {o}")),
    ("cal_sbl_formula_inside_ok", {"boundary_rationale": F("“%s” (sbl:Matt.{i2d}) closes the parable at {i2}") % AMEN_GK2}, None),
    FR("cal_amen_amen_inside_ok", "hō echōn ōta at {i2} closes the parable"),
    FR("cal_amen_amen_outside_bad", "hō echōn ōta at {o2} closes the parable", "claims a {lab} at {o2}"),
    # L: ported=the predecessor's created topic-marker vectors | the removed topic-marker arm: a 'peri de' or
    #    topic-marker claim meets no arm (16:11)
    ("dev_peri_de_prose_ok", {"boundary_rationale": "peri de at 16:11 is a topic marker opening the unit"}, None),
    ("dev_peri_de_ref_ok", {"boundary_evidence_refs": ["rp:Matt.16.11-Matt.16.11 (topic marker: peri de)"]}, None),
    # L: ported=dev_peri_de_greek_ok | re-enabled: peri de stands in Matthew (section 7 measures where); sliced from RP
    #    at its first verse, with its rp: ref, it binds at byte and meets no arm
    ("dev_peri_de_greek_ok", {"boundary_rationale": "“%s” (rp:Matt.%d.%d) opens the clause" % ((PD_GK,) + _PD_RP[0])}, None),
    # L: ported=the predecessor's created double-amen vectors | the removed double-amen arm (0 / 0 in Matthew): an
    #    English double-amen claim meets no arm, at an EARS member and outside it
    ("dev_double_amen_prose_ok", {"boundary_rationale": F("the double amen at {o} opens the unit")}, None),
    ("dev_double_amen_ref_ok", {"boundary_evidence_refs": [F("rp:Matt.{id}-Matt.{id} (double amen; single-witness)")]}, None),
    # L: created | a predecessor's device claim is no Matthew device claim: a me genoito claim meets no arm
    FR("dev_me_genoito_prose_ok", "the me genoito at {o} opens the unit"),
    # L: created | 23:14, where in_sbl_absent_hits and WOE_PAIRS meet: WOE carries no arm, so a woe claim there meets
    #    none on the WEB and RP faces; on the SBLGNT face the ref is RED as a ref first
    ("dev_woe_23_14_prose_ok", {"boundary_rationale": "the woe at 23:14 (rp:Matt.23.14) opens the unit"}, None),
    ("dev_woe_23_14_rp_ok", {"boundary_evidence_refs": ["rp:Matt.23.14-Matt.23.14 (woe; single-witness)"]}, None),
    ("dev_woe_23_14_sbl_red", {"boundary_evidence_refs": ["sbl:Matt.23.14-Matt.23.14 (woe; single-witness)"]},
     "SBLGNT prints no 23:14"),
    ("dev_woe_23_14_greek_rp_ok", {"boundary_rationale": "“%s” (rp:Matt.23.14) is the woe" % RPZ[(23, 14)]}, None),
]
# 8. CAL-1 (the apposition and parenthesis readings)
CAL1_ROWS = [
    # L: ported=cal1_apposition_bad
    FR("cal1_apposition_bad", "the onset stands at {o}, a ho-echon-ota onset", "claims a {lab} at {o}"),
    # L: ported=cal1_parenthesis_bad
    FR("cal1_parenthesis_bad", "the {lab} ({o}) opens the unit", "claims a {lab} at {o}"),
    # L: ported=cal1_apposition_negated_ok
    FR("cal1_apposition_negated_ok", "the onset stands at {o}, not a {lab}"),
    # L: ported=cal1_own_clause_number_ok
    FR("cal1_own_clause_number_ok", "the unit opens at {o}, the {lab} at {i} is close behind"),
    # L: ported=cal1_other_clause_kept_ok
    FR("cal1_other_clause_kept_ok", "unlike the {lab} at {i}, the saying at {o} carries no formula"),
]
# 9. T4 (the closed-set denials)
T4_CAL_ROWS = [
    # L: ported=cal_t4_03_apposition_denial_ok
    FR("cal_t4_03_apposition_denial_ok", "the unit opens at {o}, where a {lab} would be expected but none stands"),
    # L: ported=cal_t4_03_parenthesis_denial_ok
    FR("cal_t4_03_parenthesis_denial_ok", "the {lab} ({o}) would be expected but none stands"),
    # L: ported=cal_t4_03_absent_at_clause_end_ok
    FR("cal_t4_03_absent_at_clause_end_ok", "a {lab} at {o} is absent"),
    # L: ported=cal_t4_03_bare_later_no_stays_red
    FR("cal_t4_03_bare_later_no_stays_red", "the {lab} at {o} opens no new saying", "claims a {lab} at {o}"),
    # L: ported=cal_t4_03_none_of_stays_red
    FR("cal_t4_03_none_of_stays_red", "the {lab} at {o} but none of the other sayings", "claims a {lab} at {o}"),
    # L: ported=cal_t4_03_missing_not_final_stays_red
    FR("cal_t4_03_missing_not_final_stays_red", "the {lab} at {o} is missing its second word",
       "claims a {lab} at {o}"),
    # L: ported=cal_t4_03_denial_behind_comma_residual_red
    FR("cal_t4_03_denial_behind_comma_residual_red", "a {lab} at {o} would be expected, though none stands",
       "claims a {lab} at {o}"),
]
# 9b. E4
E4_CAL = [
    # L: ported=cal_e4_a2_positive_then_denial_red
    FR("cal_e4_a2_positive_then_denial_red", "a {lab} stands at {o} but none stands at {o3}", "claims a {lab} at {o}"),
    # L: ported=cal_e4_a2_true_then_denial_ok
    FR("cal_e4_a2_true_then_denial_ok", "the {lab} at {i} opens the unit but none stands at {o}"),
]
DEV_ROWS = CAL_ROWS + CAL1_ROWS + T4_CAL_ROWS + E4_CAL
# L: created | the onset arm never fires: one row opening at every verse of the book
ONSETS = [("dev_onset_%d_%d" % (c, v), {"span": "Matt.%d.%d-Matt.%d.%d" % (c, v, c, v)}, None)
          for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1)]
rep = sweep([dict({"decision_id": d}, **f) for d, f, _ in DEV_ROWS + ONSETS], "devices")
for SECTION, _vs in (("7", CAL_ROWS), ("8 (src 743)", CAL1_ROWS), ("9 (src 756)", T4_CAL_ROWS), ("9b (src 775)", E4_CAL)):
    expect_rows(rep, _vs)
SECTION = "7"
check("device onset arm silent at all %d onsets" % len(ONSETS), len(ONSETS) == sum(LAST_VERSE.values()) == 1071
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
                     "“%s” is the formula at %d:%d (rp:Matt.%d.%d)" % ((gk,) + pin + pin), None))
    ARM_ROWS.append(("arm_%s_outside_bad" % fam.lower(),
                     "the unit opens with “%s” at %d:%d (rp:Matt.%d.%d)" % ((gk,) + pout + pin),
                     "claims a %s at %d:%d" % ((label_,) + pout)))
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in ARM_ROWS], "device_arms")
expect_rows(rep, ARM_ROWS)
check("every armed family has its member and outside vectors (%d rows)" % len(ARM_ROWS),
      len(ARM_ROWS) == 2 * len(cs.DEVICE_CLAIM_FAMILIES) > 0)

SECTION = "10b"
# 10b. TOOLFIX (ref-entry binding, word bounds, register, WEB quotes)
RP_Q24 = RP19
S10B_CS_REFS = [
    # L: ported=cs_tf2b_s1_06_accent_stripped_qere_in_ref | an accent-stripped quote in a ref entry is RED
    ("cs_tf2b_s1_06_accent_stripped_in_ref", ["rp:Matt.2.8-Matt.2.8 %s" % ACC_Q], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_raw_qere_in_ref_ok | a byte quote in its own ref entry
    ("cs_tf2b_s1_06_byte_quote_in_ref_ok", ["rp:Matt.2.8-Matt.2.8 %s" % RP_Q], None),
    # L: ported=cs_tf2b_s1_06_undisclosed_qere_in_ref | a sign-free SBLGNT quote in its sbl: entry passes and is listed
    ("cs_tf2b_s1_06_sign_free_in_ref", ["sbl:Matt.2.8-Matt.2.8 %s" % NOSIG_Q], None),
    # L: ported=cs_tf2b_s1_06_own_verse_words_ok | words of a verse inside the entry's range
    ("cs_tf2b_s1_06_own_verse_words_ok", ["rp:Matt.2.7-Matt.2.9 %s" % RP_Q24], None),
    # L: ported=cs_tf2b_s1_06_other_verse_words
    ("cs_tf2b_s1_06_other_verse_words", ["rp:Matt.2.8-Matt.2.8 %s" % RP_Q24], "does not collate against its own ref"),
    # L: ported=cs_tf2b_s1_06_named_other_ref_does_not_rebind
    ("cs_tf2b_s1_06_named_other_ref_does_not_rebind", ["rp:Matt.2.8-Matt.2.8 (cf. rp:Matt.2.9) %s" % RP_Q24],
     "does not collate against its own ref"),
    # L: created | Greek in a web: entry never binds
    ("cs_greek_in_web_entry_red", ["web:Matt.2.8-Matt.2.8 %s" % RP_Q], "a web: ref never binds"),
]
S10B_CS_PROSE = [
    # L: ported=cs_tf2b_s1_07_cut_at_word_end
    ("cs_tf2b_s1_07_cut_at_word_end", "the turn “%s” (rp:Matt.2.8)" % CUT_END, "does not collate"),
    # L: ported=cs_tf2b_s1_07_cut_at_word_start
    ("cs_tf2b_s1_07_cut_at_word_start", "the turn “%s” (rp:Matt.2.8)" % CUT_START, "does not collate"),
    # L: ported=cs_tf2b_s1_07_root_inside_word
    ("cs_tf2b_s1_07_root_inside_word", "the turn “%s” (rp:Matt.2.8)" % ROOT_IN, "does not collate"),
    # L: ported=cs_tf2b_s1_07_whole_word_ok
    ("cs_tf2b_s1_07_whole_word_ok", "the turn “%s” (rp:Matt.2.8)" % RP_Q, None),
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
SECTION = "10c (src 864)"
# 10c. TOOLFIX (register, second wave)
S10C_REG = [
    # L: ported=reg_e5_prior_range_reading | 9:24-26 exists in Matthew (chapter 9 has 38 verses)
    ("reg_e5_prior_range_reading", {"device_notes": "keeping the prior 9:24-26 reading"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_hyphenated_span
    ("reg_e5_former_hyphenated_span", {"device_notes": "its former nineteen-verse span"}, "author_wave_register_s1_05"),
    # L: ported=reg_e5_former_two_words_span | re-pointed: the predecessor's range end, 34, lies past Matthew 11 (30
    #    verses), so the range ends at 11.30; the register words are unchanged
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
#    against a Hebrew text; Matthew has no Hebrew text, and the word-bound Greek vectors of 10b cover the same seam
p = Path(TD.name) / "reg.jsonl"
p.write_text("\n".join(json.dumps(dict({"decision_id": d}, **f), ensure_ascii=False) for d, f, _ in S10B_REG + S10C_REG),
             encoding="utf-8")
rep = run("check_register.py", p)
for d, _, cls in S10B_REG + S10C_REG:
    mine = [fl for fl in rep["flags"] if fl.get("decision_id") == d]
    check("check_register %s: %s" % (d, cls or "no flag of any class"),
          (not mine) if cls is None else any(fl.get("class") == cls for fl in mine), mine)


SECTION = "10c (src 864; check_web_quotes)"
# L: ported=same | WEB slices for the check_web_quotes vectors, cut from Matt_web_clean.txt at run time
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
    {"decision_id": "wq_tf2b_s1_10_unequal", "boundary_rationale": "“%s (web:Matt.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_balanced_ok", "boundary_rationale": "“%s” (web:Matt.%d.%d)." % ((WQ_PLAIN,) + PLAIN_P)},
    {"decision_id": "wq_tf2b_s1_10_apostrophes_ok", "boundary_rationale": "%s (web:Matt.%d.%d)." % ((WQ_APOS,) + APOS_P)})),
    encoding="utf-8")
rep = run("check_web_quotes.py", p)
for d, fires in (("wq_tf2b_s1_10_unequal", True), ("wq_tf2b_s1_10_balanced_ok", False), ("wq_tf2b_s1_10_apostrophes_ok", False)):
    mine = [fl for fl in rep["flags"] if "e15d" in str(fl.get("issue")) and fl.get("decision_id") == d]
    check("check_web_quotes %s: e15d %s" % (d, "fires" if fires else "silent"), bool(mine) == fires, rep["flags"])

SECTION = "10c (src 864; WEB footnote warn)"
# L: created | the WEB footnote quote WARN (the predecessor's note-layer WEB-quote warn, re-pointed)
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in load_pmarks()["web_footnote_verses"])
FN_P = next(p for p in FN if WEB.get(p, "").find("[fn]") > 40)   # every Matthew footnote key is a WEB verse
NOFN_P = PLAIN_P
fn_q = web_words(FN_P, 5)
FNROWS = [("fn_quote_undisclosed_warn", "“%s” (web:Matt.%d.%d)" % ((fn_q,) + FN_P), True),
          ("fn_quote_disclosed_ok", "“%s” (web:Matt.%d.%d; the WEB footnote is noted)" % ((fn_q,) + FN_P), False),
          ("fn_quote_plain_verse_ok", "“%s” (web:Matt.%d.%d)" % ((WQ_PLAIN,) + NOFN_P), False)]
rep = sweep([{"decision_id": d, "boundary_rationale": t} for d, t, _ in FNROWS], "fn_quotes")
for d, _, fires in FNROWS:
    mine = [w for w in rep["web_footnote_quote_warns"] if w.startswith(d + ":")]
    check("web footnote warn %s: %s" % (d, "fires" if fires else "silent"), bool(mine) == fires and not
          [x for x in rep["problems"] if x.startswith(d + ":")], [mine, rep["problems"]])
check("web footnote fixture: %d:%d is a footnote verse and %d:%d is not" % (FN_P + NOFN_P), FN_P in FN and NOFN_P not in FN)

TD.cleanup()
failed = [r for r in results if not r["ok"]]
_per = {}
for r in results:
    _per.setdefault(r["section"], [0, 0, 0])
    _per[r["section"]][0] += 1
    _per[r["section"]][1 if r["ok"] else 2] += 1
print(json.dumps({"checks": len(results), "failed": len(failed), "failures": failed[:40],
                  "per_section": {s: {"checks": v[0], "ok": v[1], "failed": v[2]} for s, v in _per.items()},
                  "deferred_to_marks_lane": DEFERRED_TO_MARKS_LANE}, ensure_ascii=False, indent=1))
sys.exit(1 if failed else 0)
