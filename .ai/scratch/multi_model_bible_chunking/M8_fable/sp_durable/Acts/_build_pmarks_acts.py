#!/usr/bin/env python3
"""ACTS mark inventory (pmarks_Acts.json) and offset map (web_greek_offset_map.json), read from the files
_stage_phase0_acts.py staged and pinned in acts_stage_report.json. Every ref is WEB numbering. The staging measured
five verses not printed by all three witnesses, each admitted here in an exact, MEASURED exception set; any other
divergence fails closed:
  - 8:37 and 15:34: WEB prints an empty, footnote-only verse marker; no witness prints a verse there.
  - 24:7: WEB prints an empty marker; RP prints it only from its separate file ACT24.csv (greek_lib RP_MERGED);
    SBLGNT lacks it. ACT24.csv's own 24:6 and 24:8 also differ from the main file (RP_SEPARATE_DIFFERS).
  - 19:41: WEB and RP print it as a verse; SBLGNT prints the same words at the end of its 19:40 (a numbering
    difference, measured below at the skeleton tier, not an omission).
  - 28:29: WEB and RP print it; SBLGNT does not.

Ported by hand 2026-12-09 from Rom/_build_pmarks_rom.py (8e754738fbf0), with John's separate-file disclosure shape
(John/_build_pmarks_john.py, PA.csv). Changed: the book constants and names, the exact exception sets above, the RP
pilcrow reading (Acts 24:10 carries a pilcrow at verse start AND one inside the verse, so starts and mid-verse sites
are read per pilcrow, not per verse), the RP/SBL difference test at 19:40-41, and the offset map zones. The Romans
and John amendments (csv sha gates, mid-verse pilcrows) are kept; the separate file is held to its pinned sha too.

The evidence layers are those of the Romans builder:
  1. rp_paragraph_starts   RP pilcrows at verse start: the verse BEGINS a paragraph in that edition.
  2. rp_paragraph_midverse RP pilcrows inside a verse, {ref: character offset in the RP body before pilcrow removal}.
  3. web_paragraph_starts  WEB \\p markers: tier-4 translation formatting, VISIBLE, never a boundary driver (E-23).
  4. sbl_variant_sites     SBLGNT's inline critical signs (U+2E00 block), per verse: a disclosure duty.
  5. rp_sbl_differences    verses whose RP and SBL wording differ at greek_lib.skeleton.
  6. web_footnote_verses   verses whose WEB text carries a footnote.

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
BOOK = "Acts"
BANNER = "ACTS"
# MEASURED 2026-12-09 by _stage_phase0_acts.py (acts_stage_report.json, web_greek_verse_check.json). A change to any
# set fails this script closed.
NONE_PRINTS = {"Acts.8.37", "Acts.15.34"}          # WEB empty marker; printed by no witness
RP_SEPARATE_ONLY = {"Acts.24.7"}                  # WEB empty marker; RP from ACT24.csv only; SBLGNT absent
WEB_EMPTY = NONE_PRINTS | RP_SEPARATE_ONLY
RP_SEPARATE_DIFFERS = {"Acts.24.6", "Acts.24.8"}  # RP main file prints them; ACT24.csv's own reading differs
SBL_ABSENT = {"Acts.28.29"}                       # WEB and RP print; SBLGNT does not
SBL_RENUMBERED = {"Acts.19.41": "Acts.19.40"}     # SBLGNT prints these words at the end of the mapped verse
DIVERGENT_CHAPTERS = [19, 24, 28]
# MEASURED 2026-12-09 from ACT.csv: every RP pilcrow not at verse start, with its offset in the raw body.
RP_MIDVERSE = {"Acts.7.2": 10, "Acts.9.19": 28, "Acts.10.23": 36, "Acts.10.34": 34, "Acts.13.16": 51,
               "Acts.15.7": 66, "Acts.15.13": 51, "Acts.20.18": 44, "Acts.24.2": 57, "Acts.24.10": 59}
sys.path.insert(0, str(M8 / "greek_substrate" / "tools"))
import greek_lib  # noqa: E402

SIGLA = {"\u2e00": "single_word_variant", "\u2e01": "single_word_omission_or_addition", "\u2e02": "span_open",
         "\u2e03": "span_close", "\u2e04": "span2_open", "\u2e05": "span2_close"}
PILCROW = "\u00b6"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def vkey(ref):
    return tuple(int(x) for x in ref.split(".")[1:])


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


def rp_pilcrows(raw_rp):
    """Per pilcrow, not per verse: a pilcrow at body offset 0 starts the verse's paragraph; any other is mid-verse.
    A verse may carry one of each (Acts 24:10); two mid-verse pilcrows in one verse fail closed."""
    starts, mid, total = [], {}, 0
    for line in raw_rp.splitlines()[1:]:
        if PILCROW not in line:
            continue
        c, v, body = line.split(",", 2)
        body = body.strip('"')
        ref = "%s.%s.%s" % (BOOK, c, v)
        offs = [i for i, ch in enumerate(body) if ch == PILCROW]
        total += len(offs)
        if offs[0] == 0:
            starts.append(ref)
            offs = offs[1:]
        assert len(offs) <= 1, "%s carries more than one mid-verse pilcrow" % ref
        if offs:
            mid[ref] = offs[0]
    assert total == len(starts) + len(mid), "a pilcrow was not classified"
    return starts, mid


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rep = json.loads((SP / "acts_stage_report.json").read_text(encoding="utf-8"))
    for n, d in rep["outputs"].items():
        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from acts_stage_report.json" % n
    check = json.loads((SP / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    by_ref = {e["ref"]: e for e in check["verses_not_in_all_three"]}
    assert set(by_ref) == WEB_EMPTY | SBL_ABSENT | set(SBL_RENUMBERED), \
        "verses not in all three changed: %s" % sorted(by_ref)
    for r in NONE_PRINTS:
        e = by_ref[r]
        assert not (e["web"] or e["rp"] or e["sbl"]), "%s is printed by a witness" % r
    for r in RP_SEPARATE_ONLY:
        e = by_ref[r]
        assert e["rp"] and not e["web"] and not e["sbl"], "%s is not RP-only" % r
    for r in SBL_ABSENT | set(SBL_RENUMBERED):
        e = by_ref[r]
        assert e["web"] and e["rp"] and not e["sbl"], "%s absence is not SBL-only" % r
    assert check["divergent_chapters"] == DIVERGENT_CHAPTERS, \
        "divergent chapters changed: %s" % check["divergent_chapters"]
    flags = {e["ref"]: e for e in check["crosswalk_flags"]}
    assert set(flags) == WEB_EMPTY | RP_SEPARATE_DIFFERS, "crosswalk flags changed: %s" % sorted(flags)
    sep = greek_lib.RP_SEPARATE[BOOK]
    for r, e in flags.items():
        if r in NONE_PRINTS:
            assert set(e) == {"ref", "web", "rp", "sbl", "web_empty_marker"} and e["web_empty_marker"] is True, r
        elif r in RP_SEPARATE_ONLY:
            assert set(e) == {"ref", "web", "rp", "sbl", "web_empty_marker", "rp_separate_file"} \
                and e["web_empty_marker"] is True and e["rp_separate_file"] == sep, r
        else:
            assert set(e) == {"ref", "web", "rp", "sbl", "rp_separate_file_differs"} \
                and e["rp_separate_file_differs"] == sep, r
    assert sorted(rep["web"]["empty_verse_markers"]) == sorted(WEB_EMPTY), "stage report empty markers changed"
    rsep = rep["sources"]["rp_separate_csv"]
    assert rsep["merged_MEASURED"] == sorted(RP_SEPARATE_ONLY), "RP merged set changed"
    assert rsep["differs_MEASURED"] == sorted(RP_SEPARATE_DIFFERS), "RP separate-file differing set changed"
    sep_bytes = (M8 / rsep["path"]).read_bytes()
    assert sha(sep_bytes) == rsep["sha256"], "RP separate csv drifted from acts_stage_report.json"

    greek_lib.load_rp()
    rp_marked = {"%s.%d.%d" % (BOOK, c, v) for b, c, v in greek_lib.RP_PARAGRAPH if b == BOOK}
    rp_bytes = (M8 / rep["sources"]["rp_csv"]["path"]).read_bytes()
    assert sha(rp_bytes) == rep["sources"]["rp_csv"]["sha256"], "RP csv drifted from acts_stage_report.json"
    assert PILCROW not in sep_bytes.decode("utf-8-sig"), "the RP separate file carries a pilcrow"
    rp_starts, rp_mid = rp_pilcrows(rp_bytes.decode("utf-8-sig"))
    assert rp_mid == RP_MIDVERSE, "RP mid-verse pilcrows changed: %s" % rp_mid
    assert set(rp_starts) | set(rp_mid) == rp_marked, "pilcrow verses differ from greek_lib.RP_PARAGRAPH"
    rp_starts = sorted(rp_starts, key=vkey)

    usfm = (SP / f"{BOOK}_web.usfm").read_text(encoding="utf-8")
    web_starts, web_mid = web_paragraphs(usfm)

    rp, sbl = read_tsv(f"{BOOK}_rp.txt"), read_tsv(f"{BOOK}_sbl.txt")
    sites = {}
    for ref, t in sbl.items():
        c = collections.Counter(SIGLA.get(ch, "U+%04X" % ord(ch)) for ch in t if 0x2E00 <= ord(ch) <= 0x2E7F)
        if c:
            sites[ref] = dict(sorted(c.items()))
    assert set(rp) - set(sbl) == SBL_ABSENT | RP_SEPARATE_ONLY | set(SBL_RENUMBERED) and not set(sbl) - set(rp), \
        "RP/SBL ref sets differ beyond the exception sets"
    renumbered = {}
    for moved, host in SBL_RENUMBERED.items():
        joined = greek_lib.skeleton(rp[host] + " " + rp[moved])
        renumbered[moved] = {"sbl_ref": host,
                             "sbl_host_equals_rp_host_plus_moved_at_skeleton": joined == greek_lib.skeleton(sbl[host]),
                             "rp_moved_words": len(rp[moved].split()), "sbl_host_words": len(sbl[host].split()),
                             "rp_host_words": len(rp[host].split())}
        assert greek_lib.skeleton(sbl[host]).endswith(greek_lib.skeleton(rp[moved])), \
            "%s's words are not at the end of SBLGNT %s" % (moved, host)
    diffs = []
    for ref in sorted(rp, key=vkey):
        if ref not in sbl:
            continue
        a = rp[ref] + (" " + rp[m] if (m := next((k for k, h in SBL_RENUMBERED.items() if h == ref), None)) else "")
        if greek_lib.skeleton(a) != greek_lib.skeleton(sbl[ref]):
            diffs.append(ref)
    cur, ch = None, None
    fn_verses = collections.Counter()
    for line in (SP / f"{BOOK}_web_clean.txt").read_text(encoding="utf-8").splitlines():
        mc = re.match(r"===== %s (\d+) =====" % BANNER, line)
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
        "sources": {"stage_report": {"path": "Acts/acts_stage_report.json",
                                     "sha256": sha((SP / "acts_stage_report.json").read_bytes())},
                    "rp_csv": rep["sources"]["rp_csv"], "rp_separate_csv": rsep, "sbl_txt": rep["sources"]["sbl_txt"],
                    "web_member": {k: rep["sources"]["web_usfm"][k] for k in ("member", "sha256")}},
        "numbering": ("WEB = RP at offset zero in every verse both print (1004; RP adds 24:7 from its separate file) "
                      "and SBLGNT at offset zero in every verse it prints (1002), with the zones listed here: 8:37 "
                      "and 15:34 printed by none, 24:7 RP-only, 19:41 printed by SBLGNT inside 19:40, 28:29 absent "
                      "from SBLGNT. MEASURED in web_greek_verse_check.json. Every ref is WEB."),
        "web_empty_verse_markers": sorted(WEB_EMPTY, key=vkey),
        "web_empty_note": ("WEB verse markers carrying only a footnote. 8:37 and 15:34 are verses in no staged witness; "
                           "24:7 is printed only by RP's separate file. No row cites a WEB empty marker as WEB text, and "
                           "the inventory does not count them (greek_lib.WEB_EMPTY)."),
        "none_prints_verses": sorted(NONE_PRINTS, key=vkey),
        "rp_separate_file": {"file": sep, "merged_verses": sorted(RP_SEPARATE_ONLY, key=vkey),
                             "differing_verses": sorted(RP_SEPARATE_DIFFERS, key=vkey),
                             "note": ("RP's main file ACT.csv prints 24:6 and 24:8 and not 24:7. RP also ships %s, "
                                      "which prints 24:6-8 with its own 24:6 and 24:8. greek_lib merges only 24:7 from "
                                      "it (the main file lacks it) and never substitutes the separate file's 24:6 or "
                                      "24:8. Its editorial status is not established here. A row spanning 24:6-8 "
                                      "discloses that RP prints 24:7 only in a separate file and that the separate "
                                      "file's 24:6 and 24:8 differ; where it rests on that wording is a Phase 0 "
                                      "strategy decision, not settled here." % sep)},
        "sbl_absent_verses": sorted(SBL_ABSENT | RP_SEPARATE_ONLY, key=vkey),
        "sbl_absent_note": ("verses RP prints and SBLGNT does not (28:29, which WEB also prints; 24:7, which WEB marks "
                            "empty). A row spanning one quotes the RP primary and discloses the SBLGNT absence; it is "
                            "never compared against an empty SBL reading."),
        "sbl_renumbered": renumbered,
        "sbl_renumbered_note": ("SBLGNT prints the words WEB and RP number 19:41 at the end of its 19:40. sbl:Acts.19.41 "
                                "names no SBLGNT verse; a collation of 19:40 compares RP 19:40 + 19:41 with SBLGNT 19:40."),
        "rp_paragraph_starts": rp_starts,
        "rp_paragraph_midverse": dict(sorted(rp_mid.items(), key=lambda kv: vkey(kv[0]))),
        "rp_paragraph_midverse_note": ("RP pilcrows inside a verse, as {ref: character offset in the RP body before "
                                       "pilcrow removal}. Acts 24:10 carries one at verse start AND one inside the "
                                       "verse, so it is in both lists. The paragraph begins inside that verse; a "
                                       "boundary there cuts a verse, and the row grammar decides whether that is "
                                       "allowed."),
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
                        "punctuation and sigla removed); 19:40 is compared as RP 19:40 + 19:41 against SBLGNT 19:40. "
                        "MEASURED; quote the RP primary and disclose the SBL reading where a row's argument rests on "
                        "the wording."),
        "web_footnote_verses": dict(fn_verses),
        "tally": {"rp_paragraph_starts": len(rp_starts), "rp_paragraph_midverse": len(rp_mid),
                  "web_paragraph_starts": len(web_starts), "web_paragraph_midverse": len(web_mid),
                  "sbl_variant_site_verses": len(sites), "rp_sbl_difference_verses": len(diffs),
                  "web_footnote_verses": len(fn_verses), "web_empty_verse_markers": len(WEB_EMPTY),
                  "none_prints_verses": len(NONE_PRINTS), "sbl_absent_verses": len(SBL_ABSENT | RP_SEPARATE_ONLY),
                  "sbl_renumbered_verses": len(SBL_RENUMBERED), "rp_separate_differs": len(RP_SEPARATE_DIFFERS),
                  "rp_and_web_agree_on_start": len(set(rp_starts) & set(web_starts))},
    }
    (SP / f"pmarks_{BOOK}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                                            encoding="utf-8", newline="\n")
    zones = [{"ref": r, "kind": "web_empty_marker", "offset": 0} for r in sorted(WEB_EMPTY, key=vkey)]
    zones += [{"ref": r, "kind": "absent_in_sbl", "offset": 0} for r in sorted(SBL_ABSENT | RP_SEPARATE_ONLY, key=vkey)]
    zones += [{"ref": r, "kind": "rp_separate_file_only", "file": sep, "offset": 0}
              for r in sorted(RP_SEPARATE_ONLY, key=vkey)]
    zones += [{"ref": r, "kind": "rp_alternate_file_differs", "file": sep, "offset": 0}
              for r in sorted(RP_SEPARATE_DIFFERS, key=vkey)]
    zones += [{"ref": r, "kind": "sbl_renumbered", "sbl_ref": h, "offset": 0} for r, h in sorted(SBL_RENUMBERED.items())]
    om = {"schema": "m8_web_greek_offset_map.v1", "book": BOOK, "identity_throughout": False,
          "ref_offset_zero_throughout": True, "zones": zones,
          "per_chapter": check["per_chapter"],
          "basis": ("MEASURED: web_greek_verse_check.json sha256 %s shows the five verses not printed by all three "
                    "witnesses (8:37, 15:34, 19:41, 24:7, 28:29) and greek_lib.crosswalk('Acts') flags 8:37, 15:34, "
                    "24:6, 24:7 and 24:8. No verse is renumbered except that SBLGNT prints 19:41's words inside 19:40. "
                    "A WEB ref is the Greek ref, but a zone verse needs its zone handled."
                    % sha((SP / "web_greek_verse_check.json").read_bytes())),
          "obligation_on_consumers": ("a consumer that maps WEB to Greek refs must assert identity_throughout is true "
                                      "and fail closed otherwise, or handle every zone here explicitly; never assume "
                                      "identity for another book.")}
    (SP / "web_greek_offset_map.json").write_text(json.dumps(om, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8", newline="\n")
    print(json.dumps(out["tally"], indent=1))
    print("renumbered:", json.dumps(renumbered))
    print("web_mid:", web_mid[:20])
    return 0


if __name__ == "__main__":
    sys.exit(main())
