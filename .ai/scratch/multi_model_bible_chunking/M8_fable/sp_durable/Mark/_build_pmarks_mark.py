#!/usr/bin/env python3
"""MARK mark inventory (pmarks_Mark.json) and offset map (web_greek_offset_map.json), read from the files
_stage_phase0_mark.py staged and pinned in mark_stage_report.json. Every ref is WEB numbering. The staging measured
WEB and RP equal in every verse (678). SBLGNT is equal at offset zero except that it prints no 7:16, 9:44, 9:46,
11:26 or 15:28 (WEB and RP print each). SBLGNT also encloses the shorter ending (appended to 16:8's text) and 16:9-20
in double brackets; RP prints 16:9-20 in running text and no shorter ending. The absences are admitted here as an
exact, MEASURED exception set and the brackets as an exact, MEASURED disclosure layer; any other divergence fails
closed.

Ported 2026-12-09 from Rom/_build_pmarks_rom.py (8e754738fbf0), itself ported from John/_build_pmarks_john.py.
Changed: the book constants and names, the exact exception sets (five SBL-absent verses, no WEB empty marker, no RP
separate-file verses, two RP mid-verse pilcrows), the disclosure layers (the doxology note is replaced by the ending
note and the measured sbl_double_brackets layer) and the offset map zones. The John amendments (csv sha gate,
mid-verse pilcrows) are kept.

Adapted in purpose, not code, from Dan/_build_pmarks_dan.py: an NT book has no OSHB segs, so the evidence layers are
  1. rp_paragraph_starts   the Byzantine RP edition's pilcrows. All sit at verse start (asserted), so each marks the
                           verse that BEGINS a paragraph in that edition.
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
BOOK = "Mark"
# MEASURED 2026-12-09 by _stage_phase0_mark.py (mark_stage_report.json): the verses not printed by all three
# witnesses, and the only crosswalk flag. A change to any set fails this script closed.
SBL_ABSENT = {"Mark.7.16", "Mark.9.44", "Mark.9.46", "Mark.11.26", "Mark.15.28"}
WEB_EMPTY = set()
# MEASURED 2026-12-09 from MAR.csv: the only RP pilcrows not at verse start (3:19 offset 47, 6:6 offset 38).
RP_MIDVERSE = {"Mark.3.19", "Mark.6.6"}
# MEASURED 2026-12-09 from Mark.txt (mark_stage_report.json double_brackets_MEASURED): {ref: (U+27E6 count, U+27E7
# count)}. 16:8 carries the shorter ending inside one bracket pair; 16:9 opens and 16:20 closes the longer ending.
SBL_BRACKETS = {"Mark.16.8": (1, 1), "Mark.16.9": (1, 0), "Mark.16.20": (0, 1)}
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
    rep = json.loads((SP / "mark_stage_report.json").read_text(encoding="utf-8"))
    for n, d in rep["outputs"].items():
        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from mark_stage_report.json" % n
    check = json.loads((SP / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    absent = {e["ref"] for e in check["verses_not_in_all_three"]}
    assert absent == SBL_ABSENT | WEB_EMPTY, "verses not in all three changed: %s" % sorted(absent)
    assert all(e["web"] and e["rp"] and not e["sbl"] for e in check["verses_not_in_all_three"]
               if e["ref"] in SBL_ABSENT), "an SBL-absent verse is not SBL-only"
    assert all(not (e["web"] or e["rp"] or e["sbl"]) for e in check["verses_not_in_all_three"]
               if e["ref"] in WEB_EMPTY), "the empty marker verse is printed by a witness"
    assert check["divergent_chapters"] == [7, 9, 11, 15], "divergent chapters changed: %s" % check["divergent_chapters"]
    flags = {e["ref"] for e in check["crosswalk_flags"]}
    assert flags == WEB_EMPTY, "crosswalk flags changed: %s" % sorted(flags)
    assert all(set(e) == {"ref", "web", "rp", "sbl", "web_empty_marker"} and e["web_empty_marker"] is True
               for e in check["crosswalk_flags"]), "a flag is not the WEB empty marker"
    assert rep["web"]["empty_verse_markers"] == sorted(WEB_EMPTY), "stage report empty markers changed"

    greek_lib.load_rp()
    rp_marked = ["%s.%d.%d" % (BOOK, c, v) for b, c, v in sorted(greek_lib.RP_PARAGRAPH) if b == BOOK]
    # amended 2026-11-04 after the sandboxed selftest: JOH.csv text drift that moved no pilcrow passed silently
    # and shifted a mid-verse offset, so the csv is now held to the sha the stage report pinned (kept at the Rom port).
    rp_bytes = (M8 / rep["sources"]["rp_csv"]["path"]).read_bytes()
    assert sha(rp_bytes) == rep["sources"]["rp_csv"]["sha256"], "RP csv drifted from mark_stage_report.json"
    raw_rp = rp_bytes.decode("utf-8-sig")
    assert raw_rp.count("\u00b6") == len(rp_marked), "a verse carries more than one pilcrow"
    # amended 2026-11-04 at the John port, kept: a pilcrow inside a verse does not BEGIN a paragraph; it is listed
    # apart with the character offset in the RP body, exactly as WEB's mid-verse \p is. Mark has two such sites
    # (3:19 before the move into the house; 6:6 before the teaching tour). Any other mid-verse site fails closed.
    rp_mid = {}
    for line in raw_rp.splitlines()[1:]:
        if "\u00b6" in line:
            c, v, body = line.split(",", 2)
            body = body.strip('"')
            if not body.startswith("\u00b6"):
                rp_mid["%s.%s.%s" % (BOOK, c, v)] = body.index("\u00b6")
    assert set(rp_mid) == RP_MIDVERSE, "RP mid-verse pilcrows changed: %s" % sorted(rp_mid)
    rp_starts = [r for r in rp_marked if r not in rp_mid]

    usfm = (SP / f"{BOOK}_web.usfm").read_text(encoding="utf-8")
    web_starts, web_mid = web_paragraphs(usfm)

    rp, sbl, clean = read_tsv(f"{BOOK}_rp.txt"), read_tsv(f"{BOOK}_sbl.txt"), {}
    sites = {}
    for ref, t in sbl.items():
        c = collections.Counter(SIGLA.get(ch, "U+%04X" % ord(ch)) for ch in t if 0x2E00 <= ord(ch) <= 0x2E7F)
        if c:
            sites[ref] = dict(sorted(c.items()))
    assert set(rp) - set(sbl) == SBL_ABSENT and not set(sbl) - set(rp), "RP/SBL ref sets differ beyond SBL_ABSENT"
    # amended 2026-12-09 (Mark port): the double brackets, with each one's character offset in the SBL body.
    brackets = {ref: {"open": [i for i, ch in enumerate(t) if ch == "\u27e6"],
                      "close": [i for i, ch in enumerate(t) if ch == "\u27e7"]}
                for ref, t in sbl.items() if "\u27e6" in t or "\u27e7" in t}
    assert {r: (len(d["open"]), len(d["close"])) for r, d in brackets.items()} == SBL_BRACKETS, \
        "SBL double brackets changed: %s" % brackets
    assert brackets["Mark.16.9"]["open"] == [0] and brackets["Mark.16.20"]["close"] == [len(sbl["Mark.16.20"]) - 1], \
        "the longer ending's brackets are not at the head of 16:9 and the end of 16:20"
    assert brackets["Mark.16.8"]["close"] == [len(sbl["Mark.16.8"]) - 1], "16:8's bracket does not close its text"
    assert not any(ch in t for t in rp.values() for ch in "\u27e6\u27e7"), "RP carries a double bracket"
    diffs = [ref for ref in rp if ref in sbl and greek_lib.skeleton(rp[ref]) != greek_lib.skeleton(sbl[ref])]
    cur = None
    fn_verses = collections.Counter()
    for line in (SP / f"{BOOK}_web_clean.txt").read_text(encoding="utf-8").splitlines():
        mc = re.match(r"===== MARK (\d+) =====", line)
        if mc:
            ch = int(mc.group(1))
            continue
        mv = re.match(r"\[v\] (\d+)", line)
        if mv:
            cur = "%s.%d.%s" % (BOOK, ch, mv.group(1))
        if cur and "[fn]" in line:
            fn_verses[cur] += line.count("[fn]")

    out = {
        "book": BOOK,
        "sources": {"stage_report": {"path": "Mark/mark_stage_report.json",
                                     "sha256": sha((SP / "mark_stage_report.json").read_bytes())},
                    "rp_csv": rep["sources"]["rp_csv"], "sbl_txt": rep["sources"]["sbl_txt"],
                    "web_member": {k: rep["sources"]["web_usfm"][k] for k in ("member", "sha256")}},
        "numbering": ("WEB = RP in every verse (678) and SBLGNT at offset zero in every verse it prints (673); SBLGNT "
                      "prints no 7:16, 9:44, 9:46, 11:26 or 15:28. No WEB empty marker. MEASURED in "
                      "web_greek_verse_check.json. Every ref is WEB."),
        "sbl_absent_verses": sorted(SBL_ABSENT),
        "sbl_absent_note": ("verses WEB and RP print and SBLGNT does not. A row spanning one quotes the RP primary and "
                            "discloses the SBLGNT absence; it is never compared against an empty SBL reading."),
        "ending_note": ("RP prints 16:9-20 in its running text (16:20 ends with Amen) and no shorter ending. SBLGNT "
                        "prints the shorter ending inside a double bracket pair appended to 16:8's text, and 16:9-20 "
                        "inside a double bracket opening at the head of 16:9 and closing at the end of 16:20. WEB "
                        "prints 16:9-20 with a footnote at 16:9 and gives the shorter ending only in a 16:8 footnote. "
                        "The brackets are a disclosure duty, never a boundary driver; how rows on 16:8 and 16:9-20 "
                        "disclose them is a Phase 0 strategy decision under the campaign's witness rules."),
        "sbl_double_brackets": brackets,
        "sbl_double_brackets_note": ("SBLGNT double brackets (U+27E6 open, U+27E7 close) as {ref: character "
                                     "offsets in the SBL body}. MEASURED; RP carries none."),
        "web_empty_verse_markers": sorted(WEB_EMPTY),
        "web_empty_note": ("a WEB verse marker carrying only a footnote. It is not a verse in any witness; no row "
                           "cites it as text, and the inventory does not count it (greek_lib.WEB_EMPTY)."),
        "rp_paragraph_starts": rp_starts,
        "rp_paragraph_midverse": rp_mid,
        "rp_paragraph_midverse_note": ("RP pilcrows inside a verse, as {ref: character offset in the RP body before "
                                       "pilcrow removal}. The paragraph begins inside that verse; a boundary there "
                                       "cuts a verse, and the row grammar decides whether that is allowed."),
        "rp_paragraph_note": ("Byzantine RP pilcrows, each at the start of the verse that begins a paragraph in that "
                              "edition. Edition paragraphing is evidence: it informs a boundary and never decides one "
                              "alone (E-23)."),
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
                  "web_paragraph_starts": len(web_starts),
                  "web_paragraph_midverse": len(web_mid), "sbl_variant_site_verses": len(sites),
                  "rp_sbl_difference_verses": len(diffs), "web_footnote_verses": len(fn_verses),
                  "sbl_absent_verses": len(SBL_ABSENT), "web_empty_verse_markers": len(WEB_EMPTY),
                  "sbl_double_bracket_verses": len(brackets),
                  "rp_and_web_agree_on_start": len(set(rp_starts) & set(web_starts))},
    }
    (SP / f"pmarks_{BOOK}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                                            encoding="utf-8", newline="\n")
    zones = [{"ref": r, "kind": "absent_in_sbl", "offset": 0} for r in sorted(SBL_ABSENT)]
    zones += [{"ref": r, "kind": "web_empty_marker", "offset": 0} for r in sorted(WEB_EMPTY)]
    om = {"schema": "m8_web_greek_offset_map.v1", "book": BOOK, "identity_throughout": False,
          "ref_offset_zero_throughout": True, "zones": zones,
          "per_chapter": check["per_chapter"],
          "basis": ("MEASURED: web_greek_verse_check.json sha256 %s shows WEB and RP print every verse and SBLGNT "
                    "every verse but 7:16, 9:44, 9:46, 11:26 and 15:28, with no renumbering anywhere; "
                    "greek_lib.crosswalk('Mark') flags nothing. A WEB ref is the Greek ref, but a zone verse needs "
                    "its zone handled."
                    % sha((SP / "web_greek_verse_check.json").read_bytes())),
          "obligation_on_consumers": ("a consumer that maps WEB to Greek refs must assert identity_throughout is true "
                                      "and fail closed otherwise, or handle every zone here explicitly; never assume "
                                      "identity for another book.")}
    (SP / "web_greek_offset_map.json").write_text(json.dumps(om, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8", newline="\n")
    print(json.dumps(out["tally"], indent=1))
    print("web_mid:", web_mid[:20])
    return 0


if __name__ == "__main__":
    sys.exit(main())
