"""Port SP/John/_build_pmarks_john.py -> rom_p0/_build_pmarks_rom.py by exact, count-asserted replacements.
Romans facts are MEASURED this session (rom_stage_report.json, web_greek_verse_check.json, ROM.csv):
  - SBLGNT prints no 14:24-26 (WEB and RP print the doxology there); divergent chapter [14].
  - WEB 16:25 is an empty, footnote-only marker; no witness prints a 16:25 (crosswalk flag web_empty_marker).
  - no RP separate-file flag; one RP mid-verse pilcrow, Rom.16.20 at offset 74."""
import hashlib
from pathlib import Path

SP = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\SP")
SRC = SP / "John" / "_build_pmarks_john.py"
SRC_SHA = "8b693227cb065470f6074641688816f6ee54c0a5d17ef49cc26f02740333ab5a"
OUT = Path(__file__).resolve().parent / "_build_pmarks_rom.py"
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == SRC_SHA
s = b.decode("utf-8")

HEAD_OLD = s[:s.index("Adapted in purpose, not code")]
HEAD_NEW = '''#!/usr/bin/env python3
"""ROMANS mark inventory (pmarks_Rom.json) and offset map (web_greek_offset_map.json), read from the files
_stage_phase0_rom.py staged and pinned in rom_stage_report.json. Every ref is WEB numbering. The staging measured
WEB and RP equal in every verse (433). SBLGNT is equal at offset zero except that it prints no 14:24-26: WEB and RP
print the closing doxology there, and the staged SBLGNT text prints it nowhere. WEB also prints an empty,
footnote-only \\\\v 25 in chapter 16, which no witness fills. Both are admitted here as an exact, MEASURED exception
set; any other divergence fails closed.

Ported 2026-12-09 from John/_build_pmarks_john.py (8b693227cb06). Changed: the book constants and names, the exact
exception sets (SBL-absent doxology verses, the WEB empty marker, no RP separate-file verses, one RP mid-verse
pilcrow), the disclosure layers and the offset map zones. The John amendments (csv sha gate, mid-verse pilcrows) are
kept.

'''
R = [
    (HEAD_OLD, HEAD_NEW, 1),
    ('BOOK = "John"\n# MEASURED 2026-11-04 by _stage_phase0_john.py (john_stage_report.json): the only verse not printed by all three\n# witnesses, and the only crosswalk flags. A change to either set fails this script closed.\nSBL_ABSENT = {"John.5.4"}\nPA_FLAGGED = {"John.7.53"} | {"John.8.%d" % v for v in (1, 2, 3, 4, 5, 6, 7, 9, 10, 11)}\n# MEASURED 2026-11-04 from JOH.csv: the only RP pilcrows not at verse start.\nRP_MIDVERSE = {"John.12.36", "John.18.38", "John.19.16"}\n',
     'BOOK = "Rom"\n# MEASURED 2026-12-09 by _stage_phase0_rom.py (rom_stage_report.json): the verses not printed by all three\n# witnesses, and the only crosswalk flag. A change to any set fails this script closed.\nSBL_ABSENT = {"Rom.14.24", "Rom.14.25", "Rom.14.26"}\nWEB_EMPTY = {"Rom.16.25"}\n# MEASURED 2026-12-09 from ROM.csv: the only RP pilcrow not at verse start.\nRP_MIDVERSE = {"Rom.16.20"}\n', 1),
    ('    rep = json.loads((SP / "john_stage_report.json").read_text(encoding="utf-8"))\n    for n, d in rep["outputs"].items():\n        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from john_stage_report.json" % n\n',
     '    rep = json.loads((SP / "rom_stage_report.json").read_text(encoding="utf-8"))\n    for n, d in rep["outputs"].items():\n        assert sha((SP / n).read_bytes()) == d["sha256"], "staged %s drifted from rom_stage_report.json" % n\n', 1),
    ('    assert absent == SBL_ABSENT, "verses not in all three changed: %s" % sorted(absent)\n    assert all(e["web"] and e["rp"] and not e["sbl"] for e in check["verses_not_in_all_three"]), "absence is not SBL-only"\n    assert check["divergent_chapters"] == [5], "divergent chapters changed: %s" % check["divergent_chapters"]\n    pa = {e["ref"] for e in check["crosswalk_flags"]}\n    assert pa == PA_FLAGGED, "crosswalk flags changed: %s" % sorted(pa)\n    assert all(set(e) == {"ref", "web", "rp", "sbl", "rp_separate_file_differs"}\n               and e["rp_separate_file_differs"] == "PA.csv" for e in check["crosswalk_flags"]), "a flag is not PA.csv"\n',
     '    assert absent == SBL_ABSENT | WEB_EMPTY, "verses not in all three changed: %s" % sorted(absent)\n    assert all(e["web"] and e["rp"] and not e["sbl"] for e in check["verses_not_in_all_three"]\n               if e["ref"] in SBL_ABSENT), "doxology absence is not SBL-only"\n    assert all(not (e["web"] or e["rp"] or e["sbl"]) for e in check["verses_not_in_all_three"]\n               if e["ref"] in WEB_EMPTY), "the empty marker verse is printed by a witness"\n    assert check["divergent_chapters"] == [14], "divergent chapters changed: %s" % check["divergent_chapters"]\n    flags = {e["ref"] for e in check["crosswalk_flags"]}\n    assert flags == WEB_EMPTY, "crosswalk flags changed: %s" % sorted(flags)\n    assert all(set(e) == {"ref", "web", "rp", "sbl", "web_empty_marker"} and e["web_empty_marker"] is True\n               for e in check["crosswalk_flags"]), "a flag is not the WEB empty marker"\n    assert rep["web"]["empty_verse_markers"] == sorted(WEB_EMPTY), "stage report empty markers changed"\n', 1),
    ('    # and shifted a mid-verse offset, so the csv is now held to the sha the stage report pinned.\n',
     '    # and shifted a mid-verse offset, so the csv is now held to the sha the stage report pinned (kept at the Rom port).\n', 1),
    ('        "RP csv drifted from john_stage_report.json"', '        "RP csv drifted from rom_stage_report.json"', 0),
    ('"RP csv drifted from john_stage_report.json"', '"RP csv drifted from rom_stage_report.json"', 1),
    ('    # amended 2026-11-04 at the John port: unlike 1Cor, John\'s RP sets three pilcrows inside a verse (the narrator\'s\n    # resumption after a speech). Such a verse does not BEGIN a paragraph; its pilcrow is listed apart with the\n    # character offset in the RP body, exactly as WEB\'s mid-verse \\p is. Any other mid-verse site fails closed.\n',
     '    # amended 2026-11-04 at the John port, kept: a pilcrow inside a verse does not BEGIN a paragraph; it is listed\n    # apart with the character offset in the RP body, exactly as WEB\'s mid-verse \\p is. Romans has one such site\n    # (16:20, before the grace benediction). Any other mid-verse site fails closed.\n', 1),
    ('        mc = re.match(r"===== JOHN (\\d+) =====", line)', '        mc = re.match(r"===== ROMANS (\\d+) =====", line)', 1),
    ('        "sources": {"stage_report": {"path": "John/john_stage_report.json",\n                                     "sha256": sha((SP / "john_stage_report.json").read_bytes())},',
     '        "sources": {"stage_report": {"path": "Rom/rom_stage_report.json",\n                                     "sha256": sha((SP / "rom_stage_report.json").read_bytes())},', 1),
    ('        "numbering": ("WEB = RP in every verse (879) and SBLGNT at offset zero in every verse it prints (878); SBLGNT "\n                      "prints no 5:4. MEASURED in web_greek_verse_check.json. Every ref is WEB."),',
     '        "numbering": ("WEB = RP in every verse (433) and SBLGNT at offset zero in every verse it prints (430); SBLGNT "\n                      "prints no 14:24-26. WEB\'s 16:25 is an empty marker that no witness fills. MEASURED in "\n                      "web_greek_verse_check.json. Every ref is WEB."),', 1),
    ('        "rp_pa_alternate_verses": sorted(PA_FLAGGED, key=lambda r: tuple(int(x) for x in r.split(".")[1:])),\n        "rp_pa_alternate_note": ("RP prints 7:53-8:11 in its running text (JOH.csv, staged) and also ships PA.csv, "\n                                 "whose wording differs on these verses (greek_lib.crosswalk). The staged RP is the "\n                                 "running text; a row in 7:53-8:11 discloses that RP carries an alternate PA text "\n                                 "and that the passage" + "\'s authenticity is contested. Which RP text a row "\n                                 "quotes is a Phase 0 strategy decision, not settled here."),',
     '        "doxology_note": ("WEB and RP print the closing doxology at 14:24-26; the staged SBLGNT text prints it "\n                          "nowhere and ends chapter 16 at 16:24. WEB\'s footnote at its empty 16:25 marker says the TR "\n                          "places these verses at the end of the letter as 16:25-27. The doxology\'s position is "\n                          "contested; where a row places it and how it discloses the SBLGNT absence is a Phase 0 "\n                          "strategy decision, not settled here."),\n        "web_empty_verse_markers": sorted(WEB_EMPTY),\n        "web_empty_note": ("a WEB verse marker carrying only a footnote. It is not a verse in any witness; no row "\n                           "cites it as text, and the inventory does not count it (greek_lib.WEB_EMPTY)."),', 1),
    ('                  "sbl_absent_verses": len(SBL_ABSENT), "rp_pa_alternate_verses": len(PA_FLAGGED),',
     '                  "sbl_absent_verses": len(SBL_ABSENT), "web_empty_verse_markers": len(WEB_EMPTY),', 1),
    ('    zones += [{"ref": r, "kind": "rp_alternate_file_differs", "file": "PA.csv", "offset": 0}\n              for r in out["rp_pa_alternate_verses"]]\n',
     '    zones += [{"ref": r, "kind": "web_empty_marker", "offset": 0} for r in sorted(WEB_EMPTY)]\n', 1),
    ('          "basis": ("MEASURED: web_greek_verse_check.json sha256 %s shows WEB and RP print every verse and SBLGNT "\n                    "every verse but 5:4, with no renumbering anywhere; greek_lib.crosswalk(\'John\') flags only "\n                    "the PA.csv verses. A WEB ref is the Greek ref, but a zone verse needs its zone handled."',
     '          "basis": ("MEASURED: web_greek_verse_check.json sha256 %s shows WEB and RP print every verse and SBLGNT "\n                    "every verse but 14:24-26, with no renumbering anywhere; greek_lib.crosswalk(\'Rom\') flags only "\n                    "the WEB empty marker 16:25. A WEB ref is the Greek ref, but a zone verse needs its zone handled."', 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:80], c, n)
    if n:
        s = s.replace(old, new)
assert "PA_FLAGGED" not in s and "PA.csv" not in s, [ln for ln in s.splitlines() if "PA" in ln]
for tok in ("John", "JOHN", "john", "5:4", "879", "878"):
    hits = [ln.strip()[:130] for ln in s.splitlines() if tok in ln]
    print(tok, len(hits), hits)
compile(s, str(OUT), "exec")
OUT.write_bytes(s.encode("utf-8"))
print("wrote", hashlib.sha256(s.encode("utf-8")).hexdigest())
