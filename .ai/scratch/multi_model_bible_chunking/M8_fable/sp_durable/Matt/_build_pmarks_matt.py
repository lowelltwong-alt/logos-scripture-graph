#!/usr/bin/env python3
"""MATTHEW mark inventory (pmarks_Matt.json) and offset map (web_greek_offset_map.json), read from the files
_stage_phase0_matt.py staged and pinned in matt_stage_report.json. Every ref is WEB numbering. The staging measured
WEB and RP equal in every verse (1071). SBLGNT is equal at offset zero except that it prints no 17:21, 18:11 or 23:14,
which WEB and RP print. That is admitted here as an exact, MEASURED exception set; any other divergence fails closed.
WEB prints no empty verse marker in Matthew (the WEB_EMPTY layer is kept, empty, for API parity).

Ported 2026-12-09 from Rom/_build_pmarks_rom.py (8e754738fbf0; itself from John/_build_pmarks_john.py). Changed: the
book constants and names, the exact exception sets (three SBL-absent verses, no WEB empty marker, no RP separate-file
verses, one RP mid-verse pilcrow at 1:6), the disclosure layers (Romans' doxology note becomes sbl_absent_detail) and
the offset map zones. The John amendments (csv sha gate, mid-verse pilcrows) are kept.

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
BOOK = "Matt"
# MEASURED 2026-12-09 by _stage_phase0_matt.py (matt_stage_report.json): the verses not printed by all three
# witnesses, and the only crosswalk flag. A change to any set fails this script closed.
SBL_ABSENT = {"Matt.17.21", "Matt.18.11", "Matt.23.14"}
WEB_EMPTY = set()
# MEASURED 2026-12-09 from MAT.csv: the only RP pilcrow not at verse start (1:6, offset 43, in the genealogy).
RP_MIDVERSE = {"Matt.1.6"}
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
    rep = json.loads((SP / "matt_stage_report.json").read_text(encoding="utf-8"))
    for n, d in rep["outputs"].items():
        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from matt_stage_report.json" % n
    check = json.loads((SP / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    absent = {e["ref"] for e in check["verses_not_in_all_three"]}
    assert absent == SBL_ABSENT | WEB_EMPTY, "verses not in all three changed: %s" % sorted(absent)
    assert all(e["web"] and e["rp"] and not e["sbl"] for e in check["verses_not_in_all_three"]
               if e["ref"] in SBL_ABSENT), "an SBL-absent verse is not SBL-only"
    assert all(not (e["web"] or e["rp"] or e["sbl"]) for e in check["verses_not_in_all_three"]
               if e["ref"] in WEB_EMPTY), "the empty marker verse is printed by a witness"
    assert check["divergent_chapters"] == [17, 18, 23], "divergent chapters changed: %s" % check["divergent_chapters"]
    flags = {e["ref"] for e in check["crosswalk_flags"]}
    assert flags == WEB_EMPTY, "crosswalk flags changed: %s" % sorted(flags)
    assert all(set(e) == {"ref", "web", "rp", "sbl", "web_empty_marker"} and e["web_empty_marker"] is True
               for e in check["crosswalk_flags"]), "a flag is not the WEB empty marker"
    assert rep["web"]["empty_verse_markers"] == sorted(WEB_EMPTY), "stage report empty markers changed"

    greek_lib.load_rp()
    rp_marked = ["%s.%d.%d" % (BOOK, c, v) for b, c, v in sorted(greek_lib.RP_PARAGRAPH) if b == BOOK]
    # amended 2026-11-04 after the sandboxed selftest: JOH.csv text drift that moved no pilcrow passed silently
    # and shifted a mid-verse offset, so the csv is now held to the sha the stage report pinned (kept at the Rom and Matt ports).
    rp_bytes = (M8 / rep["sources"]["rp_csv"]["path"]).read_bytes()
    assert sha(rp_bytes) == rep["sources"]["rp_csv"]["sha256"], "RP csv drifted from matt_stage_report.json"
    raw_rp = rp_bytes.decode("utf-8-sig")
    assert raw_rp.count("\u00b6") == len(rp_marked), "a verse carries more than one pilcrow"
    # amended 2026-11-04 at the John port, kept: a pilcrow inside a verse does not BEGIN a paragraph; it is listed
    # apart with the character offset in the RP body, exactly as WEB's mid-verse \p is. Matthew has one such site
    # (1:6, inside the genealogy, before David the king's line). Any other mid-verse site fails closed.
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
    diffs = [ref for ref in rp if ref in sbl and greek_lib.skeleton(rp[ref]) != greek_lib.skeleton(sbl[ref])]
    cur = None
    fn_verses = collections.Counter()
    for line in (SP / f"{BOOK}_web_clean.txt").read_text(encoding="utf-8").splitlines():
        mc = re.match(r"===== MATTHEW (\d+) =====", line)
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
        "sources": {"stage_report": {"path": "Matt/matt_stage_report.json",
                                     "sha256": sha((SP / "matt_stage_report.json").read_bytes())},
                    "rp_csv": rep["sources"]["rp_csv"], "sbl_txt": rep["sources"]["sbl_txt"],
                    "web_member": {k: rep["sources"]["web_usfm"][k] for k in ("member", "sha256")}},
        "numbering": ("WEB = RP in every verse (1071) and SBLGNT at offset zero in every verse it prints (1068); "
                      "SBLGNT prints no 17:21, 18:11 or 23:14. WEB prints no empty marker. MEASURED in "
                      "web_greek_verse_check.json. Every ref is WEB."),
        "sbl_absent_verses": sorted(SBL_ABSENT),
        "sbl_absent_note": ("verses WEB and RP print and SBLGNT does not. A row spanning one quotes the RP primary and "
                            "discloses the SBLGNT absence; it is never compared against an empty SBL reading."),
        "sbl_absent_detail": ("WEB and RP print 17:21, 18:11 and 23:14; the staged SBLGNT text prints none of "
                              "them (its chapter 17 runs 17:20 to 17:22, chapter 18 18:10 to 18:12, chapter 23 "
                              "23:13 to 23:15). Where a row places each verse and how it discloses the absence "
                              "is a Phase 0 strategy decision, not settled here."),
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
                    "every verse but 17:21, 18:11 and 23:14, with no renumbering anywhere; greek_lib.crosswalk('Matt') "
                    "flags no verse. A WEB ref is the Greek ref, but a zone verse needs its zone handled."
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
