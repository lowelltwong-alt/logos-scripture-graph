"""Port John/_validate_strategy_john.py to Romans by count-asserted edits; writes rom_p0/_validate_strategy_rom.py only."""
import hashlib
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SRC = SP / "John" / "_validate_strategy_john.py"
OUT = Path(__file__).resolve().parent / "_validate_strategy_rom.py"
b = SRC.read_bytes()
assert b.count(b"\r") == 0
s = b.decode("utf-8")
pre = hashlib.sha256(b).hexdigest()[:12]
lines = s.split("\n")
assert lines[1].startswith('"""Validate a John book strategy') and lines[16].startswith("  - The readiness record is SP/John")
head = '''"""Validate a Romans book strategy (book_strategy_Rom.md plus strategy_plan_Rom.json) against the staged inventories.

Ported 2026-12-09 by the orchestrator from John/_validate_strategy_john.py (sha256 %s, MEASURED), BEFORE the
strategy lane launched, so the author runs a check it cannot edit. Like that validator, it reads parents and parts from
the plan and re-sums them from verse_inventory.json, independent of the author's arithmetic. What changed, and why:
  - Romans' zones are not John's. web_greek_offset_map.json (MEASURED at staging) declares identity_throughout false
    and ref_offset_zero_throughout true, with zones of two kinds: absent_in_sbl (SBLGNT prints no Rom.14.24-26, the
    doxology that WEB and RP print after 14:23) and web_empty_marker (WEB's 16:25 is a footnote-only marker that no
    witness fills; verse_inventory.json counts 24 verses in chapter 16, so 16:25 is not a verse). Every zone has
    offset 0. John's rp_alternate_file_differs kind (the pericope) has no Romans meaning and is now refused.
  - The readiness record is SP/Rom/rom_start_readiness.v1.json; its numbering lists (absent_in_sbl and
    web_empty_marker) must equal the offset map's.
  - The token arm is unchanged in logic: a web:/rp:/sbl: token must name an inventory verse, so web:Rom.16.25 is
    unreal on every face, and an sbl: token on 14:24-26 is unreal because SBLGNT does not print those verses. A bare
    Rom.C.V mention is not checked, as in John (a zone disposition may name Rom.16.25 in prose).
  - The coverage arm dispositions all four zone refs exactly once; predecessor_mentions also counts John.''' % pre
s = "\n".join(lines[:1] + [head] + lines[17:])

EDITS = [
    ("a known kind and a John ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:John. or\n"
     "    mt:John. token", "a known kind and a Rom ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Rom. or\n"
     "    mt:Rom. token", 1),
    ("Every web:John.C.V or rp:John.C.V token names a verse of the inventory, and every sbl:John.C.V token",
     "Every web:Rom.C.V or rp:Rom.C.V token names a verse of the inventory, and every sbl:Rom.C.V token", 1),
    ("john_start_readiness.v1.json", "rom_start_readiness.v1.json", 2),
    ("john_device_inventory.json", "rom_device_inventory.json", 2),
    ("_validate_strategy_john.py --", "_validate_strategy_rom.py --", 2),
    ('TOKEN = re.compile(r"\\b(web|rp|sbl):John\\.(\\d+)\\.(\\d+)\\b")',
     'TOKEN = re.compile(r"\\b(web|rp|sbl):Rom\\.(\\d+)\\.(\\d+)\\b")', 1),
    ('OFF_FACE = re.compile(r"\\b(?:oshb|mt):John\\.")', 'OFF_FACE = re.compile(r"\\b(?:oshb|mt):Rom\\.")', 1),
    ('ZONE_KINDS = ("absent_in_sbl", "rp_alternate_file_differs")', 'ZONE_KINDS = ("absent_in_sbl", "web_empty_marker")', 1),
    ('ZONE_REF = re.compile(r"^John\\.(\\d+)\\.(\\d+)$")', 'ZONE_REF = re.compile(r"^Rom\\.(\\d+)\\.(\\d+)$")', 1),
    ("with a known kind and a John ref.", "with a known kind and a Rom ref.", 1),
    ('["already_settled_for_john"]', '["already_settled_for_rom"]', 1),
    ('    alt = [z["ref"] for z in zones if z["kind"] == "rp_alternate_file_differs"]\n',
     '    empty = [z["ref"] for z in zones if z["kind"] == "web_empty_marker"]\n', 1),
    ('if num["absent_in_sbl"] != absent or num["rp_alternate_pa_zones"] != alt:',
     'if num["absent_in_sbl"] != absent or num["web_empty_marker"] != empty:', 1),
    ("but John's refs are offset zero throughout", "but Romans' refs are offset zero throughout", 1),
    ("MT-face John tokens", "MT-face Rom tokens", 2),
    ("John's refs are WEB = RP = SBLGNT (offset zero)", "Romans' refs are WEB = RP = SBLGNT (offset zero)", 1),
    ('r"\\b(?:Ezek|Dan\\b|Daniel|1Cor|1 Corinthians)"', 'r"\\b(?:Ezek|Dan\\b|Daniel|1Cor|1 Corinthians|John\\b)"', 1),
    # selftest refs
    ('"zones": ["John.4.1"]', '"zones": ["Rom.4.1"]', 1),
    ("web:John.4.2", "web:Rom.4.2", 1),
    ("rp:John.4.3", "rp:Rom.4.3", 1),
    ('{"ref": "John.4.1", "section": "§3"', '{"ref": "Rom.4.1", "section": "§3"', 1),
    ('mt_dual="oshb:John.3.1-oshb:John.4.2"', 'mt_dual="oshb:Rom.3.1-oshb:Rom.4.2"', 1),
    ('"oshb:John.4.1 alone\\n"', '"oshb:Rom.4.1 alone\\n"', 1),
    ('"web:John.5.4\\n"', '"web:Rom.5.4\\n"', 1),
    ('"sbl:John.4.1\\n"', '"sbl:Rom.4.1\\n"', 1),
    ('"rp:John.4.1 web:John.4.1 sbl:John.4.2\\n"', '"rp:Rom.4.1 web:Rom.4.1 sbl:Rom.4.2\\n"', 1),
    ('    z = {"ref": "John.5.4", "kind": "absent_in_sbl", "offset": 0}\n',
     '    z = {"ref": "Rom.14.24", "kind": "absent_in_sbl", "offset": 0}\n'
     '    e = {"ref": "Rom.16.25", "kind": "web_empty_marker", "offset": 0}\n', 1),
    ('    res["zones_missing_refused"] = refuses({"ref_offset_zero_throughout": True})\n',
     '    res["zones_missing_refused"] = refuses({"ref_offset_zero_throughout": True})\n'
     '    res["empty_marker_zone_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": [z, e]})\n'
     '    res["john_pericope_kind_refused"] = refuses({"ref_offset_zero_throughout": True,\n'
     '                                                 "zones": [dict(z, kind="rp_alternate_file_differs")]})\n'
     '    res["john_ref_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="John.5.4")]})\n', 1),
]
for old, new, n in EDITS:
    assert s.count(old) == n, (old[:60], s.count(old), n)
    s = s.replace(old, new)
# extra selftest case: a web token on the empty marker's position names no verse (16:25 is outside the inventory)
anchor = '        ("sbl_on_absent_verse", md + "sbl:Rom.4.1\\n", good, ctx, "token refs that name no verse"),\n'
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + '        ("web_on_empty_marker", md + "web:Rom.5.4 rp:Rom.5.4\\n", good, ctx, "token refs that name no verse"),\n')
left = [ln for ln in s.split("\n") if "John" in ln or "john" in ln]
assert len(left) == 8, left
OUT.write_bytes(s.encode("utf-8"))
print(OUT, hashlib.sha256(s.encode("utf-8")).hexdigest(), "john_lines_left", len(left))
for ln in left:
    print("  ", ln.strip()[:110])
