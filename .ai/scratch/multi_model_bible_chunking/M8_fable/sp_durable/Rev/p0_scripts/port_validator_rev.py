"""Port Rom/_validate_strategy_rom.py to Revelation by count-asserted edits; writes beside this script only.
usage: port_validator_rev.py <expected sha256 of the Romans validator>"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
           r"\_validate_strategy_rom.py")
b = SRC.read_bytes()
assert b.count(b"\r") == 0
assert hashlib.sha256(b).hexdigest() == sys.argv[1], hashlib.sha256(b).hexdigest()
pre = sys.argv[1][:12]
s = b.decode("utf-8")
lines = s.split("\n")
assert lines[1].startswith('"""Validate a Romans book strategy') and lines[16].startswith("  - The coverage arm")
head = (HERE / "blk_validator_head.txt").read_text(encoding="utf-8").rstrip("\n") % pre
s = "\n".join(lines[:1] + [head] + lines[17:])

EDITS = [
    # docstring "What it enforces"
    ("a known kind and a Rom ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Rom. or\n"
     "    mt:Rom. token", "a known kind and a Rev ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Rev. or\n"
     "    mt:Rev. token", 1),
    ("  - TOKEN REFS. Every web:Rom.C.V or rp:Rom.C.V token names a verse of the inventory, and every sbl:Rom.C.V token\n"
     "    names one that SBLGNT prints (not an absent_in_sbl zone).",
     "  - TOKEN REFS. Every web:Rev.C.V or rp:Rev.C.V token names a verse of the inventory (the WEB face, so web:Rev.12.18\n"
     "    and rp:Rev.12.18 are unreal), and every sbl:Rev.C.V token names one that SBLGNT prints (an inventory verse or the\n"
     "    sbl_only_verse zone, so sbl:Rev.12.18 is real and sbl:Rev.12.19 is not).", 1),
    ("rom_start_readiness.v1.json", "rev_start_readiness.v1.json", 2),
    ("rom_device_inventory.json", "rev_device_inventory.json", 2),
    ("_validate_strategy_rom.py --", "_validate_strategy_rev.py --", 2),
    # constants
    ('TOKEN = re.compile(r"\\b(web|rp|sbl):Rom\\.(\\d+)\\.(\\d+)\\b")', 'TOKEN = re.compile(r"\\b(web|rp|sbl):Rev\\.(\\d+)\\.(\\d+)\\b")', 1),
    ('OFF_FACE = re.compile(r"\\b(?:oshb|mt):Rom\\.")', 'OFF_FACE = re.compile(r"\\b(?:oshb|mt):Rev\\.")', 1),
    ('ZONE_KINDS = ("absent_in_sbl", "web_empty_marker")', 'ZONE_KINDS = ("sbl_only_verse", "sbl_split_remainder")', 1),
    ('ZONE_REF = re.compile(r"^Rom\\.(\\d+)\\.(\\d+)$")', 'ZONE_REF = re.compile(r"^Rev\\.(\\d+)\\.(\\d+)$")', 1),
    ("every zone offset 0 with a known kind and a Rom ref.", "every zone offset 0 with a known kind and a Rev ref.", 1),
    # inputs
    ('["already_settled_for_rom"]', '["already_settled_for_rev"]', 1),
    ('    absent = [z["ref"] for z in zones if z["kind"] == "absent_in_sbl"]\n'
     '    empty = [z["ref"] for z in zones if z["kind"] == "web_empty_marker"]\n'
     '    num = ready["numbering"]\n'
     '    if num["absent_in_sbl"] != absent or num["web_empty_marker"] != empty:\n',
     '    only = [z["ref"] for z in zones if z["kind"] == "sbl_only_verse"]\n'
     '    split = [z["ref"] for z in zones if z["kind"] == "sbl_split_remainder"]\n'
     '    num = ready["numbering"]\n'
     '    if num["sbl_only_verse"] != only or num["sbl_split_remainder"] != split:\n', 1),
    ('            "sbl_absent": {tuple(int(g) for g in ZONE_REF.match(r).groups()) for r in absent},',
     '            "sbl_only": {tuple(int(g) for g in ZONE_REF.match(r).groups()) for r in only},', 1),
    # checks
    ("but Romans' refs are offset zero throughout (no dual applies)",
     "but Revelation's refs are offset zero throughout (no dual applies)", 1),
    ('"MT-face Rom tokens (oshb:/mt:) on lines %s; Romans\' refs are WEB = RP = SBLGNT (offset zero)"',
     '"MT-face Rev tokens (oshb:/mt:) on lines %s; Revelation\'s refs are offset zero on WEB, RP and SBLGNT"', 1),
    ('                     if (int(m.group(2)), int(m.group(3))) not in index\n'
     '                     or (m.group(1) == "sbl" and (int(m.group(2)), int(m.group(3))) in ctx["sbl_absent"])})',
     '                     if (int(m.group(2)), int(m.group(3))) not in index\n'
     '                     and not (m.group(1) == "sbl" and (int(m.group(2)), int(m.group(3))) in ctx["sbl_only"])})', 1),
    ('r"\\b(?:Ezek|Dan\\b|Daniel|1Cor|1 Corinthians|John\\b)"',
     'r"\\b(?:Ezek|Dan\\b|Daniel|1Cor|1 Corinthians|Rom\\b|Romans\\b|Gospel of John|John\'s Gospel)"', 1),
    # selftest
    ('           "zones": ["Rom.4.1"], "sbl_absent": {(4, 1)}}', '           "zones": ["Rev.4.4"], "sbl_only": {(4, 4)}}', 1),
    ('web:Rom.4.2 |\\n| P2 | 4:3-5:3 | rp:Rom.4.3 |', 'web:Rev.4.2 |\\n| P2 | 4:3-5:3 | rp:Rev.4.3 |', 1),
    ('"zone_dispositions": [{"ref": "Rom.4.1", "section": "§3", "disposition": "d"}]}',
     '"zone_dispositions": [{"ref": "Rev.4.4", "section": "§3", "disposition": "d"}]}', 1),
    ('mt_dual="oshb:Rom.3.1-oshb:Rom.4.2"', 'mt_dual="oshb:Rev.3.1-oshb:Rev.4.2"', 1),
    ('("off_face_token", md + "oshb:Rom.4.1 alone\\n", good, ctx, "MT-face Rom tokens"),',
     '("off_face_token", md + "oshb:Rev.4.1 alone\\n", good, ctx, "MT-face Rev tokens"),', 1),
    ('        ("unreal_token", md + "web:Rom.5.4\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("sbl_on_absent_verse", md + "sbl:Rom.4.1\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("web_on_empty_marker", md + "web:Rom.5.4 rp:Rom.5.4\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("rp_and_web_on_absent_verse_ok", md + "rp:Rom.4.1 web:Rom.4.1 sbl:Rom.4.2\\n", good, ctx, None),',
     '        ("unreal_token", md + "web:Rev.5.4\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("web_on_sbl_only_verse", md + "web:Rev.4.4\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("rp_on_sbl_only_verse", md + "rp:Rev.4.4\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("sbl_beyond_sbl_face", md + "sbl:Rev.4.5\\n", good, ctx, "token refs that name no verse"),\n'
     '        ("sbl_on_sbl_only_verse_ok", md + "sbl:Rev.4.4 rp:Rev.4.1 web:Rev.4.1 sbl:Rev.4.2\\n", good, ctx, None),\n'
     '        ("span_on_sbl_only_verse", md, mut(lambda p: p["parts"][0].update(end="4:4")), ctx, "not a real forward span"),', 1),
    ('    z = {"ref": "Rom.14.24", "kind": "absent_in_sbl", "offset": 0}\n'
     '    e = {"ref": "Rom.16.25", "kind": "web_empty_marker", "offset": 0}',
     '    z = {"ref": "Rev.12.18", "kind": "sbl_only_verse", "offset": 0}\n'
     '    e = {"ref": "Rev.13.1", "kind": "sbl_split_remainder", "offset": 0}', 1),
    ('    res["empty_marker_zone_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": [z, e]})',
     '    res["split_zone_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": [z, e]})\n'
     '    res["romans_absent_kind_refused"] = refuses({"ref_offset_zero_throughout": True,\n'
     '                                                 "zones": [dict(z, kind="absent_in_sbl")]})\n'
     '    res["romans_empty_marker_kind_refused"] = refuses({"ref_offset_zero_throughout": True,\n'
     '                                                       "zones": [dict(z, kind="web_empty_marker")]})', 1),
    ('    res["john_ref_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="John.5.4")]})',
     '    res["rom_ref_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="Rom.14.24")]})', 1),
]
for old, new, n in EDITS:
    c = s.count(old)
    assert c == n, (old[:80], c, n)
    s = s.replace(old, new)
compile(s, "_validate_strategy_rev.py", "exec")
for n, ln in enumerate(s.split("\n"), 1):
    if re.search(r"Rom|rom_|John|absent_in_sbl|web_empty|sbl_absent|14\.2|16\.25", ln):
        print("%4d %s" % (n, ln.strip()[:150]))
out = HERE / "_validate_strategy_rev.py"
out.write_bytes(s.encode("utf-8"))
print("wrote", hashlib.sha256(s.encode("utf-8")).hexdigest())
