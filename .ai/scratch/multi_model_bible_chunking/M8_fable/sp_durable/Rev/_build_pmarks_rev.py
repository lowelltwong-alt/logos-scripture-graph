#!/usr/bin/env python3
"""REVELATION mark inventory (pmarks_Rev.json) and offset map (web_greek_offset_map.json), read from the files
_stage_phase0_rev.py staged and pinned in rev_stage_report.json. Every ref is WEB numbering. The staging measured
WEB and RP equal in every verse (404). SBLGNT prints one verse more (405): its 12:18 ("and he stood on the sand of
the sea") is a clause that WEB and RP print at the head of 13:1, in the first person ("I stood"; WEB's footnote at
13:1 says NU reads "he stood"). SBLGNT's 13:1 therefore lacks the clause that opens WEB's and RP's 13:1. Both are
admitted here as an exact, MEASURED exception set; any other divergence fails closed.

Ported 2026-12-09 from Rom/_build_pmarks_rom.py (8e754738fbf0) by hand, because the change is semantic. Changed: the
book constants and names; the exception sets (an SBL-only verse and its split remainder in place of Romans'
SBL-absent doxology and WEB empty marker); the RP mid-verse layer, which in Revelation holds 15 pilcrows in 11 verses
(the seven letters' "Tade legei" turns and the tribe list in 7:5-8, two per verse), so a verse can carry a start
pilcrow AND mid-verse pilcrows; the disclosure layers and the offset map zones. The John/Romans amendments (csv sha
gate, mid-verse pilcrows listed apart) are kept.

RP PILCROW MODEL (changed at this port, MEASURED on REV.csv). A verse whose RP body begins with a pilcrow BEGINS a
paragraph and is listed in rp_paragraph_starts, whether or not it also carries mid-verse pilcrows. Every pilcrow after
the first character is mid-verse: rp_paragraph_midverse keeps Romans' shape {ref: first mid offset} so a consumer
written for Romans reads it unchanged, and rp_paragraph_midverse_offsets lists every mid offset per verse. Romans'
model (starts = pilcrow verses minus mid-verse verses) would have dropped the 9 verses that carry both, so it is not
reused. Asserted: total pilcrows = starts + every mid offset.

Adapted in purpose, not code, from Dan/_build_pmarks_dan.py: an NT book has no OSHB segs, so the evidence layers are
  1. rp_paragraph_starts   the Byzantine RP edition's verse-initial pilcrows (each marks a verse that BEGINS a
                           paragraph in that edition); mid-verse pilcrows are listed apart (see above).
  2. web_paragraph_starts  WEB \\p markers. Tier-4 translation formatting, carried VISIBLE so it can be excluded
                           knowingly; it never drives a boundary (E-23). A \\p that falls after text inside a verse is
                           recorded as mid-verse.
  3. sbl_variant_sites     SBLGNT's inline critical signs (U+2E00 block), per verse. A verse carrying one is a
                           TEXTUAL-VARIANT site in SBLGNT's own apparatus; a row spanning one discloses it.
  4. rp_sbl_differences    verses whose RP and SBL wording differ at the skeleton tier (greek_lib.skeleton: accents,
                           case, punctuation and sigla removed). MEASURED variant evidence between the two witnesses.
  5. web_footnote_verses   verses whose WEB text carries a footnote.

WHAT A MARK IS AND IS NOT. A paragraph mark is EVIDENCE of how one edition read the text: it informs a boundary and
never decides one alone. A variant site is a disclosure duty, not a boundary argument.
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

SP = Path(__file__).resolve().parent
M8 = SP.parent.parent
BOOK = "Rev"
# MEASURED 2026-12-09 by _stage_phase0_rev.py (rev_stage_report.json): the only verse not printed by all three
# witnesses; there are no crosswalk flags. A change to any set fails this script closed.
SBL_ONLY = {"Rev.12.18"}
SBL_SPLIT_REMAINDER = {"Rev.13.1"}
# MEASURED 2026-12-09 from REV.csv: the verses carrying a pilcrow after their first character, and the verses
# among them that carry two.
RP_MIDVERSE = {"Rev.2.1", "Rev.2.8", "Rev.2.12", "Rev.2.18", "Rev.3.1", "Rev.3.7", "Rev.3.14",
               "Rev.7.5", "Rev.7.6", "Rev.7.7", "Rev.7.8"}
RP_MIDVERSE_TWO = {"Rev.7.5", "Rev.7.6", "Rev.7.7", "Rev.7.8"}
# MEASURED skeleton prefixes of the split (greek_lib.skeleton, which folds final sigma to σ; the first draft
# typed ς from recall and the builder refused it).
SPLIT_RP_13_1_HEAD = "και εσταθην επι την αμμον τησ θαλασσησ και ειδον εκ τησ θαλασσησ"
SPLIT_SBL_12_18 = "και εσταθη επι την αμμον τησ θαλασσησ"
SPLIT_SBL_13_1_HEAD = "και ειδον εκ τησ θαλασσησ"
sys.path.insert(0, str(M8 / "greek_substrate" / "tools"))
import greek_lib  # noqa: E402

SIGLA = {"\u2e00": "single_word_variant", "\u2e01": "single_word_omission_or_addition", "\u2e02": "span_open",
         "\u2e03": "span_close", "\u2e04": "span2_open", "\u2e05": "span2_close"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read_tsv(name):
    out = {}
    for line in (SP / name).read_text(encoding="utf-8").splitlines():
        ref, txt = line.split("\t", 1)
        out[ref] = txt
    return out


def web_paragraphs(usfm):
    """A paragraph marker followed directly by \\v N starts verse N. A marker followed by text (on its own line or the
    next non-verse line) breaks the CURRENT verse mid-way, and is recorded as mid-verse."""
    starts, mid, ch, cur, pending = [], [], None, None, False
    for line in usfm.splitlines():
        m = re.match(r"\\c\s+(\d+)", line)
        if m:
            ch, cur = int(m.group(1)), None
            continue
        if ch is None or not line.strip():
            continue
        mv = re.match(r"\\v\s+(\d+)", line)
        if mv:
            cur = "%s.%d.%s" % (BOOK, ch, mv.group(1))
            if pending:
                starts.append(cur)
                pending = False
            continue
        mp = re.match(r"\\(?:p|m|nb|pi\d?)(?:\s+(.*))?$", line)
        if mp:
            if (mp.group(1) or "").strip() and cur is not None:
                mid.append(cur)
            else:
                pending = True
            continue
        if pending and cur is not None and not line.startswith("\\"):
            mid.append(cur)
            pending = False
    return starts, mid


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rep = json.loads((SP / "rev_stage_report.json").read_text(encoding="utf-8"))
    for n, d in rep["outputs"].items():
        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from rev_stage_report.json" % n
    check = json.loads((SP / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    absent = {e["ref"] for e in check["verses_not_in_all_three"]}
    assert absent == SBL_ONLY, "verses not in all three changed: %s" % sorted(absent)
    assert all(e["sbl"] and not e["web"] and not e["rp"] for e in check["verses_not_in_all_three"]), \
        "the 12:18 divergence is not SBL-only"
    assert check["divergent_chapters"] == [12], "divergent chapters changed: %s" % check["divergent_chapters"]
    assert check["crosswalk_flags"] == [], "crosswalk flags appeared: %s" % check["crosswalk_flags"]
    assert rep["web"]["empty_verse_markers"] == [], "stage report empty markers changed"

    greek_lib.load_rp()
    rp_marked = ["%s.%d.%d" % (BOOK, c, v) for b, c, v in sorted(greek_lib.RP_PARAGRAPH) if b == BOOK]
    rp_bytes = (M8 / rep["sources"]["rp_csv"]["path"]).read_bytes()
    assert sha(rp_bytes) == rep["sources"]["rp_csv"]["sha256"], "RP csv drifted from rev_stage_report.json"
    raw_rp = rp_bytes.decode("utf-8-sig")
    rp_starts, rp_mid_all = [], {}
    for line in raw_rp.splitlines()[1:]:
        if "\u00b6" not in line:
            continue
        c, v, body = line.split(",", 2)
        body = body.strip('"')
        ref = "%s.%s.%s" % (BOOK, c, v)
        if body.startswith("\u00b6"):
            rp_starts.append(ref)
        offs = [i for i, ch in enumerate(body) if ch == "\u00b6" and i > 0]
        if offs:
            rp_mid_all[ref] = offs
    assert set(rp_starts) | set(rp_mid_all) == set(rp_marked), "greek_lib's pilcrow verses differ from the csv's"
    assert raw_rp.count("\u00b6") == len(rp_starts) + sum(len(o) for o in rp_mid_all.values()), \
        "pilcrow total != starts + mid-verse offsets"
    assert set(rp_mid_all) == RP_MIDVERSE, "RP mid-verse pilcrows changed: %s" % sorted(rp_mid_all)
    assert {r for r, o in rp_mid_all.items() if len(o) == 2} == RP_MIDVERSE_TWO and \
        all(len(o) in (1, 2) for o in rp_mid_all.values()), "RP mid-verse multiplicity changed"
    rp_mid = {r: o[0] for r, o in rp_mid_all.items()}
    rp_mid_no_start = sorted(set(rp_mid_all) - set(rp_starts),
                             key=lambda r: tuple(int(x) for x in r.split(".")[1:]))

    usfm = (SP / f"{BOOK}_web.usfm").read_text(encoding="utf-8")
    web_starts, web_mid = web_paragraphs(usfm)

    rp, sbl = read_tsv(f"{BOOK}_rp.txt"), read_tsv(f"{BOOK}_sbl.txt")
    sites = {}
    for ref, t in sbl.items():
        c = collections.Counter(SIGLA.get(ch, "U+%04X" % ord(ch)) for ch in t if 0x2E00 <= ord(ch) <= 0x2E7F)
        if c:
            sites[ref] = dict(sorted(c.items()))
    assert set(sbl) - set(rp) == SBL_ONLY and not set(rp) - set(sbl), "RP/SBL ref sets differ beyond SBL_ONLY"
    sk = greek_lib.skeleton
    assert sk(rp["Rev.13.1"]).startswith(SPLIT_RP_13_1_HEAD), "RP 13:1 no longer opens with the standing clause"
    assert sk(sbl["Rev.12.18"]) == SPLIT_SBL_12_18, "SBLGNT 12:18 changed: %r" % sk(sbl["Rev.12.18"])
    assert sk(sbl["Rev.13.1"]).startswith(SPLIT_SBL_13_1_HEAD), "SBLGNT 13:1 no longer opens after the clause"
    diffs = [ref for ref in rp if ref in sbl and sk(rp[ref]) != sk(sbl[ref])]
    assert "Rev.13.1" in diffs, "the split remainder must register as an RP/SBL difference"
    cur = None
    fn_verses = collections.Counter()
    for line in (SP / f"{BOOK}_web_clean.txt").read_text(encoding="utf-8").splitlines():
        mc = re.match(r"===== REVELATION (\d+) =====", line)
        if mc:
            ch = int(mc.group(1))
            continue
        mv = re.match(r"\[v\] (\d+)", line)
        if mv:
            cur = "%s.%d.%s" % (BOOK, ch, mv.group(1))
        if cur and "[fn]" in line:
            fn_verses[cur] += line.count("[fn]")
    assert "Rev.13.1" in fn_verses, "WEB's 13:1 footnote (NU reads 'he stood') is missing"

    out = {
        "book": BOOK,
        "sources": {"stage_report": {"path": "Rev/rev_stage_report.json",
                                     "sha256": sha((SP / "rev_stage_report.json").read_bytes())},
                    "rp_csv": rep["sources"]["rp_csv"], "sbl_txt": rep["sources"]["sbl_txt"],
                    "web_member": {k: rep["sources"]["web_usfm"][k] for k in ("member", "sha256")}},
        "numbering": ("WEB = RP in every verse (404) and SBLGNT at offset zero in every WEB verse (404); SBLGNT also "
                      "prints 12:18, a clause WEB and RP print at the head of 13:1. MEASURED in "
                      "web_greek_verse_check.json. Every ref is WEB."),
        "sbl_only_verses": sorted(SBL_ONLY),
        "sbl_only_note": ("a verse SBLGNT prints and WEB and RP do not number. Rev 12:18 (SBLGNT: kai estathe, 'and he "
                          "stood on the sand of the sea') carries the clause that WEB and RP print at the head of 13:1 "
                          "in the first person (RP estathen, WEB 'Then I stood'; WEB's 13:1 footnote: 'NU reads he "
                          "stood'). No WEB or RP row can cite 12:18; an sbl: citation of 12:18 is real. Its wording "
                          "differs from RP's by person, so it is never collated as RP's 13:1 head."),
        "sbl_split_remainder": sorted(SBL_SPLIT_REMAINDER),
        "sbl_split_note": ("SBLGNT's 13:1 lacks the standing clause that opens WEB's and RP's 13:1. A row that cites "
                           "sbl:Rev.13.1 for the clause cites the wrong verse. Whether the clause closes the dragon "
                           "narrative of chapter 12 (SBLGNT's numbering, third person) or opens the beast vision of "
                           "chapter 13 (WEB and RP, first person) is a Phase 0 strategy decision, not settled here."),
        "rp_paragraph_starts": rp_starts,
        "rp_paragraph_midverse": rp_mid,
        "rp_paragraph_midverse_offsets": rp_mid_all,
        "rp_paragraph_midverse_without_start": rp_mid_no_start,
        "rp_paragraph_midverse_note": ("RP pilcrows after a verse's first character. rp_paragraph_midverse is "
                                       "{ref: first mid offset} (Romans' shape); rp_paragraph_midverse_offsets lists "
                                       "every mid offset, as character offsets in the RP body before pilcrow removal. "
                                       "Seven sit before 'Tade legei' in the letters' openings; eight split the tribe "
                                       "list in 7:5-8 (two per verse). A boundary there cuts a verse, and the row "
                                       "grammar decides whether that is allowed."),
        "rp_paragraph_note": ("Byzantine RP pilcrows at verse start, each marking a verse that begins a paragraph in "
                              "that edition (a verse may also carry mid-verse pilcrows). Edition paragraphing is "
                              "evidence: it informs a boundary and never decides one alone (E-23)."),
        "web_paragraph_starts": web_starts,
        "web_paragraph_midverse": web_mid,
        "web_paragraph_note": ("WEB \\p/\\m/\\nb/\\pi markers: tier-4 translation formatting, VISIBLE so it can be "
                               "excluded knowingly. It never drives a boundary (E-23)."),
        "sbl_variant_sites": sites,
        "sbl_variant_note": ("SBLGNT inline critical signs per verse. Each marks a textual-variant site in SBLGNT's own "
                             "apparatus (the apparatus itself, set B2, stays local and is not read here). A row "
                             "spanning one discloses it; a boundary is never argued from a variant alone."),
        "rp_sbl_differences": diffs,
        "rp_sbl_note": ("verses whose RP and SBLGNT wording differ after greek_lib.skeleton (accents, case, "
                        "punctuation and sigla removed). MEASURED; quote the RP primary and disclose the SBL reading "
                        "where a row's argument rests on the wording."),
        "web_footnote_verses": dict(fn_verses),
        "tally": {"rp_paragraph_starts": len(rp_starts), "rp_paragraph_midverse": len(rp_mid),
                  "rp_paragraph_midverse_sites": sum(len(o) for o in rp_mid_all.values()),
                  "rp_paragraph_midverse_without_start": len(rp_mid_no_start),
                  "web_paragraph_starts": len(web_starts),
                  "web_paragraph_midverse": len(web_mid), "sbl_variant_site_verses": len(sites),
                  "rp_sbl_difference_verses": len(diffs), "web_footnote_verses": len(fn_verses),
                  "sbl_only_verses": len(SBL_ONLY), "sbl_split_remainder_verses": len(SBL_SPLIT_REMAINDER),
                  "rp_and_web_agree_on_start": len(set(rp_starts) & set(web_starts))},
    }
    (SP / f"pmarks_{BOOK}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                                            encoding="utf-8", newline="\n")
    zones = [{"ref": r, "kind": "sbl_only_verse", "offset": 0, "web_rp_home": "Rev.13.1"} for r in sorted(SBL_ONLY)]
    zones += [{"ref": r, "kind": "sbl_split_remainder", "offset": 0, "sbl_only_partner": "Rev.12.18"}
              for r in sorted(SBL_SPLIT_REMAINDER)]
    om = {"schema": "m8_web_greek_offset_map.v1", "book": BOOK, "identity_throughout": False,
          "ref_offset_zero_throughout": True, "zones": zones,
          "per_chapter": check["per_chapter"],
          "basis": ("MEASURED: web_greek_verse_check.json sha256 %s shows WEB and RP print every verse and SBLGNT "
                    "every WEB verse plus 12:18, with no renumbering of any WEB verse; greek_lib.crosswalk('Rev') "
                    "flags nothing. A WEB ref is the Greek ref, but a zone verse needs its zone handled: SBLGNT's "
                    "12:18 has no WEB or RP number, and SBLGNT's 13:1 lacks the clause that opens WEB's and RP's."
                    % sha((SP / "web_greek_verse_check.json").read_bytes())),
          "obligation_on_consumers": ("a consumer that maps WEB to Greek refs must assert identity_throughout is true "
                                      "and fail closed otherwise, or handle every zone here explicitly; never assume "
                                      "identity for another book.")}
    (SP / "web_greek_offset_map.json").write_text(json.dumps(om, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8", newline="\n")
    print(json.dumps(out["tally"], indent=1))
    print("rp_mid_no_start:", rp_mid_no_start, "web_mid:", web_mid[:20])
    return 0


if __name__ == "__main__":
    sys.exit(main())
